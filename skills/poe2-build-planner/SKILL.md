---
name: poe2-build-planner
description: 给 POE2 玩家做天赋与装备模板：玩家自选职业与升华后，按通用流程填参数，生成游戏内 Build Planner 可导入的 .build 文件放置清单，校验 PoB 导出码长度，超过 4096 字符不贴聊天。Use when 用户说配装、天赋、升华、Build Planner、.build 文件、PoB 码、开荒到毕业路线，或要一份某个职业的点法与换装模板时。触发关键词：配装、Build、升华、ascendancy、天赋树、.build、PoB 码、毕业。
license: MIT
metadata:
  author: poe2-master contributors
  version: "1.0.0"
---

# poe2-build-planner — 天赋 / 装备模板

只做一件事：玩家自选职业与升华后，按通用流程生成一份可导入、可照着点的天赋与装备模板。

## 红线

- **红线**：点法、数值、价格必须出自 PoB2 或 dat 原文，查不到就标 `[PoB2未模拟]`，不估算、不编数字。
- 每次输出必须做 **事实 / 推演 / 推测** 三层划分；推测标 `[推测，未证实]`，不进正式结论。
- 查不到的写 **未核实**；1.0 待验证的写 `PENDING_GGPK`。
- **绝不让用户发 POESESSID**：那是账号凭证，任何情况下都不要索取、不要代填、不要写入文件。
- **绝不教复制 / 无限刷等真 BUG 利用**：本 skill 只做配装模板，不涉及任何游戏机制利用。
- **GPL-3.0 的 pob4agents 只借鉴思路，不抄代码**：代码一律自己写。
- 不要把 0.5 / 0.5.5 的价格、路线、点法当 1.0 事实写；0.5 的 `.build` 文件在 1.0 很可能失效（天赋树大改），开服后等作者更新再下。
- 不预设玩家选哪个职业：全部 10 个职业、全部升华同等对待，模板按“玩家自选职业 / 升华后填参数”的通用流程走，不做任何推荐。

## 触发条件

- 用户说“给我一个 XX 职业的配装 / 点法 / 毕业路线”。
- 用户说“Build Planner / .build 文件放哪 / PoB 码怎么导入”。
- 用户说“升华选哪个”，先给升华清单与通用对比维度，再由玩家自选。

## 步骤

1. **玩家自选**：职业 + 升华 + 主技能 + 预算档位（白装 / 开荒装 / 毕业装），四个参数缺一不可，缺了先问，不代选。
2. **查升华清单**：0.5.5 共 23 个升华、8 个职业已核实，见 [assets/build-template.json](assets/build-template.json) 与 [references/ascendancies.md](references/ascendancies.md)；1.0 新增的 4 个升华标 `PENDING_GGPK`，等预下载后补数值。
3. **生成放置清单**：`python3 scripts/build_template.py --class <职业> --ascendancy <升华> --skill <主技能>`，输出 `.build` 文件放置清单与 PoB 码校验结果。
4. **放 .build 文件**：把 `.build` 文件复制进 `Documents\My Games\Path of Exile 2\BuildPlanner\`，见 [references/build-formats.md](references/build-formats.md)。
5. **游戏内导入**：进游戏 → 按 P 打开天赋树 → 点左上角 Build Planner 图标 → 下拉菜单选导入的 build → 天赋节点会蓝色高亮显示路线，照着点。
6. **PoB 验算**：三档（白装基准、开荒装、毕业装）分别算 DPS / EHP / 造价；PoB2 不支持的词条标 `[PoB2未模拟]`，先停下确认，不继续编。
7. **换装换技能节点**：模板必须写清换装等级与换技能等级，以及过滤器配套（见 poe2-filter-regex skill）。

## 示例

```bash
# 生成放置清单（玩家自选参数示例：任意职业均可）
python3 scripts/build_template.py --class Shadow --ascendancy Assassin --skill "以太之刃"

# 只校验一段 PoB 码的长度
python3 scripts/build_template.py --check-pob-code "$(cat pob-code.txt)"

# 列出全部已核实升华
python3 scripts/build_template.py --list-ascendancies
```

## 输出格式

```json
{
  "class": "Shadow",
  "ascendancy": "Assassin",
  "ascendancy_status": "PENDING_GGPK",
  "main_skill": "以太之刃",
  "build_file_dir": "Documents\\My Games\\Path of Exile 2\\BuildPlanner\\",
  "pob_code_length": 5120,
  "pob_code_paste_allowed": false,
  "note": "PoB 码长度 > 4096，禁贴聊天，请用文件或 pobb.in 链接分享。"
}
```

PoB 码长度 > 4096 时禁贴聊天，改用文件或 pobb.in 链接分享。

## 升华清单速查

- 0.5.5 已核实：8 个职业、23 个升华（戰士 3、女術者 3、女巫 4、傭兵 3、遊俠 2、僧侶 3、女獵人 3、德魯伊 2）。
- 1.0 新增（中立事实介绍，不预设选择）：暗影 Shadow 升华 Assassin / Infiltrator；決鬥者 Duelist 升华 Knight / Master-at-Arms；完整数值待 GGPK，标 `PENDING_GGPK`。
- 1.0 全职业：10 个职业、26 个升华（来源：1.0 综述，已核实总数；新增 4 个升华的完整数值未核实）。
- 各升华重要天赋见 [references/ascendancies.md](references/ascendancies.md)。

## 来源 / Credits

- 升华数据底本：POE2 全部升華（poe2db.tw，客户端 GGPK / RePoE 导出，版本 0.5.5），核实日期 2026-12-08；前 60 行已读，23 个升华、8 个职业。
- Build Planner 路径与用法：1.0 开季冲锋研究第 6 节（已核实，来源：mmoexp PoB2 指南）。
- PoB2：https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2/releases
- pobb.in：https://pobb.in/
- 天赋树在线模拟：https://poe2ref.com/passive-tree
