<div align="center">

# axtbot-plugin-jrrp

_✨ 官方插件包之一，可以通过‘jrrp’获取今日人品值 ✨_


<a href="https://pypi.python.org/pypi/axtbot-plugin-jrrp">
    <img src="https://img.shields.io/pypi/v/axtbot-plugin-jrrp.svg" alt="pypi">
</a>
<img src="https://img.shields.io/badge/python-3.11+-blue.svg" alt="python">

</div>

## 介绍

本插件为官方插件包之一，通过'/jrrp' 获取今日人品！

## 安装方法

<details>
<summary>使用包管理器安装</summary>
在项目的插件目录下, 打开命令行, 根据你使用的包管理器, 输入相应的安装命令

<details>
<summary>pip</summary>

    pip install axtbot-plugin-jrrp
</details>
<details>
<summary>pdm</summary>

    pdm add axtbot-plugin-jrrp
</details>
<details>
<summary>poetry</summary>

    poetry add axtbot-plugin-jrrp
</details>
</details>

<details>
<summary>使用源码安装</summary>
在项目的插件目录下，打开命令行，输入以下内容
```bash
git clone https://github.com/AxT-Team/AxTBot-PluginStore && cd AxTBot-PluginStore/plugins/axtbot-plugin-jrrp
```

把src中的文件夹拷贝至插件目录下

打开项目根目录下的 `pyproject.toml` 文件, 在 `[tool.axtbot]` 部分追加写入

    plugins = ["axtbot_plugin_jrrp"]

</details>

## 配置

本插件需要在.env中补充以下配置：
```bash
JRRP_IMAGE_URL="https://example.com/axtbot/" # 图片地址 接下来0-100的 JPG 图片会在这个目录下进行对应
JRRP_SIZE_0="#300px #100px" # 如下是 0 1-20 21-40 41-60 61-80 81-99 100 的不同JPG图片的宽高 建议设置
JRRP_SIZE_1_20="#87px #100px"
JRRP_SIZE_21_40="#125px #100px"
JRRP_SIZE_41_60="#120px #100px"
JRRP_SIZE_61_80="#100px #100px"
JRRP_SIZE_81_99="#115px #100px"
JRRP_SIZE_100="#264px #100px"
JRRP_DEFAULT_DATABASE="./data/jrrp.db" # 存储普通今日人品的数据库文件

JRRP_CUSTOM=false # 是否启用自定义模式 自定义模式下可设定下方的所有的CUS选项
JRRP_CUSJRRP=100  # 自定义今日人品数额
JRRP_CUSTOM1="您今日的人品值是：2025！！！"  # 自定义内容第一行
JRRP_CUSTOM2="AxT 团队在此祝福大家新年快乐~" # 自定义内容第二行
JRRP_CUSTOM3="在这喜庆的日子，祝您在新的一年里：万事如意，心想事成，顺风顺水顺财神！" # 第三行
JRRP_IMG="https://example.com/axtbot/100.jpg" # 自定义图片 不受上面的URL限制
JRRP_CUS_SIZE="#264px #100px" # 自定义图片宽高
JRRP_CUSTOM_DATABASE="./data/customjrrp.db" # 存储自定义今日人品的数据库文件 不建议使用同一个文件
```