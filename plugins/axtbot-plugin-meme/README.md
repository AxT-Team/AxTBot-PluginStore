<div align="center">

# axtbot-plugin-meme

_✨ 官方插件包之一，通过 '/meme' 生成表情包 ✨_


<a href="https://pypi.python.org/pypi/axtbot-plugin-meme">
    <img src="https://img.shields.io/pypi/v/axtbot-plugin-meme.svg" alt="pypi">
</a>
<img src="https://img.shields.io/badge/python-3.11+-blue.svg" alt="python">

</div>

## 介绍

该插件为官方插件包之一，通过`/meme`生成表情包

## 安装方法

<details>
<summary>使用包管理器安装</summary>
在项目的插件目录下, 打开命令行, 根据你使用的包管理器, 输入相应的安装命令

<details>
<summary>pip</summary>

    pip install axtbot-plugin-meme
</details>
<details>
<summary>pdm</summary>

    pdm add axtbot-plugin-meme
</details>
<details>
<summary>poetry</summary>

    poetry add axtbot-plugin-meme
</details>
</details>

<details>
<summary>使用源码安装</summary>
在项目的插件目录下，打开命令行，输入以下内容
```bash
git clone https://github.com/AxT-Team/AxTBot-PluginStore && cd AxTBot-PluginStore/plugins/axtbot-plugin-meme
```

把src中的文件夹拷贝至插件目录下

打开项目根目录下的 `pyproject.toml` 文件, 在 `[tool.axtbot]` 部分追加写入

    plugins = ["axtbot_plugin_meme"]

</details>


## 配置
在安装结束后，需要在 `.env` 中配置如下内容
```bash
UAPI_KEY=uapi-xxxxxxxxxxxxxxxxxxxxxxxx
```

## 用法
使用 `@机器人 /meme` 获取菜单

## 可选依赖
- [axtbot-plugin-feedback](https://github.com/AxT-Team/AxTBot-PluginStore/tree/main/plugins/axtbot-plugin-feedback)