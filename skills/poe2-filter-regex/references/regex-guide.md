# 正则速查（精简提炼）

- 来源：POE2 1.0 开季冲锋研究第 3 节，核实日期 2026-12-08。
- 状态：生成器链接与机制**已核实**；开季总正则见 [assets/master-regex.txt](../assets/master-regex.txt)，来源为任务给定的开季常用串；搜索框上限 250 vs 50 的说法冲突**未完全核实**。

## 生成器（优先用生成器，不要手写长串）

| 工具 | 链接 | 用途 |
|---|---|---|
| PoE 2 Regex Generator | https://poe2regex.app/ | 勾选词缀生成搜索串：商店练级 / 石板 / 异界石 / 珠宝 / 圣物；支持保存 profile、分享 code；词缀库来自 poedb 数据 |
| PoE 2 Ref Regex Builder | https://poe2ref.com/regex | 异界石 / 装备 / 石板词缀生成器，自动挑最短唯一片段 |
| poe2.re | （boostmatch 文中提及，未给直链） | 异界石滚动正则；**未核实直链**，不写链接 |

## 机制（已核实）

- 正则只在**仓库页和商人窗口**（以及天赋树 / Atlas 树搜索框）生效；按 Ctrl+F 打开搜索框。
- 搜索框上限：poe2regex.app FAQ 称 **250 字符**；vulkk 指南也称 250；poe2ref.com 称 50 字符、并称 GGG 说过会提到 250。**两者说法不一致**，以 250 为准、超了就删词缀——1.0 是否改动未核实。
- 语法极简就够用：`|` = 或；`!` = 排除（要单独成段）；空格分隔多个独立搜索块；大小写不敏感；逐行匹配。

## 开季常用串（已核实出处，逐条说明）

| 用途 | 正则 | 来源 | 说明 |
|---|---|---|---|
| 通用防御扫货（仓库/商店） | `"m Li\|m En\|resi"` | boostmatch.gg 正则指南 | 最大生命 / 最大能量护盾 / 抗性；11 字符，覆盖绝大多数防御词缀 |
| 练级商店扫货（十字弩角） | `"sbo\|ent sp\|to att"`，再加 `"!quiver"` 排除箭袋 | boostmatch.gg | 十字弩 / 移动速度 / 附加攻击伤害；注意直接打 bow 会把普通弓也高亮出来，要用 sbo |
| 地图好词（异界石） | `"([3-9].\|1..)%.*rar\|quan\|([3-9].)%.*ed.pa"` | boostmatch.gg / gamesror（Steam 指南 Zanza） | 30%+ 稀有度、数量、30%+ pack size；高级语法，直接复制用 |
| 地图避雷（异界石） | `"!ele ref\|!no regen\|!less recov"` | boostmatch.gg | 排除元素反射 / 无法回复 / 回复降低，先贴再开图 |
| 异界石 500%+ 掉率 | `"ance.*([5-9]..)%"` | gamesror（Steam 指南 Zanza） | 找 500%+ 掉率的异界石 |
| 技能宝石 / 珠宝 | 无固定串，用生成器现场生成 | poe2regex.app（珠宝页支持 Ruby / Emerald / Sapphire / Diamond / Time-Lost 珠宝词缀 + 最低 roll 值） | **不要抄死字符串**：珠宝词缀组合太多，生成器按需生成 |

## 总正则

开季总正则本体见 [assets/master-regex.txt](../assets/master-regex.txt)，用 `scripts/regex_build.py` 校验长度。

## 补充工具：正则编写器

- veiset/poe2.re — https://github.com/veiset/poe2.re — POE2 正则表达式工具，帮玩家写和测试洗图、搜装备用的正则，可与 poe2regex.app、poe2ref.com 交叉使用。来源：`knowledge/github-poe2-仓库清单.md`（2026-12-08 核实：55 stars，TypeScript）。License：原仓库未检测到 License 文件，见原仓库。1.0 适配情况未核实；本 skill 只引用链接，不复制代码。
