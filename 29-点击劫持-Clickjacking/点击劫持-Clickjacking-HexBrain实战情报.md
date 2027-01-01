# 点击劫持 · HexBrain 实战情报

> 数据来源：HexBrain 本地库 `hexbrain.db`（HackerOne 公开披露快照，共 15,236 条报告、$5,039,453 赏金、1,811 条 CVE 中 1,781 条带 CISA KEV 标记）。
> 统计口径、已知脏字段与免责说明见合集根目录 [README.md](../README.md)；引用任何数字前请先用 `query_hexbrain.py` 复核。

## 同类报告规模

| 指标 | 数值 | 口径 |
|---|---|---|
| 同类公开报告 | 191 条 | 弱点字段或标题命中本技能关键词 |
| 累计赏金 | $10,772 | 同上 |
| 有赏金报告占比 | 14.1%（27 条） | 同上 |
| 单条平均赏金 | $399 | 仅计有赏金样本 |
| 涉及厂商 | 78 家 | 同上 |
| 上位类别报告 | 4,065 条 | OTHER（3,982） + CONF（83），类别口径，仅供横向对比 |

## 弱点分布（CWE 对齐，按报告数）

| # | 类别 | 弱点 | 报告数 | 累计赏金 |
|---|---|---|---|---|
| 1 | CONF | UI Redressing (Clickjacking) | 151 | $7,640 |

## 高产出厂商（同类报告数 Top）

| # | 厂商 | 报告数 | 累计赏金 |
|---|---|---|---|
| 1 | Mail.ru | 14 | $650 |
| 2 | Yelp | 11 | — |
| 3 | Legal Robot | 8 | — |
| 4 | Nextcloud | 8 | — |
| 5 | Sifchain | 7 | — |
| 6 | WordPress | 7 | — |
| 7 | Yahoo! | 7 | — |
| 8 | Coinbase | 6 | — |

## 代表案例（同类，按赏金 Top）

| # | 报告 | 厂商 | 严重度 | 赏金 | 票数 | 标题 |
|---|---|---|---|---|---|---|
| 1 | [662287](https://hackerone.com/reports/662287) | GitLab | 高 | $3,500 | 282 | Cross-site Scripting (XSS) - Stored in RDoc wiki pages |
| 2 | [1274695](https://hackerone.com/reports/1274695) | PortSwigger Web Security | 高 | $3,000 | 172 | RCE of Burp  Scanner / Crawler via Clickjacking |
| 3 | [591432](https://hackerone.com/reports/591432) | X / xAI | 中 | $1,120 | 144 | Twitter Periscope Clickjacking Vulnerability |
| 4 | [198622](https://hackerone.com/reports/198622) | X / xAI | 中 | $560 | 11 | Clickjacking Periscope.tv on Chrome |
| 5 | [1416612](https://hackerone.com/reports/1416612) | TikTok | 中 | $500 | 27 | Clickjacking Vulnerability Can Leads To Delete Developer APP |
| 6 | [1418857](https://hackerone.com/reports/1418857) | TikTok | 中 | $500 | 8 | Clickjacking Vulnerability In Whole Page Ads Tiktok |
| 7 | [34686](https://hackerone.com/reports/34686) | Mail.ru | 中 | $500 | 4 | Ошибка фильтрации |
| 8 | [97510](https://hackerone.com/reports/97510) | X / xAI | 中 | $280 | 1 | Following a User After Favoriting Actually Follows Another User (related to #95243) |
| 9 | [210354](https://hackerone.com/reports/210354) | Open-Xchange | 中 | $250 | 8 | RTLO character in file names |
| 10 | [2119892](https://hackerone.com/reports/2119892) | pixiv | 中 | $200 | 70 | clickjacing can lead to account takeover |

## 关联 CVE

HexBrain 的 1,811 条 CVE 中未检索到与本技能匹配的条目。该类风险更多来自应用自身实现，组件侧 N-day 检索请走 39 技能。

## 使用边界与复跑方式

- 这些是**已披露、已被厂商收单**的公开案例，用于选点、构造验证思路与判断厂商在意什么，不能推断目标一定存在同类问题。

- 赏金高低反映厂商定价与资产位置（主站 vs 边缘资产），**不等于严重度**；把「高赏金」直接写成「高危」是常见的报告退单原因。

- 复跑与下钻：

```bash

python query_hexbrain.py class OTHER --limit 20

python query_hexbrain.py weakness "ui redressing" --limit 20

python query_hexbrain.py cve "Clickjack" --limit 20

python query_hexbrain.py skill 29 --limit 20

```