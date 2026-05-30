from datetime import datetime
from typing import Any, Dict, Optional

from pydantic import BaseModel, Field


class PlatformConfigUpsert(BaseModel):
    platform: str = Field(..., description="平台标识：wechat / zhihu / bilibili / xiaohongshu")
    app_id: Optional[str] = Field(default=None, description="平台 AppID")
    app_secret: Optional[str] = Field(default=None, description="平台 AppSecret")
    access_token: Optional[str] = Field(default=None, description="访问令牌")
    refresh_token: Optional[str] = Field(default=None, description="刷新令牌")
    config_json: Optional[Dict[str, Any]] = Field(default=None, description="额外配置")
    status: str = Field(default="enabled", description="enabled / disabled")


class PlatformConfigResponse(BaseModel):
    id: int
    user_id: int
    platform: str
    app_id: Optional[str] = None

    # 注意：响应里不返回 app_secret 明文
    has_app_secret: bool = False
    has_access_token: bool = False
    has_refresh_token: bool = False

    config_json: Optional[Dict[str, Any]] = None
    status: str
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True