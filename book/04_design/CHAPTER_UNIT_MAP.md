# Chapter Functional Unit & Concept Load Map (`CHAPTER_UNIT_MAP.md`, S06 / L04 & L07)

本表为序章、全部 13 章正文、尾声与 2 份参考附录建立章内功能单元（`UNIT-ID`）、核心读者能力（`CR-ID`）、证据映射（`CLM/SRC`）、概念依赖负荷（`CONCEPT_FIRST_USE` / `DEPENDENCY_BRIDGE` / `CROSS_UNIT_LOAD`）以及候选防御性单元集（`DSET-ID`），供 T23 计划消融与 S07 起草调用。

> **跨章通用候选防御集定义**：原课程 Notebook 含三类结构性教学重复——（a）每课固定“欢迎来到 / 今天不学什么 / 概念账本”表外壳；（b）每节尾部或中途重复声明“本模型只是教学示例、不是正式 MOD-xxx”的自我防御段；（c）每课固定“AI Task / Exit Ticket / Project Trace”练习壳。各章在 `DSET` 中针对性清理或转为《附录二》映射，同时严格保护真实算例、代码、公式和必要工程边界。

## 序章与第一部（`00_PROLOGUE`, `CH01`–`CH02`）

| 章节 | CR-ID | UNIT-ID | 拟定单元任务 | 功能标签 | CLM/SRC | CONCEPT_FIRST_USE & DEPENDENCY_BRIDGE | CROSS_UNIT_LOAD | 候选 DSET |
|---|---|---|---|---|---|---|---|---|
| `00_PROLOGUE` | CR-00.1 理解跨学科全书路线与目标边界 | U0-01 | 从生物神经与芯片鸿沟切入，提出全书北极星目标 | `CORE_CLAIM` | CLM-019,020 / SRC-001,002 | FPGA、MaleCNS；由生物熟悉问题引出硬件 | 低 | — |
| `00_PROLOGUE` | CR-00.2 掌握三层翻译表与 AI 协作/非虚构声明 | U0-02 | 生物→数学→硬件三层表 + 人持模型契约 + 五平台总览 | `MECHANISM` + `BRIDGE` | CLM-012,013 / SRC-002,003 | 三层翻译、FR/DP（预告）、AI 边界 | 中 | `DSET-P0`: 原导读过度解释仓库目录布局 → 并入《附录二》 |
| `CH01` | CR-01.1 写出带衰减、积分与阈值复位的 LIF 循环 | U1-01 | 4 条已知神经生理与“模型是有目的简化” | `BRIDGE` + `CORE_CLAIM` | CLM-001 / SRC-007,013 | LIF 三词拆解（Leaky / Integrate / Fire）；由动作电位直接过渡 | 低 | `DSET-01`: Notebook“什么是 Jupyter Cell”“今天先不学 FPGA 内部”套话 |
| `CH01` | CR-01.1 | U1-02 | 单独看 Leak：抬高初值 `v=-55, v_rest=-70, alpha=0.9 -> -56.5 mV` 与 `N+1` 状态轨迹 | `EXAMPLE` + `MECHANISM` | CLM-002 / SRC-007 | 旧值求值顺序与轨迹长度 `N+1` | 中 | — |
| `CH01` | CR-01.2 观察输入积分、过阈值发放与复位 | U1-03 | 等间距输入集成、过阈值产生 spike 与复位循环，附必要生物学边界句 | `ACTION` + `MATERIAL_LIMIT` | CLM-001,002 / SRC-007 | spike 作为离散时间事件（忽略通道波形） | 中 | `DSET-01`: 重复三遍“这不代表真实生物神经元”的免责段落 |
| `CH02` | CR-02.1 算清 8 位定点量化误差与饱和 | U2-01 | 纠正“Python float 无限精度”直觉，拆解 bit、位宽、Q4 分辨率 `0.0625` 与舍入/饱和 | `MECHANISM` + `EXAMPLE` | CLM-003 / SRC-007 | bit、floating/fixed point、quantization、rounding、overflow、saturation | 高（概念簇集中于数值表示） | `DSET-02`: 冗余的尺子类比与重复警告“硬件资源有限” |
| `CH02` | CR-02.2 解释为何先冻结语义再写硬件 | U2-02 | 定点数放入 LIF 导致脉冲时刻偏移；`>=` 与 `>`、先衰减或先输入两项反例 | `PROOF` + `EXAMPLE` | CLM-004 / SRC-007 | specification、semantics、test oracle（独立真值依据） | 中 | `DSET-02`: 脱离算例的“契约非常重要”重复口号 |

