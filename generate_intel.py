# -*- coding: utf-8 -*-
"""按原 Web 漏洞技能集模版生成 HexBrain 增强版技能合集（情报层）。

口径说明：
  - 宽口径：HexBrain 漏洞类别（classes）下的全部报告，作为「上位类别」参考量。
  - 窄口径：报告弱点字段(weakness) 或 报告标题(title) 命中该技能关键词，作为「同类报告」主口径。

用法：
    python generate_intel.py              # 默认：只重算 40 份情报页，不动技能目录
    python generate_intel.py --full       # 从母本技能集重建整个合集（会覆盖技能文件夹）

路径约定（都可用环境变量覆盖）：
    HBN_SRC        母本技能集目录（仅 --full 时读取；依次取 --src、HBN_SRC、
                   脚本上一级目录下的 `Web漏洞技能集`，都找不到则报错退出）
    HBN_DST        输出目录（默认本脚本所在目录）
    HEXBRAIN_DB    hexbrain.db 路径（默认在上一级目录找）
说明：默认模式只重写 `*-HexBrain实战情报.md`，并给尚未改造的 SKILL.md 补情报段；
      --full 模式会先删掉 40 个技能子目录再从母本复制，根目录的 README / 两个脚本不受影响。
"""
import argparse
import os
import re
import shutil
import sqlite3

HERE = os.path.dirname(os.path.abspath(__file__))
SRC_FALLBACK = os.path.join(HERE, os.pardir, "Web漏洞技能集")
DST = os.environ.get("HBN_DST", HERE)


def _resolve_src(cli):
    """母本技能集目录：--src > HBN_SRC > 同级上位目录，找不到直接报错。"""
    cand = cli or os.environ.get("HBN_SRC") or SRC_FALLBACK
    path = os.path.abspath(cand)
    if not os.path.isdir(path):
        raise SystemExit(
            f"找不到母本技能集目录：{path}\n"
            "请用 --src <目录> 或环境变量 HBN_SRC 指定母本技能集位置（仅 --full 模式需要）")
    return path


def _find_db():
    if os.environ.get("HEXBRAIN_DB"):
        return os.environ["HEXBRAIN_DB"]
    for cand in (os.path.join(HERE, "..", "hexbrain.db"),
                 os.path.join(HERE, "hexbrain.db"),
                 os.path.join(HERE, "..", "HexBrain-main", "hexbrain.db")):
        if os.path.isfile(cand):
            return os.path.abspath(cand)
    raise SystemExit("找不到 hexbrain.db，请设置环境变量 HEXBRAIN_DB")


DB = _find_db()

SEV = {"critical": "严重", "high": "高", "medium": "中", "low": "低", "none": "无"}

