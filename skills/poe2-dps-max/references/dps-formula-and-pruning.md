# DPS 公式与剪枝方法（精简提炼）

- 核实日期：2026-12-08
- 数据版本：0.5.5（官方 CDN 直解 `GrantedEffectsPerLevel` / `GrantedEffectStatSetsPerLevel`）
- 状态：**已核实（0.5.5 公式与数据来源）**；1.0 数值待 2026-12-11 预下载后重抽、重算，0.5.5 排名不是 1.0 结论
- 来源：
  - Maxroll / poe2-mcp 法术研究：https://github.com/hivemindoverlord/poe2-mcp/blob/HEAD/docs/research/POE2_SPELL_DAMAGE_RESEARCH.md
  - Maxroll / poe2-mcp 攻击研究：https://github.com/hivemindoverlord/poe2-mcp/blob/HEAD/docs/research/POE2_ATTACK_DAMAGE_RESEARCH.md
  - 伤害管线：https://poe2.stratlore.com/en/guides/damage-scaling-order-conversion-gain-as-extra/
  - DPS 计算器拆解：https://jscalc-blog.com/poe-2-dps-calculator/
  - 通用伤害定义：https://www.poewiki.net/index.php?title=Damage

## 1. 总公式

```
单次命中伤害（非暴击）
  = (基础伤害 + 附加伤害 × 伤害效能)
    × (1 + Σ increased)
    × Π (1 + more_i)
    × 转化 / 额外获得（按类型分开算）
    × 敌人抗性 / 穿透 / 承受增伤

平均单次伤害 = 非暴击伤害 × [1 + 暴击率 × (暴击倍率 - 1)]

DPS = 平均单次伤害 × 每秒攻击/施法次数 × 每击命中数 × 命中率
```

关键区别就三条，算错这三条全错：

1. **increased 是加法，more 是乘法**。100% increased + 100% increased = ×3.0；40% more × 40% more = ×1.96，不是 ×1.8。
2. **increased 越多越稀释，more 永远不稀释**。后期找 more（辅助宝石、升华、基石）比堆 increased 划算。
3. **暴击是期望，不是必定**。暴击率 45%、暴击倍率 250% 时，平均增伤 = 1 + 0.45 × 1.5 = ×1.675。

## 2. 计算顺序（POE2 管线，缺一不可）

| 步骤 | 内容 | 说明 |
|---|---|---|
| 0 | 基础伤害 | 法术：技能宝石等级决定；攻击：武器伤害决定。来自 `GrantedEffectsPerLevel.json` |
| 1 | 附加伤害（flat） | 装备 / 辅助宝石给的固定伤害。法术：只有附加部分乘伤害效能；攻击：基础+附加全部乘伤害效能 |
| 2 | 伤害效能 Damage Effectiveness | 技能自带系数，见 `GrantedEffectStatSetsPerLevel.json` |
| 3 | increased / decreased | 同类全部加起来，一次乘上去：`(1 + Σ%)`。物理、法术、元素、攻击、近战等分类型，各自成池 |
| 4 | more / less | 每一条单独乘：`Π(1 + more_i)`。辅助宝石是主要来源 |
| 5 | 转化 Conversion | 一种伤害按比例变成另一种，原伤害消失 |
| 6 | 额外获得 Gain as Extra | “获得 X% 的 Y 作为额外 Z”，原伤害保留，额外加一段 |
| 7 | 暴击 | 暴击时乘暴击倍率；算期望用上面的平均公式 |
| 8 | 敌人端 | 抗性、穿透、承受增加/减少伤害、护甲（物理）等，最后算 |

POE2 与 POE1 的一个区别：转化在 POE2 里是独立步骤，先转化再算额外获得，顺序错了类型就错了。

## 3. 法术 vs 攻击

### 法术

```
基础 = 宝石等级基础伤害 + 附加伤害 × 伤害效能
单次伤害 = 基础 × (1 + Σ increased) × Π(1 + more) × 暴击期望
DPS = 单次伤害 × 施法速度
```

- 宝石等级是第一优先级：+1 技能等级往往比一件装备还值钱。
- 附加伤害要乘效能，效能 <100% 的技能堆 flat 不划算。

### 攻击

