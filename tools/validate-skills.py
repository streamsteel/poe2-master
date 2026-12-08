#!/usr/bin/env python3
"""Validate Agent Skills bundles and poe2-master repository conventions.

Usage: python3 tools/validate-skills.py [--root DIR]
Requires Python 3.11+ and the packages in requirements-dev.txt.
Exit codes: 0 = passed, 1 = validation failure, 2 = usage error.
"""

import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

try:
    import yaml
except ModuleNotFoundError:
    sys.exit("Install the validator dependency with: python3 -m pip install -r requirements-dev.txt")

NAME_RE = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
TAG_RE = re.compile(r"</?[A-Za-z][^>]*>")
FRONTMATTER_FIELDS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}

# The following are project conventions, not Agent Skills format requirements.
REQUIRED_SECTIONS = ("Guardrails", "Workflow", "Examples", "Output format", "References")
REQUIRED_TERMS = ("Fact", "Inference", "Speculation", "Unverified", "[PoB2 not simulated]",
                  "POESESSID", "GPL-3.0")
FENCE_RE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
LINK_RE = re.compile(r"\[[^\]\n]+\]\(([^()\s]+)\)")


class FrontmatterLoader(yaml.SafeLoader):
    """Reject ambiguous duplicate keys instead of silently using the last value."""

    def construct_mapping(self, node, deep=False):
        if isinstance(node, yaml.MappingNode):
            keys = set()
            for key_node, _ in node.value:
                if key_node.tag == "tag:yaml.org,2002:merge":
                    key = "<<"
                else:
                    key = self.construct_object(key_node, deep=deep)
                    if not isinstance(key, str):
                        raise ValueError("YAML frontmatter mappings must have string keys")
                if key in keys:
                    raise ValueError(f"duplicate YAML key {key!r}")
                keys.add(key)
        return super().construct_mapping(node, deep=deep)


def parse_frontmatter(text):
    """Read a YAML mapping between exact delimiter lines."""
    lines = text.splitlines()
    if not lines or lines[0] != "---":
        raise ValueError("SKILL.md must start with a YAML frontmatter delimiter (---)")
    try:
        end = lines.index("---", 1)
    except ValueError as exc:
        raise ValueError("missing closing frontmatter delimiter (---)") from exc
    try:
        fields = yaml.load("\n".join(lines[1:end]), Loader=FrontmatterLoader)
    except yaml.YAMLError as exc:
        problem = getattr(exc, "problem", None) or str(exc)
        raise ValueError(f"invalid YAML frontmatter: {problem}") from exc
    if not isinstance(fields, dict) or not all(isinstance(key, str) for key in fields):
        raise ValueError("YAML frontmatter must be a mapping with string keys")
    return fields, lines[end + 1:]


def without_fences(lines):
    """Yield prose lines so example code cannot satisfy headings or link checks."""
    fence = None
    for line in lines:
        marker = FENCE_RE.match(line)
        if fence is None:
            if marker:
                fence = marker[1]
            else:
                yield line
        elif marker and marker[1].startswith(fence) and not marker[2].strip():
            fence = None


def validate_frontmatter(fields, name):
    errors = []
    skill_name = fields.get("name")
    if (not isinstance(skill_name, str) or not 1 <= len(skill_name) <= 64
            or not NAME_RE.fullmatch(skill_name) or any(
                reserved in skill_name for reserved in ("anthropic", "claude")
            )):
        errors.append("name must be 1–64 lowercase letters, digits, or hyphens, without reserved words")
    if skill_name != name:
        errors.append(f"frontmatter name {skill_name!r} must match the folder name {name!r}")

    desc = fields.get("description")
    if not isinstance(desc, str) or not desc.strip() or len(desc) > 1024 or TAG_RE.search(desc):
        errors.append("description must be non-blank text of up to 1024 characters without XML tags")

    if "compatibility" in fields:
        compat = fields["compatibility"]
        if not isinstance(compat, str) or not compat.strip() or len(compat) > 500:
            errors.append("compatibility must be non-blank text of up to 500 characters")
    if "allowed-tools" in fields and not isinstance(fields["allowed-tools"], str):
        errors.append("allowed-tools must be a string")
    unknown = fields.keys() - FRONTMATTER_FIELDS
    if unknown:
        errors.append(f"unsupported portable frontmatter fields: {', '.join(sorted(unknown))}")

    if fields.get("license") != "MIT":
        errors.append("license must be MIT")
    meta = fields.get("metadata")
    if not isinstance(meta, dict) or not all(
        isinstance(key, str) and isinstance(value, str) for key, value in meta.items()
    ):
        errors.append("metadata.author, metadata.version, and other metadata entries must be strings")
    else:
        for key in ("author", "version"):
            if not meta.get(key, "").strip():
                errors.append(f"metadata.{key} is required")
    return errors