SPEC = {
    "01": dict(cn="端口扫描与服务识别", en="PortServiceScan", mode="asset", classes=[],
               weakness_kw=[], title_kw=[], payload=[], bypass=[], cve=["open port"]),
    "02": dict(cn="技术栈指纹识别", en="TechFingerprint", classes=["CONF"],
               weakness_kw=["using components with known", "misconfiguration"],
               title_kw=["outdated", "old version", "using components", "component"],
               payload=[], bypass=[], cve=["version", "component", "framework"]),
    "03": dict(cn="目录与敏感文件爆破", en="DirBrute", classes=["INFO"],
               weakness_kw=["directory listing", "information disclosure", "sensitive information", "file and directory"],
               title_kw=["directory listing", "backup", "source code", ".git", ".svn", "exposed"],
               payload=[], bypass=["Input filters"], cve=["information disclosure", "sensitive"]),
    "04": dict(cn="前端JS与API信息收集", en="JSAPIRecon", classes=["INFO"],
               weakness_kw=["information disclosure", "privacy violation", "sensitive information"],
               title_kw=["information disclosure", "api key", "leak", "exposed", "sensitive"],
               payload=[], bypass=[], cve=["information disclosure", "sensitive information"]),
    "05": dict(cn="SQL注入", en="SQLInjection", classes=["SQLI"], weakness_kw=["sql injection"],
               title_kw=["sql injection", "sqli"], payload=["sqli"],
               bypass=["SQL Injection"], cve=["SQL Injection"]),
    "06": dict(cn="XSS跨站脚本", en="XSS", classes=["XSS"],
               weakness_kw=["cross-site scripting", "cross-site scripting (xss)", "reflected xss"],
               title_kw=["xss", "cross-site scripting"], payload=["xss"],
               bypass=["Cross-site Scripting"], cve=["Cross-site Scripting", "XSS"]),
    "07": dict(cn="命令注入", en="CommandInjection", classes=["RCE", "INJ"],
               weakness_kw=["command injection", "code injection", "os command"],
               title_kw=["command injection", "os command", "rce", "remote code execution"],
               payload=["cmd"], bypass=["Remote Code Execution"], cve=["Command Injection", "OS Command"]),
    "08": dict(cn="文件上传", en="InsecureFileUpload", classes=["RCE", "INJ"],
               weakness_kw=["unrestricted upload", "file with dangerous type"],
               title_kw=["upload"], payload=[], bypass=["Remote Code Execution"],
               cve=["Unrestricted Upload", "File Upload"]),
    "09": dict(cn="路径穿越与文件包含", en="PathTraversalLFI", classes=["TRAV"],
               weakness_kw=["path traversal", "file inclusion", "resource in another sphere", "file name or path"],
               title_kw=["path traversal", "directory traversal", "lfi", "file inclusion"],
               payload=["trav"], bypass=["Path Traversal"],
               cve=["Path Traversal", "Directory Traversal", "File Inclusion"]),
    "10": dict(cn="XXE注入", en="XXE", classes=["INJ", "RCE"],
               weakness_kw=["xml external", "xml entity"],
               title_kw=["xxe", "xml external"], payload=["xxe"], bypass=[],
               cve=["XML External Entity", "XXE"]),
    "11": dict(cn="SSRF服务端请求伪造", en="SSRF", classes=["SSRF"],
               weakness_kw=["server-side request forgery"],
               title_kw=["ssrf", "server-side request"], payload=["ssrf"],
               bypass=["Server-Side Request Forgery"], cve=["Server-Side Request Forgery", "SSRF"]),
    "12": dict(cn="反序列化", en="InsecureDeserialization", classes=["RCE", "MEM"],
               weakness_kw=["deserialization", "untrusted data"],
               title_kw=["deserialization", "deserialize", "unserialize", "pickle"],
               payload=[], bypass=[], cve=["Deserialization", "Deserialize"]),
    "13": dict(cn="模板注入", en="SSTI", classes=["RCE", "INJ"],
               weakness_kw=["template"], title_kw=["template injection", "ssti"],
               payload=["ssti"], bypass=["Remote Code Execution"],
               cve=["Template Injection", "Server-Side Template"]),
    "14": dict(cn="NoSQL注入", en="NoSQLInjection", classes=["SQLI", "INJ"],
               weakness_kw=["nosql"], title_kw=["nosql", "mongo"],
               payload=[], bypass=[], cve=["NoSQL"]),
    "15": dict(cn="表达式注入", en="ELInjection", classes=["INJ", "RCE"],
               weakness_kw=["expression language"], 
               title_kw=["expression language", "spel", "ognl", "el injection"],
               payload=[], bypass=[], cve=["Expression Language", "EL Injection", "SpEL", "OGNL"]),
    "16": dict(cn="JNDI注入", en="JNDIInjection", classes=["RCE", "INJ"],
               weakness_kw=["jndi", "ldap injection"], title_kw=["jndi"],
               payload=[], bypass=[], cve=["JNDI"]),
    "17": dict(cn="CRLF注入", en="CRLFInjection", classes=["INJ"],
               weakness_kw=["crlf injection", "response splitting", "http headers"],
               title_kw=["crlf", "header injection", "response splitting"],
               payload=[], bypass=[], cve=["CRLF", "HTTP Response Splitting"]),
    "18": dict(cn="XSLT注入", en="XSLTInjection", classes=["INJ"],
               weakness_kw=["xslt", "xpath"], title_kw=["xslt", "xpath"],
               payload=[], bypass=[], cve=["XSLT", "XPath"]),
    "19": dict(cn="CSV公式注入", en="CSVFormulaInjection", classes=["INJ", "OTHER"],
               weakness_kw=["formula elements in a csv", "csv"],
               title_kw=["csv", "formula injection"], payload=[], bypass=[], cve=["CSV"]),
    "20": dict(cn="邮件头注入", en="EmailHeaderInjection", classes=["INJ"],
               weakness_kw=["http headers", "crlf injection", "improper neutralization of http headers"],
               title_kw=["email header", "mail header", "smtp injection"],
               payload=[], bypass=[], cve=["Mail", "SMTP", "Email"]),
    "21": dict(cn="越权访问", en="IDOR", classes=["IDOR", "ACL"],
               weakness_kw=["insecure direct object reference", "improper access control", "improper authorization",
                            "privilege escalation"],
               title_kw=["idor", "insecure direct object", "authorization bypass", "access control"],
               payload=[], bypass=["Authentication Bypass"],
               cve=["Authorization Bypass", "Insecure Direct Object"]),
    "22": dict(cn="认证绕过", en="AuthBypass", classes=["AUTH"],
               weakness_kw=["improper authentication", "authentication bypass", "insufficiently protected credentials"],
               title_kw=["authentication bypass", "auth bypass", "login bypass", "bypass authentication"],
               payload=[], bypass=["Authentication Bypass"],
               cve=["Authentication Bypass", "Improper Authentication"]),
    "23": dict(cn="JWT与令牌攻击", en="JWTTokenAttacks", classes=["AUTH"],
               weakness_kw=["session", "credentials", "cookie"],
               title_kw=["jwt", "token", "session fixation", "session"],
               payload=[], bypass=["Login and identity"], cve=["JWT", "Token"]),
    "24": dict(cn="OAuth配置错误", en="OAuthOIDC", classes=["AUTH"],
               weakness_kw=["authentication bypass using an alternate path"], 
               title_kw=["oauth", "openid", "redirect_uri", "sso"],
               payload=[], bypass=["OAuth"], cve=["OAuth", "OpenID", "SAML"]),
    "25": dict(cn="业务逻辑漏洞", en="BusinessLogic", classes=["LOGIC"],
               weakness_kw=["business logic", "assumed-immutable", "expected behavior"],
               title_kw=["business logic", "logic flaw", "price manipulation", "logic"],
               payload=[], bypass=[], cve=["Business Logic"]),
    "26": dict(cn="竞态条件", en="RaceCondition", classes=["LOGIC", "OTHER"],
               weakness_kw=["race condition", "concurrent execution", "toctou"],
               title_kw=["race condition", "race"], payload=[],
               bypass=["Two-factor", "verification codes"], cve=["Race Condition", "Concurrent"]),
    "27": dict(cn="CORS配置错误", en="CORSMisconfig", classes=["CONF", "INFO"],
               weakness_kw=["origin validation"], title_kw=["cors", "cross-origin", "access-control-allow"],
               payload=[], bypass=["CORS"], cve=["CORS", "Cross-Origin"]),
    "28": dict(cn="跨站请求伪造", en="CSRF", classes=["CSRF"],
               weakness_kw=["cross-site request forgery"],
               title_kw=["csrf", "cross-site request forgery"],
               payload=[], bypass=["Cross-Site Request Forgery"],
               cve=["Cross-Site Request Forgery", "CSRF"]),
    "29": dict(cn="点击劫持", en="Clickjacking", classes=["OTHER", "CONF"],
               weakness_kw=["ui redressing", "clickjacking"],
               title_kw=["clickjacking", "clickjack", "x-frame-options", "iframe"],
               payload=[], bypass=[], cve=["Clickjack", "UI Redress", "Framing"]),
    "30": dict(cn="开放重定向", en="OpenRedirect", classes=["REDIR"],
               weakness_kw=["open redirect"], title_kw=["open redirect", "redirect"],
               payload=[], bypass=[], cve=["Open Redirect", "URL Redirection"]),
    "31": dict(cn="子域名接管", en="SubdomainTakeover", mode="asset", classes=["INFO", "CONF"],
               weakness_kw=[], title_kw=["subdomain", "takeover", "dangling"],
               payload=[], bypass=[], cve=["Subdomain"]),
    "32": dict(cn="DNS重绑定", en="DNSRebinding", classes=["SSRF"],
               weakness_kw=["reverse dns"], title_kw=["dns rebinding", "rebinding"],
               payload=[], bypass=["Earlier fixes"], cve=["DNS"]),
    "33": dict(cn="API信息收集", en="APIRecon", classes=["INFO"],
               weakness_kw=["information disclosure", "privacy violation"],
               title_kw=["swagger", "api documentation", "api key", "endpoint", "graphql introspection"],
               payload=[], bypass=[], cve=["Information Disclosure"]),
    "34": dict(cn="API授权与BOLA", en="APIBOLA", classes=["IDOR", "ACL"],
               weakness_kw=["insecure direct object reference", "improper authorization", "missing authorization"],
               title_kw=["bola", "object reference", "authorization", "graphql"],
               payload=[], bypass=["Authentication Bypass"],
               cve=["Authorization Bypass", "Object Reference"]),
    "35": dict(cn="API认证滥用", en="APIAuthAbuse", classes=["AUTH"],
               weakness_kw=["improper authentication", "insufficiently protected credentials", "hard-coded credentials"],
               title_kw=["api key", "token", "authentication"],
               payload=[], bypass=["Login and identity"], cve=["Authentication Bypass", "Token"]),
    "36": dict(cn="401-403绕过", en="AccessBypass", classes=["ACL"],
               weakness_kw=["improper access control", "forced browsing", "missing authorization",
                            "client-side enforcement"],
               title_kw=["403 bypass", "401 bypass", "access control bypass", "authorization bypass"],
               payload=[], bypass=["Login and identity"],
               cve=["Authorization Bypass", "Access Control"]),
    "37": dict(cn="WAF绕过", en="WAFBypass", mode="bypass", classes=["INJ", "XSS"],
               weakness_kw=["improper input validation", "improper neutralization"],
               title_kw=["waf", "bypass"], payload=[],
               bypass=["Web application firewalls", "WAF", "Firewall", "Input filters"],
               cve=["WAF", "Firewall"]),
    "38": dict(cn="CSP绕过", en="CSPBypass", mode="bypass", classes=["XSS"],
               weakness_kw=["content security"], title_kw=["content security policy", "csp"],
               payload=["xss"], bypass=["Content Security Policy"], cve=["Content Security Policy"]),
    "39": dict(cn="框架与组件已知漏洞", en="NdayVuln", mode="cve", classes=["RCE", "INFO"],
               weakness_kw=["using components with known", "known vulnerabilities"],
               title_kw=["outdated", "old version", "component"], payload=[],
               bypass=["Earlier fixes"], cve=[]),
    "40": dict(cn="漏洞报告生成", en="VulnReportGen", mode="schema", classes=[],
               weakness_kw=[], title_kw=[], payload=[], bypass=[], cve=[]),
}

