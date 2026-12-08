# Contributing to poe2-master

Thank you for helping improve this project. This file is the short version;
the long version lives in [docs/contributing.md](docs/contributing.md).

## How to contribute

1. Fork the repository and create a branch from `main`.
2. Make your change. Keep each skill focused on one job.
3. Run the checks locally before opening a pull request:
   ```bash
   python3 tools/validate-skills.py
   for f in skills/*/scripts/*.py; do python3 "$f" --help > /dev/null || echo "FAIL $f"; done
   ```
4. Open a pull request describing what changed, which sources you used,
   and what is still unverified.

## Adding a new skill

- Create `skills/<skill-name>/` with `SKILL.md`, `scripts/`, `references/`,
  `assets/` (see [docs/contributing.md](docs/contributing.md) for the template).
- `SKILL.md` must follow the Agent Skills standard (agentskills.io):
  frontmatter `name` (lowercase, hyphens, equals the folder name),
  `description` (1–1024 chars, what it does + when to use it + trigger
  keywords), `license: MIT`, `metadata` with author and version.
- Body under 500 lines / 5000 tokens. Long tables go in `references/`.
- Every skill must carry the red lines (see SKILL.md files): separate
  事实 / 推演 / 推测, mark anything unverified as 未核实, mark unmodelled
  numbers `[PoB2未模拟]`, never ask users for a POESESSID, never teach
  duplication / infinite-farming or other real bug exploitation.
- Every job with more than three fixed steps must ship a runnable script
  in `scripts/` (Python standard library + optional `requests`), with
  `--help` working and structured JSON output. Scripts must fail loudly
  instead of inventing numbers.

## Verification rules

- Facts need a source link and a verification date. 0.5 / 0.5.5 prices,
  routes and builds are **not** 1.0 facts; mark 1.0-pending items
  `PENDING_GGPK` / 未核实.
- Do not copy code from GPL-3.0 projects (notably
  `exilemoulei/pob4agents`) into this MIT-licensed project. Borrow ideas
  and structure only, and credit the source in README Acknowledgments
  and in the skill's references.
- This project is a generic tool for all players. **Do not submit any
  personal data**: no account names, no POESESSID or other session
  credentials, no chat logs, no personal preferences, no employer or
  salary information. Contributions must be generic game knowledge only.

## Code of conduct

Be kind and factual. See [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
Report security issues privately, see [SECURITY.md](SECURITY.md).
