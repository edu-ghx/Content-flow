from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class ContentCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=255, description="原始内容标题")
    body: str = Field(..., min_length=1, description="原始内容正文")
    tags: Optional[str] = Field(default=None, max_length=500, description="标签，多个标签用逗号分隔")


class ContentUpdate(BaseModel):
    title: Optional[str] = Field(default=None, min_length=1, max_length=255)
    body: Optional[str] = Field(default=None, min_length=1)
    tags: Optional[str] = Field(default=None, max_length=500)
    status: Optional[str] = Field(default=None, max_length=50)


class ContentResponse(BaseModel):
    id: int
    title: str
    body: str
    tags: Optional[str] = None
    status: str
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True