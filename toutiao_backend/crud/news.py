from starlette import status

from fastapi import HTTPException
from sqlalchemy import select, func, update
from sqlalchemy.ext.asyncio import AsyncSession

from models.category import Category
from models.news import News
from utils.db_transaction import async_db_transaction_simple


# 查询新闻分类列表数据
async def get_categories(db: AsyncSession):
    query = select(Category)
    result = await db.execute(query)
    return result.scalars().all()

# 查询指定分类下新闻列表数据
async def get_news_list(db: AsyncSession, category_id: int, page: int = 1, page_size: int = 10):
    offset = (page - 1) * page_size
    query = select(News).where(News.category_id == category_id).offset(offset).limit(page_size)
    result = await db.execute(query)
    return result.scalars().all()

# 查询指定分类下的新闻数量
async def get_news_count(db: AsyncSession, category_id: int):
    query = select(func.count(News.id)).where(News.category_id == category_id)
    result = await db.execute(query)
    return result.scalar_one_or_none() or 0

#获取新闻详情数据
async def get_news_detail(db: AsyncSession, news_id: int):
    query = select(News).where(News.id == news_id)
    result = await db.execute(query)
    return result.scalar_one_or_none()

# 新闻浏览量+1
@async_db_transaction_simple
async def increase_news_views(db: AsyncSession, news_id: int):
    query = update(News).where(News.id == news_id).values(views=News.views + 1)
    result = await db.execute(query)
    if result.rowcount == 0:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="新闻不存在")
    updated_news = await get_news_detail(db, news_id)
    return updated_news

# 获取指定新闻的相关新闻数据
async def get_related_news(db: AsyncSession, news_id: int, category_id: int, limit: int = 5):
    # order_by 排序 → 浏览量和发布时间
    query = select(News).where(
        News.category_id == category_id,
        News.id != news_id
    ).order_by(
        News.views.desc(),  # 默认是升序，desc 表示降序
        News.publish_time.desc()
    ).limit(limit)
    result = await db.execute(query)
    return result.scalars().all()



