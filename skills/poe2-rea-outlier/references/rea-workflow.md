# Balance outlier screening from client data

This workflow was documented on 2026-12-08. It explains how to screen candidates from authorized local data. It does not verify any specific 1.0 candidate or client behavior.

## What client metadata can support

| Available in local exports | Requires other evidence |
|---|---|
| Skill damage, added damage effectiveness, attack speed, critical strike chance, projectile count, area, cooldown, and mana cost | Actual Divine Orb and unique item drop rates |
| Support gem multipliers, tags, and declared restrictions | Live drop weights, economic adjustments, and hotfixes |
| Unique modifiers, base types, level requirements, and `DropLevel` | Server-side boss guarantees and time-limited drops |
| Modifier pools, `spawnWeights`, levels, and tags | Player behavior and live poe.ninja prices |
| Passive values, ascendancies, and keystones | Actual behavior not represented in exported data |

A design parameter in a local client export is not a measured server probability.

## Local inputs and tools

- Export only the read-only data tables needed for the comparison. Use [poe2-toolkit](https://github.com/rajtik76/poe2-toolkit) or its `SnosMe/pathofexile-dat` dependency where applicable. [ggpk-explorer](https://github.com/juddisjudd/ggpk-explorer) is an optional read-only browser for GGPK and POE2 Bundle assets; do not copy its GPL-3.0 code.
- Keep two versioned exports with the same schema. The diff script expects a JSON object keyed by section, where each section is an object keyed by a stable ID (for example, `{"skills":{"skill_1":{"dps":100}}}`).
- [RePoE](https://github.com/repoe-fork/repoe) provides examples; the optional `--demo` is a current export versus an empty baseline, not real patch evidence.
- Use [PathOfBuilding-PoE2](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2) for simulation. Confirm its patch version first.

## Review checklist

1. Compare skill IDs, unique names, modifier IDs, support gem IDs, and passive node IDs. Track additions, removals, and value changes separately.
2. Screen comparable skills. The script flags more than 30% above the median yellow and more than 50% red. Also review unusual level scaling, added damage effectiveness above 200% on skills without low attack speed, and area or projectile counts more than twice those of comparable skills.
3. Review support multipliers, declared tag compatibility, and new Lineage, merged, and removed support gems. A suspected mismatch is a data signal, not proof of usable behavior.
4. Prioritize uniques that grant skills, then numerically unusual uniques and notable interactions between normal game mechanics.
5. Review tier-1 rolls, new modifier pools, and crafting rule changes in the actual patch source. The historical examples include one randomly transferred modifier, a requirement for at least four eligible modifiers before fracturing, a modifier explicitly excluded from fracturing, and new reforging options. Verify the item or currency names against the player's locale before presenting them.
6. Check intended damage conversion, gain-as-extra modifiers, minion scaling, auras, and reservation. Keep the review to documented mechanics and read-only metadata.
7. Treat `DropLevel`, `spawnWeights`, monster metadata, and vendor recipes as indirect evidence only. Do not compute actual server drop rates from them.
8. Simulate normal, league-start, and endgame gear in PoB2. A candidate must be an outlier in all three tiers to enter the Top 20. Unsupported modifiers stay `[PoB2 not simulated]` (`[PoB2未模拟]` for Chinese reports).
9. For the first 48 hours, check poe.ninja hourly and seek recorded gameplay tests. Prioritize early community tests in the first 12 hours, then check creator tests and hotfix announcements daily. Treat information from older builds as stale if a hotfix changes the mechanic.
10. Follow up only when price and gameplay evidence agree, discard failed candidates, and move unverified candidates out of the Top 20 after 48 hours.

## Historical launch plan

The original 2026-12-08 notes recorded these planned times for 1.0. They are not current schedule guarantees or observed launch results.

| Recorded time | Planned event |
|---|---|
| 2026-12-10 23:00 PST / 2026-12-11 15:00 Beijing time | Server shutdown ahead of a 12-hour preload |
| 2026-12-11 11:00 PST / 2026-12-12 03:00 Beijing time | 1.0 launch with six acts, Shadow, Duelist, and the Conquerors league |
| First 12 hours after launch | Highest-priority window for price movement and creator tests |
| 12–48 hours after launch | Recheck candidates as published drop tables and build rankings become available |
| After 48 hours | Re-run the local comparison when a hotfix is available |
