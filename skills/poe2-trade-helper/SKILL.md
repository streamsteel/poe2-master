---
name: poe2-trade-helper
description: 用 POE2 官方 Trade2 一口价 securable 模式帮玩家买装备、查价、比价。Use when 玩家要按流派缺口买一件装备、对比同类装备价格，或确认某件传奇 / 稀有装当前一口价时。触发关键词：买装备、查价、比价、Trade2、一口价、securable、市集。只给一口价购买链接，不走密语议价；不碰账号凭证。
license: MIT
metadata:
  author: poe2-master contributors
  version: "1.0.0"
---

# poe2-trade-helper

只做一件事：按玩家给的物品名与价格区间，构造官方 Trade2 的 securable
（一口价）搜索 payload，给出可直接打开的一口价购买链接。只给一口价，
不走密语议价。

## 红线

- 红线：只走 Trade2 securable 一口价。不要教玩家发密语议价，不要替
  玩家联系卖家，不要碰任何交易外的账号操作。
- 事实 / 推演 / 推测 三层分开写：Trade2 返回的在售价是事实；“这件会
  降价”是推演；“开服后某底材会暴涨”是推测。推测一律标 未核实，
  绝不按推测建议玩家囤货。
- 绝不让用户发 POESESSID。本 skill 不需要任何凭证，构造 payload 不
  需要登录，也不要向用户索要凭证。
- 绝不教复制 / 无限刷等真 BUG 利用。不要教玩家利用交易漏洞或定价
  错位套利。
- GPL-3.0 的 pob4agents 只借鉴思路，不抄代码。本 skill 只借鉴了
  securable 一口价模式与红线写法，未复制其代码或大段文本。
- 不要把 0.5 / 0.5.5 的价格、路线、点法当 1.0 事实写；1.0 待验证的写
  PENDING_GGPK / 未核实。联赛名默认 Conquerors of Wraeclast，
  待开服核实，开服后以 ninja leagues 端点返回的第一个为准。
- 价格、词缀、DPS 等数字不确定的，标 [PoB2未模拟]，只列事实，不给结论。

## 步骤

1. 问清三要素：物品名（繁體中文）、价格区间（Divine）、是否只搜在线卖家。
2. 读 `references/trade2-securable.md`，确认 securable 模式与注意事项。
3. 跑 `scripts/trade_search.py` 生成 payload，输出 JSON。
4. 把 payload 对应的官网 trade2 搜索页链接给玩家，由玩家自己在官网
   下单；不要代玩家下单。
5. 比价时只比同一联赛、同一时间窗口的一口价，按低值做底线预期，
   不要拿峰值或单件天价当市场价。
6. 卖家无货、价格过期、下架，都如实报 未核实 / 已失效，不要编一个
   替代价。

## 示例

查神聖石一口价 0.9–1.1 Divine 的在线卖家：

```bash
python3 scripts/trade_search.py --name 神聖石 --min-price 0.9 --max-price 1.1 --online --print-url
```

查一件传奇匕首，不限价格：

```bash
python3 scripts/trade_search.py --name "傳奇匕首" --type 匕首
```

## 输出格式

脚本输出 JSON，例如：

```json
{
  "ok": true,
  "league": "Conquerors of Wraeclast",
  "mode": "securable（一口价）",
  "payload": {"query": {"name": "神聖石", "status": {"option": "online"}}, "sort": {"price": "asc"}},
  "trade2_search_api": "POST https://www.pathofexile.com/api/trade2/search/poe2/Conquerors of Wraeclast",
  "trade2_url": "https://www.pathofexile.com/trade2/search/poe2/Conquerors of Wraeclast"
}
```

参数错误退出码 1；payload 只生成、不提交，实际购买在官网完成。

## 来源 / Credits

- Trade2 官网：https://www.pathofexile.com/trade2/search/poe2/
- securable 模式提炼：`references/trade2-securable.md`（核实日期 2026-12-08）
- 示例 payload：`assets/trade-payload-example.json`
- 思路借鉴：exilemoulei/pob4agents（GPL-3.0，只借鉴思路，不抄代码）
