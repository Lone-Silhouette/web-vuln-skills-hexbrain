# 路径穿越与文件包含 · HexBrain 实战情报

> 数据来源：HexBrain 本地库 `hexbrain.db`（HackerOne 公开披露快照，共 15,236 条报告、$5,039,453 赏金、1,811 条 CVE 中 1,781 条带 CISA KEV 标记）。
> 统计口径、已知脏字段与免责说明见合集根目录 [README.md](../README.md)；引用任何数字前请先用 `query_hexbrain.py` 复核。

## 同类报告规模

| 指标 | 数值 | 口径 |
|---|---|---|
| 同类公开报告 | 356 条 | 弱点字段或标题命中本技能关键词 |
| 累计赏金 | $171,130 | 同上 |
| 有赏金报告占比 | 17.7%（63 条） | 同上 |
| 单条平均赏金 | $2,716 | 仅计有赏金样本 |
| 涉及厂商 | 88 家 | 同上 |
| 上位类别报告 | 273 条 | TRAV（273），类别口径，仅供横向对比 |

## 弱点分布（CWE 对齐，按报告数）

| # | 类别 | 弱点 | 报告数 | 累计赏金 |
|---|---|---|---|---|
| 1 | TRAV | Path Traversal | 264 | $140,999 |
| 2 | TRAV | Externally Controlled Reference to a Resource in Another Sphere | 13 | $2,000 |
| 3 | TRAV | Path Traversal: '.../...//' | 6 | $1,000 |
| 4 | TRAV | External Control of File Name or Path | 5 | — |
| 5 | TRAV | Relative Path Traversal | 3 | — |
| 6 | TRAV | PHP Local File Inclusion | 1 | $500 |
| 7 | TRAV | Path Traversal: 'dir\..\..\filename' | 1 | — |

## 高产出厂商（同类报告数 Top）

| # | 厂商 | 报告数 | 累计赏金 |
|---|---|---|---|
| 1 | Node.js third-party modules | 67 | — |
| 2 | U.S. Dept Of Defense | 55 | $502 |
| 3 | curl | 24 | — |
| 4 | Mail.ru | 23 | $13,600 |
| 5 | Internet Bug Bounty | 11 | $15,955 |
| 6 | Nextcloud | 10 | $1,750 |
| 7 | Node.js | 7 | — |
| 8 | GitLab | 6 | $91,000 |

## 代表案例（同类，按赏金 Top）