CN_NUM = "一二三四五六七八九十"


def conn():
    c = sqlite3.connect(DB)
    c.row_factory = sqlite3.Row
    return c


DBX = conn()
TOTAL_REPORTS = DBX.execute("select count(*) from reports").fetchone()[0]
TOTAL_BOUNTY = DBX.execute("select coalesce(sum(bounty),0) from reports").fetchone()[0]
TOTAL_KEV = DBX.execute("select count(*) from cves where kev=1").fetchone()[0]
TOTAL_CVE = DBX.execute("select count(*) from cves").fetchone()[0]


def money(v):
    return "—" if not v else "$" + format(int(round(v)), ",")


def pct(a, b):
    return f"{a / b * 100:.1f}%" if b else "—"


def in_clause(n):
    return "(" + ",".join(["?"] * n) + ")"


def like_clause(col, kws):
    return " or ".join([f"lower({col}) like ?"] * len(kws))


def like_args(kws):
    return ["%" + k.lower() + "%" for k in kws]


def narrow_pred(spec):
    """返回 (where_sql, args) 或 (None, [])——弱点字段或标题命中。"""
    conds, args = [], []
    if spec.get("weakness_kw"):
        conds.append("(" + like_clause("weakness", spec["weakness_kw"]) + ")")
        args += like_args(spec["weakness_kw"])
    if spec.get("title_kw"):
        conds.append("(" + like_clause("title", spec["title_kw"]) + ")")
        args += like_args(spec["title_kw"])
    if not conds:
        return None, []
    return "(" + " or ".join(conds) + ")", args


