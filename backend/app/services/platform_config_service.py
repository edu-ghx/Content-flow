from typing import List, Optional

from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.platform_config import PlatformConfig
from app.schemas.platform_config import PlatformConfigUpsert


DEFAULT_USER_ID = 1


def _to_response_dict(config: PlatformConfig) -> dict:
    return {
        "id": config.id,
        "user_id": config.user_id,
        "platform": config.platform,
        "app_id": config.app_id,
        "has_app_secret": bool(config.app_secret),
        "has_access_token": bool(config.access_token),
        "has_refresh_token": bool(config.refresh_token),
        "config_json": config.config_json,
        "status": config.status,
        "created_at": config.created_at,
        "updated_at": config.updated_at,
    }


def upsert_platform_config(
    db: Session,
    config_in: PlatformConfigUpsert,
    user_id: int = DEFAULT_USER_ID
) -> dict:
    config = (
        db.query(PlatformConfig)
        .filter(
            PlatformConfig.user_id == user_id,
            PlatformConfig.platform == config_in.platform
        )
        .first()
    )

    if config is None:
        config = PlatformConfig(
            user_id=user_id,
            platform=config_in.platform,
        )
        db.add(config)

    config.app_id = config_in.app_id
    config.app_secret = config_in.app_secret
    config.access_token = config_in.access_token
    config.refresh_token = config_in.refresh_token
    config.config_json = config_in.config_json
    config.status = config_in.status

    db.commit()
    db.refresh(config)

    return _to_response_dict(config)


def list_platform_configs(
    db: Session,
    user_id: int = DEFAULT_USER_ID
) -> List[dict]:
    configs = (
        db.query(PlatformConfig)
        .filter(PlatformConfig.user_id == user_id)
        .order_by(PlatformConfig.created_at.desc())
        .all()
    )

    return [_to_response_dict(config) for config in configs]


def get_platform_config(
    db: Session,
    platform: str,
    user_id: int = DEFAULT_USER_ID
) -> PlatformConfig:
    config = (
        db.query(PlatformConfig)
        .filter(
            PlatformConfig.user_id == user_id,
            PlatformConfig.platform == platform
        )
        .first()
    )

    if config is None:
        raise HTTPException(status_code=404, detail=f"平台配置不存在：{platform}")

    return config


def get_platform_config_response(
    db: Session,
    platform: str,
    user_id: int = DEFAULT_USER_ID
) -> dict:
    config = get_platform_config(db=db, platform=platform, user_id=user_id)
    return _to_response_dict(config)


def delete_platform_config(
    db: Session,
    platform: str,
    user_id: int = DEFAULT_USER_ID
) -> dict:
    config = get_platform_config(db=db, platform=platform, user_id=user_id)

    db.delete(config)
    db.commit()

    return {
        "message": "平台配置已删除",
        "platform": platform
    }