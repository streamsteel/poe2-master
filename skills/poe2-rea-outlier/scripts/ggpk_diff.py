#!/usr/bin/env python3
"""GGPK diff 演示脚本：对比两个版本的数据导出，列出新增 / 删除 / 改动条目。

用法：
    python3 scripts/ggpk_diff.py --demo [--old 0.5.5] [--new 1.0.0]
    python3 scripts/ggpk_diff.py --old-file a.json --new-file b.json
    python3 scripts/ggpk_diff.py --help

依赖：仅 Python 标准库（urllib）。不下载 150GB GGPK，不 git clone。
输入 JSON 格式：{"<主键>": {"任意字段": ...}, ...}，主键如技能 ID、暗金名、词缀 ID。
退出码：0 成功；1 参数错误；2 输入文件读取失败；3 网络失败（--demo 时）。

数据来源优先级：
  1. 本地 poe2-toolkit / pathofexile-dat / RePoE 导出的 JSON（--old-file/--new-file）。
  2. 无本地数据时，--demo 从 RePoE GitHub（repoe-fork/repoe）拉小份 JSON 做演示，
     并在输出中明说来源；拉不到就报错退出，不编数字。
"""

import argparse
import json
import sys
import urllib.request

REPOE_RAW = "https://repoe-fork.github.io/repoe/poe2/"

# --demo 只拉这两个小文件做演示，不拉全量数据。
# 路径已核实（2026-12-08）：RePoE 托管导出站 repoe-fork.github.io/repoe/poe2/，
# 含 skills.json / uniques.json；GitHub 仓库内 RePoE/data/ 是本地生成目录，不随仓库发布。
DEMO_FILES = {
    "skills": "skills.json",
    "uniques": "uniques.json",
}


def fetch_json(url, timeout=30):
    req = urllib.request.Request(url, headers={"User-Agent": "poe2-rea-outlier/1.0"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def load_local(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def diff_dicts(old, new):
    """返回 {"added": [...], "removed": [...], "changed": [...]}，changed 含旧值与新值。"""
    added = sorted(set(new) - set(old))
    removed = sorted(set(old) - set(new))
    changed = []
    for key in sorted(set(old) & set(new)):
        if old[key] != new[key]:
            changed.append({"key": key, "old": old[key], "new": new[key]})
    return {"added": added, "removed": removed, "changed": changed}


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="对比两份 POE2 数据导出（GGPK/RePoE），输出新增/删除/改动清单。"
    )
    parser.add_argument("--demo", action="store_true",
                        help="演示模式：从 RePoE GitHub 拉小份 JSON 做 diff，明说来源")
    parser.add_argument("--old", default="0.5.5", help="旧版本号（仅用于 --demo 输出标注）")
    parser.add_argument("--new", default="1.0.0", help="新版本号（仅用于 --demo 输出标注）")
    parser.add_argument("--old-file", help="本地旧版本 JSON 文件路径（优先于 --demo）")
    parser.add_argument("--new-file", help="本地新版本 JSON 文件路径（优先于 --demo）")
    parser.add_argument("--out", help="把 diff 结果写到该 JSON 文件（不写则只打印摘要）")
    args = parser.parse_args(argv)

    if args.old_file and args.new_file:
        try:
            old_data = load_local(args.old_file)
            new_data = load_local(args.new_file)
        except (OSError, json.JSONDecodeError) as exc:
            print(f"错误：读取本地文件失败：{exc}", file=sys.stderr)
            return 2
        source = f"本地文件：{args.old_file} / {args.new_file}"
    elif args.demo:
        old_data, new_data = {}, {}
        try:
            for name, fname in DEMO_FILES.items():
                data = fetch_json(REPOE_RAW + fname)
                # RePoE 当前只有一份最新数据：演示时把同一份数据当作新版本，
                # 旧版本用空字典代替，仅演示输出格式；结果中会明确标注。
                new_data[name] = data
        except Exception as exc:  # 网络失败不编数
            print(f"错误：无法从 RePoE GitHub 拉取演示数据：{exc}", file=sys.stderr)
            print("提示：检查网络，或改用 --old-file/--new-file 传入本地导出。", file=sys.stderr)
            return 3
        old_data = {name: {} for name in DEMO_FILES}
        source = ("演示数据来源：RePoE 托管导出站 repoe-fork.github.io/repoe/poe2/，"
                  "仅拉 skills.json / uniques.json 小份文件；"
                  "RePoE 只保留最新版本，--demo 无法做真实跨版本 diff，"
                  "真实 diff 必须用本地两份 GGPK 导出。")
    else:
        parser.error("必须二选一：--demo，或同时给 --old-file 与 --new-file。")
        return 1

    result = {}
    for section in sorted(set(old_data) | set(new_data)):
        o = old_data.get(section, {}) if isinstance(old_data.get(section, {}), dict) else {}
        n = new_data.get(section, {}) if isinstance(new_data.get(section, {}), dict) else {}
        result[section] = diff_dicts(o, n)

    summary = {
        "source": source,
        "old_version": args.old,
        "new_version": args.new,
        "sections": {
            k: {"added": len(v["added"]), "removed": len(v["removed"]),
                "changed": len(v["changed"])}
            for k, v in result.items()
        },
        "diff": result,
    }
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            json.dump(summary, f, ensure_ascii=False, indent=2)
        print(f"已写入：{args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
