# 附录一｜AMD Kria KV260 实体实验速查与十层故障排查指南

第 9 至 11 章集中讲清了综合时序、SoC 双域架构、片上同步读 BRAM 与外部 DDR/AXI 的核心原理；为了不让繁琐的连线命令和硬件排障清单打断正文阅读，本附录把参考开源仓库中 11 套零基础物理实验（`LAB-HW-00` 至 `LAB-HW-10`）的操作骨架、冻结物理参数以及安全排障规范完整集中在此，供手头备有硬件开发板的读者随时对照查阅。

> **实测状态说明**：本附录中的板级 RTL 源码、XDC 引脚约束、Vivado 块设计脚本、`package_xmutil_app.py` 叠加层打包器及 Python 运行时自检脚本均已包含在 `FPGA-FlyBrain` 仓库 `boards/kv260/` 目录下，不仅通过了开源 EDA 静态/仿真门禁，更已于 **2026-11-29** 在实体 **AMD Kria KV260（revB、`SMK-K26-XCL2G`、`Ubuntu 24.04.2 LTS` `6.8.0-1015-xilinx`、`Vivado 2026.1`）** 上完成了 **`LAB-HW-00~10` / `T-HW-001~011` 全流程真板实测并全部 PASS**（原始证据归档于 `boards/kv260/evidence/`）。读者在自己开发板上复现时，仍须如实记录自身开发板版本、boot firmware 与产物哈希。真实全脑基线的实测与复现入口见 A1.6。

## A1.1 最低硬件准备与接口安全边界

开始实体实验前，核对桌上具备以下核心组件并严格遵守电气安全规范：

1. **AMD Kria KV260 Vision AI Starter Kit**（内含 K26 系统模块 SOM、载体卡与散热模组，核心可编程器件型号 `xck26-sfvc784-2LV-c`；**通电运行前必须确认 K26 散热片与风扇模组正确安装到位**，避免满载过热）。
2. **专用直流供电电源**：接入载体卡 **J12** 接口的 **12 V / 3 A** 稳压直流适配器（标准圆口 `5.5 mm` 外径 / `2.5 mm` 内径、**中心正极**；官方套件包装默认不含电源；**禁止把插上 J4 USB 线等同于开发板已供电**）。
3. **USB 数据线**：连接载体卡 **J4**（集成 FTDI 芯片，同时承担 USB 2.0 UART 串口与 JTAG 调试下载）。
4. **microSD 存储卡**：容量不少于 16 GB（UHS-1 或更高），插接载体卡 **J11** 槽，用于承载第 5 至 10 号实验所需的 Ubuntu Server 24.04 LTS 系统镜像（作者基线镜像：`iot-limerick-kria-classic-server-2404-classic-24.04-x07-20250423.img.xz`）。
5. **操作保护**：接触裸露载体卡与接插扩展件前佩戴或落实防静电（ESD）接地措施，**严禁在通电状态下带电插拔 J2 Pmod 扩展接口**。

以下两条板卡硬件边界在实体上板时最容易引起误解：

- **SW2 不是模块局部变量 `rst_n`**：按压载体卡上的 **SW2** 会通过 `POR_B` 触发整个 K26 SOM 的系统级硬复位，不等价于神经元 RTL 模块自身的低有效局部复位信号；设计级局部复位来自 PS 引出 `pl_resetn0` 并经过 `proc_sys_reset` 同步出的 `peripheral_aresetn`。
- **DS34 不是 JTAG 直烧成功主指示灯**：依据 AMD UG1089 定义，SOM 上的 **DS34** 指示灯用于显示处理器系统（PS）已成功加载 PL 设计；当从桌面开发机通过 JTAG 直接向可编程逻辑下载比特流时，必须以开发工具显示的 `xck26` 枚举确认与自身逻辑输出为准。

## A1.2 十一项 KV260 实体实验路径与测试追踪总览（`LAB-HW-00 ~ LAB-HW-10`）

