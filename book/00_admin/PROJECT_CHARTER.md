# Project Charter (T01)

- **项目名称**：《从膜电位到硅：面向生命科学者的 FPGA 果蝇脑工程入门》（暂定工作书名）
- **版本 / 标识**：`EDITION_ID=fpga-flybrain-zh-CN`｜`EDITION_MODE=SOURCE_ORIGINAL`
- **`WORKING_LANGUAGE / SOURCE_LANGUAGE / TARGET_LANGUAGE / TARGET_LOCALE`**：`zh-CN / zh-CN / UNDECIDED / UNDECIDED`
- **`RESEARCH_AUDIENCE / RESEARCH_MARKET / RESEARCH_LANGUAGE / MARKET_SCOPE`**：
  - `RESEARCH_AUDIENCE`：具有生命科学、医学、神经科学或生物医学工程本科基础，熟悉膜电位、动作电位、阈值、不应期与基础微积分/矩阵，但无数字硬件、SystemVerilog、FPGA、AXI/DDR 背景的学习者（`HYPOTHESIS`，由本地 `URD.md` / `PROJECT_BIBLE.md` 与 S02 公开社区需求调查共同支持）。
  - `RESEARCH_MARKET`：Amazon US 及公开中英文计算神经科学、FPGA 入门与神经形态工程教材市场（`PROVISIONAL`）。
  - `RESEARCH_LANGUAGE`：`zh-CN` 与 `en-US` 对照检索。
  - `MARKET_SCOPE`：`PROVISIONAL`（母稿先以 `zh-CN` 完成，因 KDP 不支持简体中文，最终发行语种与市场由出版者确定后再触发 `L08` 派生与对应市场重查）。
- **`PUBLICATION_AUDIENCE / PUBLICATION_MARKET`**：`UNDECIDED`
- **读者问题与处境**：生命科学背景的学习者读懂神经生理教材，却在遇到计算神经建模、AI 硬件、脉冲神经网络加速器或 FPGA 实验板时被三重门槛挡住：概念直接默认计算机体系结构常识、多概念同时涌入导致认知超载、教程停在纯理论公式或纯硬件接口而无法把“生物神经元→数学模型→RTL 电路→实体 FPGA 内存与连接组”连成一条可验证路径。
- **书型**：`EXPLANATORY`（主） + `PRACTICAL`（辅）——以清晰的三层翻译解释和有来源的机理拆解为主干，以可复现的 Python 数值参考、SystemVerilog 教学硬件模型与 AMD Kria KV260 分层实操路径为实践骨架；不写虚构人物故事或假冒记者访谈。
- **主承诺（读者读完与可观察收获）**：
  1. 掌握“生物语言 → 数学模型 → 数字硬件”的三层翻译方法，能把漏电积分发放（LIF）模型映射到有限位宽定点数、状态寄存器与 SystemVerilog 寄存器传输级（RTL）电路，并用测试平台（testbench）和波形验证软硬件一致。
  2. 理解大规模神经形态硬件为什么不能靠“复制十万份神经元电路”实现，掌握时间复用、有界脉冲队列（FIFO）与背压、压缩稀疏行（CSR）样式的稀疏突触查找，以及基于公理设计（FR/DP）的系统分层解耦原则。
  3. 看清从仿真走向真实 FPGA 开发板（以 AMD Kria KV260 为参考载体）时综合/时序、软件域与可编程逻辑域通信、片上 BRAM、外部 DDR 突发传输及 AXI 握手子集的物理边界，理解 MaleCNS 果蝇连接组如何转化为可校验的硬件镜像并在闭环环境与跨平台基准协议下接受测量。
- **明确不承诺的结果**：
  1. **不承诺复制完整生物学果蝇脑或模拟意识**，也不教授 Hodgkin–Huxley 级全离子通道生物物理仿真、晶体管物理或自研芯片流片。
  2. **不承诺本书内容代表已完成全量 16.67 万神经元 MaleCNS 上板实测或已获得实体 KV260 实验通过结论**；书中明确区分“已实现并在仓库/开源工具链检查的教学材料与硬件契约”和“尚待实体板跑通与正式产品实现的里程碑”。
