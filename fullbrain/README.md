# DDR-backed FlyBrain baseline

The engine executes one synchronous tick per start handshake. The host initializes the state area to zero and can add signed external current to the accumulator between ticks. Phase one visits every neuron in dense ID order. It atomically consumes the input accumulator, updates the membrane, and emits spikes in ascending ID order. Phase two traverses the CSR rows of spiking neurons and accumulates their signed contributions for the following tick. The write acknowledgement completes before another transaction begins.

The membrane and weights are signed Q8.8. The accumulator is signed 32-bit with saturation after each addition. For a neuron outside its refractory interval, the candidate is the saturated 16-bit value of `v - (v >>> 3) + current`. A candidate at or above threshold spikes, resets to zero and loads the configured refractory count. A refractory neuron holds zero, decrements its count and discards the current. Threshold and refractory length are global MVP parameters.

All image words are 64-bit little-endian. Dense IDs are assigned by ascending numeric source identifier.

| Region | Bits | Meaning |
| --- | --- | --- |
| State | 15:0, 23:16, 24, 63:32 | signed voltage, refractory count, spike, signed pending current |
| CSR index | 31:0, 63:32 | first edge word index and edge count |
| CSR edge | 31:0, 47:32 | dense target and signed weight |

Reserved bits are zero. Base addresses are 64-bit byte addresses aligned to eight bytes. The host supplies disjoint regions and the exact sizes from the manifest. It must keep the active memory regions and configuration stable while the engine owns them. A bus error or malformed row/target terminates the tick with a fault. State may be partially updated after a fault, so the host must reload a checkpoint or reset the image before replay.

`python3 -m fullbrain.image neurons.csv edges.csv output_directory` builds the DDR CSR sections and ID map from normalized CSVs. Headers are `neuron_id` and `source_id,target_id,weight_q8_8`. The last column contains already-signed, quantized integer weights. Normalization must preserve all neurons including isolated ones and explicitly account for neurotransmitter sign, unknown types and the conversion from synapse counts to model weights. Duplicate directed edges are retained in input order. Provide a new output directory.

The RTL exposes a start/configuration port, a backpressure-aware spike stream, and a single outstanding 64-bit memory transaction port. KV260 exposes the control registers at `0xA0030000` through the AXI BRAM controller and sends DDR transactions to `S_AXI_HP0_FPD`. The runtime reads the spike bitmap from the state area and cross-checks the hardware spike count. DDR traffic is serialized in this baseline and throughput depends on the activated CSR rows.

## MaleCNS v1.0

Download the body annotations, body neurotransmitters and connectome weights Feather files from the [official release](https://male-cns.janelia.org/download/). Install NumPy and PyArrow (`uv sync --extra malecns`), then run:

```bash
python -m fullbrain.malecns data/malecns-v1.0 build/malecns/image
```

This selects the 166,700 superclass-annotated bodies and retains all 25,582,938 directed source-target connections between them, including connections whose numerical weights are zero. Pass `--bodies ids.txt` for an induced subset. ACh is positive, GABA, glutamate and histamine are negative, and other or missing consensus labels contribute zero. The default gain is 16 raw Q8.8 units per counted synapse. These are model assumptions about circuit dynamics. The manifest records the assumptions, official input URLs and SHA-256 for all inputs and outputs.

## Build and verify

```bash
vivado -mode batch -source boards/kv260/scripts/build_fullbrain.tcl
python boards/kv260/scripts/package_xmutil_app.py --app-name flybrain-fullbrain \
  --bit build/kv260/fullbrain/kv260_fullbrain.bit --out-dir build/kv260/fullbrain-xmutil
python -m pytest tb/fullbrain
MALECNS_IMAGE=build/malecns/image python -m pytest tb/fullbrain -k malecns
```

The official image test uses about 420 MiB of temporary disk space for its AXI memory fixture. It compares every neuron state word and every emitted spike for three stimulated ticks.

On the Ubuntu board, install the packaged DFX app with `install_on_kv260.sh`. Provide a u-dma-buf 5.5.0 buffer with the LAB-HW-10 `O_SYNC` mapping contract. The full image needs 207,330,704 bytes of contiguous memory inside the low DDR aperture. The board runtime uses aligned 32-bit MMIO register accesses and aligned scalar accesses to the O_SYNC DMA mapping. Bulk Python slice copies can trigger an ARM64 alignment fault on that mapping. Run it from the repository root on KV260:

```bash
sudo python3 -m boards.kv260.runtime.fullbrain_mmio image \
  --ticks 3 --stimulus stimulus.json --differential
```

The stimulus file is a JSON array of `[tick, body_id, signed Q8.8 current]` records. One reproducible first run uses `[[0,10001,512],[0,10002,512],[0,10003,512],[0,10352,512]]`. With `--differential`, every raw DDR state word must match the Python model before the runtime emits the frame.

## Physical KV260 result

The full official image passed three stimulated ticks on a physical KV260 revB running Linux `6.8.0-1015-xilinx`, with PL at 100 MHz and a 208 MiB u-dma-buf 5.5.0 allocation. The runtime compared every 64-bit neuron state word with the fixed-point Python reference before emitting each frame. The retrieved spike body IDs also matched an independent replay from the checked image and stimulus files.

| Tick | Emitted spikes | Host-observed elapsed time |
| --- | ---: | ---: |
| 0 | 4 | 150.624 ms |
| 1 | 37 | 152.647 ms |
| 2 | 638 | 324.720 ms |

Elapsed time spans the host's start write and completion poll. It includes polling delay and excludes image loading, Python differential checks and JSON serialization. This run establishes numerical parity for the stated stimulus. Sustained throughput and burst performance require separate measurements.

The archived [physical evidence](../boards/kv260/evidence/malecns-baseline/) includes the board record, full and subset frames, and the stimulus. The full-image frame log SHA-256 is `7ad490ef3fedcd5d54e493b8ea71948c01948b3d453c8cff041e7645517030b2`.
