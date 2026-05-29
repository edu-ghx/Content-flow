from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel, Field


class AdaptRequest(BaseModel):
    content_id: int = Field(..., description="原始内容ID")
    platforms: List[str] = Field(..., min_length=1, description="目标平台列表")


class PlatformContentResponse(BaseModel):
    id: int
    content_id: int
    platform: str
    adapted_title: str
    adapted_body: str
    adapted_tags: Optional[str] = None
    style: Optional[str] = None
    style_score: int
    created_at: datetime

    class Config:
        from_attributes = True