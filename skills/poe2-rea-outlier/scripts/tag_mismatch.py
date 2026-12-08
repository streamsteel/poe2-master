#!/usr/bin/env python3
"""Tag 错配检测脚本：输入技能 tag 与辅助宝石 tag，找出不该吃的辅助能吃上的组合。

用法：
    python3 scripts/tag_mismatch.py --input tags.json [--out result.json]
    python3 scripts/tag_mismatch.py --help

依赖：仅 Python 标准库。
输入 JSON 格式：
    {
      "skills": [{"name": "旋龍", "tags": ["近战", "范围"]}, ...],
      "supports": [{"name": "元素穿透", "tags": ["法术", "元素"], "applies_to": ["法术"]}, ...],
      "links": [{"skill": "旋龍", "support": "元素穿透"}, ...]
    }
    links 缺失时，对每个技能 × 每个辅助都检查一遍。
判定：某辅助的 applies_to 含某个 tag，而该技能的 tags 里没有这个 tag，
      且该 tag 不在 allowlist 里，则记为错配嫌疑。
退出码：0 成功；1 参数错误；2 输入文件读取/格式错误。
注意：输出只是“嫌疑”，不是定罪；必须进 PoB2 验算再进游戏实测。
"""

import argparse
import json
import sys

# 明确不算错配的通用 tag：几乎所有技能都可接受的辅助类型。
ALLOWLIST = {"持续时间", "范围", "速度"}


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="检测技能 tag 与辅助宝石 tag 的错配嫌疑。"
    )
    parser.add_argument("--input", required=True, help="输入 JSON 文件路径")
    parser.add_argument("--out", help="把结果写到该 JSON 文件（不写则只打印）")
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