| 实验编号 | 对应追踪 ID | 核心新增操作 | 依赖脚本 / 硬件核心 | 冻结物理契约、前置条件与验收证据 |
|---|---|---|---|---|
| **LAB-HW-00** | 工具预检（前置） | 厂商工具链预检（不上电） | `boards/kv260/scripts/check_vivado.tcl` | 核对开发主机系统（Win 10/11 或 Ubuntu 22.04/24.04）、Vivado 2026.1 候选版、JTAG 驱动与 KV260 板卡支持包（`kv260_som:part0:1.4`）；不用 Yosys 替代 Vivado 实现 |
| **LAB-HW-01** | `T-HW-001` | 实体板卡接口认读（不上电） | （纸面/表格板卡清单） | 识别 K26 SOM、载体卡版本（Rev 1.0/2.0）、J12(12 V 中心正极)、J4(UART/JTAG)、J3(直连 JTAG)、J11(SD)、J10(网口)、J2(Pmod)、SW2、DS34/35/36 |
| **LAB-HW-02** | `T-HW-002` | 通电与 JTAG 目标枚举 | `boards/kv260/scripts/detect_target.tcl` | 接好 J12 电源与 J4 USB 后，Vivado 批处理脚本稳定枚举出 `xck26*` 目标器件并登记清单 |
| **LAB-HW-03** | `T-HW-003` | 首次综合、实现与无时钟比特流 | `kv260_marker_top.sv` + `bank45_gpio.xdc` + `build_lab03_marker.tcl` | 输出 `bank45_gpio[4:0] = 5'b10101`（`J11, J10, K13, F11, A12`，3.3 V HDIO Bank 45 `LVCMOS33`）；报告 `TIMING_CHECK=NOT_APPLICABLE_CLOCKLESS`；对照载体卡原理图确定示波器/外接电阻 LED 测点 |
| **LAB-HW-04** | `T-HW-004` | 时钟、局部复位与静态时序验收 | `kv260_blink_core.sv` + `build_lab04_blink.tcl` | 禁用未用主端口（`PSU__USE__M_AXI_GP0/1 {0}`），接入 PS `pl_clk0`（100 MHz）与 `peripheral_aresetn`，26 位分频驱动 `bank45_gpio[0]`；**关键前置**：PS 未启动时 `pl_clk0` 尚未由固件初始化，本步先验收综合与正时序裕量报告，实体闪烁观察须在已运行 `psu_init` 或完成 `LAB-HW-05` 启动 PS 后执行 |
| **LAB-HW-05** | `T-HW-005` | 独立启动 PS / Ubuntu 24.04 | `boards/kv260/runtime/hash_image.py` | 记录下载镜像本地 SHA-256；配置串口 `115200 8N1` 无流控（Linux 用 `picocom`）；登录后收集 `uname -a`、`xmutil boardid` 与 `xmutil bootfw_status`（若 `bootfw` 与镜像不匹配，按官方维护流程以 `sudo xmutil bootfw_update` 升级再重启）；关机执行 `sudo shutdown -h now` |
| **LAB-HW-06** | `T-HW-006` | 软件主机 ↔ 可编程逻辑环回 | `kv260_loopback_transform.sv` + `loopback_mmio.py` + `build_lab06_loopback.tcl` + `package_xmutil_app.py` | 经 `package_xmutil_app.py` 生成 `.bit.bin` + `.dtbo` 并由 `sudo xmutil loadapp` 加载（勿在 Linux 运行态裸写 JTAG）；`loopback_mmio.py` 通过 `ctypes.c_uint32` 对齐访问 `0xA0010000`（`+0x0`/`+0x8`），核对 `(write + 1) mod 2^32`（实板 `SAMPLE_COUNT=12`） |
| **LAB-HW-07** | `T-HW-007` | 片上同步读 BRAM 状态存储 | `kv260_neuron_state_store.sv` + `state_bram_mmio.py` + `build_lab07_bram_state.tcl` + `package_xmutil_app.py` | 经 `xmutil loadapp` 加载，映射 `0xA0000000` 起 4 KiB（`1024×32-bit` 同步先读后写，仅允许 32 位全字写 `bram_we=4'hf`）；资源报告含 `RAMB18/RAMB36` 原语；脚本检验高/中/低地址读写及邻居保护（实板 `CHECKED_READS=14`） |
| **LAB-HW-08** | `T-HW-008` | 四神经元事件机板上重放 | `kv260_small_replay_engine.sv` + `kv260_replay_state_store.sv` + `small_replay_mmio.py` + `package_xmutil_app.py` | 经 `xmutil loadapp` 加载，复用 `0xA0000000`（`0..3` 状态、`16..20` 脉冲、`32..36` 复位前累加迹线事件字）与 `0xA0010000` 控制，仅在 `busy=0` 时读回并与参考轨迹 `[0, 1, 2, 3]` 逐字段核对（实板 `DIFFERENTIAL=PASS`） |
| **LAB-HW-09** | `T-HW-009` | 外部 DDR 系统内存完整性校验 | `boards/kv260/runtime/ddr_integrity.py` | PS Linux 分配 `64 MiB` 匿名内存并预缺页，以 `1 MiB` 为块确定性写入与逐字节/SHA-256 比对；单字节出错即置 `PERFORMANCE_BLOCKED=1`；实板 `写 3271.077 MiB/s` / `读 1825.483 MiB/s` |
| **LAB-HW-10** | `T-HW-010` | 非一致性 AXI CDMA 突发基准 | `preflight_udmabuf.py` + `axi_cdma_benchmark.py` + `build_lab10_axi_cdma.tcl` + `package_xmutil_app.py` | `preflight_udmabuf.py` 验证 `u-dma-buf v5.5.0` `/dev/udmabuf0` ≥ `2 MiB`、`O_SYNC`、`sync_mode ∈ {1,2}` 与 `HP0_DDR_LOW` 地址边界；经 `xmutil` 加载并按 32 位对齐 `ctypes.c_uint32` 控制 `0xA0020000` 搬运 `256 KiB`（实板连续 `1046.051 / 1044.740 MiB/s` vs 分散 `4.356 / 4.352 MiB/s`，`240.08×`，漂移 `≤0.13%`） |

