from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field
from typing import Optional


class CategoryResponse(BaseModel):
    id: int
    name: str = Field(..., max_length=50, description="分类名称")
    sort_order: Optional[int] = Field(0, description="排序值，数字越小越靠前")
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(
        from_attributes=True,  # 支持从 ORM 对象转换
    )

class RelatedNewsResponse(BaseModel):
    id: int
    title: str
    image: Optional[str] = None
    views: int

    model_config = ConfigDict(
        from_attributes=True,
    )

class NewsItemBase(BaseModel):
    id: int
    title: str
    description: Optional[str] = None
    image: Optional[str] = None
    author: Optional[str] = None
    publish_time: Optional[datetime] = Field(None, alias="publishedTime")
    category_id: int = Field(alias="categoryId")
    views: int

    model_config = ConfigDict(
        from_attributes=True,
        populate_by_name=True
    )

class NewsDetailResponse(NewsItemBase):
    content: str
    # 新增相关新闻
    related_news: list[RelatedNewsResponse] = Field(default_factory=list, alias="relatedNews")

    model_config = ConfigDict(
        populate_by_name=True,
        from_attributes=True
    )

class NewsItemResponse(BaseModel):
    items: list[NewsDetailResponse] = Field(default_factory=list, alias="list")
    total: int
    has_more: bool = Field(alias="hasMore")

    model_config = ConfigDict(populate_by_name=True)
