# KV260 板级支持层 / KV260 Board-Support Layer

[MaleCNS 全镜像基线](../../fullbrain/README.md#physical-kv260-result)有独立的构建入口和固件包。[存档的实板重放](evidence/malecns-baseline/fullbrain.jsonl)在 KV260 revB 上通过了三个有刺激时间步的逐状态字与逐脉冲编号差分。

[English](README.md) | [返回中文主页](../../README.zh-CN.md)

本目录存放 **AMD Kria KV260 Vision AI Starter Kit** 实体实验路径（Physical Lab Track）所需的板卡专用支持文件。

FlyBrain 核心算法模块与具体开发板解耦。KV260 物理接口命名、Vivado 板卡预设、JTAG/UART 操作、约束文件（XDC）以及 PS/PL 运行时脚本均集中在本目录维护。

## 当前覆盖范围

本板级支持层目前实现 **LAB-HW-00~10**：

- `scripts/check_vivado.tcl` — LAB-HW-00 Vivado 2026.1 与 KV260 板卡支持包预检；
- `scripts/detect_target.tcl` — LAB-HW-02 JTAG 硬件目标与 XCK26 芯片发现；
- `rtl/kv260_marker_top.sv` + `scripts/build_lab03_marker.tcl` — LAB-HW-03 无时钟静态标记比特流（`bank45_gpio = 5'b10101`）；
- `rtl/kv260_blink_core.sv` + `scripts/build_lab04_blink.tcl` — LAB-HW-04 `pl_clk0`/`pl_resetn0`/Bank 45 I/O 硬件证明（需配合禁用未使用的 `M_AXI_GP0/GP1`）；
- `constraints/bank45_gpio.xdc` — Bank 45 逻辑端口 → K26 SOM 封装引脚映射；
- `runtime/ubuntu24_image.json`、`hash_image.py`、`collect_boot_info.sh` — LAB-HW-05 系统镜像校验与启动信息收集脚本；
- `rtl/kv260_loopback_transform.sv` + `scripts/build_lab06_loopback.tcl` + `runtime/loopback_mmio.py` — LAB-HW-06 PS↔PL MMIO 回环与自检脚本（`0xA0010000`）；
- `rtl/kv260_neuron_state_store.sv` + `scripts/build_lab07_bram_state.tcl` + `runtime/state_bram_mmio.py` — LAB-HW-07 `1024 × 32-bit` 同步 BRAM 状态存储与 AXI-BRAM 构建脚本（`0xA0000000`）；
- `fixtures/lab08_four_neuron_replay_v1.json` + `runtime/lab08_replay_reference.py` + `rtl/kv260_replay_state_store.sv` + `rtl/kv260_small_replay_engine.sv` + `scripts/build_lab08_small_replay.tcl` + `runtime/small_replay_mmio.py` — LAB-HW-08 冻结四神经元重放夹具、Python 参考真值、双端口 BRAM 引擎与差分检查脚本；
- `tb/kv260_replay_state_store_dualport_tb.sv` 与 `scripts/check_kv260_rtl_static.sh` — 同钟双端口 BRAM 仿真回归与 Verilator/Yosys 静态门禁；
- `runtime/ddr_integrity.py` — LAB-HW-09 64 MiB OS 管理外部内存完整性校验与宿主带宽观测脚本；
- `runtime/udmabuf_source.json` + `runtime/preflight_udmabuf.py` — LAB-HW-09→10 `u-dma-buf` 版本锁定与运行时前置检查；
- `scripts/build_lab10_axi_cdma.tcl` + `runtime/axi_cdma_benchmark.py` — LAB-HW-10 AXI CDMA → `S_AXI_HP0_FPD` DDR 构建脚本与端到端基准检查；
- `scripts/program_bitstream.tcl` — 共享 JTAG 直接烧录脚本（适用于 Ubuntu 启动前的 LAB-HW-03/04，严格要求唯一 XCK26 目标）；
- `scripts/package_xmutil_app.py` — 将 Vivado `.bit` 打包为 Ubuntu 24.04 `xmutil` / `dfx-mgr` 固件包（`.bit.bin` + 含 `fpga_full`/`afi0`/`clocking0` 的 `.dtbo` + `shell.json` + `install_on_kv260.sh`），用于 LAB-HW-06/07/08/10；
- `evidence/manifest.example.json` — T-HW-011 硬件实测证据模板。

## 工具链基线与真板实测状态

- **工具链基线**：**Vivado 2026.1**（`check_vivado.tcl` 会严格核对版本号与 `kv260` 板卡支持包）。
- **真板全量实测 PASS（2026-11-29）**：已在 `ZynqMP KV260 revB`（`SMK-K26-XCL2G`，`Ubuntu 24.04.2 LTS`，`6.8.0-1015-xilinx aarch64`）上完成 **LAB-HW-00~10** 实体开发板实测（日志归档于 `boards/kv260/evidence/run-2026-11-29/`）：
  - **LAB-HW-00/02/03/04**：`check_vivado.tcl`、`detect_target.tcl`、`LAB-HW-03` 无时钟比特流构建与 JTAG 烧录、`LAB-HW-04` 时钟核构建（setup `+8.762 ns` / hold `+0.066 ns`）与 U-Boot 阶段 JTAG 烧录全部 `PASS`；
  - **LAB-HW-05**：Ubuntu 24.04.2 经 UART/SSH 正常启动（`K26-BootFW-01.02`，初始默认加载 `k26-starter-kits`）；
  - **LAB-HW-06/07/08（通过 `xmutil loadapp` DFX 叠加层加载）**：`loopback_mmio.py`（`SAMPLE_COUNT=12`）、`state_bram_mmio.py`（`CHECKED_READS=14`）与 `small_replay_mmio.py`（`OBSERVED_SPIKES=0,1,2,3`，`DIFFERENTIAL=PASS`）全部实板 `PASS`；
  - **LAB-HW-09**：`ddr_integrity.py --physical` 完成 `64 MiB` SHA-256 核验（写 `3271.077 MiB/s`、读 `1825.483 MiB/s`，`INTEGRITY=PASS`）；
  - **LAB-HW-10**：`u-dma-buf v5.5.0`（`4 MiB @ 0x44c00000`，`sync_mode=1`）与 `axi_cdma_benchmark.py --physical`（经 `flybrain-lab10`）通过 `INTEGRITY=PASS` 与两批 `≤10%` 稳定性门禁：连续搬运 `1046.051` / `1044.740 MiB/s`（~239 µs），分散搬运 `4.356` / `4.352 MiB/s`（~57.4 ms），端到端中位数时间比 `240.08×`。
- **边界声明**：云端 CI 仅验证结构、RTL 静态/仿真与 Python 运行时合约，不替代真实 KV260 硬件实测；基于串行 DDR 事务的 [MaleCNS 全脑基线](../../fullbrain/README.md) 已通过 3 个有刺激时间步真板差分，而面向片上缓存、突发预取与闭环吞吐的可扩展 `MOD-001~014` 模块仍属下一阶段工作。

## 关键设计约束备忘

1. **PS/PL 时钟与主接口清理（LAB-HW-04/06/07/08/10）**：KV260 板级预设默认同时启用 `M_AXI_GP0` 与 `M_AXI_GP1`。在 LAB-HW-04 中必须将两者均设为 `0`；在 LAB-HW-06/07/08/10 中仅启用 `M_AXI_GP0 {1}` 且显式禁用 `M_AXI_GP1 {0}`，否则 Vivado `validate_bd_design` 会因悬空时钟报错（`BD 41-758`）。
2. **KV260 Ubuntu 24.04 在线 PL 加载规范（LAB-HW-06/07/08/10）**：Linux 运行态下**不得**直接 JTAG 覆盖写 PL 或直接向 `fpga_full` configfs 写入 `.bit.bin`——前者会打断 `k26-starter-kits`（触发 `mmc1` 超时）或令 `pl0_ref` 保持 `enable_count=0` 与 PS-PL 隔离关闭，后者在 `6.8.0-1015-xilinx` 内核会触发 `cma_heap_attach` kernel BUG。请统一用 `scripts/package_xmutil_app.py` 打包并通过 `install_on_kv260.sh` / `sudo xmutil loadapp` 加载。
3. **ARM64 `/dev/mem` 必须单次 32 位对齐写入（LAB-HW-06/07/08/10）**：所有 `/dev/mem`（`O_SYNC`）运行时脚本已统一改用 `ctypes.c_uint32.from_buffer`，避免 `struct.pack_into` 发出按字节拆分的写事务——该现象会导致 `HAS_WSTRB=0` 的 `axi_cdma` 在写 `BTT` 时误触发 `CDMASR=0x00005012`（`DMAIntErr`）。
4. **自定义 BRAM 接口类型（LAB-HW-07/08）**：`kv260_neuron_state_store` 与 `kv260_replay_state_store` 的 `X_INTERFACE_PARAMETER` 需声明 `MASTER_TYPE BRAM_CTRL`，以消除 Vivado 与 `axi_bram_ctrl` 对接时的 `[BD 41-237]` 参数告警。
5. **教学静态检查与运行时安全边界**：
   ```bash
   ./scripts/check_kv260_rtl_static.sh
   ```
   物理板运行时若涉及 `/dev/mem` 或 `/dev/udmabuf0`，脚本强制校验页对齐偏移并锁定教学基址；若目标 Ubuntu 内核安全策略拒绝访问，必须保留失败证据并保持对应 `T-HW-*` 为阻塞状态，不得削弱系统安全配置以换取通过。
