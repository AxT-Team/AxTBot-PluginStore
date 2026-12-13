from app import on_interaction
from app.classes import Message, Markdown, Keyboard, PluginMetadata, QQInteraction, Sender
from app.service.qq_service.MsgSender import send_group_message
from app.modules import get_plugin_config

from .config import Config

__meta__ = PluginMetadata(
    name = "报错反馈",
    version = "1.0.0",
    author = "Shanshui2024",
    description = "官方插件包之一，能通过Interaction回报的数据进行插件处理",
    official = True,
)

plugin_config = get_plugin_config(Config, "FEEDBACK_")

@on_interaction(11)
async def feedback_func(event: QQInteraction):
    if ":feedback" in event.data.resolved.button_id:
        func = event.data.resolved.button_id.replace(":feedback", "")
        text = f"""## AxT Operator | 功能反馈

功能：`{func}` 收到用户反馈

```相关信息
{event.data.resolved.button_data}
```

---

> 场景：`{event.scene}`"""
        if event.group_openid:
            text += f"\n> 用户OpenID：`{event.group_member_openid}`\n> 群ID：`{event.group_openid}`"
        else:
            text += f"\n> 用户OpenID：`{event.user_openid}`"
        sender = Sender(msg_type=2, markdown=Markdown(content=text))
        await send_group_message(plugin_config.group_openid, sender)