# 前端JS与API信息收集 · HexBrain 实战情报

> 数据来源：HexBrain 本地库 `hexbrain.db`（HackerOne 公开披露快照，共 15,236 条报告、$5,039,453 赏金、1,811 条 CVE 中 1,781 条带 CISA KEV 标记）。
> 统计口径、已知脏字段与免责说明见合集根目录 [README.md](../README.md)；引用任何数字前请先用 `query_hexbrain.py` 复核。

## 同类报告规模

| 指标 | 数值 | 口径 |
|---|---|---|
| 同类公开报告 | 2,244 条 | 弱点字段或标题命中本技能关键词 |
| 累计赏金 | $628,746 | 同上 |
| 有赏金报告占比 | 19.5%（438 条） | 同上 |
| 单条平均赏金 | $1,435 | 仅计有赏金样本 |
| 涉及厂商 | 266 家 | 同上 |
| 上位类别报告 | 1,618 条 | INFO（1,618），类别口径，仅供横向对比 |

## 弱点分布（CWE 对齐，按报告数）

| # | 类别 | 弱点 | 报告数 | 累计赏金 |
|---|---|---|---|---|
| 1 | INFO | Information Disclosure | 1,552 | $363,436 |
| 2 | INFO | Privacy Violation | 83 | $15,354 |
| 3 | INFO | Cleartext Storage of Sensitive Information | 74 | $4,380 |
| 4 | INFO | Insecure Storage of Sensitive Information | 55 | $47,580 |
| 5 | INFO | Cleartext Transmission of Sensitive Information | 45 | $12,169 |
| 6 | INFO | LLM06: Sensitive Information Disclosure | 5 | — |
| 7 | INFO | Exposure of Sensitive Information Due to Incompatible Policies | 2 | $250 |
| 8 | INFO | Use of Cache Containing Sensitive Information | 1 | — |

## 高产出厂商（同类报告数 Top）

| # | 厂商 | 报告数 | 累计赏金 |
|---|---|---|---|
| 1 | U.S. Dept Of Defense | 186 | $503 |
| 2 | HackerOne | 170 | $121,250 |
| 3 | Mail.ru | 147 | $35,400 |
| 4 | curl | 107 | — |
| 5 | Nextcloud | 101 | $3,208 |
| 6 | Shopify | 62 | $33,804 |
| 7 | Uber | 54 | $67,100 |
| 8 | Internet Bug Bounty | 46 | $29,281 |

## 代表案例（同类，按赏金 Top）

| # | 报告 | 厂商 | 严重度 | 赏金 | 票数 | 标题 |
|---|---|---|---|---|---|---|
| 1 | [591813](https://hackerone.com/reports/591813) | Uber | 严重 | $40,000 | 458 | [Pre-Submission][H1-4420-2019] API access to Phabricator on code.uberinternal.com from leaked ce |
| 2 | [455645](https://hackerone.com/reports/455645) | Snapchat | 严重 | $25,000 | 1191 | Exposed Kubernetes API - RCE/Exposed Creds |
| 3 | [745324](https://hackerone.com/reports/745324) | HackerOne | 严重 | $20,000 | 1642 | Account takeover via leaked session cookie |
| 4 | [767770](https://hackerone.com/reports/767770) | GitLab | 严重 | $20,000 | 133 | Private objects exposed through project import |
| 5 | [739737](https://hackerone.com/reports/739737) | PayPal | 严重 | $15,300 | 1409 | Token leak in security challenge flow allows retrieving victim's PayPal email and plain text pas |
| 6 | [231460](https://hackerone.com/reports/231460) | Snapchat | 严重 | $15,000 | 436 | Open prod Jenkins instance |
| 7 | [1024899](https://hackerone.com/reports/1024899) | Mail.ru | 严重 | $15,000 | 222 | file read on MCS servers via supplying a QCOW2 image with external backing file |
| 8 | [911606](https://hackerone.com/reports/911606) | Snapchat | 严重 | $15,000 | 137 | Leaked JFrog Artifactory  username and password exposed on GitHub - https://snapchat.jfrog.io |
| 9 | [2032716](https://hackerone.com/reports/2032716) | HackerOne | 严重 | $12,500 | 429 | An attacker can can view any hacker email via  /SaveCollaboratorsMutation operation name |
| 10 | [186230](https://hackerone.com/reports/186230) | HackerOne | 严重 | $12,500 | 269 | Internal attachments can be exported via "Export as .zip" feature |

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

python query_hexbrain.py weakness "information disclosure" --limit 20

python query_hexbrain.py cve "information disclosure" --limit 20

python query_hexbrain.py skill 04 --limit 20

```