---
name: poe2-campaign-speedrun
description: >-
  Finds the next Path of Exile 2 campaign zone, level checkpoint, Ascendancy
  trial, and permanent rewards from the Acts 1–4 route. Use for league-start
  speedruns, missed quest rewards, or players stuck on campaign progression.
license: MIT
compatibility: The local checklist script requires Python 3.8+.
metadata:
  author: poe2-master contributors
  version: "1.0.0"
---

# PoE2 Campaign Speedrun

Give the next zone, action, and reward for the player's current level and
act. The bundled route is a 0.5.5 snapshot, not a verified 1.0 route.

## Guardrails

- Separate **Fact** (verified source), **Inference** (derived from facts),
  and **Speculation** (unconfirmed and not a route recommendation). Mark
  missing zone, level, reward, or boss details **Unverified**.
- Act 5–6 details are `PENDING_GGPK`. Do not reuse the 0.5 Interludes
  for the Acts 5–6 route or present older patch values as 1.0 facts.
- Mark unsimulated PoB2 estimates `[PoB2 not simulated]`
  (`[PoB2未模拟]` in Chinese output). Do not present tooltip DPS as a boss
  fight measurement.
- Never request `POESESSID` or other account cookies. Use public links.
  Report suspected bugs without reproduction or exploitation instructions.
  The GPL-3.0 pob4agents project informed the design, but no code was copied.

Respond in the user’s language and retain exact in-game names for the
player’s client locale when needed.

## Workflow

1. Ask for the character level, current act, and current zone or blocker.
2. From this skill directory, run `python3 scripts/campaign_checklist.py --level N --json`.
   Check the first results against the actual act and zone. The script
   uses level only, so the first match is not always the player's next quest.
3. Classify actions as ★ required (main story or permanent reward), △ on
   the way (short detour), or ✕ skippable (no permanent reward). Flag any
   missed permanent reward. The Act 1 lute can wait during a speedrun but
   should be claimed eventually.
4. Check the snapshot's route milestones (levels 14, 28, 29, 35, and 49).
   If underleveled for the next objective, suggest where to catch up.
   The level 49 milestone is for the old Interludes, not an Acts 5–6 claim.
5. Mention the old −10% elemental resistance penalty per act when relevant.
   The cumulative 1.0 penalty remains **Unverified** in this snapshot.

## Examples

```bash
python3 scripts/campaign_checklist.py --level 27 --limit 5 --json
python3 scripts/campaign_checklist.py --list-checkpoints --json
```

- At level 27 near the end of Act 2, check Deshar and the level 28
  milestone. Check that the player collected the +2 weapon set passive
  points and a Djinn Barya for the Trial of the Sekhemas.
- For an Act 5 route request, report `PENDING_GGPK`. Do not invent a
  map, boss order, or level recommendation.

## Output format

List the current level, next zone and recommended level, action, reward,
next checkpoint, and any missed permanent rewards. For a full act, use the
route reference. The script reports `level`, `next_zones`,
`next_checkpoints`, `pending_acts`, and `note`; zone records include
`act`, `level`, `name`, `name_zh`, `verdict`, `action`, and `reward`.
Summarize localized action and reward strings in the user's language.

## References

- [Acts 1–4 route](references/campaign-route-act1-4.md) for zone tables, detours, and reward verification.
- [Campaign route data](assets/campaign-route.json) for script inputs and structured checkpoints.
