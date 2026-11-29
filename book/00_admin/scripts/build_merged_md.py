#!/usr/bin/env python3
"""Build a single-file consolidated Markdown review edition from book/05_manuscript/."""

from __future__ import annotations

import hashlib
import html
import json
import re
import sys
from pathlib import Path

from audit_manuscript import LECTURE_RE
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

ANCHOR_BY_FILE = {
    "00_PROLOGUE.md": "prologue",
    **{f"CH{i:02d}.md": f"ch{i:02d}" for i in range(1, 14)},
    "14_EPILOGUE.md": "epilogue",
    "APP01_KV260_LAB_GUIDE.md": "app01",
    "APP02_GLOSSARY_AND_REPO_MAP.md": "app02",
    "APP03_REFERENCES_AND_REPRO.md": "app03",
}

PART_NUM_BY_CN = {
    "第一部": "part-1",
    "第二部": "part-2",
    "第三部": "part-3",
    "第四部": "part-4",
    "第五部": "part-5",
}

BOOK_TITLE = "从膜电位到果蝇脑芯片：跨学科脉冲神经网络与 FPGA 硬件实现工程指南"
EDITION_ID = "fpga-flybrain-zh-CN"
REVISION_ID = "S09-REV3"
BUILD_DATE = "2026-11-26"


def transform_chapter_markdown(raw_text: str, fname: str) -> dict:
    """Shift Markdown headings outside code fences and inject explicit HTML anchors."""
    is_numbered_chapter = fname.startswith("CH")
    heading_shift = 2 if is_numbered_chapter else 1
    doc_anchor = ANCHOR_BY_FILE[fname]

    out_lines: list[str] = []
    part_info: tuple[str, str] | None = None
    doc_title: str | None = None
    sections: list[tuple[str, str]] = []

    in_fence = False
    sec_idx = 0
    for line in raw_text.splitlines():
        stripped = line.strip()
        if stripped.startswith("```"):
            in_fence = not in_fence
            out_lines.append(line)
            continue

        if not in_fence:
            m_head = re.match(r"^(#{1,4})\s+(.+)$", stripped)
            if m_head:
                level = len(m_head.group(1))
                text = m_head.group(2).strip()

                if is_numbered_chapter and level == 1:
                    m_part = re.match(r"^(第[一二三四五]部)[：:]\s*(.+)$", text)
                    if m_part:
                        part_anchor = PART_NUM_BY_CN[m_part.group(1)]
                        part_heading = f"{m_part.group(1)}：{m_part.group(2)}"
                        part_info = (part_anchor, part_heading)
                        out_lines.append(f'<a id="{part_anchor}"></a>\n')
                        out_lines.append(f"## {part_heading}")
                        continue

                new_level = min(6, level + heading_shift)
                if level == 1 and doc_title is None:
                    doc_title = text
                    out_lines.append(f'<a id="{doc_anchor}"></a>\n')
                elif level == 2:
                    sec_idx += 1
                    sec_anchor = f"{doc_anchor}-sec{sec_idx}"
                    plain_sec = re.sub(r"`([^`]+)`", r"\1", text)
                    sections.append((sec_anchor, plain_sec))
                    out_lines.append(f'<a id="{sec_anchor}"></a>\n')

                out_lines.append(f'{"#" * new_level} {text}')
                continue

        out_lines.append(line)

    body = "\n".join(out_lines).strip()

    def _append_svg_caption(match: re.Match[str]) -> str:
        svg_block = match.group(0)
        m_aria = re.search(r'<svg\b[^>]*\baria-label="([^"]+)"', svg_block)
        if not m_aria:
            return svg_block
        aria = m_aria.group(1).strip()
        return f'{svg_block}\n<p align="center"><em>{html.escape(aria)}</em></p>'

    body = re.sub(r"<svg\s+xmlns=[\s\S]*?</svg>", _append_svg_caption, body)

    return {
        "fname": fname,
        "anchor": doc_anchor,
        "part_info": part_info,
        "title": doc_title or Path(fname).stem,
        "sections": sections,
        "body": body,
    }


