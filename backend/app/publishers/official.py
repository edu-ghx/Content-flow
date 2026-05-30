from app.models.platform_content import PlatformContent
from app.publishers.base import BasePublisher


class OfficialPublisher(BasePublisher):
    publish_type = "official"

    def publish(self, platform_content: PlatformContent) -> dict:
        return {
            "status": "failed",
            "publish_type": self.publish_type,
            "result_url": None,
            "error_msg": (
                f"{platform_content.platform} 官方发布接口尚未配置，"
                "请先完成平台授权和 API 参数配置。"
            ),
        }