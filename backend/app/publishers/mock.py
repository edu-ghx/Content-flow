from app.models.platform_content import PlatformContent
from app.publishers.base import BasePublisher


class MockPublisher(BasePublisher):
    publish_type = "mock"

    def publish(self, platform_content: PlatformContent) -> dict:
        mock_url = (
            f"https://mock.contentflow.local/"
            f"{platform_content.platform}/"
            f"{platform_content.id}"
        )

        return {
            "status": "success",
            "publish_type": self.publish_type,
            "result_url": mock_url,
            "error_msg": None,
        }