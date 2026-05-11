from datetime import datetime, timedelta
from starlette import status

from fastapi import HTTPException
from sqlalchemy import select, update
from sqlalchemy.ext.asyncio import AsyncSession

from models.users import User
from models.user_token import UserToken
from schemas.users import UserRequest, UserChangePasswordRequest, UserInfoResponse, UserUpdateRequest
from utils import security, jwt
from utils.db_transaction import async_db_transaction_simple

# 根据用户名查询数据库
async def get_user_by_username(db: AsyncSession, username: str):
    query = select(User).where(User.username == username)
    result = await db.execute(query)
    return result.scalar_one_or_none()

# 创建用户
@async_db_transaction_simple
async def create_user(db: AsyncSession, user_data: UserRequest):
    existing_user = await get_user_by_username(db, user_data.username)
    if existing_user:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="用户已存在")
    hashed_password = security.get_hash_password(user_data.password)
    user = User(username=user_data.username, password=hashed_password)
    db.add(user)
    # 先同步到数据库
    await db.flush()
    # 从数据库读回最新的 user
    await db.refresh(user)
    return user

# 判断用户是否存在和验证密码一致
async def authenticate_user(db: AsyncSession, user_data: UserRequest):
    user = await get_user_by_username(db, user_data.username)
    # 统一提示（安全规范，防止用户名和密码被爆破）
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="用户名或密码错误")
    if not security.verify_password(user_data.password, user.password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="用户名或密码错误")
    return user

# 生成 Token
@async_db_transaction_simple
async def create_token(db: AsyncSession, user_id: int):
    token = jwt.create_access_token(user_id)
    expires_at = datetime.now() + timedelta(days=7)
    # 查询现有 token
    query = select(UserToken).where(UserToken.user_id == user_id)
    result = await db.execute(query)
    user_token = result.scalar_one_or_none()
    if user_token:
        # 更新现有记录
        # 修改已托管的对象属性 → 无需add
        user_token.token = token
        user_token.expires_at = expires_at
    else:
        # 创建新记录
        # 新建对象 → 必须add
        user_token = UserToken(
            user_id=user_id,
            token=token,
            expires_at=expires_at
        )
        db.add(user_token)
    return token

# 根据用户ID查询数据库
async def get_user_by_id(db: AsyncSession, user_id: int):
    query = select(User).where(User.id == user_id)
    result = await db.execute(query)
    return result.scalar_one_or_none()

# 更新用户信息: update更新 → 检查是否命中 → 获取更新后的用户返回
@async_db_transaction_simple
async def update_user(db: AsyncSession, username: str, user_data: UserUpdateRequest):
    # user_data 是一个Pydantic类型，得到字典 → ** 解包
    # 根据用户名更新用户信息，只传了什么字段，就更新什么字段
    # exclude_unset = True 只包含前端传了的字段
    # exclude_none = True 不包含值为 null/None 的字段
    query = update(User).where(User.username == username).values(**user_data.model_dump(exclude_unset=True, exclude_none=True))
    result = await db.execute(query)
    if result.rowcount == 0:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="用户不存在")
    refresh_user = await get_user_by_username(db, username)
    return refresh_user

# 修改密码: 验证旧密码 → 新密码加密 → 修改密码
@async_db_transaction_simple
async def change_password(db: AsyncSession, user: UserInfoResponse, password_data: UserChangePasswordRequest):
    user_data = await get_user_by_username(db, user.username)
    if not user_data:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="用户不存在")
    if not security.verify_password(password_data.old_password, user_data.password):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="用户不存在")
    user_data.password = security.get_hash_password(password_data.new_password)


