# CORS配置错误 · HexBrain 实战情报

> 数据来源：HexBrain 本地库 `hexbrain.db`（HackerOne 公开披露快照，共 15,236 条报告、$5,039,453 赏金、1,811 条 CVE 中 1,781 条带 CISA KEV 标记）。
> 统计口径、已知脏字段与免责说明见合集根目录 [README.md](../README.md)；引用任何数字前请先用 `query_hexbrain.py` 复核。

## 同类报告规模

| 指标 | 数值 | 口径 |
|---|---|---|
| 同类公开报告 | 80 条 | 弱点字段或标题命中本技能关键词 |
| 累计赏金 | $2,782 | 同上 |
| 有赏金报告占比 | 12.5%（10 条） | 同上 |
| 单条平均赏金 | $278 | 仅计有赏金样本 |
| 涉及厂商 | 41 家 | 同上 |
| 上位类别报告 | 1,701 条 | CONF（83） + INFO（1,618），类别口径，仅供横向对比 |

## 弱点分布（CWE 对齐，按报告数）

| # | 类别 | 弱点 | 报告数 | 累计赏金 |
|---|---|---|---|---|
| 1 | CONF | Origin Validation Error | 1 | — |

## 高产出厂商（同类报告数 Top）

| # | 厂商 | 报告数 | 累计赏金 |
|---|---|---|---|
| 1 | U.S. Dept Of Defense | 9 | — |
| 2 | curl | 7 | — |
| 3 | Semrush | 5 | — |
| 4 | Sifchain | 5 | — |
| 5 | Mail.ru | 4 | $200 |
| 6 | Brave Software | 3 | $2 |
| 7 | GitHub Security Lab | 3 | — |
| 8 | UPchieve | 3 | — |

## 代表案例（同类，按赏金 Top）

| # | 报告 | 厂商 | 严重度 | 赏金 | 票数 | 标题 |
|---|---|---|---|---|---|---|
| 1 | [426165](https://hackerone.com/reports/426165) | Eternal | 中 | $550 | 246 | [www.zomato.com] CORS Misconfiguration, could lead to disclosure of sensitive information |
| 2 | [317391](https://hackerone.com/reports/317391) | Rockstar Games | 中 | $500 | 36 | Exploiting Misconfigured CORS to Steal User Information |
| 3 | [412490](https://hackerone.com/reports/412490) | Superhuman (formerly Grammarly) | 中 | $500 | 33 | Permissive CORS policy trusting arbitrary extensions origin |
| 4 | [2451113](https://hackerone.com/reports/2451113) | Internet Bug Bounty | 中 | $420 | 54 | Proxy-Authorization header not cleared on cross-origin redirect in undici.request |
| 5 | [975983](https://hackerone.com/reports/975983) | CS Money | 中 | $300 | 33 | Site-wide CSRF on Safari due to CORS misconfiguration (not localhost) |
| 6 | [1001951](https://hackerone.com/reports/1001951) | TikTok | 中 | $257 | 19 | CORS bypass on TikTok Ads Endpoint |
| 7 | [1071294](https://hackerone.com/reports/1071294) | Mail.ru | 中 | $200 | 12 | Eval-based XSS in Game JS API (mailru.core.js) via cross-origin postMessage() |
| 8 | [1478449](https://hackerone.com/reports/1478449) | Showmax | 中 | $50 | 13 | Cross-origin resource sharing |
| 9 | [1650210](https://hackerone.com/reports/1650210) | Linux Foundation Decentralized Trust | 低 | $3 | 3 | Corsa Site Scripting Vulnerability (XSS) |
| 10 | [378864](https://hackerone.com/reports/378864) | Brave Software | 低 | $2 | 12 | Torrent extension: Cross-origin downloading + "URL spoofing" + CSP-blocked XSS |

## 可复用的绕过手法

| 手法 | 针对防护 | 漏洞类型 | 厂商 | 赏金 | 原始报告 |
|---|---|---|---|---|---|
| CORS Wildcard Inversion via Null Origin Sandboxed Frame | Browser | CORS Misconfiguration | Yahoo | $5,000 | [4201](https://hackerone.com/reports/4201) |

## 关联 CVE

HexBrain 的 1,811 条 CVE 中未检索到与本技能匹配的条目。该类风险更多来自应用自身实现，组件侧 N-day 检索请走 39 技能。

## 使用边界与复跑方式

- 这些是**已披露、已被厂商收单**的公开案例，用于选点、构造验证思路与判断厂商在意什么，不能推断目标一定存在同类问题。

- 赏金高低反映厂商定价与资产位置（主站 vs 边缘资产），**不等于严重度**；把「高赏金」直接写成「高危」是常见的报告退单原因。

- 复跑与下钻：

```bash

python query_hexbrain.py class CONF --limit 20

python query_hexbrain.py weakness "origin validation" --limit 20

python query_hexbrain.py cve "CORS" --limit 20

python query_hexbrain.py skill 27 --limit 20

```