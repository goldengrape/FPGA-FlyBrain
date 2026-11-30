"""Convert the official MaleCNS v1.0 Feather release into a DDR image."""

import argparse
import hashlib
from pathlib import Path

import numpy as np
import pyarrow as pa
from pyarrow import feather

from fullbrain.image import write_image

RELEASE = "https://storage.googleapis.com/flyem-male-cns/v1.0/connectome-data/flat-connectome"
ANNOTATIONS = "body-annotations-male-cns-v1.0-minconf-0.5.feather"
TRANSMITTERS = "body-neurotransmitters-male-cns-v1.0.feather"
CONNECTIVITY = "connectome-weights-male-cns-v1.0-minconf-0.5.feather"
SIGN = {"acetylcholine": 1, "gaba": -1, "glutamate": -1, "histamine": -1}


def convert(source: Path, output: Path, gain: int, bodies: set[int] | None = None):
    annotations = feather.read_table(source / ANNOTATIONS, columns=["bodyId", "superclass"])
    all_ids = sorted(
        body for body, group in zip(annotations["bodyId"].to_pylist(), annotations["superclass"].to_pylist())
        if group is not None
    )
    if len(all_ids) != 166_700 or len(set(all_ids)) != len(all_ids):
        raise ValueError("expected 166,700 distinct superclass-annotated MaleCNS v1.0 bodies")
    if bodies is not None and (not bodies or not bodies.issubset(all_ids)):
        raise ValueError("subset must contain annotated MaleCNS body IDs")
    ids = all_ids if bodies is None else [body for body in all_ids if body in bodies]
    id_array = np.asarray(ids, dtype=np.int64)
    transmitters = feather.read_table(source / TRANSMITTERS, columns=["body", "consensus_nt"])
    selected = set(ids)
    body_sign = {
        body: SIGN.get(nt, 0)
        for body, nt in zip(transmitters["body"].to_pylist(), transmitters["consensus_nt"].to_pylist())
        if body in selected
    }
    polarity = np.array([body_sign.get(body, 0) for body in ids], dtype=np.int64)
    sources = []
    edges = []
    counts = np.zeros(len(ids), dtype=np.int64)
    zero_weight_edges = 0
    with pa.memory_map(str(source / CONNECTIVITY)) as handle:
        reader = pa.ipc.open_file(handle)
        for batch_id in range(reader.num_record_batches):
            batch = reader.get_batch(batch_id)
            pre, post, count = (batch[name].to_numpy() for name in ("body_pre", "body_post", "weight"))
            src = np.minimum(np.searchsorted(id_array, pre), len(ids) - 1)
            dst = np.minimum(np.searchsorted(id_array, post), len(ids) - 1)
            keep = (id_array[src] == pre) & (id_array[dst] == post)
            src, dst = src[keep], dst[keep]
            weight = np.clip(count[keep].astype(np.int64) * gain * polarity[src], -32768, 32767)
            zero_weight_edges += int(np.count_nonzero(weight == 0))
            counts += np.bincount(src, minlength=len(ids))
            sources.append(src.astype(np.uint32))
            edges.append(dst.astype(np.uint64) | ((weight.astype(np.uint64) & 0xFFFF) << 32))
    if counts.sum() > 0xFFFFFFFF:
        raise ValueError("CSR exceeds the 32-bit edge index limit")
    # Preserve official row order within each source ID.
    order = np.argsort(np.concatenate(sources), kind="stable")
    records = np.concatenate(edges)[order].astype("<u8", copy=False)
    offsets = counts.cumsum() - counts
    inputs = {}
    for name in (ANNOTATIONS, TRANSMITTERS, CONNECTIVITY):
        with (source / name).open("rb") as handle:
            inputs[name] = {"url": f"{RELEASE}/{name}", "sha256": hashlib.file_digest(handle, "sha256").hexdigest()}
    write_image(output, ids, offsets, counts, records, {
        "dataset": "MaleCNS v1.0",
        "population": "superclass-annotated induced graph" if bodies is None else "explicit induced subset",
        "inputs": inputs,
        "q8_8_per_synapse": gain,
        "consensus_nt_polarity": SIGN,
        "other_or_missing_nt_polarity": 0,
        "zero_weight_edges": zero_weight_edges,
    })


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="directory containing the official release Feather files")
    parser.add_argument("output", type=Path)
    parser.add_argument("--gain", type=int, default=16, help="integer Q8.8 units per synapse")
    parser.add_argument("--bodies", type=Path, help="subset file with one body ID per line")
    args = parser.parse_args()
    if not 1 <= args.gain <= 32767:
        parser.error("--gain must be within 1..32767")
    bodies = {int(line) for line in args.bodies.read_text().splitlines()} if args.bodies else None
    convert(args.source, args.output, args.gain, bodies)


if __name__ == "__main__":
    main()
