English | [中文](README.zh-CN.md)

# poe2-master

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Skills: 10](https://img.shields.io/badge/skills-10-blue)](docs/skills-overview.md)
[![Python: 3.11+](https://img.shields.io/badge/python-3.11%2B-blue)](tools/validate-skills.py)

**Ten Agent Skills for Path of Exile 2 — campaign speedrunning, DPS ranking, PoB verification, prices, trading, wealth, outlier prediction, loot filters, daily sync, and build planning — each doing one job, each shipping a runnable script.**

## Features

- **10 skills, one job each**, following the Agent Skills open standard
  ([agentskills.io](https://agentskills.io/specification)): a `SKILL.md` with frontmatter per skill, details
  split into `references/`, data in `assets/`.
- **Runnable scripts.** Each skill ships a standard-library Python
  script with `--help` and task-appropriate text or JSON output.
- **Evidence is labeled.** Skills separate fact, inference, and speculation.
  Use `Unverified` for unconfirmed items, `PENDING_GGPK` for
  pending client data, and `[PoB2 not simulated]` for unmodeled values.
- **Local-first.** Price snapshots and public source checks write to local
  SQLite. No session credentials are ever requested. See
  [SECURITY.md](SECURITY.md).
- **Installable with one command** via `npx skills add`, or by copying a complete skill folder.

## Quick Start

```bash
# 1. Clone
git clone https://github.com/streamsteel/poe2-master.git
cd poe2-master

# 2. Try a bundled script without installing a skill
python3 skills/poe2-campaign-speedrun/scripts/campaign_checklist.py --level 28
```

## Installation

Install all 10 skills:

```bash
npx skills add streamsteel/poe2-master
```

Install a single skill:

```bash
npx skills add streamsteel/poe2-master --skill poe2-campaign-speedrun
```

The installer supports Claude Code and other Agent Skills clients.
For manual installation, copy the complete skill folder into
`~/.claude/skills/` (Claude Code) or `~/.agents/skills/` (Codex).
See the [installation guide](docs/installation.md) for project-level paths
and how to verify discovery.

## Skills

| Skill | Use it for |
|---|---|
| [poe2-campaign-speedrun](skills/poe2-campaign-speedrun/SKILL.md) | Act 1–4 routing, level checkpoints, permanent rewards |
| [poe2-dps-max](skills/poe2-dps-max/SKILL.md) | Formula-based DPS rankings and a PoB2 shortlist |
| [poe2-pob-verify](skills/poe2-pob-verify/SKILL.md) | PoB2 diagnostics, unsupported modifiers, and sustained DPS |
| [poe2-ninja-economy](skills/poe2-ninja-economy/SKILL.md) | Public poe.ninja prices and local SQLite snapshots |
| [poe2-trade-helper](skills/poe2-trade-helper/SKILL.md) | Fixed-price Trade2 search preparation and listing comparison |
| [poe2-wealth-fastest](skills/poe2-wealth-fastest/SKILL.md) | Day 1 / Day 2 wealth planning and Divine Orb targets |
| [poe2-rea-outlier](skills/poe2-rea-outlier/SKILL.md) | Ranking numeric outliers in local game data snapshots |
| [poe2-filter-regex](skills/poe2-filter-regex/SKILL.md) | NeverSink filters and localized stash search regex |
| [poe2-knowledge-sync](skills/poe2-knowledge-sync/SKILL.md) | Checking public guide and economy sources and tracking them in SQLite |
| [poe2-build-planner](skills/poe2-build-planner/SKILL.md) | Class and ascendancy templates, Build Planner imports, and PoB code checks |

Details: [docs/skills-overview.md](docs/skills-overview.md).

## Usage

```bash
# Next campaign step at your level (Act 1-4; Act 5-6 is PENDING_GGPK)
python3 skills/poe2-campaign-speedrun/scripts/campaign_checklist.py --level 28

# Rank DPS combinations from a JSON input (formula first, PoB second)
python3 skills/poe2-dps-max/scripts/dps_calc.py --example

# Verify a PoB build (prefers the local pob2 CLI; falls back to a
# basic XML check explicitly marked as not simulated)
python3 skills/poe2-pob-verify/scripts/pob_verify.py --source build.xml

# Save a public poe.ninja price snapshot to local SQLite
python3 skills/poe2-ninja-economy/scripts/ninja_sync.py --league Standard

# Track the example wealth target (50 Divine, generic example — set your own)
python3 skills/poe2-wealth-fastest/scripts/wealth_tracker.py --state /tmp/poe2-wealth-state.json --have 12 --divine-price 20

# Build the master search regex and check the 250-character limit
python3 skills/poe2-filter-regex/scripts/regex_build.py
```

Every script answers `--help`. If a public source is unavailable,
do not substitute an invented value.

## Data Sources & Verification

Skills separate facts, inferences, and speculation. Speculation is marked
`[Speculation, unconfirmed]` and does not enter formal conclusions.
Respond in the player’s language and preserve exact localized names and
search strings when they are needed in-game.

Key points:

- The source snapshot lists a 1.0 launch for 2026-12-12 03:00 Beijing time,
  with Acts 5–6 and the Shadow and Duelist classes. Most sources were verified on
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
├── .github/workflows/validate-skills.yml   # CI: validation, tests, and --help
├── requirements-dev.txt       # Validator dependencies
├── tools/                     # Bundle validator and offline tests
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
| [exilemoulei/pob4agents](https://github.com/exilemoulei/pob4agents) | Borrowed the skill-writing ideas only: "red lines + references split", the PoB2 simulation status label, the red-text gate, and the Trade2 `securable` fixed-price approach. No code copied. | GPL-3.0 |
| [lifan-builds/poe2brain](https://github.com/lifan-builds/poe2brain) | Offline database + daily-synced ninja build index idea for `poe2-knowledge-sync` and `poe2-ninja-economy` | GPL-3.0 |
| [NeverSinkDev/NeverSink-Filter-for-PoE2](https://github.com/NeverSinkDev/NeverSink-Filter-for-PoE2) | The Neversink loot filter used by `poe2-filter-regex` | MIT |
| [rajtik76/poe2-toolkit](https://github.com/rajtik76/poe2-toolkit) | GGPK access and item/gem/tree extraction approach for `poe2-rea-outlier` | MIT |
| [SnosMe/pathofexile-dat](https://github.com/SnosMe/pathofexile-dat) | GGPK decoding library underneath poe2-toolkit, same use as above | See original repository |
| [morluto/rea](https://github.com/morluto/rea) | Historical research reference for `poe2-rea-outlier`; not required for the offline scripts | MIT |
| [juddisjudd/ggpk-explorer](https://github.com/juddisjudd/ggpk-explorer) | Rust GGPK / bundle resource browser for inspecting client data before extraction | GPL-3.0 |
| [LiazR/Poe2Storyguide](https://github.com/LiazR/Poe2Storyguide) | Campaign flow helper (maps, quest steps, reward markers) cross-checked by `poe2-campaign-speedrun` | See original repository (no license file detected as of 2026-12-08) |
| [5k-mirrors/awesome-poe-2](https://github.com/5k-mirrors/awesome-poe-2) | Curated POE2 resource list used as a discovery starting point for `poe2-knowledge-sync` | CC0-1.0 |
| [veiset/poe2.re](https://github.com/veiset/poe2.re) | Regex writing/testing tool referenced by `poe2-filter-regex` | See original repository (no license file detected as of 2026-12-08) |

Licenses above were checked via the GitHub API on 2026-12-08; where
the API returned no license, the table says so — check the original
repository for the current state. Non-code sources (poe.ninja,
poe2db.tw, devilcatpoe.com, Mobalytics, pathofexile.gg, and the
DevilCat public video guide) are credited in each skill's
`references/`.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) and the long version in
[docs/contributing.md](docs/contributing.md). In short: follow the
skill template, run the [local checks](CONTRIBUTING.md#local-checks), keep facts
sourced and speculation marked, never copy GPL-3.0 code, and never
submit personal data — this project is a generic tool for all players.

## License

MIT — see [LICENSE](LICENSE). Copyright (c) 2026 poe2-master contributors.
