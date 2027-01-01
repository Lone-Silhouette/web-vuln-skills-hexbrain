# DNS重绑定 · HexBrain 实战情报

> 数据来源：HexBrain 本地库 `hexbrain.db`（HackerOne 公开披露快照，共 15,236 条报告、$5,039,453 赏金、1,811 条 CVE 中 1,781 条带 CISA KEV 标记）。
> 统计口径、已知脏字段与免责说明见合集根目录 [README.md](../README.md)；引用任何数字前请先用 `query_hexbrain.py` 复核。

## 同类报告规模

| 指标 | 数值 | 口径 |
|---|---|---|
| 同类公开报告 | 14 条 | 弱点字段或标题命中本技能关键词 |
| 累计赏金 | $4,900 | 同上 |
| 有赏金报告占比 | 21.4%（3 条） | 同上 |
| 单条平均赏金 | $1,633 | 仅计有赏金样本 |
| 涉及厂商 | 10 家 | 同上 |
| 上位类别报告 | 294 条 | SSRF（294），类别口径，仅供横向对比 |

## 上位类别弱点分布（库内无本技能的精确弱点条目，供参考）

| # | 类别 | 弱点 | 报告数 | 累计赏金 |
|---|---|---|---|---|
| 1 | SSRF | Server-Side Request Forgery (SSRF) | 329 | $178,559 |

## 高产出厂商（同类报告数 Top）

| # | 厂商 | 报告数 | 累计赏金 |
|---|---|---|---|
| 1 | Node.js | 4 | $500 |
| 2 | Omise | 2 | $200 |
| 3 | Brave Software | 1 | — |
| 4 | HackerOne | 1 | — |
| 5 | Internet Bug Bounty | 1 | $4,200 |
| 6 | Nextcloud | 1 | — |
| 7 | PortSwigger Web Security | 1 | — |
| 8 | Rocket.Chat | 1 | — |

## 代表案例（同类，按赏金 Top）

| # | 报告 | 厂商 | 严重度 | 赏金 | 票数 | 标题 |
|---|---|---|---|---|---|---|
| 1 | [1714979](https://hackerone.com/reports/1714979) | Internet Bug Bounty | 高 | $4,200 | 47 | DNS rebinding in --inspect (insufficient fix of CVE-2022-32212 affecting macOS devices) |
| 2 | [1069487](https://hackerone.com/reports/1069487) | Node.js | 中 | $500 | 5 | DNS rebinding in --inspect (insufficient fix of CVE-2018-7160) |
| 3 | [1716069](https://hackerone.com/reports/1716069) | Omise | 中 | $200 | 36 | The endpoint '/test/webhooks' is vulnerable to DNS Rebinding |
| 4 | [3176157](https://hackerone.com/reports/3176157) | PortSwigger Web Security | 低 | — | 144 | DNS Rebinding SSRF in Burp Suite MCP Server Enables Internal Network Access via send_http1_reque |
| 5 | [576857](https://hackerone.com/reports/576857) | Shipt | 低 | — | 128 | Multiple Subdomain Takeovers: fly.staging.shipt.com, fly.us-west-2.staging.shipt.com, fly.us-eas |
| 6 | [2709660](https://hackerone.com/reports/2709660) | HackerOne | 低 | — | 63 | Takeover of hackerone.engineering via Medium |
| 7 | [3383095](https://hackerone.com/reports/3383095) | arkadiyt-projects | 低 | — | 42 | DNS Rebinding Attack |
| 8 | [2115212](https://hackerone.com/reports/2115212) | Nextcloud | 低 | — | 38 | DNS pin middleware can be tricked into DNS rebinding allowing SSRF |
| 9 | [3473145](https://hackerone.com/reports/3473145) | Rocket.Chat | 低 | — | 28 | Unauthenticated SSRF in Voxtelesys integration ('checkUrlForSsrf' Bypass via DNS rebinding) |
| 10 | [1632921](https://hackerone.com/reports/1632921) | Node.js | 低 | — | 16 | DNS rebinding in --inspect (insufficient fix of CVE-2022-32212 affecting macOS devices) |

## 可复用的绕过手法

| 手法 | 针对防护 | 漏洞类型 | 厂商 | 赏金 | 原始报告 |
|---|---|---|---|---|---|
| DNS Rebinding SSRF Patch Bypass | Earlier fixes | Server-Side Request Forgery | Airbnb | $5,000 | [629102](https://hackerone.com/reports/629102) |

## 关联 CVE（含 CISA KEV 在野利用标记）

| CVE | 产品 | 标题 | KEV | EPSS |
|---|---|---|---|---|
| [CVE-2019-16057](https://nvd.nist.gov/vuln/detail/CVE-2019-16057) | DNS-320 Storage Device | D-Link DNS-320 Remote Code Execution Vulnerability | 是 | — |
| [CVE-2020-1350](https://nvd.nist.gov/vuln/detail/CVE-2020-1350) | Windows | Microsoft Windows DNS Server Remote Code Execution Vulnerability | 是 | — |
| [CVE-2020-25506](https://nvd.nist.gov/vuln/detail/CVE-2020-25506) | DNS-320 Device | D-Link DNS-320 Device Command Injection Vulnerability | 是 | — |
| [CVE-2024-3393](https://nvd.nist.gov/vuln/detail/CVE-2024-3393) | PAN-OS | Palo Alto Networks PAN-OS Malicious DNS Packet Vulnerability | 是 | — |
| [CVE-2026-128089](https://nvd.nist.gov/vuln/detail/CVE-2026-128089) | dnspython | dnspython has excessive memory and CPU use | 否 | — |

## 使用边界与复跑方式

- 这些是**已披露、已被厂商收单**的公开案例，用于选点、构造验证思路与判断厂商在意什么，不能推断目标一定存在同类问题。

- 赏金高低反映厂商定价与资产位置（主站 vs 边缘资产），**不等于严重度**；把「高赏金」直接写成「高危」是常见的报告退单原因。

- 复跑与下钻：

```bash

python query_hexbrain.py class SSRF --limit 20

python query_hexbrain.py weakness "reverse dns" --limit 20

python query_hexbrain.py cve "DNS" --limit 20

python query_hexbrain.py skill 32 --limit 20

```