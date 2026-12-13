# 提交与维护插件

## 官方插件维护（AxT-Team）

官方插件源码统一维护在本仓库 `plugins/<name>/` 目录下，目录名与 PyPI 包名一致：

1. 在 `plugins/<name>/` 放置 `pyproject.toml`、`src/<包名>/__init__.py`（`__meta__`）、`README.md`。
2. 打 tag 发布 PyPI 包：`git tag <包名去掉 axtbot-plugin- 前缀>-v<版本>`，例如 `atinfo-v1.0.3`。`release.yml` 会拆出目录与版本，只发布该包并上传 GitHub Release。
3. 更新根 `index.json` 中对应条目的 `version` 与 `updated_at`。
4. 提交变更并发起 PR。

## 第三方开发者：提交插件收录（PR 到索引）

第三方插件源码与 PyPI 包由开发者自行维护在自己的 GitHub 仓库，本仓库只登记索引条目：

1. 在自己的仓库开发插件、发布到 PyPI，并确保 `__meta__` 可正常被 AxTBot 加载。
2. Fork 本仓库，在根 `index.json` 的 `plugins` 数组追加一条元数据：

   ```json
   {
     "name": "我的插件",
     "version": "1.0.0",
     "author": "your-name",
     "description": "一句话说明功能",
     "pypi": "axtbot-plugin-my",
     "pypi_url": "https://pypi.org/project/axtbot-plugin-my/",
     "official": false,
     "category": "工具",
     "tags": ["标签"],
     "homepage": "https://github.com/your-name/axtbot-plugin-my",
     "repo": "https://github.com/your-name/axtbot-plugin-my",
     "updated_at": "2026-01-01T00:00:00Z"
   }
   ```

   字段说明见下节。网站右上角的「提交插件」会自动复制这段模板并打开编辑页。

3. 同步更新 `count` 为新条目数，`categories` 如新增分类则补上。
4. 发起 Pull Request。CI 会自动校验 `index.json` 结构、字段合法性、`pypi` 不重复，并克隆 `repo` 解析 `__meta__` 确认插件可加载。
5. 维护者 review 通过后合并，网站下次读取索引即生效。

## 索引字段校验规则

| 字段 | 要求 |
| --- | --- |
| `name` | 必填，非空展示名称 |
| `version` | 必填，非空版本号 |
| `author` | 必填，GitHub 用户名 |
| `description` | 必填，非空功能描述 |
| `pypi` | 必填，`^[a-zA-Z0-9][a-zA-Z0-9._-]*$`，全索引唯一 |
| `pypi_url` | 选填，PyPI 包地址 |
| `official` | 必填，布尔值；仅 AxT-Team 官方插件可为 `true` |
| `category` | 选填，需属于 `categories` 列表 |
| `tags` | 选填，字符串数组 |
| `homepage` / `repo` | 选填，需为 `http://` 或 `https://` 地址 |
| `updated_at` | 选填，ISO 8601 时间 |