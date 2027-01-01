# Web 漏洞技能合集一（HexBrain 增强版）

在原有《Web 漏洞技能集》的 40 个技能骨架上，叠加一层 HexBrain 实战情报：每个漏洞技能旁边多一份「同类漏洞在 HackerOne 上长什么样、卖多少钱、被哪些弱点覆盖、有哪些可复用的绕过手法与在野利用 CVE」的实证手册。

- **母本**：`Web漏洞技能集`（40 个编号技能、99 个文件），编号、文件夹名、主手册正文全部原样保留，原有提示词里的编号引用不失效。
- **情报源**：HexBrain 本地库 `../hexbrain.db`（15,236 条 HackerOne 公开披露报告、5,039,453 美元赏金、18 个漏洞类别、215 个弱点、1,811 条 CVE、17 条绕过手法、37 条 payload）。
- **配套脚本**：`query_hexbrain.py`，只读查询，随时复核或刷新情报页里的数字。

## 与母本的差异

| 项 | 母本 | 本合集 |
|---|---|---|
| 技能数量 | 40 | 40（不变） |
| 每个技能文件 | `SKILL.md` + 主手册 + 附属手册 | 同上 **+ `*-HexBrain实战情报.md`** |
| `SKILL.md` 内容 | frontmatter、何时使用、文件路由、上手顺序 | 路由表新增情报页一行；新增「执行契约」小节（入口信号 / 反幻觉约束 / 差分证据三包 / 证伪四问 / 判定阈值 / 情报口径 / 未覆盖清单 七段）；「上手顺序」前插入情报摘要段（4–6 行关键数字） |
| 方法论对齐 | 无 | 40 份 `SKILL.md` 统一「执行契约」；16 份专项各增「七、差分证据与未覆盖清单」；主控新增 P4.5 反方复核、P3 参数去向→技能映射表、R15–R17；02 新增国产指纹与默认凭据附属手册 |
| 根目录 | `README.md` | `README.md` + `query_hexbrain.py`（查询）+ `generate_intel.py`（重算情报页）+ `提示词/`（1 份主控 + 16 份专项执行指令，覆盖全部 40 个技能）+ `提示词/PDF/`（17 份 PDF，由 `提示词/export_pdf.py` 一条命令重建） |
| 数据可追溯 | 无 | 每条案例带 `https://hackerone.com/reports/<id>`，每条 CVE 带 NVD 链接 |
| 死链 | 08、13 两个技能的路由表各指向一个不存在的 `*-SCENARIOS.md` | 已移除这两行死链，其余链接保持母本原样 |

情报层只做加法：主手册的方法论、payload、绕过技巧一个字没动，情报页负责回答「值不值得打、厂商认不认、同行怎么绕」。

## 提示词覆盖索引

`提示词/` 下 1 份主控 + 16 份专项，按模板骨架（一总则 → 二/三/四/五阶段 → 六输出格式 → 附录发散清单）编写，覆盖全部 40 个技能。下表「并入的小类」指不单独成文、但已写进对应专项的小节。

| 文件 | 覆盖技能 | 并入的小类 |
|---|---|---|
| `00-主控提示词` | 全流程 P0–P6 | P6 报告生成 = `40-漏洞报告生成` |
| `01-侦察与信息收集专项执行指令` | 01、02、03、04、33 | 4.x 子域名接管（31）、DNS 重绑定（32）识别点 |
| `02-框架漏洞专项执行指令` | 39 | — |
| `03-认证与令牌专项执行指令` | 22、23、24、35 | — |
| `04-验证码前端绕过专项执行指令` | 22、26 | — |
| `05-越权与BOLA专项执行指令` | 21、34 | 3.10 401/403 绕过（36） |
| `06-SQL注入漏洞专项执行指令` | 05 | 3.12 NoSQL（14） |
| `07-命令注入漏洞专项执行指令` | 07 | — |
| `08-模板与表达式注入专项执行指令` | 13、15、16 | — |
| `09-XXE与XML解析专项执行指令` | 10、18 | — |
| `10-反序列化专项执行指令` | 12 | — |
| `11-路径穿越与文件包含专项执行指令` | 09 | — |
| `12-文件上传漏洞专项执行指令` | 08 | — |
| `13-SSRF漏洞专项执行指令` | 11 | 3.10 开放重定向（30） |
| `14-XSS漏洞专项执行指令` | 06 | 3.10 CRLF/邮件头（17、20）、4.3 点击劫持（29）、4.4 CSRF（28）、4.5 CORS（27） |
| `15-业务逻辑与竞态专项执行指令` | 25、26 | 3.13 CSV 公式注入（19） |
| `16-防护绕过专项执行指令` | 37、38 | — |

