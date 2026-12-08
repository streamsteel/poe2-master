---
name: poe2-dps-max
description: 用数学公式筛选 Path of Exile 2 最高 DPS 组合：先算法剪枝、再挑前 10 种用 PoB 验证。Use when 玩家问哪个技能伤害最高、怎么配辅助宝石、某套 build 能不能秒 BOSS、某造价下哪套最划算时使用。触发关键词：最高 DPS、DPS 筛选、伤害公式、辅助宝石、more、increased、秒 BOSS、DPS 门槛、前 10。0.5.5 数据不是 1.0 结论。
license: MIT
metadata:
  author: poe2-master contributors
  version: "1.0.0"
---

# poe2-dps-max — 最高 DPS 筛选

只做一件事：先用公式算、剪枝到前 10 种，再用 PoB 验证。不先跑 PoB，不先抄攻略。

## 红线

- **事实 / 推演 / 推测**三分开写：公式分项与官方表数值是**事实**（已核实来源）；由公式算出的排名是**推演**；没有数据支撑的判断是**推测**，必须标明，不得当事实写。
- 没核实到的写**未核实**，不编数字、不编 BOSS 血量、不编 1.0 排名。
- 0.5/0.5.5 的价格、路线、点法、排名不得当 1.0 事实写。1.0 天赋树大改、技能数值大改，0.5.5 的第一名到 1.0 可能直接垫底；1.0 待验证的写 PENDING_GGPK / **未核实**。
- GGG 没有公布任何 BOSS 的官方血量和官方 DPS 门槛。血量标“约”的都是社区单源估算，DPS 门槛是社区启发式，不是官方数值。
- pob2 报的 Combined DPS 是 PinnacleSustained（已去水），原始面板会被除掉几倍，不要拿原始面板当结论。未经 pob2 模拟的条件 payoff（如冰川崩裂 425% more、霹靂閃投射物）一律标 **[PoB2未模拟]**，不给它乘倍率。
- **绝不让用户发 POESESSID**：POESESSID 是账号凭证，泄露等于账号被盗。只用公开链接导入，不碰用户 Cookie。
- **绝不教复制 / 无限刷等真 BUG 利用**：机制 BUG 只做事实记录与提醒，不给复现步骤、不教利用方法。超模技能只报数值排名，不教利用漏洞。
- **GPL-3.0 的 pob4agents 只借鉴思路，不抄代码**：借鉴其 Skill“红线 + references 分流”结构与 [PoB2未模拟] 标签做法，不复制其代码或大段文本。

## 步骤

1. **问清约束**：玩家自选职业/升华后填参数。挑前 10 之前先确认：是否用某暗金、是否接受贵的辅助宝石（上限多少）、是否加血脉宝石、目标阶段是毕业（90+ 级、T15 / 灰燼仲裁者）还是异界初期。约束不同，结论不同；没确认就不要给排名。
2. **算法剪枝**：按公式算，不逐个跑 PoB。
   - 按 inc / more 排序插入尝试，明显不带增伤、或增伤比重低的辅助直接排除。
   - 技能形态分阶段：蓄力完美时机类高伤但不适合刷子游戏，剧情/异界初期可用、毕业排除。
   - 成本与成长曲线：绑定暗金的技能先定锚；曲线陡峭的是毕业技能；40 级还不显示/不成型的排除；一般 20–30 级是毕业时技能的等级区间。
   - 筛完只剩几十到几百种组合，再挑前 10。
3. **跑脚本**：`python3 scripts/dps_calc.py --input <候选 JSON>`，按 DPS 降序输出前 10（不足 10 就少，不能多），剪枝排除的列原因。候选 JSON 字段见脚本 `--help`。
4. **PoB 验证**：前 10 种交给 `poe2-pob-verify` skill，用 pob2 验算；验证标准是对照该阶段 BOSS 血量（DB 可查），能否秒杀该阶段 BOSS（“秒杀”只是泛指，不是字面 1 秒）。
5. **对照门槛**：用 `assets/dps-formula.json` 里的 `boss_thresholds` 对照玩家当前阶段够不够（T15 舒服刷 200k–500k，高阶巅峰 1M+）。口径是 PoB 全 buff 有效 DPS，不是技能面板。

## 公式

```
DPS = (基础伤害 + 附加伤害 × 伤害效能)
    × (1 + Σ increased)
    × Π (1 + more)
    × 暴击期望 [1 + 暴击率 × (暴击倍率 - 1)]
    × 攻速 × 命中数 × 命中率
    × 敌人 Debuff 系数
```

