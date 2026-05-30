from sqlalchemy import Column, BigInteger, String, DateTime, JSON, Index
from sqlalchemy.sql import func

from app.core.database import Base


class PlatformConfig(Base):
    __tablename__ = "platform_config"

    id = Column(BigInteger, primary_key=True, index=True, autoincrement=True)

    # 当前 Demo 先固定 user_id=1，后续接登录系统后改成真实用户 ID
    user_id = Column(BigInteger, nullable=False, default=1, index=True)

    # 平台标识：wechat / zhihu / bilibili / xiaohongshu
    platform = Column(String(50), nullable=False, index=True)

    # 平台应用配置
    app_id = Column(String(255), nullable=True)
    app_secret = Column(String(500), nullable=True)

    # 授权 token，部分平台会用到
    access_token = Column(String(1000), nullable=True)
    refresh_token = Column(String(1000), nullable=True)

    # 额外配置，例如公众号封面 media_id、作者名、默认发布模式等
    config_json = Column(JSON, nullable=True)

    # enabled / disabled
    status = Column(String(50), nullable=False, default="enabled")

    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())


Index(
    "idx_platform_config_user_platform",
    PlatformConfig.user_id,
    PlatformConfig.platform,
    unique=True
)