**编号即执行顺序**：`00` 主控 → `01` 侦察 → `02` N-day → `03–04` 认证与登录 → `05` 访问控制 → `06–12` 注入与文件（库 → 命令 → 模板 → XML → 反序列化 → 文件读 → 文件写）→ `13` 服务端请求 → `14` 客户端 → `15` 业务逻辑 → `16` 防护绕过。`16` 是"受阻时才用"的兜底项，正常顺序最后执行。

## 小白版（0 基础入口）

`提示词/小白版/00-小白版挖洞提示词.md` 是给完全没做过安全测试的人用的单文件入口：只讲"点哪里、填什么、截什么图"，不需要装工具，也不需要懂漏洞原理。它不替代主控与专项，而是把 P0–P6 压成五个阶段（熟悉 → 找可疑点 → 只读试探 → 留证 → 收尾），并把三条红线、填空表、五步动作格式、AI 胡说自检、练习路线都写在同一个文件里。

升级路径：能独立判断「正常 vs 可疑」之后，再用 `00-主控提示词` + 16 份专项 + 40 个技能目录。

## 提示词 PDF

`提示词/` 下的 Markdown 可一键重建为 PDF（A4、微软雅黑、代码等宽、表格不跨页）。脚本**递归扫描全部子目录**，PDF 按原目录结构输出：

```bash
python "提示词/export_pdf.py"                    # 重建全部（当前 18 份，含 小白版/）
python "提示词/export_pdf.py" --only 00,06       # 只重建文件名前缀命中的
python "提示词/export_pdf.py" --only 小白版       # 只重建某个子目录
python "提示词/export_pdf.py" --out ../PDF-test  # 换输出目录
```

依赖 Python 3.8+、`markdown` 包，以及本机 Edge 或 Chrome（自动探测，也可 `--browser` 指定）。输出到 `提示词/PDF/` 并保留子目录（`小白版/x.md` → `PDF/小白版/x.pdf`），扫描时自动跳过输出目录与隐藏目录；转换过程产生的 HTML 与浏览器临时配置会自动清理。改了 md 之后重跑一次即可同步。

## 方法论对齐（结构增强，不改母本正文）

三处外部结构与本合集对齐，来源与落点如下（母本主手册、附属手册正文一字未动）：

| 借鉴的机制 | 来源 | 落点 |
|---|---|---|
| 提交前硬门（7 问题门 / never-submit） | Claude-BugHunter | 主控 `P4.5 反方复核` + 附录 A `R15` 只算线索清单 |
| 反幻觉硬约束（payload 必须能查到出处） | src-hunter-skill | 主控 P1「反幻觉约束」+ 每份 `SKILL.md` 的执行契约 |
| 差分证据三包（基线 / 命中 / 排除） | src-hunter-skill | 每份 `SKILL.md` 执行契约 + 每份专项的 `7.1` |
| 证伪与可达性门控 | evilsocket/audit | 主控 `P4.5`（四问：上游过滤 / 平实解释 / 前置可达 / 只算线索） |
| 覆盖缺口补齐 | evilsocket/audit | 每份专项的 `7.2 未覆盖清单` + 附录 A `R17` |
| 知识回流 | evilsocket/audit | 主控 P6「知识回流」+ `reports/复盘回流.md` |
| 国产 OA / 中间件指纹与默认凭据 | src-hunter-skill（MIT，已按本合集口径重写） | `02-技术栈指纹识别/…-国产指纹与默认凭据.md` |

