from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from config.db_conf import get_db
from cache import news_cache
from schemas.news import NewsItemResponse
from utils import response

router = APIRouter(prefix="/api/news", tags=["news"])

# 获取新闻分类列表
@router.get("/categories")
async def get_categories(db: AsyncSession = Depends(get_db)):
    categories = await news_cache.get_cached_categories(db)
    return response.success_response(message="获取新闻分类列表成功", data=categories)

# 获取指定新闻分类下新闻列表
@router.get("/list")
async def get_category_news_list(
        db: AsyncSession = Depends(get_db),
        category_id: int = Query(..., alias="categoryId"),
        page: int = 1,
        page_size: int = Query(10, le=100, alias="pageSize")
):
    # 思路：查询新闻列表 → 计算总量 → 计算是否还有更多
    news_list = await news_cache.get_cache_news_list(db, category_id, page, page_size)
    total = await news_cache.get_cache_news_count(db, category_id)
    # (跳过的数量 + 拿出来的当前列表里面的数量) < 指定分类的数量总量
    has_more = (((page - 1) * page_size) + len(news_list)) < total
    return response.success_response(message="获取新闻列表成功",  data=NewsItemResponse(items=news_list, total=total, has_more=has_more))

# 获取新闻详情
@router.get("/detail")
async def get_news_detail(db: AsyncSession = Depends(get_db), news_id: int = Query(..., alias="id")):
    # 获取新闻详情 + 浏览量+1 + 相关新闻
    news_detail = await news_cache.get_cache_news_detail(db, news_id)
    await news_cache.increase_news_views_whth_cache(db, news_id)
    # 获取相关新闻
    related_news = await news_cache.get_cache_related_news(db, news_id, news_detail.category_id)
    news_detail.related_news = related_news
    return response.success_response(data=news_detail)