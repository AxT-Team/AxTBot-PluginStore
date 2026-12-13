#!/usr/bin/env python3
import datetime
import json
import os
import sys

index_path = "index.json"
pypi_name = os.environ.get("PYPI_NAME", "")
new_version = os.environ.get("NEW_VERSION", "")
if not pypi_name:
    print("PYPI_NAME 未设置", file=sys.stderr)
    sys.exit(1)
if not new_version:
    print("NEW_VERSION 未设置", file=sys.stderr)
    sys.exit(1)

try:
    index = json.load(open(index_path, encoding="utf-8"))
except Exception as exc:
    print(f"无法解析 index.json: {exc}", file=sys.stderr)
    sys.exit(1)

now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
found = False
for plugin in index.get("plugins", []):
    if plugin.get("pypi") == pypi_name:
        plugin["version"] = new_version
        plugin["updated_at"] = now
        found = True
        break

if not found:
    print(f"索引中未找到 {pypi_name}", file=sys.stderr)
    sys.exit(1)

index["updated_at"] = now
with open(index_path, "w", encoding="utf-8") as f:
    json.dump(index, f, ensure_ascii=False, indent=2)
    f.write("\n")
print(f"已将 {pypi_name} 更新到 {new_version}")
