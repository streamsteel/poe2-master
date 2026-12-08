#!/usr/bin/env python3
"""wealth_tracker.py — POE2 开季财富目标追踪（示例目标 50 Divine）。

用法：
    python3 wealth_tracker.py [--state PATH] [--target N] [--have N]
                              [--divine-price CNY] [--check ID] [--list]
                              [--reset-checklist]
    python3 wealth_tracker.py --help

依赖：仅 Python 标准库（argparse、json、os）。
退出码：0 成功；1 参数错误；2 状态文件读写失败。

说明：
- 示例目标：开服 2 天内赚 50 Divine（约 1000 元，按开服首日 D 价
  16.9–27 元估算，仅作示例，玩家可自行改目标）。
- D 价来自公开报道拼表（见 references/wealth-50d-sources.md），不是官方价；
  未提供 --divine-price 时不换算人民币，绝不编一个价格。
- 财富数字一律按低值打折，不取峰值当计划；清单打勾存入本地 JSON。
- 不联网、不爬取、不碰账号凭证。
"""

import argparse
import json
import os
import sys

DEFAULT_TARGET = 50.0          # 示例目标：50 Divine
DEFAULT_DIVINE_PRICE_LOW = 16.9   # 元/D（拼表低值，见 references）
DEFAULT_DIVINE_PRICE_HIGH = 27.0  # 元/D（拼表高值，见 references）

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
        description="追踪 POE2 开季财富示例目标（50 Divine），算还差多少 D / 元，"
                    "管理 Day1 / Day2 清单。"
    )
    ap.add_argument("--state", default="wealth-state.json",
                    help="状态文件路径，默认 wealth-state.json")
    ap.add_argument("--target", type=float, default=None,
                    help="目标 Divine 数，默认 50（示例目标）")
    ap.add_argument("--have", type=float, default=None,
                    help="当前已有 Divine 数")
    ap.add_argument("--divine-price", type=float, default=None,
                    help="当前 D 价（元/D）；不提供则不换算人民币")
    ap.add_argument("--check", metavar="ID", help="把清单某项打勾（按 id）")
    ap.add_argument("--uncheck", metavar="ID", help="取消清单某项的勾")
    ap.add_argument("--list", action="store_true", help="只列出清单并退出")
    ap.add_argument("--reset-checklist", action="store_true", help="重置清单为默认")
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
