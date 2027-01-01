---
name: deserialization
description: 测试反序列化漏洞时使用。Use when 用户提到 Java/PHP/Python/.NET 反序列化、gadget 链、YAML/Pickle/BinaryFormatter/ViewState、中间件反序列化 RCE 时加载。
---

# 反序列化 (deserialization)

测试反序列化漏洞时使用。Use when 用户提到 Java/PHP/Python/.NET 反序列化、gadget 链、YAML/Pickle/BinaryFormatter/ViewState、中间件反序列化 RCE 时加载。

## 何时使用

- 上述 description 中列出的场景命中任意一条时，先读本入口，再按需下钻
- 附属手册按场景加载：场景集（SCENARIOS）、payload 手册、进阶技巧

## 执行契约

> 与主手册分工：主手册讲「怎么打」，本节讲「什么时候算命中、证据长什么样、什么情况下不许下结论」。
> 出处：Claude-BugHunter 的提交闸（7 问题门 / never-submit）、src-hunter 的证据纪律（差分三包 / 反幻觉）、evilsocket/audit 的门控（证伪 / 可达性）。

### 入口信号（命中任一即读本技能）

- Cookie、参数或上传内容含序列化特征（`rO0AB`、`O:`、`a:`、`__type`）
- 存在原生反序列化入口（readObject、pickle、unserialize）
- 框架版本落在已知 gadget 影响范围内

### 反幻觉约束

1、payload 必须摘自本目录文件（主手册 / 附属手册 / 情报页），并注明取自哪个文件；写不出出处的 payload 不许发
2、引用案例或 CVE 必须给出报告号或 CVE 号，且能用 `{{QB}}` 或情报页复核到；复核不到的不许引
3、没有 HTTP 包或截图，只能写「待验证」，不许写「已确认」

### 差分证据三包（本类最小对照集）

| 包 | 本类要采的证据 | 作用 |
|---|---|---|
| A 基线 | 触发 gadget 链的响应与普通畸形串的对比 | 证明「正常是什么样」 |
| B 命中 | 延时或带外回连的对照 | 证明「偏离真的发生了」 |
| C 排除 | 报错栈是否出现反序列化类名 | 排除「偏离是别的原因」 |

三包必须在同一会话、同一参数位、同一账号下采集；缺任意一包，本条只能记 ⚠️ 或 L1 线索。

### 证伪四问（对应主控 P4.5，逐条作答）

| 问 | 本类必须回答的具体问题 |
|---|---|
| 上游过滤 | 本类常见防护是：类白名单、禁用原生反序列化、签名校验。逐个确认目标属于哪一种，说不出依据按「未能排除」处理 |
| 平实解释 | 字段只是 Base64 编码，不是序列化数据；使用了安全过滤器或类白名单 |
| 前置可达 | 需要可控序列化数据进入反序列化点 |
| 只算线索 | 仅报错含类名；仅 Base64 编码字段 |

### 判定阈值

- L2 技术验证（上限中危）：稳定触发已知链的只读副作用（DNSLog 或延时）
- L3 影响确认（才可高危）：命令执行（需单独授权，须可逆）
- 完整判定纪律与复现输出格式见 `提示词/10-反序列化专项执行指令.md`

### 情报口径

- 情报页与查询命令输出的数字只用于排序（先测哪种子型），不得当作目标存在漏洞的证据
- 禁用字段：`cves.cvss`、`reports.disclosed_at`、`weaknesses.sev`（脏数据）
- 复核命令：`{{QB}} skill 12 --limit 10`

### 未覆盖清单（收尾必填）

本轮未测的子型、未打通的入口、被授权挡住的动作，逐条写「未覆盖项 / 原因 / 后续建议」；不许用「已全面覆盖」一句代替。

## 文件路由

| 文件 | 用途 |
|---|---|
| [反序列化-InsecureDeserialization.md](反序列化-InsecureDeserialization.md) | 主手册（正文保留原文） |
| [反序列化-InsecureDeserialization-JAVA_GADGET_CHAINS.md](反序列化-InsecureDeserialization-JAVA_GADGET_CHAINS.md) | 附属手册 |
| [反序列化-InsecureDeserialization-HexBrain实战情报.md](反序列化-InsecureDeserialization-HexBrain实战情报.md) | HexBrain 实战情报（同类报告统计、代表案例、绕过手法、关联 CVE） |

## HexBrain 实战情报

- 同类公开披露报告 **128** 条，累计赏金 **$54,666**，涉及 **40** 家厂商
- 上位类别最高频弱点（参考）：Code Injection（430）、Memory Corruption - Generic（395）、Command Injection - Generic（234）
- 单笔最高赏金：**$10,000**（Pornhub，报告 1312641）
- 关联 CVE：**55** 条，其中 CISA KEV 在野利用 **55** 条

完整统计、Top 案例清单与复跑命令见 [反序列化-InsecureDeserialization-HexBrain实战情报.md](反序列化-InsecureDeserialization-HexBrain实战情报.md)。

## 上手顺序

1. 读主手册开头的 ROUTING / 概述章节，确认命中本技能
2. 按主手册章节执行测试（正文为英文实战手册，章节标题可检索）
3. 命中具体场景（如某厂商 WAF、某引擎）时再读对应附属手册
