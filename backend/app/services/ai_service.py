import json
from typing import Dict, List

from openai import OpenAI

from app.core.config import settings
from app.services.llamaindex_profile_service import get_platform_profile_by_llamaindex

PLATFORM_PROFILES = {
    "wechat": {
        "name": "微信公众号",
        "style": "正式、结构化、适合长文阅读",
        "title_rule": "标题稳重、有信息量，适合图文文章",
        "body_rule": "正文需要结构清晰，可以有小标题，表达相对正式",
        "tag_rule": "标签数量较少，偏关键词",
        "title_max_length": 64,
    },
    "zhihu": {
        "name": "知乎",
        "style": "理性、分析型、问答感",
        "title_rule": "标题可以带问题感，突出分析价值",
        "body_rule": "正文应有观点、有分析、有总结，避免过度营销",
        "tag_rule": "标签偏专业话题",
        "title_max_length": 100,
    },
    "bilibili": {
        "name": "B站",
        "style": "视频简介、吸引点击、互动引导",
        "title_rule": "标题更有点击吸引力，但不要夸张失真",
        "body_rule": "正文适合视频简介，需要概括内容并引导互动",
        "tag_rule": "标签适合视频分发",
        "title_max_length": 80,
    },
    "xiaohongshu": {
        "name": "小红书",
        "style": "口语化、种草感、短内容、标签化表达",
        "title_rule": "标题短、有情绪、有吸引力，可适当使用 emoji",
        "body_rule": "正文口语化、分点表达、适合收藏，可加入轻量 emoji",
        "tag_rule": "标签使用 #话题 形式",
        "title_max_length": 20,
    },
}


def build_ai_prompt(title: str, body: str, tags: List[str], platform: str) -> str:
    profile = PLATFORM_PROFILES.get(platform)

    if profile is None:
        raise ValueError(f"暂不支持平台：{platform}")

    tags_text = "、".join(tags) if tags else "无"
    platform_profile_text = get_platform_profile_by_llamaindex(platform)

    return f"""
你是一个专业的新媒体内容运营助手。请根据目标平台的内容风格，将用户的原始内容改写成适合发布的版本。

以下是通过 LlamaIndex 平台画像知识库检索得到的目标平台规则，请优先参考：

【平台画像知识】
{platform_profile_text}

【目标平台基础信息】
目标平台：{profile["name"]}
平台风格：{profile["style"]}
标题要求：{profile["title_rule"]}
正文要求：{profile["body_rule"]}
标签要求：{profile["tag_rule"]}
标题最大长度：{profile["title_max_length"]} 字以内

【原始内容】
原始标题：
{title}

原始正文：
{body}

原始标签：
{tags_text}

【输出要求】
请严格输出 JSON，不要输出任何解释文字，不要使用 Markdown 代码块。
JSON 格式如下：
{{
  "adapted_title": "适配后的标题",
  "adapted_body": "适配后的正文",
  "adapted_tags": "适配后的标签字符串",
  "style": "{profile["style"]}",
  "style_score": 0到100之间的整数
}}
"""


def extract_json(text: str) -> Dict:
    """
    尽量从大模型输出中解析 JSON。
    即使模型误加了 ```json，也尽量处理。
    """
    cleaned = text.strip()

    if cleaned.startswith("```json"):
        cleaned = cleaned.removeprefix("```json").strip()

    if cleaned.startswith("```"):
        cleaned = cleaned.removeprefix("```").strip()

    if cleaned.endswith("```"):
        cleaned = cleaned.removesuffix("```").strip()

    return json.loads(cleaned)


def adapt_with_ai(title: str, body: str, tags: List[str], platform: str) -> Dict:
    if not settings.AI_ENABLE:
        raise RuntimeError("AI_ENABLE=false，当前未启用 AI 适配")

    if not settings.AI_API_KEY:
        raise RuntimeError("缺少 AI_API_KEY")

    client = OpenAI(
        api_key=settings.AI_API_KEY,
        base_url=settings.AI_BASE_URL or None,
    )

    prompt = build_ai_prompt(
        title=title,
        body=body,
        tags=tags,
        platform=platform
    )

    response = client.chat.completions.create(
        model=settings.AI_MODEL,
        messages=[
            {
                "role": "system",
                "content": "你是一个专业的新媒体多平台内容适配助手，只输出合法 JSON。"
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.7,
    )

    content = response.choices[0].message.content
    result = extract_json(content)

    return {
        "platform": platform,
        "adapted_title": result.get("adapted_title", title),
        "adapted_body": result.get("adapted_body", body),
        "adapted_tags": result.get("adapted_tags", ",".join(tags)),
        "style": result.get("style", PLATFORM_PROFILES[platform]["style"]),
        "style_score": int(result.get("style_score", 90)),
    }