```
基础 = 武器物理 + 武器元素（取平均值 (min+max)/2）+ 附加伤害
有效基础 = (基础) × 伤害效能
单次伤害 = 有效基础 × (1 + Σ increased) × Π(1 + more) × 暴击期望 × 命中率
DPS = 单次伤害 × 攻击速度
```

- 武器是第一优先级：武器 DPS 上不去，天赋再多也没用。
- 命中率要算：命中率 = f(精准 vs 闪避，距离惩罚)，POE2 新增距离惩罚，远了打不中。
- 双持：两把武器合成一次命中，不是两次独立加成。

### DoT（中毒 / 点燃 / 流血等）

```
DoT 每秒伤害 = 初始命中伤害 × 基础 DoT 比例 × (1 + Σ increased 混沌/持续伤害) × Π more
DoT 总伤害 = 每秒伤害 × 持续时间 × (1 + Σ increased 持续时间)
```

DoT 不吃暴击倍率（除非特别说明），但吃初始命中的暴击（暴击的 DoT 按暴击伤害算）。

## 4. 每个量的数据从哪张表来

| 需要的量 | 官方表 | 字段 |
|---|---|---|
| 技能每级基础伤害、攻速、冷却、施法时间 | `GrantedEffectsPerLevel.json` | `CostMultiplier / AttackSpeedMultiplier / Cooldown / AttackTime` |
| 技能每级伤害词条、暴击率 | `GrantedEffectStatSetsPerLevel.json` | `BaseResolvedValues / BaseMultiplier / SpellCritChance / AttackCritChance` |
| 词条 ID → 中文文字 | `stat_translations` / `.csd` | stat ID 渲染 |
| 辅助宝石 more 值 | `GrantedEffectsPerLevel`（辅助宝石行）+ `SkillGems` | 每级 more 数值 |
| 天赋 increased 值 | `PassiveSkills.json` | 每节点 stat 列表 |
| 武器基础伤害 | `BaseItemTypes.json` | 武器 min/max、攻速、暴击率 |

**没有一张表直接给 DPS。** DPS 必须按上面公式自己算，PoB2 就是按这套公式算的——它不是估，是按官方表逐项代入。

## 5. 筛选顺序（铁律）

1. **先算法，不先跑 PoB、不先抄攻略。** 用公式把所有技能 × 辅助宝石 × 暗金锚的组合逻辑算一遍，筛到几十到几百种。
2. **挑前 10 种（不足 10 就少，不能多）**，再用 PoB（pob2）验证是否合理。
3. 挑前 10 之前有问题先问玩家：是否用某暗金、是否接受贵的辅助宝石、是否加血脉宝石。

## 6. 剪枝（不用全跑）

1. **按 inc / more 排序插入尝试。** 明显不带增伤、或增伤比重低的辅助宝石直接排除，不用逐个跑 PoB。
2. **技能形态。** 例：弓箭蓄力完美时机伤害很高，但蓄力机制不适合刷子游戏。剧情 / 异界初期可用，毕业排除。形态要分阶段给结论，不是一刀切。
3. **成本与成长曲线。**
   - 绑定暗金的技能先定锚：暗金数量是固定的，先按暗金定一套伤害策略，再往里填其他件。
   - 查技能伤害成长曲线：曲线陡峭的是毕业技能；40 级还不显示 / 不成型的排除。
   - 一般 20–30 级是毕业时技能的等级区间。
   - 预算拆开花：先定暗金锚，再分配其余预算，不要先堆散件再回头凑暗金。
4. **筛完只剩几十到几百种组合**，再挑前 10 验证。

## 7. 分层穷举（全组合算不完时）

一个技能 5 个辅助位，候选辅助 30+，单技能就是 C(30,5)=142,506 种，再乘技能数、天赋、装备，算不完。正确做法是分层剪枝：

