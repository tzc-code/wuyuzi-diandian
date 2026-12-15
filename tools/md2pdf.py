#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把归档 Markdown 转成 PDF（本地图片内嵌 base64，中文用系统字体）。

用法:
    python tools/md2pdf.py --limit 3          # 试转前 3 篇
    python tools/md2pdf.py --only 消费税改革    # 只转标题含关键词的
    python tools/md2pdf.py                     # 全部
"""
import argparse
import base64
import html
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ARTICLES = ROOT / "articles"
OUT = ROOT / "pdf"

CHROME_CANDIDATES = [
    Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
    Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
    Path(r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"),
]
CHROME = next((p for p in CHROME_CANDIDATES if p.exists()), None)

MIME = {
    "jpg": "image/jpeg", "jpeg": "image/jpeg", "png": "image/png",
    "webp": "image/webp", "gif": "image/gif", "bmp": "image/bmp",
}


def inline(text: str, article_dir: Path) -> str:
    def img_repl(m):
        alt, rel = m.group(1), m.group(2)
        p = (article_dir / rel).resolve()
        if not p.exists():
            return f'<span>[缺图:{html.escape(rel)}]</span>'
        data = base64.b64encode(p.read_bytes()).decode("ascii")
        mime = MIME.get(p.suffix.lower().lstrip("."), "image/jpeg")
        return f'<img src="data:{mime};base64,{data}" alt="{html.escape(alt)}">'

    # 图片必须先处理，否则会被链接正则吃掉前面的 [..](..)
    text = re.sub(r"!\[([^\]]*)\]\(([^)]+)\)", img_repl, text)
    text = re.sub(
        r"\[([^\]]+)\]\(([^)]+)\)",
        lambda m: f'<a href="{html.escape(m.group(2), quote=True)}">{html.escape(m.group(1))}</a>',
        text,
    )
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", text)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    return text


def is_special(s: str) -> bool:
    return bool(
        s == "---"
        or re.match(r"^#{1,6}\s+", s)
        or s.startswith(">")
        or re.match(r"^[-*+]\s+", s)
        or re.match(r"^\d+\.\s+", s)
    )


def md_to_body(md_text: str, article_dir: Path) -> str:
    lines = md_text.splitlines()
    # 去 frontmatter
    if lines and lines[0].strip() == "---":
        end = next((i for i in range(1, len(lines)) if lines[i].strip() == "---"), None)
        if end is not None:
            lines = lines[end + 1:]

    out, i = [], 0
    while i < len(lines):
        s = lines[i].strip()
        if not s:
            i += 1
            continue
        if s == "---":
            out.append("<hr>")
            i += 1
            continue
        m = re.match(r"^(#{1,6})\s+(.*)$", s)
        if m:
            lv = len(m.group(1))
            out.append(f"<h{lv}>{inline(m.group(2), article_dir)}</h{lv}>")
            i += 1
            continue
        if s.startswith(">"):
            buf = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                buf.append(lines[i].strip().lstrip(">").strip())
                i += 1
            out.append("<blockquote>" + "<br>".join(inline(x, article_dir) for x in buf) + "</blockquote>")
            continue
        if re.match(r"^[-*+]\s+", s):
            buf = []
            while i < len(lines) and re.match(r"^[-*+]\s+", lines[i].strip()):
                buf.append(re.sub(r"^[-*+]\s+", "", lines[i].strip()))
                i += 1
            out.append("<ul>" + "".join(f"<li>{inline(x, article_dir)}</li>" for x in buf) + "</ul>")
            continue
        if re.match(r"^\d+\.\s+", s):
            buf = []
            while i < len(lines) and re.match(r"^\d+\.\s+", lines[i].strip()):
                buf.append(re.sub(r"^\d+\.\s+", "", lines[i].strip()))
                i += 1
            out.append("<ol>" + "".join(f"<li>{inline(x, article_dir)}</li>" for x in buf) + "</ol>")
            continue
        # 普通段落：连续非特殊行合并
        buf = [s]
        i += 1
        while i < len(lines) and lines[i].strip() and not is_special(lines[i].strip()):
            buf.append(lines[i].strip())
            i += 1
        out.append("<p>" + " ".join(inline(x, article_dir) for x in buf) + "</p>")
    return "\n".join(out)


CSS = """
@page { size: A4; margin: 18mm 16mm; }
body {
  font-family: "Microsoft YaHei", "PingFang SC", "SimSun", serif;
  font-size: 11pt; line-height: 1.75; color: #222; margin: 0;
}
h1 { font-size: 20pt; margin: 0 0 14px; color: #111; border-bottom: 2px solid #333; padding-bottom: 8px; }
h2 { font-size: 15pt; margin: 20px 0 10px; color: #111; }
h3,h4,h5,h6 { font-size: 12pt; margin: 14px 0 8px; }
p { margin: 8px 0; }
blockquote {
  margin: 10px 0; padding: 8px 14px; border-left: 3px solid #888;
  background: #f6f6f6; color: #555; font-size: 10pt;
}
ul,ol { margin: 8px 0; padding-left: 24px; }
li { margin: 4px 0; }
a { color: #1a5fb4; text-decoration: none; word-break: break-all; }
img { display: block; max-width: 100%; height: auto; margin: 12px auto; }
hr { border: none; border-top: 1px solid #ddd; margin: 16px 0; }
strong { font-weight: 700; }
code { background: #f2f2f2; padding: 1px 4px; border-radius: 3px; }
"""


def convert(md_path: Path, tmpdir: Path) -> tuple[bool, str]:
    body = md_to_body(md_path.read_text(encoding="utf-8"), ARTICLES)
    doc = (
        '<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8">'
        f"<title>{html.escape(md_path.stem)}</title><style>{CSS}</style></head>"
        f"<body>{body}</body></html>"
    )
    html_path = tmpdir / (md_path.stem + ".html")
    html_path.write_text(doc, encoding="utf-8")

    pdf_path = OUT / (md_path.stem + ".pdf")
    profile = tmpdir / "chrome-profile"
    cmd = [
        str(CHROME), "--headless=new", "--disable-gpu", "--no-sandbox",
        f"--user-data-dir={profile}", "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_path}",
        html_path.resolve().as_uri(),
    ]
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=90)
        ok = pdf_path.exists() and pdf_path.stat().st_size > 500
        if not ok:
            return False, f"exit={r.returncode} err={r.stderr[-200:]}"
        return True, f"{pdf_path.stat().st_size / 1024:.0f}KB"
    except subprocess.TimeoutExpired:
        return False, "timeout"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--only", default="")
    args = ap.parse_args()

    if not CHROME:
        sys.exit("找不到 Chrome/Edge 浏览器")

    OUT.mkdir(exist_ok=True)
    files = sorted(ARTICLES.glob("*.md"))
    if args.only:
        files = [f for f in files if args.only in f.name]
    if args.limit:
        files = files[: args.limit]

    ok_n, fail = 0, []
    with tempfile.TemporaryDirectory(prefix="md2pdf-") as td:
        tmpdir = Path(td)
        for idx, f in enumerate(files, 1):
            ok, msg = convert(f, tmpdir)
            flag = "OK  " if ok else "FAIL"
            print(f"[{idx:>3}/{len(files)}] {flag} {f.name} -> {msg}", flush=True)
            if ok:
                ok_n += 1
            else:
                fail.append((f.name, msg))

    print(f"\n完成: 成功 {ok_n} / 失败 {len(fail)}；输出目录 {OUT}")
    for name, msg in fail:
        print(f"  FAIL {name}: {msg}")


if __name__ == "__main__":
    main()
