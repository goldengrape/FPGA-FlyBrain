"""Structural parity, cleanliness, cell-ID hygiene, and headless execution checks for Lessons 01-12."""

from __future__ import annotations

import contextlib
import io
import json
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[2]
LESSONS_01_TO_12 = tuple(
    p.name
    for p in sorted((ROOT / "lessons" / "en").glob("[0-9][0-9]_*.ipynb"))
    if int(p.name[:2]) <= 12
)


def _load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def test_lessons_01_to_12_bilingual_parity():
    assert len(LESSONS_01_TO_12) == 12
    for name in LESSONS_01_TO_12:
        zh = _load(ROOT / "lessons" / "zh" / name)
        en = _load(ROOT / "lessons" / "en" / name)
        assert [c["cell_type"] for c in zh["cells"]] == [c["cell_type"] for c in en["cells"]], (
            f"{name}: zh/en cell_type sequence mismatch"
        )


def test_all_lessons_have_clean_code_outputs():
    for lang in ("zh", "en"):
        for path in sorted((ROOT / "lessons" / lang).glob("[0-9][0-9]_*.ipynb")):
            nb = _load(path)
            for idx, cell in enumerate(nb["cells"]):
                if cell.get("cell_type") != "code":
                    continue
                assert cell.get("outputs") == [], f"{lang}/{path.name} cell {idx} has saved outputs"
                assert cell.get("execution_count") is None, (
                    f"{lang}/{path.name} cell {idx} has non-null execution_count"
                )


def test_all_notebooks_have_non_empty_cell_ids():
    for folder in ("lessons", "exercises", "labs"):
        for lang in ("zh", "en"):
            for path in sorted((ROOT / folder / lang).glob("*.ipynb")):
                nb = _load(path)
                for idx, cell in enumerate(nb["cells"]):
                    cid = cell.get("id")
                    assert isinstance(cid, str) and cid.strip(), (
                        f"{folder}/{lang}/{path.name} cell {idx} is missing a valid id"
                    )


@pytest.mark.parametrize("language", ["zh", "en"])
@pytest.mark.parametrize("name", LESSONS_01_TO_12)
def test_lessons_01_to_12_execute_cleanly_headless(language: str, name: str, monkeypatch):
    monkeypatch.setenv("MPLBACKEND", "Agg")
    import matplotlib

    matplotlib.use("Agg", force=True)
    import matplotlib.pyplot as plt

    nb = _load(ROOT / "lessons" / language / name)
    namespace: dict[str, object] = {}
    monkeypatch.setattr(plt, "show", lambda *args, **kwargs: None)

    buf = io.StringIO()
    for idx, cell in enumerate(nb["cells"]):
        if cell.get("cell_type") != "code":
            continue
        code = "".join(cell.get("source", []))
        with contextlib.redirect_stdout(buf):
            exec(compile(code, f"<{language}/{name}#cell{idx}>", "exec"), namespace)
    plt.close("all")
