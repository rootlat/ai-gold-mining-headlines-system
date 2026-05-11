import logging

from fastapi import APIRouter, Depends, Query, Body
from sqlalchemy.ext.asyncio import AsyncSession

from config.db_conf import get_db
from cache import favorite_cache
from schemas.users import UserInfoResponse
from schemas.favorite import FavoriteListResponse
from utils.auth import get_current_user
from utils import response

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/favorite", tags=["favorite"])

# 检查收藏状态：当前用户 是否 收藏了这一条新闻
@router.get("/check")
async def check_favorite(
        news_id: int = Query(..., alias="newsId"),
        user: UserInfoResponse = Depends(get_current_user),
        db: AsyncSession = Depends(get_db)
):
    is_favorite = await favorite_cache.is_news_favorite_cache(db, user.id, news_id)
    return response.success_response(message="检查收藏状态成功", data={"isFavorite": is_favorite})

# 添加收藏
@router.post("/add")
async def add_favorite(
        news_id: int = Body(..., embed=True, alias="newsId"),  # embed=True，FastAPI默认不识别单字段JSON，让其识别
        user: UserInfoResponse = Depends(get_current_user),
        db: AsyncSession = Depends(get_db)
):
    favorite = await favorite_cache.add_news_favorite_cache(db, user.id, news_id)
    return response.success_response(message="添加收藏成功", data=favorite)

# 取消收藏
@router.delete("/remove")
async def remove_favorite(
        news_id: int = Query(..., alias="newsId"),
        user: UserInfoResponse = Depends(get_current_user),
        db: AsyncSession = Depends(get_db)
):
    await favorite_cache.remove_news_favorite_cache(db, user.id, news_id)
    return response.success_response(message="取消收藏成功")

@router.get("/list")
async def get_favorite_list(
        user: UserInfoResponse = Depends(get_current_user),
        db: AsyncSession = Depends(get_db),
        page: int = 1,
        page_size: int = Query(10, le=100, alias="pageSize")
):
    favorite_list = await favorite_cache.get_favorite_list_cache(db, user.id, page, page_size)
    total = await favorite_cache.get_favorite_count_cache(db, user.id)
    has_more = (((page - 1) * page_size) + len(favorite_list)) < total
    return response.success_response(data=FavoriteListResponse(items=favorite_list, total=total, has_more=has_more))

# 清除收藏列表
@router.delete("/clear")
async def clear_favorite_list(
        user: UserInfoResponse = Depends(get_current_user),
        db: AsyncSession = Depends(get_db)
):
    remove_count = await favorite_cache.clear_favorite_list_cache(db, user.id)
    return response.success_response(message=f"成功删除{remove_count}条收藏记录")

