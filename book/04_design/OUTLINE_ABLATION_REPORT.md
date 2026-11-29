# Outline Ablation Report (`OUTLINE_ABLATION_REPORT.md`, T22 / S05 L03)

- **项目／基线大纲版本／日期**：`fpga-flybrain-zh-CN` / `OUTLINE_BASELINE-v1` / `2026-11-25`
- **执行类型**：`AGENT_STRUCTURAL_SIMULATION`（基于目录、读者能力与证据映射的结构反事实推演，**无真人读者参与**）
- **G01—G04 及证据版本**：`G01=PASS`, `G02=PASS (PROVISIONAL)`, `G03=PASS`, `G04=PASS`；对应本地仓库 `4dc3a4a9c3561b7112c32fd3d7654bfa9149fe26` 与 `book/03_evidence/`。
- **全书一句主张／目标读者／主承诺**：面向具有基础生命科学知识、零数字硬件背景的学习者，通过“生物→数学→硬件”三层翻译和可分层验证的工程方法，把真实果蝇连接组约束的脉冲神经网络一步步映射为可理解、可校验、可在参考 FPGA 架构上运行的硬件系统。

## 不可丢失的读者能力清单（RC）

- `RC-01`：解释模型简化原则并写出可追踪的 LIF 膜电位离散迭代。
- `RC-02`：分析定点数位宽、舍入、溢出、饱和与更新语义分歧对脉冲时刻的影响。
- `RC-03`：区分无记忆的组合逻辑与受时钟边沿控制的寄存器时序状态。
- `RC-04`：读懂基础 SystemVerilog 模块（`always_comb`/`always_ff`）并用测试平台和波形与 Python 参考逐项核对。
- `RC-05`：解释时间复用（状态存储器 + 调度器）如何用少量物理计算单元服务大量虚拟神经元。
- `RC-06`：解释有界脉冲队列背压与稀疏索引查找如何避免全图扫描并构成事件驱动闭环。
- `RC-07`：读懂公理设计（FR/DP 独立性与下三角解耦）及单概念阶梯的工程组织价值。
- `RC-08`：区分仿真、综合、实现与物理开发板（以 KV260 为载体），理解 SoC 双域通信、片上 BRAM 与外部 DDR/AXI 突发传输的性能约束。
- `RC-09`：区分静态连接组结构与动态运行状态，设计带 manifest 和校验和的硬件数据转换流水线。
- `RC-10`：使用负载利用率识别随规模迁移的瓶颈，在显式化编解码假设下构建闭环，并按统一测量契约公平比较 CPU、GPU 与 FPGA。

## 基线大纲（`OUTLINE_BASELINE`：15 个主体章节候选）

