#!/usr/bin/env python3
"""DPS 离群值检测脚本：输入技能理论 DPS 列表，按同类中位数算离群程度。

用法：
    python3 scripts/dps_outlier.py --input skills.json [--out result.json]
    python3 scripts/dps_outlier.py --help

依赖：仅 Python 标准库。
输入 JSON 格式：
    {"skills": [{"name": "瓦斯之箭", "category": "弓", "dps": 12345}, ...]}
    或直接一个列表 [{"name": ..., "category": ..., "dps": ...}, ...]。
    category 缺失时全部技能归为同一类；dps 必须是数字。
判定：高出同类中位数 >30% 标黄（yellow），>50% 标红（red），其余为 normal。
退出码：0 成功；1 参数错误；2 输入文件读取/格式错误。
注意：输出的只是“可疑”排序，不是结论；定论必须过 PoB2 验算，查不到标 [PoB2未模拟]。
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
        description="检测技能 DPS 离群值：>30% 标黄，>50% 标红。"
    )
    parser.add_argument("--input", required=True, help="输入 JSON 文件路径")
    parser.add_argument("--out", help="把结果写到该 JSON 文件（不写则只打印）")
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
