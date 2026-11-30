#!/usr/bin/env python3
"""Build and self-verify a review EPUB3 edition from book/05_manuscript/."""

from __future__ import annotations

import hashlib
import html
import json
import os
import re
import sys
import uuid
import xml.etree.ElementTree as ET
import zipfile
from dataclasses import dataclass, field
from pathlib import Path

import mistune
from PIL import Image, ImageDraw, ImageFont
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import TextLexer, get_lexer_by_name
from pygments.util import ClassNotFound

from edition_manifest import generate_manifest

ORDERED_MANUSCRIPT_FILES = [
    "00_PROLOGUE.md",
    "CH01.md",
    "CH02.md",
    "CH03.md",
    "CH04.md",
    "CH05.md",
    "CH06.md",
    "CH07.md",
    "CH08.md",
    "CH09.md",
    "CH10.md",
    "CH11.md",
    "CH12.md",
    "CH13.md",
    "14_EPILOGUE.md",
    "APP01_KV260_LAB_GUIDE.md",
    "APP02_GLOSSARY_AND_REPO_MAP.md",
    "APP03_REFERENCES_AND_REPRO.md",
]

PART_LABELS = {
    "第一部": "Part I",
    "第二部": "Part II",
    "第三部": "Part III",
    "第四部": "Part IV",
    "第五部": "Part V",
}

LECTURE_RE = re.compile(
    r"牢记|请记住|你必须理解|你应该意识到|读到这里你应该|聪明的读者|不妨|你一定会震惊|"
    r"让我们一起|别忘了|读两遍|务必重视|不容忽视|千万别|我们必须明白|需要注意|应当认识"
)

BOOK_TITLE = "从膜电位到果蝇脑芯片"
BOOK_SUBTITLE = "跨学科脉冲神经网络与 FPGA 硬件实现工程指南"
BOOK_AUTHOR = "FPGA-FlyBrain Contributors (Research Edition)"
BOOK_LANG = "zh-CN"
EDITION_ID = "fpga-flybrain-zh-CN"
REVISION_ID = "S09-REV4"
BUILD_DATE = "2026-11-29"
BUILD_MODIFIED = "2026-11-29T17:30:00Z"

ET.register_namespace("", "http://www.w3.org/2000/svg")
ET.register_namespace("xhtml", "http://www.w3.org/1999/xhtml")
ET.register_namespace("epub", "http://www.idpf.org/2007/ops")


@dataclass
class SectionItem:
    title: str
    anchor_id: str


@dataclass
class ChapterDoc:
    source_name: str
    xhtml_name: str
    doc_id: str
    title: str
    part_title: str | None = None
    sections: list[SectionItem] = field(default_factory=list)
    has_svg: bool = False
    svg_count: int = 0
    xhtml_bytes: bytes = b""


def compute_manuscript_manifest(book_dir: Path) -> tuple[dict, str]:
    """Compute canonical edition-content-manifest/v1 SHA-256 via edition_manifest."""
    ordered_rel = [f"05_manuscript/{name}" for name in ORDERED_MANUSCRIPT_FILES]
    return generate_manifest(book_dir, ordered_rel)


def find_cjk_font(size: int, weight: str = "bold") -> ImageFont.FreeTypeFont:
    """Locate Simplified Chinese TrueType/OpenType font without guessing TTC index."""
    if weight == "bold":
        candidates = [
            "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc",
            "/usr/share/fonts/opentype/noto/NotoSansCJK-Medium.ttc",
            "/usr/share/fonts/opentype/noto/NotoSerifCJK-Medium.ttc",
        ]
    elif weight == "serif":
        candidates = [
            "/usr/share/fonts/opentype/noto/NotoSerifCJK-Medium.ttc",
            "/usr/share/fonts/opentype/noto/NotoSerifCJK-Light.ttc",
            "/usr/share/fonts/opentype/noto/NotoSansCJK-Medium.ttc",
        ]
    else:
        candidates = [
            "/usr/share/fonts/opentype/noto/NotoSansCJK-Medium.ttc",
            "/usr/share/fonts/opentype/noto/NotoSerifCJK-Medium.ttc",
        ]

    for path in candidates:
        if not Path(path).exists():
            continue
        for idx in range(8):
            try:
                font = ImageFont.truetype(path, size, index=idx)
                family, _style = font.getname()
                if "SC" in family:
                    return font
            except OSError:
                break

    fallback = "/usr/share/fonts/truetype/droid/DroidSansFallbackFull.ttf"
    if Path(fallback).exists():
        return ImageFont.truetype(fallback, size)
    raise RuntimeError("No readable Simplified Chinese font found on system")


def draw_wrapped_text(
    draw: ImageDraw.ImageDraw,
    text: str,
    font: ImageFont.FreeTypeFont,
    max_width: int,
    start_x: int,
    start_y: int,
    fill: str,
    line_spacing: int = 18,
) -> int:
    """Wrap CJK/Latin mixed text to fit max_width and return bottom y coordinate."""
    lines: list[str] = []
    cur = ""
    for ch in text:
        candidate = cur + ch
        bbox = draw.textbbox((0, 0), candidate, font=font)
        if bbox[2] - bbox[0] <= max_width or not cur:
            cur = candidate
        else:
            lines.append(cur)
            cur = ch
    if cur:
        lines.append(cur)

    y = start_y
    for line in lines:
        draw.text((start_x, y), line, font=font, fill=fill)
        bbox = draw.textbbox((start_x, y), line, font=font)
        y = bbox[3] + line_spacing
    return y