def narrow_stats(spec):
    where, args = narrow_pred(spec)
    if not where:
        return None
    return DBX.execute(
        f"select count(*), coalesce(sum(bounty),0), count(distinct program), "
        f"sum(case when bounty>0 then 1 else 0 end) from reports where {where}", args).fetchone()


def class_stats(classes):
    if not classes:
        return None
    return DBX.execute(
        f"select count(*), coalesce(sum(bounty),0), count(distinct program) from reports "
        f"where class_id in {in_clause(len(classes))}", classes).fetchone()


# ---------------- 数据块 ----------------
def block_scale(spec):
    cls = spec["classes"]
    ns = narrow_stats(spec)
    cs = class_stats(cls)
    if not ns and not cs:
        return ""
    out = ["## 同类报告规模", ""]
    if ns:
        n, bounty, programs, paid = ns
        avg = bounty / paid if paid else 0
        out += ["| 指标 | 数值 | 口径 |", "|---|---|---|",
                f"| 同类公开报告 | {n:,} 条 | 弱点字段或标题命中本技能关键词 |",
                f"| 累计赏金 | {money(bounty)} | 同上 |",
                f"| 有赏金报告占比 | {pct(paid, n)}（{paid:,} 条） | 同上 |",
                f"| 单条平均赏金 | {money(avg)} | 仅计有赏金样本 |",
                f"| 涉及厂商 | {programs} 家 | 同上 |"]
    if cs:
        n2, b2, p2 = cs
        names = []
        for cid in cls:
            r = DBX.execute("select name,count from classes where id=?", (cid,)).fetchone()
            if r:
                names.append(f"{cid}（{r['count']:,}）")
        out += [f"| 上位类别报告 | {n2:,} 条 | {' + '.join(names)}，类别口径，仅供横向对比 |"]
    out.append("")
    return "\n".join(out)


def block_weakness(spec):
    cls, kws = spec["classes"], spec["weakness_kw"]
    if not cls:
        return ""
    ph = in_clause(len(cls))
    rows = []
    if kws:
        rows = DBX.execute(
            f"select class_id,name,count,bounty from weaknesses where class_id in {ph} and "
            f"({like_clause('name', kws)}) order by count desc limit 8", list(cls) + like_args(kws)).fetchall()
        title = "## 弱点分布（CWE 对齐，按报告数）"
    if not rows:
        rows = DBX.execute(
            f"select class_id,name,count,bounty from weaknesses where class_id in {ph} "
            f"order by count desc limit 6", list(cls)).fetchall()
        title = "## 上位类别弱点分布（库内无本技能的精确弱点条目，供参考）"
    if not rows:
        return ""
    out = [title, "", "| # | 类别 | 弱点 | 报告数 | 累计赏金 |", "|---|---|---|---|---|"]
    for i, r in enumerate(rows, 1):
        out.append(f"| {i} | {r['class_id']} | {r['name']} | {r['count']:,} | {money(r['bounty'])} |")
    out.append("")
    return "\n".join(out)


