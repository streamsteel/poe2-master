# pob4agents 思路来源（只借鉴思路，不抄代码）

- 核实日期：2026-12-08，全部以 GitHub Contents API / git trees API 为准，只读，未运行仓库任何代码、未执行任何安装脚本
- 仓库：https://github.com/exilemoulei/pob4agents
- 作者：B站“流放降臨-某雷”，GitHub 账号 exilemoulei
- 描述：Path of Building for AI agents — import PoE builds via chat, run real PoB calcs, check PoEDB/Wiki, search trade & crafting
- Stars / Forks：286 / 26（2026-12-08 实测）
- License：**GPL-3.0**
- 状态：POE2 部分 v0.1.10（2026-12-07），1.0 支持是“已做预适配、待开服验证”，不要当成已验证

## 它是什么

一个仓库、两套物理隔离、可并存的 CLI：

- **`pob`（POE1）**：Python CLI，对应上游 PathOfBuildingCommunity/PathOfBuilding（POE1），版本 3.30。
- **`pob2`（POE2）**：纯 TypeScript monorepo，对应上游 PathOfBuildingCommunity/PathOfBuilding-PoE2，标注支持 PoE2 `0.5.5+`，v0.1.7 起做 1.0 数据结构适配。

Skill 位置（真实路径，任务一开始假设的 `skills/pob/` 路径不存在）：

- POE1：`poe1/cli/src/pob_cli/skill/SKILL.md`（name: `pob-poe1`）
- POE2：`poe2/skill/SKILL.md`（name: `pob-poe2`）

## 可借鉴的思路（不抄代码也能抄）

1. **Skill 的“红线 + references 分流”写法**：`pob2` 的 SKILL.md 只有 54 行、3926 字符，正文只放红线和命令速查，细节全在 `references/`。本项目三个 skill 照这个结构写，避免一个超大 SKILL.md。
2. **“实测唯一真源 + [PoB2未模拟]”标签**：DPS / EHP / 抗性 / 做装概率必须出自 `pob2`，禁估算、禁套 POE1；查 2 次无建模就标 `[PoB2未模拟]` 只列事实。这个防幻觉机制直接抄进本项目。
3. **红字闸门（RED-TEXT-GATE）**：POE2 的 `diagnose` 发现红字（PoB2 不支持的词条）先停闸确认，禁继续跑换装/市集。本项目 BOSS 前装备检查照搬：先报红字/未模拟项，再给建议。
4. **Trade2 `securable`（锁定一口价）模式**：只给一口价购买链接，不走密语议价，适合 Agent 自动给用户出“买这件”的结论，减少摩擦。
5. **WeGame / 国服导入思路**：国服 WeGame 分享链接免密导入、语言前缀 PoB 链接处理、中文词缀 SSOT 补丁，对做国服用户很有参考价值。
6. **更新/签名校验模式**：`bootstrap` + `update --check`、Ed25519 + SHA256、GitCode 国内源、断点续传、429 退避。知识库日更可以照这个模式做（只更新数据，不碰引擎）。
7. **POE1 Skill 红线写法**：所有数字必须出自 `pob` 输出、禁估算 XML；不确定机制用 `pob ground` / `pob data` / `pob research` 验证并标 `[PoB未模拟]` / `[待验证]`；>4096 字符的导出码禁贴聊天框；绝不打印 POESESSID。

## 不能复用的部分

- **整个 `pob`（POE1）CLI**：Python + Lua PoB1 引擎，机制全是 POE1 的——永恒珠宝、纹身、万神殿、盗贼、工艺台、丰收、猎首、法血等，POE2 没有这些，照搬会 hallucinate。POE1 的 skill 和 5 个 references 也一样不能用。
- **POE1 的 trade 体系**：官方交易站 API + 密语议价，POE2 是 Trade2 + `securable`，两套 API 和流程不同。
- **POE1 的 PoEDB 爬虫**：针对 POE1 页面结构，POE2 页面结构不同，且 POE2 部分作者自己都没做这块。
- **旧版 Python 实现**：`poe2/deprecated/oracle/` 已废弃，不要碰。
- **安装脚本**：`install.ps1` / `install.sh` 等（本次只读，未运行）。不应让用户跑 `irm ... | iex` / `curl ... | bash`，尤其不要在聊天里贴这类命令。

## POESESSID 风险（重点，不要学这个做法）

- 仓库 README 教用户从浏览器 F12 → Cookie 里复制 `POESESSID` 发给 Agent，配进环境变量：国际服 POE1 `POESESSID`、POE2 `POB2_POESESSID`，国服 POE1 `POE_CN_SESSID`、POE2 `POB2_CN_POESESSID`。
- Skill 里有防护：绝不打印 POESESSID，只用 `pob status` 查认证状态；MCP 端拒收 session cookie（`POE2-COOKIE-REJECTED`）。
- 本项目路线：**不要学这个做法。** POESESSID 就是账号凭证，泄露 = 账号被盗；让用户把凭证发聊天、存进 sqlite/明文环境变量，风险极高。公开链接导入（poe.ninja 角色链接、pobb.in、WeGame 分享链接）+ 官方 OAuth（如果以后要做），不碰用户 Cookie。

## License 注意

- 仓库是 **GPL-3.0**。抄它的代码、Skill 文本、references 进本项目，衍生作品也要 GPL-3.0 且开源；如果本项目打算闭源/商业化，**只能借鉴思路和架构，不能直接复制代码或大段文本**，或者就接受 GPL 开源。这一点在动手前要先定，不要先抄后补。
- 上游 PoB / PoB2、PobTools-zh 各自有自己的 license，同样要注意。

## P4A2 现状核实

- **没有独立公开仓库。** GitHub Search API 查 `P4A2` 无相关结果；作者公开仓库只有 3 个，没有 P4A2。
- **P4A2 是 pob4agents 内部的远程 MCP 服务名。** 证据在仓库内 `poe2/apps/mcp/README.md`：`POB2_MCP_SERVER_NAME` 默认值就是 `p4a2`，包名 `@pob4agents/pob2-mcp`，路径 `poe2/apps/mcp/`。仓库文件树里没有任何路径含 `p4a2`，说明它只是个服务名/代号，不是独立项目。
- **P4A2 是什么**：PoE2 远程 MCP 服务器（Stateless、多租户），9 个扁平 schema 工具：`poe2_import_build`、`poe2_diagnose_build`、`poe2_inspect_build`、`poe2_what_if`、`poe2_export_build`、`poe2_ground`、`poe2_craft_and_item`、`poe2_trade_and_regex`、`poe2_get_guide`。
- **“1.0 PN 预览”**：CHANGELOG v0.1.7 写明“PoE2 1.0 预备：core、analyzer、solvers、importers 全量适配 1.0 数据结构与武器基底名词”。但 1.0 正式服 2026-12-11/12 才开，v0.1.10（2026-12-07）仍是**开服前的预适配**，不是开服后实测验证。结论：1.0 支持是“已做预适配、待开服验证”，不要当成已验证。

## 未核实清单

| # | 事项 | 状态 |
|---|---|---|
| 1 | B站/YouTube 视频原话（P4A2 Web 版、1.0 PN 预览的具体说法） | 未核实视频原话，需要看原视频或问作者确认 |
| 2 | `poe2-pre-1.0` 分支与 main 的差异 | 未逐个提交核实 |
| 3 | 1.0 开服后的实际兼容性 | 待开服验证 |
