from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text

from app.core.config import settings
from app.core.database import get_db, Base, engine
from app.api.content import router as content_router
from app.api.adapt import router as adapt_router
from app.api.publish import router as publish_router
from fastapi.middleware.cors import CORSMiddleware
from app.api.platform_config import router as platform_config_router
from app.api.wechat import router as wechat_router
# 
# 导入模型，确保 SQLAlchemy 能识别表结构
from app.models import Content, PlatformContent, PublishTask, PlatformConfig


app = FastAPI(
    title=settings.APP_NAME,
    description="多平台智能内容发布工具后端接口",
    version=settings.APP_VERSION
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)


app.include_router(content_router)
app.include_router(adapt_router)
app.include_router(publish_router)
app.include_router(platform_config_router)
app.include_router(wechat_router)

@app.get("/")
def root():
    return {
        "message": "ContentFlow API is running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "ok"
    }


@app.get("/db-test")
def db_test(db: Session = Depends(get_db)):
    result = db.execute(text("SELECT 1 AS value"))
    value = result.scalar()
    return {
        "database": "connected",
        "value": value
    }