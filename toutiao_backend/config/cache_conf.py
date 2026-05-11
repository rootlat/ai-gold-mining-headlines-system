import json
import logging
from datetime import datetime

from typing import Optional, Any
from pydantic import BaseModel
import redis.asyncio as redis
from sqlalchemy import inspect

# Redis 配置
REDIS_HOST = "localhost"
REDIS_PORT = 6379
REDIS_DB = 0

logger = logging.getLogger(__name__)

# 创建 Redis 连接（decode_responses=True → 取出直接是 str，不用 decode）
redis_client = redis.Redis(
    host=REDIS_HOST,
    port=REDIS_PORT,
    db=REDIS_DB,
    decode_responses=True
)


# ===================== 核心工具：ORM 转字典 =====================
def orm_to_dict(model):
    """自动把 SQLAlchemy ORM 对象 → 干净字典，无任何垃圾字段"""
    return {c.key: getattr(model, c.key) for c in inspect(model).mapper.column_attrs}


# ===================== 万能数据清洗 =====================
def normalize_data(data: Any):
    """自动处理 ORM / 时间 / 列表 / 字典，永远能 JSON 序列化"""
    if data is None:
        return None
    if isinstance(data, list):
        return [normalize_data(item) for item in data]
    try:
        inspect(data)
        data = orm_to_dict(data)
    except:
        pass
    if isinstance(data, dict):
        return {k: normalize_data(v) for k, v in data.items()}
    if isinstance(data, BaseModel):
        return normalize_data(data.model_dump())
    # 自动格式化时间
    if isinstance(data, datetime):
        return data.strftime("%Y-%m-%d %H:%M:%S")
    return data


# ===================== 缓存核心方法 =====================
async def get_cache(key: str) -> Optional[Any]:
    """万能获取缓存：自动识别 JSON / 字符串，不报错"""
    try:
        data = await redis_client.get(key)
        if data is None:
            return None
        # 自动解析 JSON
        try:
            return json.loads(data)
        except json.JSONDecodeError:
            return data
    except Exception as e:
        logger.error("获取缓存失败", exc_info=e)
        return None


async def set_cache(key: str, value: Any, expire: int = 3600):
    """万能设置缓存：自动处理 ORM / 列表 / 字典 / 数字"""
    try:
        # 自动清洗数据（你传 ORM 也能直接存！）
        value = normalize_data(value)
        # 字典/列表 → 转 JSON
        serialized = json.dumps(value, ensure_ascii=False)
        await redis_client.setex(key, expire, serialized)
        return True
    except Exception as e:
        logger.error("设置缓存失败", exc_info=e)
        return False


async def delete_cache(key: str):
    """删除缓存"""
    try:
        await redis_client.delete(key)
        return True
    except Exception as e:
        logger.error("删除缓存失败", exc_info=e)
        return False


async def delete_cache_pattern(pattern: str) -> int:
    """
    删除所有匹配 pattern 的缓存键，返回删除数量。
    例如 pattern = "user:favorite:123:list:*"
    """
    try:
        deleted = 0
        cursor = 0
        while True:
            # 使用 SCAN 迭代匹配的键（不阻塞）
            cursor, keys = await redis_client.scan(cursor, match=pattern, count=100)
            if keys:
                # 异步删除这批键
                await redis_client.delete(*keys)
                deleted += len(keys)
            if cursor == 0:
                break
        logger.info(f"删除缓存键 pattern={pattern}, 共删除 {deleted} 条")
        return deleted
    except Exception as e:
        logger.error(f"删除缓存失败 pattern={pattern}", exc_info=e)
        return 0