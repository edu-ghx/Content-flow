from sqlalchemy import Column, BigInteger, String, Text, DateTime, ForeignKey
from sqlalchemy.sql import func

from app.core.database import Base


class PublishTask(Base):
    __tablename__ = "publish_task"

    id = Column(BigInteger, primary_key=True, index=True, autoincrement=True)

    content_id = Column(BigInteger, ForeignKey("content.id"), nullable=False, index=True)
    platform_content_id = Column(BigInteger, ForeignKey("platform_content.id"), nullable=False, index=True)

    platform = Column(String(50), nullable=False, index=True)

    status = Column(String(50), nullable=False, default="pending")
    publish_type = Column(String(50), nullable=False, default="mock")

    result_url = Column(String(500), nullable=True)
    error_msg = Column(Text, nullable=True)

    created_at = Column(DateTime, server_default=func.now())
    finished_at = Column(DateTime, nullable=True)