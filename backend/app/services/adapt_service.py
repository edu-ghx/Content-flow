from typing import List

from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.adapters import get_adapter
from app.models.content import Content
from app.models.platform_content import PlatformContent
from app.services.ai_service import adapt_with_ai


def split_tags(tags: str | None) -> List[str]:
    if not tags:
        return []

    normalized = tags.replace("，", ",")
    return [tag.strip() for tag in normalized.split(",") if tag.strip()]


def adapt_content(db: Session, content_id: int, platforms: List[str]) -> List[PlatformContent]:
    content = db.query(Content).filter(Content.id == content_id).first()

    if content is None:
        raise HTTPException(status_code=404, detail="原始内容不存在")

    tags = split_tags(content.tags)

    results = []

    for platform in platforms:
        adapter = get_adapter(platform)

        if adapter is None:
            raise HTTPException(status_code=400, detail=f"暂不支持平台：{platform}")

        adapted = adapter.adapt(
            title=content.title,
            body=content.body,
            tags=tags
        )

        platform_content = db.query(PlatformContent).filter(
            PlatformContent.content_id == content.id,
            PlatformContent.platform == adapted["platform"]
        ).first()

        if platform_content:
            platform_content.adapted_title = adapted["adapted_title"]
            platform_content.adapted_body = adapted["adapted_body"]
            platform_content.adapted_tags = adapted["adapted_tags"]
            platform_content.style = adapted["style"]
            platform_content.style_score = adapted["style_score"]
        else:
            platform_content = PlatformContent(
                content_id=content.id,
                platform=adapted["platform"],
                adapted_title=adapted["adapted_title"],
                adapted_body=adapted["adapted_body"],
                adapted_tags=adapted["adapted_tags"],
                style=adapted["style"],
                style_score=adapted["style_score"]
            )
            db.add(platform_content)

        results.append(platform_content)

    db.commit()

    for item in results:
        db.refresh(item)

    return results

def adapt_content_with_ai(db: Session, content_id: int, platforms: List[str]) -> List[PlatformContent]:
    content = db.query(Content).filter(Content.id == content_id).first()

    if content is None:
        raise HTTPException(status_code=404, detail="原始内容不存在")

    tags = split_tags(content.tags)
    results = []

    for platform in platforms:
        adapter = get_adapter(platform)

        if adapter is None:
            raise HTTPException(status_code=400, detail=f"暂不支持平台：{platform}")

        try:
            adapted = adapt_with_ai(
                title=content.title,
                body=content.body,
                tags=tags,
                platform=platform
            )
        except Exception as exc:
            print(f"[AI_ADAPT_ERROR] platform={platform}, error={repr(exc)}")
            # AI 失败时，自动回退到规则模板
            adapted = adapter.adapt(
                title=content.title,
                body=content.body,
                tags=tags
            )

            adapted["style"] = f'{adapted["style"]}（规则模板兜底）'

        platform_content = PlatformContent(
            content_id=content.id,
            platform=adapted["platform"],
            adapted_title=adapted["adapted_title"],
            adapted_body=adapted["adapted_body"],
            adapted_tags=adapted["adapted_tags"],
            style=adapted["style"],
            style_score=adapted["style_score"]
        )

        db.add(platform_content)
        results.append(platform_content)

    db.commit()

    for item in results:
        db.refresh(item)

    return results