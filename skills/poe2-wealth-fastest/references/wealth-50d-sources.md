# The 50 Divine example: sources and assumptions

This snapshot was compiled on 2026-12-08, before the stated 1.0 launch.
The example illustrates in-game currency planning. The historical CNY
comparison is not an official price, a forecast, or a recommendation to
sell currency for real money.

## Evidence labels

- **Fact** uses official GGG or Tencent release material or first-hand
  ExileCon reporting. Quote values from the source without extending them.
- **Inference** follows from the stated facts but does not promise outcomes.
  Label price, drop-rate, or yield estimates **Unverified** unless directly sourced.
- **Speculation** names the supporting evidence, uncertainty, and a
  verification plan. Do not use suspected mechanics or exploits to
  recommend stockpiling.

## 1.0 launch snapshot

The launch announcement cited 2026-12-12 03:00 Beijing time
(2026-12-11 11:00 PST), Acts 5–6, Shadow and Duelist, and a new league.
It described a linear six-act campaign replacing the 0.5 Interludes.
Early Access leagues Forbidden Rites and Runes of Aldur were due
to end on December 7 PST. Verify new details against the applicable
release materials rather than using this snapshot as current status.

## The example target

- Earn 50 Divine within the first two days as an example. The target is
  not a promised return and the player can set a different one.
- The archived CNY comparison used historical reports. The Qiandao
  page returned 404 and the original 0.1 first-day table was not found.
  The 2026-09-28 SMZDM article cited about 27 CNY during the start of the
  previous September trial, later falling to around 10 CNY, and 16.9 CNY
  early in the flashback league. A 17173 report on 2025-09-17 cited
  20 CNY about a week into the Chinese release. These are different
  markets or periods, not a single first-day price series.
- At 16.9–27 CNY, 1,000 CNY is roughly 37–59 Divine. The example rounded
  to 50. It is especially sensitive to the drop in quoted values after
  launch. The tracker converts only from the supplied price.

## Interpreting source yields

Self-reports or a single run are not planning baselines. Altar reports
ranged from 2–4 Divine over 3–4 hours to 40–50+ per hour. In the
late-0.5.5 flashback snapshot, a Divine reportedly fell to 1.4 CNY in
48 hours, making counts across periods misleading. A 100 Divine count
at that rate corresponds to only 140 CNY. Zizaran also warned that
Divines per Hour is easy to inflate. Use conservative values and flag
the patch, source, and uncertainty.

## Strategy comparison

| Approach | Plan | 1.0 validation needed |
|---|---|---|
| Early mapping | Clear the story, reach T15, and specialize in one of Ritual, Expedition, or Abyss | Atlas tree was reported rebuilt to 70 nodes; do not copy 0.5 allocations |
| Market pricing | Compare currency and tablet prices and keep the budget small | Refresh new-league prices; old targets do not transfer |
| Starter crafting | Make transitional gear from affordable bases, essences, desecrated modifiers or omens | Verify which mod systems stayed; costs and demand can change |
| New mechanics | Compare legitimate new reward streams and market gaps | Pre-launch temple claims of 150–300 Divine/hour were speculative, not measured; do not provide exploit steps |
| Route mastery | Enter maps and offer Day 1 gear sooner | Re-time the six-act route and use 0.5 runs only as practice references |

## First 72 hours

- Read the current league from `GET /poe2/api/economy/leagues` rather than
  hardcoding a historical league. The prior plan polled hourly into local SQLite.
- Re-time the six-act story, Day 1 tier, and hours to T15. Compare actual
  Ritual, Expedition, Abyss, Commander, and temple returns and check whether
  desecrated modifiers remain available.
- Watch GGG hotfixes and remove invalidated ideas promptly.
- The prior source sweep did not cover Douyin systematically, verify
  Bilibili follower counts, or find an English 1.0.0 patch-notes text by
  2026-12-08. That snapshot used the Tencent Chinese patch notes.

## Related material

- [Day 1 and Day 2 checklist](../assets/wealth-50d-checklist.json)
- DevilCat's public speedrun and the unofficial fan reference
  [devilcatpoe.com](https://devilcatpoe.com/) supplied route and market context.