## 第二部：从变量到可验证的硬件神经元（`CH03`–`CH05`）

| 章节 | CR-ID | UNIT-ID | 拟定单元任务 | 功能标签 | CLM/SRC | CONCEPT_FIRST_USE & DEPENDENCY_BRIDGE | CROSS_UNIT_LOAD | 候选 DSET |
|---|---|---|---|---|---|---|---|---|
| `CH03` | CR-03.1 区分组合逻辑与时序逻辑 | U3-01 | 无记忆组合逻辑 vs 需要记住上一时刻膜电位的状态反馈环（含 inline SVG） | `CORE_CLAIM` + `MECHANISM` | CLM-005 / SRC-007 | combinational logic、sequential logic、register、clock edge | 中（通过程序变量对照桥接） | `DSET-03`: 重复列举“今天不教完整 SystemVerilog 语法”预告表 |
| `CH03` | CR-03.2 手算寄存器反馈的边沿时序表 | U3-02 | 布尔逻辑、比较器、选择器、`state`/`next_state` 与逐时钟边沿手算表 | `EXAMPLE` + `ACTION` | CLM-005 / SRC-007 | mux/comparator、1-bit flip-flop 到多比特累加器 | 中 | `DSET-03`: 多余的“程序变量对应关系”重复总结句 |
| `CH04` | CR-04.1 逐行读懂并解释教学 LIF RTL | U4-01 | 硬件描述语言并行思维与 `clocked_accumulator.sv`（`always_ff`, `<=`, `!rst_n`, `'0`） | `MECHANISM` + `PROOF` | CLM-006 / SRC-006,007 | RTL、HDL、SystemVerilog、module/port、非阻塞赋值 | 高（需紧扣前章反馈环） | `DSET-04`: 过度防卫性重复声明“本教学电路不是 MOD-003” |
| `CH04` | CR-04.1 | U4-02 | 组合块 `always_comb` 与 `tutorial_if_neuron.sv` 完整结构解析 + 8 位补码绕回边界 | `EXAMPLE` + `MATERIAL_LIMIT` | CLM-006 / SRC-006,007 | `always_comb` 遗漏分支致锁存器风险；`=` vs `<=`；绕回条件 | 中 | — |
| `CH05` | CR-05.1 构建不依赖肉眼的自动硬件验证链路 | U5-01 | testbench 与 DUT 分离、端口连接、`!==` 四态检查、VCD 波形与 2026-09 仓库验证记录 | `MECHANISM` + `PROOF` | CLM-007 / SRC-004,006,007 | testbench、waveform、simulation、L0–L7 分层验证梯 | 中 | `DSET-05`: 反复声明“仿真器不是物理芯片”（留交 CH09 主讲） |

## 第三部：时间复用、稀疏事件计算机与公理架构（`CH06`–`CH08`）

