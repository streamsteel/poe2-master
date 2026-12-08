#!/usr/bin/env python3
"""Verify a PoE2 build with a local pob2 CLI or inspect its export structure.

Usage:
    python3 scripts/pob_verify.py --source build.xml
    python3 scripts/pob_verify.py --source saved-code.txt
    python3 scripts/pob_verify.py --source - --no-pob2 --json
    python3 scripts/pob_verify.py --example

--source accepts XML or a saved share code. Use '-' for stdin. --code accepts
a share code directly up to 4,096 characters, but files are preferred. Never
request, read, or print POESESSID.

The wrapper calls local pob2 diagnose using POB2_CLI or the default path
~/workspace/poe2-agent/tools/pob2/bin/pob2. Without a working simulator, it
reads XML directly or decodes a base64url/zlib export, then reports structure
and the main skill. A fallback result carries the localized not-simulated
label and does not establish DPS, EHP, or resistances. Do not treat embedded
author-stored numbers as a new simulation.

Requires Python 3.10+ and its standard library. The local CLI is optional.
Exit codes: 0 on success, 1 for empty input or an oversized direct code,
and 2 for unavailable or malformed input or invalid arguments.
"""
import argparse
import base64
import json
import os
import subprocess
import sys
import xml.etree.ElementTree as ET
import zlib
from pathlib import Path

DEFAULT_POB2 = Path.home() / "workspace" / "poe2-agent" / "tools" / "pob2" / "bin" / "pob2"
MAX_CHAT_CODE_LEN = 4096
POB2_TIMEOUT_S = 120

EXAMPLE_PATH = Path(__file__).resolve().parent.parent / "assets" / "pob-verify-example.json"


def find_pob2() -> Path | None:
    """Find the local pob2 CLI, using POB2_CLI when set. Return None if missing."""
    override = os.environ.get("POB2_CLI")
    if override:
        p = Path(override)
        return p if p.is_file() else None
    return DEFAULT_POB2 if DEFAULT_POB2.is_file() else None


