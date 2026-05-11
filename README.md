# AI 掘金头条系统

## 📖 项目概述

AI 掘金头条系统是一个基于 **FastAPI + Vue3** 的智能新闻头条平台。该系统结合后端 API 和现代化前端，为用户提供新闻浏览、收藏管理、AI 推荐等功能，实现个性化的新闻阅读体验。

### 核心特性

- 📰 **新闻聚合**：支持多分类新闻展示和实时更新
- 🤖 **AI 推荐**：基于用户行为的智能新闻推荐
- 👤 **用户系统**：JWT 认证和用户权限管理
- 📱 **移动端优化**：Vue3 + Vant 构建的响应式移动端界面
- ⚡ **高性能缓存**：Redis 缓存优化，提升访问速度
- 🔒 **数据持久化**：MySQL 数据库存储用户和新闻数据
- 🌐 **多语言支持**：国际化支持中文和英文
- 💾 **收藏历史**：用户收藏和浏览历史管理

---

## 📂 项目结构

### 后端项目 (`toutiao_backend`)

```
toutiao_backend/
├── main.py                          # FastAPI 应用主入口
├── requirements.txt                 # Python 依赖清单
├── cache/                           # 缓存模块
│   ├── favorite_cache.py           # 收藏缓存
│   ├── news_cache.py               # 新闻缓存
│   └── users_cache.py              # 用户缓存
├── config/                          # 配置文件目录
│   ├── cache_conf.py               # Redis 缓存配置
│   └── db_conf.py                  # MySQL 数据库配置
├── crud/                            # 数据库操作层
│   ├── favorite.py                 # 收藏操作
│   ├── history.py                  # 历史记录操作
│   ├── news.py                     # 新闻操作
│   └── users.py                    # 用户操作
├── models/                          # 数据模型定义
│   ├── base.py                     # 基础模型
│   ├── category.py                 # 分类模型
│   ├── favorite.py                 # 收藏模型
│   ├── history.py                  # 历史模型
│   ├── news.py                     # 新闻模型
│   ├── user_token.py               # Token 模型
│   └── users.py                    # 用户模型
├── routers/                         # API 路由定义
│   ├── favorite.py                 # 收藏 API 端点
│   ├── history.py                  # 历史 API 端点
│   ├── news.py                     # 新闻 API 端点
│   └── users.py                    # 用户 API 端点
├── schemas/                         # 请求/响应数据结构
│   ├── base.py
│   ├── favorite.py
│   ├── history.py
│   ├── news.py
│   └── users.py
└── utils/                           # 工具函数库
    ├── auth.py                     # 认证工具
    ├── db_transaction.py           # 数据库事务管理
    ├── exception_handlers.py       # 异常处理
    ├── exception.py                # 自定义异常
    ├── jwt.py                      # JWT 处理
    ├── response.py                 # 响应格式处理
    └── security.py                 # 安全相关函数
```

### 前端项目 (`xwzx-news`)

```
xwzx-news/
├── index.html                      # HTML 入口文件
├── package.json                    # 项目依赖配置
├── vite.config.js                  # Vite 构建配置
├── public/                         # 静态资源目录
└── src/
    ├── App.vue                    # 根组件
    ├── main.js                    # 应用入口
    ├── style.css                  # 全局样式
    ├── assets/                    # 静态资源
    ├── components/                # 可复用组件库
    │   ├── HelloWorld.vue
    │   ├── NewsItem.vue
    │   └── TabBar.vue
    ├── config/
    │   └── api.js                 # API 配置
    ├── i18n/                      # 国际化
    │   ├── index.js
    │   └── locales/
    │       ├── en-US.js
    │       └── zh-CN.js
    ├── router/
    │   └── index.js               # 路由配置
    ├── store/                     # 状态管理
    │   ├── index.js
    │   ├── language.js
    │   ├── theme.js
    │   ├── user.js
    │   └── modules/
    │       ├── favorite.js
    │       ├── history.js
    │       └── news.js
    └── views/                     # 页面组件
        ├── AIChat.vue             # AI 聊天页面
        ├── Category.vue           # 分类页面
        ├── Favorite.vue           # 收藏页面
        ├── History.vue            # 历史页面
        ├── Home.vue               # 首页
        ├── Login.vue              # 登录页面
        ├── My.vue                 # 我的页面
        ├── NewsDetail.vue         # 新闻详情页面
        ├── Profile.vue            # 个人资料页面
        ├── Register.vue           # 注册页面
        └── Settings.vue           # 设置页面
```

---

## 🛠 技术栈

### 后端技术栈

