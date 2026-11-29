# 可执行课程 / Executable Lessons

[English](README.md) | [返回中文主页](../README.zh-CN.md)

这些 Jupyter Notebook 是 FPGA FlyBrain 的**学生教材与实验界面**。Notebook 里的 Markdown 不是代码之间的说明碎片，而是正式教材正文；代码、图表和实验共同构成完整章节。

> Notebook 不是正式工程实现的唯一事实来源。成熟实现应进入规划中的 `python/` 层、现有 `rtl/` / `tb/`，或对应的 `*/checks/` 测试层，Notebook 后续调用这些正式模块。

## 教学写作标准

每课遵守以下规则：

1. **首次出现展开**  
   不默认学生认识缩写。第一次出现 `FPGA`、`LIF`、`RTL`、`FIFO`、`DDR`、`AXI` 等时，必须先写中英文全称并用白话解释。
2. **一课一个主要新概念**  
   允许出现支撑性词汇，但必须随文解释，不能悄悄塞入第二条主要学习目标。
3. **为什么 → 直觉 → 定义 → 实验**  
   不要让新术语第一次出现在代码里。
4. **工程 ID 后置**  
   `FR/DP/RMD/T/PFR/PDP` 是追踪元数据，不是初学者词汇，统一放在课末 `Project Trace` 小节。
5. **先预测再运行**  
   实验前应要求学习者先写下或思考预测，再修改参数或运行验证。
6. **AI 帮实现，不替代理解**  
   每个 `AI Task` 后都附带 `Human Check`，学习者必须能够独立回答。
7. **单课可独立阅读**  
   此前引入过的缩写在后续新课首次出现时仍应简短提醒含义。
8. **不用技术错误换取“好懂”**  
   鼓励教学简化，但简化后的陈述必须经得起技术推敲。
9. **统一使用 inline SVG 图**  
   Platform 5 以及后续新建/修订课程，概念流程、状态机、时序因果与硬件模块图统一使用 Markdown inline SVG；不再新增 Mermaid，不使用 ASCII 字符画或不可审查截图。较早课程中的 legacy Mermaid（如第 13、15、16、17 课）保留并在对应课程后续修订时迁移。
10. **作业 Notebook + 外部 grader**  
    适合编程判定的作业使用独立 Exercise Notebook：固定函数签名、小范围 TODO、外部 grader 检查和 Human Check。学生可见 Notebook 不直接展示判题 `assert` 或具体测试向量。
11. **讲清示例本身**  
    新关键字、运算符、数值表示和更新时序要在首次示例旁解释，区分语言关键字和用户名称。给出具体输入、中间值和输出；HDL 示例还要指出组合电路与状态存储。计算所需假设写在示例旁，工程完成状态和项目规范集中放在课末，不能用“以后再学”替代当前代码所需的解释。

备查文档：

- [中文 Learning Path](../docs/zh/LEARNING_PATH.md)
- [English Learning Path](../docs/en/LEARNING_PATH.md)
- [中文术语表](../docs/zh/GLOSSARY.md)
- [English Glossary](../docs/en/GLOSSARY.md)
- [中文作业与检查说明](../exercises/README.zh-CN.md)
- [English exercise and checking guide](../exercises/README.md)
- [课程逐课自查与修改记录（2026-09-30，仅中文历史记录）](../docs/zh/LESSON_TEACHING_REVIEW.md)

## 第一组课程（神经元模型、定点数、契约与时钟）

