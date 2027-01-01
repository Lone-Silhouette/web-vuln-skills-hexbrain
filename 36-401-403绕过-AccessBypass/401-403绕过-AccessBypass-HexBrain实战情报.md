# 401-403绕过 · HexBrain 实战情报

> 数据来源：HexBrain 本地库 `hexbrain.db`（HackerOne 公开披露快照，共 15,236 条报告、$5,039,453 赏金、1,811 条 CVE 中 1,781 条带 CISA KEV 标记）。
> 统计口径、已知脏字段与免责说明见合集根目录 [README.md](../README.md)；引用任何数字前请先用 `query_hexbrain.py` 复核。

## 同类报告规模

| 指标 | 数值 | 口径 |
|---|---|---|
| 同类公开报告 | 830 条 | 弱点字段或标题命中本技能关键词 |
| 累计赏金 | $278,716 | 同上 |
| 有赏金报告占比 | 22.4%（186 条） | 同上 |
| 单条平均赏金 | $1,498 | 仅计有赏金样本 |
| 涉及厂商 | 166 家 | 同上 |
| 上位类别报告 | 1,303 条 | ACL（1,303），类别口径，仅供横向对比 |

## 弱点分布（CWE 对齐，按报告数）

| # | 类别 | 弱点 | 报告数 | 累计赏金 |
|---|---|---|---|---|
| 1 | ACL | Improper Access Control - Generic | 888 | $330,755 |
| 2 | ACL | Client-Side Enforcement of Server-Side Security | 20 | $11,116 |
| 3 | ACL | Forced Browsing | 14 | $810 |
| 4 | ACL | Missing Authorization | 7 | $3,120 |

## 高产出厂商（同类报告数 Top）

| # | 厂商 | 报告数 | 累计赏金 |
|---|---|---|---|
| 1 | Nextcloud | 90 | $9,770 |
| 2 | U.S. Dept Of Defense | 62 | — |
| 3 | Shopify | 48 | $20,800 |
| 4 | HackerOne | 37 | $5,000 |
| 5 | GitLab | 31 | $85,360 |
| 6 | Mail.ru | 31 | $39,550 |
| 7 | Node.js | 22 | $500 |
| 8 | GitHub | 14 | $10,000 |

## 代表案例（同类，按赏金 Top）

| # | 报告 | 厂商 | 严重度 | 赏金 | 票数 | 标题 |
|---|---|---|---|---|---|---|
| 1 | [2293343](https://hackerone.com/reports/2293343) | GitLab | 严重 | $35,000 | 989 | Account Takeover via Password Reset without user interactions |
| 2 | [1685822](https://hackerone.com/reports/1685822) | GitLab | 严重 | $22,300 | 89 | RepositoryPipeline allows importing of local git repos |
| 3 | [391217](https://hackerone.com/reports/391217) | Valve | 严重 | $20,000 | 638 | Getting all the CD keys of any game |
| 4 | [1177451](https://hackerone.com/reports/1177451) | Mail.ru | 严重 | $15,000 | 147 | [mcs.mail.ru] Пользователь с ролью наблюдателя может создавать ключи доступа для очереди сообщен |
| 5 | [446585](https://hackerone.com/reports/446585) | GitLab | 严重 | $11,000 | 762 | Exfiltrate and mutate repository and project data through injected templated service |
| 6 | [1901040](https://hackerone.com/reports/1901040) | GitHub | 严重 | $10,000 | 182 | Authentication bypass on gist.github.com through SSH Certificates |
| 7 | [863983](https://hackerone.com/reports/863983) | Mail.ru | 严重 | $8,000 | 374 | Cross-organization data access in city-mobil.ru |
| 8 | [2967634](https://hackerone.com/reports/2967634) | Reddit | 严重 | $7,500 | 296 | Exposed proxy allows to access internal reddit domains |
| 9 | [512973](https://hackerone.com/reports/512973) | Mail.ru | 严重 | $6,000 | 93 | Open Selenoid instance at 188.93.63.186 leads to LFR/SSRF. |
| 10 | [1098793](https://hackerone.com/reports/1098793) | GitLab | 严重 | $5,600 | 41 | Kroki Arbitrary File Read/Write |

## 可复用的绕过手法

| 手法 | 针对防护 | 漏洞类型 | 厂商 | 赏金 | 原始报告 |
|---|---|---|---|---|---|
| OAuth State Parameter Manipulation for Account Takeover | Login and identity checks | Authentication Bypass | Slack | $3,000 | [105133](https://hackerone.com/reports/105133) |

## 关联 CVE（含 CISA KEV 在野利用标记）

| CVE | 产品 | 标题 | KEV | EPSS |
|---|---|---|---|---|
| [CVE-2026-35616](https://nvd.nist.gov/vuln/detail/CVE-2026-35616) | FortiClient EMS | Fortinet FortiClient EMS Improper Access Control Vulnerability | 是 | 0.9398 |
| [CVE-2026-34908](https://nvd.nist.gov/vuln/detail/CVE-2026-34908) | UniFi OS | Ubiquiti UniFi OS Improper Access Control Vulnerability | 是 | 0.8890 |
| [CVE-2026-48907](https://nvd.nist.gov/vuln/detail/CVE-2026-48907) | Joomla Content Editor | Widget Factory Joomla Content Editor Improper Access Control Vulnerability | 是 | 0.8544 |
| [CVE-2026-56290](https://nvd.nist.gov/vuln/detail/CVE-2026-56290) | Page Builder | Joomlack Page Builder Improper Access Control Vulnerability | 是 | 0.3087 |
| [CVE-2026-33825](https://nvd.nist.gov/vuln/detail/CVE-2026-33825) | Defender | Microsoft Defender Insufficient Granularity of Access Control Vulnerability | 是 | 0.0687 |
| [CVE-2026-55255](https://nvd.nist.gov/vuln/detail/CVE-2026-55255) | Langflow | Langflow Authorization Bypass Through User-Controlled Key Vulnerability | 是 | 0.0089 |
| [CVE-2026-56155](https://nvd.nist.gov/vuln/detail/CVE-2026-56155) | Active Directory Federation Services | Microsoft Active Directory Federation Services Insufficient Granularity of Acces | 是 | 0.0035 |
| [CVE-2015-3306](https://nvd.nist.gov/vuln/detail/CVE-2015-3306) | ProFTPD | ProFTPD Improper Access Control Vulnerability | 是 | — |
| [CVE-2018-0147](https://nvd.nist.gov/vuln/detail/CVE-2018-0147) | Secure Access Control System (ACS) | Cisco Secure Access Control System Java Deserialization Vulnerability | 是 | — |
| [CVE-2018-13374](https://nvd.nist.gov/vuln/detail/CVE-2018-13374) | FortiOS and FortiADC | Fortinet FortiOS and FortiADC Improper Access Control Vulnerability | 是 | — |

## 使用边界与复跑方式

- 这些是**已披露、已被厂商收单**的公开案例，用于选点、构造验证思路与判断厂商在意什么，不能推断目标一定存在同类问题。

- 赏金高低反映厂商定价与资产位置（主站 vs 边缘资产），**不等于严重度**；把「高赏金」直接写成「高危」是常见的报告退单原因。

- 复跑与下钻：

```bash

python query_hexbrain.py class ACL --limit 20

python query_hexbrain.py weakness "improper access control" --limit 20

python query_hexbrain.py cve "Authorization Bypass" --limit 20

python query_hexbrain.py skill 36 --limit 20

```