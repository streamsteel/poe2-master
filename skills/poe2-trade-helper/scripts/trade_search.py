#!/usr/bin/env python3
"""Build a fixed-price POE2 Trade2 search payload without submitting it.

Usage:
    python3 scripts/trade_search.py --name NAME [--type TYPE] [--league LEAGUE]
                                    [--min-price N] [--max-price N] [--online]
                                    [--exact] [--print-url]
    python3 scripts/trade_search.py --help

Requires only the Python standard library. Status 0 means the payload was
generated, 1 means the price range is invalid, and 2 is an argparse usage error.
The script makes no network requests and does not handle POESESSID or other
credentials. The reported league is provisional until verified on the site.
"""

import argparse
import json
import sys

DEFAULT_LEAGUE = "Conquerors of Wraeclast"  # Verify the league after launch.
TRADE2_BASE = "https://www.pathofexile.com/trade2/search/poe2"

# Minimal query for the public Trade2 endpoint. This script never submits it.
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
        description="Build a fixed-price POE2 Trade2 search payload without submitting it."
    )
    ap.add_argument("--name", required=True, help="Item name in the Trade2 locale, for example 神聖石.")
    ap.add_argument("--type", default="", help="Optional item type in the Trade2 locale, for example 匕首.")
    ap.add_argument("--league", default=DEFAULT_LEAGUE,
                    help="League name; the default Conquerors of Wraeclast is provisional.")
    ap.add_argument("--min-price", type=float, default=None, help="Minimum price in Divine Orbs.")
    ap.add_argument("--max-price", type=float, default=None, help="Maximum price in Divine Orbs.")
    ap.add_argument("--online", action="store_true", help="Limit the query to online sellers.")
    ap.add_argument("--exact", action="store_true",
                    help="Compatibility flag; the query always uses the supplied item name.")
    ap.add_argument("--print-url", action="store_true",
                    help="Include the official Trade2 league search-page URL template.")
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