| ID | 中文 | English | 作业 | 主要概念 | 工程切片 |
|---|---|---|---|---|---|
| LSN-001 | [从膜电位到一个最小计算神经元](zh/01_membrane_to_lif.ipynb) | [From membrane potential to a minimal computational neuron](en/01_membrane_to_lif.ipynb) | [中文](../exercises/zh/01_membrane_to_lif.ipynb) / [English](../exercises/en/01_membrane_to_lif.ipynb) | 有目的的模型简化；LIF | RMD-001 |
| LSN-002 | [数字硬件怎样保存 0.22？](zh/02_float_to_fixed.ipynb) | [How does digital hardware store 0.22?](en/02_float_to_fixed.ipynb) | [中文](../exercises/zh/02_float_to_fixed.ipynb) / [English](../exercises/en/02_float_to_fixed.ipynb) | 有限位宽定点数 | RMD-002 |
| LSN-003 | [“都叫 LIF”为什么还不够？](zh/03_freeze_neuron_semantics.ipynb) | [Why is “we both use LIF” not enough?](en/03_freeze_neuron_semantics.ipynb) | [中文](../exercises/zh/03_freeze_neuron_semantics.ipynb) / [English](../exercises/en/03_freeze_neuron_semantics.ipynb) | 规范与冻结语义 | RMD-003 |
| LSN-004 | [电路怎样记住上一时刻的膜电位？](zh/04_state_and_clock.ipynb) | [How can a circuit remember the previous membrane potential?](en/04_state_and_clock.ipynb) | [中文](../exercises/zh/04_state_and_clock.ipynb) / [English](../exercises/en/04_state_and_clock.ipynb) | 数字状态与时钟 | RMD-003A |

## 第二组课程（逻辑积木、RTL 与仿真验证）

| ID | 中文 | English | 练习 / 检查 | 主要概念 | 工程映射 |
|---|---|---|---|---|---|
| LSN-005 | [布尔逻辑、条件选择与时钟寄存器](zh/05_logic_building_blocks.ipynb) | [Boolean logic, data selection, and clocked registers](en/05_logic_building_blocks.ipynb) | [中文](../exercises/zh/05_logic_building_blocks.ipynb) / [English](../exercises/en/05_logic_building_blocks.ipynb) | 组合选择与寄存器状态 | RMD-003A |
| LSN-006 | [什么是 RTL？](zh/06_what_is_rtl.ipynb) | [What is RTL?](en/06_what_is_rtl.ipynb) | [中文作业](../exercises/zh/06_what_is_rtl.ipynb) / [English](../exercises/en/06_what_is_rtl.ipynb) + 编译态 RTL 检查 | RTL / HDL / 模块 / 端口 | 前置 RMD-004 |
| LSN-007 | [第一个 RTL 神经元](zh/07_first_rtl_neuron.ipynb) | [The first RTL neuron](en/07_first_rtl_neuron.ipynb) | [中文作业](../exercises/zh/07_first_rtl_neuron.ipynb) / [English](../exercises/en/07_first_rtl_neuron.ipynb) + RTL 审查 | 组合逻辑 + 时序寄存器 | RMD-004 教学前导 |
| LSN-008 | [我们怎么知道硬件是对的？](zh/08_testbench_waveform_simulation.ipynb) | [How do we know hardware is correct?](en/08_testbench_waveform_simulation.ipynb) | [中文作业](../exercises/zh/08_testbench_waveform_simulation.ipynb) / [English](../exercises/en/08_testbench_waveform_simulation.ipynb) + 自检 testbench / VCD | 仿真 / testbench | RMD-005/005A |

`rtl/learning/` 与 `tb/learning/` 属于教学工件（teaching artifacts），**不等于**正式的 `MOD-003 lif_neuron_engine` 已经完成。

这种安排遵循 **Learning Independence Axiom**：把时钟、布尔逻辑、HDL 语法、RTL 结构与验证拆开递进。

## 第三组课程（架构积木：时间复用、队列与稀疏路由）

