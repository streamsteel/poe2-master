#!/usr/bin/env python3
"""Compare GGPK-derived exports and list additions, removals, and changes.

Usage:
    python3 scripts/ggpk_diff.py --old-file a.json --new-file b.json
    python3 scripts/ggpk_diff.py --demo [--old 0.5.5] [--new 1.0.0]
    python3 scripts/ggpk_diff.py --help

Requires only the Python standard library. Input is a JSON object of section
objects keyed by identifiers such as skill ID, unique name, or modifier ID.
Prefer two local exports from poe2-toolkit, pathofexile-dat, or RePoE. The
optional demo fetches small files from RePoE and uses an empty baseline. It
does not compare real versions, clone a repository, or download the full GGPK.

Exit status: 0 success, 2 usage or local file/JSON errors, 3 demo fetch failure.
"""

import argparse
import json
import sys
import urllib.request

REPOE_RAW = "https://repoe-fork.github.io/repoe/poe2/"

# The demo fetches only these two files from RePoE's hosted export site.
# RePoE/data/ is generated locally and is not committed to the source repository.
DEMO_FILES = {
    "skills": "skills.json",
    "uniques": "uniques.json",
}


def fetch_json(url, timeout=30):
    req = urllib.request.Request(url, headers={"User-Agent": "poe2-rea-outlier/1.0"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def load_local(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def diff_dicts(old, new):
    """Return the added and removed IDs and both values of each changed row."""
    added = sorted(set(new) - set(old))
    removed = sorted(set(old) - set(new))
    changed = []
    for key in sorted(set(old) & set(new)):
        if old[key] != new[key]:
            changed.append({"key": key, "old": old[key], "new": new[key]})
    return {"added": added, "removed": removed, "changed": changed}


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Compare POE2 data exports and list additions, removals, and changes."
    )
    parser.add_argument("--demo", action="store_true",
                        help="Compare small hosted RePoE examples against an empty baseline.")
    parser.add_argument("--old", default="0.5.5", help="Old version label for the output.")
    parser.add_argument("--new", default="1.0.0", help="New version label for the output.")
    parser.add_argument("--old-file", help="Path to the old local JSON snapshot.")
    parser.add_argument("--new-file", help="Path to the new local JSON snapshot.")
    parser.add_argument("--out", help="Also save the diff to this JSON file.")
    args = parser.parse_args(argv)

    if args.old_file and args.new_file:
        try:
            old_data = load_local(args.old_file)
            new_data = load_local(args.new_file)
        except (OSError, json.JSONDecodeError) as exc:
            print(f"错误：读取本地文件失败：{exc}", file=sys.stderr)
            return 2
        source = f"本地文件：{args.old_file} / {args.new_file}"
    elif args.demo:
        old_data, new_data = {}, {}
        try:
            for name, fname in DEMO_FILES.items():
                data = fetch_json(REPOE_RAW + fname)
                # The current export demonstrates the format against an empty baseline.
                new_data[name] = data
        except Exception as exc:  # Report fetch failures without inventing data.
            print(f"错误：无法从 RePoE GitHub 拉取演示数据：{exc}", file=sys.stderr)
            print("提示：检查网络，或改用 --old-file/--new-file 传入本地导出。", file=sys.stderr)
            return 3
        old_data = {name: {} for name in DEMO_FILES}
        source = ("演示数据来源：RePoE 托管导出站 repoe-fork.github.io/repoe/poe2/，"
                  "仅拉 skills.json / uniques.json 小份文件；"
                  "RePoE 只保留最新版本，--demo 无法做真实跨版本 diff，"
                  "真实 diff 必须用本地两份 GGPK 导出。")
    else:
        parser.error("必须二选一：--demo，或同时给 --old-file 与 --new-file。")
        return 1

    result = {}
    for section in sorted(set(old_data) | set(new_data)):
        o = old_data.get(section, {}) if isinstance(old_data.get(section, {}), dict) else {}
        n = new_data.get(section, {}) if isinstance(new_data.get(section, {}), dict) else {}
        result[section] = diff_dicts(o, n)

    summary = {
        "source": source,
        "old_version": args.old,
        "new_version": args.new,
        "sections": {
            k: {"added": len(v["added"]), "removed": len(v["removed"]),
                "changed": len(v["changed"])}
            for k, v in result.items()
        },
        "diff": result,
    }
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            json.dump(summary, f, ensure_ascii=False, indent=2)
        print(f"已写入：{args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
