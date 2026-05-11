from fastapi import Depends, HTTPException, status, Request
from sqlalchemy.ext.asyncio import AsyncSession
import logging

from cache import users_cache
from config.db_conf import get_db
from schemas.users import UserInfoResponse
from .jwt import verify_token

logger = logging.getLogger(__name__)

async def get_current_user(request: Request, db: AsyncSession = Depends(get_db)) -> UserInfoResponse:
    """
    获取当前登录用户（核心认证依赖）
    流程：校验Token → 验证Token有效性 → 缓存/数据库查询用户
    """
    # 1. 提取并校验Token（处理空值/空白值）
    token = request.headers.get("Authorization", "").strip()
    if not token:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="请先登录")

    # 2. 验证Token（捕获校验异常，避免崩溃）
    try:
        token_data = verify_token(token)
        if not token_data or not hasattr(token_data, "user_id"):
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="登录已过期，请重新登录")
    except Exception as e:
        # 记录异常日志（生产环境必备）
        logger.error(f"Token验证失败：{str(e)}，token: {token[:10]}...")  # 脱敏展示Token
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="登录状态无效，请重新登录")

    # 3. 查询用户（缓存优先，未命中则查库）
    user = await users_cache.get_cache_user_by_id(db, user_id=token_data.user_id)
    if not user:
        # 可选：生产环境统一提示，避免泄露用户存在性
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="用户不存在或登录状态失效")

    return user