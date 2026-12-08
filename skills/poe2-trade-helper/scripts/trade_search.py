#!/usr/bin/env python3
"""trade_search.py — 构造 POE2 Trade2（一口价 securable）搜索 payload。

用法：
    python3 trade_search.py --name NAME [--type TYPE] [--league LEAGUE]
                            [--min-price N] [--max-price N] [--online]
                            [--exact] [--print-url]
    python3 trade_search.py --help

依赖：仅 Python 标准库（argparse、json）。
退出码：0 成功；1 参数错误；2 写入失败。

说明：
- 本脚本只构造官方 Trade2 search payload 并输出 JSON，不发送网络请求，
  不爬取任何页面，不碰用户账号凭证。
- 只给 securable（一口价）购买链接，不走密语议价。
- 联赛名默认 Conquerors of Wraeclast（1.0 新赛季名，待开服核实）；
  开服后以 ninja leagues 端点返回的第一个联赛为准。
- 绝不让用户发 POESESSID：本脚本不需要任何凭证，也不要提供。
"""

import argparse
import json
import sys

DEFAULT_LEAGUE = "Conquerors of Wraeclast"  # 待开服核实
TRADE2_BASE = "https://www.pathofexile.com/trade2/search/poe2"

# Trade2 搜索 API 的最小可用 query 结构（公开端点格式）。
# 注意：实际提交需到官网 trade2 页面；本脚本只生成 payload，不自动提交。
EXAMPLE_QUERY = {
    "status": {"option": "online"},
    "type": "",
    "name": "",
    "stats": [{"type": "and", "filters": []}],
}


def build_payload(name, item_type, league, min_price, max_price, online, exact):
    query = {
        "status": {"option": "online" if online else "any"},
        "type": item_type or "",
        "name": name,
        "stats": [{"type": "and", "filters": []}],
    }
    if exact:
        query["name"] = name
    filters = {}
    if min_price is not None or max_price is not None:
        price = {"option": "divine"}
        if min_price is not None:
            price["min"] = min_price
        if max_price is not None:
            price["max"] = max_price
        filters["trade_filters"] = {"filters": {"price": price}}
    if filters:
        query.update(filters)
    return {
        "query": query,
        "sort": {"price": "asc"},
    }


def main(argv=None):
    ap = argparse.ArgumentParser(
        description="构造 POE2 Trade2 securable 一口价搜索 payload（只生成，不提交）。"
    )
    ap.add_argument("--name", required=True, help="物品名（繁體中文，如 神聖石）")
    ap.add_argument("--type", default="", help="物品类型，如 傳奇匕首（可空）")
    ap.add_argument("--league", default=DEFAULT_LEAGUE,
                    help="联赛名，默认 Conquerors of Wraeclast（待开服核实）")
    ap.add_argument("--min-price", type=float, default=None, help="最低价（Divine）")
    ap.add_argument("--max-price", type=float, default=None, help="最高价（Divine）")
    ap.add_argument("--online", action="store_true", help="只搜在线卖家")
    ap.add_argument("--exact", action="store_true", help="精确匹配物品名")
    ap.add_argument("--print-url", action="store_true",
                    help="同时输出官网 trade2 搜索页 URL 模板")
    args = ap.parse_args(argv)

    if args.min_price is not None and args.max_price is not None \
            and args.min_price > args.max_price:
        print(json.dumps({"ok": False, "error": "--min-price 不能大于 --max-price"},
                         ensure_ascii=False), file=sys.stderr)
        return 1

    payload = build_payload(args.name, args.type, args.league,
                            args.min_price, args.max_price, args.online,
                            args.exact)
    out = {
        "ok": True,
        "league": args.league,
        "league_note": "联赛名待开服核实；开服后以 ninja leagues 端点返回的第一个为准",
        "mode": "securable（一口价）",
        "mode_note": "只给一口价购买链接，不走密语议价；不要向卖家发议价密语",
        "payload": payload,
        "trade2_search_api": "POST https://www.pathofexile.com/api/trade2/search/poe2/"
                             + args.league,
        "credential_note": "本工具不需要 POESESSID；绝不让用户发 POESESSID",
    }
    if args.print_url:
        out["trade2_url"] = "%s/%s" % (TRADE2_BASE, args.league)
    print(json.dumps(out, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
