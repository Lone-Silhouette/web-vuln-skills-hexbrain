# SSRF服务端请求伪造 · HexBrain 实战情报

> 数据来源：HexBrain 本地库 `hexbrain.db`（HackerOne 公开披露快照，共 15,236 条报告、$5,039,453 赏金、1,811 条 CVE 中 1,781 条带 CISA KEV 标记）。
> 统计口径、已知脏字段与免责说明见合集根目录 [README.md](../README.md)；引用任何数字前请先用 `query_hexbrain.py` 复核。

## 同类报告规模

| 指标 | 数值 | 口径 |
|---|---|---|
| 同类公开报告 | 384 条 | 弱点字段或标题命中本技能关键词 |
| 累计赏金 | $210,217 | 同上 |
| 有赏金报告占比 | 30.7%（118 条） | 同上 |
| 单条平均赏金 | $1,782 | 仅计有赏金样本 |
| 涉及厂商 | 103 家 | 同上 |
| 上位类别报告 | 294 条 | SSRF（294），类别口径，仅供横向对比 |

## 弱点分布（CWE 对齐，按报告数）

| # | 类别 | 弱点 | 报告数 | 累计赏金 |
|---|---|---|---|---|
| 1 | SSRF | Server-Side Request Forgery (SSRF) | 329 | $178,559 |

## 高产出厂商（同类报告数 Top）

| # | 厂商 | 报告数 | 累计赏金 |
|---|---|---|---|
| 1 | Mail.ru | 41 | $21,900 |
| 2 | U.S. Dept Of Defense | 23 | $5,000 |
| 3 | Nextcloud | 22 | $1,200 |
| 4 | GitLab | 19 | $19,750 |
| 5 | GitHub Security Lab | 15 | $2,150 |
| 6 | Open-Xchange | 15 | $10,250 |
| 7 | curl | 13 | — |
| 8 | h1-ctf | 13 | — |

## 代表案例（同类，按赏金 Top）

