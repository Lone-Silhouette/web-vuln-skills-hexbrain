# 反序列化 · HexBrain 实战情报

> 数据来源：HexBrain 本地库 `hexbrain.db`（HackerOne 公开披露快照，共 15,236 条报告、$5,039,453 赏金、1,811 条 CVE 中 1,781 条带 CISA KEV 标记）。
> 统计口径、已知脏字段与免责说明见合集根目录 [README.md](../README.md)；引用任何数字前请先用 `query_hexbrain.py` 复核。

## 同类报告规模

| 指标 | 数值 | 口径 |
|---|---|---|
| 同类公开报告 | 128 条 | 弱点字段或标题命中本技能关键词 |
| 累计赏金 | $54,666 | 同上 |
| 有赏金报告占比 | 27.3%（35 条） | 同上 |
| 单条平均赏金 | $1,562 | 仅计有赏金样本 |
| 涉及厂商 | 40 家 | 同上 |
| 上位类别报告 | 1,780 条 | RCE（1,310） + MEM（470），类别口径，仅供横向对比 |

## 弱点分布（CWE 对齐，按报告数）

| # | 类别 | 弱点 | 报告数 | 累计赏金 |
|---|---|---|---|---|
| 1 | RCE | Deserialization of Untrusted Data | 54 | $28,991 |

## 高产出厂商（同类报告数 Top）

| # | 厂商 | 报告数 | 累计赏金 |
|---|---|---|---|
| 1 | Internet Bug Bounty | 52 | $12,823 |
| 2 | U.S. Dept Of Defense | 10 | — |
| 3 | GitHub Security Lab | 6 | $17,100 |
| 4 | Basecamp | 4 | $100 |
| 5 | Vanilla | 4 | $2,100 |
| 6 | Linux Foundation Decentralized Trust | 3 | $200 |
| 7 | curl | 3 | — |
| 8 | 8x8 | 2 | $3,000 |

## 代表案例（同类，按赏金 Top）

| # | 报告 | 厂商 | 严重度 | 赏金 | 票数 | 标题 |
|---|---|---|---|---|---|---|
| 1 | [1312641](https://hackerone.com/reports/1312641) | Pornhub | 严重 | $10,000 | 271 | Deserialization of untrusted data at https://www.redtube.com/media/hls?s=data |
| 2 | [1529790](https://hackerone.com/reports/1529790) | Aiven Ltd | 严重 | $5,000 | 45 | Kafka Connect RCE via connector SASL  JAAS JndiLoginModule configuration |
| 3 | [1287573](https://hackerone.com/reports/1287573) | GitHub Security Lab | 高 | $4,500 | 26 | Java: Unsafe deserialization with Jackson |
| 4 | [1135877](https://hackerone.com/reports/1135877) | GitHub Security Lab | 高 | $4,500 | 15 | Java: Query for detecting unsafe deserialization with Spring exporters |
| 5 | [1319270](https://hackerone.com/reports/1319270) | GitHub Security Lab | 高 | $4,500 | 1 | [C#]: Deserialization sinks |
| 6 | [3031518](https://hackerone.com/reports/3031518) | Internet Bug Bounty | 高 | $4,323 | 56 | CVE-2025-24813: Remote Code Execution and/or Information disclosure and/or malicious content add |
| 7 | [3861550](https://hackerone.com/reports/3861550) | 8x8 | 高 | $3,000 | 49 | connect.8x8.com: Deserialization Vulnerability  in Automation Builder via Jint→Newtonsoft serial |
| 8 | [1368720](https://hackerone.com/reports/1368720) | GitHub Security Lab | 高 | $1,800 | 7 | [Java] CWE-502: Unsafe deserialization with three JSON frameworks |
| 9 | [1241579](https://hackerone.com/reports/1241579) | GitHub Security Lab | 高 | $1,800 | 4 | Java: CodeQL query for unsafe RMI deserialization |
| 10 | [274990](https://hackerone.com/reports/274990) | RubyGems | 高 | $1,500 | 51 | Remote code execution on rubygems.org |

## 关联 CVE（含 CISA KEV 在野利用标记）

| CVE | 产品 | 标题 | KEV | EPSS |
|---|---|---|---|---|
| [CVE-2025-40551](https://nvd.nist.gov/vuln/detail/CVE-2025-40551) | Web Help Desk | SolarWinds Web Help Desk Deserialization of Untrusted Data Vulnerability | 是 | 0.8418 |
| [CVE-2026-45659](https://nvd.nist.gov/vuln/detail/CVE-2026-45659) | SharePoint Server | Microsoft SharePoint Server Deserialization of Untrusted Data Vulnerability | 是 | 0.8024 |
| [CVE-2026-20131](https://nvd.nist.gov/vuln/detail/CVE-2026-20131) | Secure Firewall Management Center (FMC) | Cisco Secure Firewall Management Center (FMC) Software and Cisco Security Cloud  | 是 | 0.4443 |
| [CVE-2026-20963](https://nvd.nist.gov/vuln/detail/CVE-2026-20963) | SharePoint | Microsoft SharePoint Deserialization of Untrusted Data Vulnerability | 是 | 0.2920 |
| [CVE-2026-45247](https://nvd.nist.gov/vuln/detail/CVE-2026-45247) | Mirasvit Full Page Cache Warmer | Mirasvit Full Page Cache Warmer Deserialization of Untrusted Data Vulnerability | 是 | 0.2616 |
| [CVE-2026-58644](https://nvd.nist.gov/vuln/detail/CVE-2026-58644) | SharePoint | Microsoft SharePoint Deserialization of Untrusted Data Vulnerability | 是 | 0.1587 |
| [CVE-2015-4852](https://nvd.nist.gov/vuln/detail/CVE-2015-4852) | WebLogic Server | Oracle WebLogic Server Deserialization of Untrusted Data Vulnerability | 是 | — |
| [CVE-2017-3066](https://nvd.nist.gov/vuln/detail/CVE-2017-3066) | ColdFusion | Adobe ColdFusion Deserialization Vulnerability | 是 | — |
| [CVE-2017-9805](https://nvd.nist.gov/vuln/detail/CVE-2017-9805) | Struts | Apache Struts Deserialization of Untrusted Data Vulnerability | 是 | — |
| [CVE-2018-0147](https://nvd.nist.gov/vuln/detail/CVE-2018-0147) | Secure Access Control System (ACS) | Cisco Secure Access Control System Java Deserialization Vulnerability | 是 | — |

## 使用边界与复跑方式

- 这些是**已披露、已被厂商收单**的公开案例，用于选点、构造验证思路与判断厂商在意什么，不能推断目标一定存在同类问题。

- 赏金高低反映厂商定价与资产位置（主站 vs 边缘资产），**不等于严重度**；把「高赏金」直接写成「高危」是常见的报告退单原因。

- 复跑与下钻：

```bash

python query_hexbrain.py class RCE --limit 20

python query_hexbrain.py weakness "deserialization" --limit 20

python query_hexbrain.py cve "Deserialization" --limit 20

python query_hexbrain.py skill 12 --limit 20

```