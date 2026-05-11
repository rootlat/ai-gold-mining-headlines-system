from sqlalchemy import select, delete, func
from sqlalchemy.ext.asyncio import AsyncSession

from models.news import News
from models.favorite import Favorite
from utils.db_transaction import async_db_transaction_simple


# 检查收藏状态：当前用户 是否 收藏了这一条新闻
async def is_news_favorite(
        db: AsyncSession,
        user_id: int,
        news_id: int
):
    query = select(Favorite).where(Favorite.user_id == user_id, Favorite.news_id == news_id)
    result = await db.execute(query)
    # 是否有收藏记录
    return result.scalar_one_or_none() is not None

# 添加收藏
@async_db_transaction_simple
async def add_news_favorite(
        db: AsyncSession,
        user_id: int,
        news_id: int
):
    favorite = Favorite(user_id=user_id, news_id=news_id)
    db.add(favorite)
    await db.flush()
    await db.refresh(favorite)
    return favorite

# 取消收藏
@async_db_transaction_simple
async def remove_news_favorite(
        db: AsyncSession,
        user_id: int,
        news_id: int
):
    query = delete(Favorite).where(Favorite.user_id == user_id, Favorite.news_id == news_id)
    await db.execute(query)

# 获取用户收藏新闻列表
async def get_favorite_list(
        db: AsyncSession,
        user_id: int,
        page: int,
        page_size: int
):
    offset = ((page - 1) * page_size)
    query = select(
        News.id,
        News.title,
        News.description,
        News.image,
        News.author,
        News.publish_time,
        News.category_id,
        News.views,
        Favorite.id.label("favorite_id"),
        Favorite.created_at.label("favorite_time")
    ).join(Favorite, Favorite.news_id == News.id).where(Favorite.user_id == user_id)\
        .order_by(Favorite.created_at.desc())\
        .offset(offset)\
        .limit(page_size)
    result = await db.execute(query)
    return result.all()


# 获取用户收藏新闻列表数量
async def get_favorite_count(
        db: AsyncSession,
        user_id: int
):
    query = select(func.count(Favorite.id)).where(Favorite.user_id == user_id)
    result = await db.execute(query)
    return result.scalar_one_or_none() or 0

# 清空收藏列表：当前用户的收藏列表
async def clear_all_favorites(
        db: AsyncSession,
        user_id: int
):
    query = delete(Favorite).where(Favorite.user_id == user_id)
    result = await db.execute(query)
    # 返回一个删除的数量
    return result.rowcount or 0