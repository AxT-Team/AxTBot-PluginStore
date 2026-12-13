import aiohttp

from app import on_command
from app.classes import PluginMetadata, Message, Markdown, Keyboard
from app.modules import get_plugin_config

from .config import Config
from .keyboard import rows
__meta__ = PluginMetadata(
    name="答案之书",
    version="1.0.0",
    author="Shanshui2024",
    description="该插件为官方插件，通过'/ask' 得到你想要的答案",
    official=True
)

plugin_config = get_plugin_config(Config, "UAPI_")
headers = {"Authorization": f"Bearer {plugin_config.key}"}


@on_command("ask")
async def ask_handler(event: Message):
    msg = event.content
    msg = msg.replace("/ask", "")
    msg = msg.replace(" ", "")
    if msg:
        body = {"question": msg}
        async with aiohttp.ClientSession() as session:
            try:
                async with session.post("https://uapis.cn/api/v1/answerbook/ask", headers=headers, data=body) as response:
                    if response.status == 200:
                        answer = await response.json()
                        answer = answer["answer"]
                        md = f"""## AxTBot | 答案之书
{answer}
> _仅供娱乐 请勿当真_
> <qqbot-at-user id="{event.author.member_openid}" /> """
                        await event.reply(markdown=Markdown(content=md),keyboard=Keyboard(content=rows), quote=False)
            except Exception as e:
                await event.reply("答案获取失败，可能是偶然错误。\n我们已将报错信息发送给管理员，您可以稍后重新尝试")
                raise
    else:
        md = f"""### AxTBot | 答案之书
> <qqbot-at-user id="{event.author.member_openid}" /> 
> 用法：`/ask 问题`"""
        await event.reply(markdown=Markdown(content=md),keyboard=Keyboard(content=rows), quote=False)