from app.publishers.mock import MockPublisher
from app.publishers.assisted import AssistedPublisher
from app.publishers.official import OfficialPublisher


PUBLISHERS = {
    "mock": MockPublisher(),
    "assisted": AssistedPublisher(),
    "official": OfficialPublisher(),
}


def get_publisher(publish_mode: str):
    return PUBLISHERS.get(publish_mode)