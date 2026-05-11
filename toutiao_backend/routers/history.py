import logging

from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession


from config.db_conf import get_db
from crud import history
from schemas.users import UserInfoResponse
from schemas.history import HistoryAddRequest, HistoryResponse, HistoryListResponse, HistoryNewsItemResponse
from utils.auth import get_current_user
from utils import response


logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/history", tags=["history"])

# 添加浏览历史
@router.post("/add")
async def add_history(
        data: HistoryAddRequest,
        user: UserInfoResponse = Depends(get_current_user),
        db: AsyncSession = Depends(get_db)
):
    history_data = await history.add_history(db, user.id, data.news_id)
    return response.success_response(message="添加成功", data=HistoryResponse.model_validate(history_data))

@router.get("/list")
async def get_history_list(
        page: int = Query(1, ge=1),
        page_size: int = Query(10, ge=1, le=100, alias="pageSize"),
        user: UserInfoResponse = Depends(get_current_user),
        db: AsyncSession = Depends(get_db)
):
    """
    获取历史记录列表
    """
    rows, total = await history.get_history_list(db, user.id, page, page_size)
    has_more = total > page * page_size
    history_list = [HistoryNewsItemResponse.model_validate({
        **news.__dict__,
        "view_time": view_time,
        "history_id": history_id
    }) for news, view_time, history_id in rows]
    data = HistoryListResponse(list=history_list, total=total, hasMore=has_more)
    return response.success_response(data=data)


@router.delete("/delete/{history_id}")
async def delete_history(
        history_id: int,
        user: UserInfoResponse = Depends(get_current_user),
        db: AsyncSession = Depends(get_db)
):
    """
    删除历史记录
    """
    await history.delete_history(db, user.id, history_id)
    return response.success_response(message="删除成功")


@router.delete("/clear")
async def clear_history(
        user: UserInfoResponse = Depends(get_current_user),
        db: AsyncSession = Depends(get_db)
):
    """
    清空历史记录
    """
    await history.clear_history(db, user.id)
    return response.success_response(message="清空成功")