新增三条硬规则（附录 A）：`R15` 只算线索清单、`R16` 差分三包、`R17` 未覆盖清单。技能数量仍为 40，编号与文件夹名未变。

## 目录总表

「同类报告」= 报告弱点字段或标题命中该技能关键词的条数，口径见下文。

| 编号 | 文件夹 | 情报页 | 同类报告 | 累计赏金 |
|---|---|---|---|---|
| 01 | [01-端口扫描与服务识别/](01-端口扫描与服务识别/) | [情报页](01-端口扫描与服务识别/端口扫描与服务识别-PortServiceScan-HexBrain实战情报.md) | — | — |
| 02 | [02-技术栈指纹识别/](02-技术栈指纹识别/) | [情报页](02-技术栈指纹识别/技术栈指纹识别-TechFingerprint-HexBrain实战情报.md) | 136 | $54,457 |
| 03 | [03-目录与敏感文件爆破/](03-目录与敏感文件爆破/) | [情报页](03-目录与敏感文件爆破/目录与敏感文件爆破-DirBrute-HexBrain实战情报.md) | 1,811 | $481,443 |
| 04 | [04-前端JS与API信息收集/](04-前端JS与API信息收集/) | [情报页](04-前端JS与API信息收集/前端JS与API信息收集-JSAPIRecon-HexBrain实战情报.md) | 2,244 | $628,746 |
| 05 | [05-SQL注入-SQLInjection/](05-SQL注入-SQLInjection/) | [情报页](05-SQL注入-SQLInjection/SQL注入-SQLInjection-HexBrain实战情报.md) | 352 | $199,707 |
| 06 | [06-XSS跨站脚本-XSS/](06-XSS跨站脚本-XSS/) | [情报页](06-XSS跨站脚本-XSS/XSS跨站脚本-XSS-HexBrain实战情报.md) | 2,651 | $618,865 |
| 07 | [07-命令注入-CommandInjection/](07-命令注入-CommandInjection/) | [情报页](07-命令注入-CommandInjection/命令注入-CommandInjection-HexBrain实战情报.md) | 1,187 | $717,607 |
| 08 | [08-文件上传-InsecureFileUpload/](08-文件上传-InsecureFileUpload/) | [情报页](08-文件上传-InsecureFileUpload/文件上传-InsecureFileUpload-HexBrain实战情报.md) | 228 | $96,508 |
| 09 | [09-路径穿越与文件包含-PathTraversalLFI/](09-路径穿越与文件包含-PathTraversalLFI/) | [情报页](09-路径穿越与文件包含-PathTraversalLFI/路径穿越与文件包含-PathTraversalLFI-HexBrain实战情报.md) | 356 | $171,130 |
| 10 | [10-XXE注入-XXE/](10-XXE注入-XXE/) | [情报页](10-XXE注入-XXE/XXE注入-XXE-HexBrain实战情报.md) | 66 | $17,600 |
| 11 | [11-SSRF-SSRF/](11-SSRF-SSRF/) | [情报页](11-SSRF-SSRF/SSRF服务端请求伪造-SSRF-HexBrain实战情报.md) | 384 | $210,217 |
| 12 | [12-反序列化-InsecureDeserialization/](12-反序列化-InsecureDeserialization/) | [情报页](12-反序列化-InsecureDeserialization/反序列化-InsecureDeserialization-HexBrain实战情报.md) | 128 | $54,666 |
| 13 | [13-模板注入-SSTI/](13-模板注入-SSTI/) | [情报页](13-模板注入-SSTI/模板注入-SSTI-HexBrain实战情报.md) | 28 | $18,560 |
| 14 | [14-NoSQL注入-NoSQLInjection/](14-NoSQL注入-NoSQLInjection/) | [情报页](14-NoSQL注入-NoSQLInjection/NoSQL注入-NoSQLInjection-HexBrain实战情报.md) | 15 | — |
| 15 | [15-表达式注入-ELInjection/](15-表达式注入-ELInjection/) | [情报页](15-表达式注入-ELInjection/表达式注入-ELInjection-HexBrain实战情报.md) | 6 | $8,700 |
| 16 | [16-JNDI注入-JNDIInjection/](16-JNDI注入-JNDIInjection/) | [情报页](16-JNDI注入-JNDIInjection/JNDI注入-JNDIInjection-HexBrain实战情报.md) | 8 | $7,300 |
| 17 | [17-CRLF注入-CRLFInjection/](17-CRLF注入-CRLFInjection/) | [情报页](17-CRLF注入-CRLFInjection/CRLF注入-CRLFInjection-HexBrain实战情报.md) | 185 | $22,644 |
| 18 | [18-XSLT注入-XSLTInjection/](18-XSLT注入-XSLTInjection/) | [情报页](18-XSLT注入-XSLTInjection/XSLT注入-XSLTInjection-HexBrain实战情报.md) | 5 | $3,600 |
| 19 | [19-CSV公式注入-CSVFormulaInjection/](19-CSV公式注入-CSVFormulaInjection/) | [情报页](19-CSV公式注入-CSVFormulaInjection/CSV公式注入-CSVFormulaInjection-HexBrain实战情报.md) | 52 | $10,912 |
| 20 | [20-邮件头注入-EmailHeaderInjection/](20-邮件头注入-EmailHeaderInjection/) | [情报页](20-邮件头注入-EmailHeaderInjection/邮件头注入-EmailHeaderInjection-HexBrain实战情报.md) | 76 | $9,300 |
| 21 | [21-越权访问-IDOR/](21-越权访问-IDOR/) | [情报页](21-越权访问-IDOR/越权访问-IDOR-HexBrain实战情报.md) | 1,732 | $687,492 |
| 22 | [22-认证绕过-AuthBypass/](22-认证绕过-AuthBypass/) | [情报页](22-认证绕过-AuthBypass/认证绕过-AuthBypass-HexBrain实战情报.md) | 932 | $344,579 |
| 23 | [23-JWT与令牌攻击-JWTTokenAttacks/](23-JWT与令牌攻击-JWTTokenAttacks/) | [情报页](23-JWT与令牌攻击-JWTTokenAttacks/JWT与令牌攻击-JWTTokenAttacks-HexBrain实战情报.md) | 680 | $250,384 |
| 24 | [24-OAuth配置错误-OAuthOIDC/](24-OAuth配置错误-OAuthOIDC/) | [情报页](24-OAuth配置错误-OAuthOIDC/OAuth配置错误-OAuthOIDC-HexBrain实战情报.md) | 190 | $92,878 |
| 25 | [25-业务逻辑漏洞-BusinessLogic/](25-业务逻辑漏洞-BusinessLogic/) | [情报页](25-业务逻辑漏洞-BusinessLogic/业务逻辑漏洞-BusinessLogic-HexBrain实战情报.md) | 457 | $109,333 |
| 26 | [26-竞态条件-RaceCondition/](26-竞态条件-RaceCondition/) | [情报页](26-竞态条件-RaceCondition/竞态条件-RaceCondition-HexBrain实战情报.md) | 129 | $40,699 |
| 27 | [27-CORS配置错误-CORSMisconfig/](27-CORS配置错误-CORSMisconfig/) | [情报页](27-CORS配置错误-CORSMisconfig/CORS配置错误-CORSMisconfig-HexBrain实战情报.md) | 80 | $2,782 |
| 28 | [28-跨站请求伪造-CSRF/](28-跨站请求伪造-CSRF/) | [情报页](28-跨站请求伪造-CSRF/跨站请求伪造-CSRF-HexBrain实战情报.md) | 593 | $78,133 |
| 29 | [29-点击劫持-Clickjacking/](29-点击劫持-Clickjacking/) | [情报页](29-点击劫持-Clickjacking/点击劫持-Clickjacking-HexBrain实战情报.md) | 191 | $10,772 |
| 30 | [30-开放重定向-OpenRedirect/](30-开放重定向-OpenRedirect/) | [情报页](30-开放重定向-OpenRedirect/开放重定向-OpenRedirect-HexBrain实战情报.md) | 532 | $74,756 |
| 31 | [31-子域名接管-SubdomainTakeover/](31-子域名接管-SubdomainTakeover/) | [情报页](31-子域名接管-SubdomainTakeover/子域名接管-SubdomainTakeover-HexBrain实战情报.md) | 578 | $168,420 |
| 32 | [32-DNS重绑定-DNSRebinding/](32-DNS重绑定-DNSRebinding/) | [情报页](32-DNS重绑定-DNSRebinding/DNS重绑定-DNSRebinding-HexBrain实战情报.md) | 14 | $4,900 |
| 33 | [33-API信息收集-APIRecon/](33-API信息收集-APIRecon/) | [情报页](33-API信息收集-APIRecon/API信息收集-APIRecon-HexBrain实战情报.md) | 1,810 | $436,360 |
| 34 | [34-API授权与BOLA-APIBOLA/](34-API授权与BOLA-APIBOLA/) | [情报页](34-API授权与BOLA-APIBOLA/API授权与BOLA-APIBOLA-HexBrain实战情报.md) | 588 | $378,085 |
| 35 | [35-API认证滥用-APIAuthAbuse/](35-API认证滥用-APIAuthAbuse/) | [情报页](35-API认证滥用-APIAuthAbuse/API认证滥用-APIAuthAbuse-HexBrain实战情报.md) | 1,342 | $473,516 |
| 36 | [36-401-403绕过-AccessBypass/](36-401-403绕过-AccessBypass/) | [情报页](36-401-403绕过-AccessBypass/401-403绕过-AccessBypass-HexBrain实战情报.md) | 830 | $278,716 |
| 37 | [37-WAF绕过-WAFBypass/](37-WAF绕过-WAFBypass/) | [情报页](37-WAF绕过-WAFBypass/WAF绕过-WAFBypass-HexBrain实战情报.md) | 990 | $340,861 |
| 38 | [38-CSP绕过-CSPBypass/](38-CSP绕过-CSPBypass/) | [情报页](38-CSP绕过-CSPBypass/CSP绕过-CSPBypass-HexBrain实战情报.md) | 57 | $10,039 |
| 39 | [39-框架与组件已知漏洞-NdayVuln/](39-框架与组件已知漏洞-NdayVuln/) | [情报页](39-框架与组件已知漏洞-NdayVuln/框架与组件已知漏洞-NdayVuln-HexBrain实战情报.md) | 54 | $10,683 |
| 40 | [40-漏洞报告生成-VulnReportGen/](40-漏洞报告生成-VulnReportGen/) | [情报页](40-漏洞报告生成-VulnReportGen/漏洞报告生成-VulnReportGen-HexBrain实战情报.md) | — | — |

