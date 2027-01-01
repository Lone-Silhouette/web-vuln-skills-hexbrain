# 端口扫描与服务识别 · HexBrain 实战情报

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

## 使用边界与复跑方式

- 这些是**已披露、已被厂商收单**的公开案例，用于选点、构造验证思路与判断厂商在意什么，不能推断目标一定存在同类问题。

- 赏金高低反映厂商定价与资产位置（主站 vs 边缘资产），**不等于严重度**；把「高赏金」直接写成「高危」是常见的报告退单原因。

- 复跑与下钻：

```bash

python query_hexbrain.py cve "open port" --limit 20

python query_hexbrain.py skill 01 --limit 20

```