| ID | 中文 | English | 练习 / 检查 | 主要概念 | 工程映射 |
|---|---|---|---|---|---|
| LSN-009 | [一个计算单元服务很多神经元](zh/09_time_multiplex_many_neurons.ipynb) | [One compute unit serves many neurons](en/09_time_multiplex_many_neurons.ipynb) | [中文](../exercises/zh/09_time_multiplex_many_neurons.ipynb) / [English](../exercises/en/09_time_multiplex_many_neurons.ipynb) | 时间复用 | RMD-006/007 前导 |
| LSN-010 | [spike 为什么需要排队](zh/10_spike_fifo_backpressure.ipynb) | [Why spikes need a queue](en/10_spike_fifo_backpressure.ipynb) | [中文](../exercises/zh/10_spike_fifo_backpressure.ipynb) / [English](../exercises/en/10_spike_fifo_backpressure.ipynb) | 有界 FIFO + 背压 | RMD-007A/009 前导 |
| LSN-011 | [不要扫描所有突触](zh/11_sparse_synapse_lookup.ipynb) | [Do not scan every synapse](en/11_sparse_synapse_lookup.ipynb) | [中文](../exercises/zh/11_sparse_synapse_lookup.ipynb) / [English](../exercises/en/11_sparse_synapse_lookup.ipynb) | 稀疏邻接 / 类 CSR 索引 | RMD-008 |
| LSN-012 | [一个 spike 的完整旅程](zh/12_one_spike_journey.ipynb) | [The complete journey of one spike](en/12_one_spike_journey.ipynb) | [中文](../exercises/zh/12_one_spike_journey.ipynb) / [English](../exercises/en/12_one_spike_journey.ipynb) | 事件驱动因果链 | RMD-007A/010/011 |

这四课先用小规模 Python 模型讲清架构语义，再进入 `MOD-004~009` 的正式 RTL。课程对齐 MDD/TDD 中的数据流与测试意图，但不宣称这些正式模块已经完成。

## 第四组课程（综合、板卡、主机通信、DDR 与 AXI）

| ID | 中文 | English | 练习 / 作业 | 主要概念 | 工程映射 |
|---|---|---|---|---|---|
| LSN-013 | [仿真不是芯片](zh/13_simulation_is_not_chip.ipynb) | [Simulation is not a chip](en/13_simulation_is_not_chip.ipynb) | 真实 Yosys 综合 dry run + [中文作业](../exercises/zh/13_simulation_is_not_chip.ipynb) / [English exercise](../exercises/en/13_simulation_is_not_chip.ipynb) | 仿真 vs 综合 / 实现 / 时序 | RMD-011A |
| LSN-014 | [什么是 FPGA 板？](zh/14_what_is_fpga_board.ipynb) | [What is an FPGA board?](en/14_what_is_fpga_board.ipynb) | [中文](../exercises/zh/14_what_is_fpga_board.ipynb) / [English](../exercises/en/14_what_is_fpga_board.ipynb) | 开发板 / I/O / 物理证明 | RMD-012/012A |
| LSN-015 | [电脑怎样和 FPGA 说话？](zh/15_host_talks_to_fpga.ipynb) | [How does the computer talk to the FPGA?](en/15_host_talks_to_fpga.ipynb) | [中文](../exercises/zh/15_host_talks_to_fpga.ipynb) / [English](../exercises/en/15_host_talks_to_fpga.ipynb) | 主机域与可编程逻辑域 | RMD-012B/013 |
| LSN-016 | [为什么搬数据比加法更难？](zh/16_data_movement_cost.ipynb) | [Why can moving data be harder than adding?](en/16_data_movement_cost.ipynb) | [中文](../exercises/zh/16_data_movement_cost.ipynb) / [English](../exercises/en/16_data_movement_cost.ipynb) | 存储层次 / 延迟 / 带宽 | RMD-013A |
| LSN-017 | [外部内存是什么？](zh/17_external_memory_ddr.ipynb) | [What is external memory?](en/17_external_memory_ddr.ipynb) | [中文](../exercises/zh/17_external_memory_ddr.ipynb) / [English](../exercises/en/17_external_memory_ddr.ipynb) | DDR / 突发传输 / 顺序 vs 随机 | RMD-014 |
| LSN-018 | [AXI 只学我们需要的部分](zh/18_axi_subset.ipynb) | [Learn only the AXI we need](en/18_axi_subset.ipynb) | [中文](../exercises/zh/18_axi_subset.ipynb) / [English](../exercises/en/18_axi_subset.ipynb) | AXI 事务 / beat / VALID-READY | RMD-014A/015/016 |

第 13–18 课的正式作业保持无板可完成；**[KV260 实体实验路径](../labs/README.zh-CN.md) 是正式的并行学习路径**，用于完成实体上板训练；无板作业仍保留，暂时没有硬件不会阻断概念学习。

