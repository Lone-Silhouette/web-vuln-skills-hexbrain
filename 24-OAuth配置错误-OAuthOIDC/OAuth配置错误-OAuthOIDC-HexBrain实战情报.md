# OAuth配置错误 · HexBrain 实战情报

> 数据来源：HexBrain 本地库 `hexbrain.db`（HackerOne 公开披露快照，共 15,236 条报告、$5,039,453 赏金、1,811 条 CVE 中 1,781 条带 CISA KEV 标记）。
> 统计口径、已知脏字段与免责说明见合集根目录 [README.md](../README.md)；引用任何数字前请先用 `query_hexbrain.py` 复核。

## 同类报告规模

| 指标 | 数值 | 口径 |
|---|---|---|
| 同类公开报告 | 190 条 | 弱点字段或标题命中本技能关键词 |
| 累计赏金 | $92,878 | 同上 |
| 有赏金报告占比 | 30.0%（57 条） | 同上 |
| 单条平均赏金 | $1,629 | 仅计有赏金样本 |
| 涉及厂商 | 81 家 | 同上 |
| 上位类别报告 | 994 条 | AUTH（994），类别口径，仅供横向对比 |

## 弱点分布（CWE 对齐，按报告数）

| # | 类别 | 弱点 | 报告数 | 累计赏金 |
|---|---|---|---|---|
| 1 | AUTH | Authentication Bypass Using an Alternate Path or Channel | 28 | $22,600 |

## 高产出厂商（同类报告数 Top）

| # | 厂商 | 报告数 | 累计赏金 |
|---|---|---|---|
| 1 | Rockstar Games | 12 | $750 |
| 2 | X / xAI | 12 | $6,580 |
| 3 | Mail.ru | 11 | $4,900 |
| 4 | Nextcloud | 10 | $701 |
| 5 | Shopify | 7 | $1,400 |
| 6 | Internet Bug Bounty | 6 | $1,500 |
| 7 | GitLab | 5 | $12,580 |
| 8 | MTN Group | 5 | $2 |

## 代表案例（同类，按赏金 Top）

| # | 报告 | 厂商 | 严重度 | 赏金 | 票数 | 标题 |
|---|---|---|---|---|---|---|
| 1 | [2443228](https://hackerone.com/reports/2443228) | TikTok | 严重 | $12,000 | 172 | Account Takeover via Authentication Bypass in TikTok Account Recovery |
| 2 | [976603](https://hackerone.com/reports/976603) | Superhuman (formerly Grammarly) | 严重 | $10,500 | 260 | Ability to DOS any organization's SSO and open up the door to account takeovers |
| 3 | [265943](https://hackerone.com/reports/265943) | Snapchat | 严重 | $7,500 | 244 | Stealing SSO Login Tokens (snappublisher.snapchat.com) |
| 4 | [1148364](https://hackerone.com/reports/1148364) | GitLab | 严重 | $5,580 | 140 | Mint Oauth2 access token for targeted user |
| 5 | [398799](https://hackerone.com/reports/398799) | GitLab | 高 | $4,000 | 238 | Unauthenticated blind SSRF in OAuth Jira authorization controller |
| 6 | [294911](https://hackerone.com/reports/294911) | Mapbox | 高 | $4,000 | 133 | Admin Panel Accessed (OAuth Bypassed ) |
| 7 | [2280279](https://hackerone.com/reports/2280279) | MetaMask | 高 | $3,500 | 131 | total Failure of password protection while extracting seed phrase! increases attack surface area |
| 8 | [922456](https://hackerone.com/reports/922456) | GitLab | 高 | $3,000 | 257 | Ability to bypass email verification for OAuth grants results in accounts takeovers on 3rd parti |
| 9 | [392106](https://hackerone.com/reports/392106) | Uber | 高 | $3,000 | 131 | [First 30] Stored XSS on login.uber.com/oauth/v2/authorize via redirect_uri parameter |
| 10 | [397497](https://hackerone.com/reports/397497) | Uber | 高 | $3,000 | 52 | Stored XSS on auth.uber.com/oauth/v2/authorize via redirect_uri parameter leads to Account Takeo |

## 可复用的绕过手法

| 手法 | 针对防护 | 漏洞类型 | 厂商 | 赏金 | 原始报告 |
|---|---|---|---|---|---|
| OAuth State Parameter CSRF Bypass via Empty Referer | OAuth | Cross-Site Request Forgery | Automattic | $4,500 | [6023](https://hackerone.com/reports/6023) |
| OAuth State Parameter Manipulation for Account Takeover | Login and identity checks | Authentication Bypass | Slack | $3,000 | [105133](https://hackerone.com/reports/105133) |

## 关联 CVE

HexBrain 的 1,811 条 CVE 中未检索到与本技能匹配的条目。该类风险更多来自应用自身实现，组件侧 N-day 检索请走 39 技能。

## 使用边界与复跑方式

- 这些是**已披露、已被厂商收单**的公开案例，用于选点、构造验证思路与判断厂商在意什么，不能推断目标一定存在同类问题。

- 赏金高低反映厂商定价与资产位置（主站 vs 边缘资产），**不等于严重度**；把「高赏金」直接写成「高危」是常见的报告退单原因。

- 复跑与下钻：

```bash

python query_hexbrain.py class AUTH --limit 20

python query_hexbrain.py weakness "authentication bypass using an alternate path" --limit 20

python query_hexbrain.py cve "OAuth" --limit 20

python query_hexbrain.py skill 24 --limit 20

```