01、40 两类技能没有对应的漏洞类别，情报页改用资产面数据（540 个项目、2,004 条 scope 子域名）与报告字段口径，见各自情报页。

## HexBrain 类别与本合集的映射

| HexBrain 类别 | 报告数 | 累计赏金 | 对应技能编号 |
|---|---|---|---|
| XSS | 2,496 | $542,469 | 06、38 |
| RCE | 1,310 | $866,017 | 07、08、10、12、13、16、39 |
| ACL | 1,303 | $468,814 | 21、34、36 |
| AUTH | 994 | $326,809 | 22、23、24、35 |
| CSRF | 511 | $66,578 | 28 |
| MEM | 470 | $287,827 | 12 |
| LOGIC | 418 | $130,506 | 25、26 |
| IDOR | 360 | $211,488 | 21、34 |
| REDIR | 344 | $30,724 | 30 |
| SQLI | 316 | $181,889 | 05、14 |
| SSRF | 294 | $179,546 | 11、32 |
| TRAV | 273 | $148,874 | 09 |
| INJ | 193 | $110,340 | 07、08、10、13、15、17、18、19、20 |
| CONF | 83 | $43,774 | 02、27、29、31 |
| INFO | 1,618 | $343,306 | 03、04、33、39 |
| OTHER | 3,982 | $1,068,633 | 19、26、29、40（兜底类，不建议直接引用） |
| CRYPTO | 251 | $25,498 | 无直接对应技能 |
| DOS | 20 | $6,361 | 无直接对应技能 |

