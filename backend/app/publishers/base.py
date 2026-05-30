from abc import ABC, abstractmethod

from app.models.platform_content import PlatformContent


class BasePublisher(ABC):
    publish_type: str

    @abstractmethod
    def publish(self, platform_content: PlatformContent) -> dict:
        pass