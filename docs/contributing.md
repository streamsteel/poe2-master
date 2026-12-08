# Contributing (long version)

## Skill template

Every skill is a folder:

```
skills/<skill-name>/
├── SKILL.md          # Required: frontmatter + instructions
├── scripts/          # Required: at least one runnable .py script
├── references/       # Required: distilled source material
└── assets/           # Optional: JSON data, templates
```

### SKILL.md

```yaml
---
name: <skill-name>
description: <what it does + when to use it + trigger keywords>
license: MIT
metadata:
  author: poe2-master contributors
  version: "1.0.0"
---

# <skill-name>

## 红线
## 步骤
## 示例
## 输出格式
## 来源 / Credits
```

Rules:

- `name` must equal the folder name: 1–64 chars, lowercase letters,
  digits, hyphens only, no leading/trailing/double hyphens.
- `description` must be 1–1024 chars and say what the skill does,
  when to use it, and the trigger keywords, in imperative form
  ("Use when …").
- Body under 500 lines and under ~5000 tokens. Put long tables and
  long texts in `references/*.md` and link them with relative paths,
  one level deep.
- The red-line section must contain, verbatim: 事实 / 推演 / 推测,
  未核实, `[PoB2未模拟]`, a ban on asking users for POESESSID, a ban
  on teaching duplication / infinite-farming or other real bug
  exploitation, and the GPL-3.0 note for pob4agents (borrow ideas
  only, never copy code).
- Body text is Simplified Chinese; game terms (skill names, area
  names, item names) use Traditional Chinese, matching how players
  look them up on poe2db.tw.
- No personal content: no names of private individuals as owners of
  goals or preferences, no employers, no salaries, no account data.
  Public creators (for example DevilCat / 小吉) may be cited only as
  public sources, with a link.

### Scripts

- Python 3.11+ standard library, plus optional `requests`.
- Every script must answer `--help` and exit 0 on it.
- Output structured JSON on stdout; errors go to stderr with a clear
  reason and a non-zero exit code. Never invent numbers when a source
  is unreachable.
- A job with more than three fixed steps must have a script; prose
  alone is not enough.
- Header comment in every script: usage, dependencies, exit codes.

### References and assets

- Every reference file notes its source link, verification date
  (2026-12-08 for the initial import), and whether each item is
  已核实 / 未核实.
- Do not copy whole source files into the repo. Distil them.
- Do not commit GGPK dumps, `.dat64` files, downloaded `.filter`
  files, or sqlite databases (see `.gitignore`).

## Review checklist for a pull request

1. `python3 tools/validate-skills.py` passes.
2. Every script passes `python3 <script> --help`.
3. New claims carry sources and verification dates.
4. No personal data, no credentials, no copied GPL-3.0 code.
5. Credits updated in README Acknowledgments if a new upstream
   project was used.
