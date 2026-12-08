---
name: poe2-campaign-speedrun
description: 提供 Path of Exile 2 剧情速通 Act 1–4 路线与等级检查点：按当前等级输出下一步、必做/顺路/可跳判定与永久奖励清单。Use when 玩家开荒、开季冲剧情、卡等级、问某章怎么走、问永久奖励漏了哪些、问升华试炼在哪时使用。触发关键词：速通、剧情路线、Act、等级检查点、永久奖励、必做、鲁特琴、升华试炼、間章。Act 5–6 标 PENDING_GGPK，不编数据。
license: MIT
metadata:
  author: poe2-master contributors
  version: "1.0.0"
---

# poe2-campaign-speedrun — 剧情速通 Act 1–4

只做一件事：告诉玩家现在这个等级该去哪张图、做什么、拿什么奖励。Act 5–6 不编数据。

## 红线

- **事实 / 推演 / 推测**三分开写：凡是写进回答的数字、等级、奖励，先标明是**事实**（已核实来源）、**推演**（由事实算出）还是**推测**（无来源的猜测）。推测必须标“推测”，不得当事实写。
- 没核实到的写**未核实**，不编数字、不编链接、不编区域名和 BOSS 名。
- Act 5–6 标 **PENDING_GGPK**：1.0 新增章节的具体区域、等级、任务、BOSS 全部待 2026-12-11 预下载后重抽 WorldAreas 数据再补，现在写不出来就是写不出来。
- 0.5/0.5.5 的路线、等级、价格、点法不得当 1.0 事实写；1.0 天赋树大改、技能数值大改，0.5.5 的结论只能当参考。
- 0.5 的間章（Interludes）结构在 1.0 已移除，绝不把 0.5 間章路线当 1.0 Act 5–6 用。
- 引用 PoB 数字时，未经 pob2 模拟的一律标 **[PoB2未模拟]**，不得把面板数当 BOSS 战实测数。
- **绝不让用户发 POESESSID**：POESESSID 是账号凭证，泄露等于账号被盗。只用公开链接导入（poe.ninja 角色链接、pobb.in、WeGame 分享链接），不碰用户 Cookie，不让用户把凭证发进聊天。
- **绝不教复制 / 无限刷等真 BUG 利用**：发现疑似超模或 BUG 只做事实记录与提醒（“某机制疑似异常，待核实”），不给复现步骤、不教利用方法。
- **GPL-3.0 的 pob4agents 只借鉴思路，不抄代码**：借鉴其 Skill“红线 + references 分流”结构与 [PoB2未模拟] 标签做法，不复制其代码或大段文本。

## 步骤

1. **问清等级与章节**：先问玩家当前等级、在第几章、卡在哪张图。没有等级就无法给下一步。
2. **跑检查点脚本**：`python3 scripts/campaign_checklist.py --level <等级>`，按输出的下一步回答；等级已超 Act 4 范围时，脚本会报 Act 5–6 PENDING_GGPK，照实转述，不编后续。
3. **按判定给路线**：★ 必做（挡主线或给永久奖励）、△ 顺路做（绕路少于 1 分钟）、✕ 可跳过（纯支线、无永久奖励）。长表在 `references/campaign-route-act1-4.md`，正文不展开。
4. **核对等级检查点**：14 / 28 / 29 / 35 / 49 是硬性检查点。玩家低于检查点进图时，先提醒补练，不要只给路线。
5. **核对永久奖励**：对照 `assets/campaign-route.json` 里的 `permanent_rewards`，逐项问玩家拿了没有；漏的标出来，速通可跳的（如鲁特琴 +2 点）注明“速通可跳，毕业必补”。
6. **收尾提醒**：每章结束 -10% 全元素抗性（0.5 规则；1.0 六章累计值**未核实**，以 1.0 PN 为准），提醒补抗再进下一章。

## 示例

玩家问：“我 27 等，Act 2 快打完了，下一步去哪？”

回答流程：

1. 跑 `python3 scripts/campaign_checklist.py --level 27`，得到下一步是 Deshar（28 等，+2 武器组天赋点、28 级 Djinn Barya）→ Path of Mourning → The Spires of Deshar（+10% 电抗）→ Trial of the Sekhemas（第一次升华）。
2. 提醒检查点：打完 Act 2 王硬性规定 28 等，现在 27 等，先在 Deshar 附近练到 28 等再进王房；不要带着 27 等硬打。
3. 提醒永久奖励：Deshar 的 +2 点和 28 级 Barya 不要漏，Barya 是进 Sekhemas 试炼的钥匙。

玩家问：“Act 5 怎么走？”

回答：Act 5 标 PENDING_GGPK，区域名、等级、任务、BOSS 全部**未核实**，待 2026-12-11 预下载后重抽数据再补。现在给不出路线，不编。

## 输出格式

- 简短回答：当前等级 → 下一站（区域名 + 等级 + 做什么 + 奖励）→ 最近检查点 → 漏的永久奖励。
- 需要完整路线时：直接读 `references/campaign-route-act1-4.md` 对应章节，或用脚本输出 JSON（`--json`）。
- 脚本 JSON 字段：`level`、`next_zones`（含 act / level / name / name_zh / verdict / action / reward）、`next_checkpoints`、`pending_acts`、`note`。

## 触发条件

- 玩家问剧情怎么走、某章卡住了、问等级检查点、问永久奖励、问升华试炼在哪、问間章/Act 5–6。
- 玩家报等级并问下一步时，优先跑脚本再回答，不要凭记忆编路线。

## 数据与版本

- 路线数据：`assets/campaign-route.json`（Act 1–4 各章等级带、必做奖励、检查点；Act 5–6 为 PENDING_GGPK 占位）。
- 数据版本：0.5.5（WorldAreas 0.5.5.10 直解 + pathofexile.gg 全流程），核实日期 2026-12-08。1.0 上线后按预下载数据重核 Act 1–4 是否有改动。
- 1.0 新增职业/升华中立说明：1.0 新增暗影（Shadow，匕首 / 陷阱 / 潜行 / Shades）与决斗者（Duelist，剑 / 姿态 / 侍从 / 战旗），升华分别为 Assassin、Infiltrator 与 Knight、Master-at-Arms。职业与升华由玩家自选，本 skill 不预设选择，只给路线。

## 来源 / Credits

- 速通路线：https://pathofexile.gg/campaign/（已核实，0.5.5）
- 地形走法：https://mobalytics.gg/poe-2/guides/campaign-layout-act-2（Mobalytics Campaign Layout Guide；1.0 版是否更新**未核实**）
- 公开视频攻略：https://www.youtube.com/watch?v=tHKRtXxqSKI（DevilCat / 小吉《從0開始到灰燼仲裁者解說 神諭者狼人噴油龍 5小時44分Run》，2026-12-06；职业为德魯伊神諭者狼人，技能/天赋不可照抄，只有路线、检查点、跑图技巧可迁移）
- 1.0 PN（译自腾讯中文版）：https://poe2db.tw/Version_1.0.0
- 区域数据：WorldAreas 0.5.5.10 官方 CDN 直解（`~/workspace/poe2-agent/knowledge/各章地图-剧情区域图.md`）
- Skill 结构思路借鉴 exilemoulei/pob4agents（GPL-3.0，只借鉴思路，不抄代码）。
