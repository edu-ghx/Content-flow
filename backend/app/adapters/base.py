from abc import ABC, abstractmethod
from typing import Dict, List


class BaseAdapter(ABC):
    platform: str
    style: str

    @abstractmethod
    def adapt(self, title: str, body: str, tags: List[str]) -> Dict:
        pass

    def normalize_tags(self, tags: List[str], limit: int = 5) -> List[str]:
        cleaned_tags = []

        for tag in tags:
            tag = tag.strip()
            if tag and tag not in cleaned_tags:
                cleaned_tags.append(tag)

        return cleaned_tags[:limit]