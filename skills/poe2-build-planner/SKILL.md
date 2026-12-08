---
name: poe2-build-planner
description: >-
  Plans Path of Exile 2 passive trees and gear upgrades, explains how to
  import game Build Planner .build files, and checks Path of Building
  code length. Use for class or ascendancy comparisons, passive point
  allocation, gear milestones, or PoB2 import and export questions.
license: MIT
compatibility: The checklist and export-code validator require Python 3.8+; numerical verification requires PoB2 or game data.
metadata:
  author: poe2-master contributors
  version: "1.0.0"
---

# PoE2 Build Planner

Create a passive-tree and gearing checklist after the player chooses a class,
ascendancy, main skill, and budget. The script produces a placement checklist,
not a playable `.build` file.

## Guardrails

- Separate **Fact** (verified source), **Inference** (derived from evidence),
  and **Speculation** (unsupported and excluded from recommendations).
  Mark unavailable claims **Unverified** and pending game-file data `PENDING_GGPK`.
- Check passive allocations and numerical claims against PoB2 or raw game data.
  Do not invent prices. For unsupported mechanics, mark `[PoB2 not simulated]`
  (`[PoB2未模拟]` in Chinese output) and stop before reporting a numerical result.
- Do not present 0.5 or 0.5.5 references as 1.0 facts. An old `.build` may
  no longer import after passive-tree changes.
- Never request, fill in, or write a `POESESSID` credential. Do not provide
  duplication or infinite-farming exploit instructions. The GPL-3.0
  pob4agents project informed the design, but no code was copied.

Respond in the user’s language and retain exact in-game names for the
player’s client locale when needed.

## Workflow

1. Confirm class, ascendancy, main skill, and budget tier. If the player
   is deciding between ascendancies, offer comparison criteria rather than
   choosing for them.
2. Check the ascendancy status against the versioned list below. Do not give
   unverified allocations for `PENDING_GGPK` entries.
3. From this skill directory, run `python3 scripts/build_template.py --class NAME --ascendancy NAME --skill NAME`.
4. To import an existing `.build`, copy it into the game's BuildPlanner
   folder listed in the checklist. Open the passive tree with P, select the
   build in Build Planner, and follow the blue highlighted path.
5. Check DPS, effective HP, and costs for white gear, league-start gear,
   and endgame gear. Record the gear and skill swap levels, and use
   `poe2-filter-regex` for the matching filter.

## Examples

```bash
python3 scripts/build_template.py --class Shadow --ascendancy Assassin --skill "Ethereal Knives"
python3 scripts/build_template.py --check-pob-code "$(cat pob-code.txt)"
python3 scripts/build_template.py --list-ascendancies
```

The first command produces a placement checklist with `PENDING_GGPK`
ascendancy status, not a verified allocation. The second command needs
a local `pob-code.txt` containing an export supplied by the player.

## Output format

Report the class, ascendancy and its verification status, main skill,
placement folder, and applicable gear and skill milestones. The script
reports `pob_code_length` and `pob_code_paste_allowed` when given a code.
Its checklist messages and localized names may be in Chinese.
For a code over 4,096 characters, share a file or a pobb.in link instead of
pasting it into chat.

## References

- [Ascendancy snapshot](references/ascendancies.md) for versioned class options and open questions.
- [Build formats](references/build-formats.md) for installation paths, import steps, and PoB2 sharing.
- [Build template data](assets/build-template.json) for the structured class list.