def block_programs(spec):
    where, args = narrow_pred(spec)
    if where:
        rows = DBX.execute(
            f"select program, count(*) n, coalesce(sum(bounty),0) b from reports where {where} "
            f"group by program order by n desc limit 8", args).fetchall()
        label = "## 高产出厂商（同类报告数 Top）"
    elif spec["classes"]:
        rows = DBX.execute(
            f"select program, count(*) n, coalesce(sum(bounty),0) b from reports "
            f"where class_id in {in_clause(len(spec['classes']))} group by program order by n desc limit 8",
            spec["classes"]).fetchall()
        label = "## 高产出厂商（上位类别，参考）"
    else:
        return ""
    if not rows:
        return ""
    out = [label, "", "| # | 厂商 | 报告数 | 累计赏金 |", "|---|---|---|---|"]
    for i, r in enumerate(rows, 1):
        out.append(f"| {i} | {r['program']} | {r['n']:,} | {money(r['b'])} |")
    out.append("")
    return "\n".join(out)


def block_cases(spec, limit=10):
    where, args = narrow_pred(spec)
    if where:
        label = "## 代表案例（同类，按赏金 Top）"
        rows = DBX.execute(
            f"select id,title,program,severity,bounty,votes from reports where {where} "
            f"order by bounty desc, votes desc limit ?", args + [limit]).fetchall()
    elif spec["classes"]:
        label = "## 代表案例（上位类别，按赏金 Top）"
        rows = DBX.execute(
            f"select id,title,program,severity,bounty,votes from reports "
            f"where class_id in {in_clause(len(spec['classes']))} order by bounty desc, votes desc limit ?",
            spec["classes"] + [limit]).fetchall()
    else:
        return ""
    if not rows:
        return ("## 代表案例\n\n库内没有可对齐的公开案例；该类问题在 HackerOne 披露样本中占比极低，"
                "选点与验证请以主手册为准。\n")
    out = [label, "", "| # | 报告 | 厂商 | 严重度 | 赏金 | 票数 | 标题 |", "|---|---|---|---|---|---|---|"]
    for i, r in enumerate(rows, 1):
        title = (r["title"] or "").replace("|", "/")[:96]
        out.append(f"| {i} | [{r['id']}](https://hackerone.com/reports/{r['id']}) | {r['program']} | "
                   f"{SEV.get(r['severity'], r['severity'])} | {money(r['bounty'])} | {r['votes']} | {title} |")
    out.append("")
    return "\n".join(out)


def block_bypass(kws, limit=12):
    if not kws:
        return ""
    col = "vulnerability || ' ' || protection_type || ' ' || title"
    rows = DBX.execute(
        f"select title,protection_type,vulnerability,program,bounty,report_id from bypasses "
        f"where {like_clause(col, kws)} order by bounty desc limit ?", like_args(kws) + [limit]).fetchall()
    if not rows:
        return ("## 可复用的绕过手法\n\n库内暂无与本技能直接对应的绕过样本"
                "（HexBrain 共收录 17 条，覆盖 WAF / CSP / 滤镜 / 限速 / 验证码）。\n")
    out = ["## 可复用的绕过手法", "",
           "| 手法 | 针对防护 | 漏洞类型 | 厂商 | 赏金 | 原始报告 |", "|---|---|---|---|---|---|"]
    for r in rows:
        out.append(f"| {r['title']} | {r['protection_type']} | {r['vulnerability']} | {r['program']} | "
                   f"{money(r['bounty'])} | [{r['report_id']}](https://hackerone.com/reports/{r['report_id']}) |")
    out.append("")
    return "\n".join(out)


def block_payload(cats):
    if not cats:
        return ""
    args = [c.lower() for c in cats]
    rows = DBX.execute(
        f"select category,title,payload from payloads where lower(category) in {in_clause(len(args))} "
        f"order by title", args).fetchall()
    if not rows:
        return ""
    out = ["## 常见 payload 形态", "", "| 分类 | 名称 | payload |", "|---|---|---|"]
    for r in rows:
        p = (r["payload"] or "").replace("`", "&#96;").replace("|", "\\|").replace("\n", " ")[:160]
        out.append(f"| {r['category']} | {r['title']} | `{p}` |")
    out.append("")
    return "\n".join(out)


