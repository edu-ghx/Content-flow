from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.platform_config import (
    PlatformConfigResponse,
    PlatformConfigUpsert,
)
from app.services.platform_config_service import (
    upsert_platform_config,
    list_platform_configs,
    get_platform_config_response,
    delete_platform_config,
)


router = APIRouter(prefix="/api/platform-configs", tags=["平台配置"])


@router.post("", response_model=PlatformConfigResponse, summary="新增或更新平台配置")
def upsert_platform_config_api(
    config_in: PlatformConfigUpsert,
    db: Session = Depends(get_db)
):
    return upsert_platform_config(db=db, config_in=config_in)


@router.get("", response_model=List[PlatformConfigResponse], summary="获取平台配置列表")
def list_platform_configs_api(db: Session = Depends(get_db)):
    return list_platform_configs(db=db)


@router.get("/{platform}", response_model=PlatformConfigResponse, summary="获取指定平台配置")
def get_platform_config_api(platform: str, db: Session = Depends(get_db)):
    return get_platform_config_response(db=db, platform=platform)


@router.delete("/{platform}", summary="删除指定平台配置")
def delete_platform_config_api(platform: str, db: Session = Depends(get_db)):
    return delete_platform_config(db=db, platform=platform)