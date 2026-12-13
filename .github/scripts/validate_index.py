#!/usr/bin/env python3
import json
import re
import sys

REQUIRED = ("name", "version", "author", "description", "pypi", "official")
PYPI_RE = re.compile(r"^[a-zA-Z0-9][a-zA-Z0-9._-]*$")
URL_RE = re.compile(r"^https?://")

errors = []
try:
    index = json.load(open("index.json", encoding="utf-8"))
except Exception as exc:
    print(f"::error::无法解析 index.json: {exc}")
    sys.exit(1)

for field in ("count", "updated_at", "categories", "plugins"):
    if field not in index:
        errors.append(f"索引缺少字段: {field}")

plugins = index.get("plugins", [])
if not isinstance(plugins, list):
    print("::error::plugins 必须是数组")
    sys.exit(1)

seen = set()
categories = set(index.get("categories", []))
for i, item in enumerate(plugins):
    label = f"plugins[{i}]"
    if not isinstance(item, dict):
        errors.append(f"{label}: 条目必须是对象")
        continue
    for field in REQUIRED:
        if field not in item or item[field] in (None, ""):
            errors.append(f"{label}: 缺少或空字段 {field}")
    pypi = item.get("pypi", "")
    if pypi and not PYPI_RE.match(pypi):
        errors.append(f"{label}: pypi 名非法: {pypi}")
    if pypi in seen:
        errors.append(f"{label}: pypi 重复: {pypi}")
    seen.add(pypi)
    if not isinstance(item.get("official"), bool):
        errors.append(f"{label}: official 必须是布尔值")
    cat = item.get("category")
    if cat and categories and cat not in categories:
        errors.append(f"{label}: category 未在 categories 中声明: {cat}")
    tags = item.get("tags", [])
    if not isinstance(tags, list) or not all(isinstance(t, str) for t in tags):
        errors.append(f"{label}: tags 必须是字符串数组")
    for url_field in ("pypi_url", "homepage", "repo"):
        url = item.get(url_field)
        if url and not URL_RE.match(url):
            errors.append(f"{label}: {url_field} 非法: {url}")

if "count" in index and index["count"] != len(plugins):
    errors.append(f"count={index['count']} 与实际条目数 {len(plugins)} 不一致")

for err in errors:
    print(f"::error::{err}")

if errors:
    print(f"校验失败，共 {len(errors)} 处问题")
    sys.exit(1)

print(f"校验通过：{len(plugins)} 个插件")
with open("index_meta.json", "w", encoding="utf-8") as f:
    json.dump({"plugins": [{"pypi": p["pypi"], "repo": p.get("repo", "")} for p in plugins]}, f, ensure_ascii=False)
