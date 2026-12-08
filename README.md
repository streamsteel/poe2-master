English | [中文](README.zh-CN.md)

# poe2-master

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Skills: 10](https://img.shields.io/badge/skills-10-blue)](docs/skills-overview.md)
[![Python: 3.11+](https://img.shields.io/badge/python-3.11%2B-blue)](tools/validate-skills.py)
[![Node: 18+](https://img.shields.io/badge/node-18%2B-green)](docs/installation.md)

**Ten Agent Skills for Path of Exile 2 — campaign speedrunning, DPS ranking, PoB verification, prices, trading, wealth, outlier prediction, loot filters, daily sync, and build planning — each doing one job, each shipping a runnable script.**

> Status: not yet published to GitHub. This repository is ready to push.
> Every command below uses `<owner>` as a placeholder for your GitHub
> username — replace it after you create the repository. Do not treat
> `<owner>/poe2-master` as an existing repository.

## Features

- **10 skills, one job each**, following the Agent Skills open standard
  (agentskills.io): a `SKILL.md` with frontmatter per skill, details
  split into `references/`, data in `assets/`.
- **Scripts, not just prose.** Every job with more than three fixed
  steps ships a runnable Python script (standard library + optional
  `requests`) with `--help` and structured JSON output.
- **No hallucinated numbers.** Facts, inferences, and speculation are
  kept apart; unverified items are marked 未核实; 1.0-pending items are
  marked `PENDING_GGPK`; numbers PoB2 cannot model are marked
  `[PoB2未模拟]`.
- **Local-first.** Price and guide syncs write to local sqlite, never
  to the cloud. No session credentials are ever requested — see
  [SECURITY.md](SECURITY.md).
- **Installable with one command** via `npx skills add` once pushed to
  GitHub, or by copying a folder manually.

## Quick Start

```bash
# 1. Clone (after pushing to GitHub)
git clone https://github.com/<owner>/poe2-master.git
cd poe2-master

# 2. Check the skills
python3 tools/validate-skills.py

# 3. Try a script
python3 skills/poe2-campaign-speedrun/scripts/campaign_checklist.py --level 28
```

## Installation

Install all 10 skills (replace `<owner>` with your GitHub username):

```bash
npx skills add <owner>/poe2-master
```

Install a single skill:

```bash
npx skills add <owner>/poe2-master --skill poe2-campaign-speedrun
```

The Skills CLI auto-detects your installed harnesses and installs to
the right directory for each:

| Harness | Install path |
|---|---|
| Claude Code | `~/.claude/skills/<skill-name>/` |
| Codex | `~/.codex/skills/<skill-name>/` |
| Generic / cross-client | `.agents/skills/<skill-name>/` |

Restart your harness after installing. Manual install works too:
copy `skills/<skill-name>/` into one of the paths above. Full
instructions: [docs/installation.md](docs/installation.md).

## Skills

| Skill | One job | Trigger keywords |
|---|---|---|
| poe2-campaign-speedrun | Act 1–4 speedrun route, level checkpoints 14 / 28 / 29 / 35 / 49, permanent rewards | 速通、剧情路线、Act、等级检查点、永久奖励 |
| poe2-dps-max | Rank highest-DPS combinations by formula first, PoB second; top 10 only | 最高 DPS、伤害公式、辅助宝石、more、前 10 |
| poe2-pob-verify | Verify a build with local pob2: load / diagnose / summary, red-text gate | PoB、验算、pob2、红字、去水、面板 |
| poe2-ninja-economy | Prices from the poe.ninja public economy API into local sqlite | ninja、价格、市价、神聖石、经济 API |
| poe2-trade-helper | Buy / price-check with Trade2 securable fixed-price offers | 买装备、查价、比价、Trade2、一口价 |
| poe2-wealth-fastest | Fastest-wealth plan: 5 methods, Day 1 / Day 2 checklist, example 50 Divine target | 赚钱、最快财富、50D、Day1、Day2、刷图、差价、做装 |
| poe2-rea-outlier | Predict overpowered skills/items from GGPK diffs, Top 20 list | REA、逆向、datamine、超模、离群值、Top 20 |
| poe2-filter-regex | Neversink loot filter + warehouse search regex (250-char limit) | 过滤器、Neversink、正则、regex、扫货 |
| poe2-knowledge-sync | Daily sync of public guides and prices into local sqlite | 同步、知识库、devilcatpoe、主播、每日更新 |
| poe2-build-planner | Class/ascendancy templates, .build placement, PoB code checks | 配装、升华、天赋树、.build、PoB 码、毕业 |

Details: [docs/skills-overview.md](docs/skills-overview.md).

## Usage

```bash
# Next campaign step at your level (Act 1-4; Act 5-6 is PENDING_GGPK)
python3 skills/poe2-campaign-speedrun/scripts/campaign_checklist.py --level 28

# Rank DPS combinations from a JSON input (formula first, PoB second)
python3 skills/poe2-dps-max/scripts/dps_calc.py --example

# Verify a PoB build (prefers the local pob2 CLI; falls back to a
# basic XML check labelled [PoB2未模拟])
python3 skills/poe2-pob-verify/scripts/pob_verify.py --file build.xml

# Sync ninja economy prices into local sqlite (5-min cache, hourly sync)
python3 skills/poe2-ninja-economy/scripts/ninja_sync.py --league Standard

# Track the example wealth target (50 Divine, generic example — set your own)
python3 skills/poe2-wealth-fastest/scripts/wealth_tracker.py --have 12 --divine-price 20

# Build the master search regex and check the 250-character limit
python3 skills/poe2-filter-regex/scripts/regex_build.py
```

Every script answers `--help` and prints structured JSON. Scripts fail
loudly instead of inventing numbers when a source is unreachable.

## Data Sources & Verification

This project keeps three layers apart — 事实 (fact), 推演 (inference),
推测 (speculation, always marked `[推测，未证实]`) — and marks
anything unverified as 未核实. 1.0-pending items are marked
`PENDING_GGPK`.

Key points:

- 1.0 launched 2026-12-12 03:00 CST with Acts 5–6 and the Shadow
  (暗影) and Duelist (決鬥者) classes. Most sources were verified on
  2026-12-08 against 0.5.5 data.
- **0.5 / 0.5.5 prices, routes, builds, and DPS rankings are not 1.0
  facts.** Act 5–6 content is PENDING_GGPK until the 1.0 client data
  is re-extracted.
- The 50 Divine example target uses a launch-day Divine price of
  16.9–27 yuan assembled from press reports; it is a generic example,
  not a promise.
- Wealth figures from community sources are self-reported and often
  contradict each other; plan on the low end, never on the peak.

Full policy: [docs/verification.md](docs/verification.md).

## Project Structure

```
poe2-master/
├── README.md                  # This file (English)
├── README.zh-CN.md            # Chinese version, same content
├── LICENSE                    # MIT
├── CONTRIBUTING.md            # Short contributor guide
├── CODE_OF_CONDUCT.md
├── SECURITY.md
├── .gitignore
├── .github/workflows/validate-skills.yml   # CI: validate + --help checks
├── tools/
│   └── validate-skills.py     # Frontmatter / red-line validator
├── docs/
│   ├── installation.md
│   ├── verification.md
│   ├── contributing.md
│   └── skills-overview.md
└── skills/                    # 10 skills, one folder each
    ├── poe2-campaign-speedrun/
    ├── poe2-dps-max/
    ├── poe2-pob-verify/
    ├── poe2-ninja-economy/
    ├── poe2-trade-helper/
    ├── poe2-wealth-fastest/
    ├── poe2-rea-outlier/
    ├── poe2-filter-regex/
    ├── poe2-knowledge-sync/
    └── poe2-build-planner/
        ├── SKILL.md
        ├── scripts/
        ├── references/
        └── assets/
```

## Acknowledgments

This project stands on the work of others. Every repository below was
actually referenced or used while building these skills — ideas,
structures, data formats, or tools — and is credited here and in the
relevant skill's `references/`. Nothing here copies their code.

| Project | What we used it for | License |
|---|---|---|
| [PathOfBuildingCommunity/PathOfBuilding-PoE2](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2) | PoB2 engine, the factual standard for build calculation; `poe2-pob-verify` calls the local pob2 CLI | See original repository |
| [exilemoulei/pob4agents](https://github.com/exilemoulei/pob4agents) | Borrowed the skill-writing ideas only: "red lines + references split", the `[PoB2未模拟]` label, the red-text gate, and the Trade2 `securable` fixed-price approach. No code copied. | GPL-3.0 |
| [lifan-builds/poe2brain](https://github.com/lifan-builds/poe2brain) | Offline database + daily-synced ninja build index idea for `poe2-knowledge-sync` and `poe2-ninja-economy` | GPL-3.0 |
| [NeverSinkDev/NeverSink-Filter-for-PoE2](https://github.com/NeverSinkDev/NeverSink-Filter-for-PoE2) | The Neversink loot filter used by `poe2-filter-regex` | MIT |
| [rajtik76/poe2-toolkit](https://github.com/rajtik76/poe2-toolkit) | GGPK access and item/gem/tree extraction approach for `poe2-rea-outlier` | MIT |
| [SnosMe/pathofexile-dat](https://github.com/SnosMe/pathofexile-dat) | GGPK decoding library underneath poe2-toolkit, same use as above | See original repository |
| [morluto/rea](https://github.com/morluto/rea) | Second-stage reverse-engineering approach (decompiling the client binary to check formulas) for `poe2-rea-outlier` | MIT |
| [juddisjudd/ggpk-explorer](https://github.com/juddisjudd/ggpk-explorer) | Rust GGPK / bundle resource browser for inspecting client data before extraction | GPL-3.0 |
| [LiazR/Poe2Storyguide](https://github.com/LiazR/Poe2Storyguide) | Campaign flow helper (maps, quest steps, reward markers) cross-checked by `poe2-campaign-speedrun` | See original repository (no license file detected as of 2026-12-08) |
| [5k-mirrors/awesome-poe-2](https://github.com/5k-mirrors/awesome-poe-2) | Curated POE2 resource list used as a discovery starting point for `poe2-knowledge-sync` | CC0-1.0 |
| [veiset/poe2.re](https://github.com/veiset/poe2.re) | Regex writing/testing tool referenced by `poe2-filter-regex` | See original repository (no license file detected as of 2026-12-08) |

Licenses above were checked via the GitHub API on 2026-12-08; where
the API returned no license, the table says so — check the original
repository for the current state. Non-code sources (poe.ninja,
poe2db.tw, devilcatpoe.com, Mobalytics, pathofexile.gg, and the
DevilCat / 小吉 public video guide) are credited in each skill's
`references/`.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) and the long version in
[docs/contributing.md](docs/contributing.md). In short: follow the
skill template, run `python3 tools/validate-skills.py`, keep facts
sourced and speculation marked, never copy GPL-3.0 code, and never
submit personal data — this project is a generic tool for all players.

## License

MIT — see [LICENSE](LICENSE). Copyright (c) 2026 poe2-master contributors.
