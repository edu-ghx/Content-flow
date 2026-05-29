from typing import List

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.content import ContentCreate, ContentUpdate, ContentResponse
from app.services import content_service


router = APIRouter(prefix="/api/contents", tags=["内容管理"])


@router.post("", response_model=ContentResponse, summary="创建原始内容")
def create_content(content_in: ContentCreate, db: Session = Depends(get_db)):
    return content_service.create_content(db, content_in)


@router.get("", response_model=List[ContentResponse], summary="获取内容列表")
def list_contents(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=20, ge=1, le=100),
    db: Session = Depends(get_db)
):
    return content_service.list_contents(db, skip=skip, limit=limit)


@router.get("/{content_id}", response_model=ContentResponse, summary="获取内容详情")
def get_content(content_id: int, db: Session = Depends(get_db)):
    content = content_service.get_content(db, content_id)

    if content is None:
        raise HTTPException(status_code=404, detail="内容不存在")

    return content


@router.put("/{content_id}", response_model=ContentResponse, summary="更新内容")
def update_content(
    content_id: int,
    content_in: ContentUpdate,
    db: Session = Depends(get_db)
):
    content = content_service.update_content(db, content_id, content_in)

    if content is None:
        raise HTTPException(status_code=404, detail="内容不存在")

    return content


@router.delete("/{content_id}", summary="删除内容")
def delete_content(content_id: int, db: Session = Depends(get_db)):
    success = content_service.delete_content(db, content_id)

    if not success:
        raise HTTPException(status_code=404, detail="内容不存在")

    return {
        "message": "删除成功"
    }