---
name: poe2-rea-outlier
description: Ranks possible Path of Exile 2 balance outliers from authorized local GGPK-derived data. Use when comparing patches, reviewing client preload data, investigating unusually high skill damage or gem tag mismatches, or triaging new uniques for PoB2 verification.
license: MIT
compatibility: Python 3.11+ for bundled scripts. Real patch comparison requires two local data exports. Simulation claims require a compatible PoB2 build.
metadata:
  author: poe2-master contributors
  version: "1.0.0"
---

# POE2 Balance Outlier Triage

Rank possible skill, support gem, and unique item outliers for verification. Client data supports balance analysis, not server-side drop-rate estimates.

## Guardrails

- Use authorized local exports and read-only asset metadata. Do not analyze or explain bug reproduction, item duplication, infinite farming, bypasses, or client/server manipulation. Record suspected bugs as out of scope.
- Source numerical claims from PoB2 or the original data. Use `[PoB2 not simulated]` (`[PoB2未模拟]` in Chinese replies) for unsupported simulations. Do not estimate a replacement.
- Never request, accept, enter, or store `POESESSID`. Borrow ideas only from GPL-3.0 projects such as `pob4agents`. Do not copy their code or substantial text.
- Do not carry 0.5 or 0.5.5 prices, routes, or allocations forward as 1.0 facts. Use `PENDING_GGPK` for missing patch evidence. Do not acquire stock based on a candidate alone.

## Workflow

1. **Compare patch data.** Prefer versioned local exports from poe2-toolkit, pathofexile-dat, or RePoE. Diff skills, uniques, modifiers, support gems, and passive nodes by stable identifiers. Do not download the full GGPK just to run an example.
2. **Screen comparable candidates.** Run the DPS outlier and tag mismatch scripts. Flag DPS more than 30% above its category median as yellow and more than 50% as red. Review supported-tag changes, new, merged, or removed support gems, and unique items that grant skills before other numerical or mechanical outliers.
3. **Score and simulate.** Use the five-dimension [scorecard](assets/rea-scoring.json). A score of at least 7 qualifies for Top 20 consideration after PoB2 confirms an outlier in all three gear tiers (normal gear, league-start gear, and endgame gear). Scores of 5–6 go on the watchlist. Discard scores below 5.
4. **Check launch evidence.** In the first 48 hours, record hourly poe.ninja prices and look for recorded in-game testing. Treat a price increase above 50% as useful only when backed by a gameplay test. Recheck hotfixes and the source patch before acting. Follow up on candidates that pass, drop those that fail, and remove candidates with no evidence after 48 hours from the Top 20.

## Examples

Run from this skill directory. The bundled fixtures are illustrative, not patch or PoB2 evidence.

```bash
python3 scripts/dps_outlier.py --input examples/skills-dps.json
python3 scripts/tag_mismatch.py --input examples/skill-tags.json
```

The DPS fixture should flag `瓦斯之箭` red. The tag fixture should flag one mismatch in three checked pairs. A mismatch is a candidate, not proof the combination works.

For real patch comparison, pass two locally exported snapshots with the same section and identifier schema:

```bash
python3 scripts/ggpk_diff.py --old-file old.json --new-file new.json --old 0.5.5 --new 1.0.0
```

Use `--help` on each script for its options. The optional network-based `--demo` shows output shape only: it compares current RePoE examples to an empty baseline, not two real versions.

## Output format

For each candidate, report the type, name, supporting source and patch, deviation, PoB2 status, launch evidence, score out of 10, and decision (watch, follow up, or discard). Separate:

- **Fact** — cite the original patch note, data row, or observed result.
- **Inference** — show the reasoning from facts and mark any unmeasured upside **Unverified**.
- **Speculation** — mark **Unverified** and keep it out of the decision.

Reply in the user's language. Preserve in-game names, tags, and quoted source text in their original locale.

## References

- [Data sources, screening details, and timing](references/rea-workflow.md)
- [Scoring rubric and report template](references/scoring.md)
- [Historical 1.0 candidates and evidence levels](references/known-suspects.md)
