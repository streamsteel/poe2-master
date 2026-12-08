# Trade2 securable 一口价精简提炼

- 核实日期：2026-12-08（GitHub Contents API 只读核实）
- 来源：https://github.com/exilemoulei/pob4agents（GPL-3.0，见下节 License 说明）
- 提炼自：`~/workspace/poe2-agent/knowledge/moulei-pob4agents-复用分析.md`

## 已核实：Trade2 只走 securable 一口价

pob4agents 的 POE2 部分（`pob2`，TypeScript monorepo）交易走 Trade2，
锁定一口价（`securable`），禁密语。只给一口价购买链接，不走密语议价，
适合 Agent 直接给玩家出“买这件”的结论，减少摩擦。

POE1 的交易体系（官方交易站 API + 密语议价 + `trade_kernel.lua`）与
POE2 的 Trade2 + `securable` 是两套 API 和流程，不能照搬。

## 已核实：pob4agents 是什么（只借鉴思路，不抄代码）

- 一个仓库、两套物理隔离的 CLI：POE1 `pob`（Python + Lua）与 POE2 `pob2`
  （TypeScript monorepo），对应上游 PathOfBuilding / PathOfBuilding-PoE2。
- POE2 标注支持 0.5.5+，v0.1.7 起做 1.0 数据结构预适配；
  1.0 正式服 2026-12-11/12 才开，v0.1.10（2026-12-07）仍是开服前的预适配，
  不是开服后实测验证。**未核实** 1.0 开服后的实际兼容性。
- Skill 结构值得借鉴的写法：SKILL.md 只有红线 + 命令速查，细节分流到
  `references/*.md`；数字必须出自 PoB 输出、禁估算；查 2 次无建模就标
  `[PoB2未模拟]`；红字闸门（PoB2 不支持的词条先停闸确认）。

## 已核实：POESESSID 风险，不要学

仓库 README 教用户从浏览器 F12 → Cookie 里复制 `POESESSID` 发给 Agent。
**绝不让用户发 POESESSID**：POESESSID 就是账号凭证，泄露 = 账号被盗。
本 skill 的路线是公开链接导入（poe.ninja 角色链接、pobb.in、WeGame 分享链接）
+ 官方 OAuth（如果以后要做），不碰用户 Cookie。
POESESSID 只在用户自己本机、自己操作时用，不经过服务端 / 聊天记录。

## License 说明

pob4agents 仓库是 **GPL-3.0**。GPL-3.0 的 pob4agents 只借鉴思路，不抄代码：
抄它的代码、Skill 文本、references 进闭源 / 商业化项目会触发开源义务。
本 skill 只借鉴了思路（securable 一口价模式、红线 + references 分流、
`[PoB2未模拟]` 标签、红字闸门），未复制其代码或大段文本。

## 未核实

- 1.0 联赛名 `Conquerors of Wraeclast`：待开服核实；开服后以 ninja
  leagues 端点返回的第一个为准。
- Trade2 搜索 API 在 1.0 开服后的字段变化：payload 结构按 Trade2 公开格式，
  开服后以官网实际返回为准。
- P4A2 远程 MCP 服务与 1.0 的兼容性：未核实，本 skill 不依赖它。

## 示例 payload

见 `assets/trade-payload-example.json`。
