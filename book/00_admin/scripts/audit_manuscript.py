#!/usr/bin/env python3
"""Audit manuscript and publishing markdown files against methodology P0/L05/L06 rules."""

import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

LECTURE_RE = re.compile(
    r"牢记|请记住|你必须理解|你应该意识到|读到这里你应该|聪明的读者|不妨|你一定会震惊|"
    r"让我们一起|别忘了|读两遍|务必重视|不容忽视|千万别|我们必须明白|需要注意|应当认识"
)
DEFENSE_RE = re.compile(r"不等于|不能证明|尚未证实|仅供参考|研究局限|本课程")
BOILERPLATE_RE = re.compile(
    r"欢迎来到第|概念账本|Exit Ticket|Project Trace|CLM-\d+|SRC-\d+|UNIT-\d+"
)
CJK_RE = re.compile(r"[\u4e00-\u9fff]")


def audit_file(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()

    banned_hits = []
    lecture_hits = []
    defense_hits = []
    boilerplate_hits = []

    for lineno, line in enumerate(lines, 1):
        if "值得" in line:
            banned_hits.append((lineno, line.strip()))
        for m in LECTURE_RE.finditer(line):
            lecture_hits.append((lineno, m.group(0), line.strip()))
        for m in DEFENSE_RE.finditer(line):
            defense_hits.append((lineno, m.group(0), line.strip()))
        for m in BOILERPLATE_RE.finditer(line):
            boilerplate_hits.append((lineno, m.group(0), line.strip()))

    cjk_chars = len(CJK_RE.findall(text))
    total_chars = len(text)
    svg_blocks = re.findall(r"<svg\s+xmlns=[\s\S]*?</svg>", text)
    svg_count = len(re.findall(r"<svg\s", text))
    svg_issues = []
    for idx, block in enumerate(svg_blocks, 1):
        try:
            root = ET.fromstring(block)
        except ET.ParseError as exc:
            svg_issues.append(f"SVG #{idx} XML parse error: {exc}")
            continue
        aria = (root.attrib.get("aria-label") or "").strip()
        if not aria.startswith("图 "):
            svg_issues.append(f"SVG #{idx} missing '图 ' aria-label prefix: {aria!r}")
        if 'fill="#f8fafc"' not in block and 'fill="#ffffff"' not in block:
            svg_issues.append(f"SVG #{idx} ({aria}) missing solid light background rect")
    table_lines = sum(1 for ln in lines if ln.strip().startswith("|"))

    return {
        "path": str(path),
        "cjk_chars": cjk_chars,
        "total_chars": total_chars,
        "svg_count": svg_count,
        "svg_issues": svg_issues,
        "table_lines": table_lines,
        "banned_hits": banned_hits,
        "lecture_hits": lecture_hits,
        "defense_hits": defense_hits,
        "boilerplate_hits": boilerplate_hits,
    }


def main():
    if len(sys.argv) < 2:
        manuscript_dir = Path(__file__).resolve().parents[2] / "05_manuscript"
        targets = sorted(manuscript_dir.glob("*.md"))
    else:
        targets = [Path(arg) for arg in sys.argv[1:]]

    total_banned = 0
    total_lecture = 0
    total_boilerplate = 0
    total_svg_issues = 0
    total_cjk = 0
    total_chars = 0

    for p in targets:
        if not p.exists():
            print(f"[MISSING] {p}", file=sys.stderr)
            continue
        res = audit_file(p)
        total_banned += len(res["banned_hits"])
        total_lecture += len(res["lecture_hits"])
        # Only count boilerplate in 05_manuscript files
        is_ms = "05_manuscript" in str(p)
        bp_count = len(res["boilerplate_hits"]) if is_ms else 0
        total_boilerplate += bp_count
        total_svg_issues += len(res["svg_issues"])
        total_cjk += res["cjk_chars"]
        total_chars += res["total_chars"]

        print(
            f"FILE: {res['path']} | cjk={res['cjk_chars']} total={res['total_chars']} "
            f"svg={res['svg_count']} tbl_lines={res['table_lines']} | "
            f"banned={len(res['banned_hits'])} lecture={len(res['lecture_hits'])} "
            f"defense_diag={len(res['defense_hits'])} boilerplate={len(res['boilerplate_hits'])} "
            f"svg_issues={len(res['svg_issues'])}"
        )
        for ln, txt in res["banned_hits"]:
            print(f"  [BANNED 值得] L{ln}: {txt}")
        for ln, kw, txt in res["lecture_hits"]:
            print(f"  [LECTURE {kw}] L{ln}: {txt}")
        if is_ms:
            for ln, kw, txt in res["boilerplate_hits"]:
                print(f"  [BOILERPLATE {kw}] L{ln}: {txt}")
        for issue in res["svg_issues"]:
            print(f"  [SVG] {issue}")

    print("--- SUMMARY ---")
    print(f"TOTAL_CJK_CHARS={total_cjk}")
    print(f"TOTAL_CHARS={total_chars}")
    print(f'TOTAL_LITERAL_HITS("值得")={total_banned}')
    print(f"TOTAL_LECTURE_HITS={total_lecture}")
    print(f"TOTAL_MANUSCRIPT_BOILERPLATE_HITS={total_boilerplate}")
    print(f"TOTAL_SVG_ISSUES={total_svg_issues}")
    if total_banned or total_lecture or total_boilerplate or total_svg_issues:
        sys.exit(1)


if __name__ == "__main__":
    main()
