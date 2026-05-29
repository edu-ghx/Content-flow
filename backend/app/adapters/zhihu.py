from typing import Dict, List

from app.adapters.base import BaseAdapter


class ZhihuAdapter(BaseAdapter):
    platform = "zhihu"
    style = "理性、分析型、问答感"

    def adapt(self, title: str, body: str, tags: List[str]) -> Dict:
        normalized_tags = self.normalize_tags(tags, limit=5)

        adapted_title = title
        if not adapted_title.endswith("？") and not adapted_title.endswith("?"):
            adapted_title = f"{adapted_title}？"

        adapted_body = (
            f"这个问题可以从以下几个角度来看。\n\n"
            f"## 一、核心观点\n\n"
            f"{body}\n\n"
            f"## 二、为什么这件事重要\n\n"
            f"很多时候，我们不是缺少信息，而是缺少对信息的整理和判断。"
            f"因此，在讨论「{title}」时，需要结合实际场景进行分析。\n\n"
            f"## 三、总结\n\n"
            f"总体来说，关键在于明确目标、拆解问题，并在实践中不断调整。"
        )

        return {
            "platform": self.platform,
            "adapted_title": adapted_title[:100],
            "adapted_body": adapted_body,
            "adapted_tags": ",".join(normalized_tags),
            "style": self.style,
            "style_score": 82
        }