#!/usr/bin/env python3
"""每日同步脚本：检查公开来源可达性，去重后写入本地 sqlite，不放云端。

用法：
    python3 scripts/sync_sources.py [--db knowledge.db] [--add URL ...] [--check-only]
    python3 scripts/sync_sources.py --help

依赖：仅 Python 标准库（urllib、sqlite3）。不下载整站，不爬完整直播。
默认行为：检查 assets/sync-sources.json 里的全部源；--add 给出的 URL 按 source+url
去重入库；--check-only 只检查可达性，不写库。
退出码：0 全部源可达；1 参数错误；2 部分或全部源不可达（结果 JSON 里列出 failed）。
注意：只同步公开来源；不存账号凭证与私人信息；0.5 内容入库时标注版本，1.0 复核前不进正式结论。
"""

import argparse
import json
import sqlite3
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCES_FILE = HERE.parent / "assets" / "sync-sources.json"
DEFAULT_DB = HERE.parent / "knowledge.db"

SCHEMA = """
CREATE TABLE IF NOT EXISTS sources (
    name TEXT PRIMARY KEY,
    url TEXT NOT NULL,
    frequency TEXT,
    last_checked TEXT,
    last_status TEXT,
    last_http INTEGER
);
CREATE TABLE IF NOT EXISTS items (
    source TEXT NOT NULL,
    url TEXT NOT NULL,
    title TEXT,
    version TEXT,
    first_seen TEXT,
    PRIMARY KEY (source, url)
);
"""


def load_sources():
    with open(SOURCES_FILE, encoding="utf-8") as f:
        data = json.load(f)
    return data["sources"]


def check_url(url, timeout=20):
    """返回 (status, http_code, error)。status 为 ok / fail。"""
    req = urllib.request.Request(url, method="HEAD",
                                 headers={"User-Agent": "poe2-knowledge-sync/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return "ok", resp.status, ""
    except urllib.error.HTTPError as exc:
        # 有些站拒 HEAD，改 GET 再试一次；仍失败则记 fail。
        try:
            req2 = urllib.request.Request(url, method="GET",
                                          headers={"User-Agent": "poe2-knowledge-sync/1.0",
                                                   "Range": "bytes=0-1023"})
            with urllib.request.urlopen(req2, timeout=timeout) as resp:
                return "ok", resp.status, ""
        except Exception as exc2:
            return "fail", getattr(exc2, "code", None), str(exc2)
    except Exception as exc:
        return "fail", None, str(exc)


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="检查 POE2 公开来源可达性，去重写入本地 sqlite。"
    )
    parser.add_argument("--db", default=str(DEFAULT_DB), help="sqlite 数据库路径（默认 knowledge.db）")
    parser.add_argument("--add", nargs="*", default=[], metavar="URL",
                        help="本次新增入库的 URL（按 source+url 去重）")
    parser.add_argument("--check-only", action="store_true", help="只检查可达性，不写库")
    args = parser.parse_args(argv)

    try:
        sources = load_sources()
    except (OSError, json.JSONDecodeError, KeyError) as exc:
        print(f"错误：读不到源清单 {SOURCES_FILE}：{exc}", file=sys.stderr)
        return 1

    now = datetime.now(timezone.utc).isoformat()
    results, failed = [], []
    for src in sources:
        status, http, err = check_url(src["url"])
        entry = {"name": src["name"], "url": src["url"], "status": status,
                 "http": http, "error": err or ""}
        results.append(entry)
        if status != "ok":
            failed.append(entry)

    added, skipped = 0, 0
    if not args.check_only:
        conn = sqlite3.connect(args.db)
        try:
            conn.executescript(SCHEMA)
            for src, res in zip(sources, results):
                conn.execute(
                    "INSERT INTO sources(name, url, frequency, last_checked, last_status, last_http)"
                    " VALUES(?,?,?,?,?,?) ON CONFLICT(name) DO UPDATE SET"
                    " url=excluded.url, frequency=excluded.frequency,"
                    " last_checked=excluded.last_checked, last_status=excluded.last_status,"
                    " last_http=excluded.last_http",
                    (src["name"], src["url"], src.get("frequency", ""),
                     now, res["status"], res["http"]),
                )
            for url in args.add:
                # URL 归属到域名匹配的源，未匹配的归为 custom。
                source_name = next((s["name"] for s in sources if s["url"].split("/")[2] in url),
                                   "custom")
                cur = conn.execute(
                    "INSERT OR IGNORE INTO items(source, url, title, version, first_seen)"
                    " VALUES(?,?,?,?,?)",
                    (source_name, url, "", "未核实", now),
                )
                if cur.rowcount:
                    added += 1
                else:
                    skipped += 1
            conn.commit()
        finally:
            conn.close()

    out = {
        "checked_at": now,
        "db": None if args.check_only else args.db,
        "sources": results,
        "added": added,
        "skipped_duplicate": skipped,
        "failed": failed,
    }
    print(json.dumps(out, ensure_ascii=False, indent=2))
    return 2 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