def build_toc(chapters: list[dict]) -> str:
    """Render hierarchical Markdown table of contents with explicit anchors."""
    lines = ["## 目录", ""]
    for ch in chapters:
        if ch["part_info"] is not None:
            p_anchor, p_title = ch["part_info"]
            lines.append(f"- **[{p_title}](#{p_anchor})**")
        indent = "  " if ch["fname"].startswith("CH") else ""
        lines.append(f"{indent}- [{ch['title']}](#{ch['anchor']})")
        for s_anchor, s_title in ch["sections"]:
            lines.append(f"{indent}  - [{s_title}](#{s_anchor})")
    return "\n".join(lines)


def verify_merged_md(path: Path, manuscript_sha256: str) -> dict:
    """Verify merged Markdown integrity, anchors, SVG preservation, and P0 rules."""
    text = path.read_text(encoding="utf-8")
    svg_blocks = re.findall(r"<svg\s+xmlns=[\s\S]*?</svg>", text)
    svg_count = len(svg_blocks)
    banned_hits = text.count("值得")
    lecture_match = LECTURE_RE.search(text)

    anchors_found = set(re.findall(r'<a id="([^"]+)"></a>', text))
    expected_anchors = set(ANCHOR_BY_FILE.values()) | set(PART_NUM_BY_CN.values())
    missing_anchors = sorted(expected_anchors - anchors_found)

    assert svg_count == 15, f"Unexpected SVG count: {svg_count}"
    assert banned_hits == 0, f"Banned word '值得' count={banned_hits}"
    assert lecture_match is None, f"Lecturing phrase found: {lecture_match.group(0)}"
    assert not missing_anchors, f"Missing expected anchors: {missing_anchors}"
    assert manuscript_sha256 in text, "Missing MANUSCRIPT_SHA256 metadata"

    return {
        "merged_path": str(path),
        "bytes": path.stat().st_size,
        "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        "manuscript_sha256": manuscript_sha256,
        "chapter_count": len(ORDERED_MANUSCRIPT_FILES),
        "anchor_count": len(anchors_found),
        "svg_count": svg_count,
        "banned_hits": banned_hits,
        "lecture_hits": 0,
    }


def main() -> int:
    repo_root = Path(__file__).resolve().parents[3]
    book_dir = repo_root / "book"
    ms_dir = book_dir / "05_manuscript"
    pub_dir = book_dir / "07_publish"
    pub_dir.mkdir(parents=True, exist_ok=True)

    ordered_rel = [f"05_manuscript/{name}" for name in ORDERED_MANUSCRIPT_FILES]
    _, manuscript_sha256 = generate_manifest(book_dir, ordered_rel)

    chapters = [
        transform_chapter_markdown((ms_dir / name).read_text(encoding="utf-8"), name)
        for name in ORDERED_MANUSCRIPT_FILES
    ]

    header = "\n".join(
        [
            f"# {BOOK_TITLE}",
            "",
            "> **审稿整本 Markdown 合并版（Research Draft）**  ",
            f"> 版本标识：`{EDITION_ID}`（`{REVISION_ID}`）｜ 生成日期：`{BUILD_DATE}`  ",
            f"> 冻结原稿根哈希（`MANUSCRIPT_SHA256`）：`{manuscript_sha256}`  ",
            "> 开源依托：`FPGA-FlyBrain`（MIT License, Copyright (c) 2026 FPGA-FlyBrain contributors）；正文未做删改，按标准出版阅读顺序合并序章、全部 13 章、尾声与 3 份参考附录。",
        ]
    )

    toc = build_toc(chapters)
    parts_joined = "\n\n---\n\n".join(ch["body"] for ch in chapters)
    merged_text = f"{header}\n\n---\n\n{toc}\n\n---\n\n{parts_joined}\n"

    out_path = pub_dir / f"{EDITION_ID}.md"
    out_path.write_text(merged_text, encoding="utf-8")

    report = verify_merged_md(out_path, manuscript_sha256)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
