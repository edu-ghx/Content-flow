from typing import Dict, List

from app.adapters.base import BaseAdapter


class WeChatAdapter(BaseAdapter):
    platform = "wechat"
    style = "正式、结构化、适合长文阅读"

    def adapt(self, title: str, body: str, tags: List[str]) -> Dict:
        normalized_tags = self.normalize_tags(tags, limit=3)

        adapted_body = (
            f"# {title}\n\n"
            f"## 引言\n\n"
            f"{body}\n\n"
            f"## 总结\n\n"
            f"以上内容围绕「{title}」进行了整理，希望能为你提供一些参考。\n\n"
            f"如果你觉得本文有帮助，欢迎关注、转发和收藏。"
        )

        return {
            "platform": self.platform,
            "adapted_title": title[:64],
            "adapted_body": adapted_body,
            "adapted_tags": ",".join(normalized_tags),
            "style": self.style,
            "style_score": 85
        }