# 附录二｜三层翻译术语表与课程仓库映射

本附录提供两份实用备查索引：第一部分汇总全书出现的中英文工程与神经科学核心术语（与原开源仓库 `docs/zh/GLOSSARY.md` 与 `docs/en/GLOSSARY.md` 对齐，供跨语种阅读及后续英文派生对照；按照本书编写规范，术语备查表只作复习定位，不能替代它们首次出现时的正文讲解）；第二部分把全书各章精准映射回 `FPGA-FlyBrain` 仓库中的概念课程（`LSN-*`）、物理实验（`LAB-HW-*`）、设计文件（`URD/ADD/MDD/TDD/RMD`）及源代码路径。

## A2.1 全书核心双语术语表

| 缩写 / 英文术语 | 中文规范名与全称 | 简明工程含义 | 首次详述章节 |
|---|---|---|---|
| **FPGA** | 现场可编程门阵列（Field-Programmable Gate Array） | 上电后可按比特流设计重新配置内部数字逻辑电路的芯片 | 序章 / 第 9 章 |
| **LIF** | 漏电积分发放模型（Leaky Integrate-and-Fire） | 保留电位漏电衰减、输入积分和过阈值脉冲复位三机制的简化神经元模型 | 第 1 章 |
| **SNN** | 脉冲神经网络（Spiking Neural Network） | 主要借助离散脉冲事件传递信息的神经网络计算范式（常见拓扑呈高度稀疏性） | 序章 / 第 8 章 |
| **bit / bit width** | 二进制位（binary digit）/ 位宽 | 最小 `0/1` 信息单位，及表示一个数值总共占用的比特长度 | 第 2 章 |
| **floating point / fixed point** | 浮点数 / 定点数 | 小数点随指数浮动 vs 小数点位置固定、靠整数电路运算的有限位宽数制 | 第 2 章 |
| **quantization / rounding** | 量化 / 舍入 | 把高精度数映射到离散格点，及落入格点缝隙时的取舍规则 | 第 2 章 |
| **overflow / saturation / wraparound** | 溢出 / 饱和 / 回绕 | 数值越界后停在极值（饱和）还是丢弃高位跳回另一端（回绕） | 第 2 / 4 章 |
| **specification / semantics / test oracle** | 规范 / 语义 / 测试真值依据 | 系统行为书面契约、细节唯一解释，以及判定测试对错的独立基准 | 第 2 / 5 章 |
| **combinational / sequential logic** | 组合逻辑 / 时序逻辑 | 输出仅随当前输入变化（无记忆）vs 依赖过去状态、随时钟演化的电路 | 第 3 章 |
| **register / flip-flop / clock edge** | 寄存器 / 触发器 / 时钟边沿 | 保存 1 位或多位状态的硬件记忆元件，及触发采样的时钟跳变瞬间 | 第 3 章 |
| **comparator / multiplexer (mux)** | 比较器 / 多路选择器 | 输出大小比较真假布尔值，及按控制条件挑出待存通道的开关电路 | 第 3 章 |
| **HDL / RTL / SystemVerilog** | 硬件描述语言 / 寄存器传输级 | 描述并行硬件状态保存与周期之间数据流动的设计语言与抽象层 | 第 4 章 |
| **testbench / DUT / simulation / VCD** | 测试平台 / 被测设计 / 仿真 / 值变化转储 | 在芯片外产生激励并自检的验证环境，及记录信号轨迹的波形格式 | 第 5 章 |
| **time multiplexing / scheduler / RAM / address** | 时间复用 / 调度器 / 随机存取存储器 / 地址 | 一套算力单元按地址轮流更新大量存入存储器中的虚拟神经元状态 | 第 6 章 |
| **FIFO / backpressure** | 先进先出队列 / 背压 | 保证事件先后顺序的有限深度缓存，满载时向发送方发出等待反压 | 第 7 章 |
| **sparse graph / adjacency list / CSR / source index** | 稀疏图 / 邻接表 / 压缩稀疏行 / source 索引 | 只保存真实存在连接并以 `(起始偏移, 扇出数)` 定位下游切片的紧凑表示 | 第 7 章 |
| **event-driven computation / weighted event** | 事件驱动计算 / 加权事件 | 只在脉冲出队时处理对应真实下游 `(target, weight)` 更新，不扫零权 | 第 8 章 |
| **Axiomatic Design / FR / DP / decoupled** | 公理设计 / 功能需求 / 设计参数 / 解耦设计 | 保持功能需求独立、形成上三角全零之下三角可解耦矩阵的系统架构方法 | 第 8 章 |
| **synthesis / implementation / bitstream** | 综合 / 实现（布局布线）/ 配置比特流 | 把 RTL 转为门级网表、落位布线到目标芯片并打包配置流的过程 | 第 9 章 |
| **critical path / setup & hold / slack** | 关键路径 / 建立保持时间 / 时序裕量 | 决定最高时钟频率的最慢组合路径，与时钟周期扣除延迟后的余量 | 第 9 章 |
| **development board / SoC / PS / PL / MMIO** | 开发板 / 片上系统 / 处理器系统 / 可编程逻辑 / 内存映射 I/O | 板级外设环境、单芯片软硬件集成、处理器与硬件逻辑域的地址交互方式 | 第 9 / 10 章 |
| **BRAM / URAM / synchronous read / read-first** | 块随机存取存储器 / 超级 RAM / 同步读 / 先读后写 | FPGA 高密度片上硬核存储块及其下一拍输出（一拍读延迟）与同址读写先后语义 | 第 10 章 |
| **memory hierarchy / latency / throughput / bandwidth** | 内存层次 / 延迟 / 吞吐 / 带宽 | 从寄存器、片上 RAM 到外部内存的距离梯度，与单次等待 vs 持续流速率 | 第 11 章 |
| **DDR SDRAM / burst / transaction / beat / AXI** | 双倍数据速率同步动态 RAM / 突发传输 / 事务 / 拍 / 高级可扩展接口 | 大容量外部内存、相邻地址批量传输摊平启动成本、及 `VALID/READY` 握手协议 | 第 11 章 |
| **connectome / manifest / checksum (SHA-256) / differential test** | 连接组 / 清单 / 校验摘要 / 差分测试 | 含元数据的生物连接有向图，以及保证软硬件消费同一二进制镜像的双端对照 | 第 12 章 |
| **utilization / bottleneck / hotspot** | 利用率 / 瓶颈 / 热点 | 需求率除以服务能力定位的限制阶段，以及流量扎堆导致的局部拥塞 | 第 13 章 |
| **closed loop / sensory encoder / output decoder** | 闭环 / 感觉编码器 / 输出解码器 | 输出改变未来输入的实时反馈系统，及显式化人工编解码假设的边界层 | 第 13 章 |
| **benchmark / energy per event** | 基准测试 / 单事件能耗 | 冻结同模型同数据同功率窗后的可重复跨平台对比，及单位工作能耗 | 第 13 章 |

