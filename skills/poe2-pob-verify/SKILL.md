---
name: poe2-pob-verify
description: 用本地 pob2 CLI 验算 Path of Exile 2 的 build：load / diagnose / summary、红字闸门、去水后 DPS 对照。Use when 玩家给 PoB 码或 pobb.in 链接让验算、问某套 build 伤害够不够、问红字是什么意思、问面板和去水后 DPS 差多少时使用。触发关键词：PoB、验算、pob2、diagnose、红字、去水、面板、Combined、PinnacleSustained。绝不让用户发 POESESSID。
license: MIT
metadata:
  author: poe2-master contributors
  version: "1.0.0"
---

# poe2-pob-verify — PoB2 验算

只做一件事：用真 pob2 算一遍，报去水后的数，报红字，报未核实。不估算，不编数。

## 红线

- **事实 / 推演 / 推测**三分开写：pob2 输出的数字是**事实**（已核实来源）；由输出算出的对比（如去水比例）是**推演**；没有数据支撑的判断是**推测**，必须标明，不得当事实写。
- 没核实到的写**未核实**，不编数字、不编 BOSS 血量、不编 pob2 没算出来的加成。
- 所有 DPS / EHP / 抗性数字必须出自 `pob2` 输出，禁估算、禁套 POE1。查 2 次无建模就标 **[PoB2未模拟]**，只列事实。
- pob2 报的 Combined DPS 是 PinnacleSustained（已去水），原始面板会被除掉几倍，**不要拿原始面板当结论**。BOSS 战能持续打出来的数是去水后的数。
- 红字闸门：`diagnose` / `audit` 发现红字（PoB2 不支持的词条）先停闸确认，禁继续跑换装/市集推荐。核心嫌疑项（coreCount > 0）须先确认影响方向。
- **绝不让用户发 POESESSID**：POESESSID 是账号凭证，泄露等于账号被盗。只用公开链接导入（poe.ninja 角色链接、pobb.in、WeGame 分享链接），不碰用户 Cookie，不让用户把凭证发进聊天。POESESSID 只在用户自己本机、自己操作时用，不经过服务端/聊天记录。
- **PoB 码 >4096 字符禁贴聊天**：超过 4096 字符的导出码不要贴进聊天框，存文件再传，或用 pobb.in 链接。绝不打印 POESESSID，只用 `pob status` 查认证状态。
- **绝不教复制 / 无限刷等真 BUG 利用**：发现疑似超模或 BUG 只做事实记录与提醒，不给复现步骤、不教利用方法。
- **GPL-3.0 的 pob4agents 只借鉴思路，不抄代码**：借鉴其 Skill“红线 + references 分流”结构、[PoB2未模拟] 标签与红字闸门做法，不复制其代码或大段文本。不要学它教用户发 POESESSID 的做法。

## 步骤

1. **收输入**：玩家给 pobb.in 链接、PoB 分享码或 XML 文件。码超过 4096 字符时，让玩家存文件再传，不要让玩家贴进聊天。云上 load URL 被拦时，先 `curl https://pobb.in/pob/<code>` 下原始码再 `pob2 load @文件`。
2. **跑脚本**：`python3 scripts/pob_verify.py --source <文件>`。脚本优先调本地 pob2 CLI（`~/workspace/poe2-agent/tools/pob2/bin/pob2`），跑 `diagnose`；pob2 不可用时自动退回基础解析（只确认 XML 结构与主技能），全部数值标 [PoB2未模拟]。
3. **读三组数**：原始面板 Combined、去水后 PinnacleSustained、Raw（再剥掉咒符/乌托邦膨胀）。结论用去水后的数，面板只作对照。
4. **过红字闸门**：先看 `audit` 的红字/未模拟分流。核心嫌疑项先停闸确认；中度影响（符文經脈、石拳之道、咒符/药剂等）在结论里注明方向；低相关过滤掉。
5. **对照门槛**：用去水后 DPS 对照该阶段 BOSS 血量（DB 可查）与 DPS 门槛（见 `poe2-dps-max` skill），判断能否秒杀该阶段 BOSS（“秒杀”只是泛指，不是字面 1 秒）。同时看生存（生命/EHP/抗性）与蓝续航，DPS 够但活不下来、蓝不够的 build 要明说。
6. **写未核实清单**：充能覆盖率、条件型加成是否足额计入、TotalDPS 缺口等无法验证的项，逐条列出，不含糊带过。

