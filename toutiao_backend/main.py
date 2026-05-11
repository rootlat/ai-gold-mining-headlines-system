import logging

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routers import users, news, favorite, history
from utils import exception_handlers

app = FastAPI()

# 跨域，添加 CORS 中间件
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], #允许访问的源
    allow_credentials=True, #允许携带 Cookie
    allow_methods=["*"], #允许所有请求方法
    allow_headers=["*"] #允许所以请求头
)

# 挂载路由/路由注册
app.include_router(users.router)
app.include_router(news.router)
app.include_router(favorite.router)
app.include_router(history.router)

# 注册异常处理器
exception_handlers.register_exception_handlers(app)

# 显示日志信息
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
