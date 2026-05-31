# ContentFlow 多平台智能内容发布工具

## 一、项目简介

ContentFlow 是一个面向内容创作者的多平台智能内容发布工具。创作者只需要输入一份原始内容，系统即可根据微信公众号、知乎、B站、小红书等平台的内容风格，自动生成适合不同平台发布的版本，并支持模拟发布、半自动辅助发布以及微信公众号官方草稿创建等发布模式。

本项目围绕“多平台内容同步发布时格式适配麻烦、发布流程分散、平台风格差异大”的痛点，设计并实现了一套从内容创建、平台适配、AI 改写、发布任务管理到微信公众号官方草稿创建的完整流程。

当前版本已完成核心业务闭环：

```text
用户输入原始内容
↓
保存内容
↓
选择目标平台
↓
规则模板适配 / AI 智能适配
↓
生成公众号、知乎、B站、小红书平台版本
↓
选择发布模式
↓
模拟发布 / 半自动发布 / 微信公众号 official 草稿创建
↓
记录发布任务
↓
查询微信公众号草稿并打开微信预览
```

---

## 二、项目背景

很多内容创作者会同时运营微信公众号、知乎、B站、小红书等平台，但不同平台对标题、正文、标签、内容风格和发布方式的要求不同。

例如：

* 微信公众号更适合结构化长文和图文排版；
* 知乎更强调理性分析、观点表达和问答感；
* B站更偏视频标题、简介和互动引导；
* 小红书更偏口语化、种草感、标签化表达。

如果创作者手动为每个平台重新整理内容，会消耗大量时间。ContentFlow 的目标是通过规则模板、大模型智能改写和平台画像知识库，帮助创作者提升多平台内容发布效率。

---

## 三、核心功能

### 1. 内容管理

支持创建、查看、管理原始内容，为后续平台适配和发布流程提供统一内容来源。

已实现功能：

* 创建原始内容
* 查看内容列表
* 查看内容详情
* 保存标题、正文、标签等信息

---

### 2. 多平台规则模板适配

系统内置微信公众号、知乎、B站、小红书四个平台的规则模板适配器。

不同平台具有独立 Adapter：

* `WeChatAdapter`
* `ZhihuAdapter`
* `BilibiliAdapter`
* `XiaohongshuAdapter`

规则模板适配主要用于：

* 保证基础功能稳定可用；
* 在 AI 服务不可用时作为兜底方案；
* 快速生成平台格式化内容。

---

### 3. DeepSeek AI 智能内容适配

系统接入 DeepSeek API，通过 OpenAI 兼容调用方式实现 AI 内容改写。

AI 适配功能会根据目标平台的风格要求，对原始内容进行重写，生成更自然的平台化内容。

例如：

* 公众号：结构化、正式、适合长文阅读；
* 知乎：理性、分析型、问答感；
* B站：视频简介、吸引点击、互动引导；
* 小红书：口语化、短内容、标签化、种草感。

系统同时保留规则模板兜底能力：

```text
优先调用 AI 智能适配
↓
AI 成功：保存 AI 生成结果
↓
AI 失败：自动回退到规则模板适配
```

---

### 4. LlamaIndex 平台画像知识库

系统构建了平台画像知识库，将不同平台的内容风格、标题规则、正文结构、标签规范和发布建议整理为 Markdown 文档。

当前包含：

```text
wechat.md
zhihu.md
bilibili.md
xiaohongshu.md
```

AI 适配时，系统会通过 LlamaIndex 加载平台画像文档，并将目标平台画像内容注入 Prompt，使 DeepSeek 生成结果更符合不同平台的内容风格。

当前版本采用轻量级平台画像管理方式，后续可扩展为多文档、多规则片段的检索增强生成流程。

---

### 5. 混合发布模式

系统设计了三种发布模式：

| 发布模式     | 说明                       |
| -------- | ------------------------ |
| mock     | 模拟发布，适合 Demo 演示和兜底       |
| assisted | 半自动辅助发布，生成平台创作入口和发布记录    |
| official | 官方 API 发布，当前已接入微信公众号草稿创建 |

当前实现情况：

* 微信公众号：已实现 official 官方草稿创建与查询；
* 小红书：采用半自动辅助发布模式；
* 知乎：采用半自动辅助发布模式；
* B站：采用半自动辅助发布模式；
* mock：所有平台均支持模拟发布。

