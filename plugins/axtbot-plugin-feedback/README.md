<div align="center">

# axtbot-plugin-feedback

_✨ 一个统一化的插件报错反馈系统 ✨_


<a href="https://pypi.python.org/pypi/axtbot-plugin-feedback">
    <img src="https://img.shields.io/pypi/v/axtbot-plugin-feedback.svg" alt="pypi">
</a>
<img src="https://img.shields.io/badge/python-3.11+-blue.svg" alt="python">

</div>

## 介绍

这是一个统一化的反馈引导插件：用户点击其他插件的反馈按钮后，会被引导至机器人设置页的「反馈与举报」提交问题！

## 安装方法

<details>
<summary>使用包管理器安装</summary>
在项目的插件目录下, 打开命令行, 根据你使用的包管理器, 输入相应的安装命令

<details>
<summary>pip</summary>

    pip install axtbot-plugin-feedback
</details>
<details>
<summary>pdm</summary>

    pdm add axtbot-plugin-feedback
</details>
<details>
<summary>poetry</summary>

    poetry add axtbot-plugin-feedback
</details>
</details>

<details>
<summary>使用源码安装</summary>
在项目的插件目录下，打开命令行，输入以下内容
```bash
git clone https://github.com/AxT-Team/AxTBot-PluginStore && cd AxTBot-PluginStore/plugins/axtbot-plugin-feedback
```

把src中的文件夹拷贝至插件目录下

打开项目根目录下的 `pyproject.toml` 文件, 在 `[tool.axtbot]` 部分追加写入

    plugins = ["axtbot_plugin_feedback"]

</details>


## 配置

无需任何配置。本插件不依赖主动推送权限与反馈群。

## 用法
对于其他想要加入该功能的插件，可以在发送报错的时候同时发送一个键盘，大概如下：
```json
{
    "rows": [
                {
                    "buttons": [
                        {
                            "id": "xxx功能:feedback",
                            "render_data": {
                                "label": "反馈",
                                "visited_label": "已反馈",
                                "style": 3
                            },
                            "action": {
                                "type": 1,
                                "data": "简短的报错摘要（建议 200 字符以内）",
                                "click_limit": 1,
                                "permission":{
                                    "type": 0,
                                    "specify_user_ids": [
                                        user_openid
                                    ]
                                }
                            }
                        }
                    ]
                }
            ]
}
```

请确保您的反馈按钮ID格式为 `xxxx:feedback`，传回的 `data` 可以是报错信息

这样 就可以被该插件读取并使用啦~

## 工作机制

用户点击反馈按钮后，插件会：

1. **立即应答回调**（`PUT /interactions/{id}`），避免用户端按钮转圈失败、平台停止推送互动
2. 以互动事件为凭证**被动回复**一条引导消息，告诉用户前往
   「机器人资料页 → 设置 → 底部 **反馈与举报**」提交问题与截图
3. 在日志中记录：功能名（按钮 ID 前缀）、用户/群 OpenID、按钮携带的摘要（可在 AxTBot 日志中搜索 `反馈插件`）

- 群聊场景优先发送 Markdown 引导卡片，失败时自动**降级为纯文本**；私聊场景发送纯文本
- 按钮反馈数据仅供日志留底，不做转发；完整报错堆栈请由各插件通过 `logger` 留底

> 注意：按钮 `data` 只适合放简短摘要（会被日志记录），插件本身的报错详情请写入日志，方便通过反馈时间点对齐定位。