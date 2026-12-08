#!/usr/bin/env python3
"""查 Neversink 过滤器 GitHub Releases：看最新版是否已适配 1.0。

用法：
    python3 scripts/filter_update.py [--repo NeverSinkDev/NeverSink-Filter-for-PoE2]
    python3 scripts/filter_update.py --help

依赖：仅 Python 标准库（urllib）。离线或 API 失败时报错退出，不编数字、不编链接。
输出 JSON：仓库、最新 Release tag、发布时间、下载链接、是否疑似 1.0 版。
“是否 1.0 版”只按 tag/标题含不含 1.0 相关字样粗判，标题没写明时一律写“未核实”。
退出码：0 成功；1 参数错误；2 网络/API 失败；3 未找到 Release。
"""

import argparse
import json
import sys
import urllib.request

DEFAULT_REPO = "NeverSinkDev/NeverSink-Filter-for-PoE2"


def fetch_latest_release(repo, timeout=30):
    url = f"https://api.github.com/repos/{repo}/releases/latest"
    req = urllib.request.Request(url, headers={
        "User-Agent": "poe2-filter-regex/1.0",
        "Accept": "application/vnd.github+json",
    })
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="查 Neversink 过滤器最新 GitHub Release（离线报错，不编数）。"
    )
    parser.add_argument("--repo", default=DEFAULT_REPO,
                        help="仓库，形如 NeverSinkDev/NeverSink-Filter-for-PoE2")
    args = parser.parse_args(argv)

    try:
        rel = fetch_latest_release(args.repo)
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            print(f"错误：仓库或 Release 不存在：{args.repo}（HTTP 404）", file=sys.stderr)
            return 3
        print(f"错误：GitHub API 失败：HTTP {exc.code}", file=sys.stderr)
        return 2
    except Exception as exc:
        print(f"错误：无法访问 GitHub API（可能离线）：{exc}", file=sys.stderr)
        print("提示：检查网络后重试；不要凭记忆编一个版本号。", file=sys.stderr)
        return 2

    tag = rel.get("tag_name", "")
    name = rel.get("name", "")
    haystack = f"{tag} {name}".lower()
    if "1.0" in haystack or "1_0" in haystack:
        status_1_0 = "疑似 1.0 版（按 tag/标题含 1.0 粗判，请以 Release 正文为准）"
    else:
        status_1_0 = "未核实（tag/标题未写明 1.0，请以 Release 正文为准）"

    out = {
        "repo": args.repo,
        "latest_tag": tag or "未核实",
        "release_name": name or "未核实",
        "published_at": rel.get("published_at", "未核实"),
        "html_url": rel.get("html_url", "未核实"),
        "zipball_url": rel.get("zipball_url", "未核实"),
        "status_1_0": status_1_0,
        "note": "1.0 版是否发布以 GitHub Releases 正文为准；查不到时写未核实，不编数。",
    }
    print(json.dumps(out, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
