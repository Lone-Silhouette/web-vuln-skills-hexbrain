# 目录与敏感文件爆破 · HexBrain 实战情报

> 数据来源：HexBrain 本地库 `hexbrain.db`（HackerOne 公开披露快照，共 15,236 条报告、$5,039,453 赏金、1,811 条 CVE 中 1,781 条带 CISA KEV 标记）。
> 统计口径、已知脏字段与免责说明见合集根目录 [README.md](../README.md)；引用任何数字前请先用 `query_hexbrain.py` 复核。

## 同类报告规模

| 指标 | 数值 | 口径 |
|---|---|---|
| 同类公开报告 | 1,811 条 | 弱点字段或标题命中本技能关键词 |
| 累计赏金 | $481,443 | 同上 |
| 有赏金报告占比 | 18.7%（339 条） | 同上 |
| 单条平均赏金 | $1,420 | 仅计有赏金样本 |
| 涉及厂商 | 238 家 | 同上 |
| 上位类别报告 | 1,618 条 | INFO（1,618），类别口径，仅供横向对比 |

## 弱点分布（CWE 对齐，按报告数）

| # | 类别 | 弱点 | 报告数 | 累计赏金 |
|---|---|---|---|---|
| 1 | INFO | Information Disclosure | 1,552 | $363,436 |
| 2 | INFO | Cleartext Storage of Sensitive Information | 74 | $4,380 |
| 3 | INFO | Insecure Storage of Sensitive Information | 55 | $47,580 |
| 4 | INFO | Cleartext Transmission of Sensitive Information | 45 | $12,169 |
| 5 | INFO | Information Exposure Through Directory Listing | 36 | $1,250 |
| 6 | INFO | File and Directory Information Exposure | 11 | — |
| 7 | INFO | LLM06: Sensitive Information Disclosure | 5 | — |
| 8 | INFO | Exposure of Sensitive Information Due to Incompatible Policies | 2 | $250 |

## 高产出厂商（同类报告数 Top）

| # | 厂商 | 报告数 | 累计赏金 |
|---|---|---|---|
| 1 | HackerOne | 154 | $99,150 |
| 2 | U.S. Dept Of Defense | 149 | $500 |
| 3 | Mail.ru | 123 | $33,650 |
| 4 | Nextcloud | 89 | $1,858 |
| 5 | curl | 59 | — |
| 6 | Uber | 49 | $52,600 |
| 7 | Shopify | 45 | $29,502 |
| 8 | GitLab | 36 | $42,800 |

## 代表案例（同类，按赏金 Top）

