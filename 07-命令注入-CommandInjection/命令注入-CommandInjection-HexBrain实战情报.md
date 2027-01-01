# 命令注入 · HexBrain 实战情报

> 数据来源：HexBrain 本地库 `hexbrain.db`（HackerOne 公开披露快照，共 15,236 条报告、$5,039,453 赏金、1,811 条 CVE 中 1,781 条带 CISA KEV 标记）。
> 统计口径、已知脏字段与免责说明见合集根目录 [README.md](../README.md)；引用任何数字前请先用 `query_hexbrain.py` 复核。

## 同类报告规模

| 指标 | 数值 | 口径 |
|---|---|---|
| 同类公开报告 | 1,187 条 | 弱点字段或标题命中本技能关键词 |
| 累计赏金 | $717,607 | 同上 |
| 有赏金报告占比 | 23.3%（277 条） | 同上 |
| 单条平均赏金 | $2,591 | 仅计有赏金样本 |
| 涉及厂商 | 190 家 | 同上 |
| 上位类别报告 | 1,503 条 | RCE（1,310） + INJ（193），类别口径，仅供横向对比 |

## 弱点分布（CWE 对齐，按报告数）

| # | 类别 | 弱点 | 报告数 | 累计赏金 |
|---|---|---|---|---|
| 1 | RCE | Code Injection | 430 | $343,745 |
| 2 | RCE | Command Injection - Generic | 234 | $161,440 |
| 3 | RCE | OS Command Injection | 68 | $53,087 |

## 高产出厂商（同类报告数 Top）

| # | 厂商 | 报告数 | 累计赏金 |
|---|---|---|---|
| 1 | U.S. Dept Of Defense | 92 | $2,000 |
| 2 | Node.js third-party modules | 72 | — |
| 3 | Internet Bug Bounty | 69 | $47,265 |
| 4 | Nextcloud | 60 | $5,775 |
| 5 | Mail.ru | 51 | $28,207 |
| 6 | curl | 45 | — |
| 7 | Valve | 29 | $59,300 |
| 8 | GitLab | 26 | $178,520 |

## 代表案例（同类，按赏金 Top）

