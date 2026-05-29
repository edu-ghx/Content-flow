# ContentFlow 多平台智能内容发布工具

## 项目简介

ContentFlow 是一个面向内容创作者的多平台智能内容发布工具。用户输入一份原始内容后，系统可以根据微信公众号、知乎、B站、小红书等平台的内容风格，自动生成适配版本，并支持官方发布、半自动发布和模拟发布等多种发布模式。

## 技术栈

- 前端：React
- 后端：Python FastAPI
- 数据库：MySQL
- AI 编排：LlamaIndex
- 文本处理：markdown、BeautifulSoup
- 异步任务：Celery + Redis
- 部署：Docker

## 当前进度

- [x] FastAPI 后端初始化
- [x] MySQL 数据库连接
- [ ] 内容管理 API
- [ ] 平台适配模块
- [ ] React 前端页面
- [ ] AI 内容适配
- [ ] 发布任务队列
- [ ] Demo 视频

## 原创功能说明

本项目主要原创实现以下功能：

1. 统一内容模型设计
2. 多平台内容适配器
3. 混合发布引擎
4. 发布任务记录与状态管理
5. 基于平台画像的 AI 内容适配流程

## 第三方依赖说明

本项目使用 FastAPI、SQLAlchemy、PyMySQL、React、LlamaIndex、Celery、Redis、Docker 等第三方库和框架，均用于基础 Web 服务、数据库连接、异步任务和前端构建。