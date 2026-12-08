#!/usr/bin/env python3
"""Track a PoE2 league-start Divine Orb target and local checklist.

Run from the skill directory:
    python3 scripts/wealth_tracker.py --state wealth-state.json --target 50 --have 12
    python3 scripts/wealth_tracker.py --check d1-bd
    python3 scripts/wealth_tracker.py --list

Uses only the Python standard library and does not access the network or
account credentials. The 50 Divine target and historical CNY prices in
references/wealth-50d-sources.md are examples. Pass --divine-price only
when a CNY calculation is needed. Progress is saved in the local state file.

Exit codes: 0 success, 1 invalid input, 2 invalid CLI usage or state file error.
"""

import argparse
import json
import os
import sys

DEFAULT_TARGET = 50.0          # Example 50 Divine target
DEFAULT_DIVINE_PRICE_LOW = 16.9   # Historical low estimate in CNY per Divine (see reference)
DEFAULT_DIVINE_PRICE_HIGH = 27.0  # Historical high estimate in CNY per Divine (see reference)

DEFAULT_CHECKLIST = [
    {"id": "d1-bd", "day": "Day1", "task": "选定低造价速通流派（三选一：榴彈 / 圖騰 / 召喚），开服前等最终补丁说明再定",
     "done": False},
    {"id": "d1-route", "day": "Day1", "task": "按六章直线剧情速通，不全清，直冲首领，尽快进异界",
     "done": False},
    {"id": "d1-hoard", "day": "Day1", "task": "开服前 3 天屯货窗口：便宜的做装通貨先买、贵的先卖；具体币种看 poe.ninja 新联赛价格再定",
     "done": False},
    {"id": "d1-craft", "day": "Day1", "task": "开服头几天做装窗口：便宜底材 + 精髓做过渡装卖，单件成本约 20–40 崇高石",
     "done": False},
    {"id": "d2-t15", "day": "Day2", "task": "冲到 T15，引路石专精只点一个机制（祭壇 / 遠征 / 深淵 三选一）",
     "done": False},
    {"id": "d2-flip", "day": "Day2", "task": "蹲家里赚钱并行：交易所差价 + 石板定价 + 引路石腐化套利，本金 1–25D 可起步",
     "done": False},
    {"id": "d2-verify", "day": "Day2", "task": "验证 1.0 新变量：指揮官 / 城堡收益、重铸做装、暗影 / 決鬥者新底材价格",
     "done": False},
    {"id": "d2-sell", "day": "Day2", "task": "第一天就卖，别囤 Divine：D 价几天内会快速回落",
     "done": False},
]


def load_state(path):
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    return {"target_divine": DEFAULT_TARGET, "have_divine": 0.0,
            "checklist": [dict(x) for x in DEFAULT_CHECKLIST]}


def save_state(path, state):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(state, f, ensure_ascii=False, indent=2)


def main(argv=None):
    ap = argparse.ArgumentParser(
        description="Track a POE2 league-start Divine target, estimate the remaining amount, "
                    "and manage a Day 1/Day 2 checklist."
    )
    ap.add_argument("--state", default="wealth-state.json",
                    help="Local state file path (default: wealth-state.json)")
    ap.add_argument("--target", type=float, default=None,
                    help="Divine Orb target (default example: 50)")
    ap.add_argument("--have", type=float, default=None,
                    help="Current Divine Orb total")
    ap.add_argument("--divine-price", type=float, default=None,
                    help="Input CNY per Divine Orb; if omitted, skip the CNY calculation")
    ap.add_argument("--check", metavar="ID", help="Mark the checklist item complete by ID")
    ap.add_argument("--uncheck", metavar="ID", help="Mark the checklist item incomplete by ID")
    ap.add_argument("--list", action="store_true", help="Include the checklist in the output")
    ap.add_argument("--reset-checklist", action="store_true", help="Reset the checklist to its defaults")
    args = ap.parse_args(argv)

    try:
        state = load_state(args.state)
    except (OSError, ValueError) as e:
        print(json.dumps({"ok": False, "error": "读取状态文件失败: %s" % e},
                         ensure_ascii=False), file=sys.stderr)
        return 2

    if args.reset_checklist:
        state["checklist"] = [dict(x) for x in DEFAULT_CHECKLIST]
    if args.target is not None:
        if args.target <= 0:
            print(json.dumps({"ok": False, "error": "--target 必须大于 0"},
                             ensure_ascii=False), file=sys.stderr)
            return 1
        state["target_divine"] = args.target
    if args.have is not None:
        if args.have < 0:
            print(json.dumps({"ok": False, "error": "--have 不能为负"},
                             ensure_ascii=False), file=sys.stderr)
            return 1
        state["have_divine"] = args.have

    if args.check or args.uncheck:
        item_id = args.check or args.uncheck
        found = False
        for item in state["checklist"]:
            if item["id"] == item_id:
                item["done"] = bool(args.check)
                found = True
        if not found:
            print(json.dumps(
                {"ok": False,
                 "error": "清单里没有 id=%s 的项" % item_id},
                ensure_ascii=False), file=sys.stderr)
            return 1

    try:
        save_state(args.state, state)
    except OSError as e:
        print(json.dumps({"ok": False, "error": "写入状态文件失败: %s" % e},
                         ensure_ascii=False), file=sys.stderr)
        return 2

    target = float(state["target_divine"])
    have = float(state["have_divine"])
    remaining = max(0.0, target - have)
    done = sum(1 for x in state["checklist"] if x.get("done"))
    total = len(state["checklist"])

    out = {
        "ok": True,
        "target_divine": target,
        "target_note": "示例目标：开服 2 天内 50 Divine；玩家可自行用 --target 改目标",
        "have_divine": have,
        "remaining_divine": remaining,
        "progress_pct": round(100.0 * have / target, 1) if target else 0.0,
        "checklist_done": "%d/%d" % (done, total),
        "checklist": state["checklist"] if args.list else None,
        "price_note": "D 价按开服首日拼表区间 16.9–27 元/D 估算，仅作示例；"
                      "未提供 --divine-price 时不换算人民币",
    }
    if args.divine_price is not None:
        out["divine_price_cny"] = args.divine_price
        out["remaining_cny"] = round(remaining * args.divine_price, 2)
        out["target_cny_at_price"] = round(target * args.divine_price, 2)
    if not args.list:
        out.pop("checklist")
    print(json.dumps(out, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
