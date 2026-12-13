#!/usr/bin/env python3
import json
import sys

base_path = sys.argv[1] if len(sys.argv) > 1 else "base_index.json"
head_path = "index.json"


def load_map(path):
    try:
        data = json.load(open(path, encoding="utf-8"))
    except Exception:
        return {}
    return {
        p.get("pypi", ""): (p.get("version", ""), p.get("repo", ""))
        for p in data.get("plugins", [])
        if isinstance(p, dict)
    }


base = load_map(base_path)
head = load_map(head_path)
changed = []
for pypi, (version, repo) in head.items():
    if base.get(pypi) != (version, repo):
        changed.append({"pypi": pypi, "repo": repo})

with open("changed_index.json", "w", encoding="utf-8") as f:
    json.dump(changed, f, ensure_ascii=False, indent=2)
print(f"变更条目: {len(changed)}")
for item in changed:
    print(f"  - {item['pypi']}")
