#!/usr/bin/env python3
"""Rank theoretical skill DPS by deviation from the category median.

Usage:
    python3 scripts/dps_outlier.py --input skills.json [--out result.json]
    python3 scripts/dps_outlier.py --help

Requires only the Python standard library. Accepts a list of skill objects
or a JSON object with a skills list. Each skill needs a name and numeric dps.
Missing category values are grouped together.

A value more than 30% above the median is yellow, more than 50% is red, and
all others are normal. Treat the results as candidates for PoB2 verification,
not confirmed damage. Exit status 0 means success and 2 means a usage or input
error.
"""

import argparse
import json
import statistics
import sys


def load_input(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    if isinstance(data, dict):
        data = data.get("skills", [])
    if not isinstance(data, list):
        raise ValueError("输入 JSON 顶层应为列表，或含 skills 列表的对象。")
    rows = []
    for item in data:
        if not isinstance(item, dict) or "name" not in item or "dps" not in item:
            raise ValueError(f"条目缺少 name/dps 字段：{item!r}")
        if not isinstance(item["dps"], (int, float)):
            raise ValueError(f"dps 必须是数字：{item!r}")
        rows.append({
            "name": str(item["name"]),
            "category": str(item.get("category", "全部")),
            "dps": float(item["dps"]),
        })
    if not rows:
        raise ValueError("输入为空，没有可检测的技能。")
    return rows


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Flag skill DPS above its category median: >30% yellow, >50% red."
    )
    parser.add_argument("--input", required=True, help="Path to the input JSON file.")
    parser.add_argument("--out", help="Also save the results to this JSON file.")
    args = parser.parse_args(argv)

    try:
        rows = load_input(args.input)
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(f"错误：输入读取失败：{exc}", file=sys.stderr)
        return 2

    by_cat = {}
    for r in rows:
        by_cat.setdefault(r["category"], []).append(r)

    results = []
    for cat, items in sorted(by_cat.items()):
        median = statistics.median([i["dps"] for i in items])
        for item in items:
            ratio = (item["dps"] - median) / median if median else 0.0
            if ratio > 0.5:
                flag = "red"
            elif ratio > 0.3:
                flag = "yellow"
            else:
                flag = "normal"
            results.append({
                "name": item["name"],
                "category": cat,
                "dps": item["dps"],
                "median": median,
                "deviation_pct": round(ratio * 100, 1),
                "flag": flag,
            })

    results.sort(key=lambda r: r["deviation_pct"], reverse=True)
    out = {
        "thresholds": {"yellow_pct": 30, "red_pct": 50},
        "note": "离群值只是可疑排序，不是结论；定论须过 PoB2 验算，查不到标 [PoB2未模拟]。",
        "results": results,
    }
    print(json.dumps(out, ensure_ascii=False, indent=2))
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            json.dump(out, f, ensure_ascii=False, indent=2)
        print(f"已写入：{args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
