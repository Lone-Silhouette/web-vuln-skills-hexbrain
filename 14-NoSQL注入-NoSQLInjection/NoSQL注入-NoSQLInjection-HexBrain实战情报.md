# NoSQL注入 · HexBrain 实战情报

> 数据来源：HexBrain 本地库 `hexbrain.db`（HackerOne 公开披露快照，共 15,236 条报告、$5,039,453 赏金、1,811 条 CVE 中 1,781 条带 CISA KEV 标记）。
> 统计口径、已知脏字段与免责说明见合集根目录 [README.md](../README.md)；引用任何数字前请先用 `query_hexbrain.py` 复核。

## 同类报告规模

| 指标 | 数值 | 口径 |
|---|---|---|
| 同类公开报告 | 15 条 | 弱点字段或标题命中本技能关键词 |
| 累计赏金 | — | 同上 |
| 有赏金报告占比 | 0.0%（0 条） | 同上 |
| 单条平均赏金 | — | 仅计有赏金样本 |
| 涉及厂商 | 6 家 | 同上 |
| 上位类别报告 | 509 条 | SQLI（316） + INJ（193），类别口径，仅供横向对比 |

## 弱点分布（CWE 对齐，按报告数）

| # | 类别 | 弱点 | 报告数 | 累计赏金 |
|---|---|---|---|---|
| 1 | SQLI | NoSQL Injection | 1 | — |

## 高产出厂商（同类报告数 Top）

| # | 厂商 | 报告数 | 累计赏金 |
|---|---|---|---|
| 1 | Rocket.Chat | 7 | — |
| 2 | GitHub Security Lab | 3 | — |
| 3 | Node.js third-party modules | 2 | — |
| 4 | Bykea | 1 | — |
| 5 | Sifchain | 1 | — |
| 6 | X / xAI | 1 | — |

## 代表案例（同类，按赏金 Top）

| # | 报告 | 厂商 | 严重度 | 赏金 | 票数 | 标题 |
|---|---|---|---|---|---|---|
| 1 | [3687142](https://hackerone.com/reports/3687142) | Rocket.Chat | 低 | — | 49 | Unauthenticated reading of every file via livechat auth and predicting MongoDB ObjectId() |
| 2 | [3249406](https://hackerone.com/reports/3249406) | Bykea | 低 | — | 43 | MongoDB Query Logs & Schema Leak via Unauthenticated Endpoint |
| 3 | [2580062](https://hackerone.com/reports/2580062) | Rocket.Chat | 低 | — | 29 | NoSQL injection leaks visitor token and livechat messages |
| 4 | [1130721](https://hackerone.com/reports/1130721) | Rocket.Chat | 低 | — | 20 | Pre-Auth Blind NoSQL Injection leading to Remote Code Execution |
| 5 | [785243](https://hackerone.com/reports/785243) | X / xAI | 低 | — | 19 | Twitter Source Label allow 'mongolian vowel separator' U+180E (app name) |
| 6 | [3852135](https://hackerone.com/reports/3852135) | Rocket.Chat | 低 | — | 16 | DDP methods getThreadsList / getThreadMessages leaks private thread content to any authenticated |
| 7 | [1130874](https://hackerone.com/reports/1130874) | Rocket.Chat | 低 | — | 13 | Post-Auth Blind NoSQL Injection in the users.list API leads to Remote Code Execution |
| 8 | [386807](https://hackerone.com/reports/386807) | Node.js third-party modules | 低 | — | 12 | [flintcms] Account takeover due to blind MongoDB injection in password reset |
| 9 | [1757676](https://hackerone.com/reports/1757676) | Rocket.Chat | 低 | — | 11 | NoSQL injection in listEmojiCustom method call |
| 10 | [397445](https://hackerone.com/reports/397445) | Node.js third-party modules | 低 | — | 6 | [express-cart] Customer and admin email enumeration through MongoDB injection |

## 关联 CVE

HexBrain 的 1,811 条 CVE 中未检索到与本技能匹配的条目。该类风险更多来自应用自身实现，组件侧 N-day 检索请走 39 技能。

## 使用边界与复跑方式

- 这些是**已披露、已被厂商收单**的公开案例，用于选点、构造验证思路与判断厂商在意什么，不能推断目标一定存在同类问题。

- 赏金高低反映厂商定价与资产位置（主站 vs 边缘资产），**不等于严重度**；把「高赏金」直接写成「高危」是常见的报告退单原因。

- 复跑与下钻：

```bash

python query_hexbrain.py class SQLI --limit 20

python query_hexbrain.py weakness "nosql" --limit 20

python query_hexbrain.py cve "NoSQL" --limit 20

python query_hexbrain.py skill 14 --limit 20

```