- **实验证据封包规范（`T-HW-011`）**：所有实板实验记录须同步归档为统一清单（含 Git 提交哈希、主机环境、Vivado 与板卡包版本号、载体卡 Rev、镜像 SHA-256、位流哈希与原始终端输出日志）。

## A1.3 常见安全与系统策略约束

- **禁止削弱操作系统安全策略**：若选定 Ubuntu 镜像因安全策略阻止 `/dev/mem` 直接映射 `0xA0000000`/`0xA0010000`/`0xA0020000`，或缺少核准的 `u-dma-buf` 设备节点，应当立刻停止对应实验并如实保存报错日志，严禁盲猜 DDR 物理地址或关闭系统安全防护强行通过。
- **每次物理实验必记清单（`T-HW-011`）**：完整保留 Git 提交哈希、开发主机系统、Vivado 与板文件版本号、载体卡硬件版本（Rev 1.0/2.0）、Linux 系统版本、比特流与辅助脚本 SHA-256、测试原始输出日志及执行日期。

## A1.4 十层递进故障排查树

实体板实验出现异常时，严禁直接让人工智能修改神经形态核心 RTL，而必须从工具链到底层电路自顶向下逐层排查：

```text
第 1 层：厂商工具链 / 线缆驱动 / 板卡文件（查 vivado -version 与 check_vivado.tcl）
  ↓ 通过后查第 2 层
第 2 层：板卡供电（确认 J12 接入 12 V / 3 A，电源指示正常，非仅插 USB）
  ↓ 通过后查第 3 层
第 3 层：物理线缆连接（确认 J4 USB 数据线紧固、串口或下载线未插错）
  ↓ 通过后查第 4 层
第 4 层：JTAG 目标枚举（查 detect_target.tcl 是否稳定看到 xck26*）
  ↓ 通过后查第 5 层
第 5 层：综合与实现（查 Vivado DRC 与综合日志有否端口悬空或位宽冲突）
  ↓ 通过后查第 6 层
第 6 层：物理引脚约束与时序（查 XDC 引脚绑定与 worst setup/hold slack 是否非负）
  ↓ 通过后查第 7 层
第 7 层：比特流配置烧写（先查编程器日志而非单看 DS34，确认目标芯片已接收对应 .bit）
  ↓ 通过后查第 8 层
第 8 层：PS 启动 / 串口 / Linux 系统（查 115200 8N1 日志与 xmutil 状态）
  ↓ 通过后查第 9 层
第 9 层：运行时主机传输接口（区分 /dev/mem 权限错误、MMIO 未对齐写、u-dma-buf 缺位与硬件数据失配）
  ↓ 全部通信层清白后再查第 10 层
第 10 层：FlyBrain 核心硬件逻辑行为（对照 Python 定点或重放参考逐拍抓波排查）
```

## A1.5 真板实测基线与两项典型工程陷阱

在实体 `ZynqMP KV260 revB`（`SCK-KV-G rev2` 载体卡 + `SMK-K26-XCL2G rev2` SOM + `Ubuntu 24.04.2 LTS` 内核 `6.8.0-1015-xilinx` + `Vivado 2026.1`）上逐项跑通 `LAB-HW-00~10` 后，以下两类真实工程陷阱已在仓库工具链中彻底固化为标准流程：

