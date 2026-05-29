from sqlalchemy import Column, BigInteger, String, Text, DateTime, ForeignKey, Integer
from sqlalchemy.sql import func

from app.core.database import Base


class PlatformContent(Base):
    __tablename__ = "platform_content"

    id = Column(BigInteger, primary_key=True, index=True, autoincrement=True)

    content_id = Column(BigInteger, ForeignKey("content.id"), nullable=False, index=True)

    platform = Column(String(50), nullable=False, index=True)

    adapted_title = Column(String(255), nullable=False)
    adapted_body = Column(Text, nullable=False)
    adapted_tags = Column(String(500), nullable=True)

    style = Column(String(100), nullable=True)
    style_score = Column(Integer, nullable=False, default=0)

    created_at = Column(DateTime, server_default=func.now())