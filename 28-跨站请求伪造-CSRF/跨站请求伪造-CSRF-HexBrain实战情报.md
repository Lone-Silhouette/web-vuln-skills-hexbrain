# 跨站请求伪造 · HexBrain 实战情报

> 数据来源：HexBrain 本地库 `hexbrain.db`（HackerOne 公开披露快照，共 15,236 条报告、$5,039,453 赏金、1,811 条 CVE 中 1,781 条带 CISA KEV 标记）。
> 统计口径、已知脏字段与免责说明见合集根目录 [README.md](../README.md)；引用任何数字前请先用 `query_hexbrain.py` 复核。

## 同类报告规模

| 指标 | 数值 | 口径 |
|---|---|---|
| 同类公开报告 | 593 条 | 弱点字段或标题命中本技能关键词 |
| 累计赏金 | $78,133 | 同上 |
| 有赏金报告占比 | 20.4%（121 条） | 同上 |
| 单条平均赏金 | $646 | 仅计有赏金样本 |
| 涉及厂商 | 146 家 | 同上 |
| 上位类别报告 | 511 条 | CSRF（511），类别口径，仅供横向对比 |

## 弱点分布（CWE 对齐，按报告数）

| # | 类别 | 弱点 | 报告数 | 累计赏金 |
|---|---|---|---|---|
| 1 | CSRF | Cross-Site Request Forgery (CSRF) | 530 | $69,078 |

## 高产出厂商（同类报告数 Top）

| # | 厂商 | 报告数 | 累计赏金 |
|---|---|---|---|
| 1 | Mail.ru | 43 | $2,250 |
| 2 | U.S. Dept Of Defense | 30 | $509 |
| 3 | HackerOne | 22 | $8,851 |
| 4 | Shopify | 20 | $4,200 |
| 5 | VK.com | 20 | $3,150 |
| 6 | Rockstar Games | 16 | $150 |
| 7 | X / xAI | 16 | $5,320 |
| 8 | IRCCloud | 12 | $500 |

## 代表案例（同类，按赏金 Top）

| # | 报告 | 厂商 | 严重度 | 赏金 | 票数 | 标题 |
|---|---|---|---|---|---|---|
| 1 | [1497169](https://hackerone.com/reports/1497169) | GitHub | 严重 | $10,000 | 152 | CSRF protection bypass in GitHub Enterprise management console |
| 2 | [2326194](https://hackerone.com/reports/2326194) | Internet Bug Bounty | 高 | $4,660 | 34 | Argo CD CSRF leads to Kubernetes cluster compromise |
| 3 | [450796](https://hackerone.com/reports/450796) | PayPal | 高 | $3,500 | 81 | XSSI on refer.xoom.com allows stealing email addresses and posting to Twitter on behalf of victi |
| 4 | [1122408](https://hackerone.com/reports/1122408) | GitLab | 高 | $3,370 | 88 | CSRF on /api/graphql allows executing mutations through GET requests |
| 5 | [805073](https://hackerone.com/reports/805073) | X / xAI | 高 | $2,940 | 58 | Periscope iOS app CSRF in follow action due to deeplink |
| 6 | [170552](https://hackerone.com/reports/170552) | HackerOne | 高 | $2,500 | 149 | Slack integration setup lacks CSRF protection |
| 7 | [1493437](https://hackerone.com/reports/1493437) | Stripe | 高 | $2,500 | 87 | CSRF token validation system is disabled on Stripe Dashboard |
| 8 | [1543234](https://hackerone.com/reports/1543234) | TikTok | 高 | $2,500 | 79 | CSRF protection bypass on TikTok Webcast Endpoints |
| 9 | [103787](https://hackerone.com/reports/103787) | HackerOne | 高 | $2,500 | 11 | CSRF possible when SOP Bypass/UXSS is available |
| 10 | [1923672](https://hackerone.com/reports/1923672) | GitLab | 高 | $2,450 | 99 | Account takeover due to insufficient URL validation on RelayState parameter |

## 可复用的绕过手法

| 手法 | 针对防护 | 漏洞类型 | 厂商 | 赏金 | 原始报告 |
|---|---|---|---|---|---|
| OAuth State Parameter CSRF Bypass via Empty Referer | OAuth | Cross-Site Request Forgery | Automattic | $4,500 | [6023](https://hackerone.com/reports/6023) |

## 关联 CVE（含 CISA KEV 在野利用标记）

| CVE | 产品 | 标题 | KEV | EPSS |
|---|---|---|---|---|
| [CVE-2008-4128](https://nvd.nist.gov/vuln/detail/CVE-2008-4128) | IOS | Cisco IOS Cross-Site Request Forgery Vulnerability | 是 | — |
| [CVE-2014-100005](https://nvd.nist.gov/vuln/detail/CVE-2014-100005) | DIR-600 Router | D-Link DIR-600 Router Cross-Site Request Forgery (CSRF) Vulnerability | 是 | — |
| [CVE-2020-10181](https://nvd.nist.gov/vuln/detail/CVE-2020-10181) | Enhanced Multimedia Router (EMR) | Sumavision EMR Cross-Site Request Forgery (CSRF) Vulnerability | 是 | — |
| [CVE-2023-2533](https://nvd.nist.gov/vuln/detail/CVE-2023-2533) | NG/MF | PaperCut NG/MF Cross-Site Request Forgery (CSRF) Vulnerability | 是 | — |
| [CVE-2023-25717](https://nvd.nist.gov/vuln/detail/CVE-2023-25717) | Multiple Products | Multiple Ruckus Wireless Products CSRF and RCE Vulnerability | 是 | — |

## 使用边界与复跑方式

- 这些是**已披露、已被厂商收单**的公开案例，用于选点、构造验证思路与判断厂商在意什么，不能推断目标一定存在同类问题。

- 赏金高低反映厂商定价与资产位置（主站 vs 边缘资产），**不等于严重度**；把「高赏金」直接写成「高危」是常见的报告退单原因。

- 复跑与下钻：

```bash

python query_hexbrain.py class CSRF --limit 20

python query_hexbrain.py weakness "cross-site request forgery" --limit 20

python query_hexbrain.py cve "Cross-Site Request Forgery" --limit 20

python query_hexbrain.py skill 28 --limit 20

```