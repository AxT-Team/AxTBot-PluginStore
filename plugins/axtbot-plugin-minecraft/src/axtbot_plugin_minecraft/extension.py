import aiohttp, asyncio, re

from app.modules import logger, get_plugin_config

from .config import Config

uapis = get_plugin_config(Config, "UAPI_")
_headers = {"Authorization": f"Bearer {uapis.key}"}
_BASE = "https://uapis.cn"


async def get_from_api(path: str):
    """请求 Uapis 接口，返回解析后的 JSON；失败时返回空 dict。"""
    url = f"{_BASE}/{path.lstrip('/')}"
    async with aiohttp.ClientSession() as session:
        try:
            async with session.get(url, headers=_headers) as resp:
                resp.raise_for_status()
                return await resp.json()
        except (aiohttp.ClientError, asyncio.TimeoutError) as e:
            logger.error(f"MC > 请求失败: {url} -> {e}")
            return {}

_hypixel_checker = None

async def get_hypixel_info(command, userid):
    global _hypixel_checker
    try:
        if _hypixel_checker is None:
            from hypixelcheck import HypixelCheck
            _hypixel_checker = HypixelCheck()
        result = await _hypixel_checker.execute_async(command, userid)
        if result is None:
            return "未知的命令。"
        return result
    except Exception as e:
        logger.error(f"Hypixel > 查询出错！错误信息：{str(e)}")
        return f"查询出错！错误信息：{str(e)}"


async def get_minecraft_uuid(username: str) -> str | None:
    url = f"https://api.mojang.com/users/profiles/minecraft/{username}"
    async with aiohttp.ClientSession() as session:
        try:
            async with session.get(url) as response:
                response.raise_for_status()
                data = await response.json()
                return data.get("id")
        except (aiohttp.ClientError, asyncio.TimeoutError) as e:
            logger.error(f"MC > 获取UUID请求错误: {e}")
            return None


async def get_player_history(uuid: str) -> str:
    result = await get_from_api(f"api/v1/game/minecraft/historyid?uuid={uuid}")
    history = result.get("history", []) if isinstance(result, dict) else []
    if not history:
        return "| 未查询到当前玩家的历史用户名信息 |"
    return "\n".join(
        f"| {entry.get('name')} - {entry.get('changedToAt') if entry.get('changedToAt') else '未变更'} |"
        for entry in history
    )


async def check_minecraft_online() -> str:
    async with aiohttp.ClientSession() as session:
        try:
            async with session.post("https://sessionserver.mojang.com/") as response:
                code = response.status
                status1 = "正常" if code == 403 else f"异常，返回码{code}"
        except (aiohttp.ClientError, asyncio.TimeoutError) as e:
            logger.error(f"MC > 会话验证请求错误: {e}")
            status1 = f"请求出错：{e}"

    async with aiohttp.ClientSession() as session:
        try:
            async with session.get("https://api.mojang.com/") as response:
                code = response.status
                statusall = await response.json()
                statusall = statusall.get("Status")
                if code == 404:
                    status2 = "正常"
                else:
                    status2 = f"异常，返回码{code}，在线状态{statusall}"
        except (aiohttp.ClientError, asyncio.TimeoutError) as e:
            logger.error(f"MC > API服务请求错误: {e}")
            status2 = f"请求出错：{e}"

    return f"""===MC验证服务器在线状态===
| 会话验证：{status1}
| API服务：{status2}"""


async def get_minecraft_info(address: str) -> str:
    if not address:
        return "请提供服务器地址，例如：/mcping mc.hypixel.net"
    result = await get_from_api(f"api/v1/game/minecraft/serverstatus?server={address}")
    return await create_text(result) if result else "## AxTBot | MC服务器查询\n> 很抱歉，您所查询的服务器不在线！"


async def create_text(data) -> str:
    if not isinstance(data, dict):
        return "## AxTBot | MC服务器查询\n> 很抱歉，您所查询的服务器不在线！"
    status = data.get("online", False)
    if not status:
        return "## AxTBot | MC服务器查询\n> 很抱歉，您所查询的服务器不在线！"
    description = data.get("motd_clean", "空")
    ip = data.get("ip", "未知")
    port = data.get("port", "未知")
    players_online = data.get("players", "0")
    players_max = data.get("max_players", "未知")
    version = data.get("version", "未知")
    if not isinstance(description, str):
        description = str(description)
    # 处理描述中的特殊字符和颜色代码（例如 §a, §c等）
    description = re.sub(r"§[0-9a-fk-or]", "", description).strip()

    return f"""## AxTBot | MC服务器查询
> **状态**: 在线
> **IP**: {ip}
> **端口**: {port}
> **在线人数**: {players_online}/{players_max}
> **版本**: {version}

---

### 服务器描述
{description}

---

> ⚠️ **合规提示**
> 请确保服务器描述、版本等信息合法合规。
> 若因查询内容含有违规信息导致封禁，将受到管控与二次审查。"""
