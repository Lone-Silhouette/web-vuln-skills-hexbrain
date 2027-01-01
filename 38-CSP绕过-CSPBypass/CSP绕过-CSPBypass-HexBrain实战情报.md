# CSP绕过 · HexBrain 实战情报

> 数据来源：HexBrain 本地库 `hexbrain.db`（HackerOne 公开披露快照，共 15,236 条报告、$5,039,453 赏金、1,811 条 CVE 中 1,781 条带 CISA KEV 标记）。
> 统计口径、已知脏字段与免责说明见合集根目录 [README.md](../README.md)；引用任何数字前请先用 `query_hexbrain.py` 复核。

## 全量绕过手法库（17 条）

| # | 手法 | 漏洞类型 | 针对防护 | 厂商 | 赏金 | 原始报告 |
|---|---|---|---|---|---|---|
| 1 | GraphQL Batching Attack Rate Limit Bypass | GraphQL Query Abuse | Rate Limiting | Coinbase | $15,000 | [5012](https://hackerone.com/reports/5012) |
| 2 | Regex Multiline SSTI Filter Bypass | Remote Code Execution | Input filters and sanitisers | Uber | $12,000 | [97229](https://hackerone.com/reports/97229) |
| 3 | Cloudflare CDN Cache Deception Account Takeover | Cache Poisoning | CDN | GitLab | $12,000 | [2048](https://hackerone.com/reports/2048) |
| 4 | JSONP Whitelist CSP Bypass | Cross-site Scripting | Content Security Policy | GitHub | $10,000 | [198249](https://hackerone.com/reports/198249) |
| 5 | SSRF IPv6 Bracket Obfuscation Filter Bypass | Server-Side Request Forgery | Firewall | Twitter | $8,400 | [3105](https://hackerone.com/reports/3105) |
| 6 | Null Byte Truncation in File Extension Filter | Remote Code Execution | Input filters and sanitisers | Grab | $7,500 | [96656](https://hackerone.com/reports/96656) |
| 7 | 2FA Race Condition Validation Bypass | Authentication Bypass | Two-factor and verification codes | Uber | $6,500 | [105133](https://hackerone.com/reports/105133) |
| 8 | WAF Keyword Filter Bypass using Null Byte and URL Encoding | SQL Injection | WAF | Shopify | $6,500 | [1024](https://hackerone.com/reports/1024) |
| 9 | DNS Rebinding SSRF Patch Bypass | Server-Side Request Forgery | Earlier fixes | Airbnb | $5,000 | [629102](https://hackerone.com/reports/629102) |
| 10 | CORS Wildcard Inversion via Null Origin Sandboxed Frame | CORS Misconfiguration | Browser | Yahoo | $5,000 | [4201](https://hackerone.com/reports/4201) |
| 11 | OAuth State Parameter CSRF Bypass via Empty Referer | Cross-Site Request Forgery | OAuth | Automattic | $4,500 | [6023](https://hackerone.com/reports/6023) |
| 12 | Chunked Transfer Encoding WAF Smuggling | SQL Injection | Web application firewalls | IBM | $4,000 | [312091](https://hackerone.com/reports/312091) |
| 13 | Unicode Normalization WAF Bypass on Cloudflare | Cross-site Scripting | Web application firewalls | Shopify | $3,500 | [846338](https://hackerone.com/reports/846338) |
| 14 | OAuth State Parameter Manipulation for Account Takeover | Authentication Bypass | Login and identity checks | Slack | $3,000 | [105133](https://hackerone.com/reports/105133) |
| 15 | GraphQL Alias Query Cost Calculation Bypass | Denial of Service | Rate limits and lockouts | Shopify | $2,500 | [482910](https://hackerone.com/reports/482910) |
| 16 | IP Rotation via Nested X-Forwarded-For Header | Brute Force | Rate limits and lockouts | PayPal | $2,000 | [104935](https://hackerone.com/reports/104935) |
| 17 | Double URL Encoding Directory Traversal Bypass | Path Traversal | Input filters and sanitisers | WordPress | $1,500 | [87902](https://hackerone.com/reports/87902) |

## 同类报告规模

| 指标 | 数值 | 口径 |
|---|---|---|
| 同类公开报告 | 57 条 | 弱点字段或标题命中本技能关键词 |
| 累计赏金 | $10,039 | 同上 |
| 有赏金报告占比 | 29.8%（17 条） | 同上 |
| 单条平均赏金 | $591 | 仅计有赏金样本 |
| 涉及厂商 | 25 家 | 同上 |
| 上位类别报告 | 2,496 条 | XSS（2,496），类别口径，仅供横向对比 |

## 代表案例（同类，按赏金 Top）

| # | 报告 | 厂商 | 严重度 | 赏金 | 票数 | 标题 |
|---|---|---|---|---|---|---|
| 1 | [1590794](https://hackerone.com/reports/1590794) | Dropbox | 严重 | $6,909 | 47 | Abuse cookie-modification, toast HTML and expired domain in CSP-form-action replacing login-page |
| 2 | [47472](https://hackerone.com/reports/47472) | HackerOne | 高 | $2,000 | 10 | CSP Bypass: Click handler for links with data-method="post" can cause authenticity_token to be s |
| 3 | [1880896](https://hackerone.com/reports/1880896) | Mozilla | 中 | $1,000 | 18 | HTML Injection / Reflected Cross-Site Scripting with CSP on https://accounts.firefox.com/setting |
| 4 | [1026594](https://hackerone.com/reports/1026594) | BugPoC | 中 | $100 | 3 | csp bypass leads to xss on wacky.buggywebsite.com |
| 5 | [1665658](https://hackerone.com/reports/1665658) | GitLab | 低 | $3 | 169 | Stored-XSS with CSP-bypass via labels' color |
| 6 | [1481207](https://hackerone.com/reports/1481207) | GitLab | 低 | $3 | 161 | Stored XSS in Notes (with CSP bypass for gitlab.com) |
| 7 | [1588732](https://hackerone.com/reports/1588732) | GitLab | 低 | $3 | 100 | CSP-bypass XSS in project settings page |
| 8 | [1693150](https://hackerone.com/reports/1693150) | GitLab | 低 | $3 | 96 | Bypass: Stored-XSS with CSP-bypass via scoped labels' color |

## 使用边界与复跑方式

- 这些是**已披露、已被厂商收单**的公开案例，用于选点、构造验证思路与判断厂商在意什么，不能推断目标一定存在同类问题。

- 赏金高低反映厂商定价与资产位置（主站 vs 边缘资产），**不等于严重度**；把「高赏金」直接写成「高危」是常见的报告退单原因。

- 复跑与下钻：

```bash

python query_hexbrain.py class XSS --limit 20

python query_hexbrain.py weakness "content security" --limit 20

python query_hexbrain.py cve "Content Security Policy" --limit 20

python query_hexbrain.py skill 38 --limit 20

```