def generate_cover_png(output_path: Path) -> bytes:
    """Render minimalist engineering cover image illustrating connectome-to-FPGA bridge."""
    width, height = 1200, 1800
    img = Image.new("RGB", (width, height), "#0f172a")
    draw = ImageDraw.Draw(img)

    # Subtle architectural background grid
    for x in range(60, width, 60):
        draw.line([(x, 0), (x, height)], fill="#162238", width=1)
    for y in range(60, height, 60):
        draw.line([(0, y), (width, y)], fill="#162238", width=1)

    # Top accent bar
    draw.rectangle([100, 110, 260, 120], fill="#f59e0b")
    draw.rectangle([276, 110, 440, 120], fill="#38bdf8")

    # Fonts
    tag_font = find_cjk_font(34, weight="medium")
    title_font = find_cjk_font(98, weight="bold")
    subtitle_font = find_cjk_font(44, weight="serif")
    meta_font = find_cjk_font(28, weight="medium")

    draw.text(
        (100, 150),
        "FPGA-FlyBrain · 跨学科工程专著审稿版",
        font=tag_font,
        fill="#94a3b8",
    )

    y_after_title = draw_wrapped_text(
        draw,
        BOOK_TITLE,
        title_font,
        max_width=980,
        start_x=100,
        start_y=245,
        fill="#f8fafc",
        line_spacing=26,
    )

    draw_wrapped_text(
        draw,
        BOOK_SUBTITLE,
        subtitle_font,
        max_width=980,
        start_x=100,
        start_y=y_after_title + 30,
        fill="#cbd5e1",
        line_spacing=18,
    )

    # Central geometric artwork: biological graph (left) -> translation bridge -> FPGA array (right)
    band_top = 800
    band_bottom = 1400
    draw.rounded_rectangle(
        [90, band_top, 1110, band_bottom],
        radius=24,
        fill="#111c33",
        outline="#263b5e",
        width=3,
    )

    # Left: simplified directed connectome nodes
    bio_nodes = [
        (230, 960),
        (360, 900),
        (270, 1100),
        (400, 1060),
        (240, 1250),
        (370, 1230),
    ]
    bio_edges = [(0, 1), (0, 2), (1, 3), (2, 3), (2, 4), (3, 5), (4, 5), (1, 5)]
    for i, j in bio_edges:
        draw.line([bio_nodes[i], bio_nodes[j]], fill="#38bdf8", width=4)
    for idx, (nx, ny) in enumerate(bio_nodes):
        r = 18 if idx in (0, 3) else 14
        fill_c = "#f59e0b" if idx in (0, 3) else "#38bdf8"
        draw.ellipse([nx - r, ny - r, nx + r, ny + r], fill=fill_c, outline="#e2e8f0", width=2)

    # Center bridge arrows & clock waveform
    for by in (980, 1100, 1220):
        draw.line([(455, by), (665, by)], fill="#64748b", width=3)
        draw.polygon([(665, by - 8), (685, by), (665, by + 8)], fill="#f59e0b")

    # Right: FPGA logic array + BRAM grid
    grid_x0, grid_y0 = 735, 890
    cell_w, cell_h, gap = 72, 72, 18
    for r in range(4):
        for c in range(3):
            x0 = grid_x0 + c * (cell_w + gap)
            y0 = grid_y0 + r * (cell_h + gap)
            active = (r, c) in {(0, 0), (1, 1), (2, 0), (2, 2), (3, 1)}
            bg = "#1d3b5c" if active else "#16263f"
            edge = "#38bdf8" if active else "#334155"
            draw.rounded_rectangle([x0, y0, x0 + cell_w, y0 + cell_h], radius=8, fill=bg, outline=edge, width=3)
            if active:
                draw.ellipse([x0 + 26, y0 + 26, x0 + 46, y0 + 46], fill="#f59e0b")

    # Waveform line inside band bottom
    wave_y_hi, wave_y_lo = 1320, 1360
    pts = []
    x_cur = 150
    for step in range(18):
        y_top = wave_y_hi if step % 2 == 0 else wave_y_lo
        y_next = wave_y_lo if step % 2 == 0 else wave_y_hi
        pts.append((x_cur, y_top))
        pts.append((x_cur + 50, y_top))
        pts.append((x_cur + 50, y_next))
        x_cur += 50
    draw.line(pts, fill="#22c55e", width=3)

    # Footer metadata on cover (strictly zero banned/lecturing phrasing)
    draw.line([(100, 1530), (1100, 1530)], fill="#334155", width=2)
    draw.text(
        (100, 1570),
        f"审稿母稿版 · {EDITION_ID} · {REVISION_ID} · {BUILD_DATE}",
        font=meta_font,
        fill="#94a3b8",
    )
    draw.text(
        (100, 1620),
        "从神经生物模型到可综合 RTL、KV260 SoC 与连接组硬件架构",
        font=meta_font,
        fill="#64748b",
    )

    from io import BytesIO

    buf = BytesIO()
    img.save(buf, format="PNG", optimize=True)
    raw = buf.getvalue()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(raw)
    return raw


def _extract_braced_arg(text: str, pos: int) -> tuple[str, int]:
    """Extract {...} argument starting at pos (pointing to '{')."""
    if pos >= len(text) or text[pos] != "{":
        raise ValueError(f"Expected '{{' at index {pos} in {text!r}")
    depth = 0
    start = pos + 1
    i = pos
    while i < len(text):
        ch = text[i]
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                return text[start:i], i + 1
        i += 1
    raise ValueError(f"Unbalanced braces in math expression: {text!r}")


def _convert_math_inner(expr: str) -> str:
    """Convert raw LaTeX math (after XML escaping <, >, &) into clean semantic HTML."""
    text_tokens: dict[str, str] = {}

    # 1. Extract \text{...} first so underscores inside words stay literal
    out = []
    i = 0
    while i < len(expr):
        if expr.startswith(r"\text{", i):
            inner, next_i = _extract_braced_arg(expr, i + 5)
            tok = f"MTEXT{len(text_tokens):04d}MTEXT"
            cleaned = inner.replace(r"\_", "_")
            lead = "&#160;" if cleaned.startswith((" ", "\u00a0")) else ""
            trail = "&#160;" if cleaned.endswith((" ", "\u00a0")) else ""
            core = cleaned.strip()
            text_tokens[tok] = f'{lead}<span class="math-text">{core}</span>{trail}'
            out.append(tok)
            i = next_i
        else:
            out.append(expr[i])
            i += 1
    s = "".join(out)

    # 2. Replace common LaTeX macros and delimiters
    replacements = [
        (r"\tau", "τ"),
        (r"\alpha", "α"),
        (r"\Delta", "Δ"),
        (r"\times", "×"),
        (r"\cdot", "·"),
        (r"\approx", "≈"),
        (r"\ll", "≪"),
        (r"\gg", "≫"),
        (r"\le", "≤"),
        (r"\ge", "≥"),
        (r"\in", "∈"),
        (r"\%", "%"),
        (r"\_", "_"),
        (r"\big(", "("),
        (r"\big)", ")"),
        (r"\left(", "("),
        (r"\right)", ")"),
        (r"\left[", "["),
        (r"\right]", "]"),
        (r"\ ", "&#160;"),
    ]
    for old, new in replacements:
        s = s.replace(old, new)

    # 3. Parse \frac{num}{den} recursively (before sub/sup parsing so inner scripts convert too)
    frac_tokens: dict[str, str] = {}
    out = []
    i = 0
    while i < len(s):
        if s.startswith(r"\frac", i):
            j = i + 5
            while j < len(s) and s[j].isspace():
                j += 1
            num, j = _extract_braced_arg(s, j)
            while j < len(s) and s[j].isspace():
                j += 1
            den, j = _extract_braced_arg(s, j)
            num_html = _convert_math_inner(num)
            den_html = _convert_math_inner(den)
            tok = f"MFRAC{len(frac_tokens):04d}MFRAC"
            frac_tokens[tok] = (
                '<span class="math-frac">'
                f'<span class="math-num">{num_html}</span>'
                '<span class="math-slash" aria-hidden="true">/</span>'
                f'<span class="math-den">{den_html}</span>'
                "</span>"
            )
            out.append(tok)
            i = j
        else:
            out.append(s[i])
            i += 1
    s = "".join(out)

    # 4. Parse _{...}, ^{...}, _x, ^x recursively
    script_out = []
    i = 0
    while i < len(s):
        ch = s[i]
        if ch in ("_", "^") and i + 1 < len(s):
            tag = "sub" if ch == "_" else "sup"
            nxt = s[i + 1]
            if nxt == "{":
                inner, next_i = _extract_braced_arg(s, i + 1)
                inner_html = _convert_math_inner(inner)
                script_out.append(f"<{tag}>{inner_html}</{tag}>")
                i = next_i
            else:
                script_out.append(f"<{tag}>{nxt}</{tag}>")
                i += 2
        else:
            script_out.append(ch)
            i += 1
    s = "".join(script_out)

    # Restore \frac and \text tokens
    for tok, val in frac_tokens.items():
        s = s.replace(tok, val)
    for tok, val in text_tokens.items():
        s = s.replace(tok, val)
    return s.strip()


