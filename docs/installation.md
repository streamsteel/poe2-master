# Installation

## Prerequisites

- Node.js 18+ (only needed for the `npx skills add` installer)
- Python 3.11+ (to run the bundled scripts and the validator)
- A skills-compatible harness: Claude Code, Codex, Cursor, GitHub
  Copilot, Gemini CLI, or any other client listed at
  https://agentskills.io

## Install with npx skills add (recommended)

This project is meant to live in a public GitHub repository named
`poe2-master`. Replace `<owner>` with your own GitHub username (or the
organisation that owns the repository) in every command below. The
project has **not** been published yet; the commands below work once
you push this project to GitHub under that name.

Install all 10 skills:

```bash
npx skills add <owner>/poe2-master
```

Install a single skill:

```bash
npx skills add <owner>/poe2-master --skill poe2-campaign-speedrun
```

The Skills CLI auto-detects the harnesses installed on your machine
and installs into the right directory for each. If it asks which
client to target, pick the one you use. Behaviour follows the CLI's
own prompts; if a future CLI version changes the flags, follow what
the CLI prints.

## Where skills land

| Harness | Install path |
|---|---|
| Claude Code | `~/.claude/skills/<skill-name>/` |
| Codex | `~/.codex/skills/<skill-name>/` |
| Generic / cross-client | `.agents/skills/<skill-name>/` (project) or `~/.agents/skills/<skill-name>/` (user) |

Restart your harness after installing so it picks up the new skills.
A skill is only loaded when its description matches your task; the
harness reads `SKILL.md` on activation and scripts/references on demand.

## Manual install

Copy a skill folder into one of the paths above, for example:

```bash
cp -r skills/poe2-ninja-economy ~/.claude/skills/
```

No build step is needed. Skills are plain folders with a `SKILL.md`
file; scripts are plain Python.

## Verify the install

```bash
npx skills list
ls -1 ~/.claude/skills/
python3 tools/validate-skills.py
```

## Updating

Re-run the same `npx skills add` command after pulling the latest
`main`. Skills that changed are overwritten; your local sqlite
databases (created by the sync scripts) are not part of the repo and
are left alone.