| CH-BASE | 拟定章名 | 中心回答 | 独有贡献 | 前置章 | 关键 CLM/SRC | 对应 RC |
|---|---|---|---|---|---|---|
| `CH01-BASE` | 从膜电位到最小 LIF 神经元 | 为何牺牲动作电位波形换取可规模化的状态模型 | 生物到数学抽象起点 + Leak/Integrate/Fire 实验 | 序章 | CLM-001,002 / SRC-007,013 | RC-01 |
| `CH02-BASE` | 定点数与冻结语义 | 硬件如何处理 0.22 且为何“都叫 LIF”不够 | 位宽误差 + `>=`/`>` 与更新次序语义契约 | CH01 | CLM-003,004 / SRC-007 | RC-02 |
| `CH03-BASE` | 公理设计与 AI 工程方法专章 | 如何在硬件开发前做 FR/DP 分解与 AI 协作治理 | 集中提前讲述 ADD 8 个 FR/DP 矩阵与文档治理 | CH02 | CLM-012,013 / SRC-003,017 | RC-07 |
| `CH04-BASE` | 组合逻辑、时钟与寄存器 | 电路如何记住上一刻膜电位 | 触发器、真值表、时钟边沿与 `state`/`next_state` | CH02 | CLM-005 / SRC-007 | RC-03 |
| `CH05-BASE` | SystemVerilog 与第一个 RTL 神经元 | 如何用文本描述并行硬件 | `clocked_accumulator.sv` 与 `tutorial_if_neuron.sv` | CH04 | CLM-006 / SRC-006,007 | RC-04 |
| `CH06-BASE` | 测试平台、波形与分层验证 | 怎样用软件真值验证硬件电路 | testbench 分离、VCD 波形、L0–L7 验证链 | CH05 | CLM-007 / SRC-004,007 | RC-04 |
| `CH07-BASE` | 时间复用与虚拟神经元 | 有限物理算力怎样扩展到大量神经元 | state RAM + 调度器，时间换面积 | CH06 | CLM-008 / SRC-008 | RC-05 |
| `CH08-BASE` | 脉冲队列、背压与稀疏突触表 | 怎样避免漏事件且跳过无连接突触 | 有界 FIFO 背压 + CSR 式稀疏源索引 | CH07 | CLM-009,010 / SRC-008 | RC-06 |
| `CH09-BASE` | 事件驱动之旅与架构回望 | 单个脉冲如何在网络中完成全链路因果传播 | 4 神经元手算事件机 | CH08 | CLM-011,012 / SRC-008,003 | RC-06, RC-07 |
| `CH10-BASE` | 仿真不是芯片与 FPGA 板 | 为何仿真通过的电路在芯片上会超时 | Yosys 综合、关键路径预算、KV260 硬件壳边界 | CH09 | CLM-014,015,016 / SRC-005,009 | RC-08 |
| `CH11-BASE` | SoC 对话、BRAM 与板级重放 | 电脑主机怎样把网络写入 FPGA 并读回 | PS/PL 双域、GPIO 环回、同步读 BRAM 与小网重放 | CH10 | CLM-017,019 / SRC-005,011 | RC-08 |
| `CH12-BASE` | KV260 零基础实体连线与排障专章 | 如何插电源、写 SD 卡、读串口与逐层查错 | 全部 11 个 LAB-HW 的实体操作命令与流水线清单 | CH11 | CLM-016,017 / SRC-004,011 | RC-08 |
| `CH13-BASE` | 内存层次、DDR 与 AXI 子集 | 为何数据搬运决定大容量网络上限 | 内存层次、突发 vs 随机、AXI 握手与 DMA 门禁 | CH11 | CLM-018 / SRC-009,011 | RC-08 |
| `CH14-BASE` | MaleCNS 连接组与镜像校验 | 真实果蝇大脑数据怎样无损装进硬件 | MaleCNS/FlyWire 科学背景、图转化、SHA-256 清单 | CH13 | CLM-020,021,022 / SRC-010,014,016 | RC-09 |
| `CH15-BASE` | 规模瓶颈、闭环与三平台对比 | 规模放大与接入真实环境后如何科学评估硬件 | 利用率模型、热点、1D 闭环与 CPU/GPU/FPGA 协议 | CH14 | CLM-023 / SRC-004,010 | RC-10 |

## 单章不补写消融试验（`AB-001`–`AB-015`）