HexBrain 类别粒度粗（例如 RCE 一个类别同时覆盖命令注入、文件上传、反序列化、SSTI），所以情报页的主口径不是类别，而是「弱点字段 + 标题关键词」。

## 情报页结构

每份 `*-HexBrain实战情报.md` 按同一套骨架组织，章节按实际有无数据自动增减并重新编号：

1. **同类报告规模**：同类报告数、累计赏金、有赏金占比、平均赏金、涉及厂商，并附上位类别的横向对比。
2. **弱点分布**：CWE 对齐的弱点排名（报告数 / 累计赏金），用来判断该技能在真实披露里更偏哪种子型（如 XSS 中 Reflected 与 Stored 的比例）。
3. **高产出厂商**：同类漏洞报告最多的项目，判断哪些厂商在这类问题上付费积极。
4. **代表案例**：按赏金排序的 10 条报告，含 HackerOne 原文链接、严重度、赏金、社区票数。
5. **可复用的绕过手法**：来自 HexBrain 的 17 条绕过样本（WAF、CSP、滤镜、限速、验证码）。
6. **常见 payload 形态**：来自 HexBrain 的 37 条 payload 样本。
7. **关联 CVE**：标题命中该技能的 CVE，含 CISA KEV 在野利用标记与 EPSS 概率。
8. **使用边界与复跑方式**：明确这些数字能用来做什么、不能用来做什么，并给出复核命令。

