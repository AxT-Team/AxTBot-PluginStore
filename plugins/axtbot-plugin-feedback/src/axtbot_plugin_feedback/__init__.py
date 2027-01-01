from app import on_interaction
from app.classes import Markdown, PluginMetadata, QQInteraction, Sender
from app.modules import logger
from app.service.qq_service.Interact import interaction_reply
from app.service.qq_service.MsgSender import send_group_message, send_c2c_message

__meta__ = PluginMetadata(
    name = "报错反馈",
    version = "1.2.0",
    author = "Shanshui2024",
    description = "官方插件包之一，引导用户前往机器人设置页的「反馈与举报」提交反馈",
    official = True,
)

GUIDE_MD = """## AxTBot | 问题反馈
> 感谢反馈！为了更快定位问题，请按以下方式提交反馈：
>
> 1. 点击机器人头像进入资料页
> 2. 打开「设置」
> 3. 拉到底部点击「反馈与举报」
>
> 提交时记得附上问题截图与出问题的功能名哦~

---

> 本次反馈功能：`{func}`"""

GUIDE_TEXT = "感谢反馈！请点击机器人头像进入资料页，打开「设置」，拉到底部点击「反馈与举报」提交问题，记得附上问题截图与出问题的功能名哦~"


@on_interaction(11)
async def feedback_func(event: QQInteraction):
    button_id = event.data.resolved.button_id or ""
    if ":feedback" not in button_id:
        return

    try:
        await interaction_reply(event.id)
    except Exception as e:
        logger.error(f"反馈插件 >>> 回调应答失败 interaction={event.id}: {e}")

    func = button_id.split(":feedback", 1)[0] or "未知功能"
    user_openid = event.group_member_openid or event.user_openid or "未知"
    logger.info(
        f"反馈插件 >>> 用户点击反馈按钮 func={func} user={user_openid} "
        f"group={event.group_openid or '无'} detail={event.data.resolved.button_data}"
    )

    try:
        if event.group_openid:
            md = Sender(
                msg_type=2,
                markdown=Markdown(content=GUIDE_MD.format(func=func)),
                event_id=event.id,
                msg_seq=1,
            )
            result = await send_group_message(event.group_openid, md)
            if result is None:
                logger.warning("反馈插件 >>> Markdown 引导发送失败，降级纯文本")
                plain = Sender(
                    msg_type=0,
                    content=GUIDE_TEXT,
                    event_id=event.id,
                    msg_seq=1,
                )
                await send_group_message(event.group_openid, plain)
        elif event.user_openid:
            plain = Sender(msg_type=0, content=GUIDE_TEXT, event_id=event.id, msg_seq=1)
            await send_c2c_message(event.user_openid, plain)
        else:
            logger.warning("反馈插件 >>> 互动事件缺少群/用户 OpenID，无法发送引导消息")
            return
        logger.info(f"反馈插件 >>> 引导消息已送达 func={func} user={user_openid}")
    except Exception as e:
        logger.error(f"反馈插件 >>> 引导消息发送失败 func={func}: {e}")
