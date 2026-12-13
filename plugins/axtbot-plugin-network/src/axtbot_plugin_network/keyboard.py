kb = {
    "rows": [
                {
                    "buttons": [
                        {
                            "id": "button_1",
                            "render_data": {
                                "label": "查IP/域名",
                                "style": 0
                            },
                            "action": {
                                "type": 2,
                                "data": "/ipinfo ",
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
kb2 = {
    "rows": [
                {
                    "buttons": [
                        {
                            "id": "button",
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

kb3 = {
    "rows": [
                {
                    "buttons": [
                        {
                            "id": "button_1",
                            "render_data": {
                                "label": "获取域名延迟",
                                "style": 0
                            },
                            "action": {
                                "type": 2,
                                "data": "/ping ",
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

kb4 = {
    "rows": [
                {
                    "buttons": [
                        {
                            "id": "button_1",
                            "render_data": {
                                "label": "查询Whois信息",
                                "style": 0
                            },
                            "action": {
                                "type": 2,
                                "data": "/whois ",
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

menu = f"""## AxTBot | 网络信息

可用命令：
- [/ipinfo IP地址/域名](mqqapi://aio/inlinecmd?command=%2Fipinfo%20&enter=false&reply=false)
- [/ping IP地址/域名](mqqapi://aio/inlinecmd?command=%2Fping%20&enter=false&reply=false)
- [/whois 域名](mqqapi://aio/inlinecmd?command=%2Fwhois%20&enter=false&reply=false)

---
> 数据来源：[Uapis](https://uapis.cn)
"""