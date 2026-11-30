# KV260 board-support layer

The [MaleCNS full-image baseline](../../fullbrain/README.md#physical-kv260-result) uses its own build and firmware package. The [archived replay](evidence/malecns-baseline/fullbrain.jsonl) passed three stimulated ticks on KV260 revB with full-state and spike-ID differential checking.

[简体中文](README.zh-CN.md) | [Repository Home](../../README.md)

This directory contains the board-specific support used by the FPGA-FlyBrain Physical Lab track for the **AMD Kria KV260 Vision AI Starter Kit**.

The FlyBrain core remains board-independent. KV260 connector names, Vivado board definitions, JTAG/UART handling, constraints, and later PS/PL runtime integration belong here.

## Current batch

The board-support layer now implements **LAB-HW-00~10**:

- `scripts/check_vivado.tcl` — LAB-HW-00 vendor-toolchain preflight;
- `scripts/detect_target.tcl` — LAB-HW-02 JTAG target discovery;
- `rtl/kv260_marker_top.sv` + `scripts/build_lab03_marker.tcl` — LAB-HW-03 first bitstream;
- `rtl/kv260_blink_core.sv` + `scripts/build_lab04_blink.tcl` — LAB-HW-04 clock/reset/I/O proof;
- `constraints/bank45_gpio.xdc` — reviewed Bank 45 logical-port → K26 package-pin mapping;
- `runtime/ubuntu24_image.json`, `hash_image.py`, and `collect_boot_info.sh` — LAB-HW-05 image/UART evidence helpers;
- `rtl/kv260_loopback_transform.sv` + `scripts/build_lab06_loopback.tcl` — LAB-HW-06 PS↔PL MMIO loopback design;
- `runtime/loopback_mmio.py` — LAB-HW-06 self-checking runtime-host helper;
- `rtl/kv260_neuron_state_store.sv` + `scripts/build_lab07_bram_state.tcl` — LAB-HW-07 1024 × 32-bit synchronous BRAM state store and AXI-BRAM build path;
- `runtime/state_bram_mmio.py` — LAB-HW-07 multi-address/rewrite state-memory checker;
- `fixtures/lab08_four_neuron_replay_v1.json` + `runtime/lab08_replay_reference.py` — LAB-HW-08 frozen Lesson-12 replay fixture and deterministic Python oracle;
- `rtl/kv260_replay_state_store.sv` + `rtl/kv260_small_replay_engine.sv` + `scripts/build_lab08_small_replay.tcl` — LAB-HW-08 shared BRAM + fixed four-neuron PL replay path;
- `tb/kv260_replay_state_store_dualport_tb.sv` — direct same-clock dual-port BRAM contract regression;
- `scripts/check_kv260_rtl_static.sh` — maintainer/CI Verilator + Yosys static gate for KV260 teaching RTL;
- `runtime/small_replay_mmio.py` — LAB-HW-08 fixed-address differential runtime checker;
- `runtime/ddr_integrity.py` — LAB-HW-09 fixed 64 MiB OS-managed external-memory integrity checker and host-path timing observer;
- `runtime/udmabuf_source.json` + `runtime/preflight_udmabuf.py` — LAB-HW-09→10 pinned u-dma-buf source identity plus Ubuntu/runtime prerequisite checker;
- `scripts/build_lab10_axi_cdma.tcl` + `runtime/axi_cdma_benchmark.py` — LAB-HW-10 AXI CDMA → `S_AXI_HP0_FPD` DDR build contract and end-to-end benchmark checker;
- `scripts/program_bitstream.tcl` — shared direct-JTAG programming helper (used for pre-Linux LAB-HW-03/04);
- `scripts/package_xmutil_app.py` — packages Vivado `.bit` files into `.bit.bin` + `.dtbo` (`fpga_full` / `afi0` / `clocking0`) + `shell.json` + `install_on_kv260.sh` for Ubuntu 24.04 `xmutil loadapp` (used for LAB-HW-06/07/08/10);
- `evidence/manifest.example.json` — T-HW-011 evidence checklist/template.

LAB-HW-10 now implements a teaching PL→DDR AXI CDMA measurement path with a u-dma-buf/O_SYNC buffer contract and two fixed transaction patterns. It remains a board-specific benchmark harness and does not freeze the formal DDR-backed synapse store, production host interface, coherent DMA API, or peak-DDR performance claim.

## Authoring baseline and physical verification status

The current lab suite uses **Vivado 2026.1** as the baseline toolchain. On **2026-11-29**, a full real-KV260 physical verification run (`boards/kv260/evidence/run-2026-11-29/`) passed **LAB-HW-00~10** on `ZynqMP KV260 revB` (`SMK-K26-XCL2G`, `Ubuntu 24.04.2 LTS`, `6.8.0-1015-xilinx aarch64`, `Vivado 2026.1`):

- **LAB-HW-00 / 02 / 03 / 04**: `check_vivado.tcl`, `detect_target.tcl`, `LAB-HW-03` clockless build + JTAG program, and `LAB-HW-04` clocked build (`+8.762 ns` setup / `+0.066 ns` hold) + U-Boot JTAG program all passed.
- **LAB-HW-05**: Ubuntu Server 24.04 LTS booted cleanly over UART/SSH (`K26-BootFW-01.02`, `k26-starter-kits` active initially).
- **LAB-HW-06 / 07 / 08 (via `xmutil loadapp` DFX overlay)**: `loopback_mmio.py` (`SAMPLE_COUNT=12`), `state_bram_mmio.py` (`CHECKED_READS=14`), and `small_replay_mmio.py` (`OBSERVED_SPIKES=0,1,2,3`, `DIFFERENTIAL=PASS`) all passed with positive Vivado timing slacks.
- **LAB-HW-09**: `ddr_integrity.py --physical` passed `64 MiB` SHA-256 verification (`HOST_PATH_WRITE_MIB_PER_S=3271.077`, `HOST_PATH_READ_MIB_PER_S=1825.483`).
- **LAB-HW-10**: `u-dma-buf v5.5.0` (`4 MiB` at `0x44c00000`, `sync_mode=1`) and `axi_cdma_benchmark.py --physical` passed `INTEGRITY=PASS` and `MEASUREMENT_STABLE=1` via `flybrain-lab10` (`contiguous` `1046.051` / `1044.740 MiB/s` vs `scattered` `4.356` / `4.352 MiB/s`, `240.08×` end-to-end median ratio).

Two hardware-verified rules govern runtime deployment on KV260 Ubuntu 24.04:
1. **Use `package_xmutil_app.py` + `xmutil loadapp` for LAB-HW-06/07/08/10** while Linux is running (`program_bitstream.tcl` over bare JTAG is for pre-Linux LAB-HW-03/04; on running Ubuntu 24.04, bare JTAG disrupts `k26-starter-kits` or leaves `pl0_ref` `enable_count=0` and PS-PL isolation closed, while raw configfs writes trigger a kernel BUG in `cma_heap_attach`).
2. **Use aligned 32-bit `ctypes.c_uint32.from_buffer` MMIO accesses on ARM64 `/dev/mem` (`O_SYNC`)** rather than `struct.pack_into` / `struct.unpack_from` (which can emit byte-wise accesses that break `HAS_WSTRB=0` AXI4-Lite slaves such as `axi_cdma` and cause `CDMASR=0x00005012` `DMAIntErr`).

Cloud CI validates notebook/helper/RTL/runtime/build contracts only and is not a substitute for local Vivado or KV260 hardware runs. The serialized DDR [fullbrain baseline](../../fullbrain/README.md) passes 3-tick numerical parity for MaleCNS v1.0 on KV260, while scalable on-chip/burst/pipelined/closed-loop modules under `MOD-001~014` remain open next-phase work.

## LAB-HW-00

From a shell where Vivado is available:

```bash
vivado -mode batch -nojournal \
  -log lab-hw-00-vivado-preflight.log \
  -source boards/kv260/scripts/check_vivado.tcl
```

The script exits non-zero when:

- Vivado does not match the `2026.1` tested baseline; or
- no installed board part contains `kv260`.

Cable-driver installation is an OS/vendor setup step. Physical cable operation is first proven by LAB-HW-02 target discovery.

## LAB-HW-02

With the KV260 correctly powered and J4 connected to the development host:

```bash
vivado -mode batch -nojournal \
  -log lab-hw-02-target-detection.log \
  -source boards/kv260/scripts/detect_target.tcl
```

The script exits non-zero when the local hardware server cannot be reached, no hardware target can be opened, or no XCK26 FPGA device is discovered. A PS debug object such as `arm_dap_1` does not satisfy the KV260 FPGA-device oracle by itself.

## Evidence boundary

These scripts print machine-searchable `KEY=VALUE` lines so saved logs can later feed an evidence manifest. They do not claim algorithm correctness, bitstream correctness, or a board pass by themselves.


## LAB-HW-03

Build:

```bash
vivado -mode batch -nojournal \
  -log lab-hw-03-build.log \
  -source boards/kv260/scripts/build_lab03_marker.tcl
```

Program:

```bash
vivado -mode batch -nojournal \
  -log lab-hw-03-program.log \
  -source boards/kv260/scripts/program_bitstream.tcl \
  -tclargs build/kv260/lab-hw-03/kv260_marker_top.bit
```

The marker is deliberately clockless: `bank45_gpio[4:0] = 5'b10101`. The build writes DRC/timing/resource reports and must print `TIMING_CHECK=NOT_APPLICABLE_CLOCKLESS`; it does not claim timing closure for a design with no clocked timing path.

## LAB-HW-04

Build:

```bash
vivado -mode batch -nojournal \
  -log lab-hw-04-build.log \
  -source boards/kv260/scripts/build_lab04_blink.tcl
```

Program:

```bash
vivado -mode batch -nojournal \
  -log lab-hw-04-program.log \
  -source boards/kv260/scripts/program_bitstream.tcl \
  -tclargs build/kv260/lab-hw-04/kv260_blink.bit
```

Clock/reset contract:

- clock: PS `pl_clk0` (nominal 100 MHz; active once PS boot firmware/FSBL initializes the PS clocking subsystem, including on Linux runtime boots from LAB-HW-05 onward);
- unused PS master interfaces disabled in Vivado BD (`CONFIG.PSU__USE__M_AXI_GP0 {0}` and `CONFIG.PSU__USE__M_AXI_GP1 {0}`) so `validate_bd_design` has no unconnected HPM clocks;
- platform reset source: PS `pl_resetn0`;
- design-local reset: `proc_sys_reset/peripheral_aresetn` → `kv260_blink_core.resetn`;
- SW2 remains a SOM-level hard reset and is not the module reset wire;
- the build stops at routed implementation, requires real setup/hold timing paths, and rejects negative setup or hold slack before writing the bitstream.

The shared `program_bitstream.tcl` enumerates hardware targets first and requires **exactly one** XCK26 target/device pair. If multiple KV260/XCK26 targets are attached, it fails with `AMBIGUOUS_KV260_FPGA_DEVICE` instead of guessing which board to program.

## LAB-HW-05

Image identity:

```bash
python boards/kv260/runtime/hash_image.py \
  /path/to/iot-limerick-kria-classic-server-2404-classic-24.04-x07-20250423.img.xz
```

The current manifest intentionally has `expected_sha256: null`. A local hash is recorded, but formal image-hash PASS remains blocked until a controlled course download freezes the expected hash.

After Ubuntu boots on the PS, collect evidence with:

```bash
bash boards/kv260/runtime/collect_boot_info.sh
```

The main Lab path observes boot firmware first; firmware update/recovery is a documented troubleshooting branch, not an unrecorded default action.

## LAB-HW-06

Build the dedicated loopback bitstream on the development host:

```bash
vivado -mode batch -nojournal \
  -log lab-hw-06-build.log \
  -source boards/kv260/scripts/build_lab06_loopback.tcl
```

With LAB-HW-05 Linux already running, do **not** use bare JTAG `program_bitstream.tcl` (which is for pre-Linux LAB-HW-03/04). Package the `.bit` into an `xmutil` DFX overlay (`.bit.bin` + `.dtbo` enabling `pl0_ref` and `axi:afi0` + `shell.json`) and load it on the runtime host:

```bash
python3 boards/kv260/scripts/package_xmutil_app.py \
  --app-name flybrain-lab06 \
  --bit build/kv260/lab-hw-06/kv260_loopback.bit \
  --out-dir /tmp/flybrain-lab06
# copy /tmp/flybrain-lab06 to the KV260 and run:
sudo bash /tmp/flybrain-lab06/install_on_kv260.sh
```

Frozen hardware path:

- PS `M_AXI_HPM0_FPD` → AXI SmartConnect → dual-channel AXI GPIO;
- AXI GPIO base: `0xA0010000`;
- Channel 1 `GPIO_DATA`: `+0x0000`, 32-bit host write;
- Channel 2 `GPIO2_DATA`: `+0x0008`, 32-bit host read;
- PL operation: `read = (write + 1) mod 2^32`.

The address follows AMD/Xilinx's K26 `base_gpio_bram` reference design. AXI GPIO is a teaching adapter; learners are not asked to implement an AXI slave in this Lab.

Host-side oracle without hardware:

```bash
python boards/kv260/runtime/loopback_mmio.py --dry-run
```

Physical runtime-host check on PS/Linux:

```bash
sudo python3 /tmp/loopback_mmio.py \
  --json-out /tmp/lab-hw-06-trace.json
```

The physical helper maps only the frozen `0xA0010000` region and intentionally has no arbitrary `--base` option. If Ubuntu policy rejects the `/dev/mem` mapping, retain the failure evidence and keep T-HW-006 blocked; do not weaken system security to force a PASS. The long-term MOD-010 software stack may later use UIO, XRT, a driver, or another supported transport without changing the semantic contract.

## LAB-HW-07

Native state-store semantics can be checked without Vivado:

```bash
iverilog -g2012 \
  -s kv260_neuron_state_store_tb \
  -o /tmp/lab07_state \
  boards/kv260/rtl/kv260_neuron_state_store.sv \
  boards/kv260/tb/kv260_neuron_state_store_tb.sv
vvp /tmp/lab07_state
```

Build the KV260 bitstream:

```bash
vivado -mode batch -nojournal \
  -log lab-hw-07-build.log \
  -source boards/kv260/scripts/build_lab07_bram_state.tcl
```

Frozen memory geometry:

- `1024 × 32-bit` state words;
- `4096` bytes / 4 KiB;
- PS-visible base `0xA0000000`;
- word `i` lives at byte offset `4*i`;
- PS `M_AXI_HPM0_FPD` → SmartConnect → AXI BRAM Controller → `kv260_neuron_state_store`;
- synchronous native read, read-first on same-cycle read/write;
- at least one RAMB18/RAMB36 primitive required before bitstream generation.

Host oracle without physical hardware:

```bash
python boards/kv260/runtime/state_bram_mmio.py --dry-run
```

Package and load `flybrain-lab07` via `package_xmutil_app.py` and `install_on_kv260.sh`, then run on PS/Linux (the helper uses aligned 32-bit `ctypes.c_uint32` MMIO accesses):

```bash
sudo python3 /tmp/state_bram_mmio.py \
  --json-out /tmp/lab-hw-07-trace.json
```

The checker writes separated low/middle/high addresses, reads them back, rewrites selected locations, and verifies that untouched locations keep their state. As in LAB-HW-06, `/dev/mem` is a fixed teaching transport. If Ubuntu policy rejects the mapping, retain the evidence and keep T-HW-007 blocked rather than weakening system security.

## LAB-HW-08

The replay source of truth is:

`fixtures/lab08_four_neuron_replay_v1.json`

Generate the deterministic Python oracle:

```bash
python boards/kv260/runtime/lab08_replay_reference.py \
  --fixture boards/kv260/fixtures/lab08_four_neuron_replay_v1.json
```

The LAB-HW-08 shared store intentionally uses a same-clock two-port BRAM inference pattern. Port A is host-visible; Port B belongs to the replay engine while `busy=1`. Same-address concurrent cross-port writes are outside the teaching contract. A direct regression checks independent cross-port visibility, full-word-only Port-A writes, and same-clock different-address concurrent writes.

Maintainers can also run the KV260 static gate with OSS tools:

```bash
bash scripts/check_kv260_rtl_static.sh
```

The script uses narrow documented Verilator waivers for intentionally ignored address bits and the dual-process BRAM inference, while Yosys still runs `hierarchy -check; proc; opt; check` on all six KV260 teaching RTL modules.

Run the open-source PL replay simulation:

```bash
iverilog -g2012 \
  -s kv260_small_replay_engine_tb \
  -o /tmp/lab08_replay \
  boards/kv260/rtl/kv260_replay_state_store.sv \
  boards/kv260/rtl/kv260_small_replay_engine.sv \
  boards/kv260/tb/kv260_small_replay_engine_tb.sv
vvp /tmp/lab08_replay
```

Build:

```bash
vivado -mode batch -nojournal \
  -log lab-hw-08-build.log \
  -source boards/kv260/scripts/build_lab08_small_replay.tcl
```

The fixed replay path uses:

- `0xA0000000`: 4 KiB shared state/trace BRAM;
- `0xA0010000`: dual-channel AXI GPIO control/status;
- control bit 0: start;
- status bit 0: busy, bit 1: done, bit 2: engine error;
- status bits 7:4: spike count;
- status bits 15:8: weighted-event count.

The host must not access the shared BRAM while `busy=1`. This deliberately avoids adding concurrent BRAM arbitration to the Lab.

Dry-run the differential checker:

```bash
python boards/kv260/runtime/small_replay_mmio.py \
  --fixture boards/kv260/fixtures/lab08_four_neuron_replay_v1.json \
  --dry-run
```

Package and load `flybrain-lab08` via `package_xmutil_app.py` and `install_on_kv260.sh`, then copy the fixture plus `small_replay_mmio.py` and `lab08_replay_reference.py` to PS/Linux and run the same checker with sudo. A physical T-HW-008 PASS requires real-board differential evidence; CI success is not a substitute.

## LAB-HW-09

LAB-HW-09 deliberately needs no new PL bitstream. It validates the K26 external system-memory substrate from PS/Linux while keeping Linux in control of memory ownership.

Dry-run the integrity oracle on any host:

```bash
python boards/kv260/runtime/ddr_integrity.py \
  --dry-run \
  --json-out /tmp/lab-hw-09-dry-run.json
```

Prove that corruption blocks performance output:

```bash
python boards/kv260/runtime/ddr_integrity.py \
  --dry-run \
  --inject-corruption-for-test
```

Physical KV260 run:

```bash
python3 /tmp/ddr_integrity.py \
  --physical \
  --json-out /tmp/lab-hw-09-trace.json
```

Physical mode freezes:

- 64 MiB OS-managed anonymous mapping;
- 1 MiB contiguous chunks;
- deterministic SHAKE256 chunk-index payload;
- prefault before timed payload copies;
- byte-for-byte readback plus expected/observed SHA-256;
- performance output only after integrity PASS;
- board/kernel/OS/memory snapshot;
- host-path write/read elapsed time and MiB/s observations.

The reported MiB/s values are not peak DDR or PL/AXI bandwidth. LAB-HW-10 owns the first PL→DDR AXI/burst measurement.

## LAB-HW-10

Before build/program/measurement, complete the independent Ubuntu/u-dma-buf prerequisite in `docs/*/KV260_UDMABUF_SETUP.md`.

Checker self-test on the development host:

```bash
python boards/kv260/runtime/preflight_udmabuf.py --dry-run
```

Physical prerequisite on the KV260 runtime host:

```bash
sudo python3 /tmp/preflight_udmabuf.py \
  --physical \
  --json-out /tmp/lab-hw-10-udmabuf-preflight.json
```

Do not continue to the DMA benchmark unless this ends in `STATUS=PASS`.


Build the AXI CDMA teaching bitstream:

```bash
vivado -mode batch -nojournal \
  -log lab-hw-10-build.log \
  -source boards/kv260/scripts/build_lab10_axi_cdma.tcl
```

Expected bitstream:

`build/kv260/lab-hw-10/kv260_axi_cdma_benchmark.bit`

The frozen teaching path is:

- control: PS `M_AXI_HPM0_FPD` → AXI CDMA `S_AXI_LITE` at `0xA0020000`;
- data: AXI CDMA `M_AXI`, 128-bit, max burst 64 → non-coherent PS `S_AXI_HP0_FPD` → DDR;
- physical buffer: course-approved `/dev/udmabuf0`, at least 2 MiB, opened with `O_SYNC`;
- payload: 256 KiB;
- contiguous: one 256 KiB request;
- small/scattered: 1024 × 256-byte requests in a frozen permutation;
- two batches per pattern, each with 5 warm-ups + 20 measured repetitions;
- both pattern medians must reproduce within 10%;
- integrity failure or unstable measurement blocks the performance conclusion.

Dry-run:

```bash
python boards/kv260/runtime/axi_cdma_benchmark.py \
  --dry-run \
  --json-out /tmp/lab-hw-10-dry-run.json
```

Package and load the overlay with `package_xmutil_app.py` (`--app-name flybrain-lab10`) and `install_on_kv260.sh` (so `fpga_full`, `afi0` `<4 0>, <5 0>, <14 0x200>`, and `clocking0` `pl0_ref` are configured cleanly), then run the benchmark with root access and aligned 32-bit `ctypes.c_uint32` MMIO control:

```bash
sudo python3 /tmp/axi_cdma_benchmark.py \
  --physical \
  --json-out /tmp/lab-hw-10-trace.json
```

The reported ratio is an end-to-end software-controlled DMA workload observation. It is not a peak-DDR specification measurement.