| # | 报告 | 厂商 | 严重度 | 赏金 | 票数 | 标题 |
|---|---|---|---|---|---|---|
| 1 | [1439593](https://hackerone.com/reports/1439593) | GitLab | 严重 | $29,000 | 329 | Arbitrary file read  via the bulk imports UploadsPipeline |
| 2 | [827052](https://hackerone.com/reports/827052) | GitLab | 严重 | $20,000 | 1503 | Arbitrary file read via the UploadsRewriter when moving and issue |
| 3 | [1132378](https://hackerone.com/reports/1132378) | GitLab | 严重 | $16,000 | 194 | Arbitrary file read during project import |
| 4 | [733072](https://hackerone.com/reports/733072) | GitLab | 严重 | $12,000 | 142 | Path traversal, to RCE |
| 5 | [822262](https://hackerone.com/reports/822262) | GitLab | 严重 | $12,000 | 88 | Path traversal in Nuget Package Registry |
| 6 | [3962925](https://hackerone.com/reports/3962925) | Basecamp | 严重 | $9,337 | 55 | Launchpad file read leaks production keys |
| 7 | [2995025](https://hackerone.com/reports/2995025) | Mozilla | 严重 | $6,000 | 173 | Mozilla VPN Clients: RCE via file write and path traversal |
| 8 | [518641](https://hackerone.com/reports/518641) | Mail.ru | 严重 | $6,000 | 40 | LRF on shared.mail.ru due to "markdown" plugin |
| 9 | [713006](https://hackerone.com/reports/713006) | Keybase | 严重 | $5,000 | 196 | Keybase client (Windows 10): Write files anywhere in userland using relative path in "download a |
| 10 | [3712279](https://hackerone.com/reports/3712279) | PortSwigger Web Security | 严重 | $5,000 | 176 | Burp Suite Professional: browser-powered crawl can write attacker-controlled files through file  |

## 可复用的绕过手法

| 手法 | 针对防护 | 漏洞类型 | 厂商 | 赏金 | 原始报告 |
|---|---|---|---|---|---|
| Double URL Encoding Directory Traversal Bypass | Input filters and sanitisers | Path Traversal | WordPress | $1,500 | [87902](https://hackerone.com/reports/87902) |

## 常见 payload 形态

| 分类 | 名称 | payload |
|---|---|---|
| TRAV | Linux /etc/passwd Extraction | `../../../../../../../../../../etc/passwd` |
| TRAV | Windows win.ini Target via Nulled Extension | `..\..\..\..\..\..\..\..\windows\win.ini%00.txt` |

## 关联 CVE（含 CISA KEV 在野利用标记）

| CVE | 产品 | 标题 | KEV | EPSS |
|---|---|---|---|---|
| [CVE-2026-34909](https://nvd.nist.gov/vuln/detail/CVE-2026-34909) | UniFi OS | Ubiquiti UniFi OS Path Traversal Vulnerability | 是 | 0.6924 |
| [CVE-2026-48282](https://nvd.nist.gov/vuln/detail/CVE-2026-48282) | ColdFusion | Adobe ColdFusion Path Traversal Vulnerability | 是 | 0.4239 |
| [CVE-2026-20262](https://nvd.nist.gov/vuln/detail/CVE-2026-20262) | Catalyst SD-WAN Manager | Cisco Catalyst SD-WAN Manager Directory or Path Traversal Vulnerability | 是 | 0.2912 |
| [CVE-2026-34926](https://nvd.nist.gov/vuln/detail/CVE-2026-34926) | Apex One | Trend Micro Apex One (On-Premise) Directory Traversal Vulnerability | 是 | 0.1342 |
| [CVE-2010-2861](https://nvd.nist.gov/vuln/detail/CVE-2010-2861) | ColdFusion | Adobe ColdFusion Directory Traversal Vulnerability | 是 | — |
| [CVE-2013-0629](https://nvd.nist.gov/vuln/detail/CVE-2013-0629) | ColdFusion | Adobe ColdFusion Directory Traversal Vulnerability | 是 | — |
| [CVE-2014-0130](https://nvd.nist.gov/vuln/detail/CVE-2014-0130) | Ruby on Rails | Ruby on Rails Directory Traversal Vulnerability | 是 | — |
| [CVE-2014-0780](https://nvd.nist.gov/vuln/detail/CVE-2014-0780) | Web Studio | InduSoft Web Studio NTWebServer Directory Traversal Vulnerability | 是 | — |
| [CVE-2015-0016](https://nvd.nist.gov/vuln/detail/CVE-2015-0016) | Windows | Microsoft Windows TS WebProxy Directory Traversal Vulnerability | 是 | — |
| [CVE-2015-0666](https://nvd.nist.gov/vuln/detail/CVE-2015-0666) | Prime Data Center Network Manager (DCNM) | Cisco Prime Data Center Network Manager (DCNM) Directory Traversal Vulnerability | 是 | — |

## 使用边界与复跑方式

- 这些是**已披露、已被厂商收单**的公开案例，用于选点、构造验证思路与判断厂商在意什么，不能推断目标一定存在同类问题。

- 赏金高低反映厂商定价与资产位置（主站 vs 边缘资产），**不等于严重度**；把「高赏金」直接写成「高危」是常见的报告退单原因。

- 复跑与下钻：

```bash

python query_hexbrain.py class TRAV --limit 20

python query_hexbrain.py weakness "path traversal" --limit 20

python query_hexbrain.py cve "Path Traversal" --limit 20

python query_hexbrain.py skill 09 --limit 20

```