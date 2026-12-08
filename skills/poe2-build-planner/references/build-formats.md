# 天赋 / 装备模板格式（精简提炼）

- 来源：POE2 1.0 开季冲锋研究第 6 节，核实日期 2026-12-08。
- 状态：路径与用法**已核实**；1.0 的 `.build` 模板目前不存在，待 2026-12-11 预下载后制作。

## 游戏内 Build Planner（0.5 新增，官方功能）

- **文件格式**：`.build` 文件（从 Mobalytics 等 build 站下载）。
- **存放路径（已核实，来源：mmoexp PoB2 指南）**：`Documents\My Games\Path of Exile 2\BuildPlanner\` —— 把 `.build` 文件复制进这个文件夹。
- **游戏内用法**：进游戏 → 按 P 打开天赋树 → 点左上角 Build Planner 图标 → 下拉菜单选导入的 build → 天赋节点会**蓝色高亮**显示路线，照着点。
- **1.0 注意**：天赋树大改（暴击移出、插槽成簇、Duelist/Shadow 新区），0.5 的 `.build` 文件 1.0 很可能失效；开服后等作者更新再下。

## PoB2 导出码（社区标准）

- PoB2 里 File → Share → Copy code 得到一长串 base64 码，或 pobb.in 分享链接；别人导入时在 Import/Export 页粘贴 URL 或码。
- **PoB 码长度 > 4096 禁贴聊天**，改用文件或 pobb.in 链接分享；校验用 `scripts/build_template.py --check-pob-code`。
- 本地已验证：pob2 CLI（v0.1.10）可 load 导出的码算 DPS；云上 load URL 被拦，绕法是 `curl https://pobb.in/pob/<code>` 下原始码再 `pob2 load @文件`。

## 装备 / 天赋高亮模板

- **物品过滤器**：`.filter` 文件，见 poe2-filter-regex skill，路径 `Documents\My Games\Path of Exile 2` 根目录。
- **天赋树在线模拟**：poe2ref.com/passive-tree，点节点后 Copy share link，链接里带全部点法；也可导入 PoB 码（节点编号与 PoB 共享）。
- **模板通用流程**：玩家自选职业 / 升华 / 主技能 / 预算档位 → 生成放置清单 → PoB 三档验算 → 写清换装与换技能等级 → 配套过滤器。

## 工具链接

- Path of Building 2：https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2/releases
- pobb.in：https://pobb.in/
- PoE 2 Ref 天赋树：https://poe2ref.com/passive-tree
- PoBR（浏览器版 PoB）：https://github.com/ackness/pobr
