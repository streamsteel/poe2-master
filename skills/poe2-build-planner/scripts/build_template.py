#!/usr/bin/env python3
"""Generate a Build Planner placement checklist and check PoB export code length.

Run from the skill directory:
    python3 scripts/build_template.py --class Shadow --ascendancy Assassin --skill "Ethereal Knives"
    python3 scripts/build_template.py --check-pob-code "$(cat pob-code.txt)"
    python3 scripts/build_template.py --list-ascendancies

Requires the Python standard library only. The player chooses the class,
ascendancy, and main skill. The 0.5.5 snapshot has 23 verified ascendancies;
four 1.0 additions are PENDING_GGPK. Do not paste more than 4,096 characters
in chat or assume that a 0.5 .build file still imports in 1.0.

Returns 0 on success, 1 for load or class/ascendancy errors, and 2 for
invalid CLI usage or an oversized PoB code (which still produces JSON).
"""

import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TEMPLATE_FILE = HERE.parent / "assets" / "build-template.json"

BUILD_DIR = "Documents\\My Games\\Path of Exile 2\\BuildPlanner\\"
POB_CODE_LIMIT = 4096


def load_template():
    with open(TEMPLATE_FILE, encoding="utf-8") as f:
        return json.load(f)


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Generate a POE2 .build placement checklist and check PoB export code length."
    )
    parser.add_argument("--class", dest="cls", help="Class name, such as Shadow or Warrior")
    parser.add_argument("--ascendancy", help="Ascendancy name, such as Assassin or Titan")
    parser.add_argument("--skill", help="Main skill name as shown in the player’s client")
    parser.add_argument("--pob-code", help="PoB export code to check alongside the checklist")
    parser.add_argument("--check-pob-code", help="Check PoB code length without generating a checklist")
    parser.add_argument("--list-ascendancies", action="store_true",
                        help="List verified ascendancies and the pending 1.0 additions")
    args = parser.parse_args(argv)

    try:
        tpl = load_template()
    except (OSError, json.JSONDecodeError) as exc:
        print(f"错误：读不到模板 {TEMPLATE_FILE}：{exc}", file=sys.stderr)
        return 1

    if args.list_ascendancies:
        print(json.dumps({"ascendancies_0_5_5_verified": tpl["ascendancies_0_5_5"],
                          "ascendancies_1_0_pending": tpl["ascendancies_1_0_pending"]},
                         ensure_ascii=False, indent=2))
        return 0

    code = args.check_pob_code if args.check_pob_code is not None else args.pob_code
    if args.check_pob_code is not None and not (args.cls or args.ascendancy):
        length = len(code)
        out = {"pob_code_length": length, "limit": POB_CODE_LIMIT,
               "pob_code_paste_allowed": length <= POB_CODE_LIMIT,
               "note": ("PoB 码长度 > 4096，禁贴聊天，请用文件或 pobb.in 链接分享。"
                        if length > POB_CODE_LIMIT else "长度合规，可以分享。")}
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return 2 if length > POB_CODE_LIMIT else 0

    if not (args.cls and args.ascendancy and args.skill):
        parser.error("--class、--ascendancy、--skill 三个参数缺一不可（玩家自选，脚本不代选）。")
        return 1

    known = {a["name"]: a for a in tpl["ascendancies_0_5_5"]}
    pending = {a["name"]: a for a in tpl["ascendancies_1_0_pending"]}
    if args.ascendancy in known:
        asc = known[args.ascendancy]
        status = "verified_0.5.5"
    elif args.ascendancy in pending:
        asc = pending[args.ascendancy]
        status = "PENDING_GGPK"
    else:
        print(f"错误：未知升华：{args.ascendancy}。用 --list-ascendancies 查看清单。",
              file=sys.stderr)
        return 1

    if asc.get("class") and asc["class"] != args.cls:
        print(f"错误：升华 {args.ascendancy} 属于职业 {asc['class']}，"
              f"与 --class {args.cls} 不符。", file=sys.stderr)
        return 1

    out = {
        "class": args.cls,
        "ascendancy": args.ascendancy,
        "ascendancy_status": status,
        "ascendancy_note": asc.get("note", ""),
        "main_skill": args.skill,
        "build_file_dir": BUILD_DIR,
        "build_file_name": f"{args.cls}-{args.ascendancy}.build",
        "steps": [
            f"把 .build 文件复制进 {BUILD_DIR}",
            "进游戏，按 P 打开天赋树",
            "点左上角 Build Planner 图标，下拉菜单选导入的 build",
            "天赋节点蓝色高亮显示路线，照着点",
        ],
        "pob_code_length": len(code) if code else None,
        "pob_code_paste_allowed": (len(code) <= POB_CODE_LIMIT) if code else None,
        "note": ("0.5 的 .build 文件在 1.0 很可能失效，开服后等作者更新再下。"
                 if status == "PENDING_GGPK"
                 else "1.0 天赋树大改，0.5.5 点法仅作对照，不可直接当 1.0 事实。"),
    }
    print(json.dumps(out, ensure_ascii=False, indent=2))
    if code and len(code) > POB_CODE_LIMIT:
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