| 章节 | CR-ID | UNIT-ID | 拟定单元任务 | 功能标签 | CLM/SRC | CONCEPT_FIRST_USE & DEPENDENCY_BRIDGE | CROSS_UNIT_LOAD | 候选 DSET |
|---|---|---|---|---|---|---|---|---|
| `CH06` | CR-06.1 计算时间复用对芯片面积与周期的交换 | U6-01 | 十万神经元直接复制的资源墙 + state RAM/address/调度器（4 神经元 3 周期算例） | `CORE_CLAIM` + `EXAMPLE` | CLM-008 / SRC-003,008 | time multiplexing、memory/address/RAM（含 SVG） | 中 | `DSET-06`: 提前过多预告 BRAM/DDR 实现细节 |
| `CH07` | CR-07.1 解释 FIFO 背压与 CSR 稀疏查找 | U7-01 | 容量为 3 的有界队列、`pending` 重试序列 `[2,5,7,9]` 与背压原理 | `MECHANISM` + `EXAMPLE` | CLM-009 / SRC-003,008 | event、FIFO、backpressure | 中 | `DSET-07`: 重复两遍“不丢事件很重要” |
| `CH07` | CR-07.1 | U7-02 | 图与邻接表、CSR 样式 `(0,2),(2,0),(3,1)` 切片与零出度跳过对比（含 SVG） | `MECHANISM` + `PROOF` | CLM-010 / SRC-003,008 | sparse graph、adjacency list、source index / CSR | 中 | — |
| `CH08` | CR-08.1 手算 4 神经元事件机脉冲因果链 | U8-01 | 阈值 `[99,2,1,3]` 完整出队→查表→累加→复位轨迹 `[0,1,2,3]` 与更新时机敏感性 | `NARRATIVE` + `PROOF` + `MATERIAL_LIMIT` | CLM-011 / SRC-008,012 | event-driven computation、weighted event（附 SVG；标非 LIF） | 中 | `DSET-08`: 原第 12 课“今天不学正式 router/conflict”反复提醒 |
| `CH08` | CR-08.2 读懂全书公理设计下三角矩阵与耦合管理 | U8-02 | 合并自原 CH03-BASE：MIT 公理 1、`FR1–FR8/DP1–DP8` 严格下三角解耦图与 4 项已接受耦合 | `MECHANISM` + `BRIDGE` | CLM-012,013 / SRC-003,017 | Axiomatic Design、FR/DP、decoupled design（此时读者已建完两块主体） | 中 | `DSET-08`: 与日常管理无关的冗余公理文献旁注 |

## 第四部：真实芯片、SoC 平台与内存带宽墙（`CH09`–`CH11`）

| 章节 | CR-ID | UNIT-ID | 拟定单元任务 | 功能标签 | CLM/SRC | CONCEPT_FIRST_USE & DEPENDENCY_BRIDGE | CROSS_UNIT_LOAD | 候选 DSET |
|---|---|---|---|---|---|---|---|---|
| `CH09` | CR-09.1 区分仿真与综合时序预算，理解参考板接口隔离 | U9-01 | simulation vs synthesis/implementation、Yosys 对累加器综合实践与 5 ns（200 MHz）建立/保持时间 | `CORE_CLAIM` + `EXAMPLE` | CLM-014 / SRC-006,009 | synthesis、implementation、critical path、setup/hold slack | 中 | `DSET-09`: 过度声明“真实硬件很复杂，不要一步就跑” |
| `CH09` | CR-09.2 掌握 KV260 物理参考板边界与安全前提 | U9-02 | 开发板构成（SOM+carrier）、J12(12 V/3 A)/J4/SW2(≠`rst_n`)/DS34、Bank 45 五引脚映射与 26 位分频闪烁；含硬件未实测边界与 platform shell 隔离 | `MECHANISM` + `MATERIAL_LIMIT` | CLM-015,016,019 / SRC-005,012,018 | development board、clock/reset 分层、XDC constraint（含 SVG；详表移 APP01） | 高（涉及概念与板级名词） | `DSET-09`: 逐行安装与插线清单（移入《附录一》） |
| `CH10` | CR-10.1 理解开发主机/PS 双域与同步读 BRAM 小网重放 | U10-01 | 开发主机 vs PS Ubuntu 24.04 运行时域；`0xA0010000` AXI GPIO 环回 `(write+1) mod 2^32` | `MECHANISM` + `EXAMPLE` | CLM-017,019 / SRC-004,005,011 | host、PS、PL、MMIO（附 SVG） | 中 | `DSET-10`: `/dev/mem` 脚本运行命令细则（移入《附录一》） |
| `CH10` | CR-10.1 | U10-02 | `0xA0000000` 4 KiB 同步读 BRAM（read-first）与 LAB-HW-08 同一四神经元重放契约 | `PROOF` + `MATERIAL_LIMIT` | CLM-017,019 / SRC-003,011,012 | BRAM、synchronous read、read-first；明确 T-HW-007/008 尚待实板 dry-run | 中 | — |
| `CH11` | CR-11.1 用突发传输和完整性门禁分析 DDR/AXI 数据流 | U11-01 | latency vs throughput vs bandwidth、内存层次、word vs 字节地址与突发访问优势 | `CORE_CLAIM` + `MECHANISM` | CLM-018 / SRC-009 | memory hierarchy、latency/throughput/bandwidth、DDR、burst | 中 | `DSET-11`: 重复解释为何 BRAM 装不下亿级突触 |
| `CH11` | CR-11.2 遵守 AXI 握手规则与先校验后测速协议 | U11-02 | AXI 五通道与 `VALID/READY` 规则；64 MiB 完整性检验与 `0xA0020000` CDMA 连续 vs `1024×256 B` 置换双批稳定门禁（≤10%）；诚实标注实板待测 | `PROOF` + `MATERIAL_LIMIT` | CLM-018,019 / SRC-004,009,011 | AXI、transaction、beat、`VALID/READY`、non-coherent DMA（附 SVG） | 高（先讲协议再讲 DMA 门禁） | `DSET-11`: 原 HW-09/10 冗长终端命令行说明（移入《附录一》） |