---

### 6. 平台账号配置模块

真实平台发布不能使用固定开发者账号。系统设计了平台账号配置模块，用于保存不同平台的授权配置。

当前 Demo 采用默认用户：

```text
user_id = 1
```

平台配置支持保存：

* 平台标识；
* AppID；
* AppSecret；
* Access Token；
* Refresh Token；
* 扩展配置 config_json；
* 启用状态。

其中敏感信息不会在接口响应中明文返回，例如 `app_secret` 只返回是否已配置。

后续接入登录系统后，可扩展为多用户、多平台账号绑定。

---

### 7. 微信公众号官方草稿创建

当前项目已基于微信公众号测试号完成官方接口验证。

已实现能力：

* 保存微信公众号 AppID / AppSecret；
* 获取微信公众号 access_token；
* 上传封面图片并获取 media_id；
* 保存默认封面 media_id；
* 将适配后的公众号内容转换为微信草稿 HTML；
* 调用微信公众号草稿接口创建草稿；
* 保存发布任务记录；
* 根据 media_id 查询微信侧草稿内容；
* 打开微信返回的草稿预览链接。

当前实现的是“草稿创建与查询”，不直接群发，符合内容创作者发布前人工确认的实际流程，也避免误发风险。

---

### 8. 前端可视化页面

前端基于 React + Ant Design 实现，提供基础可视化操作界面。

已实现页面：

* 内容列表页
* 内容创建页
* 内容详情页
* 多平台适配结果展示
* 发布模式选择弹窗
* 发布记录页
* 平台配置页
* 微信公众号草稿详情预览

---

## 四、技术栈

### 前端

* React
* Vite
* React Router
* Ant Design
* Axios

### 后端

* Python
* FastAPI
* SQLAlchemy
* PyMySQL
* Pydantic
* Requests

### 数据库

* MySQL

### AI 与知识库

* DeepSeek API
* OpenAI Python SDK 兼容调用
* LlamaIndex
* Markdown 平台画像文档

### 已预留扩展

* Celery + Redis 异步任务队列
* Docker 部署
* 多用户登录与平台账号绑定
* 更多平台 official API 接入

说明：Celery + Redis 和 Docker 当前作为后续扩展方向，当前版本未作为核心运行依赖。

---

## 五、系统架构设计

```text
前端 React
  ↓
FastAPI 后端接口
  ↓
内容管理模块
  ↓
平台适配模块
  ├── 规则模板适配器
  ├── DeepSeek AI 适配
  └── LlamaIndex 平台画像知识库
  ↓
平台内容保存
  ↓
发布模块
  ├── MockPublisher
  ├── AssistedPublisher
  └── OfficialPublisher
        └── WeChat Official Draft Publisher
  ↓
发布任务记录
  ↓
发布记录与草稿预览
```

---

## 六、主要目录结构

```text
Content-flow
├── backend
│   ├── app
│   │   ├── adapters                 # 多平台内容适配器
│   │   ├── api                      # FastAPI 路由
│   │   ├── core                     # 配置与数据库连接
│   │   ├── knowledge
│   │   │   └── platform_profiles    # 平台画像 Markdown 文档
│   │   ├── models                   # SQLAlchemy 数据模型
│   │   ├── publishers               # 发布器模块
│   │   ├── schemas                  # Pydantic Schema
│   │   └── services                 # 业务服务层
│   ├── requirements.txt
│   └── .env.example
│
├── frontend
│   ├── src
│   │   ├── api                      # 前端请求封装
│   │   ├── pages                    # 前端页面
│   │   ├── components               # 公共组件
│   │   ├── App.jsx
│   │   └── main.jsx
│   └── package.json
│
└── README.md
```

---

## 七、本地运行方式

### 1. 克隆项目

```bash
git clone https://github.com/edu-ghx/Content-flow
cd Content-flow
```

---

### 2. 启动后端

进入后端目录：

```bash
cd backend
```

创建并激活虚拟环境：

```bash
uv venv -p 3.12
.\.venv\Scripts\activate
```

安装依赖：

```bash
uv pip install -r requirements.txt
```

配置环境变量：

```bash
copy .env.example .env
```

