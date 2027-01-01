# API授权与BOLA · HexBrain 实战情报

> 数据来源：HexBrain 本地库 `hexbrain.db`（HackerOne 公开披露快照，共 15,236 条报告、$5,039,453 赏金、1,811 条 CVE 中 1,781 条带 CISA KEV 标记）。
> 统计口径、已知脏字段与免责说明见合集根目录 [README.md](../README.md)；引用任何数字前请先用 `query_hexbrain.py` 复核。

## 同类报告规模

| 指标 | 数值 | 口径 |
|---|---|---|
| 同类公开报告 | 588 条 | 弱点字段或标题命中本技能关键词 |
| 累计赏金 | $378,085 | 同上 |
| 有赏金报告占比 | 26.4%（155 条） | 同上 |
| 单条平均赏金 | $2,439 | 仅计有赏金样本 |
| 涉及厂商 | 137 家 | 同上 |
| 上位类别报告 | 1,663 条 | IDOR（360） + ACL（1,303），类别口径，仅供横向对比 |

## 弱点分布（CWE 对齐，按报告数）

| # | 类别 | 弱点 | 报告数 | 累计赏金 |
|---|---|---|---|---|
| 1 | IDOR | Insecure Direct Object Reference (IDOR) | 373 | $186,488 |
| 2 | ACL | Improper Authorization | 55 | $50,169 |
| 3 | ACL | Missing Authorization | 7 | $3,120 |

## 高产出厂商（同类报告数 Top）

| # | 厂商 | 报告数 | 累计赏金 |
|---|---|---|---|
| 1 | HackerOne | 57 | $79,000 |
| 2 | U.S. Dept Of Defense | 36 | $500 |
| 3 | Shopify | 33 | $43,452 |
| 4 | Mail.ru | 32 | $23,960 |
| 5 | Nextcloud | 25 | $1,201 |
| 6 | TikTok | 23 | $20,234 |
| 7 | GitLab | 22 | $57,600 |
| 8 | New Relic | 22 | $19,250 |

## 代表案例（同类，按赏金 Top）

| # | 报告 | 厂商 | 严重度 | 赏金 | 票数 | 标题 |
|---|---|---|---|---|---|---|
| 1 | [482910](https://hackerone.com/reports/482910) | Shopify | 严重 | $25,000 | 940 | Shopify Partner Portal - Insecure Direct Object Reference to Payout Accounts |
| 2 | [1618347](https://hackerone.com/reports/1618347) | HackerOne | 严重 | $25,000 | 295 | Disclosing  PolicyPageAssetGroup in Private Programs via /graphql `gid://hackerone/PolicyPageAss |
| 3 | [743953](https://hackerone.com/reports/743953) | GitLab | 严重 | $20,000 | 254 | Steal private objects of other projects via project import |
| 4 | [767770](https://hackerone.com/reports/767770) | GitLab | 严重 | $20,000 | 133 | Private objects exposed through project import |
| 5 | [1819832](https://hackerone.com/reports/1819832) | Snapchat | 严重 | $15,000 | 801 | Delete anyone's content spotlight remotely. |
| 6 | [3862641](https://hackerone.com/reports/3862641) | HackerOne | 严重 | $15,000 | 372 | IDOR allows user to access report details via reference.json endpoint |
| 7 | [1328546](https://hackerone.com/reports/1328546) | TikTok | 严重 | $15,000 | 219 | Incorrect authorization to the intelbot service leading to ticket information |
| 8 | [3782701](https://hackerone.com/reports/3782701) | Mozilla | 严重 | $12,000 | 361 | Unauthenticated RCE in Taskcluster web-server via GraphQL filter argument (sift $where) |
| 9 | [415081](https://hackerone.com/reports/415081) | PayPal | 严重 | $10,500 | 797 | IDOR to add secondary users in www.paypal.com/businessmanage/users/api/v1/users |
| 10 | [3124517](https://hackerone.com/reports/3124517) | GitHub | 严重 | $10,000 | 276 | Arbitrary Read of Another Users private repository without Authorization |

## 可复用的绕过手法

| 手法 | 针对防护 | 漏洞类型 | 厂商 | 赏金 | 原始报告 |
|---|---|---|---|---|---|
| 2FA Race Condition Validation Bypass | Two-factor and verification codes | Authentication Bypass | Uber | $6,500 | [105133](https://hackerone.com/reports/105133) |
| OAuth State Parameter Manipulation for Account Takeover | Login and identity checks | Authentication Bypass | Slack | $3,000 | [105133](https://hackerone.com/reports/105133) |

## 关联 CVE（含 CISA KEV 在野利用标记）

| CVE | 产品 | 标题 | KEV | EPSS |
|---|---|---|---|---|
| [CVE-2026-55255](https://nvd.nist.gov/vuln/detail/CVE-2026-55255) | Langflow | Langflow Authorization Bypass Through User-Controlled Key Vulnerability | 是 | 0.0089 |
| [CVE-2017-11357](https://nvd.nist.gov/vuln/detail/CVE-2017-11357) | User Interface (UI) for ASP.NET AJAX | Telerik UI for ASP.NET AJAX Insecure Direct Object Reference Vulnerability | 是 | — |
| [CVE-2020-8193](https://nvd.nist.gov/vuln/detail/CVE-2020-8193) | Application Delivery Controller (ADC), Gateway, and SD-WAN WANOP Appliance | Citrix ADC, Gateway, and SD-WAN WANOP Appliance Authorization Bypass Vulnerabili | 是 | — |
| [CVE-2022-43939](https://nvd.nist.gov/vuln/detail/CVE-2022-43939) | Pentaho Business Analytics (BA) Server | Hitachi Vantara Pentaho BA Server Authorization Bypass Vulnerability | 是 | — |

## 使用边界与复跑方式

- 这些是**已披露、已被厂商收单**的公开案例，用于选点、构造验证思路与判断厂商在意什么，不能推断目标一定存在同类问题。

- 赏金高低反映厂商定价与资产位置（主站 vs 边缘资产），**不等于严重度**；把「高赏金」直接写成「高危」是常见的报告退单原因。

- 复跑与下钻：

```bash

python query_hexbrain.py class IDOR --limit 20

python query_hexbrain.py weakness "insecure direct object reference" --limit 20

python query_hexbrain.py cve "Authorization Bypass" --limit 20

python query_hexbrain.py skill 34 --limit 20

```