| 技术 | 版本 | 用途 |
|------|------|------|
| **FastAPI** | 0.104.1 | Web 框架 |
| **Python** | 3.8+ | 编程语言 |
| **MySQL** | 8.0+ | 关系数据库 |
| **Redis** | 4.0+ | 缓存数据库 |
| **SQLAlchemy** | 2.0+ | ORM 框架 |
| **Pydantic** | 2.0+ | 数据验证 |
| **JWT** | 最新 | 用户认证 |

### 前端技术栈

| 技术 | 版本 | 用途 |
|------|------|------|
| **Vue** | 3.x | 前端框架 |
| **Vite** | 7.1.6 | 构建工具 |
| **Vant** | 4.9.21 | UI 组件库 |
| **Vue Router** | 4.5.1 | 路由管理 |
| **Pinia** | 3.0.3 | 状态管理 |
| **Axios** | 1.12.2 | HTTP 客户端 |
| **Vue I18n** | 9.8.0 | 国际化 |

---

## 📋 系统要求

### 后端系统要求

- **Python**: 3.8 或更高版本
- **MySQL**: 8.0 或更高版本
- **Redis**: 6.0 或更高版本
- **内存**: 至少 4GB（推荐 8GB）

### 前端系统要求

- **Node.js**: 16.0 或更高版本
- **npm**: 最新版本
- **浏览器**: 支持 ES6 的现代浏览器

---

## 🚀 快速开始

### 后端部署

#### 1. 环境配置

```bash
# 进入后端项目目录
cd toutiao_backend

# 创建 Python 虚拟环境（可选）
python -m venv venv

# 激活虚拟环境（可选）
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt
```

#### 2. 数据库初始化

```bash
# 1. 启动 MySQL 和 Redis
# 确保 MySQL 和 Redis 服务正在运行

# 2. 创建数据库
mysql -u root -p
CREATE DATABASE news_app CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
EXIT;

# 3. 执行数据库脚本
mysql -u root -p news_app < ../news_app.sql

# 4. 修改 config/db_conf.py 中的数据库连接信息
ASYNC_DATABASE_URL = "mysql+aiomysql://root:your_password@localhost:3306/news_app?charset=utf8mb4"

# 5. 修改 config/cache_conf.py 中的 Redis 配置（如果需要）
REDIS_HOST = "localhost"
REDIS_PORT = 6379
```

#### 3. 启动后端服务

```bash
# 启动 FastAPI 服务
uvicorn main:app --reload --host 0.0.0.0 --port 8000

# 或使用 Python 直接运行
python main.py
```

后端服务将在 `http://localhost:8000` 启动，API 文档可访问 `http://localhost:8000/docs`

### 前端部署

#### 1. 环境配置

```bash
# 进入前端项目目录
cd xwzx-news

# 安装依赖
npm install
```

#### 2. 开发模式

```bash
# 启动开发服务器
npm run dev

# 开发服务器将运行在 http://localhost:5173
```

#### 3. 生产构建

```bash
# 构建生产版本
npm run build

# 预览生产构建
npm run preview
```

构建输出将在 `dist/` 目录中。

---

## 📡 API 端点

### 用户认证模块

| 方法 | 端点 | 功能 |
|------|------|------|
| POST | `/users/register` | 用户注册 |
| POST | `/users/login` | 用户登录 |
| GET | `/users/me` | 获取当前用户信息 |

### 新闻模块

| 方法 | 端点 | 功能 |
|------|------|------|
| GET | `/news/categories` | 获取新闻分类 |
| GET | `/news/list/{category_id}` | 获取分类新闻列表 |
| GET | `/news/{news_id}` | 获取新闻详情 |

### 收藏模块

| 方法 | 端点 | 功能 |
|------|------|------|
| GET | `/favorite/list` | 获取用户收藏列表 |
| POST | `/favorite/add` | 添加收藏 |
| DELETE | `/favorite/{favorite_id}` | 删除收藏 |

### 历史模块

| 方法 | 端点 | 功能 |
|------|------|------|
| GET | `/history/list` | 获取浏览历史 |
| POST | `/history/add` | 添加历史记录 |

> 详细 API 文档可访问后端 Swagger UI: `http://localhost:8000/docs`

---

## 🎯 核心功能说明

### 1. 智能新闻推荐

系统基于用户浏览历史和收藏偏好，通过 AI 算法推荐相关新闻，提升用户阅读体验。

### 2. 缓存优化

使用 Redis 缓存热点数据，减少数据库查询压力，提升系统响应速度。

### 3. 移动端适配

前端采用移动端优先设计，支持响应式布局，适配各种移动设备。

### 4. 多语言支持

集成 Vue I18n，支持中文和英文切换，满足国际化需求。

---

## 📄 许可证

本项目仅供学习与参考使用。 感谢黑马程序员开源免费项目。