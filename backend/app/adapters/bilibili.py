from typing import Dict, List

from app.adapters.base import BaseAdapter


class BilibiliAdapter(BaseAdapter):
    platform = "bilibili"
    style = "视频简介、吸引点击、互动引导"

    def adapt(self, title: str, body: str, tags: List[str]) -> Dict:
        normalized_tags = self.normalize_tags(tags, limit=10)

        adapted_title = f"别再忽略了！{title}"
        adapted_body = (
            f"本期内容主要聊聊：{title}\n\n"
            f"{body[:300]}\n\n"
            f"如果你觉得有帮助，欢迎点赞、投币、收藏，也可以在评论区分享你的看法。"
        )

        return {
            "platform": self.platform,
            "adapted_title": adapted_title[:80],
            "adapted_body": adapted_body,
            "adapted_tags": ",".join(normalized_tags),
            "style": self.style,
            "style_score": 80
        }