#!/usr/bin/env python3
"""拼总正则并校验长度：从 assets/master-regex.txt 的片段拼出开季常用总正则。

用法：
    python3 scripts/regex_build.py [--parts defense,map_good,map_avoid]
    python3 scripts/regex_build.py --help

依赖：仅 Python 标准库。
总正则来源：任务给定的开季常用串，见 assets/master-regex.txt；
250 字符上限待 1.0 核实（来源说法冲突：250 vs 50，以 250 为准）。
退出码：0 通过（<=250 字符）；1 参数错误；2 总正则超长或片段文件缺失。
"""

import argparse
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
MASTER_FILE = HERE.parent / "assets" / "master-regex.txt"
LIMIT = 250

# 片段名 -> 说明（片段本体以 master-regex.txt 为准，这里只做选择与说明）。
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
    # 第一行非注释、非空行即总正则本体。
    for line in text.splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            return line
    return None


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="拼 POE2 开季常用总正则并校验是否 <= 250 字符。"
    )
    parser.add_argument("--parts", default="master",
                        help="逗号分隔的片段名：master,defense,map_good,map_avoid,map_drop（默认 master）")
    parser.add_argument("--limit", type=int, default=LIMIT,
                        help="字符上限（默认 250；1.0 是否改动未核实）")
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

    # 目前只有 master 片段有确定文本；其他片段见 references/regex-guide.md，
    # 这里只输出 master 本体加说明，不编造未核实的片段文本。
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
