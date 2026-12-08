# Neversink 过滤器安装（精简提炼）

- 来源：POE2 1.0 开季冲锋研究第 4 节，核实日期 2026-12-08。
- 状态：链接与安装路径**已核实**；1.0 版过滤器是否发布**未核实**，开服前用 `scripts/filter_update.py` 再查 GitHub Releases。

## 链接（已核实）

| 入口 | 链接 | 说明 |
|---|---|---|
| GitHub 项目（主） | https://github.com/NeverSinkDev/NeverSink-Filter-for-PoE2 | NeverSink 官方 README 原文出处；过滤器本体仓库 |
| 最新 Release 下载 | https://github.com/NeverSinkDev/NeverSink-PoE2litefilter/releases/latest | README 原文给出的 lite 版最新 Release 链接 |
| FilterBlade 定制站 | https://filterblade.xyz | 定制、预览、导出；Sync Auto 是付费功能 |
| 官网过滤器榜单订阅页 | https://www.pathofexile.com/account/view-profile/NeverSink-3349/item-filters | Follow 后自动更新，重启游戏生效；不可编辑、不可用样式 |

## 安装（三选一，已核实）

1. **Follow 榜单（最省事）**：打开上面官网订阅页 → Follow 想用的严格度 → 重启游戏 → Esc → Options → Game → Filters 选择。自动更新，不能编辑。
2. **FilterBlade 导出（推荐）**：filterblade.xyz → 切到 Path of Exile 2 → Login with PoE → Auto-Adjust 选 build → 设严格度 → Export filter to PoE（或下载 .filter 文件）。
3. **手动下载**：GitHub Releases 下 `.filter` 文件 → 放到 `Documents\My Games\Path of Exile 2` **根目录**（不要放子文件夹，尤其不要放 `onlinefilters` 文件夹；Documents 被 OneDrive 移动过的话在 `OneDrive\Documents\My Games\Path of Exile 2`；Steam Deck / Linux 在 `steamapps/compatdata/2694490/pfx/drive_c/users/steamuser/My Documents/My Games/Path of Exile 2`）→ 游戏内 Esc → Options → Game → Filters 选择。手动文件**不自动更新**，每赛季至少重下一次。

三种方式的机器可读版见 [assets/filter-install.json](../assets/filter-install.json)。

## 严格度与更新

- 7 档：Soft → Very Strict；新手 / 开荒从 **Regular 或 Semi-Strict** 起手，掉落太吵再往上加。
- 更新节奏（README 原文）：每个新赛季开始前 4–6 小时更新；之后每几周更新；开服后 7–14 天会再推一版跟经济走。
- **1.0 版状态：未核实。** 截至 2026-12-01 的指南称 GGG 未发 1.0 过滤器信息、未见 NeverSink 关于 1.0 的表态。开服前必须再查 GitHub Releases 有无 1.0 版。
- 主机（PS5 / Xbox）：不能放文件，只能用 Follow 或 FilterBlade Sync；FilterBlade 称无主机下载支持。

## 其他过滤器（只列名，不展开，等开服后再更新）

- Filter of the Wandering Path（社区，更激进隐藏）
- Greengroove's Filter（速刷向）
- 官方内置 Lite 过滤器（游戏自带，最基础，不用下载）
