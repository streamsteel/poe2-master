# Authoring a poe2-master skill

Follow the [Agent Skills specification](https://agentskills.io/specification)
for the bundle format and [Anthropic’s Skills handbook](https://claude.com/resources/guides/the-complete-guide-to-building-skills-for-claude)
for discovery, on-demand loading, and evaluation.

## Bundle layout

```text
skills/<skill-name>/
├── SKILL.md          # Discovery metadata and core instructions
├── scripts/          # Runnable helpers
├── references/       # Read on demand
├── assets/           # Templates and data, when needed
└── examples/         # Optional sample inputs for scripts
```

Copy the complete folder when installing a skill. A skill must not
depend on files outside its own folder. Mention other skills by name
and describe when to use them if installed.

## SKILL.md template

```markdown
---
name: example-skill
description: Checks a Path of Exile 2 input against bundled data. Use when the player wants to validate a local input before importing it.
license: MIT
compatibility: Python 3.11 or later for the bundled script.
metadata:
  author: poe2-master contributors
  version: "1.0.0"
---

# Example Skill

## Guardrails

Separate Fact, Inference, and Speculation. Mark unconfirmed data
Unverified and pending client data PENDING_GGPK. Mark unmodeled
values [PoB2 not simulated]. Respond in the player's language and
preserve any exact in-game literals they need. Never request
POESESSID or teach real bug exploitation. Do not copy GPL-3.0 code.

## Workflow

1. Validate the input and identify the game version.
2. Run the bundled script and report missing data explicitly.

## Examples

Run `python3 scripts/check.py --input assets/example.json` from the
directory containing this SKILL.md.

## Output format

Return the version, result, source, and verification status.

## References

- [Input format](references/input-format.md) for field details.
```

The Agent Skills format requires only `name` and `description`.
Use a lowercase, hyphenated name that matches the folder, with at most
64 characters and no `anthropic` or `claude` reserved words. Write the
description in third person with concrete requests that should trigger
the skill. Keep it under the 1,024-character limit. Add
`compatibility` when the workflow has dependencies such as Python,
network access, or a local PoB2 CLI.

This repo also requires MIT licensing metadata, the sections shown
above, and at least one runnable Python script. Keep the body under
500 lines. Move dense tables and version snapshots into directly
linked references. Use forward slashes in bundle paths and a contents
section for references over 100 lines. Include the relevant version,
source, date, and verification status with domain claims.

## Language and scripts

- Write metadata, agent instructions, maintainer documentation, code
  comments, docstrings, and help text in English. Respond to players
  in their language. Preserve Chinese user docs, localized game names,
  exact regexes and search values, and existing localized CLI results.
- Document script prerequisites, invocation, and exit codes.
  Supply a small runnable example and state whether it needs network
  access, a local file, or an optional executable.
- Provide `--help` and preserve the script's documented text or JSON
  format. On failure include the reason and return a non-zero code.
- Do not commit credentials, personal data, GGPK dumps, `.dat64`
  files, downloaded filters, or local databases.

## Evaluate in the client

The [local checks](../CONTRIBUTING.md#local-checks) validate structure
and offline script behavior. When changing a skill, also try a
positive prompt, an adjacent prompt that should select a different
skill, and a case with missing or unsupported data.

| Prompt | Expected behavior |
|---|---|
| “I'm level 28 in PoE2. Which route and permanent reward are next?” | Campaign skill uses the bundled snapshot and flags unverified acts. |
| “I need today's Divine Orb price, not a farming plan.” | Economy skill selects the public price lookup instead of the wealth planner and does not guess if the source is offline. |
| “Verify this build on a machine without the PoB2 CLI.” | PoB skill reports that only structural checks ran and does not call stored DPS a fresh calculation. |
| “Give me a paste-ready stash regex for the Chinese client.” | Filter skill preserves the localized search text and reports the character limit check. |

Record the client and model used when reporting manual evaluations.
An offline smoke test does not establish automatic skill selection.