- increased 是加法，more 是乘法；increased 越多越稀释，more 永远不稀释。
- 敌人 Debuff（感电、易伤、破甲、诅咒、暴露、冰冻/碎裂等）全部乘进去算最终伤害，不是只算面板。
- 攻击基础看武器，法术基础看宝石等级；DoT 另算。完整管线与分层穷举见 `references/dps-formula-and-pruning.md`。

## 示例

玩家问：“武圣 10D 毕业打灰燼仲裁者，哪个技能最强？”

1. 先确认约束（示例约束见 `references/martial-artist-10d-prescreen.md`：不带法血、贵辅助另加最多 10D、不加血脉宝石、目标灰燼仲裁者、暗金可用 Polcirkeln / 艾利絲鐘琴 / 莫里奧·英維克圖斯 / 巧思）。
2. 算法预筛前 3：冰川崩裂（Polcirkeln 锚）、閃現打擊（艾利絲鐘琴 + Polcirkeln 锚）、霹靂閃（艾利絲鐘琴锚），0.5.5 数据，**不是 1.0 结论**。
3. PoB 同底子实测（Lv97，去水后）：閃現打擊 594,541（不带法血）> 冰擊 192,343 > 暴風雨 119,272 > 霹靂閃 84,532 > 冰川崩裂 64,926 > 旋風擊 32,167。预筛排名与 PoB 排名不一致，原因是 pob2 未计入冰川崩裂 425% more 条件与霹靂閃投射物 payoff，标 [PoB2未模拟]，不改预筛排名。
4. 诚实说明：这些数是同高配底子、去掉法血后的上限参考，**不是 10D 造价下的 DPS**，不要把它们说成“10D 武圣 DPS”。六种里没有任何一种达到“秒杀”（泛指 1 秒级）。

玩家问：“我现在 Act 3，DPS 多少才够？”

回答：Act 3 推荐有效 DPS 40k–80k（0.5.5 社区启发式），Doryani 二阶段不刮痧；三抗尽量满，生命 1,500+。先看命中率（<90% 先补命中）、穿透/暴露，再看面板。

## 输出格式

- 预筛回答：约束 → 前 10 列表（技能 + 锚 + 关键 more）→ 剪枝掉的说明 → PoB 验证结果 → 门槛对照。
- 脚本输出：JSON 或文本，字段 `top`（name / dps / 分项乘数）、`pruned`（name / dps / prune_reason）、`note`。
- 数字必须带口径：是算法预筛值、还是 pob2 去水值、还是原始面板值，三者不得混用。

## 触发条件

- 玩家问哪个技能最强、怎么配辅助、某套 build 能不能秒 BOSS、某造价下哪套最划算、当前阶段 DPS 够不够。
- 玩家给出一串技能/辅助组合让排优先级时，先跑脚本再回答。

## 数据与版本

- 公式与门槛：`assets/dps-formula.json`（公式分项、武圣预筛前 3、各阶段 DPS 门槛）。
- 数据版本：0.5.5，核实日期 2026-12-08。1.0 数据待 2026-12-11 预下载后重抽、重算。
- 1.0 新增职业/升华中立说明：1.0 新增暗影（Shadow）与决斗者（Duelist），升华分别为 Assassin、Infiltrator 与 Knight、Master-at-Arms。DPS 筛选、build 模板给“玩家自选职业/升华后填参数”的通用流程，本 skill 不预设玩家选哪个职业。

## 来源 / Credits

- 法术/攻击伤害研究：https://github.com/hivemindoverlord/poe2-mcp/blob/HEAD/docs/research/POE2_SPELL_DAMAGE_RESEARCH.md ；https://github.com/hivemindoverlord/poe2-mcp/blob/HEAD/docs/research/POE2_ATTACK_DAMAGE_RESEARCH.md
- 伤害管线：https://poe2.stratlore.com/en/guides/damage-scaling-order-conversion-gain-as-extra/
- DPS 计算器拆解：https://jscalc-blog.com/poe-2-dps-calculator/
- 伤害定义：https://www.poewiki.net/index.php?title=Damage
- 巅峰 BOSS 门槛：https://www.switchbladegaming.com/path-of-exile-2/endgame-boss-guide/（Switchblade，单源）
- T15 门槛：https://timesaver.gg/blog/poe2-t15-dps-requirement-0-5-5
- 灰燼仲裁者：https://metaroad.gg/poe2/bosses/poe2-arbiter-of-ash
- Skill 结构思路借鉴 exilemoulei/pob4agents（GPL-3.0，只借鉴思路，不抄代码）。
