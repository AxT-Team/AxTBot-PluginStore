#!/usr/bin/env python3
import json
import sys
import urllib.request


def fetch_json(url):
    req = urllib.request.Request(
        url, headers={"User-Agent": "AxTBot-PluginStore-VersionCheck"}
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


try:
    index = json.load(open("index.json", encoding="utf-8"))
except Exception as exc:
    print(f"无法解析 index.json: {exc}", file=sys.stderr)
    sys.exit(1)

updates = []
failures = []
for meta in index.get("plugins", []):
    pypi = meta.get("pypi", "")
    current = meta.get("version", "")
    if not pypi:
        continue
    try:
        data = fetch_json(f"https://pypi.org/pypi/{pypi}/json")
        latest = data["info"]["version"]
    except Exception as exc:
        print(f"[fail] {pypi}: 无法查询 PyPI ({exc})", file=sys.stderr)
        failures.append(
            {"pypi": pypi, "current_version": current, "error": str(exc)}
        )
        continue
    if latest != current:
        updates.append(
            {
                "pypi": pypi,
                "repo": meta.get("repo", ""),
                "current_version": current,
                "latest_version": latest,
            }
        )
        print(f"[update] {pypi}: {current} -> {latest}", file=sys.stderr)

with open("failures.json", "w", encoding="utf-8") as f:
    json.dump(failures, f, ensure_ascii=False, indent=2)

print(json.dumps(updates, ensure_ascii=False, indent=2))
