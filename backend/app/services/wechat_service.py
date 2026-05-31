import requests
import re
from fastapi import HTTPException

from app.models.platform_config import PlatformConfig
from app.models.platform_content import PlatformContent
import json

WECHAT_TOKEN_URL = "https://api.weixin.qq.com/cgi-bin/token"
WECHAT_DRAFT_ADD_URL = "https://api.weixin.qq.com/cgi-bin/draft/add"
WECHAT_MATERIAL_ADD_URL = "https://api.weixin.qq.com/cgi-bin/material/add_material"
WECHAT_DRAFT_GET_URL = "https://api.weixin.qq.com/cgi-bin/draft/get"

def get_wechat_access_token(config: PlatformConfig) -> str:
    """
    使用公众号 AppID / AppSecret 获取 access_token。
    """
    if not config.app_id or not config.app_secret:
        raise HTTPException(
            status_code=400,
            detail="微信公众号 AppID 或 AppSecret 未配置"
        )

    response = requests.get(
        WECHAT_TOKEN_URL,
        params={
            "grant_type": "client_credential",
            "appid": config.app_id,
            "secret": config.app_secret,
        },
        timeout=15,
    )

    data = response.json()

    if "access_token" not in data:
        raise HTTPException(
            status_code=400,
            detail=f"获取微信 access_token 失败：{data}"
        )

    return data["access_token"]


def build_wechat_draft_payload(
    platform_content: PlatformContent,
    config: PlatformConfig
) -> dict:
    """
    将平台适配内容转换为微信公众号草稿 payload。
    第一版尽量使用最小字段，避免触发微信字段长度限制。
    """
    config_json = config.config_json or {}

    default_cover_media_id = config_json.get("default_cover_media_id")
    author = config_json.get("author", "ContentFlow")

    if not default_cover_media_id:
        raise HTTPException(
            status_code=400,
            detail=(
                "微信公众号草稿需要封面素材 media_id。"
                "请先在平台配置 config_json.default_cover_media_id 中填写封面 media_id。"
            )
        )

    html_content = convert_text_to_wechat_html(platform_content.adapted_body)

    title = clean_wechat_text(platform_content.adapted_title, max_length=30)
    author = clean_wechat_text(author, max_length=8)

    payload = {
        "articles": [
            {
                "title": title,
                "author": author,
                "content": html_content,
                "content_source_url": "",
                "thumb_media_id": default_cover_media_id,
                "need_open_comment": 0,
                "only_fans_can_comment": 0
            }
        ]
    }

    print("[WECHAT_DRAFT_PAYLOAD]", payload)

    return payload

def create_wechat_draft(
    platform_content: PlatformContent,
    config: PlatformConfig
) -> dict:
    """
    创建微信公众号草稿。
    """
    access_token = get_wechat_access_token(config)
    payload = build_wechat_draft_payload(platform_content, config)

    response = requests.post(
    WECHAT_DRAFT_ADD_URL,
    params={
        "access_token": access_token
    },
    data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
    headers={
        "Content-Type": "application/json; charset=utf-8"
    },
    timeout=20,
)

    data = response.json()

    if "media_id" not in data:
        raise HTTPException(
            status_code=400,
            detail=f"创建微信公众号草稿失败：{data}"
        )

    return {
        "status": "success",
        "publish_type": "official",
        "result_url": f"wechat_draft_media_id:{data['media_id']}",
        "error_msg": None,
    }

def upload_wechat_cover_image(config: PlatformConfig, file_bytes: bytes, filename: str) -> dict:
    """
    上传微信公众号永久图片素材，返回 media_id。
    该 media_id 可作为草稿文章的 thumb_media_id。
    """
    access_token = get_wechat_access_token(config)

    files = {
        "media": (filename, file_bytes)
    }

    response = requests.post(
        WECHAT_MATERIAL_ADD_URL,
        params={
            "access_token": access_token,
            "type": "image",
        },
        files=files,
        timeout=30,
    )

    data = response.json()

    if "media_id" not in data:
        raise HTTPException(
            status_code=400,
            detail=f"上传微信公众号封面素材失败：{data}"
        )

    return {
        "media_id": data["media_id"],
        "url": data.get("url"),
    }

def clean_wechat_text(text: str, max_length: int = 80) -> str:
    """
    清洗微信公众号摘要文本，避免 digest 超长或包含复杂格式。
    """
    if not text:
        return ""

    cleaned = re.sub(r"[#*_>`\-\[\]\(\)]", "", text)
    cleaned = cleaned.replace("\n", " ").replace("\r", " ")
    cleaned = re.sub(r"\s+", " ", cleaned).strip()

    return cleaned[:max_length]


def convert_text_to_wechat_html(text: str) -> str:
    """
    将普通文本简单转换为公众号草稿可用 HTML。
    """
    if not text:
        return ""

    paragraphs = [
        paragraph.strip()
        for paragraph in text.splitlines()
        if paragraph.strip()
    ]

    html_parts = []

    for paragraph in paragraphs:
        if paragraph.startswith("###"):
            html_parts.append(f"<h3>{paragraph.replace('###', '').strip()}</h3>")
        elif paragraph.startswith("##"):
            html_parts.append(f"<h2>{paragraph.replace('##', '').strip()}</h2>")
        elif paragraph.startswith("#"):
            html_parts.append(f"<h1>{paragraph.replace('#', '').strip()}</h1>")
        else:
            html_parts.append(f"<p>{paragraph}</p>")

    return "\n".join(html_parts)

def get_wechat_draft(config: PlatformConfig, media_id: str) -> dict:
    access_token = get_wechat_access_token(config)

    payload = {
    "media_id": media_id,
}

    response = requests.post(
    WECHAT_DRAFT_GET_URL,
    params={
        "access_token": access_token,
    },
    data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
    headers={
        "Content-Type": "application/json; charset=utf-8"
    },
    timeout=20,
)

    data = response.json()

    if "news_item" not in data:
        raise HTTPException(
            status_code=400,
            detail=f"查询微信公众号草稿失败：{data}"
        )

    return data

def decode_unicode_text(value):
    """
    递归解码微信接口返回中的 Unicode 转义文本。
    """
    if isinstance(value, str):
        try:
            return value.encode("utf-8").decode("unicode_escape")
        except Exception:
            return value

    if isinstance(value, list):
        return [decode_unicode_text(item) for item in value]

    if isinstance(value, dict):
        return {
            key: decode_unicode_text(item)
            for key, item in value.items()
        }

    return value