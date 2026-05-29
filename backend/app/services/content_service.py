from typing import List, Optional

from sqlalchemy.orm import Session

from app.models.content import Content
from app.schemas.content import ContentCreate, ContentUpdate


def create_content(db: Session, content_in: ContentCreate) -> Content:
    content = Content(
        title=content_in.title,
        body=content_in.body,
        tags=content_in.tags,
        status="draft"
    )

    db.add(content)
    db.commit()
    db.refresh(content)

    return content


def get_content(db: Session, content_id: int) -> Optional[Content]:
    return db.query(Content).filter(Content.id == content_id).first()


def list_contents(db: Session, skip: int = 0, limit: int = 20) -> List[Content]:
    return (
        db.query(Content)
        .order_by(Content.created_at.desc())
        .offset(skip)
        .limit(limit)
        .all()
    )


def update_content(db: Session, content_id: int, content_in: ContentUpdate) -> Optional[Content]:
    content = get_content(db, content_id)

    if content is None:
        return None

    update_data = content_in.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(content, field, value)

    db.commit()
    db.refresh(content)

    return content


def delete_content(db: Session, content_id: int) -> bool:
    content = get_content(db, content_id)

    if content is None:
        return False

    db.delete(content)
    db.commit()

    return True