- **第 1 层：裸技能筛**（只用官方表，不用装备）。对每个主动技能，取 1 / 10 / 20 / 30 / 40 / 60 / 80 / 90 级的 `GrantedEffectsPerLevel`，算裸 DPS，画每级 DPS 曲线，找成长异常（某一级突然跳涨 50%+）与横向异常（同级同类技能里某一个 DPS 是中位数的 2 倍以上）。
- **第 2 层：固定底子，比辅助宝石**。固定同一把武器（同级白装平均值）、同一套天赋（只点通用 increased，不点专精），每个技能只试 5 个最常见的 more 辅助组合，排名取前 5，再对这 5 个做全辅助组合穷举。
- **第 3 层：固定造价，比装备**。按造价分档（1D / 5D / 10D / 50D），同一造价下换装备再算一遍。输出指标不是绝对 DPS，而是 **DPS / D（每 D 造价换多少 DPS）**，这才是“低价超模”的定义。
- **第 4 层：机制筛（公式算不出来的 BUG）**。公式只能算数值超模，算不出机制 BUG。机制 BUG 要单独查：某词条触发频率异常、某技能可以无限叠加、某转化 / 额外获得可以双重吃增伤、某升华节点描述与实际效果不一致。这些要靠 diff 1.0 vs 0.5.5 的词条变化 + 实测视频交叉验证。**只做事实记录与提醒，不教复制 / 无限刷等真 BUG 利用。**

## 8. 验证标准

- 用 PoB（pob2）验证前 10 种。
- 标准：对照该阶段 BOSS 血量（DB 可查），能否秒杀该阶段 BOSS（“秒杀”只是泛指，不是字面 1 秒）。
- 注意 pob2 的去水：它报的 Combined DPS 是 PinnacleSustained（已去水），原始面板会被除掉几倍，不要拿原始面板当结论。见 `poe2-pob-verify` skill。

## 9. 各阶段 DPS 门槛（0.5.5，社区启发式，非官方数值）

| 阶段 | 区域等级 | 推荐有效 DPS | 生存底线 |
|---|---|---|---|
| Act 1 | 1–15 | 3k–10k | 生命 300+ |
| Act 2 | 16–31 | 15k–40k | 生命 800+ |
| Act 3 | 33–45 | 40k–80k | 生命 1,500+ |
| Act 4 | 46–53 | 80k–120k | 生命 2,000+ |
| Interludes（0.5，1.0 已移除） | 54–65 | 120k–180k | 生命 2,500+ |
| T1–T5 | 65–69 | 50k–100k | EHP 2,000+ |
| T6–T10 | 70–74 | 100k–200k | EHP 2,500+ |
| T11–T14 | 75–78 | 150k–300k | EHP 3,000+ |
| T15 舒服刷 | 79 | 200k–500k | EHP 3,000+，一层真防御 |
| T15 重口味 / T16 | 79–80 | 1M+ | EHP 3,500+ |
| 试炼 BOSS | 60+ | 200k+ | 生命 3,000+ 或 ES 6,000 |
| 中阶巅峰（Xesht / Olroth / 模拟 / Kulemak） | 79+ | 500k+ | 生命 4,000+ 或 ES 8,000 |
| 高阶巅峰（灰燼仲裁者 / 霧王） | 82+ | 1M+ | 生命 5,000+ 或 ES 10,000 |

- 口径：**全部是 PoB 全 buff 有效 DPS**（含所有球、怪物 Debuff、各种 Buff），不是技能面板。
- GGG **没有公布**任何 BOSS 的官方血量和官方 DPS 门槛。血量标“约”的都是社区单源估算。灰燼仲裁者约 5M 血（常规）、Uber >22M（Switchblade 单源，**未核实**）。
- 杀 BOSS 时间 ≈ BOSS 血量 ÷ 有效 DPS。实战要打折 2–4 倍（躲机制、转阶段无敌、走位）。
- 来源：Switchblade 巅峰 BOSS 指南 https://www.switchbladegaming.com/path-of-exile-2/endgame-boss-guide/ ；Timesaver T15 门槛 https://timesaver.gg/blog/poe2-t15-dps-requirement-0-5-5 ；Metaroad 灰燼仲裁者指南 https://metaroad.gg/poe2/bosses/poe2-arbiter-of-ash

## 10. 未核实清单

| # | 事项 | 状态 |
|---|---|---|
| 1 | 1.0 技能数值、天赋树、辅助宝石重平衡后的全部排名 | 待 2026-12-11 预下载后重抽、重算 |
| 2 | 灰燼仲裁者实际血量（本地无核实数据） | 未核实，不编造 |
| 3 | 1.0 各阶段 DPS 门槛 | 待 1.0 数据重核 |
| 4 | 机制 BUG 的具体复现与判定 | 只记录提醒，不教利用 |
