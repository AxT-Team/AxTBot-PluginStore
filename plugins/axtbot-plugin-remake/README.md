<div align="center">

# axtbot-plugin-remake

_✨ 官方插件包之一，通过'/remake'开启你的重开人生 ✨_

</div>

## 介绍

本插件为官方插件包之一，通过 `/remake` 随机生成你「重开」后的出生地点与身份（物品 / 人物）。每天每位用户仅可重开一次。

## 安装方法

<details>
<summary>使用包管理器安装</summary>
在项目的插件目录下, 打开命令行, 根据你使用的包管理器, 输入相应的安装命令

<details>
<summary>pip</summary>

    pip install axtbot-plugin-remake
</details>
<details>
<summary>pdm</summary>

    pdm add axtbot-plugin-remake
</details>
<details>
<summary>poetry</summary>

    poetry add axtbot-plugin-remake
</details>
</details>

<details>
<summary>使用源码安装</summary>
在项目的插件目录下，打开命令行，输入以下内容
```bash
git clone https://github.com/AxT-Team/AxTBot-PluginStore && cd AxTBot-PluginStore/plugins/axtbot-plugin-remake
```

把本文件夹拷贝至插件目录下即可。

</details>

## 配置

本插件需要在 `.env` 中补充以下配置（不填则使用默认值，可直接运行）：

```bash
REMAKE_CUSTOM=false                       # 是否启用自定义模式
REMAKE_CUSTOM_LOCATION="上海·AxT社区"       # 自定义重开地点
REMAKE_CUSTOM_OBJECTS="Darf"              # 自定义重开身份（物品/人物）
REMAKE_DEFAULT_DATABASE="./data/remake.db" # 存储重开记录的数据库文件
```

> 默认地点 / 身份池位于插件内 `remake_default_set`，首次运行时会自动写入 `./data/remake.json`，可自行修改该文件以自定义随机池（需关闭 `REMAKE_CUSTOM`）。
