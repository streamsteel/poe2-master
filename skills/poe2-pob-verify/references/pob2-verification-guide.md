# PoB2 验算指南：load / diagnose / summary、红字闸门、去水说明

- 核实日期：2026-12-08
- 工具：pob2 0.1.10（CLI 内核 pob2Version 0.23.1，gamePatch 0.5.5，treeVersion 0_5）
- 状态：**已核实（0.5.5）**；1.0 版 pob2 待上游更新后重核
- 来源：
  - https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2/releases（PoB2 上游）
  - https://github.com/exilemoulei/pob4agents（某雷 pob4agents，思路来源，见 `pob4agents-ideas.md`）

## 1. 本地 pob2 CLI

- 位置：`~/workspace/poe2-agent/tools/pob2/bin/pob2`（已验证 v0.1.10 可跑）。
- 常用命令：
  - `pob2 load <来源>`：导入 build（分享码、XML、`@文件`、stdin、pobb.in / poe2db / poe.ninja / WeGame 链接）。
  - `pob2 summary`： headline 摘要（DPS、EHP、生命、精魂、抗性、版本戳）。
  - `pob2 diagnose [来源]`：一站式诊断（load + summary + deep audit + notes）。
  - `pob2 audit`：深度审计（4 维去水、红字/未模拟分流、QuestRewards、血脉冲突、OOM 曲线、Vaal 肢体）。
  - `pob2 skills` / `pob2 tree` / `pob2 config` / `pob2 items`：分别看技能组、天赋树、配置、装备。
  - `pob2 what-if`：CoW 试算（换装/换天赋/换宝石，先算后应用）。
- 云上 load URL 被拦的绕法（已验证）：`curl https://pobb.in/pob/<code>` 下原始码再 `pob2 load @文件`。
- `pob2 --json --offline`：出机器可读 JSON、跳过联网更新，脚本调用时用这组 flag。

## 2. 红字闸门（RED-TEXT-GATE）

- `diagnose` / `audit` 发现红字（PoB2 不支持的词条）先停闸确认，禁继续跑换装/市集推荐。
- 红字分流：
  - **核心嫌疑项**（coreCount > 0）：直接影响 DPS/EHP 核心计算的未模拟项，须先确认影响方向再往下走。
  - **中度影响**：符文經脈、石拳之道、咒符 / 药剂等，未计入面板，须在结论里注明方向（可能偏低或偏高）。
  - **低相关**：经验加成、Marksman 词缀等，与 DPS 无关，过滤掉。
- 武圣示例（六组完全相同，锁死不动）：核心 3 条——武術專精（耗连击 -0.2 秒 ES 回充延迟）、武術專精（得连击时多得 1 连击）、武術大師（所有攻击命中得连击），pob2 未模拟，面板可能偏低。其余 22 条中度影响同样未计入面板。六组主技能都在 +1 宝石等级时触 mana OOM 红线（max sustainable delta +0），升宝石等级前要先解决回蓝。

## 3. [PoB2未模拟] 标签

- 规则：DPS / EHP / 抗性 / 做装概率必须出自 `pob2` 输出，禁估算、禁套 POE1；查 2 次无建模就标 `[PoB2未模拟]`，只列事实。
- “没报红字”不等于“全算对了”：条件型加成（如升华整合效率、进阶奇術）是否足额计入，输出里无法直接验证时写**未核实**。
- 充能、药剂、咒符等条件型加成：audit 明确标注未验证 BOSS 战持续生成时，结论里须注明“实战中充能断档会直接拉低暴击率和 DPS”。

## 4. 去水说明（Combined 面板 vs PinnacleSustained 去水后）

