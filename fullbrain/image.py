"""Build the DDR image from normalized connectome CSV tables."""

import argparse
from array import array
import csv
import hashlib
import json
from pathlib import Path
import struct
import sys


def pack(neurons: Path, edges: Path, output: Path) -> None:
    with neurons.open(newline="") as table:
        ids = sorted(int(row["neuron_id"]) for row in csv.DictReader(table))
    if not ids or len(ids) > 0xFFFFFFFF or ids[0] < 0 or len(set(ids)) != len(ids):
        raise ValueError("expected unique nonnegative neuron IDs and a nonempty table")
    dense = {neuron: index for index, neuron in enumerate(ids)}

    # Stream the CSV twice and use packed arrays, so millions of records do
    # not require millions of Python objects.
    counts = array("I", [0]) * len(ids)
    with edges.open(newline="") as table:
        for row in csv.DictReader(table):
            counts[dense[int(row["source_id"])]] += 1
    offsets = array("I")
    edge_count = 0
    for count in counts:
        offsets.append(edge_count)
        edge_count += count
    if edge_count > 0xFFFFFFFF:
        raise ValueError("CSR exceeds the 32-bit edge index limit")

    records = array("Q", [0]) * edge_count
    cursors = offsets[:]
    with edges.open(newline="") as table:
        for row in csv.DictReader(table):
            source = dense[int(row["source_id"])]
            target = dense[int(row["target_id"])]
            weight = int(row["weight_q8_8"])
            if not -32768 <= weight <= 32767:
                raise ValueError(f"weight out of signed Q8.8 range at edge word {cursors[source]}")
            records[cursors[source]] = target | ((weight & 0xFFFF) << 32)
            cursors[source] += 1

    if sys.byteorder != "little":
        records.byteswap()
    write_image(output, ids, offsets, counts, records)


def write_image(output, ids, offsets, counts, records, provenance=None):
    output.mkdir()
    with (output / "index.bin").open("wb") as handle:
        for offset, count in zip(offsets, counts):
            handle.write(struct.pack("<II", offset, count))
    with (output / "edges.bin").open("wb") as handle:
        records.tofile(handle)
    (output / "neuron_ids.json").write_text(json.dumps(ids) + "\n", encoding="utf-8")
    files = {}
    for name in ("index.bin", "edges.bin", "neuron_ids.json"):
        path = output / name
        with path.open("rb") as handle:
            files[name] = {"bytes": path.stat().st_size, "sha256": hashlib.file_digest(handle, "sha256").hexdigest()}
    manifest = {
        "format": "flybrain-ddr-v1",
        "neurons": len(ids),
        "edges": len(records),
        "state_bytes": len(ids) * 8,
        "files": files,
    }
    if provenance is not None:
        manifest["provenance"] = provenance
    (output / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    for argument in ("neurons", "edges", "output"):
        parser.add_argument(argument, type=Path)
    args = parser.parse_args()
    pack(args.neurons, args.edges, args.output)


if __name__ == "__main__":
    main()
