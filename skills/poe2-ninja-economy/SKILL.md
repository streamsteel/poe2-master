---
name: poe2-ninja-economy
description: 用 poe.ninja 官方经济 API 查 POE2 通货与传奇装备价格，并同步到本地 sqlite 做开季价格基线。Use when 玩家要查神聖石、崇高石或传奇装备的当前市价，或做囤货比价、开服后价格基线核对时。触发关键词：ninja、价格、市价、汇率、神聖石价格、联赛价格、经济 API、查价。只调公开经济端点，不碰 builds 内部 API；本地缓存 5 分钟，每小时同步一次。
license: MIT
metadata:
  author: poe2-master contributors
  version: "1.0.0"
---

# poe2-ninja-economy

只做一件事：调 ninja 官方公开的经济 API，查 POE2 的通货与物品价格，
同步进本地 sqlite。1.0 联赛名以开服时 leagues 端点返回的第一个为准，
不要硬编码旧赛季名。

## 红线

- 红线：只调 ninja 官方公开的经济端点（leagues、exchange overview、
  stash item overview）。builds / profiles 及其他非经济端点是官方明确
  不开放的内部接口，绝不直调、绝不绕过玩家隐私设置。
- 事实 / 推演 / 推测 三层分开写：API 实测返回的是事实；价格走势判断是
  推演；“某币种会涨”是推测。推测一律标 未核实，绝不把推测当事实用。
- 离线或 API 失败时报错，不编数字。没有返回的价格就是 未核实，不要
  用 0.5 / 0.5.5 的旧价格填。
- 绝不让用户发 POESESSID。本 skill 不需要任何凭证，也不要向用户索要。
- 绝不教复制 / 无限刷等真 BUG 利用。价格异常先怀疑数据口径，不要教
  玩家利用漏洞套利。
- GPL-3.0 的 pob4agents 只借鉴思路，不抄代码。本 skill 未复制其代码或
  大段文本。
- 不要把 0.5 / 0.5.5 的价格、路线、点法当 1.0 事实写；1.0 待验证的写
  PENDING_GGPK / 未核实。
- 数字不确定的机制、未建模的词条，标 [PoB2未模拟]，只列事实，不给结论。

## 步骤

1. 读 `references/ninja-economy-api.md`，确认端点与使用规则。
2. 先调 leagues 端点，取返回的第一个联赛名作为当前联赛。
3. 调 exchange overview 查通货价（默认 `type=Currency`），或调 stash
   item overview 查传奇价；type 列表见 `assets/ninja-endpoints.json`。
4. 本地缓存 5 分钟；POE2 约每小时刷新一次，每小时同步一次进 sqlite
   即可，轮询更快是浪费。
5. 空结果（`lines: []`）是正常情况，先按联赛逐个验证，不要默认有数据。
6. 输出只报实测返回的数字，并注明联赛、type 与同步时间。

## 示例

查当前联赛的神聖石兑换价并写入 sqlite：

```bash
python3 scripts/ninja_sync.py --type Currency --db ninja-economy.sqlite
```

只列已知 type，不请求：

```bash
python3 scripts/ninja_sync.py --list-types
```

指定联赛查传奇武器价：

```bash
python3 scripts/ninja_sync.py --league Standard --type UniqueWeapons
```

## 输出格式

脚本输出 JSON，例如：

```json
{
  "ok": true,
  "league": "Conquerors of Wraeclast",
  "type": "Currency",
  "lines": 42,
  "cached": false,
  "db": "ninja-economy.sqlite",
  "fetched_at": 1765160000
}
```

失败时 `ok: false` + `error` 原因，退出码 2（网络失败）或 3（写入失败），
绝不输出编造的价格。

## 来源 / Credits

- ninja 官方 API 文档：https://poe.ninja/docs/api
- 提炼来源：`references/ninja-economy-api.md`（核实日期 2026-12-08）
- 端点与 type 列表：`assets/ninja-endpoints.json`
- 思路借鉴：exilemoulei/pob4agents（GPL-3.0，只借鉴思路，不抄代码）
