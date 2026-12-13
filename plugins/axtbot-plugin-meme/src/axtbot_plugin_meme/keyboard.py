default_kb = {
    "rows": [
                {
                    "buttons": [
                        {
                            "id": "button_1",
                            "render_data": {
                                "label": "生成表情包",
                                "style": 0
                            },
                            "action": {
                                "type": 2,
                                "data": "/meme ",
                                "reply": False,
                                "enter": False,
                                "permission":{
                                    "type": 2
                                }
                            }
                        },
                        {
                            "id": "button_2",
                            "render_data": {
                                "label": "命令列表",
                                "visited_label": "命令列表",
                                "style": 1
                            },
                            "action": {
                                "type": 0,
                                "data": "https://m.q.qq.com/a/5cf068a222ca245be83fc91a03de03be",
                                "permission":{
                                    "type": 2
                                }
                            }
                        }
                    ]
                }
            ]
        }
def create_feedback(message, user_openid):
    default = {
    "rows": [
                {
                    "buttons": [
                        {
                            "id": "meme:feedback",
                            "render_data": {
                                "label": "反馈",
                                "visited_label": "已反馈",
                                "style": 3
                            },
                            "action": {
                                "type": 1,
                                "data": message,
                                "click_limit": 1,
                                "permission":{
                                    "type": 0,
                                    "specify_user_ids": [
                                        user_openid
                                    ]
                                }
                            }
                        },
                        {
                            "id": "button_2",
                            "render_data": {
                                "label": "命令列表",
                                "style": 1
                            },
                            "action": {
                                "type": 0,
                                "data": "https://m.q.qq.com/a/5cf068a222ca245be83fc91a03de03be",
                                "permission":{
                                    "type": 2
                                }
                            }
                        }
                    ]
                }
            ]
        }
    return default