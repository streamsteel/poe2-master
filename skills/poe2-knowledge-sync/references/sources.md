# 同步来源说明（精简提炼）

- 来源：devilcatpoe 数据源记录 + 1.0 开季冲锋研究第 5 节，核实日期 2026-12-08。
- 状态：各源首页 / 页面存在**已核实**；内容版本（多为 0.5 / 0.5.5）须在 1.0 上线后复核。

## devilcatpoe.com

- 网址：https://devilcatpoe.com/
- 站名：流亡者典籍｜惡魔貓 DevilCat 貓黑聚集地
- 性质：恶魔猫粉丝用 AI 做的中文攻略站，非官方。
- 首页栏目（2026-12-08 实测）：拓荒 5 篇、流派攻略 15 篇、装备制作 11 篇、机制解析 3 篇、联盟机制 4 篇。
- 作者阵容：惡魔貓（典籍主编）、小吉（台湾竞速玩家，德鲁伊龙型态开荒作者）、原罪、我是阿凱喔（专职制作、交易）、十狂怒、摸斗、母湯、溫德里夫。
- 价值：拓荒全流程、流派 POB、做装赚钱（阿凱《0.5、0.5.5 賽季經濟分析》《做裝賺錢：市場與產品美化》）、通用过渡装做法。
- 注意事项：首页大部分内容标 0.5 / 0.5.5，只有少量 1.0 内容；1.0 上线后要按新版本复核。粉丝 AI 整理站，内容要与游戏内、poe.ninja、poedb.tw、PoB 交叉核对后再进本地 sqlite 知识库，不要直接当唯一真理。引用时标注作者和版本，不要把不同作者 / 版本的打法混成一条。

## poe.ninja

- 经济页：https://poe.ninja/poe2/economy；流派页：https://poe.ninja/poe2/builds
- API 文档：https://poe.ninja/docs/api
- 价格来自 GGG 每小时给的 Currency Exchange 数据，延迟 ≤1 小时；缓存约 5 分钟，不要高频轮询。
- ninja builds 是内部接口不开放；高手进度用 Twitch / Bilibili 主播实测 + PoB 分享链接代替。

## poedb / poe2db.tw

- https://poe2db.tw/us — 数据库最终确认源：物品词缀、技能宝石、天赋树、任务、1.0 PN（https://poe2db.tw/Version_1.0.0）。

## 公开视频攻略来源

- DevilCat / 小吉《從0開始到灰燼仲裁者解說 神諭者狼人噴油龍 5小時44分Run》：https://www.youtube.com/watch?v=tHKRtXxqSKI（2026-12-06 上传，公开视频攻略）。
- 该视频是 0.5.5 德鲁伊速通实操，路线与等级检查点可迁移，技能 / 天赋 / 武器线不可照抄到其他职业。

## 同步频率

见 [assets/sync-sources.json](../assets/sync-sources.json)。主播每天看一次，只看标题 + VOD 剪辑 + 弹幕高频词，不要看完整直播。

## 资源合集导航

- 5k-mirrors/awesome-poe-2 — https://github.com/5k-mirrors/awesome-poe-2 — POE2 资源合集，汇总各类工具、网站和攻略链接的导航清单，可作新来源发现的起点，但清单里的每一项仍需按本 skill 的核实口径单独验证后才能入库。来源：`knowledge/github-poe2-仓库清单.md`（2026-12-08 核实：70 stars）。License：CC0-1.0（2026-12-08 GitHub API 核实）。