def run_pob2(pob2: Path, source: Path) -> dict | None:
    """Run pob2 diagnose and return parsed JSON, or None to request fallback parsing."""
    try:
        proc = subprocess.run(
            [str(pob2), "--json", "--offline", "--quiet", "diagnose", str(source)],
            capture_output=True, text=True, timeout=POB2_TIMEOUT_S,
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        print(f"提示：pob2 调用失败（{exc}），退回基础解析并标 [PoB2未模拟]。",
              file=sys.stderr)
        return None
    if proc.returncode != 0:
        print(f"提示：pob2 diagnose 退出码 {proc.returncode}："
              f"{(proc.stderr or proc.stdout).strip()[:300]}",
              file=sys.stderr)
        print("提示：退回基础解析并标 [PoB2未模拟]。", file=sys.stderr)
        return None
    try:
        return json.loads(proc.stdout)
    except json.JSONDecodeError:
        print("提示：pob2 输出不是合法 JSON，退回基础解析并标 [PoB2未模拟]。",
              file=sys.stderr)
        return None


def decode_share_code(code: str) -> ET.Element:
    """Decode a base64url/zlib PoB share code to an XML root, or raise ValueError."""
    code = "".join(code.split())
    try:
        raw = base64.urlsafe_b64decode(code + "=" * (-len(code) % 4))
        xml_bytes = zlib.decompress(raw)
    except Exception as exc:
        raise ValueError(f"分享码解码失败（base64url+zlib）：{exc}") from exc
    try:
        return ET.fromstring(xml_bytes)
    except ET.ParseError as exc:
        raise ValueError(f"解码后的 XML 解析失败：{exc}") from exc


def basic_parse_xml(root: ET.Element) -> dict:
    """Read basic build metadata from PoB XML without calculating DPS.

    Observed PoB2 exports use a PathOfBuilding2 root with Build attributes
    level, className, ascendClassName, and mainSocketGroup (not classId).
    Skills > SkillSet > Skill > Gem uses nameId for the skill name.
    Embedded PlayerStat values come from the author, not this PoB2 run.
    """
    build = root.find("Build")
    attrs = build.attrib if build is not None else {}
    level = attrs.get("level")
    main_group = attrs.get("mainSocketGroup")
    skills = root.find("Skills")
    groups = []
    if skills is not None:
        skill_set = skills.find("SkillSet")
        groups = skill_set.findall("Skill") if skill_set is not None else []
    main_skill = None
    if main_group is not None:
        try:
            idx = int(main_group) - 1
            if 0 <= idx < len(groups):
                gems = groups[idx].findall("Gem")
                main_skill = (gems[0].get("nameSpec") or gems[0].get("nameId")) if gems else None
        except ValueError:
            main_skill = None
    embedded = {}
    if build is not None:
        for stat in build.findall("PlayerStat"):
            if stat.get("stat") in ("CombinedDPS", "TotalDPS", "Life", "EnergyShield"):
                try:
                    embedded[stat.get("stat")] = round(float(stat.get("value")), 2)
                except (TypeError, ValueError):
                    pass
    return {
        "mode": "basic_parse",
        "label": "[PoB2未模拟]",
        "level": int(level) if level and level.isdigit() else None,
        "className": attrs.get("className"),
        "ascendClassName": attrs.get("ascendClassName"),
        "mainSocketGroup": main_group,
        "mainSkill": main_skill,
        "skillGroupCount": len(groups),
        "embedded_stats_author_stored": embedded,
        "checks": {
            "level_present": level is not None,
            "main_skill_present": main_skill is not None,
        },
        "note": ("基础解析模式：只确认 XML 结构与主技能，未经 pob2 引擎计算。"
                 "embedded_stats_author_stored 是存档内嵌的作者原 PoB 数值，"
                 "未经本机 pob2 重算，不得当验算结论；任何 DPS / EHP 数字"
                 "在此模式下都不存在，须标 [PoB2未模拟]，不得凭空补数。"),
    }


def basic_parse_source(source: Path) -> dict:
    """Parse XML directly, or decode the input as a share code."""
    text = source.read_text(encoding="utf-8", errors="strict")
    stripped = text.strip()
    if stripped.startswith("<"):
        try:
            root = ET.fromstring(stripped)
        except ET.ParseError as exc:
            print(f"错误：XML 解析失败：{exc}", file=sys.stderr)
            sys.exit(2)
        return basic_parse_xml(root)
    if not stripped:
        print("错误：输入文件为空。", file=sys.stderr)
        sys.exit(1)
    try:
        return basic_parse_xml(decode_share_code(stripped))
    except ValueError as exc:
        print(f"错误：{exc}", file=sys.stderr)
        sys.exit(2)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Verify a PoE2 build with local pob2 diagnose, or parse it without simulation."
    )
    parser.add_argument("--source", type=str, default=None,
                        help="PoB XML or share-code file. Use '-' to read stdin.")
    parser.add_argument("--code", type=str, default=None,
                        help="Share code up to 4,096 characters. For longer codes, pass a file to --source.")
    parser.add_argument("--no-pob2", action="store_true",
                        help="Parse the build without invoking the pob2 simulator.")
    parser.add_argument("--example", action="store_true",
                        help="Print the bundled Twister Mercenary example recorded on 0.5.5.")
    parser.add_argument("--json", action="store_true", help="Print JSON instead of the usual human-readable text.")
    args = parser.parse_args(argv)

    if args.example:
        try:
            example = json.loads(EXAMPLE_PATH.read_text(encoding="utf-8"))
        except (FileNotFoundError, json.JSONDecodeError) as exc:
            print(f"错误：示例文件不可用：{exc}", file=sys.stderr)
            return 2
        print(json.dumps(example, ensure_ascii=False, indent=2) if args.json
              else json.dumps(example, ensure_ascii=False, indent=2))
        return 0

    if args.code is not None:
        if len(args.code) > MAX_CHAT_CODE_LEN:
            print(f"错误：分享码 {len(args.code)} 字符，超过 {MAX_CHAT_CODE_LEN} 字符上限，"
                  "禁贴聊天。请把码存进文件再用 --source 传入。", file=sys.stderr)
            return 1
        if not args.code.strip():
            print("错误：--code 为空。", file=sys.stderr)
            return 1
        try:
            result = basic_parse_xml(decode_share_code(args.code))
        except ValueError as exc:
            print(f"错误：{exc}", file=sys.stderr)
            return 2
        result["note"] += "（分享码经 --code 传入，长度合规。）"
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0

    if args.source is None:
        parser.error("须指定 --source、--code 或 --example")
    if args.source == "-":
        text = sys.stdin.read()
        if not text.strip():
            print("错误：stdin 为空。", file=sys.stderr)
            return 1
        tmp = Path("/tmp/pob_verify_stdin.txt")
        tmp.write_text(text, encoding="utf-8")
        source = tmp
    else:
        source = Path(args.source)
        if not source.is_file():
            print(f"错误：输入文件不存在：{source}", file=sys.stderr)
            return 2

    result = None
    if not args.no_pob2:
        pob2 = find_pob2()
        if pob2 is None:
            print(f"提示：本地 pob2 CLI 不存在（{DEFAULT_POB2}），"
                  "退回基础解析并标 [PoB2未模拟]。", file=sys.stderr)
        else:
            raw = run_pob2(pob2, source)
            if raw is not None:
                result = {"mode": "pob2", "label": "pob2 实测",
                          "pob2_cli": str(pob2), "output": raw,
                          "note": ("pob2 实测输出。Combined DPS 为 PinnacleSustained"
                                   "（已去水），不要拿原始面板当结论。红字闸门见 "
                                   "output 内 audit / diagnose 字段；有红字先停闸确认，"
                                   "禁继续跑换装/市集。")}
    if result is None:
        result = basic_parse_source(source)

    if args.json or result["mode"] == "pob2":
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0

    print(f"模式：{result['mode']} {result['label']}")
    print(f"等级：{result.get('level')}，职业：{result.get('className')} / "
          f"{result.get('ascendClassName')}，主技能组：{result.get('mainSocketGroup')}，"
          f"主技能：{result.get('mainSkill')}，技能组数：{result.get('skillGroupCount')}")
    print(result["note"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