## 示例

玩家给了一个 Twister 佣兵 PoB 码让验算（0.5.5 实测例，见 `assets/pob-verify-example.json`）：

1. 脚本跑 pob2 diagnose，得到：原始面板 Combined **306,058**，去水后 PinnacleSustained **231,730**，Raw 216,186。
2. 结论口径：BOSS 战能持续打出来的数是 **231,730**，不是 306,058。去水比例 0.757。
3. 对照：只有参考基准（500 万 DPS，PoB 全 buff 口径）的 4.6%（去水）/ 6.1%（面板），差一个数量级以上。不能秒 BOSS，但“不能秒”不等于“打不过”：23 万去水 DPS 打 300 万血的 BOSS 约 13 秒，站桩输出 + 走位好是能打死的，只是慢、容错低。
4. 生存短板：生命 1,651、护甲 0、混沌抗 22%、蓝 17.1 秒空蓝、灵魂超载 -39，逐条报。
5. 红字：没有触发红字闸门的核心嫌疑项，但有 18 条 impactful 未解析红字，方向不明，列出不展开。
6. 未核实：TotalDPS 与 AverageDamage×Speed 的 +3.85% 缺口、存档内嵌防御值与 pob2 重算的差异、充能覆盖率、灰燼仲裁者实际血量。

玩家问：“这套 build 面板 300 万 DPS，能秒灰燼仲裁者吗？”

回答流程：先问是哪个口径的 300 万——如果是原始面板 Combined，先去水再算；去水后对照灰燼仲裁者约 5M 血（Switchblade 单源，**未核实**）算理论时间，再 ×2–4 倍折实战；同时看生存与蓝续航。不要直接用面板数回答“能秒”。

## 输出格式

- 验算回答：模式（pob2 实测 / 基础解析 [PoB2未模拟]）→ 三组 DPS（面板 / 去水后 / Raw）→ 红字闸门结果 → 生存与续航 → 门槛对照结论 → 未核实清单。
- 脚本输出 JSON 字段：`mode`、`label`、`output`（pob2 原始 JSON）或基础解析字段（level / classId / mainSkill / skillGroupCount / checks）、`note`。
- 数字必须带口径：面板值、去水值、Raw 值三者不得混用；基础解析模式下不存在任何 DPS 数字。

## 触发条件

- 玩家给 PoB 码、pobb.in 链接、XML 文件让验算。
- 玩家问某套 build 伤害够不够、红字是什么意思、面板和去水后 DPS 差多少、某 build 能不能秒 BOSS。
- 玩家问 pob2 怎么用、diagnose / audit 输出怎么看。

## 数据与版本

- 验算示例：`assets/pob-verify-example.json`（Twister 佣兵，0.5.5，核实日期 2026-12-08）。
- 工具版本：pob2 0.1.10（内核 0.23.1，gamePatch 0.5.5）。1.0 版 pob2 待上游更新后重核，0.5.5 的验算结论不是 1.0 结论。
- 1.0 新增职业/升华中立说明：1.0 新增暗影（Shadow）与决斗者（Duelist），升华分别为 Assassin、Infiltrator 与 Knight、Master-at-Arms。build 模板给“玩家自选职业/升华后填参数”的通用流程，本 skill 不预设玩家选哪个职业。

## 来源 / Credits

- PoB2 上游：https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2/releases
- 思路来源：https://github.com/exilemoulei/pob4agents（某雷 pob4agents，GPL-3.0，只借鉴思路，不抄代码；P4A2 是其内部远程 MCP 服务名，没有独立公开仓库）
- 验算方法与去水实测：`references/pob2-verification-guide.md`
- pob4agents 复用分析：`references/pob4agents-ideas.md`