根据本地环境修改 `.env`：

```env
APP_NAME=ContentFlow API
APP_VERSION=0.1.0

MYSQL_HOST=127.0.0.1
MYSQL_PORT=3306
MYSQL_USER=root
MYSQL_PASSWORD=your_mysql_password
MYSQL_DATABASE=content_flow

AI_API_KEY=your_deepseek_api_key
AI_BASE_URL=https://api.deepseek.com
AI_MODEL=deepseek-chat
AI_ENABLE=true
```

启动后端：

```bash
uvicorn app.main:app --reload
```

访问接口文档：

```text
http://127.0.0.1:8000/docs
```

---

### 3. 启动前端

进入前端目录：

```bash
cd frontend
```

安装依赖：

```bash
npm install
```

启动开发服务器：

```bash
npm run dev
```

访问前端：

```text
http://localhost:5173/
```

---

## 八、环境变量说明

| 变量名            | 说明               |
| -------------- | ---------------- |
| MYSQL_HOST     | MySQL 地址         |
| MYSQL_PORT     | MySQL 端口         |
| MYSQL_USER     | MySQL 用户名        |
| MYSQL_PASSWORD | MySQL 密码         |
| MYSQL_DATABASE | 数据库名称            |
| AI_API_KEY     | DeepSeek API Key |
| AI_BASE_URL    | DeepSeek API 地址  |
| AI_MODEL       | 使用的大模型名称         |
| AI_ENABLE      | 是否启用 AI 适配       |

注意：

* `.env` 文件包含敏感信息，不应提交到仓库；
* 仓库中只保留 `.env.example`；
* DeepSeek API Key、微信公众号 AppSecret 等敏感信息仅保存在本地环境或数据库中。

---

## 九、核心接口说明

### 内容管理

| 方法   | 路径                   | 说明     |
| ---- | -------------------- | ------ |
| POST | `/api/contents`      | 创建内容   |
| GET  | `/api/contents`      | 获取内容列表 |
| GET  | `/api/contents/{id}` | 获取内容详情 |

---

### 平台适配

| 方法   | 路径              | 说明                |
| ---- | --------------- | ----------------- |
| POST | `/api/adapt`    | 规则模板适配            |
| POST | `/api/adapt/ai` | AI 智能适配，失败时自动规则兜底 |

---

### 发布管理

| 方法   | 路径                             | 说明       |
| ---- | ------------------------------ | -------- |
| POST | `/api/publish`                 | 通用发布接口   |
| POST | `/api/publish/mock`            | 模拟发布接口   |
| GET  | `/api/publish/tasks`           | 获取发布任务列表 |
| GET  | `/api/publish/tasks/{task_id}` | 获取发布任务详情 |

---

### 平台配置

| 方法     | 路径                                 | 说明        |
| ------ | ---------------------------------- | --------- |
| POST   | `/api/platform-configs`            | 新增或更新平台配置 |
| GET    | `/api/platform-configs`            | 获取平台配置列表  |
| GET    | `/api/platform-configs/{platform}` | 获取指定平台配置  |
| DELETE | `/api/platform-configs/{platform}` | 删除指定平台配置  |

---

### 微信公众号

| 方法   | 路径                             | 说明         |
| ---- | ------------------------------ | ---------- |
| POST | `/api/wechat/upload-cover`     | 上传微信公众号封面图 |
| GET  | `/api/wechat/draft/{media_id}` | 查询微信公众号草稿  |

---

## 十、演示流程

建议 Demo 按如下顺序演示：

1. 打开前端页面；
2. 新建一篇原始内容；
3. 进入内容详情页；
4. 选择微信公众号、知乎、B站、小红书；
5. 点击“规则模板适配”，展示模板生成效果；
6. 点击“AI 智能适配”，展示 DeepSeek 生成效果；
7. 对微信公众号内容选择 official 发布；
8. 系统创建微信公众号草稿并返回 `wechat_draft_media_id`；
9. 在发布记录中点击“查看微信草稿”；
10. 查看微信草稿标题、正文、封面和预览链接；
11. 点击微信预览链接，展示微信侧草稿页面；
12. 展示平台配置页，说明平台账号配置和后续多用户扩展能力。

---

## 十一、当前实现状态

