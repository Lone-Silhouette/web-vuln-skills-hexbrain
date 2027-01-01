# 框架与组件已知漏洞 · HexBrain 实战情报

> 数据来源：HexBrain 本地库 `hexbrain.db`（HackerOne 公开披露快照，共 15,236 条报告、$5,039,453 赏金、1,811 条 CVE 中 1,781 条带 CISA KEV 标记）。
> 统计口径、已知脏字段与免责说明见合集根目录 [README.md](../README.md)；引用任何数字前请先用 `query_hexbrain.py` 复核。

## CVE 库规模

| 指标 | 数值 |
|---|---|
| 收录 CVE | 1,811 条 |
| CISA KEV 标记（已知在野利用） | 1,781 条 |
| 带非零 EPSS 概率 | 100 条 |

## 受影响产品 Top 15

| # | 产品 | CVE 数 |
|---|---|---|
| 1 | Windows | 175 |
| 2 | Multiple Products | 89 |
| 3 | Chromium V8 | 41 |
| 4 | Internet Explorer | 36 |
| 5 | Kernel | 35 |
| 6 | Flash Player | 33 |
| 7 | Office | 30 |
| 8 | Win32k | 25 |
| 9 | Zimbra Collaboration Suite (ZCS) | 17 |
| 10 | Exchange Server | 17 |
| 11 | ColdFusion | 16 |
| 12 | IOS and IOS XE Software | 14 |
| 13 | PAN-OS | 13 |
| 14 | Mobile Devices | 13 |
| 15 | Acrobat and Reader | 13 |

## EPSS 概率最高的条目

| CVE | 产品 | 标题 | EPSS |
|---|---|---|---|
| [CVE-2026-10520](https://nvd.nist.gov/vuln/detail/CVE-2026-10520) | Sentry | Ivanti Sentry OS Command Injection Vulnerability | 0.9992 |
| [CVE-2026-39987](https://nvd.nist.gov/vuln/detail/CVE-2026-39987) | Marimo | Marimo Remote Code Execution Vulnerability | 0.9974 |
| [CVE-2026-24061](https://nvd.nist.gov/vuln/detail/CVE-2026-24061) | InetUtils | GNU InetUtils Argument Injection Vulnerability | 0.9898 |
| [CVE-2026-1281](https://nvd.nist.gov/vuln/detail/CVE-2026-1281) | Endpoint Manager Mobile (EPMM) | Ivanti Endpoint Manager Mobile (EPMM) Code Injection Vulnerability | 0.9869 |
| [CVE-2026-1340](https://nvd.nist.gov/vuln/detail/CVE-2026-1340) | Endpoint Manager Mobile (EPMM) | Ivanti Endpoint Manager Mobile (EPMM) Code Injection Vulnerability | 0.9864 |
| [CVE-2026-41940](https://nvd.nist.gov/vuln/detail/CVE-2026-41940) | cPanel & WHM and WP2 (WordPress Squared) | WebPros cPanel & WHM and WP2 (WordPress Squared) Missing Authentication for Cr | 0.9853 |
| [CVE-2026-34197](https://nvd.nist.gov/vuln/detail/CVE-2026-34197) | ActiveMQ | Apache ActiveMQ Improper Input Validation Vulnerability | 0.9826 |
| [CVE-2026-31431](https://nvd.nist.gov/vuln/detail/CVE-2026-31431) | Kernel | Linux Kernel Incorrect Resource Transfer Between Spheres Vulnerability | 0.9811 |
| [CVE-2026-21643](https://nvd.nist.gov/vuln/detail/CVE-2026-21643) | FortiClient EMS | Fortinet FortiClient EMS SQL Injection Vulnerability | 0.9774 |
| [CVE-2026-20253](https://nvd.nist.gov/vuln/detail/CVE-2026-20253) | Enterprise | Splunk Enterprise Missing Authentication for Critical Function Vulnerability | 0.9694 |

## 同类报告规模

| 指标 | 数值 | 口径 |
|---|---|---|
| 同类公开报告 | 54 条 | 弱点字段或标题命中本技能关键词 |
| 累计赏金 | $10,683 | 同上 |
| 有赏金报告占比 | 22.2%（12 条） | 同上 |
| 单条平均赏金 | $890 | 仅计有赏金样本 |
| 涉及厂商 | 33 家 | 同上 |
| 上位类别报告 | 2,928 条 | RCE（1,310） + INFO（1,618），类别口径，仅供横向对比 |

## 代表案例（同类，按赏金 Top）

| # | 报告 | 厂商 | 严重度 | 赏金 | 票数 | 标题 |
|---|---|---|---|---|---|---|
| 1 | [2107680](https://hackerone.com/reports/2107680) | Basecamp | 严重 | $8,868 | 248 | AWS keys and user cookie leakage via uninitialized memory leak in outdated librsvg version in Ba |
| 2 | [1356508](https://hackerone.com/reports/1356508) | Nextcloud | 中 | $500 | 38 | Read-only users can restore old versions |
| 3 | [323899](https://hackerone.com/reports/323899) | Uber | 中 | $500 | 29 | Outdated Wordpress installation and plugins at www.uberxgermany.com create CSRF and XSS vulnerab |
| 4 | [180253](https://hackerone.com/reports/180253) | Open-Xchange | 中 | $500 | 14 | Reflected Cross-Site Scripting due to vulnerable Flash component (Flashmediaelement.swf) |
| 5 | [146067](https://hackerone.com/reports/146067) | Nextcloud | 中 | $300 | 7 | Read-only share recipient can restore old versions of file |
| 6 | [487081](https://hackerone.com/reports/487081) | WordPress | 低 | $4 | 337 | Stored XSS in Private Message component (BuddyPress) |
| 7 | [463915](https://hackerone.com/reports/463915) | Kaspersky | 低 | $3 | 65 | URL Advisor component in KIS products family is vulnerable to Universal XSS |
| 8 | [988271](https://hackerone.com/reports/988271) | Azbuka Vkusa | 低 | $2 | 38 | Reflected XSS in photogallery component on [https://market.av.ru] |

## 使用边界与复跑方式

- 这些是**已披露、已被厂商收单**的公开案例，用于选点、构造验证思路与判断厂商在意什么，不能推断目标一定存在同类问题。

- 赏金高低反映厂商定价与资产位置（主站 vs 边缘资产），**不等于严重度**；把「高赏金」直接写成「高危」是常见的报告退单原因。

- 复跑与下钻：

```bash

python query_hexbrain.py class RCE --limit 20

python query_hexbrain.py weakness "using components with known" --limit 20

python query_hexbrain.py skill 39 --limit 20

```