## A2.2 全书章节与开源仓库追踪映射表

本表仅作为工程检索指南，正文已按读书逻辑完成了结构整合，删除了 Notebook 教学脚手架重复部分并合并抽象方法论专章与实体操作细则。**开源代码仓库完整地址**：`https://github.com/goldengrape/FPGA-FlyBrain`（MIT License），**原始基线提交哈希**：`4dc3a4a9c3561b7112c32fd3d7654bfa9149fe26`（可在本地仓库根目录运行 `git rev-parse HEAD` 核实当前基线）。

| 本书章节 | 对应概念课（`lessons/zh/`） | 对应物理实验（`labs/zh/`） | 关联工程追踪 ID 与核心仓库源码路径 |
|---|---|---|---|
| **序章** | 课程导览 | — | `README.zh-CN.md`, `docs/zh/PROJECT_BIBLE.md`, `docs/zh/URD.md`, `docs/zh/LEARNING_PATH.md` |
| **第 1 章** | `LSN-001` (`01_membrane_to_lif.ipynb`) | — | `RMD-001`, `FR1/DP1`, `T-001~004` |
| **第 2 章** | `LSN-002`, `LSN-003` (`02_float_to_fixed.ipynb`, `03_freeze_neuron_semantics.ipynb`) | — | `RMD-002/003`, `FR1/FR2`, `T-005~006`, `docs/zh/DOCUMENT_AUTHORITY.md` |
| **第 3 章** | `LSN-004`, `LSN-005` 前半 (`04_state_and_clock.ipynb`, `05_logic_building_blocks.ipynb`) | — | `RMD-003A`, `PFR1/PDP1`, `exercises/zh/05_logic_building_blocks.ipynb` |
| **第 4 章** | `LSN-005` 后半, `LSN-006`, `LSN-007` (`05..07_*.ipynb`) | — | `RMD-003A/004` 教学前置, `rtl/learning/{clocked_accumulator,tutorial_if_neuron,fixed_lif_neuron}.sv`, `docs/zh/LESSON_TEACHING_REVIEW.md` |
| **第 5 章** | `LSN-008` (`08_testbench_waveform_simulation.ipynb`) | — | `RMD-005/005A`, `L0–L7`, `tb/learning/{tutorial_if_neuron_tb,tutorial_if_neuron_edge_tb,fixed_lif_neuron_tb}.sv`, `docs/zh/TDD.md` |
| **第 6 章** | `LSN-009` (`09_time_multiplex_many_neurons.ipynb`) | — | `RMD-006/007`, `FR3/DP3`, `MOD-004`（概念前置） |
| **第 7 章** | `LSN-010`, `LSN-011` (`10_spike_fifo_backpressure.ipynb`, `11_sparse_synapse_lookup.ipynb`) | — | `RMD-007A/008/009`, `FR4/DP4`, `T-007~009` |
| **第 8 章** | `LSN-012` (`12_one_spike_journey.ipynb`) | — | `RMD-007A/010/011`, `docs/zh/ADD.md`（完整 `FR1–FR8` 与 `AC-001~005`） |
| **第 9 章** | `LSN-013`, `LSN-014` (`13_simulation_is_not_chip.ipynb`, `14_what_is_fpga_board.ipynb`) | `LAB-HW-00 ~ 04` | `RMD-011A/012/012A`, `boards/kv260/rtl/{kv260_marker_top,kv260_blink_core}.sv`, `bank45_gpio.xdc` |
| **第 10 章** | `LSN-015` (`15_host_talks_to_fpga.ipynb`) | `LAB-HW-05 ~ 08` | `RMD-012B/013`, `boards/kv260/rtl/{kv260_loopback_transform,kv260_neuron_state_store,kv260_small_replay_engine}.sv`, `lab08_four_neuron_replay_v1.json` |
| **第 11 章** | `LSN-016`, `LSN-017`, `LSN-018` (`16..18_*.ipynb`) | `LAB-HW-09 ~ 10` | `RMD-013A/014/014A/015/016`, `boards/kv260/runtime/{ddr_integrity,preflight_udmabuf,axi_cdma_benchmark}.py`, `docs/zh/KV260_UDMABUF_SETUP.md` |
| **第 12 章** | `LSN-019`, `LSN-020` (`19_what_is_connectome.ipynb`, `20_load_malecns_subset.ipynb`) | — | `RMD-017/018`, `FR7/DP7`, `MOD-011`, `T-014/015`, `fullbrain/{malecns,image,reference}.py` |
| **第 13 章** | `LSN-021`, `LSN-022`, `LSN-023` (`21..23_*.ipynb`) | — | `RMD-019~028`, `FR8/DP8`, `P-001~008`, `T-016`, `rtl/fullbrain/{flybrain_tick,flybrain_axi_memory}.sv`, `boards/kv260/evidence/malecns-baseline/` |
| **尾声** | 综合收束 | — | `docs/zh/PROJECT_BIBLE.md` §10–§12, `docs/zh/RMD.md` §4 |
| **附录一** | — | `LAB-HW-00 ~ 10` 全部汇总 | `docs/zh/KV260_REFERENCE_PLATFORM.md`, `docs/zh/PHYSICAL_FPGA_LABS.md`, `boards/kv260/`, `boards/kv260/rtl/kv260_fullbrain_control.sv`, `boards/kv260/scripts/build_fullbrain.tcl`, `boards/kv260/runtime/fullbrain_mmio.py` |
| **附录二** | 全课程总览 | 全实验总览 | `docs/zh/GLOSSARY.md`, `docs/en/GLOSSARY.md`, `docs/zh/TRACE.md` |
| **附录三** | 外部文献与验证索引 | 环境与校验复现 | 参考文献、MIT/CC-BY 许可清单及核心数值命令核对表 |
