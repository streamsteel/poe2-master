---
name: poe2-rea-outlier
description: 用 GGPK 解包数据做 POE2 超模装备与技能预判：对比两个版本的数据 diff、算技能 DPS 离群值、查辅助宝石 tag 错配、筛查新暗金、按 5 维评分排出 Top 20 可疑清单，并在开服后用 ninja 价格与主播实测验证。Use when 用户说 REA、逆向、datamine、超模预判、1.0 客户端预下载了、帮我看看有没有数值写错的技能或暗金，或每日同步发现 ninja 价格异动且伴随新技能暗金讨论暴涨时。触发关键词：REA、逆向、datamine、超模、离群值、tag 错配、Top 20、预下载。
license: MIT
metadata:
  author: poe2-master contributors
  version: "1.0.0"
---

# poe2-rea-outlier — REA 超模预判

只做一件事：从客户端解包数据出发，找出数值或机制可能超模的技能、辅助宝石与暗金，排成 Top 20 可疑清单，开服后验证再跟进。

## 红线

- **红线**：数字必须出自 PoB2 或 dat 原文，查不到就标 `[PoB2未模拟]`，不估算、不编数字。
- 每次输出必须做 **事实 / 推演 / 推测** 三层划分：事实抄原文带来源；推演写清逻辑链，收益数字写“**未核实**”；推测标 `[推测，未证实]`，不进正式结论。
- **绝不让用户发 POESESSID**：那是账号凭证，任何情况下都不要索取、不要代填、不要写入文件。
- **绝不教复制 / 无限刷等真 BUG 利用**：只做静态数值与机制筛查，真 BUG 的触发与利用方法不在本 skill 范围内，发现疑似项只记录、不展开。
- **GPL-3.0 的 pob4agents 只借鉴思路，不抄代码**：可借鉴其 Skill 结构、防幻觉标签与红字闸门写法，代码一律自己写。
- 不要把 0.5 / 0.5.5 的价格、路线、点法当 1.0 事实写；1.0 待验证的写 `PENDING_GGPK` 或 **未核实**。
- 不要下载 150GB 完整 GGPK 做本地全量解包演示；脚本优先用本地已有的 poe2-toolkit / pathofexile-dat / RePoE 导出，没有本地数据时只从 RePoE GitHub 拉小份 JSON 做 diff 演示并明说来源。
- 不要提前重仓：验证通过后再跟进，验证失败立即放弃。

## 触发条件

- 用户说“1.0 客户端出了 / 预下载了 / 帮我看看有没有超模”。
- 用户说“REA / 逆向 / datamine / 超模预判”。
- 每日同步发现 ninja 价格异动 + 新暗金 / 技能讨论暴涨时，自动提醒。

## 步骤

1. **拿基线**：准备 0.5.5 与 1.0 两份数据导出（本地 poe2-toolkit / pathofexile-dat / RePoE 优先；无本地数据时用 `scripts/ggpk_diff.py --demo` 从 RePoE GitHub 拉小份 JSON 演示）。
2. **做 diff**：按技能 ID、暗金名、词缀 ID、辅助宝石 ID、天赋节点 ID 对比，只看三类变化：新增、数值改动、删除。见 [references/rea-workflow.md](references/rea-workflow.md)。
3. **DPS 离群值检测**：`scripts/dps_outlier.py` 输入技能 DPS JSON，同类技能高出中位数 >30% 标黄、>50% 标红。
4. **辅助宝石筛查**：倍率离群、tag 错配、新血脉宝石、合并型与删除型宝石逐项过。
5. **暗金筛查**：授技能暗金优先，其次数值离群，再次机制联动型。
6. **tag 错配检测**：`scripts/tag_mismatch.py` 输入技能与辅助 tag JSON，输出错配对。
7. **评分排序**：按 [assets/rea-scoring.json](assets/rea-scoring.json) 的 5 维评分表打分，总分 >=7 进 Top 20，5–6 分进观察名单，<5 分放弃。
8. **PoB2 验算**：三档（白装基准、开荒装、毕业装）都离群才进 Top 20；PoB2 不支持的词条先停下，标 `[PoB2未模拟]`。
9. **开服验证**：0–48 小时盯 ninja 价格（每小时一次）与前 5 主播实测；价格涨幅 >50% 且有实测视频佐证才算验证通过。
10. **决策**：验证通过的跟进，失败的放弃，48 小时无数据的移出 Top 20。

## 示例

```bash
# 1. diff 演示（无本地 GGPK 时，从 RePoE GitHub 拉小份 JSON）
python3 scripts/ggpk_diff.py --demo --old 0.5.5 --new 1.0.0

# 2. DPS 离群值检测
python3 scripts/dps_outlier.py --input examples/skills-dps.json

# 3. tag 错配检测
python3 scripts/tag_mismatch.py --input examples/skill-tags.json
```

输入 JSON 格式见各脚本 `--help` 与 [references/rea-workflow.md](references/rea-workflow.md)。

## 输出格式

每次跑完填一张可疑清单表：

| # | 类型 | 名称 | 可疑点 | 离群度 | PoB2 验算 | 开服验证 | 评分 | 结论 |
|---|---|---|---|---|---|---|---|---|
| 1 | 技能 | 瓦斯之箭 | 爆炸伤害上调幅度大（见 S3 原文） | 高 | [PoB2未模拟] / DPS ____ | 待验证 | __/10 | 观察 / 跟进 / 放弃 |

表后必须附 **事实 / 推演 / 推测** 三层划分；推测一律标 `[推测，未证实]`。

## 评分

见 [assets/rea-scoring.json](assets/rea-scoring.json)：数值离群度、机制新颖度、验证成本、变现速度、热修风险，各 0–2 分，总分 10 分。评分细则见 [references/scoring.md](references/scoring.md)。

## 常见失败模式

| 失败 | 对策 |
|---|---|
| 把推测当事实 | 三层划分，推测单独放一节，不进结论 |
| 数值算错 | 必须过 PoB2 验算，不手算定论 |
| 提前重仓 | 验证通过后再跟进 |
| 掉率硬算 | 客户端算不出服务器掉率，改盯 ninja 价格 |
| 工具版本错 | 每次先确认 patch 版本，stale 版本会 404 |

## 来源 / Credits

- 流程底本：POE2 REA 超模预判实操流程（2026-12-08 核实），GGPK diff、DPS 离群值、tag 错配、暗金筛查、评分 Top 20、开服验证、10 步流程。
- poe2-toolkit：https://github.com/rajtik76/poe2-toolkit
- pathofexile-dat：SnosMe/pathofexile-dat（poe2-toolkit 底层依赖）
- PathOfBuilding-PoE2：https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2
- RePoE：https://github.com/repoe-fork/repoe
- morluto/rea：https://github.com/morluto/rea — 第二阶段反编译 exe 用，不是批量解 GGPK 工具。
- exilemoulei/pob4agents：https://github.com/exilemoulei/pob4agents — GPL-3.0，只借鉴 Skill 写法与防幻觉标签思路，不抄代码。
- ninja 经济 API 与 poedb 数据说明见知识库 `knowledge/ninja-poedb-api-mcp.md`。
