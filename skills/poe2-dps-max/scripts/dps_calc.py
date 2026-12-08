#!/usr/bin/env python3
"""POE2 最高 DPS 筛选计算器：按公式算 DPS，并按 inc/more 剪枝排序。

用法：
    python3 dps_calc.py --help
    python3 dps_calc.py --input candidates.json
    python3 dps_calc.py --input candidates.json --json
    python3 dps_calc.py --input candidates.json --top 10 --min-more 0.20
    python3 dps_calc.py --example

输入 JSON 格式（每项一个候选组合）：
    {"candidates": [{"name": "閃現打擊", "base_damage": 1000,
      "flat_added": 200, "damage_effectiveness": 1.0,
      "increased_pct": 250, "more": [0.25, 0.40],
      "crit_chance": 0.45, "crit_multiplier": 2.5,
      "attack_speed": 1.8, "hits_per_attack": 1,
      "hit_chance": 0.95, "debuff": 1.2}]}

公式：
    DPS = (基础伤害 + 附加伤害 × 伤害效能) × (1 + Σ increased)
        × Π(1 + more) × 暴击期望 × 攻速 × 命中数 × 命中率 × Debuff
    暴击期望 = 1 + 暴击率 × (暴击倍率 - 1)

剪枝规则（先算法、后 PoB）：
    * more 总乘数低于 --min-more 对应的阈值、或 more 列表为空的候选标为 pruned
      （明显不带增伤、或增伤比重低的辅助直接排除，不用逐个跑 PoB）。
    * 候选不足 --top 个时照实输出，不凑数。

依赖：仅 Python 3.8+ 标准库（argparse / json / math / pathlib / sys）。
      不联网，不下载数据，不编造数值：所有输入必须由调用方提供，
      缺失字段时报错退出，不用默认值猜。

退出码：
    0  正常输出
    1  参数错误
    2  输入文件缺失或 JSON 解析失败
    3  输入结构错误（缺少 candidates / 候选字段缺失或非法）
"""
import argparse
import json
import math
import sys
from pathlib import Path

REQUIRED_FIELDS = (
    "name", "base_damage", "flat_added", "damage_effectiveness",
    "increased_pct", "more", "crit_chance", "crit_multiplier",
    "attack_speed", "hits_per_attack", "hit_chance", "debuff",
)

EXAMPLE = {
    "candidates": [
        {"name": "冰川崩裂", "base_damage": 1200, "flat_added": 300,
         "damage_effectiveness": 1.0, "increased_pct": 280, "more": [0.25, 0.40, 0.30],
         "crit_chance": 0.45, "crit_multiplier": 2.5, "attack_speed": 1.4,
         "hits_per_attack": 8, "hit_chance": 0.95, "debuff": 1.3},
        {"name": "閃現打擊", "base_damage": 1500, "flat_added": 250,
         "damage_effectiveness": 1.0, "increased_pct": 260, "more": [0.40, 0.30],
         "crit_chance": 0.50, "crit_multiplier": 2.8, "attack_speed": 2.2,
         "hits_per_attack": 1, "hit_chance": 0.95, "debuff": 1.1},
        {"name": "霹靂閃", "base_damage": 1800, "flat_added": 200,
         "damage_effectiveness": 1.0, "increased_pct": 240, "more": [0.50, 0.35],
         "crit_chance": 0.40, "crit_multiplier": 2.5, "attack_speed": 1.1,
         "hits_per_attack": 3, "hit_chance": 0.95, "debuff": 1.2},
        {"name": "无增伤对照（应被剪枝）", "base_damage": 1500, "flat_added": 100,
         "damage_effectiveness": 1.0, "increased_pct": 100, "more": [],
         "crit_chance": 0.30, "crit_multiplier": 2.0, "attack_speed": 1.0,
         "hits_per_attack": 1, "hit_chance": 0.90, "debuff": 1.0},
    ]
}


def calc_dps(c: dict) -> dict:
    """按公式逐项计算，返回分项与总 DPS。"""
    base = c["base_damage"] + c["flat_added"] * c["damage_effectiveness"]
    inc = 1.0 + c["increased_pct"] / 100.0
    more_mult = math.prod(1.0 + m for m in c["more"])
    crit_exp = 1.0 + c["crit_chance"] * (c["crit_multiplier"] - 1.0)
    dps = (base * inc * more_mult * crit_exp * c["attack_speed"]
           * c["hits_per_attack"] * c["hit_chance"] * c["debuff"])
    return {
        "name": c["name"],
        "base_effective": round(base, 2),
        "increased_mult": round(inc, 4),
        "more_mult": round(more_mult, 4),
        "crit_expectation": round(crit_exp, 4),
        "dps": round(dps, 2),
    }


