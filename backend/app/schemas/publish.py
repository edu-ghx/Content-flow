from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class MockPublishRequest(BaseModel):
    platform_content_id: int = Field(..., description="平台适配内容ID")


class PublishRequest(BaseModel):
    platform_content_id: int = Field(..., description="平台适配内容ID")
    publish_mode: str = Field(
        default="mock",
        description="发布模式：mock=模拟发布，assisted=半自动发布，official=官方API发布"
    )


class PublishTaskResponse(BaseModel):
    id: int
    content_id: int
    platform_content_id: int
    platform: str
    status: str
    publish_type: str
    result_url: Optional[str] = None
    error_msg: Optional[str] = None
    created_at: datetime
    finished_at: Optional[datetime] = None

    class Config:
        from_attributes = True