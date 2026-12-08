---
name: poe2-wealth-fastest
description: >-
  Compares Path of Exile 2 league-start currency strategies and tracks Day 1
  and Day 2 progress toward a Divine Orb target. Use for mapping, crafting,
  trading, league-start checklists, or a 50 Divine planning example.
license: MIT
compatibility: The local progress tracker requires Python 3.
metadata:
  author: poe2-master contributors
  version: "1.0.0"
---

# PoE2 League-Start Wealth Planning

Help the player choose one primary strategy and one secondary option.
Track a player-defined in-game Divine target, such as the 50 Divine example,
without promising earnings.

## Guardrails

- Separate **Fact** (official source), **Inference** (an explained
  conclusion, not a guarantee), and **Speculation** (unsupported and
  unsuitable for stockpiling recommendations). Label missing evidence
  **Unverified** or `PENDING_GGPK` if waiting on game data.
- Attribute all yield figures, note whether they are self-reported, and
  plan around conservative values rather than jackpots. Do not reuse
  historical prices, route times, or passive allocations as 1.0 facts.
- Mark effects not represented in PoB2 `[PoB2 not simulated]`
  (`[PoB2未模拟]` in Chinese output). Do not infer returns from them.
- Never request `POESESSID` or any other credential. Report suspected
  exploits without reproduction or execution steps, and use GGG guidance
  for the applicable rules. The GPL-3.0 pob4agents project informed the
  design, but no code was copied.

Respond in the user’s language and retain exact in-game names for the
player’s client locale when needed.

## Workflow

1. Confirm the player's time, experience, starting funds, and Divine target.
   Refer to the source notes before citing progress or historical prices.
2. Compare fast mapping, market pricing, starter crafting, legitimate new
   league mechanics, and racing to maps. Choose one primary approach,
   such as a single Atlas mechanic, and one compatible secondary approach.
3. Open the bundled Day 1 and Day 2 checklist. From this skill directory,
   use `scripts/wealth_tracker.py` via Python to check off steps and update
   the player's Divine total.
4. Refresh prices for the current league via `poe2-ninja-economy` rather
   than stockpiling based on old data. During the first 72 hours, revisit
   campaign time, mechanic results, and hotfixes.
5. Stop when the target is reached or the plan expires. If evidence
   invalidates a strategy, update the checklist rather than promising
   recovery of projected returns.

## Examples

```bash
# List the Day 1 and Day 2 checklist.
python3 scripts/wealth_tracker.py --state ./wealth-state.json --list

# Record 12 Divine toward the example 50 Divine target.
python3 scripts/wealth_tracker.py --state ./wealth-state.json --target 50 --have 12

# Mark the build selection as complete.
python3 scripts/wealth_tracker.py --state ./wealth-state.json --check d1-bd
```

The tracker writes progress to the selected state path. Pass
`--divine-price 20` only to calculate a hypothetical CNY equivalent
from that user-supplied input, not as a current market quote.

## Output format

State the primary and secondary strategies, Day 1 and Day 2 actions,
key assumptions, and evidence gaps. The tracker reports `target_divine`,
`have_divine`, `remaining_divine`, `progress_pct`, and
`checklist_done`. Without `--divine-price` it does not calculate a
CNY equivalent. Checklist task strings and status messages may be in
Chinese. Exit status 1 indicates invalid input and 2 indicates a state
file read or write failure (or invalid command-line syntax).

## References

- [Wealth example and source notes](references/wealth-50d-sources.md) for the historical 50 Divine scenario, source caveats, and launch checks.
- [Strategy and checklist data](assets/wealth-50d-checklist.json) for Day 1 and Day 2 steps.
