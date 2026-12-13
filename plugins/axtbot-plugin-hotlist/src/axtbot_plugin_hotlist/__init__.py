import aiohttp, pytz
from datetime import datetime

from app import on_command
from app.classes import Message, Markdown, Keyboard, PluginMetadata
from app.modules import get_plugin_config, logger

from .config import Config, Static
from .keyboard import kb

__meta__ = PluginMetadata(
    name="今日热榜",
    version="1.0.0",
    author="Shanshui2024",
    description="官方插件包之一，获取今天所发生的事！",
    official=True
)

plugin_config = get_plugin_config(Config, "UAPI_")
static_config = get_plugin_config(Static, "STATIC_")
headers = {"Authorization": f"Bearer {plugin_config.key}"}


@on_command("hotlist")
async def hotlist_handler(event: Message):
    msg = event.content.replace("/hotlist", "")
    msg = msg.replace(" ", "")
    # 视频类
    if msg == "acfun":
        hot_type = "A站-热搜榜"
    elif msg == "bilibili":
        hot_type = "B站-日榜"
    elif msg == "douyin":
        hot_type = "抖音-热搜榜"
    elif msg == "xiaohongshu":
        hot_type = "小红书-热搜榜"
    elif msg == "kuaishou":
        hot_type = "快手-热搜榜"
    # 社交类
    elif msg == "weibo":
        hot_type = "微博-热搜榜"
    elif msg == "zhihu":
        hot_type = "知乎-热搜榜"
    # 游戏类
    elif msg == "genshin":
        hot_type = "原神-最近活动"
    elif msg == "honkai":
        hot_type = "崩三-最近活动"
    elif msg == "starrail":
        hot_type = "星铁-最近活动"
    # 音乐类
    elif msg == "netease-music":
        hot_type = "网易云音乐-热歌榜"
    elif msg == "qq-music":
        hot_type = "QQ音乐-热歌榜"
    # fallback
    elif msg:
        md = f"""### AxTBot | 今日热榜
> <qqbot-at-user id="{event.author.member_openid}" />
> 未查询到相关热榜类型！
---
> 可使用 [`/hotlist`](mqqapi://aio/inlinecmd?command=%2Fhotlist%20&enter=false&reply=false) 获取热榜支持列表。
> 使用 `/hotlist 平台名` 获取单一平台热榜"""
        await event.reply(markdown=Markdown(content=md), keyboard=Keyboard(content=kb), quote=False)
        return
    else:
        md = f"""### AxTBot | 热榜类型
本功能支持以下类型的热榜：
> - 视频类
> ![acfun #16px #16px]({static_config.url}/hotlist/acfun-red.png)[A站](mqqapi://aio/inlinecmd?command=%2Fhotlist%20acfun&enter=false&reply=false) | ![bilibili #16px #16px]({static_config.url}/hotlist/bilibili.png)[B站](mqqapi://aio/inlinecmd?command=%2Fhotlist%20bilibili&enter=false&reply=false) | ![douyin #16px #16px]({static_config.url}/hotlist/douyin.png)[抖音](mqqapi://aio/inlinecmd?command=%2Fhotlist%20douyin&enter=false&reply=false)
> ![xiaohongshu #16px #16px]({static_config.url}/hotlist/xiaohongshu.png)[小红书](mqqapi://aio/inlinecmd?command=%2Fhotlist%20xiaohongshu&enter=false&reply=false) | ![kuaishou #16px #16px]({static_config.url}/hotlist/kuaishou.png)[快手](mqqapi://aio/inlinecmd?command=%2Fhotlist%20kuaishou&enter=false&reply=false)

> - 社媒类
> ![weibo #16px #16px]({static_config.url}/hotlist/weibo.png)[微博](mqqapi://aio/inlinecmd?command=%2Fhotlist%20weibo&enter=false&reply=false) | ![zhihu #16px #16px]({static_config.url}/hotlist/zhihu.png)[知乎](mqqapi://aio/inlinecmd?command=%2Fhotlist%20zhihu&enter=false&reply=false)

> - 游戏类（最近活动）
> ![yuanshen #16px #16px]({static_config.url}/hotlist/yuanshen.png)[原神](mqqapi://aio/inlinecmd?command=%2Fhotlist%20genshin&enter=false&reply=false) | ![benghuai3 #16px #16px]({static_config.url}/hotlist/benghuai3.png)[崩三](mqqapi://aio/inlinecmd?command=%2Fhotlist%20honkai&enter=false&reply=false) | ![starrail #16px #16px]({static_config.url}/hotlist/starrail.png)[星铁](mqqapi://aio/inlinecmd?command=%2Fhotlist%20starrail&enter=false&reply=false)

> - 音乐类（热歌榜）
> ![netease #16px #16px]({static_config.url}/hotlist/netease.png)[网易云音乐](mqqapi://aio/inlinecmd?command=%2Fhotlist%20netease-music&enter=false&reply=false) | ![qq-music #16px #16px]({static_config.url}/hotlist/qq-music.png)[QQ音乐](mqqapi://aio/inlinecmd?command=%2Fhotlist%20qq-music&enter=false&reply=false)

---
> 使用示例：`/hotlist 平台标识符`

**注意：如果发送消息后机器人无响应，则可能被腾讯拦截**
**由此带来不便 敬请谅解！**"""
        await event.reply(markdown=Markdown(content=md), quote=False)
        return
    hot_list = await get_hot_list(msg)
    md = f"""### AxTBot | 今日热榜
类型：{hot_type}

---
{hot_list}
"""
    if "> 热榜获取失败！可能是网络问题？" in hot_list:
        await event.reply(markdown=Markdown(content=md), keyboard=Keyboard(content=kb), quote=False)
    else:
        await event.reply(markdown=Markdown(content=md))
async def get_hot_list(hot_type: str) -> dict:
    async with aiohttp.ClientSession() as session:
        try:
            async with session.get(f"https://uapis.cn/api/v1/misc/hotboard?type={hot_type}", headers=headers) as response:
                if response.status == 200:
                    response = await response.json()
                    update_time = response.get("update_time", "未知")
                    update_time = datetime.fromisoformat(update_time.replace('Z', '+00:00'))
                    update_time = update_time.astimezone(pytz.timezone('Asia/Shanghai')).strftime('%Y-%m-%d %H:%M:%S')
                    items = response.get("list", [])[:10]
                    formatted = []
                    if_hot = None
                    for item in items:
                        index = item.get("index", "")
                        title = item.get("title", "")
                        hot = item.get("hot_value", None).replace("播放", "")
                        hot = hot.replace("热度:", "").replace("w", "万")
                        hot = hot.replace("热度", "")
                        if hot and hot != "0":
                            formatted.append(f"| {index}. {title} | {hot} |")
                            if_hot = True
                        else:
                            formatted.append(f"| {index}. {title} |")
                    if if_hot:
                        content = """| 热榜 | 热度 |
| --- | --- |
"""
                    else:
                        content = """| 热榜 |
| --- |
"""
                    for i in formatted:
                        content += i + "\n"
                    md = f"""{content}
---
> 更新日期：{update_time}"""
                    return md
                else:
                    md = f"""> 热榜获取失败！可能是网络问题？
> 请稍后重试一次 若仍出现问题请反馈给我们！"""
                    logger.error("热榜插件 >>> 获取热榜失败！")
                    return md
        except Exception as e:
            md = f"""> 热榜获取失败！错误信息：

```
{e}
```"""
            return md