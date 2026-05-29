from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text

from app.core.config import settings
from app.core.database import get_db

app = FastAPI(
    title="ContentFlow API",
    description="多平台智能内容发布工具后端接口",
    version="0.1.0"
)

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