# 邮件头注入 · HexBrain 实战情报

> 数据来源：HexBrain 本地库 `hexbrain.db`（HackerOne 公开披露快照，共 15,236 条报告、$5,039,453 赏金、1,811 条 CVE 中 1,781 条带 CISA KEV 标记）。
> 统计口径、已知脏字段与免责说明见合集根目录 [README.md](../README.md)；引用任何数字前请先用 `query_hexbrain.py` 复核。

## 同类报告规模

| 指标 | 数值 | 口径 |
|---|---|---|
| 同类公开报告 | 76 条 | 弱点字段或标题命中本技能关键词 |
| 累计赏金 | $9,300 | 同上 |
| 有赏金报告占比 | 14.5%（11 条） | 同上 |
| 单条平均赏金 | $845 | 仅计有赏金样本 |
| 涉及厂商 | 32 家 | 同上 |
| 上位类别报告 | 193 条 | INJ（193），类别口径，仅供横向对比 |

## 弱点分布（CWE 对齐，按报告数）

| # | 类别 | 弱点 | 报告数 | 累计赏金 |
|---|---|---|---|---|
| 1 | INJ | CRLF Injection | 109 | $13,025 |
| 2 | INJ | Improper Neutralization of HTTP Headers for Scripting Syntax | 4 | $1,000 |

## 高产出厂商（同类报告数 Top）

| # | 厂商 | 报告数 | 累计赏金 |
|---|---|---|---|
| 1 | curl | 26 | — |
| 2 | Internet Bug Bounty | 5 | $2,100 |
| 3 | Mail.ru | 5 | — |
| 4 | Nextcloud | 4 | $100 |
| 5 | MariaDB | 3 | — |
| 6 | Legal Robot | 2 | — |
| 7 | New Relic | 2 | $500 |
| 8 | Node.js | 2 | — |

## 代表案例（同类，按赏金 Top）

| # | 报告 | 厂商 | 严重度 | 赏金 | 票数 | 标题 |
|---|---|---|---|---|---|---|
| 1 | [1200647](https://hackerone.com/reports/1200647) | Aiven Ltd | 严重 | $5,000 | 72 | Grafana RCE via SMTP server parameter injection |
| 2 | [590020](https://hackerone.com/reports/590020) | Internet Bug Bounty | 中 | $1,000 | 341 | CRLF Injection in urllib |
| 3 | [977851](https://hackerone.com/reports/977851) | Shopify | 中 | $1,000 | 67 | Cache poisoning via X-Forwarded-Host in www.shopify.com/partners/blog |
| 4 | [1878489](https://hackerone.com/reports/1878489) | Internet Bug Bounty | 中 | $600 | 10 | CRLF Injection in Nodejs ‘undici’ via host |
| 5 | [347439](https://hackerone.com/reports/347439) | New Relic | 中 | $500 | 60 | [synthetics.newrelic.com] SMTP header injection leads to (mass) arbitrary email sending |
| 6 | [409512](https://hackerone.com/reports/409512) | Internet Bug Bounty | 中 | $500 | 17 | mod_userdir CRLF injection (CVE-2016-4975) |
| 7 | [2147132](https://hackerone.com/reports/2147132) | Mozilla | 中 | $200 | 61 | Security bug https://bugzilla.mozilla.org/oauth/authorize - CRLF Header injection via "redirect_ |
| 8 | [1514359](https://hackerone.com/reports/1514359) | EXNESS | 中 | $200 | 15 | CRLF Injection - Http Response Splitting |
| 9 | [592864](https://hackerone.com/reports/592864) | Nextcloud | 中 | $100 | 15 | Non-admin users can trigger writes to memcached by entering a malicious server as a share URL |
| 10 | [242408](https://hackerone.com/reports/242408) | VK.com | 中 | $100 | 7 | Нет маркера на добавление песни в плейлист пользователя |

## 关联 CVE（含 CISA KEV 在野利用标记）

| CVE | 产品 | 标题 | KEV | EPSS |
|---|---|---|---|---|
| [CVE-2026-23760](https://nvd.nist.gov/vuln/detail/CVE-2026-23760) | SmarterMail | SmarterTools SmarterMail Authentication Bypass Using an Alternate Path or Channe | 是 | 0.9643 |
| [CVE-2026-24423](https://nvd.nist.gov/vuln/detail/CVE-2026-24423) | SmarterMail | SmarterTools SmarterMail Missing Authentication for Critical Function Vulnerabil | 是 | 0.8818 |
| [CVE-2016-10033](https://nvd.nist.gov/vuln/detail/CVE-2016-10033) | PHPMailer | PHPMailer Command Injection Vulnerability | 是 | — |
| [CVE-2017-16651](https://nvd.nist.gov/vuln/detail/CVE-2017-16651) | Roundcube Webmail | Roundcube Webmail File Disclosure Vulnerability | 是 | — |
| [CVE-2019-10149](https://nvd.nist.gov/vuln/detail/CVE-2019-10149) | Mail Transfer Agent (MTA) | Exim Mail Transfer Agent (MTA) Improper Input Validation | 是 | — |
| [CVE-2020-12641](https://nvd.nist.gov/vuln/detail/CVE-2020-12641) | Roundcube Webmail | Roundcube Webmail Remote Code Execution Vulnerability | 是 | — |
| [CVE-2020-13965](https://nvd.nist.gov/vuln/detail/CVE-2020-13965) | Webmail | Roundcube Webmail Cross-Site Scripting (XSS) Vulnerability | 是 | — |
| [CVE-2020-35730](https://nvd.nist.gov/vuln/detail/CVE-2020-35730) | Roundcube Webmail | Roundcube Webmail Cross-Site Scripting (XSS) Vulnerability | 是 | — |
| [CVE-2020-7247](https://nvd.nist.gov/vuln/detail/CVE-2020-7247) | OpenSMTPD | OpenSMTPD Remote Code Execution Vulnerability | 是 | — |
| [CVE-2021-20021](https://nvd.nist.gov/vuln/detail/CVE-2021-20021) | SonicWall Email Security | SonicWall Email Security Improper Privilege Management Vulnerability | 是 | — |

## 使用边界与复跑方式

- 这些是**已披露、已被厂商收单**的公开案例，用于选点、构造验证思路与判断厂商在意什么，不能推断目标一定存在同类问题。

- 赏金高低反映厂商定价与资产位置（主站 vs 边缘资产），**不等于严重度**；把「高赏金」直接写成「高危」是常见的报告退单原因。

- 复跑与下钻：

```bash

python query_hexbrain.py class INJ --limit 20

python query_hexbrain.py weakness "http headers" --limit 20

python query_hexbrain.py cve "Mail" --limit 20

python query_hexbrain.py skill 20 --limit 20

```