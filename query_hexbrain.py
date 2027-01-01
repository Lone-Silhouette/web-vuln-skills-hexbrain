#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""HexBrain 只读查询工具（web漏洞技能合集一 配套脚本）。

用途：复核情报页里的数字、按类别/弱点/CVE 下拉案例。只读打开数据库，不改动任何数据。

用法：
    python query_hexbrain.py stats
    python query_hexbrain.py skill 06 --limit 20
    python query_hexbrain.py class XSS --limit 20
    python query_hexbrain.py weakness "cross-site scripting"
    python query_hexbrain.py cve "SQL Injection" --limit 20
    python query_hexbrain.py program GitLab
    python query_hexbrain.py bypass
    python query_hexbrain.py payload sqli

数据库默认位置：本脚本上级目录的 hexbrain.db（即 HexBrain-main/hexbrain.db）。
可用 --db 指定其他路径，或设置环境变量 HEXBRAIN_DB。
"""
import argparse
import os
import sqlite3
import sys

# 技能编号 -> (名称, HexBrain 类别, CVE/案例关键词)
SKILL_MAP = {
    "01": ("端口扫描与服务识别", [], ["open port"]),
    "02": ("技术栈指纹识别", ["CONF"], ["version", "component", "framework"]),
    "03": ("目录与敏感文件爆破", ["INFO"], ["information disclosure", "sensitive"]),
    "04": ("前端JS与API信息收集", ["INFO"], ["information disclosure", "sensitive information"]),
    "05": ("SQL注入", ["SQLI"], ["SQL Injection"]),
    "06": ("XSS跨站脚本", ["XSS"], ["Cross-site Scripting", "XSS"]),
    "07": ("命令注入", ["RCE", "INJ"], ["Command Injection", "OS Command"]),
    "08": ("文件上传", ["RCE", "INJ"], ["Unrestricted Upload", "File Upload"]),
    "09": ("路径穿越与文件包含", ["TRAV"], ["Path Traversal", "Directory Traversal", "File Inclusion"]),
    "10": ("XXE注入", ["INJ", "RCE"], ["XML External Entity", "XXE"]),
    "11": ("SSRF服务端请求伪造", ["SSRF"], ["Server-Side Request Forgery", "SSRF"]),
    "12": ("反序列化", ["RCE", "MEM"], ["Deserialization", "Deserialize"]),
    "13": ("模板注入", ["RCE", "INJ"], ["Template Injection", "Server-Side Template"]),
    "14": ("NoSQL注入", ["SQLI", "INJ"], ["NoSQL"]),
    "15": ("表达式注入", ["INJ", "RCE"], ["Expression Language", "EL Injection", "SpEL", "OGNL"]),
    "16": ("JNDI注入", ["RCE", "INJ"], ["JNDI"]),
    "17": ("CRLF注入", ["INJ"], ["CRLF", "HTTP Response Splitting"]),
    "18": ("XSLT注入", ["INJ"], ["XSLT", "XPath"]),
    "19": ("CSV公式注入", ["INJ", "OTHER"], ["CSV"]),
    "20": ("邮件头注入", ["INJ"], ["Mail", "SMTP", "Email"]),
    "21": ("越权访问", ["IDOR", "ACL"], ["Authorization Bypass", "Insecure Direct Object"]),
    "22": ("认证绕过", ["AUTH"], ["Authentication Bypass", "Improper Authentication"]),
    "23": ("JWT与令牌攻击", ["AUTH"], ["JWT", "Token"]),
    "24": ("OAuth配置错误", ["AUTH"], ["OAuth", "OpenID", "SAML"]),
    "25": ("业务逻辑漏洞", ["LOGIC"], ["Business Logic"]),
    "26": ("竞态条件", ["LOGIC", "OTHER"], ["Race Condition", "Concurrent"]),
    "27": ("CORS配置错误", ["CONF", "INFO"], ["CORS", "Cross-Origin"]),
    "28": ("跨站请求伪造", ["CSRF"], ["Cross-Site Request Forgery", "CSRF"]),
    "29": ("点击劫持", ["OTHER", "CONF"], ["Clickjack", "UI Redress", "Framing"]),
    "30": ("开放重定向", ["REDIR"], ["Open Redirect", "URL Redirection"]),
    "31": ("子域名接管", ["INFO", "CONF"], ["Subdomain"]),
    "32": ("DNS重绑定", ["SSRF"], ["DNS"]),
    "33": ("API信息收集", ["INFO"], ["Information Disclosure"]),
    "34": ("API授权与BOLA", ["IDOR", "ACL"], ["Authorization Bypass", "Object Reference"]),
    "35": ("API认证滥用", ["AUTH"], ["Authentication Bypass", "Token"]),
    "36": ("401-403绕过", ["ACL"], ["Authorization Bypass", "Access Control"]),
    "37": ("WAF绕过", ["INJ", "XSS"], ["WAF", "Firewall"]),
    "38": ("CSP绕过", ["XSS"], ["Content Security Policy"]),
    "39": ("框架与组件已知漏洞", ["RCE", "INFO"], []),
    "40": ("漏洞报告生成", [], []),
}

SEV = {"critical": "严重", "high": "高", "medium": "中", "low": "低", "none": "无"}


def money(v):
    return "—" if not v else "$" + format(int(round(v)), ",")


def resolve_db(explicit=None):
    if explicit:
        return explicit
    env = os.environ.get("HEXBRAIN_DB")
    if env:
        return env
    here = os.path.dirname(os.path.abspath(__file__))
    for cand in (os.path.join(here, "..", "hexbrain.db"),
                 os.path.join(here, "hexbrain.db"),
                 os.path.join(here, "..", "HexBrain-main", "hexbrain.db")):
        if os.path.isfile(cand):
            return os.path.abspath(cand)
    sys.exit("找不到 hexbrain.db，请用 --db 指定路径，或设置环境变量 HEXBRAIN_DB")


def connect(path):
    uri = "file:" + path.replace("\\", "/") + "?mode=ro"
    c = sqlite3.connect(uri, uri=True)
    c.row_factory = sqlite3.Row
    return c


def table(headers, rows):
    out = ["| " + " | ".join(headers) + " |", "|" + "|".join(["---"] * len(headers)) + "|"]
    for r in rows:
        out.append("| " + " | ".join(str(x) for x in r) + " |")
    return "\n".join(out)


def like_clause(col, kws):
    return " or ".join([f"lower({col}) like ?"] * len(kws))


def like_args(kws):
    return ["%" + k.lower() + "%" for k in kws]


def cmd_stats(db):
    t, b = db.execute("select count(*), coalesce(sum(bounty),0) from reports").fetchone()
    print(f"# HexBrain 概览\n\n- 报告 {t:,} 条，累计赏金 {money(b)}\n")
    rows = db.execute(
        "select c.id, c.name, c.count, c.bounty, "
        "(select count(distinct program) from reports r where r.class_id=c.id) p "
        "from classes c order by c.count desc").fetchall()
    print(table(["类别", "名称", "报告数", "累计赏金", "厂商数"],
                [(r["id"], r["name"], f"{r['count']:,}", money(r["bounty"]), r["p"]) for r in rows]))
    n_k = db.execute("select count(*) from cves where kev=1").fetchone()[0]
    n_c = db.execute("select count(*) from cves").fetchone()[0]
    print(f"\n- CVE {n_c:,} 条，其中 CISA KEV {n_k:,} 条"
          f"\n- 绕过手法 {db.execute('select count(*) from bypasses').fetchone()[0]} 条"
          f"，payload {db.execute('select count(*) from payloads').fetchone()[0]} 条"
          f"，项目 {db.execute('select count(*) from programs').fetchone()[0]} 个")


def cmd_class(db, cid, limit):
    cid = cid.upper()
    stat = db.execute("select name,count,bounty from classes where id=?", (cid,)).fetchone()
    if not stat:
        sys.exit(f"没有类别 {cid}，可用：{', '.join(r[0] for r in db.execute('select id from classes'))}")
    print(f"# {cid} — {stat['name']}\n")
    print(f"- 报告 {stat['count']:,} 条，累计赏金 {money(stat['bounty'])}\n")
    print("## 弱点分布\n")
    rows = db.execute("select name,count,bounty from weaknesses where class_id=? order by count desc limit 8",
                      (cid,)).fetchall()
    print(table(["弱点", "报告数", "累计赏金"], [(r["name"], f"{r['count']:,}", money(r["bounty"])) for r in rows]))
    print("\n## 代表案例（按赏金）\n")
    rows = db.execute("select id,title,program,severity,bounty,votes from reports where class_id=? "
                      "order by bounty desc, votes desc limit ?", (cid, limit)).fetchall()
    print(table(["报告", "厂商", "严重度", "赏金", "票数", "标题"],
                [(f"[{r['id']}](https://hackerone.com/reports/{r['id']})", r["program"],
                  SEV.get(r["severity"], r["severity"]), money(r["bounty"]), r["votes"],
                  (r["title"] or "").replace("|", "/")[:90]) for r in rows]))


def cmd_weakness(db, kw, limit):
    rows = db.execute("select class_id,name,count,bounty from weaknesses where " + like_clause("name", [kw]) +
                      " order by count desc limit ?", like_args([kw]) + [limit]).fetchall()
    print(f"# 弱点检索：{kw}\n")
    if not rows:
        print("无匹配条目。")
        return
    print(table(["类别", "弱点", "报告数", "累计赏金"],
                [(r["class_id"], r["name"], f"{r['count']:,}", money(r["bounty"])) for r in rows]))


def cmd_cve(db, kw, limit):
    rows = db.execute("select id,title,product,kev,epss from cves where " + like_clause("title", [kw]) +
                      " order by epss desc, id limit ?", like_args([kw]) + [limit]).fetchall()
    print(f"# CVE 检索：{kw}\n")
    if not rows:
        print("无匹配条目。")
        return
    print(table(["CVE", "产品", "KEV", "EPSS", "标题"],
                [(f"[{r['id']}](https://nvd.nist.gov/vuln/detail/{r['id']})", r["product"],
                  "是" if r["kev"] else "否", f"{r['epss']:.4f}" if r["epss"] else "—",
                  (r["title"] or "").replace("|", "/")[:80]) for r in rows]))


def cmd_program(db, kw, limit):
    rows = db.execute("select program,count(*) n,coalesce(sum(bounty),0) b from reports where " +
                      like_clause("program", [kw]) + " group by program order by n desc limit ?",
                      like_args([kw]) + [limit]).fetchall()
    print(f"# 项目检索：{kw}\n")
    if not rows:
        print("无匹配条目。")
        return
    print(table(["项目", "报告数", "累计赏金"], [(r["program"], f"{r['n']:,}", money(r["b"])) for r in rows]))
    print("\n## 各类别分布\n")
    rows = db.execute("select class_id,count(*) n from reports where " + like_clause("program", [kw]) +
                      " group by class_id order by n desc limit 10", like_args([kw])).fetchall()
    print(table(["类别", "报告数"], [(r["class_id"], f"{r['n']:,}") for r in rows]))


def cmd_bypass(db):
    rows = db.execute("select * from bypasses order by bounty desc").fetchall()
    print("# 绕过手法全库（17 条）\n")
    print(table(["手法", "漏洞类型", "针对防护", "厂商", "赏金", "原始报告"],
                [(r["title"], r["vulnerability"], r["protection_type"], r["program"], money(r["bounty"]),
                  f"[{r['report_id']}](https://hackerone.com/reports/{r['report_id']})") for r in rows]))


def cmd_payload(db, kw):
    rows = db.execute("select category,title,payload from payloads where " +
                      like_clause("category || ' ' || title", [kw]) + " order by category",
                      like_args([kw])).fetchall()
    print(f"# payload 检索：{kw}\n")
    if not rows:
        print("无匹配条目。")
        return
    print(table(["分类", "名称", "payload"],
                [(r["category"], r["title"], "`" + (r["payload"] or "").replace("|", "\\|")[:120] + "`")
                 for r in rows]))


def cmd_skill(db, sid, limit):
    key = sid.zfill(2)
    if key not in SKILL_MAP:
        sys.exit(f"未知技能编号 {sid}，有效范围 01–40")
    name, classes, cves = SKILL_MAP[key]
    print(f"# 技能 {key} — {name}\n")
    if classes:
        ph = "(" + ",".join(["?"] * len(classes)) + ")"
        n, b, p = db.execute(f"select count(*), coalesce(sum(bounty),0), count(distinct program) "
                             f"from reports where class_id in {ph}", classes).fetchone()
        print(f"- 映射类别：{'、'.join(classes)}")
        print(f"- 报告 {n:,} 条，累计赏金 {money(b)}，厂商 {p} 家\n")
        print("## 代表案例\n")
        rows = db.execute(f"select id,title,program,severity,bounty from reports where class_id in {ph} "
                          f"order by bounty desc limit ?", classes + [limit]).fetchall()
        print(table(["报告", "厂商", "严重度", "赏金", "标题"],
                    [(f"[{r['id']}](https://hackerone.com/reports/{r['id']})", r["program"],
                      SEV.get(r["severity"], r["severity"]), money(r["bounty"]),
                      (r["title"] or "").replace("|", "/")[:88]) for r in rows]))
    else:
        print("- 本技能不映射 HexBrain 漏洞类别（横切数据，见情报页）\n")
    if cves:
        print("\n## 关联 CVE\n")
        rows = db.execute("select id,product,kev,epss from cves where " + like_clause("title", cves) +
                          " order by epss desc limit ?", like_args(cves) + [limit]).fetchall()
        if rows:
            print(table(["CVE", "产品", "KEV", "EPSS"],
                        [(f"[{r['id']}](https://nvd.nist.gov/vuln/detail/{r['id']})", r["product"],
                          "是" if r["kev"] else "否", f"{r['epss']:.4f}" if r["epss"] else "—") for r in rows]))
        else:
            print("无匹配条目。")


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    ap = argparse.ArgumentParser(description="HexBrain 只读查询工具")
    ap.add_argument("--db", help="hexbrain.db 路径")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("stats", help="全库概览")
    sp = sub.add_parser("class", help="按漏洞类别查")
    sp.add_argument("id")
    sp.add_argument("--limit", type=int, default=10)
    sp = sub.add_parser("skill", help="按技能编号（01-40）查")
    sp.add_argument("id")
    sp.add_argument("--limit", type=int, default=10)
    sp = sub.add_parser("weakness", help="按弱点名称关键词查")
    sp.add_argument("kw")
    sp.add_argument("--limit", type=int, default=15)
    sp = sub.add_parser("cve", help="按 CVE 标题关键词查")
    sp.add_argument("kw")
    sp.add_argument("--limit", type=int, default=15)
    sp = sub.add_parser("program", help="按厂商名查")
    sp.add_argument("kw")
    sp.add_argument("--limit", type=int, default=10)
    sub.add_parser("bypass", help="绕过手法全库")
    sp = sub.add_parser("payload", help="按分类/名称查 payload")
    sp.add_argument("kw")

    a = ap.parse_args()
    db = connect(resolve_db(a.db))
    if a.cmd == "stats":
        cmd_stats(db)
    elif a.cmd == "class":
        cmd_class(db, a.id, a.limit)
    elif a.cmd == "skill":
        cmd_skill(db, a.id, a.limit)
    elif a.cmd == "weakness":
        cmd_weakness(db, a.kw, a.limit)
    elif a.cmd == "cve":
        cmd_cve(db, a.kw, a.limit)
    elif a.cmd == "program":
        cmd_program(db, a.kw, a.limit)
    elif a.cmd == "bypass":
        cmd_bypass(db)
    elif a.cmd == "payload":
        cmd_payload(db, a.kw)


if __name__ == "__main__":
    main()