def validate_links(skill_dir, prose):
    """Check inline relative links and first-level discovery of reference files."""
    errors = []
    linked = set()
    for link in LINK_RE.findall(prose):
        try:
            url = urlsplit(link)
        except ValueError:
            errors.append(f"invalid link: {link}")
            continue
        if url.scheme or url.netloc or not url.path:
            continue
        path = unquote(url.path)
        try:
            target = (skill_dir / path).resolve()
        except (OSError, RuntimeError, ValueError):
            errors.append(f"invalid linked path: {link}")
            continue
        if path.startswith("/") or "\\" in path or not target.is_relative_to(skill_dir):
            errors.append(f"link must be relative and stay inside the skill: {link}")
        elif not target.exists():
            errors.append(f"linked path does not exist: {link}")
        else:
            linked.add(target)
    for ref in sorted((skill_dir / "references").rglob("*.md")):
        if ref.resolve() not in linked:
            errors.append(f"link {ref.relative_to(skill_dir)} directly from SKILL.md")
        ref_lines = ref.read_text(encoding="utf-8").splitlines()
        if len(ref_lines) > 100 and not any(
            line.rstrip() in {"## Contents", "## Table of contents"} for line in without_fences(ref_lines)
        ):
            errors.append(f"{ref.relative_to(skill_dir)} needs a contents section (over 100 lines)")
    return errors


def validate_skill(skill_dir):
    skill_dir = skill_dir.resolve()
    name = skill_dir.name
    try:
        fields, body = parse_frontmatter((skill_dir / "SKILL.md").read_text(encoding="utf-8"))
    except FileNotFoundError:
        return [f"{name}: missing SKILL.md"]
    except (OSError, ValueError) as exc:
        return [f"{name}: {exc}"]

    errors = validate_frontmatter(fields, name)
    if len(body) >= 500:
        errors.append(f"SKILL.md body has {len(body)} lines, must be under 500")
    prose_lines = list(without_fences(body))
    prose = "\n".join(prose_lines)
    headings = {line.rstrip() for line in prose_lines}
    for section in REQUIRED_SECTIONS:
        if f"## {section}" not in headings:
            errors.append(f"body is missing ## {section}")
    for term in REQUIRED_TERMS:
        if term not in prose:
            errors.append(f"body is missing guardrail term {term!r}")

    try:
        errors.extend(validate_links(skill_dir, prose))
    except (OSError, UnicodeError) as exc:
        errors.append(f"could not read bundled references: {exc}")

    if not any(path.is_file() for path in (skill_dir / "scripts").glob("*.py")):
        errors.append("scripts/ must contain at least one Python script")
    for data in sorted(skill_dir.rglob("*.json")):
        try:
            json.loads(data.read_text(encoding="utf-8"))
        except (OSError, ValueError) as exc:
            errors.append(f"{data.relative_to(skill_dir)} is not valid JSON: {exc}")
    return [f"{name}: {error}" for error in errors]


def main():
    parser = argparse.ArgumentParser(description="Validate poe2-master skills.")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent,
                        help="project root (default: parent of tools/)")
    args = parser.parse_args()
    skills_dir = args.root / "skills"
    if not skills_dir.is_dir():
        parser.error(f"{skills_dir} not found")
    skill_dirs = sorted(path for path in skills_dir.iterdir() if path.is_dir())
    if not skill_dirs:
        parser.error(f"no skill directories found in {skills_dir}")

    passed = 0
    for skill_dir in skill_dirs:
        errors = validate_skill(skill_dir)
        if errors:
            print(f"FAIL {skill_dir.name}")
            for error in errors:
                print(f"  - {error}")
        else:
            print(f"PASS {skill_dir.name}")
            passed += 1
    print(f"\n{passed} / {len(skill_dirs)} skills passed")
    return int(passed != len(skill_dirs))


if __name__ == "__main__":
    sys.exit(main())
