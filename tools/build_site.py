# -*- coding: utf-8 -*-
"""Build static site for IGCSE-PHYSICS-NOTE into docs/.

Usage:  python3 tools/build_site.py
Output: docs/*.html, docs/assets/{site.css,site.js}, docs/search.json, docs/.nojekyll
Stdlib only (no network, no third-party packages).
"""
import io, json, os, re, shutil, html, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, "docs")
ASSETS_SRC = os.path.join(ROOT, "tools", "assets")

SITE_TITLE = "IGCSE Physics 0625 · 复习笔记"
SITE_SUB = "CAIE 2026–2028 · Core / Extended 双层级 · 中英双语"

PAGE_RE = re.compile(r"^IG\(([EC])\)_TOPIC(\d)_(core_)?(completely_)?(en|cn)\.md$")

TOPIC_NAMES = {
    1: ("Motion, Forces and Energy", "运动、力与能量"),
    2: ("Thermal Physics", "热学"),
    3: ("Waves", "波"),
    4: ("Electricity and Magnetism", "电与磁"),
    5: ("Nuclear Physics", "原子物理"),
    6: ("Space Physics", "空间物理"),
}

# ---------------------------------------------------------------- inline

CODE_TOKEN = "\x00C%d\x00"
BR_TOKEN = "\x00BR\x00"


def inline(text):
    codes = []

    def keep(m):
        codes.append(m.group(1))
        return CODE_TOKEN % (len(codes) - 1)

    text = re.sub(r"`([^`]+)`", keep, text)
    text = re.sub(r"<br\s*/?>", BR_TOKEN, text)
    text = html.escape(text, quote=False)
    text = text.replace(BR_TOKEN, "<br>")
    # links / images
    text = re.sub(r"!\[([^\]]*)\]\(([^)\s]+)\)",
                  r'<img src="\2" alt="\1" loading="lazy">', text)
    text = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)",
                  r'<a href="\2">\1</a>', text)
    # bold containing italic, closed by a triple run:  **a *b***  ->  <strong>a <em>b</em></strong>
    text = re.sub(r"\*\*([^*]+?)\*([^*]+)\*\*\*", r"<strong>\1<em>\2</em></strong>", text)
    text = re.sub(r"\*\*\*(.+?)\*\*\*", r"<strong><em>\1</em></strong>", text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<![\w*])\*([^*\n]+?)\*(?![\w*])", r"<em>\1</em>", text)
    text = re.sub(r"~~(.+?)~~", r"<del>\1</del>", text)

    def back(m):
        return "<code>%s</code>" % html.escape(codes[int(m.group(1))], quote=False)

    return re.sub(r"\x00C(\d+)\x00", back, text)


