from sqlalchemy import Column, BigInteger, String, Text, DateTime
from sqlalchemy.sql import func

from app.core.database import Base


class Content(Base):
    __tablename__ = "content"

    id = Column(BigInteger, primary_key=True, index=True, autoincrement=True)

    title = Column(String(255), nullable=False)
    body = Column(Text, nullable=False)
    tags = Column(String(500), nullable=True)

    status = Column(String(50), nullable=False, default="draft")

    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())