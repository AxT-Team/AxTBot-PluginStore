import re, aiohttp

from app import on_command
from app.classes import Message, PluginMetadata, Markdown, Keyboard
from app.modules import logger, get_plugin_config

from .config import Config
from .keyboard import kb, kb2, kb3, kb4, menu
from .tool import translate_domain_status

__meta__ = PluginMetadata(
    name="获取网络信息",
    version="1.0.0",
    author="Shanshui2024",
    description="该插件为官方插件包之一，用于获取网络信息、IP信息、域名Whois等",
    official=True,
)

plugin_config = get_plugin_config(Config, "UAPI_")
headers = {"Authorization": f"Bearer {plugin_config.key}"}

@on_command("ipinfo")
async def ipinfo_handler(event: Message):
    msg = event.content.replace("/ipinfo", "")
    msg = msg.replace(" ", "")
    host = re.sub(r'^https?://', '', msg, flags=re.IGNORECASE)
    if host:
        async with aiohttp.ClientSession() as session:
            try:
                async with session.get(f"https://uapis.cn/api/v1/network/ipinfo?ip={host}", headers=headers) as response:
                    if response.status == 200:
                        info = await response.json()
                        contents = "## AxTBot | IP信息" + "\n" + \
                                "> IP: " + info.get("ip", "未知") + "\n\n" + \
                                "> 开始 IP: " + info.get("beginip", "未知") + "\n" + \
                                "> 结束 IP: " + info.get("endip", "未知") + "\n" + \
                                "> 归属地: " + info.get("region", "未知") + "\n" + \
                                "> 经纬度: " + str(info.get("longitude", "未知")) + "," + str(info.get("latitude", "未知")) + "\n" + \
                                "> ISP: " + str(info.get("isp", "未知")) + "\n" + \
                                "> LLC: " + info.get("llc", "未知") + "\n" + \
                                "> ASN: " + str(info.get("asn", "未知")) + "\n\n" + \
                                "---" + "\n" + \
                                "> 数据来源：[Uapis](https://uapis.cn/)"
                        await event.reply(markdown=Markdown(content=contents),keyboard=Keyboard(content=kb), quote=False)
                    else:
                        message = await response.json()
                        message = message["message"]
                        contents = f"""## AxTBot | IP信息
**错误！** 您输入的域名不正确，详细信息：
> {message}"""
                        await event.reply(markdown=Markdown(content=contents),keyboard=Keyboard(content=kb2), quote=False)
            except Exception as e:
                contents = f"""## AxTBot | IP信息

**错误！** 机器人返回了报错！详细信息：
> {e}"""
                await event.reply(markdown=Markdown(content=contents),keyboard=Keyboard(content=kb), quote=False)
                raise
    else:
        await event.reply(markdown=Markdown(content=menu) ,keyboard=Keyboard(content=kb2), quote=False)

@on_command("ping")
async def ping_handler(event: Message):
    msg = event.content.replace("/ping", "").replace(" ", "")
    if msg:
        async with aiohttp.ClientSession() as session:
            try:
                async with session.get(f"https://uapis.cn/api/v1/network/ping?host={msg}", headers=headers) as response:
                    if response.status == 200:
                        info = await response.json()
                        contents = "## AxTBot | IP信息" + "\n" + \
                                "> 主机名: " + info.get("host", "未知") + "\n" + \
                                "> IP: " + info.get("ip", "未知") + "\n\n" + \
                                "> 归属地: " + info.get("location", "未知") + "\n" + \
                                "> 最大延迟: " + str(info.get("max", "未知")) + "ms\n" + \
                                "> 最小延迟: " + str(info.get("min", "未知")) + "ms\n" + \
                                "> 平均延迟: " + str(info.get("avg", "未知")) + "ms\n\n" + \
                                "---" + "\n" + \
                                "> 数据来源：[Uapis](https://uapis.cn/)"
                        await event.reply(markdown=Markdown(content=contents),keyboard=Keyboard(content=kb3), quote=False)
                    else:
                        message = await response.json()
                        message = message["message"]
                        contents = f"""## AxTBot | Ping
**错误！** 您输入的域名不正确，详细信息：
> {message}"""
                        await event.reply(markdown=Markdown(content=contents),keyboard=Keyboard(content=kb2), quote=False)
            except Exception as e:
                contents = f"""## AxTBot | Ping

**错误！** 机器人返回了报错！详细信息：
> {e}"""
                await event.reply(markdown=Markdown(content=contents),keyboard=Keyboard(content=kb3), quote=False)
                raise
    else:
        await event.reply(markdown=Markdown(content=menu) ,keyboard=Keyboard(content=kb3), quote=False)

@on_command("whois")
async def whois_handler(event: Message):
    msg = event.content.replace("/whois", "").replace(" ", "")
    msg = re.sub(r'^https?://', '', msg, flags=re.IGNORECASE)
    if msg:
        async with aiohttp.ClientSession() as session:
            try:
                async with session.get(f"https://uapis.cn/api/v1/network/whois?domain={msg}&format=json", headers=headers) as response:
                    if response.status == 200:
                        info = await response.json()
                        info = info.get("whois", None)
                        domain = info.get("domain", {})
                        registrar = info.get("registrar", {})
                        domain_status = domain.get("status", [])
                        domain_status_translated = translate_domain_status(domain_status)
                        domain_status_str = "\n".join([status for status in domain_status_translated])
                        name_servers = domain.get("name_servers", [])
                        dns_str = "\n".join([dns for dns in name_servers])
                        contents = "## AxTBot | Whois信息" + "\n" + \
                                "> 注册邮箱: " + registrar.get("email", "未知").replace(".", ",") + "\n" + \
                                "> 注册电话: " + registrar.get("phone", "未知") + "\n" + \
                                "> 注册公司: " + registrar.get("name", "未知").replace(".", ",") + "\n" + \
                                "> 注册日期: " + domain.get("created_date_in_time", "未知").replace("T", " ").replace("Z", "") + "\n" + \
                                "> 更新日期: " + domain.get("updated_date_in_time", "未知").replace("T", " ").replace("Z", "") + "\n" + \
                                "> 过期日期: " + domain.get("expiration_date_in_time", "未知").replace("T", " ").replace("Z", "") + "\n\n" + \
                                "---" + "\n\n" + \
                                f"""```域名状态
{domain_status_str}
```\n""" + "\n\n" + \
                                "---" + "\n\n" + \
                                f"""```DNS记录
{dns_str}
```\n""" + "\n\n" + \
                                "---" + "\n" + \
                                "> 数据来源：[Uapis](https://uapis.cn/)"
                        await event.reply(markdown=Markdown(content=contents),keyboard=Keyboard(content=kb4), quote=False)
                    else:
                        message = await response.json()
                        message = message["message"]
                        contents = f"""## AxTBot | Whois
**错误！** 您输入的域名不正确，详细信息：
> {message}"""
                        await event.reply(markdown=Markdown(content=contents),keyboard=Keyboard(content=kb2), quote=False)
            except Exception as e:
                contents = f"""## AxTBot | Whois

**错误！** 机器人返回了报错！详细信息：
> {e}"""
                await event.reply(markdown=Markdown(content=contents),keyboard=Keyboard(content=kb4), quote=False)
                raise
    else:
        await event.reply(markdown=Markdown(content=menu) ,keyboard=Keyboard(content=menu), quote=False)