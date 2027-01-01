import aiohttp, os, re

from app import on_command
from app.classes import Message, Markdown, Keyboard, PluginMetadata
from app.modules import get_plugin_config, config_loader, logger
from .config import Config
from .keyboard import create_feedback, default_kb

uapis = get_plugin_config(Config, "UAPI_")
headers = {"Authorization": f"Bearer {uapis.key}"}

__meta__ = PluginMetadata(
    name="生成表情包",
    version="1.0.0",
    description="官方插件包之一，使用/meme生成摸头表情包~",
    author="Shanshui2024",
    official=True
    )


@on_command("meme")
async def meme_function(event: Message):
    msg = re.match(r'^(\/meme)\s+(\d+)\s+(\S+)$', event.content)
    if not msg:
        result = f"""## AxTBot | Meme制作器
> 该命令可生成不同的表情包，目前支持的有
> - [摸头](mqqapi://aio/inlinecmd?command=%2Fmeme%201%20&enter=false&reply=false)

> 命令后可接：QQ号，“自己”，艾特

---

> 请注意：若无法使用艾特功能，则需要群主打开机器人相关权限，详见
> - [🔗教程：打开机器人主动推送权限]()
---

> 功能支持：[Uapis](https://uapis.cn/)"""
        kb = default_kb
        msg_idx = None
    else:
        head, command, args = msg.groups()
        result, kb, msg_idx = await handle_args(command, args, event)
    if result is not None:
        await event.reply(markdown=Markdown(content=result), keyboard=Keyboard(content=kb), quote=True, msg_seq=2, ref_idx=msg_idx)


async def handle_args(command, args, event: Message):
    content = None
    msg_idx = None
    if command == "1":
        try:
            qq = int(args)
            url = f"https://uapis.cn/api/v1/image/motou?qq={qq}"
            async with aiohttp.ClientSession() as session:
                async with session.get(url, headers=headers) as resp:
                    if resp.status == 200:
                        content = await resp.content.read()
        except ValueError:
            core = config_loader.get_core_config()
            if args.startswith("<@"):
                args = args.replace("<@", "").replace(">", "").replace(" ", "")
            elif "自己" in args:
                args = event.author.member_openid
            url = f"https://thirdqq.qlogo.cn/qqapp/{core.appid}/{args}/0"
            url2 = f"https://uapis.cn/api/v1/image/motou"
            body = {"image_url": url}
            async with aiohttp.ClientSession() as session:
                async with session.post(url2, headers=headers, data=body) as resp:
                    resp.raise_for_status()
                    if resp.status == 200:
                        content = await resp.content.read()
    os.makedirs("./data/meme", exist_ok=True)
    if content:
        with open(f"./data/meme/{args}.png", 'wb') as f:
            f.write(content)
        kb = create_feedback(
            message="""meme表情包反馈：可能存在问题，图片如下""",
            user_openid=getattr(event.author, "member_openid", None) or getattr(event.author, "union_openid", None) or getattr(event.author, "id", None)
        )
        result = await event.reply(image=f"./data/meme/{args}.png", keyboard=Keyboard(content=kb), quote=False, msg_seq=1)
        msg_idx = result.get("ext_info").get("ref_idx")
        return f"""> 功能支持：[Uapis](https://uapis.cn/)
> 若生成头像含有违规内容，请点击下方按钮反馈，感谢支持""", kb, msg_idx
    else:
        return """错误：命令处理过程中出现错误。""", None, None