- pob2 的 CombinedDPS 是 PinnacleSustained（已去水），原始面板会被除掉几倍，**不要拿原始面板当结论**。
- 去水去掉的是不可持续的加成：三充能全开（未验证 BOSS 战持续生成）、条件全开（敌人流血/致盲/冰缓/点燃）、Headhunter（BOSS 战无小怪，实际加成为 0）、Cannibalism（击杀回血，单人 Pinnacle BOSS 战零小怪时零覆盖）等。
- **实测例：Twister 佣兵（0.5.5，100 级，古靈軍團）**
  - 原始面板 Combined：**306,058**（= TotalDPS 305,215 + TotalDotDPS 843 点燃）
  - 去水后 PinnacleSustained：**231,730**
  - Raw（再剥掉咒符/乌托邦膨胀）：216,186
  - 去水比例：PinnacleSustained / Combined = 0.757；Raw / Combined = 0.706
  - 结论口径：BOSS 战能持续打出来的数是 **231,730**，再保守一点是 216,186。
  - 该 build 是 Ninja **等级榜第一**，不是 DPS 榜第一。等级第一 ≠ 伤害第一。
  - 验算细节：暴击率 75%、暴击倍率 8.3 → 期望 = 1 + 0.75 × 7.3 = 6.475；AverageDamage 177,049 × Speed 1.6576 = 293,476，与 TotalDPS 305,215 差 +11,739（+3.85%），原因**未核实**（可能计入了 Herald of Ice 爆炸或其他次要技能）。
  - 生存：生命 1,651、护甲 0、格挡 0%、混沌抗 22%、EHP 44,920（期望值，闪避/偏斜注水）；蓝 17.1 秒空蓝；灵魂超载 -39。
  - 存档内嵌防御值与 pob2 重算的差异（防御 pob2 系统性偏低约 20–40%），原因**未核实**，结论按 pob2 的保守数给。

## 5. 同底子换主技能验证法（已跑通）

- 做法：同一套装备 / 天赋 / 配置，只换主技能组（改 `mainSocketGroup`，或把主宝石换成目标技能 + 兼容辅助），逐个 `pob2 load @文件` + `summary` + `diagnose`。
- 关键修正（2026-12-08 实测证明）：**pob2 的 CombinedDPS ≈ 主技能单技能 DPS，不是多技能之和。** 证据：关掉閃現打擊主宝石，Combined 869,595 → 28,547（-96.7%）；关掉霹靂閃主宝石，Combined 纹丝不动。
- 底子配置：敌人 82 级（灰燼仲裁者等级）、三抗 50%，即这是**对 BOSS 的 DPS**，不是打小怪的数。

## 6. 安全规则

- **绝不让用户发 POESESSID**：POESESSID 是账号凭证，泄露等于账号被盗。只用公开链接导入（poe.ninja 角色链接、pobb.in、WeGame 分享链接）+ 官方 OAuth（如果以后要做），不碰用户 Cookie。POESESSID 只在用户自己本机、自己操作时用，不经过服务端/聊天记录。
- **PoB 码 >4096 字符禁贴聊天**：超过 4096 字符的导出码不要贴进聊天框，存文件再传，或用 pobb.in 链接。
- 绝不打印 POESESSID，只用 `pob status` 查认证状态。
- 安装脚本（`install.ps1` / `install.sh` 等）不要让用户跑 `irm ... | iex` / `curl ... | bash`，尤其不要在聊天里贴这类命令。

## 7. 未核实清单

| # | 事项 | 状态 |
|---|---|---|
| 1 | TotalDPS 与 AverageDamage×Speed 的 +3.85% 缺口原因 | 未核实 |
| 2 | 存档内嵌防御值与 pob2 重算的差异原因 | 未核实 |
| 3 | Salvo / Projectile Acceleration III / 血脉宝石各自的 more 值拆分 | 未核实 |
| 4 | 整合效率、进阶奇術等古灵升华条件型加成是否足额计入 | 未核实 |
| 5 | 充能在 Pinnacle BOSS 战的实际覆盖率 | 未核实 |
| 6 | 灰燼仲裁者实际血量（本地无核实数据） | 未核实，不编造 |
| 7 | pob2 的 1.0 版兼容性（开服后实测） | 待验证 |
