#!/usr/bin/env python3
"""Find the next PoE2 campaign zones and level checkpoints.

Run from the skill directory:
    python3 scripts/campaign_checklist.py --level 28
    python3 scripts/campaign_checklist.py --level 35 --json
    python3 scripts/campaign_checklist.py --level 14 --route assets/campaign-route.json
    python3 scripts/campaign_checklist.py --list-checkpoints

Requires Python 3.8+ and the standard library. Uses the bundled route by
default and reports PENDING_GGPK for Acts 5–6 instead of inventing a route.

Exit codes:
    0  Output available
    1  Level outside 1–100
    2  Invalid CLI usage, or missing or invalid route data
    3  No matching next zone
"""
import argparse
import json
import sys
from pathlib import Path

DEFAULT_ROUTE = Path(__file__).resolve().parent.parent / "assets" / "campaign-route.json"

LEVEL_MIN, LEVEL_MAX = 1, 100


def load_route(path: Path) -> dict:
    """Read route JSON or report a data-file error and exit with status 2."""
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        print(f"错误：路线数据文件不存在：{path}", file=sys.stderr)
        print("原因：assets/campaign-route.json 缺失，请确认 skill 目录完整。", file=sys.stderr)
        sys.exit(2)
    except json.JSONDecodeError as exc:
        print(f"错误：路线数据文件 JSON 解析失败：{path}（{exc}）", file=sys.stderr)
        sys.exit(2)


def flatten_zones(route: dict) -> list:
    """Return all known zones sorted by level, excluding PENDING_GGPK acts."""
    zones = []
    for act in route.get("acts", []):
        if act.get("status") == "PENDING_GGPK":
            continue
        for zone in act.get("zones", []):
            zones.append({**zone, "act": act["act"], "act_name": act.get("name_zh", "")})
    zones.sort(key=lambda z: (z.get("level", 0), z.get("act", 0)))
    return zones


def next_steps(route: dict, level: int, limit: int = 5) -> dict:
    """Return upcoming zones and checkpoints at or above the current level."""
    zones = flatten_zones(route)
    upcoming = [z for z in zones if z.get("level", 0) >= level][:limit]
    checkpoints = route.get("level_checkpoints", [])
    next_cp = [c for c in checkpoints if c["level"] >= level]
    pending = [
        {"act": a["act"], "name_zh": a.get("name_zh", ""), "status": a.get("status")}
        for a in route.get("acts", [])
        if a.get("status") == "PENDING_GGPK"
    ]
    return {
        "level": level,
        "game_version": route.get("game_version", "未核实"),
        "verified_date": route.get("verified_date", "未核实"),
        "next_zones": upcoming,
        "next_checkpoints": next_cp[:3],
        "pending_acts": pending,
        "note": (
            "Act 5-6 标 PENDING_GGPK，未核实，不编数据。"
            if pending
            else "全部章节数据齐全。"
        ),
    }


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Find the next POE2 campaign steps by level (Acts 1–4; Acts 5–6 pending)."
    )
    parser.add_argument("--level", type=int, default=None, help="Current character level (1–100)")
    parser.add_argument("--route", type=Path, default=DEFAULT_ROUTE,
                        help="Route JSON path (defaults to assets/campaign-route.json)")
    parser.add_argument("--json", action="store_true", help="Print JSON instead of human-readable text")
    parser.add_argument("--limit", type=int, default=5, help="Number of upcoming zones to show (default: 5)")
    parser.add_argument("--list-checkpoints", action="store_true", help="List all level checkpoints without suggesting a route")
    args = parser.parse_args(argv)

    route = load_route(args.route)

    if args.list_checkpoints:
        out = {"checkpoints": route.get("level_checkpoints", []),
               "pending_acts": [a["act"] for a in route.get("acts", [])
                                if a.get("status") == "PENDING_GGPK"]}
        print(json.dumps(out, ensure_ascii=False, indent=2) if args.json
              else "\n".join(f"Lv{c['level']}：{c['note']}"
                             for c in out["checkpoints"]))
        return 0

    if args.level is None:
        parser.error("--level 是必填项（或用 --list-checkpoints 只看检查点）")
    if not (LEVEL_MIN <= args.level <= LEVEL_MAX):
        print(f"错误：等级 {args.level} 超出范围 {LEVEL_MIN}-{LEVEL_MAX}。", file=sys.stderr)
        return 1

    result = next_steps(route, args.level, limit=args.limit)
    if not result["next_zones"]:
        if result["pending_acts"]:
            print(f"等级 {args.level} 已超出 Act 1-4 路线范围，"
                  f"Act {result['pending_acts'][0]['act']} 标 PENDING_GGPK，"
                  "下一步未核实，不编数据。", file=sys.stderr)
            return 3
        print(f"等级 {args.level} 已无后续区域数据。", file=sys.stderr)
        return 3

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0

    print(f"当前等级 Lv{args.level}（数据版本 {result['game_version']}，"
          f"核实日期 {result['verified_date']}）")
    print("下一步：")
    for z in result["next_zones"]:
        print(f"  Act{z['act']} Lv{z['level']} {z['name']}（{z['name_zh']}）"
              f" [{z['verdict']}] — {z['action']}"
              + (f"；奖励：{z['reward']}" if z.get("reward") else ""))
    if result["next_checkpoints"]:
        print("最近检查点：")
        for c in result["next_checkpoints"]:
            print(f"  Lv{c['level']}：{c['note']}")
    print(f"注意：{result['note']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
