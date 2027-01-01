---
name: csp-bypass
description: 被 CSP 拦截时使用。Use when XSS 受 CSP 限制，或用户提到 CSP 绕过、nonce/strict-dynamic、script gadget、base-uri 滥用、CSP 下数据外带时加载。
---

# CSP绕过 (csp-bypass)

被 CSP 拦截时使用。Use when XSS 受 CSP 限制，或用户提到 CSP 绕过、nonce/strict-dynamic、script gadget、base-uri 滥用、CSP 下数据外带时加载。

## 何时使用

- 上述 description 中列出的场景命中任意一条时，先读本入口，再按需下钻
- 附属手册按场景加载：场景集（SCENARIOS）、payload 手册、进阶技巧

## 执行契约

> 与主手册分工：主手册讲「怎么打」，本节讲「什么时候算命中、证据长什么样、什么情况下不许下结论」。
> 出处：Claude-BugHunter 的提交闸（7 问题门 / never-submit）、src-hunter 的证据纪律（差分三包 / 反幻觉）、evilsocket/audit 的门控（证伪 / 可达性）。

### 入口信号（命中任一即读本技能）

- 响应含 CSP 头
- 存在 JSONP、开放重定向或不安全 CDN
- nonce 可预测或缺失

### 反幻觉约束

1、payload 必须摘自本目录文件（主手册 / 附属手册 / 情报页），并注明取自哪个文件；写不出出处的 payload 不许发
2、引用案例或 CVE 必须给出报告号或 CVE 号，且能用 `{{QB}}` 或情报页复核到；复核不到的不许引
3、没有 HTTP 包或截图，只能写「待验证」，不许写「已确认」

### 差分证据三包（本类最小对照集）

| 包 | 本类要采的证据 | 作用 |
|---|---|---|
| A 基线 | 受限页面与可执行脚本页面的对比 | 证明「正常是什么样」 |
| B 命中 | 不同 directive 组合下的执行结果对照 | 证明「偏离真的发生了」 |
| C 排除 | 报告模式（report-only）与强制模式的对照 | 排除「偏离是别的原因」 |

三包必须在同一会话、同一参数位、同一账号下采集；缺任意一包，本条只能记 ⚠️ 或 L1 线索。

### 证伪四问（对应主控 P4.5，逐条作答）

| 问 | 本类必须回答的具体问题 |
|---|---|
| 上游过滤 | 本类常见防护是：严格 nonce / hash、可信域收敛。逐个确认目标属于哪一种，说不出依据按「未能排除」处理 |
| 平实解释 | CSP 为 report-only；脚本被 nonce 拦住 |
| 前置可达 | 需要存在可用 gadget 且 CSP 缺口实际可利用 |
| 只算线索 | 仅 CSP 配置宽松但无可用 gadget |

### 判定阈值

- L2 技术验证（上限中危）：在 PoC 页面实际执行脚本
- L3 影响确认（才可高危）：结合 XSS 造成会话影响（需单独授权）
- 完整判定纪律与复现输出格式见 `提示词/16-防护绕过专项执行指令.md`

### 情报口径

- 情报页与查询命令输出的数字只用于排序（先测哪种子型），不得当作目标存在漏洞的证据
- 禁用字段：`cves.cvss`、`reports.disclosed_at`、`weaknesses.sev`（脏数据）
- 复核命令：`{{QB}} skill 38 --limit 10`

### 未覆盖清单（收尾必填）

本轮未测的子型、未打通的入口、被授权挡住的动作，逐条写「未覆盖项 / 原因 / 后续建议」；不许用「已全面覆盖」一句代替。

## 文件路由

| 文件 | 用途 |
|---|---|
| [CSP绕过-CSPBypass.md](CSP绕过-CSPBypass.md) | 主手册（正文保留原文） |
| [CSP绕过-CSPBypass-HexBrain实战情报.md](CSP绕过-CSPBypass-HexBrain实战情报.md) | HexBrain 实战情报（同类报告统计、代表案例、绕过手法、关联 CVE） |

## HexBrain 实战情报

- 同类公开披露报告 **57** 条，累计赏金 **$10,039**，涉及 **25** 家厂商
- 上位类别最高频弱点（参考）：Cross-site Scripting (XSS) - Generic（1,048）、Cross-site Scripting (XSS) - Reflected（674）、Cross-site Scripting (XSS) - Stored（663）
- 单笔最高赏金：**$6,909**（Dropbox，报告 1590794）
- 可复用的绕过手法：**1** 条（附厂商与原始报告链接）
- 收录 payload 形态：**6** 条

完整统计、Top 案例清单与复跑命令见 [CSP绕过-CSPBypass-HexBrain实战情报.md](CSP绕过-CSPBypass-HexBrain实战情报.md)。

## 上手顺序

1. 读主手册开头的 ROUTING / 概述章节，确认命中本技能
2. 按主手册章节执行测试（正文为英文实战手册，章节标题可检索）
3. 命中具体场景（如某厂商 WAF、某引擎）时再读对应附属手册