## 第五部、尾声与参考附录（`CH12`–`CH13`, `14_EPILOGUE`, `APP01`–`APP02`）

| 章节 | CR-ID | UNIT-ID | 拟定单元任务 | 功能标签 | CLM/SRC | CONCEPT_FIRST_USE & DEPENDENCY_BRIDGE | CROSS_UNIT_LOAD | 候选 DSET |
|---|---|---|---|---|---|---|---|---|
| `CH12` | CR-12.1 设计带版本清单与 SHA-256 的连接组镜像流水线 | U12-01 | MaleCNS（v1.0，~16.67 万级）与 FlyWire（8,453 类型）图结构；稳定 ID ≠ 数组下标、边 ≠ 突触数、静态 ≠ 动态 | `NARRATIVE` + `MECHANISM` | CLM-020,021 / SRC-010,014,015,016 | connectome、in-degree/out-degree、node/edge metadata | 中 | `DSET-12`: 重复“连接组不是活体大脑”口号 |
| `CH12` | CR-12.1 | U12-02 | converter 版本化、manifest 与 SHA-256 校验（摘要一致≠科学正确）、完整性先于差分比对（附 SVG） | `PROOF` + `MATERIAL_LIMIT` | CLM-022 / SRC-006,010 | manifest、checksum/SHA-256、provenance、differential test | 中 | — |
| `CH13` | CR-13.1 计算缩放瓶颈、显式化闭环假设并建立公平对比契约 | U13-01 | `utilization = demand / capacity`（负载比 vs 忙碌比例）、热点拥塞与先测量后优化 | `CORE_CLAIM` + `EXAMPLE` | CLM-023 / SRC-006,010 | utilization、bottleneck、hotspot | 中 | `DSET-13`: 反复提醒“合成数据不是真实测量”（压缩嵌入数据表主句） |
| `CH13` | CR-13.2 | U13-02 | 1D 玩具闭环（初值+5 步=6 项轨迹）与人工编解码边界；CPU/GPU/FPGA 同模同数据同功率窗（W、J、events/s、J/event）契约 | `ACTION` + `PROOF` + `MATERIAL_LIMIT` | CLM-023 / SRC-004,006,010 | closed loop、sensory encoder、output decoder、benchmark、energy per event | 中 | — |
| `14_EPILOGUE` | CR-E.1 梳理生物真实性演进与工程交接路标 | UE-01 | 生物复杂度阶梯（LIF→STDP/神经调质）与双问权衡；仓库教学层已完成 vs 正式模块/实体干跑路径 | `CORE_CLAIM` + `BRIDGE` | CLM-001,019,023 / SRC-002,004 | （无新硬核概念） | 低 | — |
| `APP01` | CR-A1.1 按手册安全排查 KV260 实体实验 | UA1-01 | 合并自原 CH12-BASE：硬件清单、12 V 安全与复位分层、11 个 LAB-HW 关键地址/引脚/门禁表、10 层故障排查树 | `ACTION` + `MATERIAL_LIMIT` | CLM-015..019 / SRC-004,005,011,012 | 参考工具表（集中承载操作与安全边界） | 备查 | — |
| `APP02` | CR-A2.1 快速反查全书术语与仓库工程文件 | UA2-01 | 三层翻译总表 + 完整双语术语备查表 + `CHxx ↔ LSN/LAB/URD/ADD/MDD/TDD/RMD` 精确映射 | `BRIDGE` | CLM-001..025 / SRC-001..012 | 参考索引（明确不取代正文首次解释） | 备查 | — |
