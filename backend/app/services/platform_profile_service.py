from pathlib import Path
from typing import Dict


PROFILE_DIR = (
    Path(__file__).resolve().parent.parent
    / "knowledge"
    / "platform_profiles"
)


PLATFORM_FILE_MAP = {
    "wechat": "wechat.md",
    "zhihu": "zhihu.md",
    "bilibili": "bilibili.md",
    "xiaohongshu": "xiaohongshu.md",
}


_profile_cache: Dict[str, str] = {}


def get_platform_profile_text(platform: str) -> str:
    """
    读取目标平台的平台画像文档。

    当前版本采用轻量读取方式：
    - 每个平台对应一个 Markdown 文件
    - 首次读取后缓存在内存中
    - 后续可替换为 LlamaIndex 向量检索或更复杂的知识库检索
    """
    if platform in _profile_cache:
        return _profile_cache[platform]

    filename = PLATFORM_FILE_MAP.get(platform)

    if filename is None:
        return ""

    file_path = PROFILE_DIR / filename

    if not file_path.exists():
        return ""

    profile_text = file_path.read_text(encoding="utf-8")
    _profile_cache[platform] = profile_text

    return profile_text