def block_cve(kws, limit=12):
    if not kws:
        return ""
    rows = DBX.execute(
        f"select id,title,product,kev,epss from cves where {like_clause('title', kws)} "
        f"order by epss desc, id limit ?", like_args(kws) + [limit]).fetchall()
    if not rows:
        return ("## 关联 CVE\n\nHexBrain 的 1,811 条 CVE 中未检索到与本技能匹配的条目。"
                "该类风险更多来自应用自身实现，组件侧 N-day 检索请走 39 技能。\n")
    out = ["## 关联 CVE（含 CISA KEV 在野利用标记）", "",
           "| CVE | 产品 | 标题 | KEV | EPSS |", "|---|---|---|---|---|"]
    for r in rows:
        title = (r["title"] or "").replace("|", "/")[:80]
        epss = f"{r['epss']:.4f}" if r["epss"] else "—"
        out.append(f"| [{r['id']}](https://nvd.nist.gov/vuln/detail/{r['id']}) | {r['product']} | {title} | "
                   f"{'是' if r['kev'] else '否'} | {epss} |")
    out.append("")
    return "\n".join(out)


def block_asset(limit=10):
    out = ["## 资产面画像（subdomains / programs）", ""]
    tp = DBX.execute("select count(*), coalesce(sum(total_subdomains),0) from programs").fetchone()
    ts = DBX.execute("select count(*) from subdomains").fetchone()[0]
    out += ["| 指标 | 数值 |", "|---|---|",
            f"| 收录赏金项目 | {tp[0]:,} 个 |",
            f"| 在 scope 子域名条目 | {ts:,} 条 |",
            f"| 项目自报子域名总量 | {int(tp[1]):,} 个 |", ""]
    rows = DBX.execute(
        "select program_name, count(*) n, sum(count) c from subdomains group by program_name "
        "order by n desc limit ?", (limit,)).fetchall()
    if rows:
        out += ["| # | 项目 | scope 条目数 | 子域名计数 |", "|---|---|---|---|"]
        for i, r in enumerate(rows, 1):
            out.append(f"| {i} | {r['program_name']} | {r['n']} | {r['c'] or 0} |")
        out.append("")
    return "\n".join(out)


def block_bypass_full():
    rows = DBX.execute("select * from bypasses order by bounty desc").fetchall()
    out = ["## 全量绕过手法库（17 条）", "",
           "| # | 手法 | 漏洞类型 | 针对防护 | 厂商 | 赏金 | 原始报告 |",
           "|---|---|---|---|---|---|---|"]
    for i, r in enumerate(rows, 1):
        out.append(f"| {i} | {r['title']} | {r['vulnerability']} | {r['protection_type']} | {r['program']} | "
                   f"{money(r['bounty'])} | [{r['report_id']}](https://hackerone.com/reports/{r['report_id']}) |")
    out.append("")
    return "\n".join(out)


def block_cve_full():
    prods = DBX.execute("select product, count(*) n from cves group by product order by n desc limit 15").fetchall()
    hi = DBX.execute("select id,title,product,epss from cves where epss>0 order by epss desc limit 10").fetchall()
    out = ["## CVE 库规模", "", "| 指标 | 数值 |", "|---|---|",
           f"| 收录 CVE | {TOTAL_CVE:,} 条 |",
           f"| CISA KEV 标记（已知在野利用） | {TOTAL_KEV:,} 条 |",
           f"| 带非零 EPSS 概率 | {DBX.execute('select count(*) from cves where epss>0').fetchone()[0]} 条 |", ""]
    out += ["## 受影响产品 Top 15", "", "| # | 产品 | CVE 数 |", "|---|---|---|"]
    for i, r in enumerate(prods, 1):
        out.append(f"| {i} | {r['product']} | {r['n']} |")
    out.append("")
    out += ["## EPSS 概率最高的条目", "", "| CVE | 产品 | 标题 | EPSS |", "|---|---|---|---|"]
    for r in hi:
        title = (r["title"] or "").replace("|", "/")[:78]
        out.append(f"| [{r['id']}](https://nvd.nist.gov/vuln/detail/{r['id']}) | {r['product']} | {title} | "
                   f"{r['epss']:.4f} |")
    out.append("")
    return "\n".join(out)


def block_schema():
    sev = DBX.execute("select severity,count(*) n from reports group by severity order by n desc").fetchall()
    out = ["## 报告字段口径（写报告时可对齐）", "",
           "| 字段 | 含义 | 能否直接引用 |", "|---|---|---|",
           "| `id` | HackerOne 报告编号 | 可以，拼成 `https://hackerone.com/reports/<id>` 即原文 |",
           "| `program` | 所属赏金项目 | 可以 |",
           "| `severity` | 厂商自评严重度 | 仅作参考，不等于平台定级 |",
           "| `bounty` | 实付赏金 | 可以，反映厂商定价而非漏洞严重度 |",
           "| `votes` | 社区投票数 | 可作「同行认可度」参考 |",
           "| `disclosed_at` | 披露日期 | **不可引用**，库内仅 3 个取值，属占位数据 |",
           "| `writeup` / `steps_to_reproduce` / `impact` | 原文链接与厂商结论 | 需打开原始报告核实后再引用 |", ""]
    out += ["## 全库严重度分布", "", "| 严重度 | 报告数 |", "|---|---|"]
    for r in sev:
        out.append(f"| {SEV.get(r['severity'], r['severity'])} | {r['n']:,} |")
    out.append("")
    return "\n".join(out)


