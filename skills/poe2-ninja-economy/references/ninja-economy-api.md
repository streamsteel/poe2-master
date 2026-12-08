# ninja 经济 API 精简提炼

- 核实日期：2026-12-08（实测 + 官方文档）
- 来源：https://poe.ninja/docs/api
- 提炼自：`~/workspace/poe2-agent/knowledge/ninja-poedb-api-mcp.md`

## 已核实：官方只公开经济 API

ninja 官方文档明确：公开的只有 economy overview endpoints，覆盖 POE1 和 POE2
的经济定价。POE2 可用端点（2026-12-08 实测通）：

| 端点 | 说明 |
|---|---|
| `GET /poe2/api/economy/leagues` | 联赛列表，第一个是当前赛季。实测返回 `Forbidden Rites`、`Runes of Aldur`、`Standard` 等 |
| `GET /poe2/api/economy/exchange/current/overview?league={league}&type={type}` | 货币兑换价。实测 `league=Standard&type=Currency` 通，`primary=divine` |
| `GET /poe2/api/economy/stash/current/item/overview?league={league}&type={type}` | 仓库定价，POE2 type 如 `UniqueWeapons` / `UniqueArmours` / `UniqueAccessories` / `UniqueFlasks` / `UniqueCharms` / `UniqueJewels` |

## 已核实：空结果是正常情况

实测 `Standard + UniqueWeapons` 返回 `lines: []`。不要默认它一定有数据，
先按联赛逐个验证。

## 已核实：使用规则（官方原话要点）

- 无版本、无 SLA、无保证，随时可能变；“supported”意思是允许用，不是稳定承诺。
- 响应 HTTP 缓存约 5 分钟（ETag），POE1 约 15 分钟刷新、POE2 约每小时刷新，
  轮询比几分钟更快是浪费。
- 必须带能识别应用 + 联系方式的 User-Agent。
- 桌面 / 客户端应用不要让每个用户直调，要走自己的后端代理、缓存、控量。
- 不要用它直接复制整个 ninja 站。

## 已核实：builds / profiles 官方明确不开放

官方文档原话：builds / profiles API，及每其他非经济端点（character、
Path of Building、authentication），都是内部接口，未公开、无支持、不供
第三方使用，随时可能变。

不开放的两个原因：1）比经济数据重得多，超载会直接影响网站运行；
2）很多玩家会隐藏角色 / 设私密，直接提供会绕过隐私选择。
行为不端或过度调用经济端点的客户端会被封。

结论：不要把核心建立在直接调 ninja builds API 上。能调通不代表能用，
量一上来就可能被封，而且随时会变。

## 未核实

- 1.0 新赛季 `Conquerors of Wraeclast` 的联赛名：以开服时
  `GET /poe2/api/economy/leagues` 返回的第一个为准，不要硬编码旧赛季名。
- 社区 MCP（poe2brain、POEMCP、poe2-mcp 等）是否已更新到 1.0 数据：
  截至 2026-12-08 未逐个验证，1.0 上线后要逐个验证。
- poedb 没有通用公开 API：唯一公开的是 PoB 分享的两个接口
  `GET /pob/:id/raw` 与 `POST /pob/api/gen`（来源：https://poedb.tw/us/PathOfBuilding）。
  想查技能 / 物品 / 天赋静态数据，没有 `api.poedb.tw/search` 这类接口。

## 完整端点与 type 列表

见 `assets/ninja-endpoints.json`。
