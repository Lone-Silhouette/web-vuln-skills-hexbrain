# API信息收集 · HexBrain 实战情报

> 数据来源：HexBrain 本地库 `hexbrain.db`（HackerOne 公开披露快照，共 15,236 条报告、$5,039,453 赏金、1,811 条 CVE 中 1,781 条带 CISA KEV 标记）。
> 统计口径、已知脏字段与免责说明见合集根目录 [README.md](../README.md)；引用任何数字前请先用 `query_hexbrain.py` 复核。

## 同类报告规模

| 指标 | 数值 | 口径 |
|---|---|---|
| 同类公开报告 | 1,810 条 | 弱点字段或标题命中本技能关键词 |
| 累计赏金 | $436,360 | 同上 |
| 有赏金报告占比 | 20.7%（375 条） | 同上 |
| 单条平均赏金 | $1,164 | 仅计有赏金样本 |
| 涉及厂商 | 244 家 | 同上 |
| 上位类别报告 | 1,618 条 | INFO（1,618），类别口径，仅供横向对比 |

## 弱点分布（CWE 对齐，按报告数）

| # | 类别 | 弱点 | 报告数 | 累计赏金 |
|---|---|---|---|---|
| 1 | INFO | Information Disclosure | 1,552 | $363,436 |
| 2 | INFO | Privacy Violation | 83 | $15,354 |
| 3 | INFO | LLM06: Sensitive Information Disclosure | 5 | — |

## 高产出厂商（同类报告数 Top）

| # | 厂商 | 报告数 | 累计赏金 |
|---|---|---|---|
| 1 | HackerOne | 166 | $111,150 |
| 2 | U.S. Dept Of Defense | 126 | $510 |
| 3 | Mail.ru | 123 | $33,500 |
| 4 | Nextcloud | 88 | $3,682 |
| 5 | Shopify | 47 | $24,202 |
| 6 | Uber | 47 | $7,620 |
| 7 | VK.com | 37 | $13,500 |
| 8 | curl | 35 | — |

## 代表案例（同类，按赏金 Top）

| # | 报告 | 厂商 | 严重度 | 赏金 | 票数 | 标题 |
|---|---|---|---|---|---|---|
| 1 | [231460](https://hackerone.com/reports/231460) | Snapchat | 严重 | $15,000 | 436 | Open prod Jenkins instance |
| 2 | [3862641](https://hackerone.com/reports/3862641) | HackerOne | 严重 | $15,000 | 372 | IDOR allows user to access report details via reference.json endpoint |
| 3 | [1024899](https://hackerone.com/reports/1024899) | Mail.ru | 严重 | $15,000 | 222 | file read on MCS servers via supplying a QCOW2 image with external backing file |
| 4 | [911606](https://hackerone.com/reports/911606) | Snapchat | 严重 | $15,000 | 137 | Leaked JFrog Artifactory  username and password exposed on GitHub - https://snapchat.jfrog.io |
| 5 | [2032716](https://hackerone.com/reports/2032716) | HackerOne | 严重 | $12,500 | 429 | An attacker can can view any hacker email via  /SaveCollaboratorsMutation operation name |
| 6 | [186230](https://hackerone.com/reports/186230) | HackerOne | 严重 | $12,500 | 269 | Internal attachments can be exported via "Export as .zip" feature |
| 7 | [838635](https://hackerone.com/reports/838635) | LY Corporation | 严重 | $12,500 | 234 | Spring Actuator endpoints publicly available and broken authentication |
| 8 | [509924](https://hackerone.com/reports/509924) | GitLab | 严重 | $12,000 | 366 | JSON serialization of any Project model results in all Runner tokens being exposed through Quick |
| 9 | [663628](https://hackerone.com/reports/663628) | Snapchat | 严重 | $10,000 | 464 | Access to multiple production Grafana dashboards |
| 10 | [850447](https://hackerone.com/reports/850447) | GitLab | 严重 | $10,000 | 410 | gitlab-workhorse bypass in Gitlab::Middleware::Multipart allowing files in `allowed_paths` to be |

## 关联 CVE（含 CISA KEV 在野利用标记）

| CVE | 产品 | 标题 | KEV | EPSS |
|---|---|---|---|---|
| [CVE-2026-20805](https://nvd.nist.gov/vuln/detail/CVE-2026-20805) | Windows | Microsoft Windows Information Disclosure Vulnerability | 是 | 0.0746 |
| [CVE-2009-3960](https://nvd.nist.gov/vuln/detail/CVE-2009-3960) | BlazeDS | Adobe BlazeDS Information Disclosure Vulnerability | 是 | — |
| [CVE-2010-1428](https://nvd.nist.gov/vuln/detail/CVE-2010-1428) | JBoss | Red Hat JBoss Information Disclosure Vulnerability | 是 | — |
| [CVE-2013-0631](https://nvd.nist.gov/vuln/detail/CVE-2013-0631) | ColdFusion | Adobe ColdFusion Information Disclosure Vulnerability | 是 | — |
| [CVE-2013-1675](https://nvd.nist.gov/vuln/detail/CVE-2013-1675) | Firefox | Mozilla Firefox Information Disclosure Vulnerability | 是 | — |
| [CVE-2013-3896](https://nvd.nist.gov/vuln/detail/CVE-2013-3896) | Silverlight | Microsoft Silverlight Information Disclosure Vulnerability | 是 | — |
| [CVE-2013-7331](https://nvd.nist.gov/vuln/detail/CVE-2013-7331) | Internet Explorer | Microsoft Internet Explorer Information Disclosure Vulnerability | 是 | — |
| [CVE-2014-0160](https://nvd.nist.gov/vuln/detail/CVE-2014-0160) | OpenSSL | OpenSSL Information Disclosure Vulnerability | 是 | — |
| [CVE-2015-5317](https://nvd.nist.gov/vuln/detail/CVE-2015-5317) | Jenkins User Interface (UI) | Jenkins User Interface (UI) Information Disclosure Vulnerability | 是 | — |
| [CVE-2016-0162](https://nvd.nist.gov/vuln/detail/CVE-2016-0162) | Internet Explorer | Microsoft Internet Explorer Information Disclosure Vulnerability | 是 | — |

## 使用边界与复跑方式

- 这些是**已披露、已被厂商收单**的公开案例，用于选点、构造验证思路与判断厂商在意什么，不能推断目标一定存在同类问题。

- 赏金高低反映厂商定价与资产位置（主站 vs 边缘资产），**不等于严重度**；把「高赏金」直接写成「高危」是常见的报告退单原因。

- 复跑与下钻：

```bash

python query_hexbrain.py class INFO --limit 20

python query_hexbrain.py weakness "information disclosure" --limit 20

python query_hexbrain.py cve "Information Disclosure" --limit 20

python query_hexbrain.py skill 33 --limit 20

```