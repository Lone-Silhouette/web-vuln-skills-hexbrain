# 技术栈指纹识别 · HexBrain 实战情报

> 数据来源：HexBrain 本地库 `hexbrain.db`（HackerOne 公开披露快照，共 15,236 条报告、$5,039,453 赏金、1,811 条 CVE 中 1,781 条带 CISA KEV 标记）。
> 统计口径、已知脏字段与免责说明见合集根目录 [README.md](../README.md)；引用任何数字前请先用 `query_hexbrain.py` 复核。

## 同类报告规模

| 指标 | 数值 | 口径 |
|---|---|---|
| 同类公开报告 | 136 条 | 弱点字段或标题命中本技能关键词 |
| 累计赏金 | $54,457 | 同上 |
| 有赏金报告占比 | 17.6%（24 条） | 同上 |
| 单条平均赏金 | $2,269 | 仅计有赏金样本 |
| 涉及厂商 | 64 家 | 同上 |
| 上位类别报告 | 83 条 | CONF（83），类别口径，仅供横向对比 |

## 弱点分布（CWE 对齐，按报告数）

| # | 类别 | 弱点 | 报告数 | 累计赏金 |
|---|---|---|---|---|
| 1 | CONF | Misconfiguration | 173 | $52,494 |
| 2 | CONF | Using Components with Known Vulnerabilities | 2 | — |

## 高产出厂商（同类报告数 Top）

| # | 厂商 | 报告数 | 累计赏金 |
|---|---|---|---|
| 1 | Mozilla | 17 | $1,000 |
| 2 | Sifchain | 9 | $200 |
| 3 | Mail.ru | 8 | $150 |
| 4 | U.S. Dept Of Defense | 7 | $1,000 |
| 5 | Kaspersky | 6 | $3 |
| 6 | Adobe | 5 | — |
| 7 | GitLab | 4 | — |
| 8 | HackerOne | 4 | $12,500 |

## 代表案例（同类，按赏金 Top）

| # | 报告 | 厂商 | 严重度 | 赏金 | 票数 | 标题 |
|---|---|---|---|---|---|---|
| 1 | [838635](https://hackerone.com/reports/838635) | LY Corporation | 严重 | $12,500 | 234 | Spring Actuator endpoints publicly available and broken authentication |
| 2 | [3113398](https://hackerone.com/reports/3113398) | HackerOne | 严重 | $12,500 | 227 | Internal Access to Hackerone confluence Docs |
| 3 | [2107680](https://hackerone.com/reports/2107680) | Basecamp | 严重 | $8,868 | 248 | AWS keys and user cookie leakage via uninitialized memory leak in outdated librsvg version in Ba |
| 4 | [1258871](https://hackerone.com/reports/1258871) | Shopify | 严重 | $6,300 | 101 | Exposed Cortex API at https://cortex-ingest.shopifycloud.com/ |
| 5 | [862589](https://hackerone.com/reports/862589) | LY Corporation | 严重 | $5,000 | 143 | Spring Actuator endpoints publicly available, leading to account takeover |
| 6 | [1625652](https://hackerone.com/reports/1625652) | GitHub | 高 | $4,617 | 39 | Delimiter injection in GitHub Actions core.exportVariable |
| 7 | [1626205](https://hackerone.com/reports/1626205) | U.S. Dept Of Defense | 中 | $1,000 | 102 | Wordpress Takeover using setup configuration at http://████.edu [HtUS] |
| 8 | [2899858](https://hackerone.com/reports/2899858) | Mozilla | 中 | $500 | 75 | Subdomain takeover on a subdomain under firefox.com |
| 9 | [2706358](https://hackerone.com/reports/2706358) | Mozilla | 中 | $500 | 66 | [ addons-preview-cdn.mozilla.net ] A subdomain takeover is available via unregistered domain in  |
| 10 | [1356508](https://hackerone.com/reports/1356508) | Nextcloud | 中 | $500 | 38 | Read-only users can restore old versions |

## 关联 CVE（含 CISA KEV 在野利用标记）

| CVE | 产品 | 标题 | KEV | EPSS |
|---|---|---|---|---|
| [CVE-2026-21513](https://nvd.nist.gov/vuln/detail/CVE-2026-21513) | Windows | Microsoft MSHTML Framework Protection Mechanism Failure Vulnerability | 是 | 0.1585 |
| [CVE-2025-48595](https://nvd.nist.gov/vuln/detail/CVE-2025-48595) | Framework | Android Framework Integer Overflow Vulnerability | 是 | 0.0199 |
| [CVE-2013-3906](https://nvd.nist.gov/vuln/detail/CVE-2013-3906) | Graphics Component | Microsoft Graphics Component Memory Corruption Vulnerability | 是 | — |
| [CVE-2017-8759](https://nvd.nist.gov/vuln/detail/CVE-2017-8759) | .NET Framework | Microsoft .NET Framework Remote Code Execution Vulnerability | 是 | — |
| [CVE-2018-0159](https://nvd.nist.gov/vuln/detail/CVE-2018-0159) | IOS Software and Cisco IOS XE Software | Cisco IOS and XE Software Internet Key Exchange Version 1 Denial-of-Service Vuln | 是 | — |
| [CVE-2018-1000861](https://nvd.nist.gov/vuln/detail/CVE-2018-1000861) | Jenkins Stapler Web Framework | Jenkins Stapler Web Framework Deserialization of Untrusted Data Vulnerability | 是 | — |
| [CVE-2018-14667](https://nvd.nist.gov/vuln/detail/CVE-2018-14667) | JBoss RichFaces Framework | Red Hat JBoss RichFaces Framework Expression Language Injection Vulnerability | 是 | — |
| [CVE-2020-0646](https://nvd.nist.gov/vuln/detail/CVE-2020-0646) | .NET Framework | Microsoft .NET Framework Remote Code Execution Vulnerability | 是 | — |
| [CVE-2020-1147](https://nvd.nist.gov/vuln/detail/CVE-2020-1147) | .NET Framework, SharePoint, Visual Studio | Microsoft .NET Framework, SharePoint, and Visual Studio Remote Code Execution Vu | 是 | — |
| [CVE-2022-22965](https://nvd.nist.gov/vuln/detail/CVE-2022-22965) | Spring Framework | Spring Framework JDK 9+ Remote Code Execution Vulnerability | 是 | — |

## 使用边界与复跑方式

- 这些是**已披露、已被厂商收单**的公开案例，用于选点、构造验证思路与判断厂商在意什么，不能推断目标一定存在同类问题。

- 赏金高低反映厂商定价与资产位置（主站 vs 边缘资产），**不等于严重度**；把「高赏金」直接写成「高危」是常见的报告退单原因。

- 复跑与下钻：

```bash

python query_hexbrain.py class CONF --limit 20

python query_hexbrain.py weakness "using components with known" --limit 20

python query_hexbrain.py cve "version" --limit 20

python query_hexbrain.py skill 02 --limit 20

```