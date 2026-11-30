"""Load a FlyBrain DDR image on KV260 and emit JSONL spike frames."""

import argparse
from contextlib import ExitStack
import ctypes
import fcntl
import hashlib
import json
import math
import mmap
import os
from pathlib import Path
import stat
import struct
import time

from fullbrain.reference import CSRRows, saturate, tick

from boards.kv260.runtime.axi_cdma_benchmark import (
    HP0_DDR_LOW_END,
    UDMABUF_DEVICE,
    UDMABUF_DRIVER_VERSION,
    UDMABUF_SYSFS,
    _u32_read,
    _u32_write,
    parse_int_text,
    read_text,
)

CONTROL_BASE = 0xA0030000
SIGNATURE = 0x46424E31
BUSY, COMPLETE, FAULT = 1, 2, 4


def checked_file(directory, manifest, name, expected_size=None):
    path = directory / name
    recorded = manifest["files"][name]
    size = path.stat().st_size
    if size != recorded["bytes"] or (expected_size is not None and size != expected_size):
        raise ValueError(f"{name}: incorrect size")
    with path.open("rb") as handle:
        if hashlib.file_digest(handle, "sha256").hexdigest() != recorded["sha256"]:
            raise ValueError(f"{name}: SHA256 mismatch")
    return path


def map_device(stack, path, size, offset=0):
    fd = os.open(path, os.O_RDWR | os.O_SYNC)
    stack.callback(os.close, fd)
    return stack.enter_context(mmap.mmap(fd, size, offset=offset))


def write_image(words, word_offset, path):
    # ARM64 libc memcpy may issue unaligned accesses on this O_SYNC mapping.
    # ctypes array elements use aligned 64-bit scalar loads and stores instead.
    with path.open("rb") as handle:
        while chunk := handle.read(1024 * 1024):
            if len(chunk) % 8 != 0:
                raise ValueError(f"{path}: chunk size {len(chunk)} is not 8-byte aligned")
            for word_offset, (word,) in enumerate(struct.iter_unpack("<Q", chunk), word_offset):
                words[word_offset] = word
            word_offset += 1


