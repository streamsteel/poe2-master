# Installation

Use an Agent Skills client and Python 3.11+ for the bundled scripts.
To use the optional installer, have Node.js and `npx` available.
The validation dependencies are needed only when working on this repository.

## Install with the Skills CLI

List the skills without installing:

```bash
npx skills add streamsteel/poe2-master --list
```

Install all available skills or select one:

```bash
npx skills add streamsteel/poe2-master
npx skills add streamsteel/poe2-master --skill poe2-campaign-speedrun
```

The installer defaults to the current project. Add `-g` for user-level installation.
To try an unpublished change, run `npx skills add . --list` inside the
checkout first, then point the installer at `.` instead of the GitHub repo.
For installer options, see the [Skills CLI reference](https://github.com/vercel-labs/skills/blob/main/docs/commands.md).

## Manual install

Copy the whole skill folder, including scripts, references, and assets.

| Client | Project-level directory | User-level directory |
|---|---|---|
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |
| Codex | `.agents/skills/` | `~/.agents/skills/` |

For example, install one skill for the current Claude Code project:

```bash
mkdir -p .claude/skills
cp -R skills/poe2-campaign-speedrun .claude/skills/
```

The resulting entry point is
`.claude/skills/poe2-campaign-speedrun/SKILL.md`.
See [Claude Code's skill documentation](https://code.claude.com/docs/en/skills)
for discovery and precedence.

## Verify the install

If you used the installer, run `npx skills list` (add `-g` for a global
install). In Claude Code, try `/poe2-campaign-speedrun` or ask for a
level 28 campaign checkpoint to exercise description matching.
A manual invocation proves the skill is present, not that its
description triggers automatically.

## Updating

Re-run the installer for the same source or replace the complete
manually installed folder. Keep local SQLite and other generated
state outside the installed skill folder. For scripts that take `--db`,
pass a path in your own workspace. Run one-shot source and price checks
again as needed, or schedule them separately.
