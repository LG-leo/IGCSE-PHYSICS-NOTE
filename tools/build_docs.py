#!/usr/bin/env python3
"""Stage the root note files into ``docs/`` for the MkDocs build.

The repository keeps its notes at the repository root (``IG(E)_TOPIC4_cn.md`` …) so that
GitHub renders them directly.  MkDocs needs a single ``docs_dir``; this script copies
each note into ``docs/{cn,en}/{ext,core}/topicN[-completely].md``, injects unique front
matter (``title`` + ``description``) and rewrites the ``nav:`` block of ``mkdocs.yml`` so
the sidebar can never drift from the files on disk.

Naming convention handled here (see README):

    IG(E)_TOPIC1_en.md                  -> docs/en/ext/topic1.md
    IG(C)_TOPIC4_core_cn.md             -> docs/cn/core/topic4.md
    IG(E)_TOPIC4_completely_en.md       -> docs/en/ext/topic4-completely.md
    IG(C)_TOPIC4_core_completely_cn.md  -> docs/cn/core/topic4-completely.md

Run from the repository root:

    python tools/build_docs.py
"""

from __future__ import annotations

import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
MKDOCS = ROOT / "mkdocs.yml"

SOURCE_RE = re.compile(
    r"^IG\((?P<tier>[EC])\)_TOPIC(?P<topic>\d)_(?P<core>core_)?(?P<completely>completely_)?(?P<lang>en|cn)\.md$"
)

TOPIC = {
    1: ("运动、力与能量", "Motion, Forces and Energy"),
    2: ("热学", "Thermal Physics"),
    3: ("波", "Waves"),
    4: ("电与磁", "Electricity and Magnetism"),
    5: ("原子物理", "Nuclear Physics"),
    6: ("空间物理", "Space Physics"),
}

MAX_DESCRIPTION = 160
MD_NOISE = re.compile(r"[*_`>#\[\]]")
HEADING_RE = re.compile(r"^(?P<hashes>#{1,6})\s+(?P<text>.*)$")


def clean(text: str) -> str:
    text = MD_NOISE.sub("", text)
    text = re.sub(r"<br\s*/?>", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def first_paragraph(lines: list[str], start: int) -> str:
    for line in lines[start:]:
        s = line.strip()
        if not s:
            continue
        if s.startswith(("#", "|", "-", ">", "---", "```")):
            continue
        out = clean(s)
        if out:
            return out[:MAX_DESCRIPTION]
    return ""


def parse(path: Path):
    """Return (title, description, body) with the leading H1 kept as the page title."""
    lines = path.read_text(encoding="utf-8").splitlines()
    title, body_start = None, 0
    for i, line in enumerate(lines):
        m = HEADING_RE.match(line)
        if m and len(m.group("hashes")) == 1:
            title = clean(m.group("text"))
            body_start = i
            break
    if title is None:
        title = path.stem
        body_start = 0
    return title, first_paragraph(lines, body_start + 1), "\n".join(lines[body_start:]).strip() + "\n"


IMG_MD = re.compile(r"(\!\[[^\]]*\]\()images/")
IMG_HTML = re.compile(r'(src=")images/')


def rewrite_images(body: str) -> str:
    """Notes live at the repo root and reference ``images/...``; staged pages sit three
    levels deep (``docs/{lang}/{group}/page.md``), so point at ``docs/assets/images``."""
    body = IMG_MD.sub(r"\1../../assets/images/", body)
    return IMG_HTML.sub(r'\1../../assets/images/', body)


def write_page(target: Path, title: str, description: str, body: str) -> None:
    fm = '---\ntitle: "%s"\ndescription: "%s"\n---\n\n' % (
        title.replace('"', "'"), description.replace('"', "'"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(fm + rewrite_images(body), encoding="utf-8")


def main() -> int:
    for sub in ("cn", "en"):
        if (DOCS / sub).exists():
            shutil.rmtree(DOCS / sub)

    staged = {}
    for source in sorted(ROOT.glob("IG(*)_TOPIC*.md")):
        m = SOURCE_RE.match(source.name)
        if not m:
            print("SKIP (unexpected name): %s" % source.name, file=sys.stderr)
            continue
        tier = m.group("tier").lower()
        group = "core" if m.group("core") else "ext"
        lang = m.group("lang")
        topic = int(m.group("topic"))
        suffix = "-completely" if m.group("completely") else ""
        rel = Path(lang) / group / ("topic%d%s.md" % (topic, suffix))
        title, description, body = parse(source)
        if not description:
            description = ("IGCSE Physics 0625 notes — " if lang == "en"
                           else "IGCSE 物理 0625 笔记 — ") + title
        write_page(DOCS / rel, title, description, body)
        staged[(lang, group, topic, bool(m.group("completely")))] = rel
        print("  staged %-36s -> docs/%s" % (source.name, rel.as_posix()))

    # ---- regenerate nav in mkdocs.yml so it can never drift from disk -------------
    def row(lang: str, group: str, topic: int, completely: bool) -> str:
        cn, en = TOPIC[topic]
        label = ("Topic %d · %s" % (topic, cn if lang == "cn" else en))
        if completely:
            label += "（学习顺序版）" if lang == "cn" else " (learning order)"
        return '          - "%s": %s' % (label, staged[(lang, group, topic, completely)].as_posix())

    groups_cn = {"ext": "Extended (E) — 全考纲 Core + Supplement", "core": "Core (C) — 仅 Core 层级"}
    groups_en = {"ext": "Extended (E) — full syllabus", "core": "Core (C) — Core only"}
    lines = ["nav:", "  - 首页 / Home: index.md"]
    for lang, groups in (("cn", groups_cn), ("en", groups_en)):
        lines.append("  - %s:" % ("中文笔记 (Chinese)" if lang == "cn" else "English Notes"))
        for group in ("ext", "core"):
            keys = sorted(k for k in staged if k[0] == lang and k[1] == group)
            if not keys:
                continue
            lines.append("      - %s:" % groups[group])
            for key in keys:
                lines.append(row(lang, group, key[2], key[3]))
    nav_block = "\n".join(lines) + "\n"

    text = MKDOCS.read_text(encoding="utf-8")
    if ">>> nav (auto-generated" not in text:
        raise SystemExit("ERROR: mkdocs.yml is missing the auto-generated nav markers")
    head, rest = text.split(">>> nav (auto-generated", 1)
    tail = rest.split("<<< nav", 1)[1]
    MKDOCS.write_text(head + ">>> nav (auto-generated by tools/build_docs.py)\n" + nav_block + "# <<< nav" + tail,
                      encoding="utf-8")

    src_images = ROOT / "images"
    if src_images.is_dir():
        dst_images = DOCS / "assets" / "images"
        if dst_images.exists():
            shutil.rmtree(dst_images)
        dst_images.parent.mkdir(parents=True, exist_ok=True)
        shutil.copytree(src_images, dst_images,
                        ignore=shutil.ignore_patterns(".DS_Store", "*.jpg"))
        print("  copied images/ -> docs/assets/images/")

    total = len(staged)
    expected = 28
    if total != expected:
        print("WARNING: staged %d pages, expected %d (check filenames)" % (total, expected), file=sys.stderr)
    print("Done: %d pages staged in docs/, nav rewritten in mkdocs.yml" % total)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
