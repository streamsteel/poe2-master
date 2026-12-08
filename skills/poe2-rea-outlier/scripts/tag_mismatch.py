#!/usr/bin/env python3
"""Flag possible mismatches between skill tags and support gem requirements.

Usage:
    python3 scripts/tag_mismatch.py --input tags.json [--out result.json]
    python3 scripts/tag_mismatch.py --help

Requires only the Python standard library. Input is a JSON object containing
skills (name and tags), supports (name, tags, and applies_to), and optional
links (skill and support names). If links is empty or missing, check every
skill/support pair. Flag a required tag if it is missing from both the skill
tags and the allowlist.

Results are candidates for PoB2 and regular gameplay checks, not proof of
compatibility. Exit status 0 means success and 2 means a usage or input error.
"""

import argparse
import json
import sys

# These common tags are excluded from mismatch checks. Preserve the data locale.
ALLOWLIST = {"持续时间", "范围", "速度"}


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Flag possible mismatches between skill and support gem tags."
    )
    parser.add_argument("--input", required=True, help="Path to the input JSON file.")
    parser.add_argument("--out", help="Also save the results to this JSON file.")
    args = parser.parse_args(argv)

    try:
        with open(args.input, encoding="utf-8") as f:
            data = json.load(f)
        skills = {s["name"]: set(s.get("tags", [])) for s in data["skills"]}
        supports = {s["name"]: s for s in data["supports"]}
    except (OSError, json.JSONDecodeError, KeyError, TypeError) as exc:
        print(f"错误：输入读取失败：{exc}", file=sys.stderr)
        print("输入须含 skills（name/tags）与 supports（name/tags/applies_to）。",
              file=sys.stderr)
        return 2

    links = data.get("links")
    if not links:
        links = [{"skill": sk, "support": sp} for sk in skills for sp in supports]

    mismatches = []
    checked = 0
    for link in links:
        sk_name, sp_name = link.get("skill"), link.get("support")
        if sk_name not in skills or sp_name not in supports:
            print(f"警告：跳过未知条目：{link!r}", file=sys.stderr)
            continue
        checked += 1
        skill_tags = skills[sk_name]
        support = supports[sp_name]
        bad = [t for t in support.get("applies_to", [])
               if t not in skill_tags and t not in ALLOWLIST]
        if bad:
            mismatches.append({
                "skill": sk_name,
                "skill_tags": sorted(skill_tags),
                "support": sp_name,
                "support_tags": sorted(support.get("tags", [])),
                "mismatched_tags": bad,
            })

    out = {
        "checked_pairs": checked,
        "mismatch_count": len(mismatches),
        "note": "错配只是嫌疑，不是定罪；须进 PoB2 验算再进游戏实测。",
        "mismatches": mismatches,
    }
    print(json.dumps(out, ensure_ascii=False, indent=2))
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            json.dump(out, f, ensure_ascii=False, indent=2)
        print(f"已写入：{args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
