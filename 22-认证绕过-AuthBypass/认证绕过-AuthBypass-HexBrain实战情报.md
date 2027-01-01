# 认证绕过 · HexBrain 实战情报

> 数据来源：HexBrain 本地库 `hexbrain.db`（HackerOne 公开披露快照，共 15,236 条报告、$5,039,453 赏金、1,811 条 CVE 中 1,781 条带 CISA KEV 标记）。
> 统计口径、已知脏字段与免责说明见合集根目录 [README.md](../README.md)；引用任何数字前请先用 `query_hexbrain.py` 复核。

## 同类报告规模

| 指标 | 数值 | 口径 |
|---|---|---|
| 同类公开报告 | 932 条 | 弱点字段或标题命中本技能关键词 |
| 累计赏金 | $344,579 | 同上 |
| 有赏金报告占比 | 20.9%（195 条） | 同上 |
| 单条平均赏金 | $1,767 | 仅计有赏金样本 |
| 涉及厂商 | 194 家 | 同上 |
| 上位类别报告 | 994 条 | AUTH（994），类别口径，仅供横向对比 |

## 弱点分布（CWE 对齐，按报告数）

| # | 类别 | 弱点 | 报告数 | 累计赏金 |
|---|---|---|---|---|
| 1 | AUTH | Improper Authentication - Generic | 955 | $302,799 |
| 2 | AUTH | Insufficiently Protected Credentials | 43 | $24,930 |
| 3 | AUTH | Authentication Bypass Using an Alternate Path or Channel | 28 | $22,600 |
| 4 | AUTH | Authentication Bypass by Primary Weakness | 19 | — |
| 5 | AUTH | Authentication Bypass | 6 | $8,000 |
| 6 | AUTH | Authentication Bypass by Spoofing | 2 | — |
| 7 | AUTH | Authentication Bypass by Capture-replay | 1 | $2,000 |

## 高产出厂商（同类报告数 Top）

| # | 厂商 | 报告数 | 累计赏金 |
|---|---|---|---|
| 1 | Shopify | 53 | $27,500 |
| 2 | curl | 46 | — |
| 3 | U.S. Dept Of Defense | 44 | — |
| 4 | Nextcloud | 42 | $9,450 |
| 5 | HackerOne | 37 | $27,500 |
| 6 | Uber | 36 | $50,100 |
| 7 | X / xAI | 31 | $2,100 |
| 8 | Mail.ru | 25 | $7,410 |

## 代表案例（同类，按赏金 Top）

