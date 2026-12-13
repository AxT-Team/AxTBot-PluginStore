## 变更说明

- 插件名称与版本：
- 变更类型（第三方插件收录 / 第三方插件版本更新 / 官方插件维护 / 索引或网站维护）：
- PyPI 包名：
- 插件源码仓库：

## 检查清单

- [ ] 已更新根 `index.json`，且 `count` 与实际条目数一致
- [ ] 条目字段合法、`pypi` 在索引中唯一、`category` 属于 `categories`
- [ ] 第三方插件源码与 PyPI 包维护在独立仓库，本 PR 只改索引
- [ ] 官方插件源码改动位于 `plugins/<包名>/`，`__meta__` 字段与索引一致
- [ ] 已本地启动 `store/` 确认网站能读到最新索引
- [ ] 未包含硬编码密钥

> 收录流程详见 [CONTRIBUTING.md](../CONTRIBUTING.md)。CI 会自动校验 `index.json` 并克隆 `repo` 解析 `__meta__`。
