from typing import List, Optional

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.publish import MockPublishRequest, PublishRequest, PublishTaskResponse
from app.services.publish_service import (
    mock_publish,
    publish_content,
    list_publish_tasks,
    get_publish_task,
)

router = APIRouter(prefix="/api/publish", tags=["发布管理"])


@router.post("/mock", response_model=PublishTaskResponse, summary="模拟发布平台内容")
def mock_publish_api(request: MockPublishRequest, db: Session = Depends(get_db)):
    return mock_publish(
        db=db,
        platform_content_id=request.platform_content_id
    )

@router.post("", response_model=PublishTaskResponse, summary="发布平台内容")
def publish_content_api(request: PublishRequest, db: Session = Depends(get_db)):
    return publish_content(
        db=db,
        platform_content_id=request.platform_content_id,
        publish_mode=request.publish_mode,
    )

@router.get("/tasks", response_model=List[PublishTaskResponse], summary="获取发布任务列表")
def list_publish_tasks_api(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=20, ge=1, le=100),
    platform: Optional[str] = Query(default=None),
    db: Session = Depends(get_db)
):
    return list_publish_tasks(
        db=db,
        skip=skip,
        limit=limit,
        platform=platform
    )


@router.get("/tasks/{task_id}", response_model=PublishTaskResponse, summary="获取发布任务详情")
def get_publish_task_api(task_id: int, db: Session = Depends(get_db)):
    return get_publish_task(db=db, task_id=task_id)