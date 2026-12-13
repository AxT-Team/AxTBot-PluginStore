# 官方插件源码

本目录存放 AxT-Team 官方插件的源码。目录名与 PyPI 包名一致，例如 `axtbot-plugin-atinfo`。

每个插件目录保留独立包结构：

```
axtbot-plugin-atinfo/
├── pyproject.toml                       pdm-backend 构建配置
├── README.md
└── src/axtbot_plugin_atinfo/__init__.py  __meta__ 定义
```

## 发布

打 tag 即可发布对应插件到 PyPI，tag 格式为 `<目录去掉前缀>-v<版本>`：

```
git tag atinfo-v1.0.3 && git push origin atinfo-v1.0.3
```

`release.yml` 会从 tag 拆出插件目录与版本号，只对 `plugins/axtbot-plugin-atinfo/` 构建并用 PyPI 官方 action 发布，同时上传 GitHub Release。

> 迁移 PyPI trusted publisher 时，需要将这里每个包的受信任发布者指向本仓库的 `release.yml`（仓库 `AxTBot-PluginStore`，工作流 `release.yml`，Environment 留空）。
