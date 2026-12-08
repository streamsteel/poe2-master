# Data Sources & Verification Policy

## The three layers

Every claim in this project belongs to one of three layers, and skills
must keep them apart:

- **Fact** — copied from a named source: the 1.0 patch notes,
  a `.dat` table extracted from the client, a poe.ninja API response,
  or a public guide. Facts carry a source link and a verification date.
- **Inference** — a logical chain starting from facts, for
  example "this skill's damage growth curve is steeper than its peers,
  so it is a candidate for endgame". Inferences state their assumptions.
- **Speculation** — not yet confirmed. Always marked
  `[Speculation, unconfirmed]` with the basis, the uncertainty, and how to verify
  it after launch. Speculation never enters a formal conclusion and
  never justifies stockpiling in-game currency or items.

Anything not yet verified is marked **Unverified**. Anything that needs
1.0 client data (pre-download from 2026-12-11) is marked
**PENDING_GGPK**. Use `[PoB2 not simulated]` for any DPS or EHP
not computed by the PoB2 engine. Localize these labels when replying
to players, without changing script or client data.

## Version rules

- The source snapshot lists the 1.0 launch for 2026-12-12 03:00 CST (Beijing), with Acts
  5–6 and the Shadow and Duelist classes. Most source material in this
  project was verified on 2026-12-08 against 0.5.5 data.
- **0.5 / 0.5.5 prices, routes, builds, and DPS rankings are not 1.0
  facts.** They are kept only as a 0.5.5 baseline for comparison, and
  every such number is labelled with its version.
- Act 5–6 areas, levels, quests, and bosses: PENDING_GGPK. Do not
  invent them; re-extract `WorldAreas` after the 1.0 pre-download and
  diff against 0.5.5.10.
- The 1.0 league name `Conquerors of Wraeclast` is pending launch
  verification; at runtime, take the first league returned by
  `GET /poe2/api/economy/leagues`.
- The example wealth target (50 Divine in the first 2 days, about
  1000 yuan at the launch-day Divine price of 16.9–27 yuan) is a
  **generic example target**, not a promise. The Divine price table is
  assembled from press reports (see
  [wealth scenario sources](../skills/poe2-wealth-fastest/references/wealth-50d-sources.md)); the
  original Qiandao price table for day 1 of 0.1 was not found (its
  trend page returns 404). Players should set their own target.
- Wealth figures from community sources are self-reported single
  measurements and often contradict each other. Always plan on the low
  end, never on the peak value.

## Sources used

- poe.ninja economy API — https://poe.ninja/docs/api (public economy
  endpoints only; builds/profiles are internal and not used)
- poe2db.tw / poedb — https://poe2db.tw/us (database, final check)
- GGG / Tencent 1.0.0 patch notes via poe2db.tw/Version_1.0.0
  (English official forum post link not found as of 2026-12-08)
- devilcatpoe.com — https://devilcatpoe.com/ (fan-run Chinese guide
  site; mostly 0.5/0.5.5, re-check after 1.0)
- DevilCat public video guide (YouTube `tHKRtXxqSKI`,
  2026-12-06) — public source for the speedrun route and level
  checkpoints; its Druid build does not transfer to other classes
- Mobalytics campaign guides, pathofexile.gg campaign walkthrough
- RePoE / PoB2 client data extracted from the official CDN
  (`patch-poe2.poecdn.com`, 0.5.5.10)

## Generic tool, no personal data

This project is a generic tool for all players. It contains no
personal data, no account information, and no personal preferences.
Contributions must not submit personal data either; see
[CONTRIBUTING.md](../CONTRIBUTING.md) and [SECURITY.md](../SECURITY.md).
