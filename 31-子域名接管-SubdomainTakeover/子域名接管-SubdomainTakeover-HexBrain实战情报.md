# 子域名接管 · HexBrain 实战情报

> 数据来源：HexBrain 本地库 `hexbrain.db`（HackerOne 公开披露快照，共 15,236 条报告、$5,039,453 赏金、1,811 条 CVE 中 1,781 条带 CISA KEV 标记）。
> 统计口径、已知脏字段与免责说明见合集根目录 [README.md](../README.md)；引用任何数字前请先用 `query_hexbrain.py` 复核。

## 资产面画像（subdomains / programs）

| 指标 | 数值 |
|---|---|
| 收录赏金项目 | 540 个 |
| 在 scope 子域名条目 | 2,004 条 |
| 项目自报子域名总量 | 1,775,580 个 |

| # | 项目 | scope 条目数 | 子域名计数 |
|---|---|---|---|
| 1 | pixiv | 12 | 565 |
| 2 | lemlist | 12 | 33 |
| 3 | inDrive | 12 | 2376 |
| 4 | h1-ctf | 12 | 39 |
| 5 | Y Combinator | 12 | 61 |
| 6 | WordPress | 12 | 6907 |
| 7 | Weblate | 12 | 15 |
| 8 | Vimeo | 12 | 1602 |
| 9 | Urban Dictionary | 12 | 2220 |
| 10 | Unikrn | 12 | 116 |

## 同类报告规模

| 指标 | 数值 | 口径 |
|---|---|---|
| 同类公开报告 | 578 条 | 弱点字段或标题命中本技能关键词 |
| 累计赏金 | $168,420 | 同上 |
| 有赏金报告占比 | 19.6%（113 条） | 同上 |
| 单条平均赏金 | $1,490 | 仅计有赏金样本 |
| 涉及厂商 | 161 家 | 同上 |
| 上位类别报告 | 1,701 条 | INFO（1,618） + CONF（83），类别口径，仅供横向对比 |

## 代表案例（同类，按赏金 Top）

| # | 报告 | 厂商 | 严重度 | 赏金 | 票数 | 标题 |
|---|---|---|---|---|---|---|
| 1 | [2293343](https://hackerone.com/reports/2293343) | GitLab | 严重 | $35,000 | 989 | Account Takeover via Password Reset without user interactions |
| 2 | [745324](https://hackerone.com/reports/745324) | HackerOne | 严重 | $20,000 | 1642 | Account takeover via leaked session cookie |
| 3 | [2443228](https://hackerone.com/reports/2443228) | TikTok | 严重 | $12,000 | 172 | Account Takeover via Authentication Bypass in TikTok Account Recovery |
| 4 | [976603](https://hackerone.com/reports/976603) | Superhuman (formerly Grammarly) | 严重 | $10,500 | 260 | Ability to DOS any organization's SSO and open up the door to account takeovers |
| 5 | [136885](https://hackerone.com/reports/136885) | Uber | 严重 | $8,000 | 89 | [CRITICAL] -- Complete Account Takeover |
| 6 | [394329](https://hackerone.com/reports/394329) | Chaturbate | 严重 | $8,000 | 56 | Account Takeover via billing |
| 7 | [862589](https://hackerone.com/reports/862589) | LY Corporation | 严重 | $5,000 | 143 | Spring Actuator endpoints publicly available, leading to account takeover |
| 8 | [1086108](https://hackerone.com/reports/1086108) | Shopify | 高 | $3,100 | 166 | [h1-2102] FQDN takeover on all Shopify wholesale customer domains by trailing dot (RFC 1034) |

## 使用边界与复跑方式

- 这些是**已披露、已被厂商收单**的公开案例，用于选点、构造验证思路与判断厂商在意什么，不能推断目标一定存在同类问题。

- 赏金高低反映厂商定价与资产位置（主站 vs 边缘资产），**不等于严重度**；把「高赏金」直接写成「高危」是常见的报告退单原因。

- 复跑与下钻：

```bash

python query_hexbrain.py class INFO --limit 20

python query_hexbrain.py cve "Subdomain" --limit 20

python query_hexbrain.py skill 31 --limit 20

```