另外 37 技能（WAF 绕过）与 38 技能（CSP 绕过）的首页换成全量绕过手法库，39 技能换成 CVE 库全貌。

## 配套查询脚本

只读打开数据库（`mode=ro`），不会改动 `hexbrain.db`。默认读取本目录的上一级 `hexbrain.db`，也可用 `--db` 或环境变量 `HEXBRAIN_DB` 指定。

```bash
python query_hexbrain.py stats                        # 全库概览：18 个类别、报告数、赏金、厂商数
python query_hexbrain.py skill 06 --limit 20          # 按技能编号查（01–40）
python query_hexbrain.py class XSS --limit 20         # 按 HexBrain 类别查
python query_hexbrain.py weakness "cross-site"        # 按弱点名称查
python query_hexbrain.py cve "SQL Injection"          # 按 CVE 标题查（含 KEV / EPSS）
python query_hexbrain.py program GitLab               # 按厂商查，并给出该厂商的类别分布
python query_hexbrain.py bypass                       # 17 条绕过手法全量
python query_hexbrain.py payload sqli                 # 按分类/名称查 payload
```

输出为 Markdown 表格，可直接贴进报告或覆盖情报页里的对应章节。

## 重新生成情报页

`generate_intel.py` 是这份合集的生产脚本，与 `query_hexbrain.py` 共用同一套检索口径，保证「文档里的数字」和「脚本查出来的数字」永远一致。

