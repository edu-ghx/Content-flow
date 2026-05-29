from typing import Dict, List

from app.adapters.base import BaseAdapter


class XiaohongshuAdapter(BaseAdapter):
    platform = "xiaohongshu"
    style = "口语化、种草感、短内容、标签化表达"

    def adapt(self, title: str, body: str, tags: List[str]) -> Dict:
        normalized_tags = self.normalize_tags(tags, limit=8)
        xhs_tags = " ".join([f"#{tag}" for tag in normalized_tags])

        adapted_title = f"{title}✨"

        adapted_body = (
            f"今天想和大家分享一下：{title}～\n\n"
            f"{body[:500]}\n\n"
            f"✅ 建议收藏起来慢慢看\n"
            f"✅ 也可以分享给需要的朋友\n\n"
            f"{xhs_tags}"
        )

        return {
            "platform": self.platform,
            "adapted_title": adapted_title[:20],
            "adapted_body": adapted_body,
            "adapted_tags": xhs_tags,
            "style": self.style,
            "style_score": 88
        }