# 国产 OA / 中间件指纹与默认凭据（附属手册）

> 用途：补英文字典的缺口——国产 OA、国产中间件、国产编辑器、政企网管的识别特征与默认凭据。
> 用法：只在授权范围内使用；命中「只算线索」的判定按本技能 `SKILL.md` 执行契约走，不下漏洞结论。
> 来源：指纹与路径结构参考 `MyuriKanao/src-hunter-skill`（MIT）的 `references/dictionaries/`，按本合集口径重写并裁剪；凭据表只保留可公开复核的厂商手册口径，**不含任何目标特有信息**。

---

## 0. 使用纪律（先读）

1、只在授权资产上探测；默认凭据尝试每目标 **≤5 次**、并发 **≤4**、**≤50 次/小时**，命中即停
2、命中默认凭据后**不改任何配置**，只记录登录成功页面截图与账号角色，随后转入 P5 人工复现
3、单凭指纹（header / title / favicon）只能记 **L1 线索**；必须用第二个独立手段复证（静态资源、错误页、特定路径行为）
4、所有请求带统一 UA 与限速；命中 WAF 拦截页时记录指纹后停止该类探测，转 37 号技能

---

## 1. 国产 OA / 协同办公

| 厂商 | 必查路径 | 判定特征 | 关联技能 |
|---|---|---|---|
| 致远 OA（Seeyon） | `/seeyon/`、`/seeyon/main.do`、`/seeyon/management/index.jsp` | 响应头 `Server: SEEYON-OA`、`X-Powered-By: SEEYON`、标题「致远协同管理软件」 | 02、39、08 |
| 通达 OA（Tongda） | `/general/login.php`、`/mobile/auth_mobi.php`、`/ispirit/` | 标题「通达OA」、`PHPSESSID`、`/general/skin/` | 02、39、22 |
| 万户 ezOffice | `/defaultroot/login.jsp`、`/defaultroot/dragpage/upload.jsp` | `defaultroot` 前缀、登录页 logo | 02、08 |
| 泛微 e-cology / e-office | `/weaver/`、`/wui/index.html`、`/weaver/bsh.servlet.BshServlet` | `/weaver/` 静态资源、登录页「泛微」字样 | 02、39 |
| 用友（Yonyou）协作 / NC | `/oaerp/`、`/uapws/` | `oaerp` 前缀、NC 登录页 | 02、08 |
| 金蝶 GSiS / Apusic | `/kdgs/`、`/apusic/` | `kdgs` 前缀、Apusic 版本页 | 02、08 |
| 蓝凌 OA（Landray） | `/sys/ui/extend/theme/`、`/km/` | 标题「蓝凌」、`landray` 静态目录 | 02、39 |

判定要点：先用首页 title + favicon + 静态资源目录命中厂商，再用上表「必查路径」的**状态码与页面特征**复证，二者一致才写入资产清单。

---

## 2. 国产中间件 / 研发平台（弱口令与未授权必查）

| 组件 | 路径 | 指纹 | 风险面 |
|---|---|---|---|
| Druid（阿里） | `/druid/index.html`、`/druid/sql.html`、`/druid/weburi.html` | 标题 `Druid` | 未授权访问 SQL 监控、Session 列表 |
| Nacos | `/nacos/`、`/nacos/v1/auth/users` | 标题 `Nacos` | 默认口令、未授权配置读取 |
| XXL-JOB | `/xxl-job-admin/` | 标题「任务调度中心」 | 默认口令、执行器未授权 |
| Dubbo Admin | `/dubbo-admin/` | 页面含 `dubbo` | 未授权服务列表 |
| Apollo 配置中心 | `/portal/`、`/eureka/apps` | `apollo` / `Apollo` | 未授权配置读取 |
| SkyWalking | `/graphql`、`/` | 标题 `SkyWalking` | GraphQL 未授权查询 |
| RuoYi / JeecgBoot | `/login`、`/jeecg-boot/` | `ruoyi` / `jeecg-boot` 静态资源 | 默认口令、Nday |

联动：命中 Druid / Nacos / Apollo 先按 03 号技能确认是否未授权可读，再按 22 号技能验证默认口令，最后按 39 号技能匹配版本 Nday。

