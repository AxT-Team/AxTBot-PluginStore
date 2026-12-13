"""
Config file for axtbot_plugin_jrrp

Author: AxT-Team
Organization: AxT-Team
"""
from pydantic import BaseModel


class JrrpConfig(BaseModel):
    """今日人品插件配置，可通过 .env 中 JRRP_ 前缀的环境变量覆盖"""

    # jrrp图片链接（如https://static.axtn.net/axtbot/0.jpg，则填入https://static.axtn.net/axtbot/，带末尾斜杠/）
    image_url: str = "https://static.axtn.net/axtbot/"

    # 自定义jrrp（开关打开时，cusjrrp 必须为合法整数）
    custom: bool = False  # 开关
    cusjrrp: int = 100  # jrrp值

    custom1: str = "您今日的人品值是：2025！！！"  # 段落1
    custom2: str = "AxT 团队在此祝福大家新年快乐~"  # 段落2
    custom3: str = (
        "在这喜庆的日子，祝您在新的一年里：万事如意，心想事成，顺风顺水顺财神！"  # 段落3
    )
    img: str = "https://static.axtn.net/axtbot/100.jpg"  # 图片URL
    cus_size: str = "#264px #100px"  # 图片尺寸

    # 默认尺寸
    size_0: str = "#300px #100px"
    size_1_20: str = "#87px #100px"
    size_21_40: str = "#125px #100px"
    size_41_60: str = "#120px #100px"
    size_61_80: str = "#100px #100px"
    size_81_99: str = "#115px #100px"
    size_100: str = "#264px #100px"

    # 数据库名称
    default_database: str = "./data/jrrp.db"
    custom_database: str = "./data/customjrrp.db"