| # | 报告 | 厂商 | 严重度 | 赏金 | 票数 | 标题 |
|---|---|---|---|---|---|---|
| 1 | [2262382](https://hackerone.com/reports/2262382) | HackerOne | 严重 | $25,000 | 529 | Server Side Request Forgery (SSRF) via Analytics Reports |
| 2 | [1406938](https://hackerone.com/reports/1406938) | Dropbox | 严重 | $17,576 | 302 | Full Response SSRF via Google Drive |
| 3 | [629102](https://hackerone.com/reports/629102) | Uber | 严重 | $10,000 | 610 | AWS EC2 Instance Metadata SSRF via Image URL Import |
| 4 | [826361](https://hackerone.com/reports/826361) | GitLab | 严重 | $10,000 | 359 | SSRF on project import via the remote_attachment_url on a Note |
| 5 | [1960765](https://hackerone.com/reports/1960765) | Reddit | 严重 | $6,000 | 344 | Blind SSRF to internal services in matrix preview_link API |
| 6 | [512973](https://hackerone.com/reports/512973) | Mail.ru | 严重 | $6,000 | 93 | Open Selenoid instance at 188.93.63.186 leads to LFR/SSRF. |
| 7 | [1409727](https://hackerone.com/reports/1409727) | Lark Technologies | 严重 | $5,000 | 124 | Full read SSRF via Lark Docs `import as docs` feature |
| 8 | [1547877](https://hackerone.com/reports/1547877) | Aiven Ltd | 严重 | $5,000 | 56 | [Kafka Connect] [JdbcSinkConnector][HttpSinkConnector] RCE by leveraging file upload via SQLite  |
| 9 | [776017](https://hackerone.com/reports/776017) | Kubernetes | 严重 | $5,000 | 21 | Half-Blind SSRF found in kube/cloud-controller-manager can be upgraded to complete SSRF (fully c |
| 10 | [2585385](https://hackerone.com/reports/2585385) | Internet Bug Bounty | 高 | $4,920 | 45 | important: Apache HTTP Server on WIndows UNC SSRF (CVE-2024-38472) |

## 可复用的绕过手法

| 手法 | 针对防护 | 漏洞类型 | 厂商 | 赏金 | 原始报告 |
|---|---|---|---|---|---|
| SSRF IPv6 Bracket Obfuscation Filter Bypass | Firewall | Server-Side Request Forgery | Twitter | $8,400 | [3105](https://hackerone.com/reports/3105) |
| DNS Rebinding SSRF Patch Bypass | Earlier fixes | Server-Side Request Forgery | Airbnb | $5,000 | [629102](https://hackerone.com/reports/629102) |

## 常见 payload 形态

| 分类 | 名称 | payload |
|---|---|---|
| SSRF | AWS EC2 IMDSv2 Token Header Extraction | `PUT http://169.254.169.254/latest/api/token (Header: X-aws-ec2-metadata-token-ttl-seconds: 21600)` |
| SSRF | AWS EC2 Instance Metadata v1 | `http://169.254.169.254/latest/meta-data/iam/security-credentials/` |
| ssrf | AWS IMDSv1 Metadata Exfiltration | `http://169.254.169.254/latest/meta-data/iam/security-credentials/` |
| ssrf | AWS IMDSv2 Token Negotiation Bypass | `curl -X PUT 'http://169.254.169.254/latest/api/token' -H 'X-aws-ec2-metadata-token-ttl-seconds: 21600'` |
| ssrf | Azure Instance Metadata | `http://169.254.169.254/metadata/instance?api-version=2021-02-01 -H 'Metadata: true'` |
| ssrf | DNS Rebinding / Localhost Dword IP | `http://2130706433/` |
| SSRF | Google Cloud Compute Engine Metadata | `http://metadata.google.internal/computeMetadata/v1/instance/service-accounts/default/token (Header: Metadata-Flavor: Google)` |
| ssrf | Google Cloud Metadata Exfiltration | `http://metadata.google.internal/computeMetadata/v1/instance/service-accounts/default/token -H 'Metadata-Flavor: Google'` |
| ssrf | IPv6 Compressed Localhost Bypass | `http://[::1]:8080/` |

## 关联 CVE（含 CISA KEV 在野利用标记）

| CVE | 产品 | 标题 | KEV | EPSS |
|---|---|---|---|---|
| [CVE-2026-20230](https://nvd.nist.gov/vuln/detail/CVE-2026-20230) | Unified Communications Manager | Cisco Unified Communications Manager Server-Side Request Forgery (SSRF) Vulnerab | 是 | 0.8853 |
| [CVE-2026-15409](https://nvd.nist.gov/vuln/detail/CVE-2026-15409) | SMA1000 Appliances | SonicWall SMA1000 Appliances Server-Side Request Forgery Vulnerability | 是 | 0.0679 |
| [CVE-2016-3718](https://nvd.nist.gov/vuln/detail/CVE-2016-3718) | ImageMagick | ImageMagick Server-Side Request Forgery (SSRF) Vulnerability | 是 | — |
| [CVE-2019-9621](https://nvd.nist.gov/vuln/detail/CVE-2019-9621) | Zimbra Collaboration Suite (ZCS) | Synacor Zimbra Collaboration Suite (ZCS) Server-Side Request Forgery (SSRF) Vuln | 是 | — |
| [CVE-2020-7796](https://nvd.nist.gov/vuln/detail/CVE-2020-7796) | Zimbra Collaboration Suite | Synacor Zimbra Collaboration Suite (ZCS) Server-Side Request Forgery Vulnerabili | 是 | — |
| [CVE-2021-21311](https://nvd.nist.gov/vuln/detail/CVE-2021-21311) | Adminer | Adminer Server-Side Request Forgery Vulnerability | 是 | — |
| [CVE-2021-21973](https://nvd.nist.gov/vuln/detail/CVE-2021-21973) | vCenter Server and Cloud Foundation | VMware vCenter Server and Cloud Foundation Server Side Request Forgery (SSRF) Vu | 是 | — |
| [CVE-2021-22054](https://nvd.nist.gov/vuln/detail/CVE-2021-22054) | Workspace One UEM | Omnissa Workspace ONE Server-Side Request Forgery | 是 | — |
| [CVE-2021-22175](https://nvd.nist.gov/vuln/detail/CVE-2021-22175) | GitLab | GitLab Server-Side Request Forgery (SSRF) Vulnerability | 是 | — |
| [CVE-2021-27103](https://nvd.nist.gov/vuln/detail/CVE-2021-27103) | FTA | Accellion FTA Server-Side Request Forgery (SSRF) Vulnerability | 是 | — |

## 使用边界与复跑方式

- 这些是**已披露、已被厂商收单**的公开案例，用于选点、构造验证思路与判断厂商在意什么，不能推断目标一定存在同类问题。

- 赏金高低反映厂商定价与资产位置（主站 vs 边缘资产），**不等于严重度**；把「高赏金」直接写成「高危」是常见的报告退单原因。

- 复跑与下钻：

```bash

python query_hexbrain.py class SSRF --limit 20

python query_hexbrain.py weakness "server-side request forgery" --limit 20

python query_hexbrain.py cve "Server-Side Request Forgery" --limit 20

python query_hexbrain.py skill 11 --limit 20

```