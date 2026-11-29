"""Open-source behavioral checks for KV260 Physical Lab teaching RTL."""

from __future__ import annotations

import os
import shutil
import subprocess
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[2]
_OSS_CAD_BIN = Path.home() / "oss-cad-suite" / "bin"
_SEARCH_PATH = os.environ.get("PATH", "")
if _OSS_CAD_BIN.is_dir() and str(_OSS_CAD_BIN) not in _SEARCH_PATH.split(os.pathsep):
    _SEARCH_PATH = f"{_OSS_CAD_BIN}{os.pathsep}{_SEARCH_PATH}" if _SEARCH_PATH else str(_OSS_CAD_BIN)

IVERILOG = shutil.which("iverilog", path=_SEARCH_PATH)
VVP = shutil.which("vvp", path=_SEARCH_PATH)


def _simulate(tmp_path: Path, top: str, rtl: str, tb: str):
    out = tmp_path / top
    compile_result = subprocess.run(
        [
            IVERILOG,
            "-g2012",
            "-s",
            top,
            "-o",
            str(out),
            str(ROOT / rtl),
            str(ROOT / tb),
        ],
        text=True,
        capture_output=True,
        check=False,
    )
    assert compile_result.returncode == 0, compile_result.stderr

    run_result = subprocess.run(
        [VVP, str(out)],
        text=True,
        capture_output=True,
        check=False,
    )
    assert run_result.returncode == 0, run_result.stderr
    return run_result.stdout


@pytest.mark.skipif(IVERILOG is None or VVP is None, reason="Icarus Verilog is not installed")
def test_lab03_marker_rtl(tmp_path):
    stdout = _simulate(
        tmp_path,
        "kv260_marker_top_tb",
        "boards/kv260/rtl/kv260_marker_top.sv",
        "boards/kv260/tb/kv260_marker_top_tb.sv",
    )
    assert "PASS: kv260_marker_top emits 10101" in stdout


@pytest.mark.skipif(IVERILOG is None or VVP is None, reason="Icarus Verilog is not installed")
def test_lab04_blink_core_clock_reset_behavior(tmp_path):
    stdout = _simulate(
        tmp_path,
        "kv260_blink_core_tb",
        "boards/kv260/rtl/kv260_blink_core.sv",
        "boards/kv260/tb/kv260_blink_core_tb.sv",
    )
    assert "PASS: kv260_blink_core clock/reset behavior" in stdout



@pytest.mark.skipif(IVERILOG is None or VVP is None, reason="Icarus Verilog is not installed")
def test_lab06_loopback_transform(tmp_path):
    stdout = _simulate(
        tmp_path,
        "kv260_loopback_transform_tb",
        "boards/kv260/rtl/kv260_loopback_transform.sv",
        "boards/kv260/tb/kv260_loopback_transform_tb.sv",
    )
    assert "PASS: kv260_loopback_transform +1 modulo 2^32" in stdout



@pytest.mark.skipif(IVERILOG is None or VVP is None, reason="Icarus Verilog is not installed")
def test_lab07_bram_state_store(tmp_path):
    stdout = _simulate(
        tmp_path,
        "kv260_neuron_state_store_tb",
        "boards/kv260/rtl/kv260_neuron_state_store.sv",
        "boards/kv260/tb/kv260_neuron_state_store_tb.sv",
    )
    assert "PASS: kv260_neuron_state_store synchronous multi-address BRAM semantics" in stdout



@pytest.mark.skipif(IVERILOG is None or VVP is None, reason="Icarus Verilog is not installed")
def test_lab08_replay_state_store_dualport_contract(tmp_path):
    stdout = _simulate(
        tmp_path,
        "kv260_replay_state_store_dualport_tb",
        "boards/kv260/rtl/kv260_replay_state_store.sv",
        "boards/kv260/tb/kv260_replay_state_store_dualport_tb.sv",
    )
    assert "PASS: kv260_replay_state_store same-clock dual-port teaching contract" in stdout


@pytest.mark.skipif(IVERILOG is None or VVP is None, reason="Icarus Verilog is not installed")
def test_lab08_small_replay_matches_lesson12_trace(tmp_path):
    out = tmp_path / "kv260_small_replay_engine_tb"
    compile_result = subprocess.run(
        [
            IVERILOG,
            "-g2012",
            "-s",
            "kv260_small_replay_engine_tb",
            "-o",
            str(out),
            str(ROOT / "boards/kv260/rtl/kv260_replay_state_store.sv"),
            str(ROOT / "boards/kv260/rtl/kv260_small_replay_engine.sv"),
            str(ROOT / "boards/kv260/tb/kv260_small_replay_engine_tb.sv"),
        ],
        text=True,
        capture_output=True,
        check=False,
    )
    assert compile_result.returncode == 0, compile_result.stderr
    run_result = subprocess.run([VVP, str(out)], text=True, capture_output=True, check=False)
    assert run_result.returncode == 0, run_result.stderr
    assert "PASS: LAB-HW-08 Lesson-12 four-neuron replay trace" in run_result.stdout


def test_bram_adapters_declare_bram_ctrl_master_type():
    for rel in (
        "boards/kv260/rtl/kv260_neuron_state_store.sv",
        "boards/kv260/rtl/kv260_replay_state_store.sv",
    ):
        text = (ROOT / rel).read_text(encoding="utf-8")
        assert "MASTER_TYPE BRAM_CTRL" in text, f"{rel} missing MASTER_TYPE BRAM_CTRL"


@pytest.mark.skipif(IVERILOG is None or VVP is None, reason="Icarus Verilog is not installed")
def test_fixed_lif_neuron_rtl(tmp_path):
    stdout = _simulate(
        tmp_path,
        "fixed_lif_neuron_tb",
        "rtl/learning/fixed_lif_neuron.sv",
        "tb/learning/fixed_lif_neuron_tb.sv",
    )
    assert "PASS fixed_lif_neuron" in stdout