def strip_md(text):
    text = re.sub(r"`([^`]+)`", r"\1", text)
    text = re.sub(r"!\[([^\]]*)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = text.replace("**", "").replace("~~", "")
    text = re.sub(r"<br\s*/?>", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def slugify(text, used):
    base = strip_md(text)
    s = re.sub(r"[^\w\u4e00-\u9fff·]+", "-", base.lower()).strip("-")[:60]
    if not s:
        s = "section"
    cand, n = s, 1
    while cand in used:
        n += 1
        cand = "%s-%d" % (s, n)
    used.add(cand)
    return cand


# ---------------------------------------------------------------- blocks

def render_table(lines):
    rows = [l.strip() for l in lines]
    out = ['<div class="table-wrap"><table>']
    header = rows[0]
    cells = [c.strip() for c in header.strip("|").split("|")]
    out.append("<thead><tr>" + "".join("<th>%s</th>" % inline(c) for c in cells) + "</tr></thead><tbody>")
    for r in rows[2:]:
        cs = [c.strip() for c in r.strip().strip("|").split("|")]
        out.append("<tr>" + "".join("<td>%s</td>" % inline(c) for c in cs) + "</tr>")
    out.append("</tbody></table></div>")
    return "".join(out)


LIST_RE = re.compile(r"^(\s*)([-*+]|\d+\.)\s+(.*)$")


def render_list(lines, i):
    """Render a nested list; returns (html, next_index)."""
    items = []
    while i < len(lines):
        m = LIST_RE.match(lines[i])
        if not m:
            break
        items.append((len(m.group(1)), m.group(2), m.group(3)))
        i += 1
    html_out = []
    stack = []  # (indent, tag)
    for indent, marker, content in items:
        tag = "ol" if marker[0].isdigit() else "ul"
        while stack and indent < stack[-1][0]:
            html_out.append("</li></%s>" % stack.pop()[1])
        if not stack or indent > stack[-1][0]:
            html_out.append("<%s>" % tag)
            stack.append((indent, tag))
        elif tag != stack[-1][1]:
            html_out.append("</li></%s>" % stack.pop()[1])
            html_out.append("<%s>" % tag)
            stack.append((indent, tag))
        else:
            html_out.append("</li>")
        html_out.append("<li>" + inline(content))
    while stack:
        html_out.append("</li></%s>" % stack.pop()[1])
    return "".join(html_out), i


CALLOUT_CLASS = [("\U0001F9E0", "idea"), ("\U0001F3E0", "example"), ("\U0001F517", "link"),
                 ("\U0001F4CC", "pin"), ("\u26A0", "warn"), ("\u2705", "good"), ("\u274C", "bad"),
                 ("\U0001F6A8", "warn")]


def callout_class(text):
    for ch, cls in CALLOUT_CLASS:
        if ch in text:
            return "callout " + cls
    return "callout"


def convert_md(text):
    """Return (html_body, sections) where sections = [(heading_text, [plain lines])]."""
    lines = text.replace("\r\n", "\n").split("\n")
    out, sections = [], []
    used = set()
    para, i = [], 0
    cur_head, cur_text = "概述", []

    def flush_para():
        if para:
            out.append("<p>%s</p>" % inline(" ".join(x.strip() for x in para)))
            cur_text.append(" ".join(x.strip() for x in para))
            del para[:]

    while i < len(lines):
        line = lines[i]
        s = line.rstrip()
        # fenced code
        if s.lstrip().startswith("```"):
            flush_para()
            fence = s.lstrip()[3:].strip()
            buf, i = [], i + 1
            while i < len(lines) and not lines[i].lstrip().startswith("```"):
                buf.append(lines[i])
                i += 1
            i += 1
            body = html.escape("\n".join(buf), quote=False)
            cls = ' class="lang-%s"' % fence if fence else ""
            out.append("<pre><code%s>%s</code></pre>" % (cls, body))
            continue
        if not s.strip():
            flush_para()
            i += 1
            continue
        # heading
        m = re.match(r"^(#{1,6})\s+(.*)$", s)
        if m:
            flush_para()
            lvl = len(m.group(1))
            title = m.group(2).strip()
            hid = slugify(title, used)
            out.append('<h%d id="%s"><a class="anchor" href="#%s">#</a>%s</h%d>' % (lvl, hid, hid, inline(title), lvl))
            if lvl <= 2:
                if cur_head != "概述":
                    sections.append((cur_head, cur_text))
                cur_head, cur_text = strip_md(title), []
            i += 1
            continue
        # hr
        if re.match(r"^\s*([-*_])\1{2,}\s*$", s):
            flush_para()
            out.append("<hr>")
            i += 1
            continue
        # table
        if "|" in s and i + 1 < len(lines) and re.match(r"^\s*\|?[\s:|-]+\|[\s:|-]*$", lines[i + 1]) and "-" in lines[i + 1]:
            flush_para()
            j = i
            tbl = []
            while j < len(lines) and "|" in lines[j]:
                tbl.append(lines[j])
                j += 1
            out.append(render_table(tbl))
            cur_text.append(strip_md(" ".join(tbl)))
            i = j
            continue
        # blockquote
        if s.lstrip().startswith(">"):
            flush_para()
            buf = []
            while i < len(lines) and lines[i].lstrip().startswith(">"):
                buf.append(re.sub(r"^\s*>\s?", "", lines[i]))
                i += 1
            inner = []
            for b in buf:
                if not b.strip():
                    continue
                if b.lstrip().startswith("> "):
                    b = re.sub(r"^\s*>\s?", "", b)
                inner.append(inline(b))
            out.append('<blockquote class="%s">%s</blockquote>' % (
                callout_class(" ".join(buf)), "<br>".join(inner)))
            cur_text.append(strip_md(" ".join(buf)))
            continue
        # image alone
        m = re.match(r"^\s*!\[([^\]]*)\]\(([^)\s]+)\)\s*$", s)
        if m:
            flush_para()
            out.append('<figure><img src="%s" alt="%s" loading="lazy"><figcaption>%s</figcaption></figure>'
                       % (m.group(2), m.group(1), inline(m.group(1))))
            i += 1
            continue
        # list
        if LIST_RE.match(line):
            flush_para()
            j = i
            buf = []
            while j < len(lines) and (LIST_RE.match(lines[j]) or
                                      (buf and lines[j].strip() and lines[j].startswith("  "))):
                buf.append(lines[j])
                j += 1
            block, _ = render_list(buf, 0)
            out.append(block)
            cur_text.append(strip_md(" ".join(buf)))
            i = j
            continue
        para.append(line)
        i += 1
    flush_para()
    sections.append((cur_head, cur_text))
    return "\n".join(out), sections


# ---------------------------------------------------------------- pages

def page_tpl(title, body, nav, toc, meta, prev, nxt, cfg_js):
    return TPL.format(title=html.escape(title), body=body, nav=nav, toc=toc, meta=meta,
                      prev=prev, nxt=nxt, site_title=SITE_TITLE, site_sub=SITE_SUB, cfg=cfg_js)


def chips(p):
    out = []
    out.append('<span class="chip tier-%s">%s</span>' % (p["tier"].lower(), "Extended" if p["tier"] == "E" else "Core"))
    out.append('<span class="chip">%s</span>' % ("中文 · 双语" if p["lang"] == "cn" else "English"))
    if p["completely"]:
        out.append('<span class="chip alt">学习顺序版</span>')
    return "".join(out)


def build():
    files = sorted(os.listdir(ROOT))
    pages = {}
    for fn in files:
        m = PAGE_RE.match(fn)
        if not m:
            continue
        tier, topic, core, comp, lang = m.groups()
        slug = "t%s-%s-%s" % (topic, tier.lower(), "cn" if lang == "cn" else "en")
        if comp:
            slug += "-completely"
        pages[fn] = {
            "file": fn, "url": slug + ".html", "tier": tier, "topic": int(topic),
            "completely": bool(comp), "lang": lang, "core": bool(core),
        }

    # titles from first h1
    for fn, p in pages.items():
        with io.open(os.path.join(ROOT, fn), encoding="utf-8") as f:
            head = f.read(4000)
        m = re.search(r"^#\s+(.+)$", head, re.M)
        p["title"] = strip_md(m.group(1)) if m else fn

    # nav: tier -> variant -> topic -> langs
    nav = {}
    for p in pages.values():
        nav.setdefault(p["tier"], {}).setdefault(p["completely"], {}).setdefault(p["topic"], {})[p["lang"]] = p

    tier_label = {"E": ("Extended 考生（Paper 2 + Paper 4）", "全考纲 Core + Supplement"),
                  "C": ("Core 考生（Paper 1 + Paper 3）", "仅 Core 层级")}

    def nav_html(current):
        parts = ['<a class="nav-home" href="index.html">首页 · 总览</a>']
        for tier in ("E", "C"):
            if tier not in nav:
                continue
            label, sub = tier_label[tier]
            parts.append('<div class="nav-group"><div class="nav-head"><b>%s</b><span>%s</span></div>' % (label, sub))
            for comp in (False, True):
                if comp not in nav[tier]:
                    continue
                if comp:
                    parts.append('<div class="nav-sub">学习顺序版（内容相同，顺序重排）</div>')
                for topic in sorted(nav[tier][comp]):
                    en, cn = TOPIC_NAMES[topic]
                    row = ['<div class="nav-row"><span class="nav-topic">%d · %s</span><span class="nav-links">' % (topic, cn)]
                    langs = nav[tier][comp][topic]
                    for lg, txt in (("en", "EN"), ("cn", "中")):
                        if lg in langs:
                            p = langs[lg]
                            cls = ' class="cur"' if current and p["url"] == current["url"] else ""
                            row.append('<a href="%s"%s>%s</a>' % (p["url"], cls, txt))
                        else:
                            row.append('<span class="off">%s</span>' % txt)
                    row.append("</span></div>")
                    parts.append("".join(row))
            parts.append("</div>")
        parts.append('<div class="nav-foot"><a href="%s" target="_blank" rel="noopener">GitHub 仓库</a>'
                     ' · <a href="https://lg-leo.github.io/IGCSE-PHYSICS-NOTE/" target="_blank" rel="noopener">在线站点</a></div>'
                     % "https://github.com/LG-leo/IGCSE-PHYSICS-NOTE")
        return "".join(parts)

    order = sorted(pages.values(), key=lambda p: (p["tier"] != "E", p["completely"], p["topic"], p["lang"]))
    search = []
    os.makedirs(DOCS, exist_ok=True)

    for idx, p in enumerate(order):
        with io.open(os.path.join(ROOT, p["file"]), encoding="utf-8") as f:
            md = f.read()
        body, sections = convert_md(md)
        for head, texts in sections:
            txt = strip_md(" ".join(texts))
            if not txt:
                continue
            search.append({"u": p["url"], "t": p["title"], "h": head, "x": txt[:1200]})
        # TOC
        toc_items = re.findall(r'<h([234]) id="([^"]+)"><a class="anchor"[^>]*>#</a>(.*?)</h\1>', body)
        toc = "".join('<a class="toc-l%d" href="#%s">%s</a>' % (int(l), i, t) for l, i, t in toc_items)
        toc_html = '<div class="toc-title">本页目录</div>' + toc if toc else ""
        # sibling links
        sib = []
        for lg, txt in (("en", "English 版"), ("cn", "中文（双语）版")):
            for q in pages.values():
                if q["topic"] == p["topic"] and q["tier"] == p["tier"] and q["completely"] == p["completely"]:
                    if q["lang"] == lg and q["url"] != p["url"]:
                        sib.append('<a class="sib" href="%s">%s</a>' % (q["url"], txt))
        for q in pages.values():
            if q["topic"] == p["topic"] and q["tier"] == p["tier"] and q["lang"] == p["lang"] and q["completely"] != p["completely"]:
                other = "标准顺序版" if p["completely"] else "学习顺序版"
                sib.append('<a class="sib alt" href="%s">%s</a>' % (q["url"], other))
        meta = '<div class="meta">%s%s</div>' % (chips(p), " ".join(sib))
        prev_p = order[idx - 1] if idx > 0 else None
        next_p = order[idx + 1] if idx + 1 < len(order) else None
        prev = '<a class="pg prev" href="%s"><span>上一份</span>%s</a>' % (prev_p["url"], html.escape(prev_p["title"])) if prev_p else "<span></span>"
        nxt = '<a class="pg next" href="%s"><span>下一份</span>%s</a>' % (next_p["url"], html.escape(next_p["title"])) if next_p else "<span></span>"
        html_out = page_tpl(p["title"], body, nav_html(p), toc_html, meta,
                            '<div class="pager">%s%s</div>' % (prev, nxt), "", "")
        with io.open(os.path.join(DOCS, p["url"]), "w", encoding="utf-8") as f:
            f.write(html_out)
        # 兼容页：与源文件名同名，如 IG(E)_TOPIC4_cn.html —— 便于直接分享"原文件名"
        compat = p["file"][:-3] + ".html"
        with io.open(os.path.join(DOCS, compat), "w", encoding="utf-8") as f:
            f.write(html_out.replace("</head>", '<link rel="canonical" href="%s"></head>' % p["url"]))

    # home page
    rows = []
    for tier in ("E", "C"):
        for comp in (False, True):
            for topic in sorted(nav.get(tier, {}).get(comp, {})):
                langs = nav[tier][comp][topic]
                cells = []
                for lg in ("en", "cn"):
                    if lg in langs:
                        q = langs[lg]
                        cells.append('<a href="%s">%s</a>' % (q["url"], "English" if lg == "en" else "中文（双语）"))
                    else:
                        cells.append('<span class="off">—</span>')
                rows.append("<tr><td>%s</td><td>%s</td><td>%d · %s</td><td>%s</td></tr>" % (
                    "Extended (E)" if tier == "E" else "Core (C)",
                    "学习顺序版" if comp else "标准版",
                    topic, TOPIC_NAMES[topic][1], "".join(cells)))
    matrix = ('<div class="table-wrap"><table><thead><tr><th>层级</th><th>阅读顺序</th>'
              '<th>Topic</th><th>语言</th></tr></thead><tbody>%s</tbody></table></div>' % "".join(rows))
    home_body = HOME_BODY.replace("@@MATRIX@@", matrix).replace(
        "@@TOTAL@@", str(len(order))).replace("@@TS@@", "2026-12-06")
    with io.open(os.path.join(DOCS, "index.html"), "w", encoding="utf-8") as f:
        f.write(page_tpl("首页 · IGCSE Physics 0625 复习笔记", home_body, nav_html(None), "", "", "", "", ""))

    with io.open(os.path.join(DOCS, "search.json"), "w", encoding="utf-8") as f:
        json.dump(search, f, ensure_ascii=False, separators=(",", ":"))
    for name in ("site.css", "site.js"):
        shutil.copy(os.path.join(ASSETS_SRC, name), os.path.join(DOCS, "assets", name))
    if os.path.isdir(os.path.join(ROOT, "images")):
        dst = os.path.join(DOCS, "images")
        if os.path.isdir(dst):
            shutil.rmtree(dst)
        shutil.copytree(os.path.join(ROOT, "images", ), dst)
    io.open(os.path.join(DOCS, ".nojekyll"), "w").close()
    print("pages: %d  search entries: %d" % (len(order), len(search)))


TPL = """<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{site_sub}">
<link rel="stylesheet" href="assets/site.css">
</head>
<body id="top">
<header class="topbar">
  <button id="navToggle" aria-label="目录">☰</button>
  <a class="brand" href="index.html"><b>{site_title}</b><span>{site_sub}</span></a>
  <div class="searchbox">
    <input id="q" type="search" placeholder="搜索：relay / 继电器 / 分压器 …" autocomplete="off" aria-label="全站搜索">
    <div id="results" hidden></div>
  </div>
  <button id="themeToggle" aria-label="切换主题">◐</button>
</header>
<div class="shell">
  <nav id="sidebar">{nav}</nav>
  <main>
    {meta}
    {toc}
    <article class="md">
{body}
    </article>
    {prev}
    <footer class="pagefoot">
      <span>内容依据 CAIE 0625 (2026–2028) 考纲整理；非官方教材。</span>
      <a href="#top">回到顶部</a>
    </footer>
  </main>
</div>
<script src="assets/site.js"></script>
</body>
</html>
"""

HOME_BODY = """<section class="hero">
  <h1>IGCSE Physics 0625 复习笔记</h1>
  <p class="lede">按 CAIE 2026–2028 考纲逐条核对，分 <b>Extended（Core+Supplement）</b> 与 <b>Core</b> 两个层级，中英双语，共 @@TOTAL@@ 份文档。全部内容取自仓库 Markdown，纯静态、可离线、可搜索。</p>
  <div class="hero-cards">
    <a class="card" href="t1-e-cn.html"><span class="k">Extended 考生</span><b>从 Topic 1 开始</b><em>Paper 2 + Paper 4 · 全考纲</em></a>
    <a class="card" href="t1-c-cn.html"><span class="k">Core 考生</span><b>从 Topic 1 开始</b><em>Paper 1 + Paper 3 · 仅 Core</em></a>
  </div>
</section>
<h2 id="how">怎么用这个网站</h2>
<ul>
  <li><b>先选层级</b>：<code>(E)</code> Extended 用全部内容；<code>(C)</code> Core 只看 Core 条目。两版同源，<code>(C)</code> 已剔除 Supplement 段落与 Paper 4 答题模板。</li>
  <li><b>再选语言</b>：<code>EN</code> 纯英文；<code>中</code> 为逐行对照的中英双语版。</li>
  <li><b>学习顺序版</b>：Topic 4 额外提供 <em>completely</em> 版，内容与标准版相同，只把顺序重排为更易读的次序。</li>
  <li><b>搜索</b>：顶部输入框支持中英文，按小节定位；结果直接跳到对应页并高亮位置。</li>
  <li><b>深链</b>：每个标题都可点 <code>#</code> 复制锚点，方便做错题本引用。</li>
</ul>
<h2 id="matrix">全部文档</h2>
@@MATRIX@@
<h2 id="notes">说明与边界</h2>
<ul>
  <li>本笔记为个人整理，<b>非 CAIE 官方教材</b>；考纲条目与层级一律以官方 syllabus 为准。</li>
  <li>公式全部用 Unicode 纯文本写法（如 <code>v = s/t</code>），不依赖 LaTeX 渲染。</li>
  <li>站点构建时间：@@TS@@（由 <code>tools/build_site.py</code> 从 Markdown 生成，勿手改 <code>docs/</code>）。</li>
</ul>
"""

if __name__ == "__main__":
    build()
