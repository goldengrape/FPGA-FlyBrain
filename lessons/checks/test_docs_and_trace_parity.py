"""Documentation parity, local-link integrity, and TRACE coverage checks."""

from __future__ import annotations

import re
from pathlib import Path
from urllib.parse import unquote


ROOT = Path(__file__).resolve().parents[2]
STABLE_ID_RE = re.compile(
    r"\b(?:FR\d+[a-zA-Z0-9-]*|DP\d+[a-zA-Z0-9-]*|MOD-\d+[A-Z]?|"
    r"T-HW-\d+|T-\d+[A-Z]?|RMD-\d+[A-Z]?|LSN-\d+|LAB-HW-\d+)\b"
)
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")


def _strip_code_fences(text: str) -> str:
    return re.sub(r"```.*?```|~~~.*?~~~", "", text, flags=re.DOTALL)


def test_zh_and_en_docs_match_headings_and_stable_ids():
    zh_dir = ROOT / "docs" / "zh"
    en_dir = ROOT / "docs" / "en"
    zh_files = sorted(p.name for p in zh_dir.glob("*.md"))
    en_files = sorted(p.name for p in en_dir.glob("*.md"))

    assert set(zh_files) - {"LESSON_TEACHING_REVIEW.md"} == set(en_files)

    for name in en_files:
        zh_text = (zh_dir / name).read_text(encoding="utf-8")
        en_text = (en_dir / name).read_text(encoding="utf-8")
        zh_headings = [line for line in zh_text.splitlines() if line.startswith("#")]
        en_headings = [line for line in en_text.splitlines() if line.startswith("#")]
        assert len(zh_headings) == len(en_headings), (
            f"{name}: heading count mismatch zh={len(zh_headings)} en={len(en_headings)}"
        )
        zh_ids = set(STABLE_ID_RE.findall(zh_text))
        en_ids = set(STABLE_ID_RE.findall(en_text))
        assert zh_ids == en_ids, (
            f"{name}: ID mismatch zh_only={sorted(zh_ids - en_ids)} en_only={sorted(en_ids - zh_ids)}"
        )


def test_local_markdown_links_resolve_without_broken_paths():
    markdown_files = [
        ROOT / "README.md",
        ROOT / "README.zh-CN.md",
        ROOT / "lessons" / "README.md",
        ROOT / "lessons" / "README.zh-CN.md",
        ROOT / "exercises" / "README.md",
        ROOT / "exercises" / "README.zh-CN.md",
        ROOT / "labs" / "README.md",
        ROOT / "labs" / "README.zh-CN.md",
        ROOT / "boards" / "kv260" / "README.md",
        ROOT / "boards" / "kv260" / "README.zh-CN.md",
        *sorted((ROOT / "docs" / "zh").glob("*.md")),
        *sorted((ROOT / "docs" / "en").glob("*.md")),
    ]

    broken: list[str] = []
    for md_path in markdown_files:
        assert md_path.is_file(), f"Missing doc: {md_path}"
        cleaned = _strip_code_fences(md_path.read_text(encoding="utf-8"))
        for raw_target in LINK_RE.findall(cleaned):
            target = raw_target.strip().split()[0]
            if target.startswith(("http://", "https://", "mailto:", "#", "file://")):
                continue
            rel = unquote(target.split("#", 1)[0])
            if not rel:
                continue
            resolved = (md_path.parent / rel).resolve()
            if not resolved.exists():
                broken.append(f"{md_path.relative_to(ROOT)} -> {raw_target}")

    assert not broken, f"Broken local markdown links:\n" + "\n".join(broken)


def test_trace_and_authority_cover_accepted_couplings_and_fixed_lif_rtl():
    for lang in ("zh", "en"):
        trace = (ROOT / "docs" / lang / "TRACE.md").read_text(encoding="utf-8")
        for ac in ("AC-001", "AC-002", "AC-003", "AC-004", "AC-005"):
            assert ac in trace, f"docs/{lang}/TRACE.md missing {ac}"
        assert "fixed_lif_neuron.sv" in trace

        auth = (ROOT / "docs" / lang / "DOCUMENT_AUTHORITY.md").read_text(encoding="utf-8")
        assert "TRACE" in auth
        assert "book/" in auth
