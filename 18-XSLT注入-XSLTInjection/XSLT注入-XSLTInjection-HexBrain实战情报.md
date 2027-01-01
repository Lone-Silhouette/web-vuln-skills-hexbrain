# XSLT注入 · HexBrain 实战情报

> 数据来源：HexBrain 本地库 `hexbrain.db`（HackerOne 公开披露快照，共 15,236 条报告、$5,039,453 赏金、1,811 条 CVE 中 1,781 条带 CISA KEV 标记）。
> 统计口径、已知脏字段与免责说明见合集根目录 [README.md](../README.md)；引用任何数字前请先用 `query_hexbrain.py` 复核。

## 同类报告规模

| 指标 | 数值 | 口径 |
|---|---|---|
| 同类公开报告 | 5 条 | 弱点字段或标题命中本技能关键词 |
| 累计赏金 | $3,600 | 同上 |
| 有赏金报告占比 | 40.0%（2 条） | 同上 |
| 单条平均赏金 | $1,800 | 仅计有赏金样本 |
| 涉及厂商 | 2 家 | 同上 |
| 上位类别报告 | 193 条 | INJ（193），类别口径，仅供横向对比 |

## 上位类别弱点分布（库内无本技能的精确弱点条目，供参考）

| # | 类别 | 弱点 | 报告数 | 累计赏金 |
|---|---|---|---|---|
| 1 | INJ | CRLF Injection | 109 | $13,025 |
| 2 | INJ | Improper Input Validation | 76 | $29,382 |
| 3 | INJ | HTTP Request Smuggling | 72 | $96,565 |
| 4 | INJ | XML External Entities (XXE) | 43 | $14,600 |
| 5 | INJ | Resource Injection | 35 | $11,410 |
| 6 | INJ | HTTP Response Splitting | 20 | $5,900 |

## 高产出厂商（同类报告数 Top）

| # | 厂商 | 报告数 | 累计赏金 |
|---|---|---|---|
| 1 | GitHub Security Lab | 3 | $3,600 |
| 2 | Yahoo! | 2 | — |

## 代表案例（同类，按赏金 Top）

| # | 报告 | 厂商 | 严重度 | 赏金 | 票数 | 标题 |
|---|---|---|---|---|---|---|
| 1 | [852316](https://hackerone.com/reports/852316) | GitHub Security Lab | 高 | $1,800 | 4 | Go/CWE-643: XPath Injection Query in Go |
| 2 | [974368](https://hackerone.com/reports/974368) | GitHub Security Lab | 高 | $1,800 | 1 | CodeQL query to detect XSLT injections |
| 3 | [19678](https://hackerone.com/reports/19678) | Yahoo! | 低 | — | 35 | Read arbitrary ASCII files on YQL backend servers via XSLT unparsed-entity-uri() and parameter e |
| 4 | [19677](https://hackerone.com/reports/19677) | Yahoo! | 低 | — | 34 | Read arbitrary XML files on YQL backend servers via XSLT document() |
| 5 | [824925](https://hackerone.com/reports/824925) | GitHub Security Lab | 低 | — | 4 | XPath Injection query in java |

## 关联 CVE

HexBrain 的 1,811 条 CVE 中未检索到与本技能匹配的条目。该类风险更多来自应用自身实现，组件侧 N-day 检索请走 39 技能。

## 使用边界与复跑方式

- 这些是**已披露、已被厂商收单**的公开案例，用于选点、构造验证思路与判断厂商在意什么，不能推断目标一定存在同类问题。

- 赏金高低反映厂商定价与资产位置（主站 vs 边缘资产），**不等于严重度**；把「高赏金」直接写成「高危」是常见的报告退单原因。

- 复跑与下钻：

```bash

python query_hexbrain.py class INJ --limit 20

python query_hexbrain.py weakness "xslt" --limit 20

python query_hexbrain.py cve "XSLT" --limit 20

python query_hexbrain.py skill 18 --limit 20

```