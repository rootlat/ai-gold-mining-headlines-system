import logging
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from cache import users_cache
from config.db_conf import get_db
from crud import users
from schemas.users import UserRequest, UserAuthResponse, UserInfoResponse, UserChangePasswordRequest, UserUpdateRequest
from utils import response
from utils.auth import get_current_user

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/user", tags=["users"])

# 用户注册
@router.post("/register")
async def register(user_data: UserRequest, db: AsyncSession = Depends(get_db)):
    # 注册逻辑：验证用户是否存在 -> 创建用户 → 生成 Token  → 响应结果
    user = await users.create_user(db, user_data)
    token = await users.create_token(db, user.id)
    response_data = UserAuthResponse(token=token, user_info=UserInfoResponse.model_validate(user))
    return response.success_response(message="注册成功", data=response_data)

# 用户登录
@router.post("/login")
async def login(user_data: UserRequest, db: AsyncSession = Depends(get_db)):
    # 登录逻辑：验证用户是否存在 -> 验证密码 -> 生成 Token  → 响应结果
    user = await users.authenticate_user(db, user_data)
    token = await users.create_token(db, user.id)
    await users_cache.set_cache_user(user)
    response_data = UserAuthResponse(token=token, user_info=UserInfoResponse.model_validate(user))
    return response.success_response(message="注册成功", data=response_data)

# 获取用户信息
@router.get("/info")
async def get_user_info(user: UserInfoResponse = Depends(get_current_user)):
    # 解析Token查用户 → 封装crud → 功能整合成一个工具函数 → 路由导入使用: 依赖注入
    return response.success_response(message="获取用户信息成功", data=user)

# 修改用户信息
@router.put("/update")
async def update_user_info(user_data: UserUpdateRequest, user: UserInfoResponse = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    # 修改用户信息：验证Token → 更新（用户输入数据 put 提交 → 请求体参数 → 定义Pydantic模型类） → 响应结果
    # 参数：用户输入的 + 验证Token的 + db（调用更新的方法）
    refresh_user = await users_cache.update_user_cache(db, user.username, user_data)
    return response.success_response(message="修改用户信息成功", data=refresh_user)

# 修改密码
@router.put("/password")
async def update_password(password_data: UserChangePasswordRequest, user: UserInfoResponse = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    # 验证旧密码
    await users.change_password(db, user, password_data)
    return response.success_response(message="修改密码成功")
