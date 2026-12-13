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


def create_feedback(message, user_openid):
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
                        "action": {
                            "type": 1,
                            "data": message,
                            "click_limit": 1,
                            "permission": {
                                "type": 0,
                                "specify_user_ids": [user_openid],
                            },
                        },
                    }
                ]
            }
        ]
    }