def latex_to_html(expr: str, block: bool = False) -> str:
    """Safely XML-escape raw expression first, then convert LaTeX constructs into HTML."""
    escaped = html.escape(expr.strip(), quote=False)
    rendered = _convert_math_inner(escaped)
    if block:
        return f'<div class="math-block">{rendered}</div>'
    return f'<span class="math-inline">{rendered}</span>'


def highlight_code_block(code: str, lang: str) -> str:
    """Syntax-highlight fenced code blocks with clean XHTML token spans."""
    norm_lang = lang.strip().lower() or "text"
    try:
        lexer = get_lexer_by_name(norm_lang)
    except ClassNotFound:
        lexer = TextLexer()
    formatter = HtmlFormatter(nowrap=True, classprefix="tok-")
    highlighted = highlight(code.rstrip("\n"), lexer, formatter).rstrip("\n")
    return f'<pre class="code-block"><code class="language-{html.escape(norm_lang)}">{highlighted}</code></pre>'


def render_svg_figure(svg_raw: str) -> str:
    """Validate inline SVG as strict XML and wrap inside semantic figure."""
    root = ET.fromstring(svg_raw.strip())
    aria_label = root.attrib.get("aria-label", "").strip()
    root.attrib.pop("style", None)
    root.attrib.pop("xmlns", None)
    svg_clean = ET.tostring(root, encoding="unicode")
    caption_html = (
        f"<figcaption>{html.escape(aria_label)}</figcaption>" if aria_label else ""
    )
    return f'<figure class="diagram">{svg_clean}{caption_html}</figure>'


def sanitize_xhtml_fragment(fragment: str) -> str:
    """Normalize Markdown HTML output to strict XHTML5."""
    # Ensure self-closing void tags (<br>, <hr>, <img ...>)
    fragment = re.sub(r"<br\s*/?>", "<br/>", fragment)
    fragment = re.sub(r"<hr\s*/?>", "<hr/>", fragment)
    fragment = re.sub(r"<img([^>]*?)(?<!/)>", r"<img\1/>", fragment)

    # Convert HTML named entities that confuse strict XML parsers
    fragment = fragment.replace("&nbsp;", "&#160;")

    # Rewrite relative links to .md files if any exist
    fragment = re.sub(r'href="([A-Za-z0-9_]+)\.md(#[^"]*)?"', r'href="\1.xhtml\2"', fragment)

    # Wrap tables in scrollable container for narrow e-readers
    fragment = re.sub(
        r"(<table>[\s\S]*?</table>)",
        r'<div class="table-wrap">\1</div>',
        fragment,
    )
    return fragment


