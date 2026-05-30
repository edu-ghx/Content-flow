from pathlib import Path
from typing import Dict

from llama_index.core import Document, SummaryIndex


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


_index_cache: Dict[str, SummaryIndex] = {}


def _load_platform_document(platform: str) -> Document | None:
    filename = PLATFORM_FILE_MAP.get(platform)

    if filename is None:
        return None

    file_path = PROFILE_DIR / filename

    if not file_path.exists():
        return None

    text = file_path.read_text(encoding="utf-8")

    return Document(
        text=text,
        metadata={
            "platform": platform,
            "filename": filename,
        }
    )


def get_platform_profile_by_llamaindex(platform: str) -> str:
    """
    使用 LlamaIndex SummaryIndex 管理平台画像文档。

    说明：
    - 当前每个平台只有一份平台画像文档
    - SummaryIndex 不依赖向量 embedding
    - 返回该平台画像文档内容，用于增强 DeepSeek Prompt
    """
    document = _load_platform_document(platform)

    if document is None:
        return ""

    if platform not in _index_cache:
        index = SummaryIndex.from_documents([document])
        _index_cache[platform] = index

    # 当前阶段直接返回文档内容，保证稳定性
    return document.text