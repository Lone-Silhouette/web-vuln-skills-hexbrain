#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""把 `提示词/` 下的全部 Markdown 重建为 PDF。

用法（在任意目录执行均可）：
    python "提示词/export_pdf.py"                # 重建全部
    python "提示词/export_pdf.py" --only 00,05   # 只重建编号命中的文件
    python "提示词/export_pdf.py" --out ..\PDF-20270101
    python "提示词/export_pdf.py" --browser "C:\Program Files\Google\Chrome\Application\chrome.exe"

依赖：Python 3.8+、`markdown` 包（pip install markdown）、本机 Edge 或 Chrome。
原理：Markdown → HTML（带打印样式）→ 浏览器无头模式 `--print-to-pdf`。
范围：递归扫描 `提示词/` 及其全部子目录（如 `小白版/`），跳过输出目录与隐藏目录。
约定：输出到 `提示词/PDF/` 并保留原目录结构（`小白版/x.md` → `PDF/小白版/x.pdf`）；
      中间 HTML 与浏览器临时配置放系统临时目录，结束即清理。
"""

import argparse
import io
import os
import shutil
import subprocess
import sys
import tempfile
import time

MARKER = "/Type /Page"

CSS = """
@page { size: A4; margin: 16mm 14mm 16mm 14mm; }
* { box-sizing: border-box; }
body { font-family: "Microsoft YaHei", "Segoe UI", sans-serif; font-size: 10.5pt; line-height: 1.7; color: #1a1a1a; }
h1 { font-size: 19pt; border-bottom: 2.5px solid #2c5f8a; padding-bottom: 6px; margin: 0 0 14px; color: #16324a; }
h2 { font-size: 14pt; margin: 20px 0 8px; padding-left: 8px; border-left: 5px solid #2c5f8a; color: #16324a; page-break-after: avoid; }
h3 { font-size: 12pt; margin: 14px 0 6px; color: #22506f; page-break-after: avoid; }
h4 { font-size: 11pt; margin: 12px 0 5px; color: #22506f; page-break-after: avoid; }
p, li { orphans: 3; widows: 3; }
ul, ol { padding-left: 22px; margin: 6px 0; }
code { font-family: Consolas, "Courier New", monospace; font-size: 9.5pt; background: #f2f4f7; padding: 1px 4px; border-radius: 3px; color: #a3252b; }
pre { background: #f6f8fa; border: 1px solid #d8dee4; border-left: 4px solid #2c5f8a; border-radius: 4px;
      padding: 9px 12px; overflow-x: auto; page-break-inside: avoid; }
pre code { background: none; color: #1a1a1a; font-size: 9pt; padding: 0; }
table { border-collapse: collapse; width: 100%; margin: 9px 0; font-size: 9.5pt; page-break-inside: avoid; }
th, td { border: 1px solid #c9d2da; padding: 5px 7px; text-align: left; vertical-align: top; }
th { background: #e8eef4; font-weight: 600; }
tr:nth-child(even) td { background: #fafbfc; }
blockquote { margin: 8px 0; padding: 6px 12px; background: #f7f9fb; border-left: 4px solid #9bb7cc; color: #44576b; font-size: 9.5pt; }
hr { border: none; border-top: 1px solid #d8dee4; margin: 14px 0; }
strong { color: #10293d; }
"""

CANDIDATES = [
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
]


def collect_md(root, out_dir):
    """递归收集 root 下的 .md，跳过输出目录与隐藏目录。"""
    out_abs = os.path.abspath(out_dir)
    found = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in sorted(dirnames)
                       if not d.startswith(".")
                       and os.path.abspath(os.path.join(dirpath, d)) != out_abs]
        for fn in sorted(filenames):
            if fn.lower().endswith(".md"):
                found.append(os.path.join(dirpath, fn))
    return found


def find_browser(explicit=None):
    if explicit:
        return explicit if os.path.exists(explicit) else None
    env = os.environ.get("PROMPT_PDF_BROWSER")
    if env and os.path.exists(env):
        return env
    for p in CANDIDATES:
        if os.path.exists(p):
            return p
    for name in ("msedge", "chrome", "chromium"):
        p = shutil.which(name)
        if p:
            return p
    return None


def md_to_html(path, title):
    import markdown
    text = io.open(path, encoding="utf-8").read()
    body = markdown.markdown(text, extensions=["tables", "fenced_code", "sane_lists", "nl2br"])
    return (
        '<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8">'
        f"<title>{title}</title><style>{CSS}</style></head><body>{body}</body></html>"
    )


def to_pdf(browser, html_path, pdf_path, profile, timeout=120):
    cmd = [
        browser, "--headless=new", "--disable-gpu", "--no-first-run",
        "--no-pdf-header-footer", "--run-all-compositor-stages-before-draw",
        "--virtual-time-budget=8000", f"--user-data-dir={profile}",
        f"--print-to-pdf={pdf_path}", html_path,
    ]
    if os.path.exists(pdf_path):
        os.remove(pdf_path)
    for _ in range(3):
        try:
            subprocess.run(cmd, timeout=timeout,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        except subprocess.TimeoutExpired:
            pass
        if os.path.exists(pdf_path) and os.path.getsize(pdf_path) > 5000:
            return True
        time.sleep(2)
    return False


def page_count(pdf_path):
    data = open(pdf_path, "rb").read()
    return data.count(b"/Type /Page") - data.count(b"/Type /Pages")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser(description="把提示词目录下的 Markdown 重建为 PDF")
    ap.add_argument("--only", help="只处理命中的文件：按文件名或子目录名前缀，逗号分隔，如 00,05,小白版")
    ap.add_argument("--out", help="输出目录，默认 提示词/PDF")
    ap.add_argument("--browser", help="浏览器可执行文件路径（默认自动探测 Edge/Chrome）")
    args = ap.parse_args()

    try:
        import markdown  # noqa: F401
    except ImportError:
        print("缺少 markdown 包，请先执行：pip install markdown")
        return 2

    browser = find_browser(args.browser)
    if not browser:
        print("未找到 Edge 或 Chrome，请用 --browser 指定浏览器路径")
        return 2

    out_dir = args.out or os.path.join(here, "PDF")
    os.makedirs(out_dir, exist_ok=True)

    files = collect_md(here, out_dir)
    if args.only:
        keys = [k.strip() for k in args.only.split(",") if k.strip()]

        def hit(f):
            parts = os.path.relpath(f, here).split(os.sep)
            return any(p.startswith(k) for k in keys for p in parts)

        files = [f for f in files if hit(f)]
    if not files:
        print("没有匹配的 Markdown 文件")
        return 1

    tmp = tempfile.mkdtemp(prefix="prompt_pdf_")
    profile = os.path.join(tmp, "profile")
    ok, fail = [], []
    try:
        print(f"浏览器：{browser}")
        print(f"输出目录：{out_dir}")
        print(f"待转换：{len(files)} 个文件\n")
        for f in files:
            rel = os.path.relpath(f, here)
            base = os.path.splitext(rel)[0]
            html_path = os.path.join(tmp, base.replace(os.sep, "_") + ".html")
            pdf_path = os.path.join(out_dir, base + ".pdf")
            os.makedirs(os.path.dirname(pdf_path), exist_ok=True)
            io.open(html_path, "w", encoding="utf-8").write(md_to_html(f, os.path.basename(base)))
            if to_pdf(browser, html_path, pdf_path, profile):
                ok.append((base, page_count(pdf_path), os.path.getsize(pdf_path)))
                print("OK   %-42s %2d 页  %6.1f KB" % (base, ok[-1][1], ok[-1][2] / 1024.0))
            else:
                fail.append(base)
                print("FAIL %-42s 未生成有效 PDF" % base)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    print(f"\n完成 {len(ok)} 个，失败 {len(fail)} 个")
    if fail:
        print("失败清单：" + "、".join(fail))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