def run(args):
    manifest = json.loads((args.image / "manifest.json").read_text())
    if manifest["format"] != "flybrain-ddr-v1":
        raise ValueError("unsupported FlyBrain image")
    neurons, edges = manifest["neurons"], manifest["edges"]
    if not (0 < neurons <= 0xFFFFFFFF and 0 <= edges <= 0xFFFFFFFF):
        raise ValueError("image dimensions exceed the hardware format")
    state_bytes = neurons * 8
    if manifest["state_bytes"] != state_bytes:
        raise ValueError("incorrect state size")
    index = checked_file(args.image, manifest, "index.bin", state_bytes)
    edge = checked_file(args.image, manifest, "edges.bin", edges * 8)
    ids = json.loads(checked_file(args.image, manifest, "neuron_ids.json").read_text())
    if len(ids) != neurons or any(a >= b for a, b in zip(ids, ids[1:])):
        raise ValueError("invalid dense ID map")
    dense = {body: neuron for neuron, body in enumerate(ids)}
    plan = {}
    if args.stimulus:
        for step, body, current in json.loads(args.stimulus.read_text()):
            if (type(step) is not int or type(body) is not int or type(current) is not int
                    or not 0 <= step < args.ticks or not -(1 << 31) <= current < (1 << 31)
                    or body not in dense):
                raise ValueError(f"invalid stimulus record {(step, body, current)}")
            plan.setdefault(step, []).append((dense[body], current))

    index_offset = state_bytes
    edge_offset = state_bytes * 2
    required_bytes = edge_offset + edges * 8
    with ExitStack() as stack:
        lock = stack.enter_context(open("/run/lock/flybrain-kv260.lock", "a"))
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        device = args.device.stat()
        major_minor = f"{os.major(device.st_rdev)}:{os.minor(device.st_rdev)}"
        if not stat.S_ISCHR(device.st_mode) or read_text(args.sysfs / "dev") != major_minor:
            raise RuntimeError("u-dma-buf device and sysfs do not match")
        base = parse_int_text(read_text(args.sysfs / "phys_addr"))
        size = parse_int_text(read_text(args.sysfs / "size"))
        sync = parse_int_text(read_text(args.sysfs / "sync_mode"))
        if read_text(args.sysfs / "driver_version") != UDMABUF_DRIVER_VERSION or sync not in (1, 2):
            raise RuntimeError("requires the LAB-HW-10 u-dma-buf driver and sync contract")
        if (base is None or base < 0 or base % 8 or size is None
                or size < required_bytes or base + required_bytes > HP0_DDR_LOW_END):
            raise RuntimeError(f"requires {required_bytes} DMA bytes in HP0_DDR_LOW")

        regs = map_device(stack, "/dev/mem", mmap.PAGESIZE, CONTROL_BASE)
        if _u32_read(regs, 0) != SIGNATURE:
            raise RuntimeError("KV260 fullbrain bitstream is not loaded")
        if _u32_read(regs, 4) & BUSY:
            raise RuntimeError("a tick is still active")
        buffer = map_device(stack, args.device, required_bytes)
        address = ctypes.addressof(ctypes.c_uint64.from_buffer(buffer))
        words = (ctypes.c_uint64 * (required_bytes // 8)).from_address(address)
        for neuron in range(neurons):
            words[neuron] = 0
        write_image(words, index_offset // 8, index)
        write_image(words, edge_offset // 8, edge)

        _u32_write(regs, 8, neurons)
        _u32_write(regs, 12, edges)
        for offset, address in ((16, base), (24, base + index_offset), (32, base + edge_offset)):
            _u32_write(regs, offset, address)
            _u32_write(regs, offset + 4, address >> 32)
        _u32_write(regs, 40, (args.threshold & 0xFFFF) | (args.refractory << 16))
        if args.differential:
            rows = CSRRows(index.read_bytes(), edge.read_bytes())
            reference_state = [(0, 0, 0)] * neurons

        for step in range(args.ticks):
            for neuron, current in plan.get(step, ()):
                offset = neuron * 8 + 4
                pending = ctypes.c_int32(_u32_read(buffer, offset)).value
                _u32_write(buffer, offset, saturate(pending + current, 32))
                if args.differential:
                    voltage, refractory, previous = reference_state[neuron]
                    reference_state[neuron] = (voltage, refractory, saturate(previous + current, 32))
            started = time.monotonic()
            _u32_write(regs, 4, 1)
            while True:
                status = _u32_read(regs, 4)
                if status & COMPLETE and not status & BUSY:
                    break
                if time.monotonic() - started > args.timeout:
                    raise TimeoutError(f"tick {step} is still active")
                time.sleep(0.001)
            if status & FAULT:
                raise RuntimeError(f"FPGA reported a fault during tick {step}")
            elapsed = time.monotonic() - started
            raw_state = words[:neurons]
            if args.differential:
                reference_state, expected_spikes = tick(reference_state, rows, args.threshold, args.refractory)
                spiking = set(expected_spikes)
                for neuron, word in enumerate(raw_state):
                    voltage, refractory, pending = reference_state[neuron]
                    expected = ((pending & 0xFFFFFFFF) << 32 | int(neuron in spiking) << 24
                                | refractory << 16 | (voltage & 0xFFFF))
                    if word != expected:
                        raise RuntimeError(
                            f"tick {step}, body {ids[neuron]}: state {word:016x}, expected {expected:016x}"
                        )
            spikes = [
                body
                for body, word in zip(ids, raw_state)
                if word & (1 << 24)
            ]
            if len(spikes) != _u32_read(regs, 44):
                raise RuntimeError(f"DDR state and FPGA spike counter disagree at tick {step}")
            print(json.dumps({"tick": step, "elapsed_seconds": elapsed, "body_ids": spikes}), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image", type=Path)
    parser.add_argument("--stimulus", type=Path, help="JSON array of [tick, body_id, signed Q8.8 current]")
    parser.add_argument("--differential", action="store_true", help="compare every DDR state word with Python")
    parser.add_argument("--ticks", type=int, default=1)
    parser.add_argument("--threshold", type=int, default=256)
    parser.add_argument("--refractory", type=int, default=2)
    parser.add_argument("--timeout", type=float, default=60)
    parser.add_argument("--device", type=Path, default=UDMABUF_DEVICE)
    parser.add_argument("--sysfs", type=Path, default=UDMABUF_SYSFS)
    args = parser.parse_args()
    if not (args.ticks > 0 and math.isfinite(args.timeout) and args.timeout > 0 and -32768 <= args.threshold <= 32767
            and 0 <= args.refractory <= 255):
        parser.error("invalid tick count, timeout, threshold or refractory duration")
    run(args)


if __name__ == "__main__":
    main()