| 功能                        | 状态              |
| ------------------------- | --------------- |
| FastAPI 后端初始化             | 已完成             |
| MySQL 数据库连接               | 已完成             |
| 内容管理 API                  | 已完成             |
| 规则模板平台适配                  | 已完成             |
| DeepSeek AI 智能适配          | 已完成             |
| LlamaIndex 平台画像知识库        | 已完成             |
| React 前端页面                | 已完成             |
| 多发布模式                     | 已完成             |
| 平台账号配置                    | 已完成             |
| 微信公众号封面上传                 | 已完成             |
| 微信公众号草稿创建                 | 已完成             |
| 微信公众号草稿查询与预览              | 已完成             |
| 小红书 / 知乎 / B站 official 发布 | 未实现，当前采用半自动辅助发布 |
| Celery + Redis 异步任务       | 后续扩展            |
| Docker 部署                 | 后续扩展            |

---

## 十二、原创功能说明

本项目主要原创实现以下功能：

1. 统一内容模型设计
   将创作者输入内容抽象为统一内容模型，为多平台适配和发布流程提供基础。

2. 多平台 Adapter 适配架构
   为微信公众号、知乎、B站、小红书分别设计独立适配器，支持后续扩展更多平台。

3. 规则模板 + AI 智能适配混合策略
   系统优先支持 AI 生成，同时保留规则模板兜底，提升系统稳定性。

4. 平台画像知识库增强 Prompt
   将不同平台风格整理为 Markdown 平台画像，通过 LlamaIndex 加载并注入 AI Prompt。

5. 混合发布引擎
   设计 mock、assisted、official 三种发布模式，根据平台能力选择不同发布方式。

6. 平台账号配置层
   支持保存平台 AppID、AppSecret、封面 media_id 等配置，并预留 user_id 字段，便于扩展多用户平台绑定。

7. 微信公众号 official 接入
   实现微信公众号封面上传、草稿创建、草稿查询和微信预览链接展示。

---

## 十三、第三方依赖说明

本项目使用以下第三方库和框架：

### 后端

* FastAPI：构建后端 API 服务；
* Uvicorn：运行 ASGI 服务；
* SQLAlchemy：数据库 ORM；
* PyMySQL：连接 MySQL 数据库；
* Pydantic：请求与响应数据校验；
* Requests：调用微信公众号官方接口；
* OpenAI Python SDK：以兼容方式调用 DeepSeek API；
* LlamaIndex：加载和管理平台画像知识库；
* python-multipart：支持文件上传。

### 前端

* React：构建前端页面；
* Vite：前端构建工具；
* React Router：前端路由管理；
* Axios：请求后端接口；
* Ant Design：前端 UI 组件库；
* Ant Design Icons：图标组件。

---

## 十四、安全说明

* 真实 API Key 不提交到 GitHub；
* `.env` 文件不提交；
* 微信公众号 AppSecret 不在接口响应中明文返回；
* 当前 Demo 使用默认 `user_id=1`，后续可扩展登录系统；
* official 发布当前采用“创建草稿，不直接群发”的方式，避免误发风险。

---

## 十五、后续扩展计划

后续可继续扩展：

1. 用户登录与权限系统
   支持多用户注册、登录和平台账号隔离。

2. OAuth 平台授权
   支持通过 OAuth 绑定不同平台账号。

3. Celery + Redis 异步任务队列
   将 AI 适配、批量发布、官方发布等耗时任务迁移到后台执行，支持任务轮询、失败重试和定时发布。

4. Docker 一键部署
   提供前后端、MySQL、Redis 的容器化部署方案。

5. 更多平台 official API 接入
   继续扩展 B站、小红书、知乎等平台的官方发布能力。

6. 内容质量检测
   增加敏感词检测、标题质量评分、平台规范检查等能力。

7. 定时发布
   支持用户设置发布时间，由系统自动完成发布任务。

---

## 十六、Demo 视频

Demo 视频链接：[ContentFlow 多平台智能内容发布工具 Demo](https://www.bilibili.com/video/BV13DVS6bEc3/)

---

## 十七、项目说明

本项目为比赛实战项目，核心功能均围绕“多平台内容发布工具”题目独立设计和实现。项目持续通过 Git 分支、Commit 和 Pull Request 方式进行迭代开发。