| # | 报告 | 厂商 | 严重度 | 赏金 | 票数 | 标题 |
|---|---|---|---|---|---|---|
| 1 | [591813](https://hackerone.com/reports/591813) | Uber | 严重 | $40,000 | 458 | [Pre-Submission][H1-4420-2019] API access to Phabricator on code.uberinternal.com from leaked ce |
| 2 | [455645](https://hackerone.com/reports/455645) | Snapchat | 严重 | $25,000 | 1191 | Exposed Kubernetes API - RCE/Exposed Creds |
| 3 | [767770](https://hackerone.com/reports/767770) | GitLab | 严重 | $20,000 | 133 | Private objects exposed through project import |
| 4 | [231460](https://hackerone.com/reports/231460) | Snapchat | 严重 | $15,000 | 436 | Open prod Jenkins instance |
| 5 | [1024899](https://hackerone.com/reports/1024899) | Mail.ru | 严重 | $15,000 | 222 | file read on MCS servers via supplying a QCOW2 image with external backing file |
| 6 | [911606](https://hackerone.com/reports/911606) | Snapchat | 严重 | $15,000 | 137 | Leaked JFrog Artifactory  username and password exposed on GitHub - https://snapchat.jfrog.io |
| 7 | [2032716](https://hackerone.com/reports/2032716) | HackerOne | 严重 | $12,500 | 429 | An attacker can can view any hacker email via  /SaveCollaboratorsMutation operation name |
| 8 | [186230](https://hackerone.com/reports/186230) | HackerOne | 严重 | $12,500 | 269 | Internal attachments can be exported via "Export as .zip" feature |
| 9 | [509924](https://hackerone.com/reports/509924) | GitLab | 严重 | $12,000 | 366 | JSON serialization of any Project model results in all Runner tokens being exposed through Quick |
| 10 | [663628](https://hackerone.com/reports/663628) | Snapchat | 严重 | $10,000 | 464 | Access to multiple production Grafana dashboards |

## 可复用的绕过手法

| 手法 | 针对防护 | 漏洞类型 | 厂商 | 赏金 | 原始报告 |
|---|---|---|---|---|---|
| Regex Multiline SSTI Filter Bypass | Input filters and sanitisers | Remote Code Execution | Uber | $12,000 | [97229](https://hackerone.com/reports/97229) |
| Null Byte Truncation in File Extension Filter | Input filters and sanitisers | Remote Code Execution | Grab | $7,500 | [96656](https://hackerone.com/reports/96656) |
| Double URL Encoding Directory Traversal Bypass | Input filters and sanitisers | Path Traversal | WordPress | $1,500 | [87902](https://hackerone.com/reports/87902) |

## 关联 CVE（含 CISA KEV 在野利用标记）

| CVE | 产品 | 标题 | KEV | EPSS |
|---|---|---|---|---|
| [CVE-2026-20133](https://nvd.nist.gov/vuln/detail/CVE-2026-20133) | Catalyst SD-WAN Manager | Cisco Catalyst SD-WAN Manager Exposure of Sensitive Information to an Unauthoriz | 是 | 0.3529 |
| [CVE-2026-20805](https://nvd.nist.gov/vuln/detail/CVE-2026-20805) | Windows | Microsoft Windows Information Disclosure Vulnerability | 是 | 0.0746 |
| [CVE-2009-3960](https://nvd.nist.gov/vuln/detail/CVE-2009-3960) | BlazeDS | Adobe BlazeDS Information Disclosure Vulnerability | 是 | — |
| [CVE-2010-1428](https://nvd.nist.gov/vuln/detail/CVE-2010-1428) | JBoss | Red Hat JBoss Information Disclosure Vulnerability | 是 | — |
| [CVE-2013-0631](https://nvd.nist.gov/vuln/detail/CVE-2013-0631) | ColdFusion | Adobe ColdFusion Information Disclosure Vulnerability | 是 | — |
| [CVE-2013-1675](https://nvd.nist.gov/vuln/detail/CVE-2013-1675) | Firefox | Mozilla Firefox Information Disclosure Vulnerability | 是 | — |
| [CVE-2013-3896](https://nvd.nist.gov/vuln/detail/CVE-2013-3896) | Silverlight | Microsoft Silverlight Information Disclosure Vulnerability | 是 | — |
| [CVE-2013-7331](https://nvd.nist.gov/vuln/detail/CVE-2013-7331) | Internet Explorer | Microsoft Internet Explorer Information Disclosure Vulnerability | 是 | — |
| [CVE-2014-0160](https://nvd.nist.gov/vuln/detail/CVE-2014-0160) | OpenSSL | OpenSSL Information Disclosure Vulnerability | 是 | — |
| [CVE-2015-5317](https://nvd.nist.gov/vuln/detail/CVE-2015-5317) | Jenkins User Interface (UI) | Jenkins User Interface (UI) Information Disclosure Vulnerability | 是 | — |

## 使用边界与复跑方式

- 这些是**已披露、已被厂商收单**的公开案例，用于选点、构造验证思路与判断厂商在意什么，不能推断目标一定存在同类问题。

- 赏金高低反映厂商定价与资产位置（主站 vs 边缘资产），**不等于严重度**；把「高赏金」直接写成「高危」是常见的报告退单原因。

- 复跑与下钻：

```bash

python query_hexbrain.py class INFO --limit 20

python query_hexbrain.py weakness "directory listing" --limit 20

python query_hexbrain.py cve "information disclosure" --limit 20

python query_hexbrain.py skill 03 --limit 20

```