def validate(candidates) -> None:
    """校验输入结构；字段缺失或非法时报清原因，退出码 3。"""
    if not isinstance(candidates, list) or not candidates:
        print("错误：输入 JSON 须含非空 candidates 数组。", file=sys.stderr)
        sys.exit(3)
    for i, c in enumerate(candidates):
        if not isinstance(c, dict):
            print(f"错误：第 {i} 个候选不是对象。", file=sys.stderr)
            sys.exit(3)
        missing = [f for f in REQUIRED_FIELDS if f not in c]
        if missing:
            print(f"错误：候选 {c.get('name', i)} 缺少字段：{', '.join(missing)}。"
                  " 不用默认值猜，请补全输入。", file=sys.stderr)
            sys.exit(3)
        if not isinstance(c["more"], list) or any(
                not isinstance(m, (int, float)) for m in c["more"]):
            print(f"错误：候选 {c['name']} 的 more 须为数字数组。", file=sys.stderr)
            sys.exit(3)
        if not (0.0 <= c["crit_chance"] <= 1.0 and 0.0 <= c["hit_chance"] <= 1.0):
            print(f"错误：候选 {c['name']} 的暴击率/命中率须在 0-1 之间。", file=sys.stderr)
            sys.exit(3)


def rank(candidates, top: int, min_more: float) -> dict:
    """算 DPS、剪枝、排序。pruned 的不进前 10，只列原因。"""
    scored = [calc_dps(c) for c in candidates]
    kept, pruned = [], []
    for s in scored:
        if s["more_mult"] - 1.0 < min_more:
            pruned.append({**s, "prune_reason":
                           f"more 总增伤 {s['more_mult'] - 1.0:.2%} 低于阈值 "
                           f"{min_more:.0%}，增伤比重低，直接排除"})
        else:
            kept.append(s)
    kept.sort(key=lambda s: s["dps"], reverse=True)
    return {
        "method": "先算法剪枝、后 PoB 验证；前 10 种（不足 10 就少，不能多）",
        "formula": ("DPS = (基础伤害 + 附加伤害 × 伤害效能) × (1 + Σ increased) "
                    "× Π(1 + more) × 暴击期望 × 攻速 × 命中数 × 命中率 × Debuff"),
        "top": kept[:top],
        "pruned": pruned,
        "note": ("本工具只做算法预筛，不替代 PoB 验证。"
                 "前 10 种须再用 poe2-pob-verify 跑 pob2 验算，"
                 "对照该阶段 BOSS 血量判断能否秒杀（泛指）。"),
    }


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="POE2 最高 DPS 筛选：按公式算 DPS，按 inc/more 剪枝排序，挑前 10。"
    )
    parser.add_argument("--input", type=Path, default=None, help="候选组合 JSON 文件路径")
    parser.add_argument("--top", type=int, default=10, help="输出前几名（默认 10，不足照实输出）")
    parser.add_argument("--min-more", type=float, default=0.20,
                        help="more 总增伤剪枝阈值（默认 0.20，即低于 20%% more 总增伤的候选直接排除）")
    parser.add_argument("--example", action="store_true", help="用内置示例候选跑一遍（演示用）")
    parser.add_argument("--json", action="store_true", help="输出 JSON（默认人类可读文本）")
    args = parser.parse_args(argv)

    if args.top < 1:
        print("错误：--top 须 >= 1。", file=sys.stderr)
        return 1
    if not (0.0 <= args.min_more <= 5.0):
        print("错误：--min-more 须在 0-5 之间。", file=sys.stderr)
        return 1

    if args.example:
        data = EXAMPLE
    elif args.input is not None:
        try:
            data = json.loads(args.input.read_text(encoding="utf-8"))
        except FileNotFoundError:
            print(f"错误：输入文件不存在：{args.input}", file=sys.stderr)
            return 2
        except json.JSONDecodeError as exc:
            print(f"错误：输入文件 JSON 解析失败：{args.input}（{exc}）", file=sys.stderr)
            return 2
    else:
        parser.error("须指定 --input 或 --example")

    candidates = data.get("candidates") if isinstance(data, dict) else None
    if candidates is None:
        print("错误：输入 JSON 须为 {\"candidates\": [...]} 结构。", file=sys.stderr)
        return 3
    validate(candidates)

    result = rank(candidates, top=args.top, min_more=args.min_more)
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0

    print(result["method"])
    print(f"公式：{result['formula']}")
    print("前 10（按 DPS 降序，不足照实输出）：")
    for i, s in enumerate(result["top"], 1):
        print(f"  {i}. {s['name']}：DPS {s['dps']:,.0f} "
              f"（基础 {s['base_effective']} × inc {s['increased_mult']} "
              f"× more {s['more_mult']} × 暴击期望 {s['crit_expectation']}）")
    if result["pruned"]:
        print("剪枝排除：")
        for s in result["pruned"]:
            print(f"  - {s['name']}：DPS {s['dps']:,.0f}；{s['prune_reason']}")
    print(result["note"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