1. **Ubuntu 24.04 运行态必须经 `package_xmutil_app.py` + `xmutil loadapp` 加载 PL**：
   - 在 Linux 运行期间直接执行 `program_bitstream.tcl` 覆盖 PL，若 `k26-starter-kits` 正在槽位中，会诱发 `mmc1` 超时挂死；即使先 `xmutil unloadapp` 再用裸 JTAG 烧录，也会因 `pl0_ref` 时钟引用计数仍为 `0` 且 PS-PL 隔离未解开，导致读写 `0xA0000000`/`0xA0010000` 瞬间挂死 PS。
   - 此外，直接向 `/sys/kernel/config/device-tree/overlays/` 裸写入 `firmware-name` 会在内核 `6.8.0-1015-xilinx` 的 `cma_heap_attach` 路径触发 kernel BUG。
   - **标准解法**：使用 `boards/kv260/scripts/package_xmutil_app.py` 将 `.bit` 转为 `.bit.bin`，配套生成声明 `fpga_full` `resets`、`axi:afi0`（`config-afi = <4 0>, <5 0>, <14 0x200>`）与 `clocking0`（`pl0_ref = 99999999 Hz`）的 `.dtbo` 及 `shell.json`，再经 `install_on_kv260.sh` / `sudo xmutil loadapp` 由 `dfx-mgr` 原子加载。
2. **ARM64 `/dev/mem` 必须使用单次 32 位对齐存储指令（禁止 `struct.pack_into` 拆字节写）**：
   - Python 标准库 `struct.pack_into("<I", mm, off, val)` 在 ARM64 `O_SYNC` 映射上会退化为 4 次 8-bit 字节写入；对于 `HAS_WSTRB=0` 且写入 `BTT`（`0x28`）即启动的 `axi_cdma` 从端，首拍写入的 8-bit 数据会导致控制器以零字节触发并稳定锁死在 `CDMASR=0x00005012`（`DMAIntErr`）。
   - **标准解法**：全部 `boards/kv260/runtime/*mmio*.py` 与 `axi_cdma_benchmark.py` 统一改用 `ctypes.c_uint32.from_buffer(mm, off)` 执行单次 32 位对齐读写（并在 `finally` 中及时 `del reg` 释放缓冲区引用），使未经修改的原始 `flybrain-lab10` 比特流即刻跑出 `CDMASR=0x00001002` 与 `240.08×` 对比基线。

## A1.6 真实全脑镜像的实板验收

全脑基线使用独立的 `flybrain-fullbrain` 固件；构建入口为 `boards/kv260/scripts/build_fullbrain.tcl`。板端通过 `0xA0030000` 访问控制寄存器，神经元状态与连接镜像通过 `S_AXI_HP0_FPD` 端口进出 DDR。验收集成沿“先小后全”两步推进：首先用 1,024 个神经元的真实 MaleCNS 诱导子图打通控制、访存与差分核对路径，再通过 208 MiB 连续 `u-dma-buf` 缓冲区承载 166,700 神经元、25,582,938 条有向连接的完整 207,330,704 字节镜像；具体构建与复现命令见仓库 `fullbrain/README.md`。

1,024 神经元子图首次上板时，PS 端已经能够正常读出控制寄存器签名（`0x46424E31`），但在通过 Python 切片赋值往 `u-dma-buf` 映射区批量写入突触表时直接触发 `Bus error`（`SIGBUS`）并中止运行，故障回溯显示硬件引擎尚未启动。与 `A1.5` 节的 `struct.pack_into` 陷阱虽分别表现为从端总线窄写报错（`CDMASR=0x00005012`）与 CPU 侧访存异常（`SIGBUS`），两者却同属 ARM64 `O_SYNC` 映射下必须显式控制访问宽度与对齐的同类工程约束：Python 切片复制底层通常会调用 `memcpy` 发出非对齐或向量访存指令，在非缓存设备/DMA 映射页上容易触发硬件对齐异常。将主控脚本 `boards/kv260/runtime/fullbrain_mmio.py` 统一改用 `ctypes.c_uint64` 对齐标量逐字访问写满镜像区、同时保持控制寄存器走 32 位对齐 `ctypes.c_uint32` 访问后，未经修改的原始 `flybrain-fullbrain` 固件随即一次性通过 1,024 神经元子图与 166,700 神经元全量镜像连续三个时间步的逐状态字、逐脉冲编号实板差分。
