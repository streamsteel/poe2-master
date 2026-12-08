---
name: poe2-filter-regex
description: 管理 POE2 的 Neversink 物品过滤器与仓库搜索正则：拼出开季常用总正则并校验 250 字符上限、查 Neversink GitHub Releases 看 1.0 版是否发布、按三种安装方式把 .filter 文件装到正确路径。Use when 用户说过滤器、Neversink、FilterBlade、正则、仓库搜索、开季扫货、异界石怎么筛，或开服前要装过滤器、要一条能直接粘贴的搜索串时。触发关键词：过滤器、Neversink、FilterBlade、正则、regex、扫货、异界石、.filter。
license: MIT
metadata:
  author: poe2-master contributors
  version: "1.0.0"
---

# poe2-filter-regex — Neversink 过滤器 + 正则

只做一件事：让玩家开服当天就能用上正确的过滤器与搜索正则，不用手写长串、不用猜安装路径。

## 红线

- **红线**：版本号、发布状态、字符上限只写核实过的；查不到就写 **未核实**，不编数字、不编链接。
- 每次输出必须做 **事实 / 推演 / 推测** 三层划分；推测标 `[推测，未证实]`，不进正式结论。
- 查不到的数字标 `[PoB2未模拟]` 不适用本 skill；本 skill 的等价做法是：查不到的发布状态写“**未核实**”，不猜测。
- **绝不让用户发 POESESSID**：那是账号凭证，任何情况下都不要索取、不要代填、不要写入文件。
- **绝不教复制 / 无限刷等真 BUG 利用**：本 skill 只处理过滤器与搜索正则，不涉及任何游戏机制利用。
- **GPL-3.0 的 pob4agents 只借鉴思路，不抄代码**：代码一律自己写。
- 不要把 0.5 / 0.5.5 的过滤器版本、正则串、价格当 1.0 事实写；1.0 待验证的写 `PENDING_GGPK` 或 **未核实**。
- 搜索框字符上限说法有冲突（250 vs 50），以 250 为准、超了就删词缀；1.0 是否改动**未核实**。

## 触发条件

- 用户说“过滤器怎么装 / Neversink 1.0 版出了吗 / FilterBlade 怎么用”。
- 用户说“给我一条正则 / 仓库怎么搜 / 异界石怎么筛”。
- 开服前准备清单里走到过滤器与正则这一步。

## 步骤

1. **查 1.0 版发布状态**：`python3 scripts/filter_update.py` 查 NeverSinkDev/NeverSink-Filter-for-PoE2 Releases；离线或查不到就报错，不编数。1.0 版是否发布见 [references/filter-install.md](references/filter-install.md)。
2. **拼总正则**：`python3 scripts/regex_build.py` 从 [assets/master-regex.txt](assets/master-regex.txt) 的片段拼总正则，并校验 <= 250 字符；超了自动提示删哪些片段。
3. **选安装方式**：三选一，见 [assets/filter-install.json](assets/filter-install.json)——Follow 榜单（最省事，自动更新，不可编辑）、FilterBlade 导出（推荐，可定制）、手动下载（放正确路径，不自动更新）。
4. **放对路径**：手动安装时 `.filter` 文件放 `Documents\My Games\Path of Exile 2` 根目录，不要放子文件夹，尤其不要放 `onlinefilters` 文件夹；OneDrive 移动过 Documents 的在 `OneDrive\Documents\My Games\Path of Exile 2`；Steam Deck / Linux 在 `steamapps/compatdata/2694490/pfx/drive_c/users/steamuser/My Documents/My Games/Path of Exile 2`。
5. **游戏内启用**：Esc → Options → Game → Filters 选择；Follow 榜单方式需重启游戏生效。
6. **选严格度**：7 档 Soft → Very Strict；开荒从 Regular 或 Semi-Strict 起手，掉落太吵再往上加。

## 示例

```bash
# 拼总正则并校验长度
python3 scripts/regex_build.py

# 只拼防御扫货片段
python3 scripts/regex_build.py --parts defense

# 查 Neversink 1.0 版 Releases
python3 scripts/filter_update.py
python3 scripts/filter_update.py --repo NeverSinkDev/NeverSink-PoE2litefilter
```

## 输出格式

正则输出示例：

```
总正则（87 字符，<= 250 通过）：
\+\d+..(大生|[力全])|動速|附加|物理.*%|技|品質

片段说明：
- 防御扫货：最大生命 / 能量护盾 / 抗性
- 来源：任务给定的开季常用串；250 字符上限待 1.0 核实
```

过滤器状态输出示例：

```
Neversink-Filter-for-PoE2 最新 Release：vX.Y.Z（发布时间 ____）
1.0 适配：已发布 / 未核实
下载链接：____（查不到时写“未核实”，不编链接）
```

## 正则机制速查

- 正则只在**仓库页和商人窗口**（以及天赋树 / Atlas 树搜索框）生效；按 Ctrl+F 打开搜索框。
- 语法：`|` = 或；`!` = 排除（要单独成段）；空格分隔多个独立搜索块；大小写不敏感；逐行匹配。
- 常用串见 [references/regex-guide.md](references/regex-guide.md)；珠宝词缀组合太多，不要抄死字符串，用生成器现场生成：https://poe2regex.app/、https://poe2ref.com/regex。

## 来源 / Credits

- 研究底本：POE2 1.0 开季冲锋研究第 3 节（正则）、第 4 节（Neversink 过滤器），核实日期 2026-12-08。
- Neversink GitHub：https://github.com/NeverSinkDev/NeverSink-Filter-for-PoE2
- Lite 版 Releases：https://github.com/NeverSinkDev/NeverSink-PoE2litefilter/releases/latest
- FilterBlade：https://filterblade.xyz
- 官网榜单订阅页：https://www.pathofexile.com/account/view-profile/NeverSink-3349/item-filters
- 正则生成器：https://poe2regex.app/、https://poe2ref.com/regex
