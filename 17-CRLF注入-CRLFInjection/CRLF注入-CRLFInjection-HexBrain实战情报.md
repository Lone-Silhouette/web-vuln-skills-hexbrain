# CRLF注入 · HexBrain 实战情报

> 数据来源：HexBrain 本地库 `hexbrain.db`（HackerOne 公开披露快照，共 15,236 条报告、$5,039,453 赏金、1,811 条 CVE 中 1,781 条带 CISA KEV 标记）。
> 统计口径、已知脏字段与免责说明见合集根目录 [README.md](../README.md)；引用任何数字前请先用 `query_hexbrain.py` 复核。

## 同类报告规模

| 指标 | 数值 | 口径 |
|---|---|---|
| 同类公开报告 | 185 条 | 弱点字段或标题命中本技能关键词 |
| 累计赏金 | $22,644 | 同上 |
| 有赏金报告占比 | 18.4%（34 条） | 同上 |
| 单条平均赏金 | $666 | 仅计有赏金样本 |
| 涉及厂商 | 70 家 | 同上 |
| 上位类别报告 | 193 条 | INJ（193），类别口径，仅供横向对比 |

## 弱点分布（CWE 对齐，按报告数）

| # | 类别 | 弱点 | 报告数 | 累计赏金 |
|---|---|---|---|---|
| 1 | INJ | CRLF Injection | 109 | $13,025 |
| 2 | INJ | HTTP Response Splitting | 20 | $5,900 |
| 3 | INJ | Improper Neutralization of HTTP Headers for Scripting Syntax | 4 | $1,000 |

## 高产出厂商（同类报告数 Top）

| # | 厂商 | 报告数 | 累计赏金 |
|---|---|---|---|
| 1 | curl | 37 | — |
| 2 | Mail.ru | 22 | $410 |
| 3 | Internet Bug Bounty | 9 | $4,700 |
| 4 | Nextcloud | 7 | $100 |
| 5 | Ruby | 6 | $1 |
| 6 | New Relic | 5 | $500 |
| 7 | X / xAI | 5 | $1,680 |
| 8 | Starbucks | 4 | $1 |

## 代表案例（同类，按赏金 Top）

| # | 报告 | 厂商 | 严重度 | 赏金 | 票数 | 标题 |
|---|---|---|---|---|---|---|
| 1 | [1200647](https://hackerone.com/reports/1200647) | Aiven Ltd | 严重 | $5,000 | 72 | Grafana RCE via SMTP server parameter injection |
| 2 | [2585373](https://hackerone.com/reports/2585373) | Internet Bug Bounty | 高 | $2,600 | 19 | moderate: Apache HTTP Server: HTTP response splitting (CVE-2023-38709) |
| 3 | [197279](https://hackerone.com/reports/197279) | Airbnb | 高 | $2,500 | 37 | [m.airbnb.com] CRLF Injection |
| 4 | [1401159](https://hackerone.com/reports/1401159) | GitHub Security Lab | 高 | $1,800 | 3 | [Python]: CWE-079: HTTP Header injection |
| 5 | [191380](https://hackerone.com/reports/191380) | X / xAI | 高 | $1,680 | 32 | CRLF and XSS stored on ton.twitter.com |
| 6 | [761222](https://hackerone.com/reports/761222) | GitHub Security Lab | 高 | $1,500 | 14 | Netty HTTP Response Splitting (CRLF Injection) due to disabled header validation |
| 7 | [590020](https://hackerone.com/reports/590020) | Internet Bug Bounty | 中 | $1,000 | 341 | CRLF Injection in urllib |
| 8 | [977851](https://hackerone.com/reports/977851) | Shopify | 中 | $1,000 | 67 | Cache poisoning via X-Forwarded-Host in www.shopify.com/partners/blog |
| 9 | [2279572](https://hackerone.com/reports/2279572) | Shopify | 中 | $800 | 136 | HTTP Response Header Injection in shopify/pitchfork + Rack 3 |
| 10 | [1878489](https://hackerone.com/reports/1878489) | Internet Bug Bounty | 中 | $600 | 10 | CRLF Injection in Nodejs ‘undici’ via host |

## 关联 CVE

HexBrain 的 1,811 条 CVE 中未检索到与本技能匹配的条目。该类风险更多来自应用自身实现，组件侧 N-day 检索请走 39 技能。

## 使用边界与复跑方式

- 这些是**已披露、已被厂商收单**的公开案例，用于选点、构造验证思路与判断厂商在意什么，不能推断目标一定存在同类问题。

- 赏金高低反映厂商定价与资产位置（主站 vs 边缘资产），**不等于严重度**；把「高赏金」直接写成「高危」是常见的报告退单原因。

- 复跑与下钻：

```bash

python query_hexbrain.py class INJ --limit 20

python query_hexbrain.py weakness "crlf injection" --limit 20

python query_hexbrain.py cve "CRLF" --limit 20

python query_hexbrain.py skill 17 --limit 20

```