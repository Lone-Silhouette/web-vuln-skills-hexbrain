# 业务逻辑漏洞 · HexBrain 实战情报

> 数据来源：HexBrain 本地库 `hexbrain.db`（HackerOne 公开披露快照，共 15,236 条报告、$5,039,453 赏金、1,811 条 CVE 中 1,781 条带 CISA KEV 标记）。
> 统计口径、已知脏字段与免责说明见合集根目录 [README.md](../README.md)；引用任何数字前请先用 `query_hexbrain.py` 复核。

## 同类报告规模

| 指标 | 数值 | 口径 |
|---|---|---|
| 同类公开报告 | 457 条 | 弱点字段或标题命中本技能关键词 |
| 累计赏金 | $109,333 | 同上 |
| 有赏金报告占比 | 20.8%（95 条） | 同上 |
| 单条平均赏金 | $1,151 | 仅计有赏金样本 |
| 涉及厂商 | 128 家 | 同上 |
| 上位类别报告 | 418 条 | LOGIC（418），类别口径，仅供横向对比 |

## 弱点分布（CWE 对齐，按报告数）

| # | 类别 | 弱点 | 报告数 | 累计赏金 |
|---|---|---|---|---|
| 1 | LOGIC | Business Logic Errors | 415 | $113,812 |
| 2 | LOGIC | Modification of Assumed-Immutable Data (MAID) | 19 | — |
| 3 | LOGIC | Expected Behavior Violation | 4 | — |

## 高产出厂商（同类报告数 Top）

| # | 厂商 | 报告数 | 累计赏金 |
|---|---|---|---|
| 1 | curl | 40 | — |
| 2 | HackerOne | 37 | $7,000 |
| 3 | Nextcloud | 20 | $400 |
| 4 | Legal Robot | 16 | — |
| 5 | Node.js third-party modules | 16 | — |
| 6 | Mail.ru | 14 | $7,107 |
| 7 | Internet Bug Bounty | 12 | $12,960 |
| 8 | Weblate | 12 | — |

## 代表案例（同类，按赏金 Top）

| # | 报告 | 厂商 | 严重度 | 赏金 | 票数 | 标题 |
|---|---|---|---|---|---|---|
| 1 | [894569](https://hackerone.com/reports/894569) | GitLab | 严重 | $12,000 | 307 | An attacker can run pipeline jobs as arbitrary user |
| 2 | [307239](https://hackerone.com/reports/307239) | Coinbase | 严重 | $10,000 | 324 | Double Payout via PayPal |
| 3 | [1295844](https://hackerone.com/reports/1295844) | Valve | 严重 | $7,500 | 443 | Modify in-flight data to payment provider Smart2Pay |
| 4 | [1849626](https://hackerone.com/reports/1849626) | Stripe | 严重 | $5,000 | 266 | Fee discounts can be redeemed many times, resulting in unlimited fee-free transactions |
| 5 | [1543159](https://hackerone.com/reports/1543159) | Reddit | 严重 | $5,000 | 191 | Able to approve admin approval and change effective status without adding payment details . |
| 6 | [470041](https://hackerone.com/reports/470041) | Mail.ru | 严重 | $5,000 | 73 | Дюп предметов lootdog и возможность их продавать. |
| 7 | [377398](https://hackerone.com/reports/377398) | Augur | 严重 | $5,000 | 34 | A miner can manipulate the gas reporting bond |
| 8 | [3183520](https://hackerone.com/reports/3183520) | pixiv | 高 | $3,000 | 123 | Non-premium user can disable Ads in japanese version of dic.pixiv.net |
| 9 | [407971](https://hackerone.com/reports/407971) | Valve | 高 | $2,500 | 112 | [help.steampowered.com] Account takeover bruteforcing SteamGuard |
| 10 | [334205](https://hackerone.com/reports/334205) | HackerOne | 高 | $2,500 | 103 | Harvesting all private invites using leave program fast-tracked invitation and security@ email f |

## 关联 CVE

HexBrain 的 1,811 条 CVE 中未检索到与本技能匹配的条目。该类风险更多来自应用自身实现，组件侧 N-day 检索请走 39 技能。

## 使用边界与复跑方式

- 这些是**已披露、已被厂商收单**的公开案例，用于选点、构造验证思路与判断厂商在意什么，不能推断目标一定存在同类问题。

- 赏金高低反映厂商定价与资产位置（主站 vs 边缘资产），**不等于严重度**；把「高赏金」直接写成「高危」是常见的报告退单原因。

- 复跑与下钻：

```bash

python query_hexbrain.py class LOGIC --limit 20

python query_hexbrain.py weakness "business logic" --limit 20

python query_hexbrain.py cve "Business Logic" --limit 20

python query_hexbrain.py skill 25 --limit 20

```