| # | 报告 | 厂商 | 严重度 | 赏金 | 票数 | 标题 |
|---|---|---|---|---|---|---|
| 1 | [745324](https://hackerone.com/reports/745324) | HackerOne | 严重 | $20,000 | 1642 | Account takeover via leaked session cookie |
| 2 | [104935](https://hackerone.com/reports/104935) | Ivanti | 严重 | $15,000 | 890 | Ivanti Connect Secure - Auth Bypass via X-DSCGI-PATH Header |
| 3 | [1328546](https://hackerone.com/reports/1328546) | TikTok | 严重 | $15,000 | 219 | Incorrect authorization to the intelbot service leading to ticket information |
| 4 | [2443228](https://hackerone.com/reports/2443228) | TikTok | 严重 | $12,000 | 172 | Account Takeover via Authentication Bypass in TikTok Account Recovery |
| 5 | [976603](https://hackerone.com/reports/976603) | Superhuman (formerly Grammarly) | 严重 | $10,500 | 260 | Ability to DOS any organization's SSO and open up the door to account takeovers |
| 6 | [1901040](https://hackerone.com/reports/1901040) | GitHub | 严重 | $10,000 | 182 | Authentication bypass on gist.github.com through SSH Certificates |
| 7 | [173551](https://hackerone.com/reports/173551) | Uber | 严重 | $10,000 | 100 | password reset token leaking allowed for ATO of an Uber account |
| 8 | [136169](https://hackerone.com/reports/136169) | Uber | 严重 | $10,000 | 58 | OneLogin authentication bypass on WordPress sites |
| 9 | [1040786](https://hackerone.com/reports/1040786) | GitLab | 严重 | $10,000 | 36 | Exposure of a valid Gitlab-Workhorse JWT leading to various bad things |
| 10 | [105133](https://hackerone.com/reports/105133) | Ahsay | 严重 | $8,500 | 412 | AhsayCBS - JSON API Authentication Bypass to Admin |

## 可复用的绕过手法

| 手法 | 针对防护 | 漏洞类型 | 厂商 | 赏金 | 原始报告 |
|---|---|---|---|---|---|
| 2FA Race Condition Validation Bypass | Two-factor and verification codes | Authentication Bypass | Uber | $6,500 | [105133](https://hackerone.com/reports/105133) |
| OAuth State Parameter Manipulation for Account Takeover | Login and identity checks | Authentication Bypass | Slack | $3,000 | [105133](https://hackerone.com/reports/105133) |

## 关联 CVE（含 CISA KEV 在野利用标记）

| CVE | 产品 | 标题 | KEV | EPSS |
|---|---|---|---|---|
| [CVE-2026-23760](https://nvd.nist.gov/vuln/detail/CVE-2026-23760) | SmarterMail | SmarterTools SmarterMail Authentication Bypass Using an Alternate Path or Channe | 是 | 0.9643 |
| [CVE-2026-0257](https://nvd.nist.gov/vuln/detail/CVE-2026-0257) | PAN-OS | Palo Alto Networks PAN-OS Authentication Bypass Vulnerability | 是 | 0.9564 |
| [CVE-2026-20182](https://nvd.nist.gov/vuln/detail/CVE-2026-20182) | Catalyst SD-WAN | Cisco Catalyst SD-WAN Controller Authentication Bypass Vulnerability | 是 | 0.9109 |
| [CVE-2026-1603](https://nvd.nist.gov/vuln/detail/CVE-2026-1603) | Endpoint Manager (EPM) | Ivanti Endpoint Manager (EPM) Authentication Bypass Vulnerability | 是 | 0.8833 |
| [CVE-2026-20127](https://nvd.nist.gov/vuln/detail/CVE-2026-20127) | Catalyst SD-WAN Controller and Manager | Cisco Catalyst SD-WAN Controller and Manager Authentication Bypass Vulnerability | 是 | 0.8762 |
| [CVE-2026-24858](https://nvd.nist.gov/vuln/detail/CVE-2026-24858) | Multiple Products | Fortinet Multiple Products Authentication Bypass Using an Alternate Path or Chan | 是 | 0.8659 |
| [CVE-2026-50751](https://nvd.nist.gov/vuln/detail/CVE-2026-50751) | Security Gateway | Check Point Security Gateway Improper Authentication Vulnerability | 是 | 0.8535 |
| [CVE-2026-48558](https://nvd.nist.gov/vuln/detail/CVE-2026-48558) | SimpleHelp | SimpleHelp Authentication Bypass Vulnerability | 是 | 0.8025 |
| [CVE-2010-0738](https://nvd.nist.gov/vuln/detail/CVE-2010-0738) | JBoss | Red Hat JBoss Authentication Bypass Vulnerability | 是 | — |
| [CVE-2013-0625](https://nvd.nist.gov/vuln/detail/CVE-2013-0625) | ColdFusion | Adobe ColdFusion Authentication Bypass Vulnerability | 是 | — |

## 使用边界与复跑方式

- 这些是**已披露、已被厂商收单**的公开案例，用于选点、构造验证思路与判断厂商在意什么，不能推断目标一定存在同类问题。

- 赏金高低反映厂商定价与资产位置（主站 vs 边缘资产），**不等于严重度**；把「高赏金」直接写成「高危」是常见的报告退单原因。

- 复跑与下钻：

```bash

python query_hexbrain.py class AUTH --limit 20

python query_hexbrain.py weakness "improper authentication" --limit 20

python query_hexbrain.py cve "Authentication Bypass" --limit 20

python query_hexbrain.py skill 22 --limit 20

```