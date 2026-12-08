#!/usr/bin/env python3
"""POE2 PoB2 验算工具：load / diagnose / summary，红字闸门，去水说明。

用法：
    python3 pob_verify.py --help
    python3 pob_verify.py --source build.xml
    python3 pob_verify.py --source pob-code.txt --json
    python3 pob_verify.py --source build.xml --no-pob2
    python3 pob_verify.py --example

输入：
    --source  PoB 导出 XML 文件，或含 PoB 分享码的文本文件。
              分享码也可经 stdin 传入（--source -）。
    --code    直接给分享码字符串；长度 > 4096 字符时拒绝（禁贴聊天的大码），
              请先存文件再用 --source 传入。

行为：
    1. 优先调本地 pob2 CLI（~/workspace/poe2-agent/tools/pob2/bin/pob2，
       环境变量 POB2_CLI 可覆盖路径），跑 diagnose + summary，输出 JSON。
    2. pob2 不可用或失败时，退回基础解析：base64url + zlib 解码分享码
       或直接解析 XML，提取等级/职业/主技能/技能组数，只做基础检查，
       全部数值标 [PoB2未模拟]，不编 DPS。
    3. 绝不输出、不读取、不要求 POESESSID。PoB 码 >4096 字符禁贴聊天，
       请用文件传递。

去水说明：
    pob2 报的 Combined DPS 是 PinnacleSustained（已去水），原始面板会被
    除掉几倍，不要拿原始面板当结论。
    例（0.5.5，Twister 佣兵实测）：原始面板 Combined 306,058，
    去水后 PinnacleSustained 231,730，Raw 216,186。

依赖：仅 Python 3.8+ 标准库（argparse / base64 / json / os / pathlib /
      subprocess / sys / xml.etree.ElementTree / zlib）。
      可选：本地 pob2 CLI（不在时自动退回基础解析）。

退出码：
    0  正常输出（pob2 模式或基础解析模式）
    1  参数错误（分享码过长、输入为空等）
    2  输入文件缺失或解析失败
    3  pob2 与基础解析都失败（报清原因，不编数字）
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
    """找本地 pob2 CLI；环境变量 POB2_CLI 可覆盖；找不到返回 None。"""
    override = os.environ.get("POB2_CLI")
    if override:
        p = Path(override)
        return p if p.is_file() else None
    return DEFAULT_POB2 if DEFAULT_POB2.is_file() else None


def run_pob2(pob2: Path, source: Path) -> dict | None:
    """调 pob2 diagnose；成功返回解析后的 JSON，失败返回 None（调用方退回基础解析）。"""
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
    """base64url + zlib 解码 PoB 分享码为 XML 根节点；失败抛 ValueError。"""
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
    """从 PoB XML 提取基础信息；不算 DPS，只做基础检查。

    PoB2 XML 结构（实测）：根 PathOfBuilding2；Build 属性有
    level / className / ascendClassName / mainSocketGroup（无 classId）；
    Skills > SkillSet > Skill（组）> Gem（nameId 为技能名）。
    存档内嵌的 PlayerStat 是作者原 PoB 算的，未经本机 pob2 重算，
    只原样标注，不当验算结论。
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
    """按文件内容分流：XML 直接解析，否则当分享码解码。"""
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
        description="POE2 PoB2 验算：优先调本地 pob2 CLI 跑 diagnose；无 CLI 时基础解析并标 [PoB2未模拟]。"
    )
    parser.add_argument("--source", type=str, default=None,
                        help="PoB XML 或分享码文件路径；用 - 表示从 stdin 读")
    parser.add_argument("--code", type=str, default=None,
                        help="直接给分享码字符串；>4096 字符时拒绝，请存文件用 --source")
    parser.add_argument("--no-pob2", action="store_true",
                        help="不调 pob2 CLI，只做基础解析（标 [PoB2未模拟]）")
    parser.add_argument("--example", action="store_true",
                        help="输出内置的 Twister 佣兵验算示例（0.5.5 实测数）")
    parser.add_argument("--json", action="store_true", help="输出 JSON（默认人类可读文本）")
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