def build_chapter_doc(path: Path, stem_idx: int) -> ChapterDoc:
    """Convert one Markdown manuscript chapter into strict XHTML5 bytes."""
    raw = path.read_text(encoding="utf-8")
    lines = raw.splitlines()

    part_title: str | None = None
    chapter_title: str | None = None
    filtered_lines: list[str] = []
    sec_counter = 0
    sections: list[SectionItem] = []

    in_fence = False
    for line in lines:
        stripped = line.strip()
        if stripped.startswith("```"):
            in_fence = not in_fence
            filtered_lines.append(line)
            continue

        if not in_fence and stripped.startswith("# "):
            heading_txt = stripped[2:].strip()
            part_match = re.match(r"^(第[一二三四五]部)[：:]\s*(.+)$", heading_txt)
            if part_match:
                part_title = f"{part_match.group(1)}｜{part_match.group(2)}"
                continue
            if chapter_title is None:
                chapter_title = heading_txt
                continue

        if not in_fence and stripped.startswith("## "):
            sec_title = stripped[3:].strip()
            sec_counter += 1
            sec_id = f"sec-{sec_counter}"
            # Preserve inline code inside section titles cleanly for display, plain text for nav
            plain_title = re.sub(r"`([^`]+)`", r"\1", sec_title)
            sections.append(SectionItem(title=plain_title, anchor_id=sec_id))
            filtered_lines.append(line)
            continue

        filtered_lines.append(line)

    if chapter_title is None:
        chapter_title = path.stem

    body_md = "\n".join(filtered_lines)

    # Protect blocks in strict precedence before Mistune:
    # 1) fenced code, 2) inline SVG, 3) double-backtick code, 4) single-backtick code,
    # 5) display math $$...$$, 6) inline math $...$
    placeholders: dict[str, str] = {}

    def put_ph(kind: str, rendered_html: str) -> str:
        tok = f"XZX{kind}{len(placeholders):05d}XZX"
        placeholders[tok] = rendered_html
        return tok

    # 1) Fenced code blocks
    body_md = re.sub(
        r"```([a-zA-Z0-9_+-]*)\n([\s\S]*?)```",
        lambda m: "\n\n" + put_ph("CODEBLOCK", highlight_code_block(m.group(2), m.group(1))) + "\n\n",
        body_md,
    )

    # 2) Inline SVGs
    svg_count = 0

    def repl_svg(match: re.Match[str]) -> str:
        nonlocal svg_count
        svg_count += 1
        return "\n\n" + put_ph("SVGBLOCK", render_svg_figure(match.group(0))) + "\n\n"

    body_md = re.sub(r"<svg[\s\S]*?</svg>", repl_svg, body_md)

    # 3) Double-backtick inline code spans (e.g., CH05 `` `timescale 1ns/1ps ``)
    body_md = re.sub(
        r"``\s*(.+?)\s*``",
        lambda m: put_ph("INLINECODE", f"<code>{html.escape(m.group(1), quote=False)}</code>"),
        body_md,
    )

    # 4) Single-backtick inline code spans (protects $fatal, $dumpfile, etc.)
    body_md = re.sub(
        r"`([^`\n]+)`",
        lambda m: put_ph("INLINECODE", f"<code>{html.escape(m.group(1), quote=False)}</code>"),
        body_md,
    )

    # 5) Block math $$...$$
    body_md = re.sub(
        r"\$\$([\s\S]*?)\$\$",
        lambda m: "\n\n" + put_ph("MATHBLOCK", latex_to_html(m.group(1), block=True)) + "\n\n",
        body_md,
    )

    # 6) Inline math $...$
    body_md = re.sub(
        r"(?<!\$)\$(?!\$)([^$\n]+?)\$(?!\$)",
        lambda m: put_ph("MATHINLINE", latex_to_html(m.group(1), block=False)),
        body_md,
    )

    # 7) Pre-convert **bold** and *italic* per line so CommonMark CJK punctuation flanking never leaks asterisks
    fixed_emphasis_lines = []
    for ln in body_md.splitlines():
        if re.match(r"^\s*[-*_]{3,}\s*$", ln):
            fixed_emphasis_lines.append(ln)
            continue
        ln = re.sub(r"\*\*([^\n]+?)\*\*", lambda m: f"<strong>{m.group(1)}</strong>", ln)
        ln = re.sub(r"(?<!\*)\*([^*\n]+?)\*(?!\*)", lambda m: f"<em>{m.group(1)}</em>", ln)
        fixed_emphasis_lines.append(ln)
    body_md = "\n".join(fixed_emphasis_lines)

    md_parser = mistune.create_markdown(escape=False, plugins=["table", "strikethrough"])
    rendered_html = md_parser(body_md)

    # Attach sequential IDs to <h2> elements generated by Mistune
    h2_idx = 0

    def add_h2_id(match: re.Match[str]) -> str:
        nonlocal h2_idx
        h2_idx += 1
        return f'<h2 id="sec-{h2_idx}">{match.group(1)}</h2>'

    rendered_html = re.sub(r"<h2>([\s\S]*?)</h2>", add_h2_id, rendered_html)
    assert h2_idx == len(sections), (
        f"Heading count mismatch in {path.name}: {h2_idx} != {len(sections)}"
    )

    # Restore placeholders carefully: unwrap <p> around block tokens first
    for tok, val in placeholders.items():
        if "CODEBLOCK" in tok or "SVGBLOCK" in tok or "MATHBLOCK" in tok:
            rendered_html = re.sub(rf"<p>\s*{re.escape(tok)}\s*</p>", val, rendered_html)
        rendered_html = rendered_html.replace(tok, val)

    rendered_html = sanitize_xhtml_fragment(rendered_html)

    part_banner_html = ""
    if part_title:
        part_num_label, part_sub = part_title.split("｜", 1)
        part_banner_html = (
            '<div class="part-banner" id="part-banner">'
            f'<p class="part-label">{html.escape(part_num_label)}</p>'
            f'<p class="part-title">{html.escape(part_sub)}</p>'
            "</div>\n"
        )

    xhtml_name = f"xhtml/{stem_idx:02d}_{path.stem}.xhtml"
    clean_title = re.sub(r"`([^`]+)`", r"\1", chapter_title)

    full_xhtml = f"""<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" xml:lang="{BOOK_LANG}" lang="{BOOK_LANG}">
<head>
  <meta charset="UTF-8"/>
  <title>{html.escape(clean_title)}</title>
  <link rel="stylesheet" type="text/css" href="../styles/book.css"/>
</head>
<body>
  <section class="chapter" epub:type="chapter" id="ch-root">
    {part_banner_html}<h1 class="chapter-title" id="ch-title">{html.escape(clean_title)}</h1>
    {rendered_html}
  </section>
</body>
</html>
"""
    # Validate strict XML well-formedness immediately
    ET.fromstring(full_xhtml)

    return ChapterDoc(
        source_name=path.name,
        xhtml_name=xhtml_name,
        doc_id=f"doc-{stem_idx:02d}-{path.stem.lower().replace('_', '-')}",
        title=clean_title,
        part_title=part_title,
        sections=sections,
        has_svg=svg_count > 0,
        svg_count=svg_count,
        xhtml_bytes=full_xhtml.encode("utf-8"),
    )


def build_cover_xhtml(cover_filename: str = "cover.png") -> bytes:
    content = f"""<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" xml:lang="{BOOK_LANG}" lang="{BOOK_LANG}">
<head>
  <meta charset="UTF-8"/>
  <title>封面｜{BOOK_TITLE}</title>
  <link rel="stylesheet" type="text/css" href="../styles/book.css"/>
</head>
<body class="cover-body">
  <section class="cover-page" epub:type="cover" id="cover-root">
    <img src="../images/{cover_filename}" alt="{BOOK_TITLE}封面" class="cover-img"/>
  </section>
</body>
</html>
"""
    ET.fromstring(content)
    return content.encode("utf-8")


def build_titlepage_xhtml(manuscript_sha256: str) -> bytes:
    content = f"""<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" xml:lang="{BOOK_LANG}" lang="{BOOK_LANG}">
<head>
  <meta charset="UTF-8"/>
  <title>版权与审稿版本信息｜{BOOK_TITLE}</title>
  <link rel="stylesheet" type="text/css" href="../styles/book.css"/>
</head>
<body>
  <section class="titlepage" epub:type="titlepage" id="titlepage-root">
    <p class="tp-kicker">审稿母稿电子书 · RESEARCH DRAFT</p>
    <h1 class="tp-title">{BOOK_TITLE}</h1>
    <p class="tp-subtitle">{BOOK_SUBTITLE}</p>
    <div class="tp-rule"></div>
    <dl class="tp-meta">
      <dt>版本标识（EDITION_ID）</dt>
      <dd><code>{EDITION_ID}</code>（<code>{REVISION_ID}</code>）</dd>
      <dt>文稿冻结根哈希（MANUSCRIPT_SHA256）</dt>
      <dd><code class="hash-code">{manuscript_sha256}</code></dd>
      <dt>生成日期与状态</dt>
      <dd>{BUILD_DATE} ｜ 研究审稿版（未运行 <code>epubcheck</code> 与真机视觉校样）</dd>
      <dt>开源来源说明</dt>
      <dd>依托 MIT 开源教学工程项目 <code>FPGA-FlyBrain</code>（Copyright (c) 2026 FPGA-FlyBrain contributors）重组与撰稿；书中保留教学演示、仿真基线与实体 KV260 待测边界的如实区分。</dd>
    </dl>
  </section>
</body>
</html>
"""
    ET.fromstring(content)
    return content.encode("utf-8")


