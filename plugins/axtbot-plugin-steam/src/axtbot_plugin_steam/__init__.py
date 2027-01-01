import aiohttp

from app import on_command, on_interaction
from app.classes import Message, Markdown, Keyboard, PluginMetadata, QQInteraction, Sender
from app.modules import get_plugin_config, logger
from app.service.qq_service.MsgSender import send_group_message

from .config import Config
from .keyboard import menu, create_feedback

__meta__ = PluginMetadata(
    name = "Steam信息查询",
    version = "1.0.0",
    author = "Shanshui2024",
    description = "官方插件包之一，用 `/steam` 查询公开的Steam账户信息",
    official = True,
)

plugin_config = get_plugin_config(Config, "UAPI_")
headers = {"Authorization": f"Bearer {plugin_config.key}"}

def _feedback_openid(event):
    return getattr(event.author, "member_openid", None) or getattr(event.author, "union_openid", None) or getattr(event.author, "id", None)

@on_command("steam")
async def steam_handler(event: Message):
    msg = event.content.replace("/steam", "").replace(" ", "")
    if msg:
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(f"https://uapis.cn/api/v1/game/steam/summary?steamid={msg}", headers=headers) as response:
                    if response.status == 200:
                        result = await response.json()
                        content = await get_steamid_info(result)
                        await event.reply(markdown=Markdown(content=content), keyboard=Keyboard(content=menu), quote=False)
                    else:
                        result = await response.json()
                        logger.error(f"Steam插件 >>> 查询失败 HTTP {response.status} | 用户:{event.author.union_openid or event.author.member_openid} | 响应:{result}")
                        content = f"""## AxTBot | Steam查询
错误：无法查询到对应用户，可能是该用户不存在？
如果您认为这是错误，可以点击下方反馈按钮进行反馈"""
                        feed = create_feedback(f"Steam查询失败：接口返回 {result}", _feedback_openid(event))
                        await event.reply(markdown=Markdown(content=content), keyboard=Keyboard(content=feed), quote=False)
        except Exception as e:
            logger.error(f"Steam插件 >>> 查询异常 | 用户:{event.author.union_openid or event.author.member_openid} | {type(e).__name__}: {e}")
            content = f"""## AxTBot | Steam查询
错误：请求出错，详细信息：
```报错
{e}
```
如果您认为这是错误，可以点击下方反馈按钮进行反馈"""
            feed = create_feedback(f"Steam查询异常：{type(e).__name__}", _feedback_openid(event))
            await event.reply(markdown=Markdown(content=content), keyboard=Keyboard(content=feed), quote=False)
    else:
        content = "## AxTBot | Steam查询" + "\n\n" + \
                   "> 使用示例：[/steam SteamID64/用户自定义URL名称/完整的个人资料链接/SteamID3](mqqapi://aio/inlinecmd?command=%2Fsteam%20&enter=false&reply=false)" + "\n" + \
                   "\n\n" + \
                   "---\n\n" + \
                   "> 数据来源：[Uapis](https://uapis.cn/)"
        await event.reply(markdown=Markdown(content=content), keyboard=Keyboard(content=menu), quote=False)

async def get_steamid_info(result):
        communitystate = result.get("communityvisibilitystate") if result.get("communityvisibilitystate") != 'N/A' else "未知"
        if communitystate == 3:
            communitystate = "公开"
        elif communitystate == 2:
            communitystate = "好友可见"
        elif communitystate == 1:
            communitystate = "私密"
        personalstate = result.get("personastate") if result.get("personastate") != 'N/A' else "未知"
        if personalstate == 0:
            personalstate = "离线"
        elif personalstate == 1:
            personalstate = "在线"
        elif personalstate == 2:
            personalstate = "忙碌"
        elif personalstate == 3:
            personalstate = "离开"
        elif personalstate == 4:
            personalstate = "打盹"
        elif personalstate == 5:
            personalstate = "想交易"
        elif personalstate == 6:
            personalstate = "想玩游戏"
        avatar = result.get("avatarfull", "")
        avatar_pic = f"![img #64 #64]({avatar})\n" if avatar else None
        steamID64 = result.get("steamid") if result.get("steamid") != 'N/A' else "未知"
        steamUsername = result.get("personaname") if result.get("personaname") != 'N/A' else "未知"
        realname = result.get("realname") if result.get("realname") != 'N/A' else "未知"
        accountcreationdate = result.get("timecreated_str") if result.get("timecreated_str") != 'N/A' else "未知"
        # lastlogoff = result.get("lastlogoff") if result.get("lastlogoff") != '1970-01-01 08:00:00' and result.get("lastlogoff") != 'N/A' else "未知"
        location = result.get("loccountrycode") if result.get("loccountrycode") != 'N/A' else "未知"
        return f"""## AxTBot | Steam查询
{avatar_pic}> 社区资料状态：{communitystate}
> 用户状态：{personalstate}
> 用户名：{steamUsername}
> 真实姓名：{realname}
> Steam ID：{steamID64}
> 账户创建日期：{accountcreationdate}
> 地理位置：{location}

---

> 数据来源：[Uapis](https://uapis.cn/)"""