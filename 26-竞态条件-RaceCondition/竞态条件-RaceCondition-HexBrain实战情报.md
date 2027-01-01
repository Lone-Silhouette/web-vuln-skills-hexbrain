# 竞态条件 · HexBrain 实战情报

> 数据来源：HexBrain 本地库 `hexbrain.db`（HackerOne 公开披露快照，共 15,236 条报告、$5,039,453 赏金、1,811 条 CVE 中 1,781 条带 CISA KEV 标记）。
> 统计口径、已知脏字段与免责说明见合集根目录 [README.md](../README.md)；引用任何数字前请先用 `query_hexbrain.py` 复核。

## 同类报告规模

| 指标 | 数值 | 口径 |
|---|---|---|
| 同类公开报告 | 129 条 | 弱点字段或标题命中本技能关键词 |
| 累计赏金 | $40,699 | 同上 |
| 有赏金报告占比 | 18.6%（24 条） | 同上 |
| 单条平均赏金 | $1,696 | 仅计有赏金样本 |
| 涉及厂商 | 65 家 | 同上 |
| 上位类别报告 | 4,400 条 | LOGIC（418） + OTHER（3,982），类别口径，仅供横向对比 |

## 弱点分布（CWE 对齐，按报告数）

| # | 类别 | 弱点 | 报告数 | 累计赏金 |
|---|---|---|---|---|
| 1 | LOGIC | Time-of-check Time-of-use (TOCTOU) Race Condition | 25 | $24,330 |
| 2 | LOGIC | Concurrent Execution using Shared Resource with Improper Synchronization ('Race Condition') | 18 | $4,130 |
| 3 | LOGIC | Leveraging Race Conditions | 1 | — |

## 高产出厂商（同类报告数 Top）

| # | 厂商 | 报告数 | 累计赏金 |
|---|---|---|---|
| 1 | curl | 17 | — |
| 2 | HackerOne | 11 | $500 |
| 3 | Internet Bug Bounty | 7 | $8,960 |
| 4 | Node.js | 6 | — |
| 5 | Mail.ru | 5 | $1,000 |
| 6 | Shopify | 4 | $15,750 |
| 7 | ownCloud | 4 | — |
| 8 | Gratipay | 3 | — |

## 代表案例（同类，按赏金 Top）

| # | 报告 | 厂商 | 严重度 | 赏金 | 票数 | 标题 |
|---|---|---|---|---|---|---|
| 1 | [300305](https://hackerone.com/reports/300305) | Shopify | 严重 | $15,250 | 273 | Ability to bypass partner email confirmation to take over any store given an employee email |
| 2 | [1438052](https://hackerone.com/reports/1438052) | Cosmos | 严重 | $5,000 | 61 | Race condition in faucet when using starport |
| 3 | [1520931](https://hackerone.com/reports/1520931) | Internet Bug Bounty | 高 | $4,000 | 9 | Time-of-check to time-of-use vulnerability in the std::fs::remove_dir_all() function of the Rust |
| 4 | [2110030](https://hackerone.com/reports/2110030) | Tools for Humanity | 高 | $3,000 | 95 | Race Condition Enables Bypassing Verification Check |
| 5 | [2078571](https://hackerone.com/reports/2078571) | Internet Bug Bounty | 高 | $2,480 | 21 | [curl] CVE-2023-32001: fopen race condition |
| 6 | [509629](https://hackerone.com/reports/509629) | InnoGames | 高 | $2,000 | 137 | Race condition in activating email resulting in infinite amount of diamonds received |
| 7 | [119657](https://hackerone.com/reports/119657) | Internet Bug Bounty | 高 | $2,000 | 5 | Adobe Flash Player Race Condition Vulnerability |
| 8 | [483572](https://hackerone.com/reports/483572) | Intel Corporation | 高 | $1,500 | 77 | [FG-VD-19-009] Intel(R) Trace Analyzer and Collector 2019 Memory Corruption Vulnerability Notifi |
| 9 | [317557](https://hackerone.com/reports/317557) | Mail.ru | 中 | $1,000 | 31 | Race condition на market.games.mail.ru |
| 10 | [204047](https://hackerone.com/reports/204047) | shopify-scripts | 中 | $1,000 | 2 | Segmentation fault while printing backtrace |

## 可复用的绕过手法

| 手法 | 针对防护 | 漏洞类型 | 厂商 | 赏金 | 原始报告 |
|---|---|---|---|---|---|
| 2FA Race Condition Validation Bypass | Two-factor and verification codes | Authentication Bypass | Uber | $6,500 | [105133](https://hackerone.com/reports/105133) |

## 关联 CVE（含 CISA KEV 在野利用标记）

| CVE | 产品 | 标题 | KEV | EPSS |
|---|---|---|---|---|
| [CVE-2014-0196](https://nvd.nist.gov/vuln/detail/CVE-2014-0196) | Kernel | Linux Kernel Race Condition Vulnerability | 是 | — |
| [CVE-2015-3246](https://nvd.nist.gov/vuln/detail/CVE-2015-3246) | Libuser | Red Hat Libuser Race Condition Vulnerability | 是 | — |
| [CVE-2016-5195](https://nvd.nist.gov/vuln/detail/CVE-2016-5195) | Kernel | Linux Kernel Race Condition Vulnerability | 是 | — |
| [CVE-2021-0920](https://nvd.nist.gov/vuln/detail/CVE-2021-0920) | Kernel | Android Kernel Race Condition Vulnerability | 是 | — |
| [CVE-2021-1782](https://nvd.nist.gov/vuln/detail/CVE-2021-1782) | Multiple Products | Apple Multiple Products Race Condition Vulnerability | 是 | — |
| [CVE-2021-21166](https://nvd.nist.gov/vuln/detail/CVE-2021-21166) | Chromium | Google Chromium Race Condition Vulnerability | 是 | — |
| [CVE-2021-25394](https://nvd.nist.gov/vuln/detail/CVE-2021-25394) | Mobile Devices | Samsung Mobile Devices Race Condition Vulnerability | 是 | — |
| [CVE-2021-25395](https://nvd.nist.gov/vuln/detail/CVE-2021-25395) | Mobile Devices | Samsung Mobile Devices Race Condition Vulnerability | 是 | — |
| [CVE-2024-30088](https://nvd.nist.gov/vuln/detail/CVE-2024-30088) | Windows | Microsoft Windows Kernel TOCTOU Race Condition Vulnerability | 是 | — |
| [CVE-2025-22224](https://nvd.nist.gov/vuln/detail/CVE-2025-22224) | ESXi and Workstation | VMware ESXi and Workstation TOCTOU Race Condition Vulnerability | 是 | — |

## 使用边界与复跑方式

- 这些是**已披露、已被厂商收单**的公开案例，用于选点、构造验证思路与判断厂商在意什么，不能推断目标一定存在同类问题。

- 赏金高低反映厂商定价与资产位置（主站 vs 边缘资产），**不等于严重度**；把「高赏金」直接写成「高危」是常见的报告退单原因。

- 复跑与下钻：

```bash

python query_hexbrain.py class LOGIC --limit 20

python query_hexbrain.py weakness "race condition" --limit 20

python query_hexbrain.py cve "Race Condition" --limit 20

python query_hexbrain.py skill 26 --limit 20

```