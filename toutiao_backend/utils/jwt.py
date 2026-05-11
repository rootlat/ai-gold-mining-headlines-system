from datetime import datetime, timedelta
import logging
from jose import JWTError, jwt
from pydantic import BaseModel

# 配置项
SECRET_KEY = "9b85f7d23e6a1c408d2f976b3a5d8e0f2c7b916403a2d5f8e1c9b027d685f1a3"  # 生产环境必须改！
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24 * 7  # 7天

logger = logging.getLogger(__name__)


# token 数据模型
class TokenData(BaseModel):
    user_id: int | None = None


# 创建 access token
def create_access_token(user_id: int):
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode = {"sub": str(user_id), "exp": expire}
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt


# 验证 token
def verify_token(token: str):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id: str = payload.get("sub")
        if user_id is None:
            return None
        return TokenData(user_id=int(user_id))
    except JWTError as e:
        logger.error("验证失败原因", exc_info=e)
        return None