```bash
python generate_intel.py            # 默认：只重算 40 份情报页（不动技能目录，不覆盖任何手册）
python generate_intel.py --full     # 从母本技能集重建整个合集（会覆盖 40 个技能文件夹）
python generate_intel.py --full --src "/path/to/Web漏洞技能集"
```

- 默认模式：重写每个技能目录下的 `*-HexBrain实战情报.md`；对尚未加过情报段的 `SKILL.md` 补一行路由 + 一段摘要，已加过的跳过。
- `--full` 模式：先删掉 40 个技能子目录，再从母本复制、重新收边；根目录的 `README.md`、两个脚本不受影响。
- 数据库位置默认取上一级的 `hexbrain.db`，可用环境变量 `HEXBRAIN_DB` 或 `HBN_DST` 覆盖输出目录。
- 所有检索关键词集中在脚本顶部的 `SPEC` 字典里（每个技能一组 `classes` / `weakness_kw` / `title_kw` / `payload` / `bypass` / `cve`），要调整某个技能的匹配口径，改这里再跑一次即可。

## 统计口径

- **窄口径（情报页主口径）**：`reports.weakness` 或 `reports.title` 命中该技能关键词。弱点字段覆盖 13,515 / 15,236 条报告（88.7%），缺口部分靠标题兜底。
- **宽口径**：HexBrain 的 `class_id` 归属，粒度粗，只作横向对比，不单独作为结论。
- 同一份报告可能同时命中多个技能的窄口径（如「SQL 注入导致 RCE」），故各技能条数相加会大于全库总量。
- 赏金统计只计 `bounty > 0` 的报告；`—` 表示样本内没有金额记录，不代表该漏洞不值钱。

## 已知数据缺陷（引用前必须看）

| 字段 | 问题 | 处理方式 |
|---|---|---|
| `cves.cvss` | 1,811 条中仅 56 条是 0–10 的有效分值，其余填的是年份 | 情报页**不展示 CVSS**，只用 KEV / EPSS / 产品 / 标题 |
| `cves.year` | 全部为 2026 | 不用于时间线判断 |
| `cves.band` | 全部为 0 | 不使用 |
| `cves.epss` | 仅 100 条非零，其余为 0.0 | 只对非零值排序展示，缺失显示 `—` |
| `cves.kev` | 1,781 / 1,811 标记为 KEV，比例异常高 | 视为「曾被收录进 KEV 相关源」的弱信号，不等于当前仍在 KEV 列表 |
| `reports.disclosed_at` | 只有 3 个取值（2024-05-12 / 2024-08-15 / 2026-01-01），属占位数据 | 情报页不展示披露日期 |
| `reports.severity` | 78.6% 为 low，与 HackerOne 公开分布偏斜 | 仅作厂商自评参考 |
| `weaknesses.sev` | 内容为乱码编码串 | 完全不使用 |
| `reports.writeup` | 绝大多数只是 HackerOne 链接，`steps_to_reproduce` 仅 2,595 条非空 | 不摘录「复盘」内容，一律回原文 |

## 使用边界

- 情报页里的案例是**已披露、已被厂商收单**的历史事实，用于选点、判断厂商在意什么、对齐话术与定级；**不能推断目标当前存在同类问题**。
- 赏金高低反映厂商定价与资产位置（主站 vs 边缘资产），不等于漏洞严重度。把「高赏金」直接写成「高危」是常见退单原因。
- 只对**明确授权**的目标执行主手册里的任何测试动作；情报页只提供情报，不构成授权。
- HexBrain 数据为 HackerOne 公开披露快照，可能存在采集时点偏差与条目遗漏；引用具体数字前，请用 `query_hexbrain.py` 复核当前库内实际值。
- 母本技能集整理自 [yaklang/hack-skills](https://github.com/yaklang/hack-skills)（MIT）与 [Hi-FullHouse/CyberSecurity-Skills](https://github.com/Hi-FullHouse/CyberSecurity-Skills)（MIT），本合集沿用其授权与署名。
