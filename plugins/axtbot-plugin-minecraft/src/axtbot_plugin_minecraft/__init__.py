import json
import re

from app import on_command
from app.classes import Message, Markdown, Keyboard, PluginMetadata, MediaInfo, GroupMessage
from app.modules import logger

from .extension import (
    get_minecraft_uuid,
    get_player_history,
    check_minecraft_online,
    get_minecraft_info,
    get_hypixel_info,
)
from .keyboard import default_kb, create_feedback

__meta__ = PluginMetadata(
    name="Minecraft信息获取",
    version="1.0.0",
    author="AxT-Team",
    description="官方插件包之一，通过Uapis提供的接口获取用户账户信息",
    official=True
)


def _feedback_openid(event):
    return getattr(event.author, "member_openid", None) or getattr(event.author, "union_openid", None) or getattr(event.author, "id", None)

@on_command("mc")
async def mc_handler(event: Message):
    raw = event.content.strip()
    arg = re.sub(r"^/?mc\s*", "", raw, count=1).strip()
    if not arg:
        markdown = f"""## AxTBot | MC菜单
> 可用命令：
- [/mc](mqqapi://aio/inlinecmd?command=%2Fmc%20&enter=false&reply=false) - 查询玩家UUID/历史用户名
- [/mcskin](mqqapi://aio/inlinecmd?command=%2Fmcskin%20&enter=false&reply=false) - 查询玩家皮肤
- [/mchead](mqqapi://aio/inlinecmd?command=%2Fmchead%20&enter=false&reply=false) - 查询玩家皮肤Head
- [/mcbody](mqqapi://aio/inlinecmd?command=%2Fmcbody%20&enter=false&reply=false) - 查询玩家皮肤Body
- [/mcstatus](mqqapi://aio/inlinecmd?command=%2Fmcstatus&enter=false&reply=false) - 查询MC服务器状态
- [/mcping](mqqapi://aio/inlinecmd?command=%2Fmcping%20&enter=false&reply=false) - 查询服务器信息

---

> 数据来源：[Uapis](https://uapis.cn/)"""
        await event.reply(markdown=Markdown(content=markdown), keyboard=Keyboard(content=default_kb))
        return

    player_name = arg.split()[0]
    uuid = await get_minecraft_uuid(player_name)
    if uuid is None:
        await event.reply(content="未查询到该玩家的信息")
        return

    try:
        history_info = await get_player_history(uuid)
        formatted_history = history_info if history_info is not None else "| 未查询到当前玩家的历史用户名信息 |"
    except Exception:
        formatted_history = "| 未查询到当前玩家的历史用户名信息 |"

    contents = f"""## AxTBot | MC玩家查询
> 玩家名: {player_name}
> UUID: {uuid}

---

| 历史用户名 |
| --------- |
{formatted_history}

---

> 数据来源：[Uapis](https://uapis.cn/)"""
    await event.reply(markdown=Markdown(content=contents), keyboard=Keyboard(content=default_kb))


async def post_minecraft_image(event: Message, avatar_type: str):
    raw = event.content.strip()
    parts = raw.split()
    if len(parts) < 2:
        await event.reply(content="请提供玩家名，例如：/mcskin Notch")
        return

    player_name = parts[1]
    uuid = await get_minecraft_uuid(player_name)
    if uuid is None:
        await event.reply(content="未查询到该玩家的信息")
        return

    image_url = f"https://mc-api.io/render/{avatar_type}{uuid}"
    logger.debug(f"Minecraft插件 >>> 尝试上传玩家贴图 | 玩家名: {player_name} | UUID: {uuid} | 类型: {avatar_type} | URL: {image_url}")

    warning = ("请注意：您使用本功能即默认当前玩家贴图无任何不良信息，并允许当前机器人主体进行消息审查。"
               "一切由于贴图存在不良信息导致机器人不可用的行为将受到管控和二次审查，严重者将上报腾讯")

    kb = create_feedback(
        message=f"MC皮肤反馈：可能存在问题，ID为：{player_name}",
        user_openid=_feedback_openid(event),
    )

    # 直接以 URL 上传（由平台下载转存），避免本地分片上传失败
    from app.service.qq_service.FileUpload import upload_by_url

    scene = "group" if isinstance(event, GroupMessage) else "user"
    openid = event.group_openid if isinstance(event, GroupMessage) else event.author.union_openid
    file_info = await upload_by_url(openid, scene, image_url, file_type=1)
    if not file_info:
        logger.error(f"Minecraft插件 >>> 皮肤上传失败 | 玩家名: {player_name} | UUID: {uuid} | URL: {image_url}")
        await event.reply(content="获取贴图失败，富媒体文件上传失败。请查看日志了解详情。")
        return

    # 第一条消息：仅发送图片（富媒体），拿到 ref_idx 供第二条引用
    result = await event.reply(
        media=MediaInfo(file_info=file_info),
        msg_type=7,
        keyboard=Keyboard(content=kb),
        quote=False,
        msg_seq=1,
    )
    msg_idx = result.get("ext_info", {}).get("ref_idx") if isinstance(result, dict) else None

    # 第二条消息：文字（Markdown）+ 反馈按钮，引用第一条图片
    markdown = f"""## AxTBot | MC皮肤
> 玩家名: {player_name}
> UUID: {uuid}

---

> {warning}

> 数据来源：[mc-api.io](https://mc-api.io/)"""
    await event.reply(
        markdown=Markdown(content=markdown),
        keyboard=Keyboard(content=kb),
        quote=True,
        msg_seq=2,
        ref_idx=msg_idx,
    )


@on_command("mcskin")
async def mcskin_handler(event: Message):
    await post_minecraft_image(event, "full/")


@on_command("mchead")
async def mchead_handler(event: Message):
    await post_minecraft_image(event, "face/")


@on_command("mcbody")
async def mcbody_handler(event: Message):
    await post_minecraft_image(event, "bust/")


@on_command("mcstatus")
async def mcstatus_handler(event: Message):
    await event.reply(content=await check_minecraft_online())


@on_command("mcping")
async def mcping_handler(event: Message):
    raw = event.content.strip()
    arg = re.sub(r"^/?mcping\s*", "", raw, count=1).strip()
    if not arg:
        content = ("=======服务器查询菜单=======\n"
                   "/mcping [IP]:[端口] [服务器类型] - 请求该服务器信息\n"
                   "可选的服务器类型有:\n"
                   "- java | Java Edition服务器\n"
                   "- be | BedRock 基岩服务器\n"
                   "==========================\n"
                   "使用示例: /mcping mc.hypixel.net\n"
                   "注:如果指令发送后无返回且无获取错误信息，则可能是请求出错或服务器错误，请重试或寻找管理员\n"
                   "==========================")
        await event.reply(content=content)
        return
    kb = create_feedback(
        message=f"MC服务器查询反馈：{arg}",
        user_openid=_feedback_openid(event),
    )
    await event.reply(
        markdown=Markdown(content=await get_minecraft_info(arg)),
        keyboard=Keyboard(content=kb),
    )


@on_command("hyp")
async def hyp_handler(event: Message):
    content = await get_hypixel_info(event.content, str(event.author.id))
    if isinstance(content, dict):
        content = json.dumps(content, ensure_ascii=False, indent=2)
    await event.reply(content=content)
