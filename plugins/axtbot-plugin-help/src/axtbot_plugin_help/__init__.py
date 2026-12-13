from app.classes import PluginMetadata, Message
from app import on_command

__meta__ = PluginMetadata(
    name="帮助菜单",
    version="1.0.1",
    author="AxT-Team",
    description="该插件为官方插件包之一，通过`/help`提供帮助菜单",
    official=True
)

@on_command("help")
async def help_handler(event: Message):
    content =      "=======AxT社区机器人=======" + "\n" + \
                   "| help | - 获取帮助菜单" + "\n" + \
                   "| ping | - 显示Ping菜单" + "\n" + \
                   "| ipinfo | - 显示IPInfo菜单" + "\n" + \
                   "| whois | - 显示Whois菜单" + "\n" + \
                   "| hotlist | - 显示每日热榜菜单" + "\n" + \
                   "| mc | - 查询Minecraft相关内容" + "\n" + \
                   "| jrrp | - 获取今日人品" + "\n" + \
                   "| remake | - 重来一世 你会变成什么" + "\n" + \
                   "| ask | - 读赛博之书 品百味人生" + "\n" + \
                   "===============" + "\n" + \
                   "官方社区群: 832275338" + "\n" + \
                   "===============" + "\n" + \
                   "AxTBot Public v 2.2"
    await event.reply(content, quote=False)