def build_css() -> bytes:
    pygments_css = HtmlFormatter(classprefix="tok-").get_style_defs(".code-block")
    custom_css = f"""@charset "UTF-8";

:root {{
  color-scheme: light dark;
}}

body {{
  font-family: "Noto Serif CJK SC", "Source Han Serif SC", "Songti SC", "SimSun", Georgia, serif;
  line-height: 1.75;
  margin: 0;
  padding: 0.8em 1em;
  color: #1e293b;
  background-color: #ffffff;
  text-align: justify;
  word-break: break-word;
}}

.cover-body {{
  margin: 0;
  padding: 0;
  text-align: center;
  background-color: #0f172a;
}}

.cover-page {{
  margin: 0;
  padding: 0;
  text-align: center;
}}

.cover-img {{
  max-width: 100%;
  max-height: 98vh;
  height: auto;
  display: block;
  margin: 0 auto;
}}

.titlepage {{
  margin: 2em auto;
  max-width: 38em;
  text-align: left;
}}

.tp-kicker {{
  font-family: "Noto Sans CJK SC", "Source Han Sans SC", sans-serif;
  font-size: 0.85em;
  letter-spacing: 0.08em;
  color: #b45309;
  font-weight: bold;
  margin-bottom: 0.4em;
}}

.tp-title {{
  font-family: "Noto Sans CJK SC", "Source Han Sans SC", sans-serif;
  font-size: 2.0em;
  line-height: 1.25;
  color: #0f172a;
  margin: 0.2em 0 0.35em 0;
  text-align: left;
}}

.tp-subtitle {{
  font-family: "Noto Sans CJK SC", "Source Han Sans SC", sans-serif;
  font-size: 1.1em;
  color: #475569;
  margin: 0 0 1.4em 0;
  text-align: left;
}}

.tp-rule {{
  height: 3px;
  width: 4.5em;
  background-color: #0284c7;
  margin-bottom: 1.5em;
}}

.tp-meta {{
  font-size: 0.92em;
  line-height: 1.65;
  color: #334155;
}}

.tp-meta dt {{
  font-family: "Noto Sans CJK SC", "Source Han Sans SC", sans-serif;
  font-weight: bold;
  color: #0f172a;
  margin-top: 0.9em;
}}

.tp-meta dd {{
  margin: 0.2em 0 0 0;
}}

.hash-code {{
  word-break: break-all;
  font-size: 0.84em;
}}

.part-banner {{
  margin: 0.5em 0 1.5em 0;
  padding: 0.8em 1em;
  border-left: 4px solid #0284c7;
  background-color: #f1f5f9;
}}

.part-label {{
  font-family: "Noto Sans CJK SC", "Source Han Sans SC", sans-serif;
  font-size: 0.85em;
  font-weight: bold;
  color: #0369a1;
  margin: 0 0 0.2em 0;
}}

.part-title {{
  font-family: "Noto Sans CJK SC", "Source Han Sans SC", sans-serif;
  font-size: 1.1em;
  font-weight: bold;
  color: #0f172a;
  margin: 0;
}}

h1, h2, h3, h4 {{
  font-family: "Noto Sans CJK SC", "Source Han Sans SC", "PingFang SC", "Microsoft YaHei", sans-serif;
  text-align: left;
  line-height: 1.35;
  color: #0f172a;
  page-break-after: avoid;
  break-after: avoid;
}}

h1.chapter-title {{
  font-size: 1.55em;
  border-bottom: 2px solid #cbd5e1;
  padding-bottom: 0.35em;
  margin: 0.4em 0 1.1em 0;
}}

h2 {{
  font-size: 1.22em;
  margin: 1.6em 0 0.65em 0;
  border-left: 3px solid #f59e0b;
  padding-left: 0.55em;
}}

h3 {{
  font-size: 1.06em;
  margin: 1.2em 0 0.5em 0;
}}

p {{
  margin: 0.7em 0;
}}

ul, ol {{
  margin: 0.6em 0 0.8em 0;
  padding-left: 1.6em;
}}

li {{
  margin: 0.35em 0;
}}

blockquote {{
  margin: 1em 0;
  padding: 0.65em 1em;
  border-left: 4px solid #94a3b8;
  background-color: #f8fafc;
  color: #334155;
  font-size: 0.95em;
}}

code {{
  font-family: "JetBrains Mono", "DejaVu Sans Mono", "Noto Sans Mono", monospace;
  font-size: 0.87em;
  background-color: #f1f5f9;
  color: #0f172a;
  padding: 0.1em 0.32em;
  border-radius: 3px;
}}

pre.code-block {{
  font-family: "JetBrains Mono", "DejaVu Sans Mono", "Noto Sans Mono", monospace;
  font-size: 0.82em;
  line-height: 1.5;
  background-color: #f8fafc;
  border: 1px solid #cbd5e1;
  border-radius: 6px;
  padding: 0.8em 1em;
  overflow-x: auto;
  white-space: pre;
  text-align: left;
  page-break-inside: avoid;
  break-inside: avoid;
}}

pre.code-block code {{
  background-color: transparent;
  padding: 0;
  font-size: 1em;
}}

.table-wrap {{
  width: 100%;
  overflow-x: auto;
  margin: 1em 0;
}}

table {{
  width: 100%;
  border-collapse: collapse;
  font-family: "Noto Sans CJK SC", "Source Han Sans SC", sans-serif;
  font-size: 0.88em;
  line-height: 1.5;
  text-align: left;
}}

th, td {{
  border: 1px solid #cbd5e1;
  padding: 0.45em 0.6em;
  vertical-align: top;
}}

thead th {{
  background-color: #f1f5f9;
  color: #0f172a;
  font-weight: bold;
}}

tbody tr:nth-child(even) {{
  background-color: #fafafa;
}}

figure.diagram {{
  margin: 1.2em 0;
  padding: 0.6em;
  border: 1px solid #e2e8f0;
  border-radius: 6px;
  background-color: #ffffff;
  text-align: center;
  page-break-inside: avoid;
  break-inside: avoid;
}}

figure.diagram svg {{
  width: 100%;
  height: auto;
  display: block;
  margin: 0 auto;
}}

figure.diagram figcaption {{
  font-family: "Noto Sans CJK SC", "Source Han Sans SC", sans-serif;
  font-size: 0.84em;
  color: #475569;
  margin-top: 0.55em;
  text-align: center;
}}

.math-inline {{
  font-family: "STIX Two Math", "Cambria Math", "Noto Serif CJK SC", Georgia, serif;
  padding: 0 0.12em;
}}

.math-block {{
  font-family: "STIX Two Math", "Cambria Math", "Noto Serif CJK SC", Georgia, serif;
  margin: 1em 0;
  padding: 0.7em 1em;
  background-color: #f8fafc;
  border-left: 3px solid #64748b;
  text-align: center;
  font-size: 1.04em;
  overflow-x: auto;
}}

.math-text {{
  font-family: "Noto Sans CJK SC", "Source Han Sans SC", sans-serif;
  font-style: normal;
}}

.math-frac {{
  display: inline-flex;
  flex-direction: column;
  align-items: center;
  vertical-align: middle;
  margin: 0 0.22em;
  font-size: 0.92em;
  line-height: 1.15;
}}

.math-frac .math-num {{
  border-bottom: 1px solid currentColor;
  padding: 0 0.25em 0.12em 0.25em;
}}

.math-frac .math-slash {{
  display: none;
}}

.math-frac .math-den {{
  padding: 0.12em 0.25em 0 0.25em;
}}

nav#toc ol {{
  list-style-type: none;
  padding-left: 1.1em;
}}

nav#toc > ol {{
  padding-left: 0;
}}

nav#toc a {{
  text-decoration: none;
  color: #0369a1;
}}

@media (prefers-color-scheme: dark) {{
  body {{
    color: #e2e8f0;
    background-color: #0f172a;
  }}
  h1, h2, h3, h4, .tp-title, .part-title, .tp-meta dt {{
    color: #f8fafc;
  }}
  .tp-subtitle, .tp-meta, blockquote {{
    color: #cbd5e1;
  }}
  .part-banner, thead th, code {{
    background-color: #1e293b;
    color: #e2e8f0;
  }}
  .part-label, nav#toc a {{
    color: #38bdf8;
  }}
  blockquote, pre.code-block, .math-block {{
    background-color: #1e293b;
    border-color: #334155;
    color: #e2e8f0;
  }}
  th, td {{
    border-color: #334155;
  }}
  tbody tr:nth-child(even) {{
    background-color: #162032;
  }}
  figure.diagram {{
    background-color: #f8fafc;
    border-color: #475569;
  }}
  figure.diagram figcaption {{
    color: #334155;
  }}
}}

{pygments_css}
"""
    return custom_css.encode("utf-8")


