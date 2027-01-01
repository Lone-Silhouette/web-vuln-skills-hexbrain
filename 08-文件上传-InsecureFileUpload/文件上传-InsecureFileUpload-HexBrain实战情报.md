# 文件上传 · HexBrain 实战情报

> 数据来源：HexBrain 本地库 `hexbrain.db`（HackerOne 公开披露快照，共 15,236 条报告、$5,039,453 赏金、1,811 条 CVE 中 1,781 条带 CISA KEV 标记）。
> 统计口径、已知脏字段与免责说明见合集根目录 [README.md](../README.md)；引用任何数字前请先用 `query_hexbrain.py` 复核。

## 同类报告规模

| 指标 | 数值 | 口径 |
|---|---|---|
| 同类公开报告 | 228 条 | 弱点字段或标题命中本技能关键词 |
| 累计赏金 | $96,508 | 同上 |
| 有赏金报告占比 | 33.8%（77 条） | 同上 |
| 单条平均赏金 | $1,253 | 仅计有赏金样本 |
| 涉及厂商 | 93 家 | 同上 |
| 上位类别报告 | 1,503 条 | RCE（1,310） + INJ（193），类别口径，仅供横向对比 |

## 弱点分布（CWE 对齐，按报告数）

| # | 类别 | 弱点 | 报告数 | 累计赏金 |
|---|---|---|---|---|
| 1 | RCE | Unrestricted Upload of File with Dangerous Type | 13 | $7,750 |

## 高产出厂商（同类报告数 Top）

| # | 厂商 | 报告数 | 累计赏金 |
|---|---|---|---|
| 1 | U.S. Dept Of Defense | 19 | $3 |
| 2 | Nextcloud | 15 | $202 |
| 3 | curl | 14 | — |
| 4 | Mail.ru | 13 | $7,910 |
| 5 | HackerOne | 7 | $2,500 |
| 6 | Pornhub | 7 | $4,650 |
| 7 | GitLab | 5 | $49,602 |
| 8 | Rocket.Chat | 5 | — |

## 代表案例（同类，按赏金 Top）

