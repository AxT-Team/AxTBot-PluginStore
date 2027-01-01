default_kb = {
    "rows": [
        {
            "buttons": [
                {
                    "id": "mc:uuid",
                    "render_data": {"label": "查询玩家", "style": 0},
                    "action": {
                        "type": 2,
                        "data": "/mc ",
                        "reply": False,
                        "enter": False,
                        "permission": {"type": 2},
                    },
                },
                {
                    "id": "mc:skin",
                    "render_data": {"label": "皮肤", "style": 0},
                    "action": {
                        "type": 2,
                        "data": "/mcskin ",
                        "reply": False,
                        "enter": False,
                        "permission": {"type": 2},
                    },
                },
                {
                    "id": "mc:head",
                    "render_data": {"label": "头像", "style": 0},
                    "action": {
                        "type": 2,
                        "data": "/mchead ",
                        "reply": False,
                        "enter": False,
                        "permission": {"type": 2},
                    },
                },
                {
                    "id": "mc:body",
                    "render_data": {"label": "全身", "style": 0},
                    "action": {
                        "type": 2,
                        "data": "/mcbody ",
                        "reply": False,
                        "enter": False,
                        "permission": {"type": 2},
                    },
                },
            ]
        },
        {
            "buttons": [
                {
                    "id": "mc:status",
                    "render_data": {"label": "服务器状态", "style": 1},
                    "action": {
                        "type": 2,
                        "data": "/mcstatus",
                        "reply": False,
                        "enter": False,
                        "permission": {"type": 2},
                    },
                },
                {
                    "id": "mc:ping",
                    "render_data": {"label": "服务器查询", "style": 1},
                    "action": {
                        "type": 2,
                        "data": "/mcping ",
                        "reply": False,
                        "enter": False,
                        "permission": {"type": 2},
                    },
                },
            ]
        },
    ]
}


def _sanitize(text, limit: int = 200) -> str:
    if text is None:
        text = ""
    text = str(text).strip()
    text = text.replace("```", "‹‹››").replace("`", "‵")
    text = " ".join(text.split())
    if len(text) > limit:
        text = text[:limit] + "…"
    return text


def create_feedback(message, user_openid=None):
    feedback_action = {
        "type": 1,
        "data": _sanitize(message) or "用户主动反馈",
        "click_limit": 1,
    }
    if user_openid:
        feedback_action["permission"] = {
            "type": 0,
            "specify_user_ids": [user_openid]
        }
    else:
        feedback_action["permission"] = {"type": 2}
    return {
        "rows": [
            {
                "buttons": [
                    {
                        "id": "mc:feedback",
                        "render_data": {
                            "label": "反馈",
                            "visited_label": "已反馈",
                            "style": 3,
                        },
                        "action": feedback_action,
                    }
                ]
            }
        ]
    }