| # | 报告 | 厂商 | 严重度 | 赏金 | 票数 | 标题 |
|---|---|---|---|---|---|---|
| 1 | [1679624](https://hackerone.com/reports/1679624) | GitLab | 严重 | $33,510 | 392 | Remote Command Execution via Github import |
| 2 | [1609965](https://hackerone.com/reports/1609965) | GitLab | 严重 | $33,510 | 387 | RCE via the DecompressedArchiveSizeValidator and Project BulkImports (behind feature flag) |
| 3 | [925585](https://hackerone.com/reports/925585) | PayPal | 严重 | $30,000 | 946 | RCE via npm misconfig -- installing internal libraries from the public registry |
| 4 | [455645](https://hackerone.com/reports/455645) | Snapchat | 严重 | $25,000 | 1191 | Exposed Kubernetes API - RCE/Exposed Creds |
| 5 | [591295](https://hackerone.com/reports/591295) | X / xAI | 严重 | $20,160 | 1246 | Potential pre-auth RCE on Twitter VPN |
| 6 | [97229](https://hackerone.com/reports/97229) | GitLab | 严重 | $20,000 | 1140 | GitLab Unauthenticated RCE via Onigmo Regular Expression Integer Overflow |
| 7 | [141956](https://hackerone.com/reports/141956) | Pornhub | 严重 | $20,000 | 607 | [phpobject in cookie] Remote shell/command execution |
| 8 | [1154542](https://hackerone.com/reports/1154542) | GitLab | 严重 | $20,000 | 508 | RCE when removing metadata with ExifTool |
| 9 | [1125425](https://hackerone.com/reports/1125425) | GitLab | 严重 | $20,000 | 427 | RCE via unsafe inline Kramdown options when rendering certain Wiki pages |
| 10 | [181879](https://hackerone.com/reports/181879) | shopify-scripts | 严重 | $18,000 | 14 | Struct type confusion RCE |

## 可复用的绕过手法

| 手法 | 针对防护 | 漏洞类型 | 厂商 | 赏金 | 原始报告 |
|---|---|---|---|---|---|
| Regex Multiline SSTI Filter Bypass | Input filters and sanitisers | Remote Code Execution | Uber | $12,000 | [97229](https://hackerone.com/reports/97229) |
| Null Byte Truncation in File Extension Filter | Input filters and sanitisers | Remote Code Execution | Grab | $7,500 | [96656](https://hackerone.com/reports/96656) |

## 常见 payload 形态

| 分类 | 名称 | payload |
|---|---|---|
| CMD | Environment Variable IFS Space Bypass | `cat$IFS/etc/passwd` |
| CMD | Linux Command Chaining via Subshell | `; $(id > /tmp/out); #` |

## 关联 CVE（含 CISA KEV 在野利用标记）

| CVE | 产品 | 标题 | KEV | EPSS |
|---|---|---|---|---|
| [CVE-2026-10520](https://nvd.nist.gov/vuln/detail/CVE-2026-10520) | Sentry | Ivanti Sentry OS Command Injection Vulnerability | 是 | 0.9992 |
| [CVE-2026-1731](https://nvd.nist.gov/vuln/detail/CVE-2026-1731) | Remote Support (RS) and Privileged Remote Access (PRA) | BeyondTrust Remote Support (RS) and Privileged Remote Access (PRA) OS Command In | 是 | 0.9385 |
| [CVE-2026-39808](https://nvd.nist.gov/vuln/detail/CVE-2026-39808) | FortiSandbox | Fortinet FortiSandbox OS Command Injection Vulnerability | 是 | 0.9319 |
| [CVE-2026-42271](https://nvd.nist.gov/vuln/detail/CVE-2026-42271) | LiteLLM | BerriAI LiteLLM Command Injection Vulnerability | 是 | 0.9144 |
| [CVE-2026-25089](https://nvd.nist.gov/vuln/detail/CVE-2026-25089) | FortiSandbox | Fortinet FortiSandbox OS Command Injection Vulnerability | 是 | 0.7611 |
| [CVE-2026-22719](https://nvd.nist.gov/vuln/detail/CVE-2026-22719) | VMware Aria Operations | Broadcom VMware Aria Operations Command Injection Vulnerability | 是 | 0.1832 |
| [CVE-2026-25108](https://nvd.nist.gov/vuln/detail/CVE-2026-25108) | FileZen | Soliton Systems K.K FileZen OS Command Injection Vulnerability | 是 | 0.0525 |
| [CVE-2010-5330](https://nvd.nist.gov/vuln/detail/CVE-2010-5330) | AirOS | Ubiquiti AirOS Command Injection Vulnerability | 是 | — |
| [CVE-2014-6278](https://nvd.nist.gov/vuln/detail/CVE-2014-6278) | GNU Bash | GNU Bash OS Command Injection Vulnerability | 是 | — |
| [CVE-2016-10033](https://nvd.nist.gov/vuln/detail/CVE-2016-10033) | PHPMailer | PHPMailer Command Injection Vulnerability | 是 | — |

## 使用边界与复跑方式

- 这些是**已披露、已被厂商收单**的公开案例，用于选点、构造验证思路与判断厂商在意什么，不能推断目标一定存在同类问题。

- 赏金高低反映厂商定价与资产位置（主站 vs 边缘资产），**不等于严重度**；把「高赏金」直接写成「高危」是常见的报告退单原因。

- 复跑与下钻：

```bash

python query_hexbrain.py class RCE --limit 20

python query_hexbrain.py weakness "command injection" --limit 20

python query_hexbrain.py cve "Command Injection" --limit 20

python query_hexbrain.py skill 07 --limit 20

```