---

## 3. 富文本编辑器上传路径（与 08 号技能联动）

历史案例中，编辑器上传点占文件上传类案例的多数，判定时先确认编辑器类型再选路径：

| 编辑器 | 典型入口 | 上传后路径 |
|---|---|---|
| FCKeditor | `/FCKeditor/editor/filemanager/browser/default/connectors/test.html`、`.../jsp/connector` | `/FCKeditor/UserFiles/` |
| eWebEditor | `/ewebeditor/admin/default.jsp`、`/ewebeditor/php/upload.php` | `/ewebeditor/uploadfile/` |
| UEditor | `/ueditor/controller.jsp?action=config`、`/ueditor/php/controller.php` | `/ueditor/php/upload/` |
| KindEditor | `/kindeditor/php/upload_json.php`、`/kindeditor/jsp/upload_json.jsp` | `/kindeditor/attached/` |

纪律：**只做上传能力识别，不落 webshell**；确需上传验证按 R4 单独申请，写清文件名、存放路径、可逆性与清理方式。

---

## 4. 高危默认路径（与 03 号技能联动，按命中率排序）

| 类别 | 代表路径 | 说明 |
|---|---|---|
| 版本控制泄露 | `/.git/config`、`/.git/HEAD`、`/.svn/entries`、`/.svn/wc.db` | 先确认返回体是否含仓库内容 |
| 备份压缩包 | `/wwwroot.rar`、`/web.zip`、`/backup.zip`、`/{域名}.zip` | 命中后只读文件名与大小，不整包下载 |
| SQL 备份 | `/backup.sql`、`/db.sql`、`/dump.sql` | 只验证可读性与前几行结构，不导出 |
| 配置备份 | `/config.php.bak`、`/web.config.bak`、`/.env.bak` | 只确认存在与文件类型 |
| 探针页 | `/phpinfo.php`、`/info.php`、`/test.php`、`/probe.php` | 记录版本与路径，据此转 39 |
| 日志 | `/ctp.log`、`/logs/ctp.log`、`/runtime/logs/`、`/storage/logs/` | 只读前几行确认类型 |
| .NET 配置 | `/web.config`、`/connectionStrings.config` | 只确认可读，不导出连接串原文 |

---

## 5. 默认凭据参考（仅授权目标，命中即停）

| 系统 | 常见账号 / 口令组合 | 备注 |
|---|---|---|
| 致远 OA | `system/system`、`admin/123456`、管理控制台超级密码为厂商固定串 | 管理台与业务台分开测 |
| 通达 OA | `admin/admin`、`hr/123456`、`jhadmin/123456` | 人事与集合管理员是独立账号 |
| 万户 ezOffice | `admin/123456` | `defaultroot` 前缀 |
| 泛微 e-cology | `sysadmin/1`、`admin/123456` | 管理台与门户分开 |
| 通用中间件 | `admin/admin`、`admin/123456`、`admin/admin888`、`root/root` | Druid / Nacos / XXL-JOB 常见 |
| 国产网络设备 | `admin/admin`、`admin/厂商缩写+年份`、`superadmin/superadmin` | 网管类系统另测 SNMP 团体字 |

纪律：
1、每目标每账号 **≤5 次**，命中即停并截图，不做口令喷洒、不做字典爆破
2、命中后不新建账号、不改密码、不改任何配置
3、账号与口令在报告中一律打码（R6）

---

## 6. 与提示词/技能的联动

| 场景 | 读哪里 |
|---|---|
| 需要判定是否命中本手册的厂商 | 本技能 `SKILL.md` 执行契约的「只算线索」 |
| 命中指纹后要打 Nday | `提示词/02-框架漏洞专项执行指令.md` |
| 命中默认凭据后要验证影响 | `提示词/03-认证与令牌专项执行指令.md`（P5 前需单独授权） |
| 命中编辑器上传点 | `提示词/12-文件上传漏洞专项执行指令.md` |
| 需要把这些路径并入爆破清单 | `03-目录与敏感文件爆破` 技能（限速与限量约束不变） |

收尾时，本文件的命中项要并入对应专项的「未覆盖清单」：识别到厂商但未测的路径、未尝试的凭据组合，都要逐条写明原因。
