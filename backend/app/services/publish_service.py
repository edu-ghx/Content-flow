from datetime import datetime
from typing import List, Optional

from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.platform_content import PlatformContent
from app.models.publish_task import PublishTask
from app.publishers.mock import MockPublisher
from app.publishers import get_publisher

from app.publishers.official import OfficialPublisher

def mock_publish(db: Session, platform_content_id: int) -> PublishTask:
    platform_content = (
        db.query(PlatformContent)
        .filter(PlatformContent.id == platform_content_id)
        .first()
    )

    if platform_content is None:
        raise HTTPException(status_code=404, detail="平台适配内容不存在")

    task = PublishTask(
        content_id=platform_content.content_id,
        platform_content_id=platform_content.id,
        platform=platform_content.platform,
        status="pending",
        publish_type="mock"
    )

    db.add(task)
    db.commit()
    db.refresh(task)

    publisher = MockPublisher()

    try:
        result = publisher.publish(platform_content)

        task.status = result["status"]
        task.publish_type = result["publish_type"]
        task.result_url = result["result_url"]
        task.error_msg = result["error_msg"]
        task.finished_at = datetime.now()

    except Exception as exc:
        task.status = "failed"
        task.error_msg = str(exc)
        task.finished_at = datetime.now()

    db.commit()
    db.refresh(task)

    return task


def list_publish_tasks(
    db: Session,
    skip: int = 0,
    limit: int = 20,
    platform: Optional[str] = None
) -> List[PublishTask]:
    query = db.query(PublishTask)

    if platform:
        query = query.filter(PublishTask.platform == platform)

    return (
        query
        .order_by(PublishTask.created_at.desc())
        .offset(skip)
        .limit(limit)
        .all()
    )


def get_publish_task(db: Session, task_id: int) -> PublishTask:
    task = db.query(PublishTask).filter(PublishTask.id == task_id).first()

    if task is None:
        raise HTTPException(status_code=404, detail="发布任务不存在")

    return task

def publish_content(db: Session, platform_content_id: int, publish_mode: str = "mock") -> PublishTask:
    platform_content = (
        db.query(PlatformContent)
        .filter(PlatformContent.id == platform_content_id)
        .first()
    )

    if platform_content is None:
        raise HTTPException(status_code=404, detail="平台适配内容不存在")
    if publish_mode == "official":
        publisher = OfficialPublisher(db=db)
    else:
        publisher = get_publisher(publish_mode)

    if publisher is None:
        raise HTTPException(status_code=400, detail=f"不支持的发布模式：{publish_mode}")

    task = PublishTask(
        content_id=platform_content.content_id,
        platform_content_id=platform_content.id,
        platform=platform_content.platform,
        status="pending",
        publish_type=publish_mode,
    )

    db.add(task)
    db.commit()
    db.refresh(task)

    try:
        result = publisher.publish(platform_content)

        task.status = result["status"]
        task.publish_type = result["publish_type"]
        task.result_url = result["result_url"]
        task.error_msg = result["error_msg"]
        task.finished_at = datetime.now()

    except Exception as exc:
        task.status = "failed"
        task.error_msg = str(exc)
        task.finished_at = datetime.now()

    db.commit()
    db.refresh(task)

    return task