| AB-ID | 消融操作 | 理解差异 | 论证 / 证据差异 | 行动差异 | 连贯 / 叙事资产 / 风险差异 | 确切损失与可替代位置 | 初判 |
|---|---|---|---|---|---|---|---|
| `AB-001` | DROP `CH01-BASE` | `CRITICAL_LOSS` | `CRITICAL_LOSS` | `CRITICAL_LOSS` | `CRITICAL_LOSS` | 全书丧失从神经生理到 LIF 的数学起点，RC-01 崩溃，无替代章节 | `KEEP` |
| `AB-002` | DROP `CH02-BASE` | `CRITICAL_LOSS` | `CRITICAL_LOSS` | `CRITICAL_LOSS` | `CRITICAL_LOSS` | 读者无法理解硬件为什么不能直接跑 float，也失去语义冻结动机（RC-02）；RTL 位宽全无来源 | `KEEP` |
| `AB-003` | DROP `CH03-BASE` | `REPAIRABLE_GAP`（过早集中讲 8 个 FR/DP 抽象矩阵时读者尚未见 FIFO、DDR 和连接组，只能背概念） | `NO_MATERIAL_CHANGE`（全部 CLM-012 均在后文实体系统有更好锚点） | `REPAIRABLE_GAP` | **正向改善**：删去独立抽象方法论章节反而避免早期纯概念停顿；把“为何做契约”留给 `CH02`，把完整的 8-FR/DP 下三角矩阵与 4 项已接受耦合放在读者刚组装完神经元与事件机器的 `CH08`（原 `CH09-BASE`）揭示 | 唯一独有信息（MIT 公理定义与 AI 分工原则）可完美合并入 `00_PROLOGUE`、`CH02` 与 `CH08` | **`MERGE`** |
| `AB-004` | DROP `CH04-BASE` | `CRITICAL_LOSS` | `REPAIRABLE_GAP` | `CRITICAL_LOSS` | `CRITICAL_LOSS` | 生命科学读者在没学过时钟和寄存器时直接撞上 SystemVerilog 非阻塞赋值，违反 Learning Independence Axiom，RC-03 丢失 | `KEEP` |
| `AB-005` | DROP `CH05-BASE` | `CRITICAL_LOSS` | `CRITICAL_LOSS` | `CRITICAL_LOSS` | `CRITICAL_LOSS` | 全书没有具体 RTL 代码实例，RC-04 无法落地 | `KEEP` |
| `AB-006` | DROP `CH06-BASE` | `CRITICAL_LOSS` | `CRITICAL_LOSS` | `CRITICAL_LOSS` | `CRITICAL_LOSS` | 缺少硬件如何对照软件 oracle 验证的核心方法（testbench 与 VCD），RC-04 失效且违背“可验证硬件”核心承诺 | `KEEP` |
| `AB-007` | DROP `CH07-BASE` | `CRITICAL_LOSS` | `CRITICAL_LOSS` | `REPAIRABLE_GAP` | `CRITICAL_LOSS` | 无法解释为何有限硬件能模拟 16 万级神经元，RC-05 丢失 | `KEEP` |
| `AB-008` | DROP `CH08-BASE` | `CRITICAL_LOSS` | `CRITICAL_LOSS` | `CRITICAL_LOSS` | `CRITICAL_LOSS` | 失去有界队列背压与稀疏连接查找，RC-06 丢失 | `KEEP` |
| `AB-009` | DROP `CH09-BASE` | `CRITICAL_LOSS` | `CRITICAL_LOSS` | `CRITICAL_LOSS` | `CRITICAL_LOSS` | 缺少把前面组件连成事件因果链的四神经元实例，且合并进来的公理矩阵将无处落脚 | `KEEP` |
| `AB-010` | DROP `CH10-BASE` | `CRITICAL_LOSS` | `CRITICAL_LOSS` | `CRITICAL_LOSS` | `CRITICAL_LOSS` | 混淆逻辑仿真与真实芯片时序、综合及开发板边界，RC-08 关键半环缺失 | `KEEP` |
| `AB-011` | DROP `CH11-BASE` | `CRITICAL_LOSS` | `CRITICAL_LOSS` | `CRITICAL_LOSS` | `CRITICAL_LOSS` | 失去 SoC 双域通信、同步读 BRAM 和板级重放原理，RC-08 断裂 | `KEEP` |
| `AB-012` | DROP `CH12-BASE` | `NO_MATERIAL_CHANGE`（物理实验的核心架构概念已在 `CH09`/`CH10`/`CH11` 讲透） | `NO_MATERIAL_CHANGE` | `REPAIRABLE_GAP`（实际插线供电步骤、Vivado 预检命令、十层故障排查与 12 V / `u-dma-buf` 安全边界仍需保留供手头有板读者查询） | **叙事显著受损风险（若留作正文）**：逐条流水账式的连线、SD 卡烧录与报错排查清单插入硬件原理解析和 DDR 瓶颈之间，会中断全书向“外部内存与连接组”的推进 | 将概念原理保留在 `CH09`–`CH11`（含 12 V 供电与复位边界说明），把操作命令、引脚表与十层排障手册**完整转入《附录一》（`APP01_KV260_LAB_GUIDE.md`）**，既保安全操作又不拖慢主线 | **`MOVE_NOTES` + `MERGE`** |
| `AB-013` | DROP `CH13-BASE` | `CRITICAL_LOSS` | `CRITICAL_LOSS` | `CRITICAL_LOSS` | `CRITICAL_LOSS` | 失去内存层次、DDR 突发对比、AXI `VALID/READY` 握手的物理基础，无法解释第 12–13 章大容量连接组为何受限于搬运而非计算 | `KEEP` |
| `AB-014` | DROP `CH14-BASE` | `CRITICAL_LOSS` | `CRITICAL_LOSS` | `CRITICAL_LOSS` | `CRITICAL_LOSS` | 北极星主题“真实果蝇 MaleCNS 连接组”消失，RC-09 崩溃 | `KEEP` |
| `AB-015` | DROP `CH15-BASE` | `CRITICAL_LOSS` | `CRITICAL_LOSS` | `CRITICAL_LOSS` | `CRITICAL_LOSS` | 无法解释瓶颈移动、闭环世界与公平对比，全书收束停在静态数据加载，RC-10 丢失 | `KEEP` |

