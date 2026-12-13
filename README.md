# AxTBot 插件存库

本仓库是 AxTBot 插件商店的数据源与前端站点，同时集中维护 AxT-Team 官方插件源码。

## 目录结构

- `index.json`：全站唯一插件索引，收录所有官方与第三方插件。站点直接读取这一份文件，不再使用分片索引。
- `plugins/`：官方插件源码，目录名与 PyPI 包名一致，每个目录独立构建、独立发布。详见 [plugins/README.md](plugins/README.md)。
- `store/`：插件商店前端，基于 Vite + React + TypeScript。
- `.github/workflows/`：PR 校验、每日 PyPI 版本同步，以及 tag 触发的发版流水线。

## 安装插件

所有插件统一通过 PyPI 安装，例如：

```bash
pip install axtbot-plugin-help
```

## 收录与维护

- 官方插件：源码在本仓库 `plugins/` 下维护，通过 tag 发布到 PyPI。
- 第三方插件：源码与 PyPI 包由作者自行维护，Fork 本仓库后 PR 修改 `index.json` 即可申请收录。CI 会校验索引字段并解析插件 `__meta__`。

详细流程见 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 相关链接

- [AxTBot 框架](https://github.com/AxT-Team/AxTBot)
- [PyPI](https://pypi.org/search/?q=axtbot-plugin)
