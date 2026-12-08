---
name: poe2-knowledge-sync
description: 每天同步 POE2 公开攻略与行情来源并写入本地 sqlite 知识库：检查 devilcatpoe.com 与 poe.ninja 等源是否可达，记录主播与攻略站的新内容，去重后入库，不放云端。Use when 用户说每日同步、更新知识库、devilcatpoe 更新了、ninja 价格、主播在玩什么，或每天定时跑一次同步任务时。触发关键词：同步、sync、知识库、devilcatpoe、ninja、主播、每日更新。
license: MIT
metadata:
  author: poe2-master contributors
  version: "1.0.0"
---

# poe2-knowledge-sync — 每日同步

只做一件事：每天检查公开来源是否可达、有无新内容，去重后写入本地 sqlite，不放云端。

## 红线

- **红线**：只同步公开来源；入库内容必须标注来源、作者、版本与核实状态，**未核实**的内容不进正式结论。
- 每次输出必须做 **事实 / 推演 / 推测** 三层划分；推测标 `[推测，未证实]`，不进正式结论。
- 查不到的数字标 `[PoB2未模拟]` 不适用本 skill；本 skill 的等价做法是：查不到的来源状态写“**未核实**”，不编数字、不编链接。
- **绝不让用户发 POESESSID**：那是账号凭证，任何情况下都不要索取、不要代填、不要写入数据库。
- **绝不教复制 / 无限刷等真 BUG 利用**：本 skill 只同步公开攻略与行情，不涉及任何游戏机制利用。
- **GPL-3.0 的 pob4agents 只借鉴思路，不抄代码**：代码一律自己写。
- 不要把 0.5 / 0.5.5 的价格、路线、点法当 1.0 事实写；1.0 待验证的写 `PENDING_GGPK` 或 **未核实**；不同作者 / 版本的打法不要混成一条，引用时标注作者和版本。
- 数据只写本地 sqlite，不放云端；不同步、不存储任何账号凭证与私人信息。

## 触发条件

- 用户说“同步一下 / 今天有什么更新 / 知识库更新了吗”。
- 每日定时任务跑同步。
- ninja 价格异动或主播有新视频时，提醒复核。

## 步骤

1. **读源清单**：源与频率见 [assets/sync-sources.json](assets/sync-sources.json)。
2. **检查可达性**：`python3 scripts/sync_sources.py` 对每个源发 HEAD/GET 请求，记录状态码与耗时；离线或超时记为失败，不编数。
3. **去重入库**：按 `source + url` 去重，已入库的跳过；新条目写入本地 sqlite（默认 `knowledge.db`，可用 `--db` 指定）。
4. **输出 JSON**：打印本次检查结果（源、状态、新增条数、跳过条数），供定时任务与人工复核。
5. **人工复核**：devilcatpoe.com 的内容多为 0.5 / 0.5.5，1.0 上线后要按新版本复核；粉丝 AI 整理站的内容要与游戏内、poe.ninja、poedb.tw、PoB 交叉核对后再进正式结论。
6. **主播只看标题与剪辑**：Twitch / Bilibili / YouTube 主播每天看一次，只看标题 + VOD 剪辑 + 弹幕高频词，不要看完整直播。

## 示例

```bash
# 检查全部源并写入默认数据库
python3 scripts/sync_sources.py

# 指定数据库与本次新增条目（演示用 URL 列表）
python3 scripts/sync_sources.py --db ~/workspace/poe2-agent/knowledge.db \
  --add https://devilcatpoe.com/ https://poe.ninja/poe2/economy

# 只检查可达性，不入库
python3 scripts/sync_sources.py --check-only
```

## 输出格式

```json
{
  "checked_at": "2026-12-08T11:00:00+08:00",
  "sources": [
    {"name": "devilcatpoe", "url": "https://devilcatpoe.com/", "status": "ok", "http": 200}
  ],
  "added": 2,
  "skipped_duplicate": 0,
  "failed": []
}
```

失败的源进 `failed` 列表并写明原因；不要把失败写成成功。

## 来源速查

| 源 | 用途 | 频率 |
|---|---|---|
| devilcatpoe.com | 中文攻略站：拓荒 / 流派 / 装备制作 / 机制解析 / 联盟机制 | 每天一次 |
| poe.ninja 经济 | 通貨 / 暗金价格走势，价格来自 GGG 每小时给的 Currency Exchange 数据，延迟 ≤1 小时 | 每小时一次（缓存约 5 分钟，不要高频轮询） |
| Bilibili / YouTube / Twitch 主播 | 高手进度、出装、实测视频 | 每天一次 |
| poe2db.tw | 数据库最终确认源：物品词缀、技能宝石、天赋树、任务、1.0 PN | 有新版本时 |

详情见 [references/sources.md](references/sources.md)。

## 来源 / Credits

- devilcatpoe.com：https://devilcatpoe.com/ — 恶魔猫粉丝用 AI 做的中文攻略站，非官方；公开来源引用。
- 公开视频攻略来源：DevilCat / 小吉《從0開始到灰燼仲裁者解說 神諭者狼人噴油龍 5小時44分Run》，https://www.youtube.com/watch?v=tHKRtXxqSKI。
- poe.ninja：https://poe.ninja/poe2/economy，API 文档 https://poe.ninja/docs/api。
- poedb / poe2db：https://poe2db.tw/us。
- 源清单底本：devilcatpoe 数据源记录（2026-12-08 核实）与 1.0 开季冲锋研究第 5 节。
