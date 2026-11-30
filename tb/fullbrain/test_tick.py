import csv
import json
import os
from pathlib import Path
import random
import shutil
import struct
import subprocess

import pytest

from fullbrain.image import pack
from fullbrain.reference import CSRRows, tick

ROOT = Path(__file__).resolve().parents[2]


def compile_simulator(tmp_path, words):
    if not shutil.which("iverilog") or not shutil.which("vvp"):
        pytest.skip("Icarus Verilog is required")
    binary = tmp_path / "tick.vvp"
    subprocess.run(
        [
            "iverilog", "-g2012", "-s", "tick_tb", f"-Ptick_tb.WORDS={words}", "-o", binary,
            ROOT / "rtl/fullbrain/flybrain_tick.sv",
            ROOT / "rtl/fullbrain/flybrain_axi_memory.sv",
            ROOT / "tb/fullbrain/tick_tb.sv",
        ],
        check=True,
    )
    return binary


@pytest.fixture(scope="module")
def simulator(tmp_path_factory):
    return compile_simulator(tmp_path_factory.mktemp("fullbrain_sim"), 1048576)


def simulate(simulator, directory, state, index, edges, ticks, *options):
    input_path = directory / "input.hex"
    output_path = directory / "output.txt"
    with input_path.open("w") as handle:
        for voltage, refractory, current in state:
            word = (current & 0xFFFFFFFF) << 32 | refractory << 16 | (voltage & 0xFFFF)
            handle.write(f"{word:016x}\n")
        for region in (index, edges):
            for record, in struct.iter_unpack("<Q", region):
                handle.write(f"{record:016x}\n")
    subprocess.run(
        [
            "vvp", simulator, f"+neurons={len(state)}", f"+edges={len(edges) // 8}",
            f"+ticks={ticks}", f"+input={input_path}", f"+output={output_path}", *options,
        ],
        check=True,
        timeout=90,
    )
    return output_path.read_text().splitlines()


def expected_frames(state, rows, ticks):
    for _ in range(ticks):
        state, spikes = tick(state, rows, 256, 2)
        yield from (f"S {neuron}" for neuron in spikes)
        yield "D 0"
        spiking = set(spikes)
        for neuron, (voltage, refractory, current) in enumerate(state):
            word = ((current & 0xFFFFFFFF) << 32 | int(neuron in spiking) << 24
                    | refractory << 16 | (voltage & 0xFFFF))
            yield f"{word:016x}"


def test_packed_graph_and_axi_differential(simulator, tmp_path):
    rng = random.Random(932)
    n = 43
    rows = [
        [(rng.randrange(n), rng.randrange(-600, 1200)) for _ in range(rng.randrange(6))]
        for _ in range(n - 1)
    ] + [[]]
    rows[0] = [(0, 800), (1, 450), (1, -300), (n - 1, 1000)]
    neuron_csv = tmp_path / "neurons.csv"
    edge_csv = tmp_path / "edges.csv"
    ids = [10000 + 10 * neuron for neuron in range(n)]
    neuron_csv.write_text("neuron_id\n" + "\n".join(map(str, reversed(ids))) + "\n")
    with edge_csv.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["source_id", "target_id", "weight_q8_8"])
        for source in reversed(range(n)):
            writer.writerows((ids[source], ids[target], weight) for target, weight in rows[source])
    image = tmp_path / "image"
    pack(neuron_csv, edge_csv, image)
    state = [(0, 0, rng.randrange(-600, 700)) for _ in range(n)]
    state[0] = (32767, 0, 2**31 - 1)
    state[1] = (-32768, 0, -(2**31))
    state[2] = (0, 1, 10000)
    actual = simulate(simulator, tmp_path, state, (image / "index.bin").read_bytes(),
                      (image / "edges.bin").read_bytes(), 8)
    assert actual == list(expected_frames(state, rows, 8))


@pytest.mark.parametrize(
    ("index", "edges", "options", "expected"),
    [
        (struct.pack("<II", 0xFFFFFFFF, 2), b"", (), ["S 0", "D 1"]),
        (struct.pack("<II", 0, 1), struct.pack("<II", 1, 10), (), ["S 0", "D 1"]),
        (bytes(8), b"", ("+error_on_read=0",), ["D 1"]),
    ],
)
def test_faults(simulator, tmp_path, index, edges, options, expected):
    assert simulate(simulator, tmp_path, [(0, 0, 256)], index, edges, 1, *options) == expected


def test_full_neuron_address_range(simulator, tmp_path):
    n = 166_700
    state = [(0, 0, 0)] * n
    state[-1] = (0, 0, 256)
    index = bytes(8 * (n - 1)) + struct.pack("<II", 0, 1)
    edges = struct.pack("<II", n - 2, 512)
    actual = simulate(simulator, tmp_path, state, index, edges, 1)
    rows = [[]] * (n - 1) + [[(n - 2, 512)]]
    assert actual == list(expected_frames(state, rows, 1))


@pytest.mark.skipif(not os.getenv("MALECNS_IMAGE"), reason="requires a local official MaleCNS image")
def test_malecns_v1_full_image(tmp_path):
    image = Path(os.environ["MALECNS_IMAGE"])
    manifest = json.loads((image / "manifest.json").read_text())
    n, m = manifest["neurons"], manifest["edges"]
    assert (n, m) == (166_700, 25_582_938)
    simulator = compile_simulator(tmp_path, 2 * n + m)
    ids = json.loads((image / "neuron_ids.json").read_text())
    state = [(0, 0, 0)] * n
    for body in (10001, 10002, 10003, 10352):
        state[ids.index(body)] = (0, 0, 512)
    index = (image / "index.bin").read_bytes()
    edges = (image / "edges.bin").read_bytes()
    rows = CSRRows(index, edges)
    assert any(weight for source, item in enumerate(state) if item[2] for _, weight in rows[source])
    actual = simulate(simulator, tmp_path, state, index, edges, 3)
    assert actual == list(expected_frames(state, rows, 3))


def test_control_registers_and_spike_backpressure(tmp_path):
    if not shutil.which("iverilog") or not shutil.which("vvp"):
        pytest.skip("Icarus Verilog is required")
    binary = tmp_path / "control.vvp"
    subprocess.run(
        [
            "iverilog", "-g2012", "-s", "control_tb", "-o", binary,
            ROOT / "boards/kv260/rtl/kv260_fullbrain_control.sv",
            ROOT / "tb/fullbrain/control_tb.sv",
        ],
        check=True,
    )
    result = subprocess.run(["vvp", binary], check=True, capture_output=True, text=True)
    assert "CONTROL_TB PASS" in result.stdout