- **读者最强替代品（待 S02 实访检验）**：
  1. 在线开源计算神经科学教材（如 Gerstner et al. *Neuronal Dynamics*）与社区 SNN 教程（如 *Practical Spiking Neural Networks*）：讲清神经元动力学，但通常止步于软件/GPU 仿真，不系统教授从零到 RTL 与 FPGA 的数字硬件与外部内存路径。
  2. 传统 FPGA/SystemVerilog 入门教材（如 Pong P. Chu 系列）：直接按硬件工程师顺序讲数字逻辑与外设，假设读者先懂体系结构，与生命科学神经生理直觉脱节。
  3. 神经形态工程学术专著与综述：默认读者已具备电路与 VLSI 基础，不按“单课单核心新概念”的独立性公理编排零基础入门梯度。
- **中心命题与最强反例**：
  - 中心命题：对于跨学科入门者而言，脉冲神经形态硬件不是“用电路炫技加速生物学”，而是一次受严格契约约束的分层工程翻译——先把模型语义与位宽误差在软件中冻结，再把空间复杂度折叠为时间复用与事件驱动流，最后把数据移动成本从片上逻辑延伸到外部内存层次与真实连接组约束。
  - 最强反例：第一，对于不需要低延迟闭环事件流或已有成熟 GPU 集群训练推理的场景，盲目上 FPGA 开发可能得不偿失，必须在统一工作负载与功耗边界下与 CPU/GPU 公平对照；第二，本书核心教学载体依托公开仓库与文档契约，其中 KV260 的实操步骤若无实体开发板只能停留在本地仿真与原理理解，且实体板物理证据在仓库当前阶段尚未全部跑完。
- **主题中必须依赖真实采访或现场的内容**：无。本书定位为开源工程教材的书籍化重构与公开科学文献综合，不依赖记者专访、虚构教室对白或线下读者测试。涉及真实人名或论文结论处，全部源自可公开访问的学术论文、官方手册与仓库既有公开文档。
- **可联网核查研究问题（RQ-001—RQ-008）**：
  - `RQ-001`：Amazon US 与开源社区中面向计算神经科学、SNN 与 FPGA 硬件的同类图书/教材实际可见结构、受众定位与空白在哪里？
  - `RQ-002`：Amazon KDP 当前官方对简体中文（`zh-CN`）、繁体中文（`zh-TW`）与生成式 AI 辅助/生成内容的正式规则是什么？
  - `RQ-003`：Janelia MaleCNS 果蝇中枢神经系统连接组项目（Berg et al., *Cell* 2026 及 `male-cns.janelia.org`）公开展示的神经元数、突触数与细胞类型数具体是多少？
  - `RQ-004`：FlyWire 果蝇全脑连接组论文（Schlegel et al., *Nature* 2024）在细胞类型注释与跨连接组比较中的公开定位是什么？
  - `RQ-005`：EPFL《Neuronal Dynamics》在线教材（Gerstner et al.）第 1.3 节对 Integrate-and-Fire / LIF 模型的标准表述与本项目 `LSN-001~003` 数学简化有何对应？
  - `RQ-006`：MIT Axiomatic Design 主页对 Independence Axiom 与 Functional Requirement / Design Parameter（FR/DP）的核心定义是什么？
  - `RQ-007`：AMD Kria KV260 Starter Kit（UG1089）官方公开文档对板卡构成（K26 SOM + carrier）、12 V / 3 A 供电、J4/J3/J11/J10/SW2/DS34 及 carrier revision 的官方说明是什么？
  - `RQ-008`：本项目仓库当前实际完成了哪些教学资产（`LSN-001~023`、`LAB-HW-00~10`、`rtl/learning/`、`boards/kv260/`）？哪些尚处于 documentation-first 待实体验证或正式产品未完成状态？
- **未知信息与实质限制**：
  1. 最终发行语种与渠道尚未确定（KDP 不支持简体中文）。
  2. 本地运行环境缺少 `pandoc` 与 `epubcheck`，本次无法生成并校验 `.epub` 成品。
  3. KV260 物理板上 `T-HW-001~010` 实测、Vivado 2026.1 升级基线与 Ubuntu 24.04 官方镜像预计算 SHA-256 在仓库中尚待实体 dry-run，写作中必须据实标示为“已冻结的实验设计与检查契约，尚待实体硬件跑通”，不能伪称“已实板测得”。
- **立项决策与 G01 依据**：`G01=PASS`（读者假设、双维边界、非虚构解释＋实用书型、MIT 许可基础上的工作区材料路径、无采访依赖与 8 个可联网研究问题均已明确；市场需求验证留交 S02，不把假设充作既成事实）。
