# JWT与令牌攻击 · HexBrain 实战情报

> 数据来源：HexBrain 本地库 `hexbrain.db`（HackerOne 公开披露快照，共 15,236 条报告、$5,039,453 赏金、1,811 条 CVE 中 1,781 条带 CISA KEV 标记）。
> 统计口径、已知脏字段与免责说明见合集根目录 [README.md](../README.md)；引用任何数字前请先用 `query_hexbrain.py` 复核。

## 同类报告规模

| 指标 | 数值 | 口径 |
|---|---|---|
| 同类公开报告 | 680 条 | 弱点字段或标题命中本技能关键词 |
| 累计赏金 | $250,384 | 同上 |
| 有赏金报告占比 | 20.9%（142 条） | 同上 |
| 单条平均赏金 | $1,763 | 仅计有赏金样本 |
| 涉及厂商 | 170 家 | 同上 |
| 上位类别报告 | 994 条 | AUTH（994），类别口径，仅供横向对比 |

## 弱点分布（CWE 对齐，按报告数）

| # | 类别 | 弱点 | 报告数 | 累计赏金 |
|---|---|---|---|---|
| 1 | AUTH | Insufficiently Protected Credentials | 43 | $24,930 |
| 2 | AUTH | Insufficient Session Expiration | 43 | $4,300 |
| 3 | AUTH | Session Fixation | 15 | $690 |
| 4 | AUTH | Use of Hard-coded Credentials | 13 | $550 |
| 5 | AUTH | Reliance on Cookies without Validation and Integrity Checking in a Security Decision | 8 | $2,300 |
| 6 | AUTH | Use of Default Credentials | 2 | — |
| 7 | AUTH | Unprotected Transport of Credentials | 1 | — |

## 高产出厂商（同类报告数 Top）

| # | 厂商 | 报告数 | 累计赏金 |
|---|---|---|---|
| 1 | curl | 43 | — |
| 2 | Shopify | 35 | $59,700 |
| 3 | HackerOne | 33 | $34,050 |
| 4 | Nextcloud | 32 | $4,502 |
| 5 | Internet Bug Bounty | 20 | $14,365 |
| 6 | Mail.ru | 14 | $1,400 |
| 7 | New Relic | 14 | $1,250 |
| 8 | U.S. Dept Of Defense | 14 | $3 |

## 代表案例（同类，按赏金 Top）

| # | 报告 | 厂商 | 严重度 | 赏金 | 票数 | 标题 |
|---|---|---|---|---|---|---|
| 1 | [1087489](https://hackerone.com/reports/1087489) | Shopify | 严重 | $50,000 | 1601 | Github access token exposure |
| 2 | [745324](https://hackerone.com/reports/745324) | HackerOne | 严重 | $20,000 | 1642 | Account takeover via leaked session cookie |
| 3 | [739737](https://hackerone.com/reports/739737) | PayPal | 严重 | $15,300 | 1409 | Token leak in security challenge flow allows retrieving victim's PayPal email and plain text pas |
| 4 | [509924](https://hackerone.com/reports/509924) | GitLab | 严重 | $12,000 | 366 | JSON serialization of any Project model results in all Runner tokens being exposed through Quick |
| 5 | [173551](https://hackerone.com/reports/173551) | Uber | 严重 | $10,000 | 100 | password reset token leaking allowed for ATO of an Uber account |
| 6 | [1040786](https://hackerone.com/reports/1040786) | GitLab | 严重 | $10,000 | 36 | Exposure of a valid Gitlab-Workhorse JWT leading to various bad things |
| 7 | [2255750](https://hackerone.com/reports/2255750) | Mozilla | 严重 | $8,000 | 58 | Remote code execution and exfiltration of secret tokens by poisoning the mozilla/fxa CI build ca |
| 8 | [265943](https://hackerone.com/reports/265943) | Snapchat | 严重 | $7,500 | 244 | Stealing SSO Login Tokens (snappublisher.snapchat.com) |
| 9 | [1372667](https://hackerone.com/reports/1372667) | Basecamp | 严重 | $6,337 | 110 | Able to steal bearer token from deep link |
| 10 | [1148364](https://hackerone.com/reports/1148364) | GitLab | 严重 | $5,580 | 140 | Mint Oauth2 access token for targeted user |

## 可复用的绕过手法

| 手法 | 针对防护 | 漏洞类型 | 厂商 | 赏金 | 原始报告 |
|---|---|---|---|---|---|
| OAuth State Parameter Manipulation for Account Takeover | Login and identity checks | Authentication Bypass | Slack | $3,000 | [105133](https://hackerone.com/reports/105133) |

## 关联 CVE（含 CISA KEV 在野利用标记）

| CVE | 产品 | 标题 | KEV | EPSS |
|---|---|---|---|---|
| [CVE-2026-126300](https://nvd.nist.gov/vuln/detail/CVE-2026-126300) | nltk | NLTK: Quadratic CPU exhaustion in TreebankWordTokenizer.span_tokenize via list.p | 否 | — |
| [GHSA-gpwc-27cw-rh9r](https://nvd.nist.gov/vuln/detail/GHSA-gpwc-27cw-rh9r) | nltk | NLTK: Quadratic CPU exhaustion in LegalitySyllableTokenizer.tokenize via unguard | 否 | — |

## 使用边界与复跑方式

- 这些是**已披露、已被厂商收单**的公开案例，用于选点、构造验证思路与判断厂商在意什么，不能推断目标一定存在同类问题。

- 赏金高低反映厂商定价与资产位置（主站 vs 边缘资产），**不等于严重度**；把「高赏金」直接写成「高危」是常见的报告退单原因。

- 复跑与下钻：

```bash

python query_hexbrain.py class AUTH --limit 20

python query_hexbrain.py weakness "session" --limit 20

python query_hexbrain.py cve "JWT" --limit 20

python query_hexbrain.py skill 23 --limit 20

```