def build_nav_xhtml(chapters: list[ChapterDoc]) -> bytes:
    """Build EPUB3 navigation document with nested Part -> Chapter -> Section TOC."""
    toc_lines: list[str] = [
        '      <li><a href="xhtml/cover.xhtml">封面</a></li>',
        '      <li><a href="xhtml/titlepage.xhtml">版权与审稿版本信息</a></li>',
    ]

    in_part = False
    for ch in chapters:
        if ch.part_title:
            if in_part:
                toc_lines.append("        </ol>\n      </li>")
            toc_lines.append(
                f'      <li><a href="{ch.xhtml_name}#part-banner">{html.escape(ch.part_title)}</a>\n        <ol>'
            )
            in_part = True

        indent = "          " if in_part else "      "
        if ch.sections:
            sec_items = "\n".join(
                f'{indent}    <li><a href="{ch.xhtml_name}#{s.anchor_id}">{html.escape(s.title)}</a></li>'
                for s in ch.sections
            )
            entry = (
                f'{indent}<li><a href="{ch.xhtml_name}">{html.escape(ch.title)}</a>\n'
                f"{indent}  <ol>\n{sec_items}\n{indent}  </ol>\n{indent}</li>"
            )
        else:
            entry = f'{indent}<li><a href="{ch.xhtml_name}">{html.escape(ch.title)}</a></li>'

        # Close part wrapper cleanly after final chapter of Part V (before Epilogue)
        if ch.source_name == "14_EPILOGUE.md" and in_part:
            toc_lines.append("        </ol>\n      </li>")
            in_part = False
            entry = f'      <li><a href="{ch.xhtml_name}">{html.escape(ch.title)}</a></li>'
            if ch.sections:
                sec_items = "\n".join(
                    f'          <li><a href="{ch.xhtml_name}#{s.anchor_id}">{html.escape(s.title)}</a></li>'
                    for s in ch.sections
                )
                entry = (
                    f'      <li><a href="{ch.xhtml_name}">{html.escape(ch.title)}</a>\n'
                    f"        <ol>\n{sec_items}\n        </ol>\n      </li>"
                )
        toc_lines.append(entry)

    if in_part:
        toc_lines.append("        </ol>\n      </li>")

    toc_body = "\n".join(toc_lines)
    prologue_href = chapters[0].xhtml_name
    content = f"""<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" xml:lang="{BOOK_LANG}" lang="{BOOK_LANG}">
<head>
  <meta charset="UTF-8"/>
  <title>目录｜{BOOK_TITLE}</title>
  <link rel="stylesheet" type="text/css" href="styles/book.css"/>
</head>
<body>
  <nav epub:type="toc" id="toc">
    <h1>目录</h1>
    <ol>
{toc_body}
    </ol>
  </nav>
  <nav epub:type="landmarks" id="landmarks" hidden="hidden">
    <h2>导览地标</h2>
    <ol>
      <li><a epub:type="cover" href="xhtml/cover.xhtml">封面</a></li>
      <li><a epub:type="titlepage" href="xhtml/titlepage.xhtml">版权页</a></li>
      <li><a epub:type="toc" href="nav.xhtml#toc">目录</a></li>
      <li><a epub:type="bodymatter" href="{prologue_href}">正文开始</a></li>
    </ol>
  </nav>
</body>
</html>
"""
    ET.fromstring(content)
    return content.encode("utf-8")


def build_toc_ncx(chapters: list[ChapterDoc], book_uid: str) -> bytes:
    """Build EPUB2 compatibility NCX tree."""
    play_order = 0

    def next_order() -> int:
        nonlocal play_order
        play_order += 1
        return play_order

    nav_points: list[str] = []
    for label, href in [
        ("封面", "xhtml/cover.xhtml"),
        ("版权与审稿版本信息", "xhtml/titlepage.xhtml"),
    ]:
        po = next_order()
        nav_points.append(
            f'    <navPoint id="np-{po}" playOrder="{po}">'
            f"<navLabel><text>{html.escape(label)}</text></navLabel>"
            f'<content src="{href}"/></navPoint>'
        )

    for ch in chapters:
        po = next_order()
        children = []
        for s in ch.sections:
            cpo = next_order()
            children.append(
                f'      <navPoint id="np-{cpo}" playOrder="{cpo}">'
                f"<navLabel><text>{html.escape(s.title)}</text></navLabel>"
                f'<content src="{ch.xhtml_name}#{s.anchor_id}"/></navPoint>'
            )
        inner = "\n" + "\n".join(children) + "\n    " if children else ""
        nav_points.append(
            f'    <navPoint id="np-{po}" playOrder="{po}">'
            f"<navLabel><text>{html.escape(ch.title)}</text></navLabel>"
            f'<content src="{ch.xhtml_name}"/>{inner}</navPoint>'
        )

    nav_map = "\n".join(nav_points)
    ncx = f"""<?xml version="1.0" encoding="UTF-8"?>
<ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1">
  <head>
    <meta name="dtb:uid" content="{book_uid}"/>
    <meta name="dtb:depth" content="2"/>
    <meta name="dtb:totalPageCount" content="0"/>
    <meta name="dtb:maxPageNumber" content="0"/>
  </head>
  <docTitle><text>{BOOK_TITLE}</text></docTitle>
  <navMap>
{nav_map}
  </navMap>
</ncx>
"""
    ET.fromstring(ncx)
    return ncx.encode("utf-8")


