#!/usr/bin/env python3
"""Validate every skill in skills/*/SKILL.md against the Agent Skills standard.

Usage:
    python3 tools/validate-skills.py [--root DIR]

Checks per skill:
  - SKILL.md exists and starts with YAML frontmatter delimited by ---
  - name: lowercase letters/digits/hyphens only, 1-64 chars, equals folder name
  - description: 1-1024 chars, non-empty
  - license: MIT present; metadata.author and metadata.version present
  - body: fewer than 500 lines
  - body contains the red-line strings every poe2-master skill must carry
  - body contains the sections: steps, examples, output format
  - scripts/ holds at least one .py file; assets/*.json (if any) parses

Exit codes: 0 = all passed; 1 = one or more failures; 2 = usage error.
Dependencies: Python 3.11+ standard library only.
"""

import argparse
import json
import re
import sys
from pathlib import Path

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")

# Every SKILL.md must carry these red-line strings verbatim (see CONTRIBUTING.md).
REQUIRED_STRINGS = [
    "红线",
    "事实",
    "推演",
    "推测",
    "未核实",
    "[PoB2未模拟]",
    "POESESSID",
    "GPL-3.0",
]

# Section markers (Chinese) every SKILL.md must contain.
REQUIRED_SECTIONS = ["步骤", "示例", "输出格式"]


def parse_frontmatter(text):
    """Return (frontmatter dict, body) or raise ValueError."""
    if not text.startswith("---\n"):
        raise ValueError("SKILL.md must start with YAML frontmatter delimited by ---")
    end = text.find("\n---", 3)
    if end == -1:
        raise ValueError("closing --- for frontmatter not found")
    raw = text[4:end]
    body = text[end + 4:].lstrip("\n")
    fm = {}
    current_key = None
    for line in raw.splitlines():
        if not line.strip():
            continue
        if line.startswith("  ") and current_key in ("metadata",):
            key, _, value = line.strip().partition(":")
            fm.setdefault("metadata", {})[key.strip()] = value.strip().strip('"')
            continue
        key, _, value = line.partition(":")
        key = key.strip()
        value = value.strip()
        if key == "metadata":
            fm["metadata"] = {}
            current_key = "metadata"
        else:
            current_key = key
            fm[key] = value.strip('"')
    return fm, body


def validate_skill(skill_dir):
    errors = []
    name = skill_dir.name
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        return [f"{name}: missing SKILL.md"]
    text = skill_md.read_text(encoding="utf-8")
    lines = text.splitlines()
    if len(lines) >= 500:
        errors.append(f"{name}: SKILL.md has {len(lines)} lines, must be < 500")
    try:
        fm, body = parse_frontmatter(text)
    except ValueError as exc:
        return [f"{name}: {exc}"]
    fm_name = fm.get("name", "")
    if fm_name != name:
        errors.append(f"{name}: frontmatter name {fm_name!r} != folder name {name!r}")
    if not NAME_RE.match(fm_name) or not 1 <= len(fm_name) <= 64:
        errors.append(f"{name}: name {fm_name!r} must be 1-64 chars, lowercase + digits + hyphens")
    desc = fm.get("description", "")
    if not 1 <= len(desc) <= 1024:
        errors.append(f"{name}: description length {len(desc)} must be 1-1024 chars")
    if fm.get("license") != "MIT":
        errors.append(f"{name}: license must be MIT, got {fm.get('license')!r}")
    meta = fm.get("metadata") or {}
    if not meta.get("author"):
        errors.append(f"{name}: metadata.author missing")
    if not meta.get("version"):
        errors.append(f"{name}: metadata.version missing")
    for needle in REQUIRED_STRINGS:
        if needle not in body:
            errors.append(f"{name}: body missing required red-line string {needle!r}")
    for section in REQUIRED_SECTIONS:
        if section not in body:
            errors.append(f"{name}: body missing section {section!r}")
    scripts = sorted((skill_dir / "scripts").glob("*.py")) if (skill_dir / "scripts").is_dir() else []
    if not scripts:
        errors.append(f"{name}: scripts/ must contain at least one .py file")
    for asset in sorted((skill_dir / "assets").glob("*.json")) if (skill_dir / "assets").is_dir() else []:
        try:
            json.loads(asset.read_text(encoding="utf-8"))
        except Exception as exc:
            errors.append(f"{name}: assets/{asset.name} is not valid JSON: {exc}")
    return errors


def main():
    parser = argparse.ArgumentParser(description="Validate poe2-master skills.")
    parser.add_argument("--root", default=None, help="project root (default: parent of tools/)")
    args = parser.parse_args()
    root = Path(args.root) if args.root else Path(__file__).resolve().parent.parent
    skills_dir = root / "skills"
    if not skills_dir.is_dir():
        print(f"error: {skills_dir} not found", file=sys.stderr)
        return 2
    skill_dirs = sorted(p for p in skills_dir.iterdir() if p.is_dir())
    if not skill_dirs:
        print("error: no skills found", file=sys.stderr)
        return 2
    all_errors = []
    for skill_dir in skill_dirs:
        errs = validate_skill(skill_dir)
        if errs:
            all_errors.extend(errs)
            print(f"FAIL {skill_dir.name} ({len(errs)} error(s))")
            for err in errs:
                print(f"  - {err}")
        else:
            print(f"PASS {skill_dir.name}")
    print(f"\n{len(skill_dirs) - len({e.split(':')[0] for e in all_errors})} / {len(skill_dirs)} skills passed")
    if all_errors:
        print(f"{len(all_errors)} error(s) total")
        return 1
    print("All skills valid.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
