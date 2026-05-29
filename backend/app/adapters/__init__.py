from app.adapters.wechat import WeChatAdapter
from app.adapters.zhihu import ZhihuAdapter
from app.adapters.bilibili import BilibiliAdapter
from app.adapters.xiaohongshu import XiaohongshuAdapter


ADAPTERS = {
    "wechat": WeChatAdapter(),
    "zhihu": ZhihuAdapter(),
    "bilibili": BilibiliAdapter(),
    "xiaohongshu": XiaohongshuAdapter(),
}


def get_adapter(platform: str):
    return ADAPTERS.get(platform)