def build_content_opf(
    chapters: list[ChapterDoc],
    book_uid: str,
    cover_filename: str = "cover.png",
    cover_media_type: str = "image/png",
) -> bytes:
    """Build EPUB 3.0 package document (content.opf)."""
    manifest_items = [
        '<item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>',
        '<item id="ncx" href="toc.ncx" media-type="application/x-dtbncx+xml"/>',
        '<item id="css" href="styles/book.css" media-type="text/css"/>',
        f'<item id="cover-image" href="images/{cover_filename}" media-type="{cover_media_type}" properties="cover-image"/>',
        '<item id="cover-page" href="xhtml/cover.xhtml" media-type="application/xhtml+xml"/>',
        '<item id="title-page" href="xhtml/titlepage.xhtml" media-type="application/xhtml+xml"/>',
    ]
    spine_items = [
        '<itemref idref="cover-page"/>',
        '<itemref idref="title-page"/>',
        '<itemref idref="nav"/>',
    ]
    for ch in chapters:
        props = ' properties="svg"' if ch.has_svg else ""
        manifest_items.append(
            f'<item id="{ch.doc_id}" href="{ch.xhtml_name}" media-type="application/xhtml+xml"{props}/>'
        )
        spine_items.append(f'<itemref idref="{ch.doc_id}"/>')

    manifest_block = "\n    ".join(manifest_items)
    spine_block = "\n    ".join(spine_items)

    opf = f"""<?xml version="1.0" encoding="UTF-8"?>
<package xmlns="http://www.idpf.org/2007/opf" version="3.0" xml:lang="{BOOK_LANG}" unique-identifier="pub-id">
  <metadata xmlns:dc="http://purl.org/dc/elements/1.1/">
    <dc:identifier id="pub-id">{book_uid}</dc:identifier>
    <dc:title>{BOOK_TITLE}：{BOOK_SUBTITLE}</dc:title>
    <dc:creator>{html.escape(BOOK_AUTHOR)}</dc:creator>
    <dc:language>{BOOK_LANG}</dc:language>
    <dc:date>{BUILD_DATE}</dc:date>
    <dc:rights>MIT License (FPGA-FlyBrain contributors)</dc:rights>
    <meta property="dcterms:modified">{BUILD_MODIFIED}</meta>
    <meta name="cover" content="cover-image"/>
  </metadata>
  <manifest>
    {manifest_block}
  </manifest>
  <spine toc="ncx">
    {spine_block}
  </spine>
</package>
"""
    ET.fromstring(opf)
    return opf.encode("utf-8")


def verify_epub(epub_path: Path) -> dict:
    """Re-open EPUB archive and run strict structural, link, SVG, math & forbidden-word checks."""
    with zipfile.ZipFile(epub_path, "r") as zf:
        infos = zf.infolist()
        assert infos, "EPUB archive is empty"
        assert infos[0].filename == "mimetype", f"First ZIP entry is {infos[0].filename}"
        assert infos[0].compress_type == zipfile.ZIP_STORED, "mimetype must be ZIP_STORED"
        assert zf.read("mimetype") == b"application/epub+zip", "Invalid mimetype payload"

        names = set(zf.namelist())
        assert "META-INF/container.xml" in names, "Missing META-INF/container.xml"

        # Parse every XML / XHTML / OPF / NCX inside archive
        parsed_trees: dict[str, ET.Element] = {}
        ids_by_path: dict[str, set[str]] = {}
        for name in sorted(names):
            if name.endswith((".xml", ".opf", ".ncx", ".xhtml")):
                raw_xml = zf.read(name).decode("utf-8")
                tree = ET.fromstring(raw_xml)
                parsed_trees[name] = tree
                ids_by_path[name] = {
                    el.attrib["id"] for el in tree.iter() if "id" in el.attrib
                }

        # Check container -> OPF pointer
        container = parsed_trees["META-INF/container.xml"]
        rootfile_el = container.find(
            ".//{urn:oasis:names:tc:opendocument:xmlns:container}rootfile"
        )
        assert rootfile_el is not None, "Missing rootfile in container.xml"
        opf_path = rootfile_el.attrib["full-path"]
        assert opf_path in names, f"Missing OPF path {opf_path}"
        opf_dir = opf_path.rsplit("/", 1)[0] if "/" in opf_path else ""

        def resolve_rel(base_path: str, href: str) -> tuple[str, str | None]:
            target, frag = (href.split("#", 1) + [None])[:2]
            base_dir = base_path.rsplit("/", 1)[0] if "/" in base_path else ""
            if not target:
                return base_path, frag
            joined = os.path.normpath(os.path.join(base_dir, target)).replace("\\", "/")
            return joined, frag

        # Check manifest hrefs & properties="svg" alignment
        opf_tree = parsed_trees[opf_path]
        opf_ns = "{http://www.idpf.org/2007/opf}"
        svg_flagged_paths = set()
        for item in opf_tree.findall(f".//{opf_ns}manifest/{opf_ns}item"):
            href = item.attrib["href"]
            full_href, _ = resolve_rel(opf_path, href)
            assert full_href in names, f"Manifest href missing in archive: {full_href}"
            props = item.attrib.get("properties", "").split()
            if "svg" in props:
                svg_flagged_paths.add(full_href)

        total_svg_elems = 0
        for name, tree in parsed_trees.items():
            if not name.endswith(".xhtml"):
                continue
            svg_cnt = sum(
                1 for el in tree.iter() if el.tag == "{http://www.w3.org/2000/svg}svg"
            )
            if svg_cnt > 0:
                total_svg_elems += svg_cnt
                assert name in svg_flagged_paths, (
                    f"{name} contains {svg_cnt} <svg> but lacks properties='svg' in OPF"
                )

        # Verify all links in nav.xhtml and toc.ncx resolve cleanly
        nav_path = f"{opf_dir}/nav.xhtml" if opf_dir else "nav.xhtml"
        nav_tree = parsed_trees[nav_path]
        nav_links = 0
        for a_el in nav_tree.findall(".//{http://www.w3.org/1999/xhtml}a"):
            href = a_el.attrib.get("href", "")
            target_path, frag = resolve_rel(nav_path, href)
            assert target_path in names, f"Broken nav link target: {href}"
            if frag:
                assert frag in ids_by_path.get(target_path, set()), (
                    f"Broken nav fragment #{frag} in {target_path}"
                )
            nav_links += 1

        ncx_path = f"{opf_dir}/toc.ncx" if opf_dir else "toc.ncx"
        ncx_tree = parsed_trees[ncx_path]
        ncx_links = 0
        for content_el in ncx_tree.findall(
            ".//{http://www.daisy.org/z3986/2005/ncx/}content"
        ):
            src = content_el.attrib.get("src", "")
            target_path, frag = resolve_rel(ncx_path, src)
            assert target_path in names, f"Broken NCX target: {src}"
            if frag:
                assert frag in ids_by_path.get(target_path, set()), (
                    f"Broken NCX fragment #{frag} in {target_path}"
                )
            ncx_links += 1

        # Verify readable XHTML/NCX text for banned words, lecturing, unrendered LaTeX, and CH05 $tasks
        banned_hits = []
        lecture_hits = []
        latex_leaks = []
        md_leaks = []
        ch05_tasks_present = False

        latex_leak_re = re.compile(
            r"\\frac|\\text\{|\\alpha|\\tau_m|\\Delta|\\times|\\cdot|\\approx|\\ll|\\gg|\\in(?![a-zA-Z])|\\le(?![a-zA-Z])|\$\$"
        )

        for name in sorted(names):
            if not name.endswith((".xhtml", ".ncx")):
                continue
            raw_text = zf.read(name).decode("utf-8")
            tree = parsed_trees[name]

            # Extract readable text outside pre/code for LaTeX & Markdown leak checks
            def walk_text(node: ET.Element, in_code: bool = False):
                tag_local = node.tag.split("}")[-1]
                cur_in_code = in_code or tag_local in ("code", "pre", "svg")
                chunks = []
                for attr_name in ("aria-label", "alt"):
                    if attr_name in node.attrib:
                        chunks.append((node.attrib[attr_name], cur_in_code))
                if node.text:
                    chunks.append((node.text, cur_in_code))
                for child in node:
                    chunks.extend(walk_text(child, cur_in_code))
                    if child.tail:
                        chunks.append((child.tail, cur_in_code))
                return chunks

            all_chunks = walk_text(tree, False)
            full_readable = "".join(t for t, _ in all_chunks)
            prose_only = "".join(t for t, in_c in all_chunks if not in_c)

            if "值得" in full_readable:
                banned_hits.append(name)
            if LECTURE_RE.search(full_readable):
                lecture_hits.append((name, LECTURE_RE.search(full_readable).group(0)))
            m_leak = latex_leak_re.search(prose_only)
            if m_leak:
                latex_leaks.append((name, m_leak.group(0)))
            if "*" in prose_only or "`" in prose_only or re.search(r"<strong>[^<]*<strong>", raw_text):
                md_leaks.append(name)
            if name.endswith("CH05.xhtml"):
                ch05_tasks_present = all(
                    tok in raw_text for tok in ("$fatal", "$dumpfile", "$dumpvars", "$finish")
                )

        assert not banned_hits, f"Banned word '值得' found in: {banned_hits}"
        assert not lecture_hits, f"Lecturing phrase found in: {lecture_hits}"
        assert not latex_leaks, f"Unrendered LaTeX found in prose: {latex_leaks}"
        assert not md_leaks, f"Markdown emphasis/backtick/nested-strong leak found in: {md_leaks}"
        assert ch05_tasks_present, "CH05.xhtml lost SystemVerilog $task code tokens"

        return {
            "epub_path": str(epub_path),
            "epub_bytes": epub_path.stat().st_size,
            "epub_sha256": hashlib.sha256(epub_path.read_bytes()).hexdigest(),
            "xml_parsed_count": len(parsed_trees),
            "total_svg_elems": total_svg_elems,
            "nav_links": nav_links,
            "ncx_links": ncx_links,
            "banned_hits": len(banned_hits),
            "lecture_hits": len(lecture_hits),
            "latex_leaks": len(latex_leaks),
            "md_leaks": len(md_leaks),
            "ch05_tasks_present": ch05_tasks_present,
        }


