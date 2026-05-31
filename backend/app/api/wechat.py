from fastapi import APIRouter, Depends, File, UploadFile
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.services.platform_config_service import (
    DEFAULT_USER_ID,
    get_platform_config,
)

from app.services.wechat_service import (
    upload_wechat_cover_image,
    get_wechat_draft,
)

router = APIRouter(prefix="/api/wechat", tags=["微信公众号"])


@router.post("/upload-cover", summary="上传微信公众号封面图并保存 media_id")
async def upload_wechat_cover_api(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    config = get_platform_config(
        db=db,
        platform="wechat",
        user_id=DEFAULT_USER_ID,
    )

    file_bytes = await file.read()

    result = upload_wechat_cover_image(
        config=config,
        file_bytes=file_bytes,
        filename=file.filename or "cover.jpg",
    )

    config_json = config.config_json or {}
    config_json["default_cover_media_id"] = result["media_id"]

    config.config_json = config_json
    db.commit()
    db.refresh(config)

    return {
        "message": "微信公众号封面上传成功",
        "media_id": result["media_id"],
        "url": result.get("url"),
        "saved_config_json": config.config_json
    }

@router.get("/draft/{media_id}", summary="查询微信公众号草稿")
def get_wechat_draft_api(
    media_id: str,
    db: Session = Depends(get_db)
):
    config = get_platform_config(
        db=db,
        platform="wechat",
        user_id=DEFAULT_USER_ID,
    )

    return get_wechat_draft(
        config=config,
        media_id=media_id,
    )