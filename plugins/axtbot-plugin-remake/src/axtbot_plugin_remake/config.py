from pydantic import BaseModel


class RemakeConfig(BaseModel):
    """重开模拟器插件配置，可通过 .env 中 REMAKE_ 前缀的环境变量覆盖"""

    # 自定义开关（打开时，custom_location / custom_objects 生效）
    custom: bool = False
    custom_location: str = "上海·AxT社区"
    custom_objects: str = "Darf"

    # 数据库名称
    default_database: str = "./data/remake.db"