def main() -> int:
    repo_root = Path(__file__).resolve().parents[3]
    book_dir = repo_root / "book"
    ms_dir = book_dir / "05_manuscript"
    pub_dir = book_dir / "07_publish"
    pub_dir.mkdir(parents=True, exist_ok=True)

    _, manuscript_sha256 = compute_manuscript_manifest(book_dir)
    book_uid = f"urn:uuid:{uuid.uuid5(uuid.NAMESPACE_URL, f'{EDITION_ID}:{manuscript_sha256}')}"

    designed_cover_jpg = pub_dir / f"{EDITION_ID}-cover-v3.jpg"
    designed_cover_png = pub_dir / f"{EDITION_ID}-cover-v3.png"
    if designed_cover_jpg.is_file():
        cover_bytes = designed_cover_jpg.read_bytes()
        cover_filename = "cover.jpg"
        cover_media_type = "image/jpeg"
    elif designed_cover_png.is_file():
        cover_bytes = designed_cover_png.read_bytes()
        cover_filename = "cover.png"
        cover_media_type = "image/png"
    else:
        cover_png_path = pub_dir / "cover_review.png"
        cover_bytes = generate_cover_png(cover_png_path)
        cover_png_path.unlink(missing_ok=True)
        cover_filename = "cover.png"
        cover_media_type = "image/png"

    chapters: list[ChapterDoc] = []
    for idx, fname in enumerate(ORDERED_MANUSCRIPT_FILES, 1):
        chapters.append(build_chapter_doc(ms_dir / fname, idx))

    css_bytes = build_css()
    cover_xhtml_bytes = build_cover_xhtml(cover_filename)
    title_xhtml_bytes = build_titlepage_xhtml(manuscript_sha256)
    nav_bytes = build_nav_xhtml(chapters)
    ncx_bytes = build_toc_ncx(chapters, book_uid)
    opf_bytes = build_content_opf(chapters, book_uid, cover_filename, cover_media_type)

    container_xml = b"""<?xml version="1.0" encoding="UTF-8"?>
<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">
  <rootfiles>
    <rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/>
  </rootfiles>
</container>
"""
    ET.fromstring(container_xml.decode("utf-8"))

    epub_path = pub_dir / f"{EDITION_ID}.epub"
    zip_time = (2026, 11, 29, 17, 30, 0)

    def _zip_info(filename: str, compress_type: int) -> zipfile.ZipInfo:
        info = zipfile.ZipInfo(filename, date_time=zip_time)
        info.compress_type = compress_type
        info.create_system = 3
        info.external_attr = 0o644 << 16
        return info

    with zipfile.ZipFile(epub_path, "w") as zf:
        zf.writestr(_zip_info("mimetype", zipfile.ZIP_STORED), b"application/epub+zip")
        zf.writestr(_zip_info("META-INF/container.xml", zipfile.ZIP_DEFLATED), container_xml)
        zf.writestr(_zip_info("OEBPS/content.opf", zipfile.ZIP_DEFLATED), opf_bytes)
        zf.writestr(_zip_info("OEBPS/nav.xhtml", zipfile.ZIP_DEFLATED), nav_bytes)
        zf.writestr(_zip_info("OEBPS/toc.ncx", zipfile.ZIP_DEFLATED), ncx_bytes)
        zf.writestr(_zip_info("OEBPS/styles/book.css", zipfile.ZIP_DEFLATED), css_bytes)
        zf.writestr(_zip_info(f"OEBPS/images/{cover_filename}", zipfile.ZIP_DEFLATED), cover_bytes)
        zf.writestr(_zip_info("OEBPS/xhtml/cover.xhtml", zipfile.ZIP_DEFLATED), cover_xhtml_bytes)
        zf.writestr(_zip_info("OEBPS/xhtml/titlepage.xhtml", zipfile.ZIP_DEFLATED), title_xhtml_bytes)
        for ch in chapters:
            zf.writestr(_zip_info(f"OEBPS/{ch.xhtml_name}", zipfile.ZIP_DEFLATED), ch.xhtml_bytes)

    report = verify_epub(epub_path)
    report["manuscript_sha256"] = manuscript_sha256
    report["chapter_count"] = len(chapters)
    report["svg_chapters"] = [ch.source_name for ch in chapters if ch.has_svg]
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