def renumber(md):
    out, i = [], 0
    for ln in md.splitlines():
        if ln.startswith("## ") and ln[3:4] in CN_NUM and "、" in ln[3:6]:
            out.append(f"## {CN_NUM[i]}、{ln.split('、', 1)[1]}")
            i += 1
        else:
            out.append(ln)
    return "\n".join(out)


def intel_name(spec):
    return f"{spec['cn']}-{spec['en']}-HexBrain实战情报.md"


def build_intel(sid, spec):
    parts = [f"# {spec['cn']} · HexBrain 实战情报",
             (f"> 数据来源：HexBrain 本地库 `hexbrain.db`（HackerOne 公开披露快照，共 {TOTAL_REPORTS:,} 条报告、"
              f"{money(TOTAL_BOUNTY)} 赏金、{TOTAL_CVE:,} 条 CVE 中 {TOTAL_KEV:,} 条带 CISA KEV 标记）。"
              "\n"
              "> 统计口径、已知脏字段与免责说明见合集根目录 [README.md](../README.md)；"
              "引用任何数字前请先用 `query_hexbrain.py` 复核。")]

    mode = spec.get("mode")
    if mode == "asset":
        parts += [block_asset(), block_scale(spec), block_cases(spec, 8)]
    elif mode == "bypass":
        parts += [block_bypass_full(), block_scale(spec), block_cases(spec, 8)]
    elif mode == "cve":
        parts += [block_cve_full(), block_scale(spec), block_cases(spec, 8)]
    elif mode == "schema":
        parts += [block_schema()]
    else:
        parts += [block_scale(spec), block_weakness(spec), block_programs(spec), block_cases(spec, 10),
                  block_bypass(spec["bypass"]), block_payload(spec["payload"]), block_cve(spec["cve"], 10)]

    parts += ["## 使用边界与复跑方式", "",
              "- 这些是**已披露、已被厂商收单**的公开案例，用于选点、构造验证思路与判断厂商在意什么，"
              "不能推断目标一定存在同类问题。",
              "- 赏金高低反映厂商定价与资产位置（主站 vs 边缘资产），**不等于严重度**；"
              "把「高赏金」直接写成「高危」是常见的报告退单原因。",
              "- 复跑与下钻：", "", "```bash"]
    if spec["classes"]:
        parts.append(f"python query_hexbrain.py class {spec['classes'][0]} --limit 20")
    if spec.get("weakness_kw"):
        parts.append(f"python query_hexbrain.py weakness \"{spec['weakness_kw'][0]}\" --limit 20")
    if spec.get("cve"):
        parts.append(f"python query_hexbrain.py cve \"{spec['cve'][0]}\" --limit 20")
    parts.append(f"python query_hexbrain.py skill {sid} --limit 20")
    parts += ["```", ""]

    return renumber("\n\n".join([p.strip() for p in parts if p and p.strip()]))


def short_summary(spec):
    lines = ["## HexBrain 实战情报", ""]
    ns = narrow_stats(spec)
    cs = class_stats(spec["classes"])
    if ns and ns[0]:
        n, bounty, programs, paid = ns
        lines.append(f"- 同类公开披露报告 **{n:,}** 条，累计赏金 **{money(bounty)}**，涉及 **{programs}** 家厂商")
    elif cs:
        n2, b2, p2 = cs
        lines.append(f"- 上位类别（{'、'.join(spec['classes'])}）披露报告 **{n2:,}** 条、"
                     f"累计赏金 **{money(b2)}**、厂商 **{p2}** 家")
    if spec["classes"]:
        rows = DBX.execute(
            f"select name,count from weaknesses where class_id in {in_clause(len(spec['classes']))} "
            f"order by count desc limit 3", spec["classes"]).fetchall()
        if rows:
            lines.append("- 上位类别最高频弱点（参考）：" + "、".join(f"{r['name']}（{r['count']:,}）" for r in rows))
    top = None
    where, args = narrow_pred(spec)
    if where:
        top = DBX.execute(f"select id,program,bounty from reports where {where} and bounty>0 "
                          f"order by bounty desc limit 1", args).fetchone()
    elif spec["classes"]:
        top = DBX.execute(f"select id,program,bounty from reports where class_id in "
                          f"{in_clause(len(spec['classes']))} order by bounty desc limit 1",
                          spec["classes"]).fetchone()
    if top and top["bounty"]:
        lines.append(f"- 单笔最高赏金：**{money(top['bounty'])}**（{top['program']}，报告 {top['id']}）")
    if spec["bypass"]:
        col = "vulnerability || ' ' || protection_type || ' ' || title"
        cnt = DBX.execute(f"select count(*) from bypasses where {like_clause(col, spec['bypass'])}",
                          like_args(spec["bypass"])).fetchone()[0]
        if cnt:
            lines.append(f"- 可复用的绕过手法：**{cnt}** 条（附厂商与原始报告链接）")
    if spec["payload"]:
        args2 = [c.lower() for c in spec["payload"]]
        cnt = DBX.execute(f"select count(*) from payloads where lower(category) in {in_clause(len(args2))}",
                          args2).fetchone()[0]
        if cnt:
            lines.append(f"- 收录 payload 形态：**{cnt}** 条")
    if spec["cve"]:
        cnt = DBX.execute(f"select count(*) from cves where {like_clause('title', spec['cve'])}",
                          like_args(spec["cve"])).fetchone()[0]
        if cnt:
            kev = DBX.execute(f"select count(*) from cves where kev=1 and {like_clause('title', spec['cve'])}",
                              like_args(spec["cve"])).fetchone()[0]
            lines.append(f"- 关联 CVE：**{cnt}** 条，其中 CISA KEV 在野利用 **{kev}** 条")
    lines += ["", f"完整统计、Top 案例清单与复跑命令见 [{intel_name(spec)}]({intel_name(spec)})。", ""]
    return "\n".join(lines)


