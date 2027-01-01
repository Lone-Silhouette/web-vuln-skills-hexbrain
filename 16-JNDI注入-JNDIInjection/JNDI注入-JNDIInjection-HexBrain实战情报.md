# JNDI注入 · HexBrain 实战情报

> 数据来源：HexBrain 本地库 `hexbrain.db`（HackerOne 公开披露快照，共 15,236 条报告、$5,039,453 赏金、1,811 条 CVE 中 1,781 条带 CISA KEV 标记）。
> 统计口径、已知脏字段与免责说明见合集根目录 [README.md](../README.md)；引用任何数字前请先用 `query_hexbrain.py` 复核。

## 同类报告规模

| 指标 | 数值 | 口径 |
|---|---|---|
| 同类公开报告 | 8 条 | 弱点字段或标题命中本技能关键词 |
| 累计赏金 | $7,300 | 同上 |
| 有赏金报告占比 | 25.0%（2 条） | 同上 |
| 单条平均赏金 | $3,650 | 仅计有赏金样本 |
| 涉及厂商 | 5 家 | 同上 |
| 上位类别报告 | 1,503 条 | RCE（1,310） + INJ（193），类别口径，仅供横向对比 |

## 弱点分布（CWE 对齐，按报告数）

| # | 类别 | 弱点 | 报告数 | 累计赏金 |
|---|---|---|---|---|
| 1 | INJ | LDAP Injection | 5 | — |

## 高产出厂商（同类报告数 Top）

| # | 厂商 | 报告数 | 累计赏金 |
|---|---|---|---|
| 1 | U.S. Dept Of Defense | 3 | — |
| 2 | Node.js third-party modules | 2 | — |
| 3 | Acronis | 1 | — |
| 4 | Aiven Ltd | 1 | $5,000 |
| 5 | GitHub Security Lab | 1 | $2,300 |

## 代表案例（同类，按赏金 Top）

| # | 报告 | 厂商 | 严重度 | 赏金 | 票数 | 标题 |
|---|---|---|---|---|---|---|
| 1 | [1529790](https://hackerone.com/reports/1529790) | Aiven Ltd | 严重 | $5,000 | 45 | Kafka Connect RCE via connector SASL  JAAS JndiLoginModule configuration |
| 2 | [892465](https://hackerone.com/reports/892465) | GitHub Security Lab | 高 | $2,300 | 28 | CodeQL query to detect JNDI injections |
| 3 | [1430622](https://hackerone.com/reports/1430622) | Acronis | 低 | — | 74 | [forum.acronis.com] JNDI Code Injection due an outdated log4j component |
| 4 | [906959](https://hackerone.com/reports/906959) | Node.js third-party modules | 低 | — | 8 | [cloudron-surfer] Denial of Service via LDAP Injection |
| 5 | [359290](https://hackerone.com/reports/359290) | U.S. Dept Of Defense | 低 | — | 7 | LDAP Injection at ██████ |
| 6 | [1278891](https://hackerone.com/reports/1278891) | U.S. Dept Of Defense | 低 | — | 4 | [CVE-2021-29156] LDAP Injection at https://██████ |
| 7 | [907311](https://hackerone.com/reports/907311) | Node.js third-party modules | 低 | — | 2 | [meemo-app] Denial of Service via LDAP Injection |
| 8 | [1278050](https://hackerone.com/reports/1278050) | U.S. Dept Of Defense | 低 | — | 2 | [CVE-2021-29156 on ForgeRock OpenAm] LDAP Injection in Webfinger Protocol! |

## 关联 CVE

HexBrain 的 1,811 条 CVE 中未检索到与本技能匹配的条目。该类风险更多来自应用自身实现，组件侧 N-day 检索请走 39 技能。

## 使用边界与复跑方式

- 这些是**已披露、已被厂商收单**的公开案例，用于选点、构造验证思路与判断厂商在意什么，不能推断目标一定存在同类问题。

- 赏金高低反映厂商定价与资产位置（主站 vs 边缘资产），**不等于严重度**；把「高赏金」直接写成「高危」是常见的报告退单原因。

- 复跑与下钻：

```bash

python query_hexbrain.py class RCE --limit 20

python query_hexbrain.py weakness "jndi" --limit 20

python query_hexbrain.py cve "JNDI" --limit 20

python query_hexbrain.py skill 16 --limit 20

```