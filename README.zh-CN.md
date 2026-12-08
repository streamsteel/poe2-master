[English](README.md) | 中文

# poe2-master

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Skills: 10](https://img.shields.io/badge/skills-10-blue)](docs/skills-overview.md)
[![Python: 3.11+](https://img.shields.io/badge/python-3.11%2B-blue)](tools/validate-skills.py)
[![Node: 18+](https://img.shields.io/badge/node-18%2B-green)](docs/installation.md)

**Path of Exile 2 的 10 个 Agent Skills——剧情速通、DPS 排名、PoB 验算、价格、交易、财富、超模预判、过滤器、每日同步、配装规划——每个 skill 只做一件事，每个都带一个可跑脚本。**

> 状态：尚未发布到 GitHub，本仓库已可推送。以下命令中的 `<owner>` 是占位符，代表你的 GitHub 用户名，建好仓库后替换。不要把 `<owner>/poe2-master` 当作已存在的仓库。

## 功能特点

- **10 个 skill，各做一件事**，遵循 Agent Skills 开放标准（agentskills.io）：每个 skill 一个带 frontmatter 的 `SKILL.md`，细节拆到 `references/`，数据放 `assets/`。
- **有脚本，不只有文字。** 超过 3 个固定步骤的工作都带可跑的 Python 脚本（标准库 + 可选 `requests`），支持 `--help`，输出结构化 JSON。
- **不编数字。** 事实、推演、推测三分开；未核实标 未核实；1.0 待验证标 `PENDING_GGPK`；PoB2 算不出的数标 `[PoB2未模拟]`。
- **本地优先。** 价格与攻略同步写本地 sqlite，不放云端。绝不索要任何账号凭证，见 [SECURITY.md](SECURITY.md)。
- **一键安装。** 推送到 GitHub 后可用 `npx skills add` 安装，也可以手动复制文件夹。

## 快速开始

```bash
# 1. 克隆（推送到 GitHub 后）
git clone https://github.com/<owner>/poe2-master.git
cd poe2-master

# 2. 检查 skills
python3 tools/validate-skills.py

# 3. 试跑一个脚本
python3 skills/poe2-campaign-speedrun/scripts/campaign_checklist.py --level 28
```

## 安装

安装全部 10 个 skill（把 `<owner>` 换成你的 GitHub 用户名）：

```bash
npx skills add <owner>/poe2-master
```

只装一个 skill：

```bash
npx skills add <owner>/poe2-master --skill poe2-campaign-speedrun
```

Skills CLI 会自动识别本机已装的 harness，装到对应目录：

| Harness | 安装路径 |
|---|---|
| Claude Code | `~/.claude/skills/<skill-name>/` |
| Codex | `~/.codex/skills/<skill-name>/` |
| 通用 / 跨客户端 | `.agents/skills/<skill-name>/` |

装完重启 harness。手动安装也可以：把 `skills/<skill-name>/` 复制到上面任一路径。完整说明见 [docs/installation.md](docs/installation.md)。

## Skills

| Skill | 只做一件事 | 触发关键词 |
|---|---|---|
| poe2-campaign-speedrun | Act 1–4 速通路线，等级检查点 14 / 28 / 29 / 35 / 49，永久奖励 | 速通、剧情路线、Act、等级检查点、永久奖励 |
| poe2-dps-max | 先用公式筛最高 DPS 组合，再用 PoB 验证前 10 种 | 最高 DPS、伤害公式、辅助宝石、more、前 10 |
| poe2-pob-verify | 用本地 pob2 验算 build：load / diagnose / summary，红字闸门 | PoB、验算、pob2、红字、去水、面板 |
| poe2-ninja-economy | 调 poe.ninja 官方经济 API 查价，同步到本地 sqlite | ninja、价格、市价、神聖石、经济 API |
| poe2-trade-helper | 用 Trade2 securable 一口价买装备、查价、比价 | 买装备、查价、比价、Trade2、一口价 |
| poe2-wealth-fastest | 最快财富规划：5 种方式、Day1 / Day2 清单、50 Divine 示例目标 | 赚钱、最快财富、50D、Day1、Day2、刷图、差价、做装 |
| poe2-rea-outlier | 从 GGPK diff 预判超模技能/装备，排出 Top 20 可疑清单 | REA、逆向、datamine、超模、离群值、Top 20 |
| poe2-filter-regex | Neversink 过滤器 + 仓库搜索正则（250 字符上限） | 过滤器、Neversink、正则、regex、扫货 |
| poe2-knowledge-sync | 每日同步公开攻略与价格到本地 sqlite | 同步、知识库、devilcatpoe、主播、每日更新 |
| poe2-build-planner | 职业/升华模板、.build 文件放置、PoB 码校验 | 配装、升华、天赋树、.build、PoB 码、毕业 |

详情见 [docs/skills-overview.md](docs/skills-overview.md)。

## 用法示例

```bash
# 按当前等级给下一步剧情（Act 1–4；Act 5–6 为 PENDING_GGPK）
python3 skills/poe2-campaign-speedrun/scripts/campaign_checklist.py --level 28

# 从 JSON 输入算 DPS 组合并排序（先公式，后 PoB）
python3 skills/poe2-dps-max/scripts/dps_calc.py --example

# 验算一个 PoB build（优先调本地 pob2 CLI；没有时做基础 XML 检查并标 [PoB2未模拟]）
python3 skills/poe2-pob-verify/scripts/pob_verify.py --file build.xml

# 同步 ninja 经济价格到本地 sqlite（缓存 5 分钟，每小时同步一次）
python3 skills/poe2-ninja-economy/scripts/ninja_sync.py --league Standard

# 追踪财富示例目标（50 Divine 为通用示例，玩家可自行改目标）
python3 skills/poe2-wealth-fastest/scripts/wealth_tracker.py --have 12 --divine-price 20

# 拼出总搜索正则并校验 250 字符上限
python3 skills/poe2-filter-regex/scripts/regex_build.py
```

每个脚本都支持 `--help` 并输出结构化 JSON。数据源不可达时脚本会明确报错，不编数字。

## 数据来源与核实口径

本项目把三层分开——事实、推演、推测（推测一律标 `[推测，未证实]`），未核实的标 未核实，1.0 待验证的标 `PENDING_GGPK`。

要点：

- 1.0 于 2026-12-12 03:00（北京时间）上线，新增 Act 5–6 与暗影（Shadow）、決鬥者（Duelist）职业。多数来源在 2026-12-08 按 0.5.5 数据核实。
- **0.5 / 0.5.5 的价格、路线、配装、DPS 排名不是 1.0 事实。** Act 5–6 内容为 PENDING_GGPK，等 1.0 客户端数据重抽后再补。
- 50 Divine 示例目标按开服首日 D 价 16.9–27 元估算，约 1000 元，是通用示例，不是承诺。
- 社区财富数字多为自述单次实测，互相矛盾很常见；做计划按低值，不按峰值。

完整口径见 [docs/verification.md](docs/verification.md)。

## 目录结构

```
poe2-master/
├── README.md                  # 本文件（英文版）
├── README.zh-CN.md            # 中文版，内容与英文版一致
├── LICENSE                    # MIT
├── CONTRIBUTING.md            # 贡献指南（简版）
├── CODE_OF_CONDUCT.md
├── SECURITY.md
├── .gitignore
├── .github/workflows/validate-skills.yml   # CI：validate + --help 抽查
├── tools/
│   └── validate-skills.py     # frontmatter / 红线校验器
├── docs/
│   ├── installation.md
│   ├── verification.md
│   ├── contributing.md
│   └── skills-overview.md
└── skills/                    # 10 个 skill，各一个文件夹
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

## 鸣谢 / Acknowledgments

本项目建立在他人工作的基础上。下面每个仓库在构建这些 skills 时确实被参考或使用过——思路、结构、数据格式或工具——并在这里以及相关 skill 的 `references/` 里注明来源。本项目没有复制它们的代码。

| 项目 | 我们用了它什么 | License |
|---|---|---|
| [PathOfBuildingCommunity/PathOfBuilding-PoE2](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2) | PoB2 引擎，配装计算的事实标准；`poe2-pob-verify` 调用本地 pob2 CLI | 见原仓库 |
| [exilemoulei/pob4agents](https://github.com/exilemoulei/pob4agents) | 只借鉴 skill 写法思路：“红线 + references 分流”、`[PoB2未模拟]` 标签、红字闸门、Trade2 `securable` 一口价做法。没有复制代码。 | GPL-3.0 |
| [lifan-builds/poe2brain](https://github.com/lifan-builds/poe2brain) | 离线数据库 + 每日同步 ninja build index 的思路，用于 `poe2-knowledge-sync` 与 `poe2-ninja-economy` | GPL-3.0 |
| [NeverSinkDev/NeverSink-Filter-for-PoE2](https://github.com/NeverSinkDev/NeverSink-Filter-for-PoE2) | `poe2-filter-regex` 使用的 Neversink 过滤器 | MIT |
| [rajtik76/poe2-toolkit](https://github.com/rajtik76/poe2-toolkit) | GGPK 访问与物品/宝石/天赋提取思路，用于 `poe2-rea-outlier` | MIT |
| [SnosMe/pathofexile-dat](https://github.com/SnosMe/pathofexile-dat) | poe2-toolkit 底层的 GGPK 解码库，同上 | 见原仓库 |
| [morluto/rea](https://github.com/morluto/rea) | 第二阶段反编译思路（反编译客户端二进制核对公式），用于 `poe2-rea-outlier` | MIT |
| [juddisjudd/ggpk-explorer](https://github.com/juddisjudd/ggpk-explorer) | Rust 写的 GGPK / Bundle 资源浏览器，解包前浏览客户端数据 | GPL-3.0 |
| [LiazR/Poe2Storyguide](https://github.com/LiazR/Poe2Storyguide) | 剧情流程辅助工具（章节地图、任务步骤、奖励标记），供 `poe2-campaign-speedrun` 交叉核对 | 见原仓库（2026-12-08 检查时未检测到 License 文件） |
| [5k-mirrors/awesome-poe-2](https://github.com/5k-mirrors/awesome-poe-2) | POE2 资源合集，`poe2-knowledge-sync` 发现新来源的起点 | CC0-1.0 |
| [veiset/poe2.re](https://github.com/veiset/poe2.re) | 正则编写/测试工具，`poe2-filter-regex` 引用 | 见原仓库（2026-12-08 检查时未检测到 License 文件） |

上表 License 于 2026-12-08 通过 GitHub API 核实；API 未返回 License 的，表中如实写“见原仓库”，请以原仓库当前状态为准。非代码来源（poe.ninja、poe2db.tw、devilcatpoe.com、Mobalytics、pathofexile.gg、DevilCat / 小吉公开视频攻略）在各 skill 的 `references/` 里注明。

## 贡献

见 [CONTRIBUTING.md](CONTRIBUTING.md) 与长版 [docs/contributing.md](docs/contributing.md)。简述：按 skill 模板写，跑通 `python3 tools/validate-skills.py`，事实带来源、推测标清楚，不抄 GPL-3.0 代码，不提交个人数据——本项目是面向所有玩家的通用工具。

## License

MIT，见 [LICENSE](LICENSE)。Copyright (c) 2026 poe2-master contributors。