def patch_skill_md(path, spec):
    base = os.path.dirname(path)
    with open(path, encoding="utf-8") as f:
        text = f.read()
    if "HexBrain 实战情报" in text:
        return False
    lines = text.split("\n")
    row = (f"| [{intel_name(spec)}]({intel_name(spec)}) | "
           f"HexBrain 实战情报（同类报告统计、代表案例、绕过手法、关联 CVE） |")
    last_tbl = None
    for i, ln in enumerate(lines):
        if ln.startswith("| ["):
            last_tbl = i
    if last_tbl is not None:
        lines.insert(last_tbl + 1, row)
    block = short_summary(spec).rstrip("\n").split("\n")
    idx = next((i for i, ln in enumerate(lines) if ln.strip() == "## 上手顺序"), None)
    if idx is None:
        lines += [""] + block + [""]
    else:
        lines[idx:idx] = block + [""]
    # 清掉母本自带的死链行（路由表指向的文件不存在）
    fixed = []
    for ln in lines:
        m = re.match(r"^\| \[[^\]]+\]\(([^)]+\.md)\)", ln)
        if m and not os.path.isfile(os.path.join(base, m.group(1))):
            continue
        fixed.append(ln)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(fixed))
    return True


KEEP = ("README.md", "query_hexbrain.py", "generate_intel.py")


def main():
    ap = argparse.ArgumentParser(description="重建 HexBrain 情报层")
    ap.add_argument("--full", action="store_true",
                    help="从母本技能集重建全部技能目录（会覆盖已有技能文件夹）")
    ap.add_argument("--src", default=None,
                    help="母本技能集目录，仅 --full 时使用；未指定时取环境变量 HBN_SRC，"
                         "再退回脚本上一级目录的 Web漏洞技能集")
    a = ap.parse_args()

    src = _resolve_src(a.src) if a.full else None

    if a.full:
        if os.path.exists(DST):
            for name in os.listdir(DST):
                p = os.path.join(DST, name)
                if os.path.isdir(p):
                    shutil.rmtree(p)
        else:
            os.makedirs(DST)
        folders = sorted(d for d in os.listdir(src)
                         if re.match(r"^\d{2}-", d) and os.path.isdir(os.path.join(src, d)))
        assert len(folders) == 40, f"母本应有 40 个技能目录，实际 {len(folders)}"
        for folder in folders:
            shutil.copytree(os.path.join(src, folder), os.path.join(DST, folder))
    else:
        folders = sorted(d for d in os.listdir(DST)
                         if re.match(r"^\d{2}-", d) and os.path.isdir(os.path.join(DST, d)))
        if len(folders) != 40:
            raise SystemExit(f"本目录应有 40 个技能目录，实际 {len(folders)}；首次生成请加 --full")

    patched = 0
    for folder in folders:
        sid = folder[:2]
        spec = SPEC[sid]
        dst_dir = os.path.join(DST, folder)
        intel = build_intel(sid, spec)
        with open(os.path.join(dst_dir, intel_name(spec)), "w", encoding="utf-8", newline="\n") as f:
            f.write(intel)
        patched += 1 if patch_skill_md(os.path.join(dst_dir, "SKILL.md"), spec) else 0
        print(f"{folder}: 情报页 {len(intel)} 字符")

    print(f"done: 共 {len(folders)} 个技能，本次新补 SKILL.md {patched} 个，情报页已全部刷新")


if __name__ == "__main__":
    main()
