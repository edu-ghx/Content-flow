from app.models.platform_content import PlatformContent
from app.publishers.base import BasePublisher


PLATFORM_PUBLISH_URLS = {
    "wechat": "https://mp.weixin.qq.com/",
    "zhihu": "https://www.zhihu.com/",
    "bilibili": "https://member.bilibili.com/platform/upload/video/frame",
    "xiaohongshu": "https://creator.xiaohongshu.com/",
}


class AssistedPublisher(BasePublisher):
    publish_type = "assisted"

    def publish(self, platform_content: PlatformContent) -> dict:
        publish_url = PLATFORM_PUBLISH_URLS.get(
            platform_content.platform,
            "https://www.baidu.com"
        )

        result_url = (
            f"{publish_url}?content_id={platform_content.id}"
        )

        return {
            "status": "success",
            "publish_type": self.publish_type,
            "result_url": result_url,
            "error_msg": None,
        }