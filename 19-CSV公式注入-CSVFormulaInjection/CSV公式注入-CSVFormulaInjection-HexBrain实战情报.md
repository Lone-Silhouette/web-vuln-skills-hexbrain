# CSV公式注入 · HexBrain 实战情报

> 数据来源：HexBrain 本地库 `hexbrain.db`（HackerOne 公开披露快照，共 15,236 条报告、$5,039,453 赏金、1,811 条 CVE 中 1,781 条带 CISA KEV 标记）。
> 统计口径、已知脏字段与免责说明见合集根目录 [README.md](../README.md)；引用任何数字前请先用 `query_hexbrain.py` 复核。

## 同类报告规模

| 指标 | 数值 | 口径 |
|---|---|---|
| 同类公开报告 | 52 条 | 弱点字段或标题命中本技能关键词 |
| 累计赏金 | $10,912 | 同上 |
| 有赏金报告占比 | 17.3%（9 条） | 同上 |
| 单条平均赏金 | $1,212 | 仅计有赏金样本 |
| 涉及厂商 | 32 家 | 同上 |
| 上位类别报告 | 4,175 条 | INJ（193） + OTHER（3,982），类别口径，仅供横向对比 |

## 弱点分布（CWE 对齐，按报告数）

| # | 类别 | 弱点 | 报告数 | 累计赏金 |
|---|---|---|---|---|
| 1 | INJ | Improper Neutralization of Formula Elements in a CSV File | 1 | — |

## 高产出厂商（同类报告数 Top）

| # | 厂商 | 报告数 | 累计赏金 |
|---|---|---|---|
| 1 | HackerOne | 9 | $500 |
| 2 | Ian Dunn | 5 | $50 |
| 3 | Shopify | 3 | — |
| 4 | Weblate | 3 | — |
| 5 | Zendesk | 3 | — |
| 6 | Automattic | 2 | — |
| 7 | Internet Bug Bounty | 2 | $500 |
| 8 | 1Password - Enterprise Password Manager | 1 | — |

## 代表案例（同类，按赏金 Top）

| # | 报告 | 厂商 | 严重度 | 赏金 | 票数 | 标题 |
|---|---|---|---|---|---|---|
| 1 | [1070835](https://hackerone.com/reports/1070835) | Valve | 严重 | $7,500 | 66 | CS:GO Server -> Client RCE through OOB access in CSVCMsg_SplitScreen + Info leak in HTTP downloa |
| 2 | [126109](https://hackerone.com/reports/126109) | Uber | 中 | $1,000 | 6 | CSV Injection in business.uber.com |
| 3 | [214022](https://hackerone.com/reports/214022) | Discourse | 中 | $512 | 45 | Admin Command Injection via username in user_archive ExportCsvFile |
| 4 | [2381253](https://hackerone.com/reports/2381253) | HackerOne | 中 | $500 | 111 | Ability to identify actual private from sandboxed programs using link hackerone.com/$handle/term |
| 5 | [1748961](https://hackerone.com/reports/1748961) | MetaMask | 中 | $500 | 40 | CSV Injection at https://assets-paris-demo.codefi.network/ |
| 6 | [167911](https://hackerone.com/reports/167911) | Internet Bug Bounty | 中 | $500 | 6 | integer overflow in fgetcsv caused heap corruption |
| 7 | [1661310](https://hackerone.com/reports/1661310) | Slack | 中 | $250 | 11 | CSV export/import functionality allows administrators to modify member and message content of a  |
| 8 | [137850](https://hackerone.com/reports/137850) | Pornhub | 中 | $100 | 8 | CSV Macro injection in Video Manager (CEMI) |
| 9 | [277525](https://hackerone.com/reports/277525) | Ian Dunn | 中 | $50 | 13 | Formula injection via CSV exports in WordCamp Talks plugin |
| 10 | [297478](https://hackerone.com/reports/297478) | GSA Bounty | 低 | — | 699 | SQL injection in https://labs.data.gov/dashboard/datagov/csv_to_json via User-agent |

## 关联 CVE

HexBrain 的 1,811 条 CVE 中未检索到与本技能匹配的条目。该类风险更多来自应用自身实现，组件侧 N-day 检索请走 39 技能。

## 使用边界与复跑方式

- 这些是**已披露、已被厂商收单**的公开案例，用于选点、构造验证思路与判断厂商在意什么，不能推断目标一定存在同类问题。

- 赏金高低反映厂商定价与资产位置（主站 vs 边缘资产），**不等于严重度**；把「高赏金」直接写成「高危」是常见的报告退单原因。

- 复跑与下钻：

```bash

python query_hexbrain.py class INJ --limit 20

python query_hexbrain.py weakness "formula elements in a csv" --limit 20

python query_hexbrain.py cve "CSV" --limit 20

python query_hexbrain.py skill 19 --limit 20

```