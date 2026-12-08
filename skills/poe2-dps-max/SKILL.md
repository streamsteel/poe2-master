---
name: poe2-dps-max
description: >-
  Ranks Path of Exile 2 skill and support-gem combinations by estimated DPS
  and prepares a shortlist for PoB2 verification. Use for damage scaling,
  support choices, budget comparisons, or boss and map DPS readiness.
license: MIT
compatibility: The calculator requires Python 3.8+; simulation requires a separate PoB2 setup.
metadata:
  author: poe2-master contributors
  version: "1.0.0"
---

# PoE2 DPS Shortlisting

Screen candidate damage combinations mathematically before simulating at most
ten with Path of Building 2. Keep screening estimates separate from PoB2
results.

## Guardrails

- Separate **Fact** (source values tied to a patch), **Inference** (calculated
  rankings), and **Speculation** (unsupported judgments). Mark missing
  information **Unverified** or `PENDING_GGPK` for 1.0 data not yet checked.
- Never carry 0.5 or 0.5.5 rankings, prices, or allocations into 1.0 without
  fresh evidence. Community boss HP and DPS thresholds are not GGG figures.
- Compare PoB2 `PinnacleSustained` Combined DPS on equivalent settings, not
  raw tooltip DPS. Mark unsupported conditional effects `[PoB2 not simulated]`
  (`[PoB2未模拟]` in Chinese output). Never multiply in a payoff that has
  not been simulated.
- Never request `POESESSID` or other account cookies. Use public links.
  Record suspected bugs without explaining reproduction or exploitation.
  The GPL-3.0 pob4agents project informed the design, but no code was copied.

Respond in the user’s language and retain exact in-game names for the
player’s client locale when needed.

## Workflow

1. Confirm the chosen class and ascendancy, budget, required uniques,
   premium support budget, Lineage gem restrictions, and target stage
   (early maps, T15, or a named pinnacle boss). Do not rank before the
   constraints are known.
2. Build the candidate list. Sort damage multipliers, discard low-value
   supports, account for weapon or gem scaling, and prune setups that
   do not fit the target stage (for example, slow charge-based clearing).
   Keep a reason for each rejection.
3. From this skill directory run `python3 scripts/dps_calc.py --input candidates.json --json`.
   See `--help` for options. Add increased modifiers and multiply separate
   more modifiers. Include critical expectation, speed, hits, accuracy,
   and enemy modifiers. Model damage over time separately.
4. Send at most the top ten to `poe2-pob-verify`. Keep enemy settings,
   buffs, gear, and tree constant where possible. Treat unsimulated
   conditional effects as unresolved rather than changing the rankings
   to force agreement.
5. Compare sustained damage with the target-stage heuristics in the
   formula data. Confirm patch, source, and assumptions before quoting a
   boss kill time or a budget recommendation.

## Examples

```bash
python3 scripts/dps_calc.py --example --json
```

This demonstrates sorting and pruning with synthetic inputs, not a build
recommendation. The Martial Artist reference is a historical same-base
comparison. Its high-end PoB2 readings with Mageblood removed do not
represent a 10 Divine build.

## Output format

Report the constraints, version, shortlist (skill, anchor, and key more
modifiers), pruning reasons, PoB2 verification, and stage comparison.
Distinguish formula estimates, sustained PoB2 DPS, and raw tooltip values.
The script returns `top` (including DPS and component multipliers),
`pruned` (including `prune_reason`), and `note`. Localized demo names
and status messages may be in Chinese.

## References

- [Formula and pruning guide](references/dps-formula-and-pruning.md) for damage ordering, search stages, and threshold caveats.
- [Martial Artist example](references/martial-artist-10d-prescreen.md) for the 0.5.5 comparison and what PoB2 did not simulate.
- [Formula data](assets/dps-formula.json) for structured factors and historical community benchmarks.