## 第五组课程（连接组、镜像校验、规模瓶颈与公平基准）

| ID | 中文 | English | 练习 / 作业 | 主要概念 | 工程映射 |
|---|---|---|---|---|---|
| LSN-019 | [什么是 connectome？](zh/19_what_is_connectome.ipynb) | [What is a connectome?](en/19_what_is_connectome.ipynb) | [中文](../exercises/zh/19_what_is_connectome.ipynb) / [English](../exercises/en/19_what_is_connectome.ipynb) | 连接组静态结构 vs 动态状态 | RMD-017 |
| LSN-020 | [装入真实 MaleCNS 子图之前：先验证 network image](zh/20_load_malecns_subset.ipynb) | [Before loading a real MaleCNS subset: verify the network image](en/20_load_malecns_subset.ipynb) | [中文](../exercises/zh/20_load_malecns_subset.ipynb) / [English](../exercises/en/20_load_malecns_subset.ipynb) | manifest + 校验和 + 溯源契约 | RMD-017/018 |
| LSN-021 | [规模变大以后，瓶颈会跑到哪里？](zh/21_scaling_bottlenecks.ipynb) | [What changes when the network becomes larger?](en/21_scaling_bottlenecks.ipynb) | [中文](../exercises/zh/21_scaling_bottlenecks.ipynb) / [English](../exercises/en/21_scaling_bottlenecks.ipynb) | 利用率与瓶颈迁移 | RMD-019~022 |
| LSN-022 | [给果蝇一个世界：把 loop 闭合起来](zh/22_closed_loop_world.ipynb) | [Give the fly a world: close the loop](en/22_closed_loop_world.ipynb) | [中文](../exercises/zh/22_closed_loop_world.ipynb) / [English](../exercises/en/22_closed_loop_world.ipynb) | 闭环反馈 | RMD-023~025 |
| LSN-023 | [三种机器做同一个实验](zh/23_cpu_gpu_fpga_benchmark.ipynb) | [Three machines, one experiment](en/23_cpu_gpu_fpga_benchmark.ipynb) | [中文](../exercises/zh/23_cpu_gpu_fpga_benchmark.ipynb) / [English](../exercises/en/23_cpu_gpu_fpga_benchmark.ipynb) | 基准可比性 | RMD-028 |

Platform 5 仍然允许在不下载完整 MaleCNS、没有实体板卡的情况下学习。第 20 课明确使用 teaching fixture，直到 RMD-017/018 产出正式、版本化的 MaleCNS-derived artifact；第 21/23 课使用 synthetic teaching measurement，不冒充真实性能结论。

## RTL 教学检查

安装包含 Icarus Verilog、Verilator 与 Yosys 的 HDL 工具链后，可以用一条命令检查当前教学 RTL：

```bash
./scripts/check_rtl_learning.sh
```

脚本会执行：

1. Lesson 6 Icarus 编译 + 自检仿真；
2. Lesson 6 Verilator lint；
3. Lesson 6 Yosys 综合完整性检查；
4. Lesson 8 Icarus 编译 + 自检仿真；
5. Lesson 8 VCD 波形文件存在性与非空检查；
6. Lesson 8 Verilator lint；
7. Lesson 8 Yosys 综合完整性检查；
8. 固定点饱和对比模块 `fixed_lif_neuron`（随本轮核查补齐）的 Icarus + Verilator + Yosys 检查。

构建产物输出到 `build/rtl-learning/`（已被 `.gitignore` 忽略）。

进入第 13 课前，首次配置请先阅读 [中文 HDL 工具链安装说明](../docs/zh/HDL_TOOLCHAIN_SETUP.md) 或 [English HDL toolchain setup](../docs/en/HDL_TOOLCHAIN_SETUP.md)。Jupyter 服务必须从已经激活 HDL 工具链的同一个终端启动。

第 13 课还会在 Notebook 内直接调用 Yosys 综合现有教学累加器。该 dry run 用于展示真实综合输出，并不表示 Yosys 已完成目标 FPGA 芯片的布局布线、时序签核或比特流生成。
