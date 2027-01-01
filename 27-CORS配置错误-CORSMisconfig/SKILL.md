---
name: cors-misconfig
description: 测试 CORS 配置时使用。Use when 用户提到 CORS、Origin 反射、Access-Control-Allow-Origin、null origin、跨域读取用户数据时加载。
---

# CORS配置错误 (cors-misconfig)

测试 CORS 配置时使用。Use when 用户提到 CORS、Origin 反射、Access-Control-Allow-Origin、null origin、跨域读取用户数据时加载。

## 何时使用

- 上述 description 中列出的场景命中任意一条时，先读本入口，再按需下钻
- 附属手册按场景加载：场景集（SCENARIOS）、payload 手册、进阶技巧

## 执行契约

> 与主手册分工：主手册讲「怎么打」，本节讲「什么时候算命中、证据长什么样、什么情况下不许下结论」。
> 出处：Claude-BugHunter 的提交闸（7 问题门 / never-submit）、src-hunter 的证据纪律（差分三包 / 反幻觉）、evilsocket/audit 的门控（证伪 / 可达性）。

### 入口信号（命中任一即读本技能）

- 响应含 Access-Control-Allow-Origin
- credentialed 跨域请求
- 跨域调用敏感接口

### 反幻觉约束

1、payload 必须摘自本目录文件（主手册 / 附属手册 / 情报页），并注明取自哪个文件；写不出出处的 payload 不许发
2、引用案例或 CVE 必须给出报告号或 CVE 号，且能用 `{{QB}}` 或情报页复核到；复核不到的不许引
3、没有 HTTP 包或截图，只能写「待验证」，不许写「已确认」

### 差分证据三包（本类最小对照集）

| 包 | 本类要采的证据 | 作用 |
|---|---|---|
| A 基线 | 正常 Origin 与恶意 Origin 的 ACAO / ACAC 差异 | 证明「正常是什么样」 |
| B 命中 | 带 Cookie 与不带 Cookie 的对照 | 证明「偏离真的发生了」 |
| C 排除 | 预检请求与实际请求的响应差异 | 排除「偏离是别的原因」 |

三包必须在同一会话、同一参数位、同一账号下采集；缺任意一包，本条只能记 ⚠️ 或 L1 线索。

### 证伪四问（对应主控 P4.5，逐条作答）

| 问 | 本类必须回答的具体问题 |
|---|---|
| 上游过滤 | 本类常见防护是：Origin 白名单、不使用通配 + credentials。逐个确认目标属于哪一种，说不出依据按「未能排除」处理 |
| 平实解释 | 只回显 Origin 但不允许 credentials；接口本身无敏感数据 |
| 前置可达 | 需要自建页面作为攻击源，且目标接口返回敏感数据 |
| 只算线索 | 仅 ACAO 回显但无 credentials |

### 判定阈值

- L2 技术验证（上限中危）：credentialed 跨域读取到敏感数据（用自有域名页面）
- L3 影响确认（才可高危）：跨域取他人数据（需单独授权）
- 完整判定纪律与复现输出格式见 `提示词/14-XSS漏洞专项执行指令.md`

### 情报口径

- 情报页与查询命令输出的数字只用于排序（先测哪种子型），不得当作目标存在漏洞的证据
- 禁用字段：`cves.cvss`、`reports.disclosed_at`、`weaknesses.sev`（脏数据）
- 复核命令：`{{QB}} skill 27 --limit 10`

### 未覆盖清单（收尾必填）

本轮未测的子型、未打通的入口、被授权挡住的动作，逐条写「未覆盖项 / 原因 / 后续建议」；不许用「已全面覆盖」一句代替。

## 文件路由

| 文件 | 用途 |
|---|---|
| [CORS配置错误-CORSMisconfig.md](CORS配置错误-CORSMisconfig.md) | 主手册（正文保留原文） |
| [CORS配置错误-CORSMisconfig-SCENARIOS.md](CORS配置错误-CORSMisconfig-SCENARIOS.md) | 附属手册 |
| [CORS配置错误-CORSMisconfig-HexBrain实战情报.md](CORS配置错误-CORSMisconfig-HexBrain实战情报.md) | HexBrain 实战情报（同类报告统计、代表案例、绕过手法、关联 CVE） |

## HexBrain 实战情报

- 同类公开披露报告 **80** 条，累计赏金 **$2,782**，涉及 **41** 家厂商
- 上位类别最高频弱点（参考）：Information Disclosure（1,552）、Violation of Secure Design Principles（839）、Misconfiguration（173）
- 单笔最高赏金：**$550**（Eternal，报告 426165）
- 可复用的绕过手法：**1** 条（附厂商与原始报告链接）

完整统计、Top 案例清单与复跑命令见 [CORS配置错误-CORSMisconfig-HexBrain实战情报.md](CORS配置错误-CORSMisconfig-HexBrain实战情报.md)。

## 上手顺序

1. 读主手册开头的 ROUTING / 概述章节，确认命中本技能
2. 按主手册章节执行测试（正文为英文实战手册，章节标题可检索）
3. 命中具体场景（如某厂商 WAF、某引擎）时再读对应附属手册
