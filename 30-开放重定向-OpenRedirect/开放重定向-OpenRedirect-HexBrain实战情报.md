# 开放重定向 · HexBrain 实战情报

> 数据来源：HexBrain 本地库 `hexbrain.db`（HackerOne 公开披露快照，共 15,236 条报告、$5,039,453 赏金、1,811 条 CVE 中 1,781 条带 CISA KEV 标记）。
> 统计口径、已知脏字段与免责说明见合集根目录 [README.md](../README.md)；引用任何数字前请先用 `query_hexbrain.py` 复核。

## 同类报告规模

| 指标 | 数值 | 口径 |
|---|---|---|
| 同类公开报告 | 532 条 | 弱点字段或标题命中本技能关键词 |
| 累计赏金 | $74,756 | 同上 |
| 有赏金报告占比 | 22.7%（121 条） | 同上 |
| 单条平均赏金 | $618 | 仅计有赏金样本 |
| 涉及厂商 | 158 家 | 同上 |
| 上位类别报告 | 344 条 | REDIR（344），类别口径，仅供横向对比 |

## 弱点分布（CWE 对齐，按报告数）

| # | 类别 | 弱点 | 报告数 | 累计赏金 |
|---|---|---|---|---|
| 1 | REDIR | Open Redirect | 357 | $32,524 |

## 高产出厂商（同类报告数 Top）

| # | 厂商 | 报告数 | 累计赏金 |
|---|---|---|---|
| 1 | curl | 38 | — |
| 2 | HackerOne | 26 | $3,501 |
| 3 | Shopify | 24 | $1,502 |
| 4 | Mail.ru | 23 | $150 |
| 5 | X / xAI | 21 | $9,240 |
| 6 | New Relic | 17 | — |
| 7 | Internet Bug Bounty | 13 | $14,935 |
| 8 | Slack | 10 | $1,600 |

## 代表案例（同类，按赏金 Top）

| # | 报告 | 厂商 | 严重度 | 赏金 | 票数 | 标题 |
|---|---|---|---|---|---|---|
| 1 | [1962645](https://hackerone.com/reports/1962645) | Reddit | 严重 | $5,000 | 394 | [accounts.reddit.com] Redirect parameter allows for XSS |
| 2 | [426944](https://hackerone.com/reports/426944) | Keybase | 严重 | $5,000 | 245 | Linux privilege escalation via trusted $PATH in keybase-redirector |
| 3 | [2585376](https://hackerone.com/reports/2585376) | Internet Bug Bounty | 高 | $4,920 | 31 | important: Apache HTTP Server may use exploitable/malicious backend application output to run lo |
| 4 | [392106](https://hackerone.com/reports/392106) | Uber | 高 | $3,000 | 131 | [First 30] Stored XSS on login.uber.com/oauth/v2/authorize via redirect_uri parameter |
| 5 | [397497](https://hackerone.com/reports/397497) | Uber | 高 | $3,000 | 52 | Stored XSS on auth.uber.com/oauth/v2/authorize via redirect_uri parameter leads to Account Takeo |
| 6 | [125791](https://hackerone.com/reports/125791) | Uber | 高 | $3,000 | 11 | Reflected XSS via Unvalidated / Open Redirect in uber.com |
| 7 | [26962](https://hackerone.com/reports/26962) | Internet Bug Bounty | 高 | $3,000 | 7 | open redirect in rfc6749 |
| 8 | [2039464](https://hackerone.com/reports/2039464) | Kubernetes | 高 | $2,500 | 40 | Code inject via nginx.ingress.kubernetes.io/permanent-redirect annotation |
| 9 | [1865991](https://hackerone.com/reports/1865991) | Internet Bug Bounty | 高 | $2,400 | 43 | Open Redirect Vulnerability in Action Pack |
| 10 | [1551586](https://hackerone.com/reports/1551586) | Internet Bug Bounty | 高 | $2,400 | 36 | CVE-2022-27774: Credential leak on redirect |

## 关联 CVE（含 CISA KEV 在野利用标记）

| CVE | 产品 | 标题 | KEV | EPSS |
|---|---|---|---|---|
| [CVE-2026-126347](https://nvd.nist.gov/vuln/detail/CVE-2026-126347) | tornado | Tornado: Open redirect via triple-slash redirect paths | 否 | — |

## 使用边界与复跑方式

- 这些是**已披露、已被厂商收单**的公开案例，用于选点、构造验证思路与判断厂商在意什么，不能推断目标一定存在同类问题。

- 赏金高低反映厂商定价与资产位置（主站 vs 边缘资产），**不等于严重度**；把「高赏金」直接写成「高危」是常见的报告退单原因。

- 复跑与下钻：

```bash

python query_hexbrain.py class REDIR --limit 20

python query_hexbrain.py weakness "open redirect" --limit 20

python query_hexbrain.py cve "Open Redirect" --limit 20

python query_hexbrain.py skill 30 --limit 20

```