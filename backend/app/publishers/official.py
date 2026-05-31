from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.platform_content import PlatformContent
from app.publishers.base import BasePublisher
from app.services.platform_config_service import DEFAULT_USER_ID, get_platform_config
from app.services.wechat_service import create_wechat_draft


class OfficialPublisher(BasePublisher):
    publish_type = "official"

    def __init__(self, db: Session | None = None, user_id: int = DEFAULT_USER_ID):
        self.db = db
        self.user_id = user_id

    def publish(self, platform_content: PlatformContent) -> dict:
        if self.db is None:
            raise HTTPException(status_code=500, detail="OfficialPublisher 缺少数据库会话")

        if platform_content.platform == "wechat":
            config = get_platform_config(
                db=self.db,
                platform="wechat",
                user_id=self.user_id
            )

            if config.status != "enabled":
                raise HTTPException(status_code=400, detail="微信公众号配置未启用")

            return create_wechat_draft(
                platform_content=platform_content,
                config=config
            )

        return {
            "status": "failed",
            "publish_type": self.publish_type,
            "result_url": None,
            "error_msg": (
                f"{platform_content.platform} 官方发布接口尚未配置，"
                "请先完成平台授权和 API 参数配置。"
            ),
        }