## 联合删除合并复测与精简目录（`OUTLINE_MINIMAL`）

执行 `AB-003`（`MERGE` 至序章、第 2 章与第 8 章）及 `AB-012`（`MOVE_NOTES/MERGE`：概念留第 9–11 章，操作细则移入《附录一》）后的正式目录为：**序章 + 13 章主体（`CH01`–`CH13`）+ 尾声 + 2 份参考附录（`APP01`、`APP02`）**。

1. **全书能力 RC 覆盖联合复测**：
   - `RC-01` → `CH01` (`CLM-001, 002`)
   - `RC-02` → `CH02` (`CLM-003, 004`)
   - `RC-03` → `CH03` (`CLM-005`)
   - `RC-04` → `CH04`, `CH05` (`CLM-006, 007`)
   - `RC-05` → `CH06` (`CLM-008`)
   - `RC-06` → `CH07`, `CH08` (`CLM-009, 010, 011`)
   - `RC-07` → `00_PROLOGUE`, `CH02`, `CH08` (`CLM-012, 013`)
   - `RC-08` → `CH09`, `CH10`, `CH11` + `APP01` (`CLM-014..019`)
   - `RC-09` → `CH12` (`CLM-020, 021, 022`)
   - `RC-10` → `CH13` + `14_EPILOGUE` (`CLM-023`)
2. **逆向理解重建检验（`AGENT_STRUCTURAL_SIMULATION`）**：
   假设一位具备大学基础神经生理学与基本 Python 常识、但从未学过 Verilog 与 FPGA 的读者从头顺读：
   - 序章理解目标（运行连接组约束脉冲网）与方法（三层翻译＋人为架构与真值负责）；
   - 第一部（CH01–CH02）在熟悉的 Python 中完成模型简化、有限位宽定点数与语义冻结；
   - 第二部（CH03–CH05）跨过“程序变量→时钟寄存器→SystemVerilog RTL→测试平台与波形”的第一座桥梁；
   - 第三部（CH06–CH08）跨过“单神经元→时间复用→FIFO 背压/CSR 稀疏→事件驱动机制与公理设计全图”的第二座桥梁（此时方见 FR1–FR8 全矩阵，前 5 个 FR 已被亲手走通，概念不再空洞）；
   - 第四部（CH09–CH11 + APP01）完成“仿真→综合→KV260 SoC 与 BRAM→DDR 与 AXI 突发传输”的物理世界映射；
   - 第五部与尾声（CH12–CH13 + 14_EPILOGUE）装载 MaleCNS 连接组镜像、测量规模瓶颈、搭建闭环并学会公平比较三类计算平台；附录随时供实板操作与术语追踪查用。
   无前置断裂，亦无单靠删章造成的提纲化干瘪。
3. **转交 S06 的章内嫌疑防御内容清单**：原 23 课 Notebook 中反复出现的“本课概念账本表”、“今天暂时不学什么”预告栏、重复的“本模型不是正式 MOD-xxx”大段声明，以及“AI Task / Exit Ticket / Project Trace”教学模板框，将在 S06 `CHAPTER_UNIT_MAP.md` 与 `CHAPTER_ABLATION_PLAN.md`（T23）中作为 `DSET` 重点排查与清理，绝不直接照搬成图书正文。

## 关卡结论

- **`A-GATE`**：**`PASS`**（已冻结基线与 10 项 RC，完成 15 章逐章无补写消融与联合复测，全部损失均有依据修复，叙事资产图谱保持完整厚度；明确标记为 `AGENT_STRUCTURAL_SIMULATION`）
- **`G05`**：**`PASS`**（`G01`–`G04` 均已 PASS，`A-GATE=PASS`）
