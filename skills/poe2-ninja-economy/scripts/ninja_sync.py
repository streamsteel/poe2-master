#!/usr/bin/env python3
"""ninja_sync.py — 同步 poe.ninja POE2 官方经济 API 数据到本地 sqlite。

用法：
    python3 ninja_sync.py [--league LEAGUE] [--type TYPE] [--db PATH]
                          [--cache-dir DIR] [--no-cache] [--list-types]
    python3 ninja_sync.py --help

依赖：仅 Python 标准库（urllib、sqlite3、argparse、json）。
退出码：0 成功；1 参数错误；2 网络/HTTP 失败（离线时报错，不编造数字）；
        3 数据写入失败。

说明：
- 只调 ninja 官方公开的经济 API，不碰 builds / profiles 等内部 API。
- 官方缓存约 5 分钟，POE2 约每小时刷新；本脚本本地缓存 5 分钟，
  每小时以上才建议重新同步，轮询更快是浪费。
- 联赛名不硬编码：未指定 --league 时取 leagues 端点返回的第一个联赛。
- 离线或 HTTP 失败时退出码 2，只输出错误信息，绝不编造价格数字。
"""

import argparse
import json
import os
import sqlite3
import sys
import time
import urllib.error
import urllib.request

BASE = "https://poe.ninja/poe2/api/economy"
USER_AGENT = "poe2-master/1.0 (contact: poe2-master local tool)"
CACHE_TTL_SECONDS = 300  # 官方响应 HTTP 缓存约 5 分钟

EXCHANGE_TYPES = [
    "Currency", "Fragments", "Abyss", "UncutGems", "LineageSupportGems",
    "Essences", "SoulCores", "Idols", "Runes", "Ritual", "Expedition",
    "Delirium", "Breach", "Verisium",
]

STASH_TYPES = [
    "UniqueWeapons", "UniqueArmours", "UniqueAccessories", "UniqueFlasks",
    "UniqueCharms", "UniqueJewels",
]


def fetch_json(url, cache_dir, use_cache=True):
    """取 URL 的 JSON；命中 5 分钟缓存时返回缓存内容。失败抛 RuntimeError。"""
    cache_path = None
    if cache_dir:
        safe = url.replace("https://", "").replace("/", "_").replace("?", "_") \
            .replace("=", "_").replace("&", "_")
        cache_path = os.path.join(cache_dir, safe + ".json")
        if use_cache and os.path.exists(cache_path):
            try:
                with open(cache_path, encoding="utf-8") as f:
                    cached = json.load(f)
                if time.time() - cached["_cached_at"] < CACHE_TTL_SECONDS:
                    return cached["data"], True
            except (OSError, ValueError, KeyError):
                pass
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = json.load(resp)
    except urllib.error.HTTPError as e:
        raise RuntimeError("HTTP %s: %s" % (e.code, url))
    except urllib.error.URLError as e:
        raise RuntimeError("网络失败（离线或无法连接）: %s — %s" % (url, e.reason))
    if cache_path:
        try:
            os.makedirs(cache_dir, exist_ok=True)
            with open(cache_path, "w", encoding="utf-8") as f:
                json.dump({"_cached_at": time.time(), "data": data}, f)
        except OSError:
            pass
    return data, False


def init_db(db_path):
    conn = sqlite3.connect(db_path)
    conn.execute(
        "CREATE TABLE IF NOT EXISTS leagues ("
        "  name TEXT PRIMARY KEY, fetched_at INTEGER)"
    )
    conn.execute(
        "CREATE TABLE IF NOT EXISTS exchange_lines ("
        "  league TEXT, type TEXT, name TEXT, chaos_value REAL,"
        "  divine_value REAL, fetched_at INTEGER,"
        "  PRIMARY KEY (league, type, name))"
    )
    conn.execute(
        "CREATE TABLE IF NOT EXISTS sync_log ("
        "  id INTEGER PRIMARY KEY AUTOINCREMENT, league TEXT, type TEXT,"
        "  lines INTEGER, fetched_at INTEGER, cached INTEGER)"
    )
    return conn


def main(argv=None):
    ap = argparse.ArgumentParser(
        description="同步 poe.ninja POE2 官方经济 API（leagues / exchange "
                    "overview）到本地 sqlite。只用公开经济端点，不碰 builds 内部 API。"
    )
    ap.add_argument("--league", help="联赛名；不指定时取 leagues 端点返回的第一个")
    ap.add_argument("--type", default="Currency",
                    help="exchange type，默认 Currency（见 --list-types）")
    ap.add_argument("--db", default="ninja-economy.sqlite",
                    help="sqlite 输出路径，默认 ninja-economy.sqlite")
    ap.add_argument("--cache-dir", default=".ninja-cache",
                    help="本地缓存目录，默认 .ninja-cache")
    ap.add_argument("--no-cache", action="store_true", help="忽略本地缓存，强制请求")
    ap.add_argument("--list-types", action="store_true",
                    help="列出已知的 exchange / stash type 并退出")
    args = ap.parse_args(argv)

    if args.list_types:
        print(json.dumps({"exchange_types": EXCHANGE_TYPES,
                          "stash_types": STASH_TYPES}, ensure_ascii=False, indent=2))
        return 0

    try:
        leagues_data, _ = fetch_json(BASE + "/leagues", args.cache_dir,
                                     use_cache=not args.no_cache)
    except RuntimeError as e:
        print(json.dumps({"ok": False, "error": str(e)}, ensure_ascii=False),
              file=sys.stderr)
        return 2

    leagues = [x.get("name") for x in leagues_data.get("leagues", [])
               if x.get("name")]
    if not leagues:
        print(json.dumps({"ok": False, "error": "leagues 端点未返回联赛列表"},
                         ensure_ascii=False), file=sys.stderr)
        return 2

    league = args.league or leagues[0]
    url = "%s/exchange/current/overview?league=%s&type=%s" % (
        BASE, urllib.request.quote(league), urllib.request.quote(args.type))
    try:
        data, cached = fetch_json(url, args.cache_dir, use_cache=not args.no_cache)
    except RuntimeError as e:
        print(json.dumps({"ok": False, "error": str(e)}, ensure_ascii=False),
              file=sys.stderr)
        return 2

    lines = data.get("lines", [])
    fetched_at = int(time.time())
    try:
        conn = init_db(args.db)
        conn.executemany(
            "INSERT OR REPLACE INTO leagues (name, fetched_at) VALUES (?, ?)",
            [(name, fetched_at) for name in leagues])
        conn.executemany(
            "INSERT OR REPLACE INTO exchange_lines"
            " (league, type, name, chaos_value, divine_value, fetched_at)"
            " VALUES (?, ?, ?, ?, ?, ?)",
            [(league, args.type, ln.get("currencyTypeName"),
              ln.get("chaosValue"), ln.get("divineValue"), fetched_at)
             for ln in lines])
        conn.execute(
            "INSERT INTO sync_log (league, type, lines, fetched_at, cached)"
            " VALUES (?, ?, ?, ?, ?)",
            (league, args.type, len(lines), fetched_at, 1 if cached else 0))
        conn.commit()
        conn.close()
    except sqlite3.Error as e:
        print(json.dumps({"ok": False, "error": "写入 sqlite 失败: %s" % e},
                         ensure_ascii=False), file=sys.stderr)
        return 3

    print(json.dumps({
        "ok": True,
        "league": league,
        "type": args.type,
        "lines": len(lines),
        "cached": cached,
        "db": args.db,
        "fetched_at": fetched_at,
        "note": "价格来自 poe.ninja 官方经济 API；builds 数据不在此端点覆盖范围",
    }, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
