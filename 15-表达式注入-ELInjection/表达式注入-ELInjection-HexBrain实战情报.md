# 表达式注入 · HexBrain 实战情报

> 数据来源：HexBrain 本地库 `hexbrain.db`（HackerOne 公开披露快照，共 15,236 条报告、$5,039,453 赏金、1,811 条 CVE 中 1,781 条带 CISA KEV 标记）。
> 统计口径、已知脏字段与免责说明见合集根目录 [README.md](../README.md)；引用任何数字前请先用 `query_hexbrain.py` 复核。

## 同类报告规模

| 指标 | 数值 | 口径 |
|---|---|---|
| 同类公开报告 | 6 条 | 弱点字段或标题命中本技能关键词 |
| 累计赏金 | $8,700 | 同上 |
| 有赏金报告占比 | 66.7%（4 条） | 同上 |
| 单条平均赏金 | $2,175 | 仅计有赏金样本 |
| 涉及厂商 | 3 家 | 同上 |
| 上位类别报告 | 1,503 条 | INJ（193） + RCE（1,310），类别口径，仅供横向对比 |

## 上位类别弱点分布（库内无本技能的精确弱点条目，供参考）

| # | 类别 | 弱点 | 报告数 | 累计赏金 |
|---|---|---|---|---|
| 1 | RCE | Code Injection | 430 | $343,745 |
| 2 | RCE | Command Injection - Generic | 234 | $161,440 |
| 3 | INJ | CRLF Injection | 109 | $13,025 |
| 4 | INJ | Improper Input Validation | 76 | $29,382 |
| 5 | INJ | HTTP Request Smuggling | 72 | $96,565 |
| 6 | RCE | OS Command Injection | 68 | $53,087 |

## 高产出厂商（同类报告数 Top）

| # | 厂商 | 报告数 | 累计赏金 |
|---|---|---|---|
| 1 | GitHub Security Lab | 4 | $8,700 |
| 2 | U.S. Dept Of Defense | 1 | — |
| 3 | Zendesk | 1 | — |

## 代表案例（同类，按赏金 Top）

| # | 报告 | 厂商 | 严重度 | 赏金 | 票数 | 标题 |
|---|---|---|---|---|---|---|
| 1 | [896298](https://hackerone.com/reports/896298) | GitHub Security Lab | 高 | $2,300 | 13 | CodeQL query for SpEL injections |
| 2 | [894870](https://hackerone.com/reports/894870) | GitHub Security Lab | 高 | $2,300 | 4 | CodeQL query for MVEL injections |
| 3 | [917455](https://hackerone.com/reports/917455) | GitHub Security Lab | 高 | $2,300 | 2 | CodeQL query to detect OGNL injections |
| 4 | [1175842](https://hackerone.com/reports/1175842) | GitHub Security Lab | 高 | $1,800 | 4 | [Java] Query for detecting Jakarta Expression Language injections |
| 5 | [715949](https://hackerone.com/reports/715949) | U.S. Dept Of Defense | 低 | — | 37 | [HTA2] XXE on https://███ via SpellCheck Endpoint. |
| 6 | [116937](https://hackerone.com/reports/116937) | Zendesk | 低 | — | 1 | Chat History CSV Export Excel Injection Vulnerability |

## 关联 CVE（含 CISA KEV 在野利用标记）

| CVE | 产品 | 标题 | KEV | EPSS |
|---|---|---|---|---|
| [CVE-2018-14667](https://nvd.nist.gov/vuln/detail/CVE-2018-14667) | JBoss RichFaces Framework | Red Hat JBoss RichFaces Framework Expression Language Injection Vulnerability | 是 | — |
| [CVE-2021-26084](https://nvd.nist.gov/vuln/detail/CVE-2021-26084) | Confluence Server and Data Center | Atlassian Confluence Server and Data Center Object-Graph Navigation Language (OG | 是 | — |

## 使用边界与复跑方式

- 这些是**已披露、已被厂商收单**的公开案例，用于选点、构造验证思路与判断厂商在意什么，不能推断目标一定存在同类问题。

- 赏金高低反映厂商定价与资产位置（主站 vs 边缘资产），**不等于严重度**；把「高赏金」直接写成「高危」是常见的报告退单原因。

- 复跑与下钻：

```bash

python query_hexbrain.py class INJ --limit 20

python query_hexbrain.py weakness "expression language" --limit 20

python query_hexbrain.py cve "Expression Language" --limit 20

python query_hexbrain.py skill 15 --limit 20

```