| # | 报告 | 厂商 | 严重度 | 赏金 | 票数 | 标题 |
|---|---|---|---|---|---|---|
| 1 | [1439593](https://hackerone.com/reports/1439593) | GitLab | 严重 | $29,000 | 329 | Arbitrary file read  via the bulk imports UploadsPipeline |
| 2 | [827052](https://hackerone.com/reports/827052) | GitLab | 严重 | $20,000 | 1503 | Arbitrary file read via the UploadsRewriter when moving and issue |
| 3 | [1547877](https://hackerone.com/reports/1547877) | Aiven Ltd | 严重 | $5,000 | 56 | [Kafka Connect] [JdbcSinkConnector][HttpSinkConnector] RCE by leveraging file upload via SQLite  |
| 4 | [3031518](https://hackerone.com/reports/3031518) | Internet Bug Bounty | 高 | $4,323 | 56 | CVE-2025-24813: Remote Code Execution and/or Information disclosure and/or malicious content add |
| 5 | [807440](https://hackerone.com/reports/807440) | GitHub Security Lab | 高 | $4,000 | 283 | Java (Maven): Actually fix the use of insecure protocol to download/upload artifacts |
| 6 | [854032](https://hackerone.com/reports/854032) | Mail.ru | 高 | $3,000 | 404 | Unrestricted file upload on [ambassador.mail.ru] |
| 7 | [1062888](https://hackerone.com/reports/1062888) | TikTok | 高 | $2,727 | 162 | External SSRF and Local File Read via video upload due to vulnerable FFmpeg HLS processing |
| 8 | [887321](https://hackerone.com/reports/887321) | HackerOne | 高 | $2,500 | 210 | Uploading large payload on domain instructions causes server-side DoS |
| 9 | [767348](https://hackerone.com/reports/767348) | GitHub Security Lab | 高 | $2,300 | 33 | Java (Maven): Use of insecure protocol to download/upload artifacts |
| 10 | [833080](https://hackerone.com/reports/833080) | Slack | 高 | $1,500 | 101 | Tricking the "Create snippet" feature into displaying the wrong filetype can lead to RCE on Slac |

## 可复用的绕过手法

| 手法 | 针对防护 | 漏洞类型 | 厂商 | 赏金 | 原始报告 |
|---|---|---|---|---|---|
| Regex Multiline SSTI Filter Bypass | Input filters and sanitisers | Remote Code Execution | Uber | $12,000 | [97229](https://hackerone.com/reports/97229) |
| Null Byte Truncation in File Extension Filter | Input filters and sanitisers | Remote Code Execution | Grab | $7,500 | [96656](https://hackerone.com/reports/96656) |

## 关联 CVE（含 CISA KEV 在野利用标记）

| CVE | 产品 | 标题 | KEV | EPSS |
|---|---|---|---|---|
| [CVE-2026-48908](https://nvd.nist.gov/vuln/detail/CVE-2026-48908) | SP Page Builder | JoomShaper SP Page Builder Unrestricted Upload of File with Dangerous Type Vulne | 是 | 0.8918 |
| [CVE-2026-48939](https://nvd.nist.gov/vuln/detail/CVE-2026-48939) | iCagenda | iCagenda Unrestricted Upload of File with Dangerous Type Vulnerability | 是 | 0.2007 |
| [CVE-2026-56291](https://nvd.nist.gov/vuln/detail/CVE-2026-56291) | Forms | Balbooa Forms Unrestricted Upload of File with Dangerous Type Vulnerability | 是 | 0.1485 |
| [CVE-2017-11317](https://nvd.nist.gov/vuln/detail/CVE-2017-11317) | User Interface (UI) for ASP.NET AJAX | Telerik UI for ASP.NET AJAX Unrestricted File Upload Vulnerability | 是 | — |
| [CVE-2018-15961](https://nvd.nist.gov/vuln/detail/CVE-2018-15961) | ColdFusion | Adobe ColdFusion Unrestricted File Upload Vulnerability | 是 | — |
| [CVE-2018-4063](https://nvd.nist.gov/vuln/detail/CVE-2018-4063) | AirLink ALEOS | Sierra Wireless AirLink ALEOS Unrestricted Upload of File with Dangerous Type Vu | 是 | — |
| [CVE-2019-8394](https://nvd.nist.gov/vuln/detail/CVE-2019-8394) | ManageEngine | Zoho ManageEngine ServiceDesk Plus (SDP) File Upload Vulnerability | 是 | — |
| [CVE-2020-10189](https://nvd.nist.gov/vuln/detail/CVE-2020-10189) | ManageEngine | Zoho ManageEngine Desktop Central File Upload Vulnerability | 是 | — |
| [CVE-2021-20022](https://nvd.nist.gov/vuln/detail/CVE-2021-20022) | SonicWall Email Security | SonicWall Email Security Unrestricted Upload of File Vulnerability | 是 | — |
| [CVE-2021-22005](https://nvd.nist.gov/vuln/detail/CVE-2021-22005) | vCenter Server | VMware vCenter Server File Upload Vulnerability | 是 | — |

## 使用边界与复跑方式

- 这些是**已披露、已被厂商收单**的公开案例，用于选点、构造验证思路与判断厂商在意什么，不能推断目标一定存在同类问题。

- 赏金高低反映厂商定价与资产位置（主站 vs 边缘资产），**不等于严重度**；把「高赏金」直接写成「高危」是常见的报告退单原因。

- 复跑与下钻：

```bash

python query_hexbrain.py class RCE --limit 20

python query_hexbrain.py weakness "unrestricted upload" --limit 20

python query_hexbrain.py cve "Unrestricted Upload" --limit 20

python query_hexbrain.py skill 08 --limit 20

```