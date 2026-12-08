#!/usr/bin/env python3
"""Validate the length of the bundled league-start search regex.

Usage:
    python3 scripts/regex_build.py [--parts defense,map_good,map_avoid]
    python3 scripts/regex_build.py --help

Requires only the Python standard library. The exact localized pattern is in
assets/master-regex.txt. Sources disagree on the limit (250 vs. 50), so the
default 250-character budget is a working assumption, not a verified 1.0 limit.

Exit codes: 0 within budget, 1 for unknown parts, 2 if the master expression
is missing or exceeds the limit. argparse also uses 2 for invalid arguments.
"""

import argparse
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
MASTER_FILE = HERE.parent / "assets" / "master-regex.txt"
LIMIT = 250

# Localized descriptions by category. The master pattern is stored separately.
PARTS = {
    "master": "总正则（任务给定的开季常用串）",
    "defense": "通用防御扫货：最大生命 / 能量护盾 / 抗性",
    "map_good": "地图好词：稀有度 / 数量 / pack size",
    "map_avoid": "地图避雷：排除元素反射 / 无法回复 / 回复降低",
    "map_drop": "异界石高掉率：500%+ 掉率",
}


def load_master():
    try:
        text = MASTER_FILE.read_text(encoding="utf-8")
    except OSError as exc:
        print(f"错误：读不到 {MASTER_FILE}：{exc}", file=sys.stderr)
        return None
    # Read the first nonempty, non-comment line as the master expression.
    for line in text.splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            return line
    return None


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Validate the bundled PoE2 league-start search regex against a character budget."
    )
    parser.add_argument("--parts", default="master",
                        help="Comma-separated categories to describe: master,defense,map_good,map_avoid,map_drop (default: master).")
    parser.add_argument("--limit", type=int, default=LIMIT,
                        help="Character budget (default: 250, not a verified 1.0 search limit).")
    args = parser.parse_args(argv)

    wanted = [p.strip() for p in args.parts.split(",") if p.strip()]
    unknown = [p for p in wanted if p not in PARTS]
    if unknown:
        print(f"错误：未知片段：{unknown}，可用：{sorted(PARTS)}", file=sys.stderr)
        return 1

    master = load_master()
    if master is None:
        print("错误：master-regex.txt 里没有可用的总正则。", file=sys.stderr)
        return 2

    # Only the master expression is validated here. See references/regex-guide.md
    # for alternatives. Do not synthesize unverified patterns.
    if wanted != ["master"]:
        print("提示：除 master 外的片段文本见 references/regex-guide.md，"
              "本脚本只校验 master 总正则；指定片段说明如下：")
        for p in wanted:
            print(f"  - {p}：{PARTS[p]}")
    regex = master
    length = len(regex)
    ok = length <= args.limit
    print(f"总正则（{length} 字符，上限 {args.limit}，{'通过' if ok else '超长'}）：")
    print(regex)
    print(f"来源：任务给定的开季常用串；250 字符上限待 1.0 核实。")
    if not ok:
        print(f"错误：总正则 {length} 字符，超过上限 {args.limit}，请删词缀后重试。",
              file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
