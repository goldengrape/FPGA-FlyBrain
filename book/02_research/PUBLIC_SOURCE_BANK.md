# Public Source Bank (`PUBLIC_SOURCE_BANK.md`, T03)

本台账登记本项目桌面研究（Desk Research）阶段实际读取或检索的所有外部公开材料与本地工作区材料。未真正打开原件或仅见搜索引擎摘要的条目如实标注，绝不将二次转引或 AI 摘要升格为直接核验原件。

### MAT-001｜本地仓库《FPGA-FlyBrain》工程文档与规范体系
- **资料类别**：用户提供本地工作区公开仓库（MIT License）
- **直接发布者**：`FPGA-FlyBrain contributors`（本地仓库 commit `4dc3a4a9c3561b7112c32fd3d7654bfa9149fe26`）
- **文件路径 / 访问日期**：`README.zh-CN.md`、`docs/zh/{PROJECT_BIBLE,LEARNING_PATH,DOCUMENT_AUTHORITY,URD,ADD,MDD,TDD,RMD,ROADMAP,GLOSSARY,KV260_REFERENCE_PLATFORM,PHYSICAL_FPGA_LABS,LESSON_TEACHING_REVIEW}.md`；`2026-11-25`
- **实际打开**：`YES`；只检索到标题/摘要：`NO`
- **原文定位和简短准确摘要**：定义项目北极星目标（由 MaleCNS 连接组约束的脉冲神经网络运行于 FPGA，主机负责感觉输入/解码/可视化），严格确立 `FR1–FR8 / DP1–DP8` 下三角耦合矩阵、Learning Independence Axiom（每课至多一个主要陌生概念）、教学简化与正式实现的边界，并完整交代目前 `MOD-001~014` 与 `T-HW-001~010` 尚待完成的状态。
- **能支持的事实 / 不能支持的推论**：能支持项目全部设计决策、教学路径、冻结地址/格式规范与真实进度边界；不能支持“实体 KV260 实验已经跑通”或“正式 166.7K 网络已经上板测试”。
- **来源权利与隐私风险**：MIT License，无个人隐私风险。
- **对应**：`SRC-001`–`SRC-006` / `CLM-001`–`CLM-018` / `RQ-008`

### MAT-002｜本地仓库 23 课双语概念 Notebook（`lessons/zh/01..23`）与教学 RTL/TB
- **资料类别**：用户提供本地工作区代码与可执行教材
- **直接发布者**：`FPGA-FlyBrain contributors`
- **文件路径 / 访问日期**：`lessons/zh/01_membrane_to_lif.ipynb`–`23_cpu_gpu_fpga_benchmark.ipynb`、`rtl/learning/{clocked_accumulator,tutorial_if_neuron,fixed_lif_neuron}.sv`、`tb/learning/*.sv`；`2026-11-26`（各批次起草与全仓同步修订前完整读取代码与 Markdown）
- **实际打开**：`YES`；只检索到标题/摘要：`NO`
- **原文定位和简短准确摘要**：覆盖从 LIF 数学公式、定点数、语义冻结、组合/时序逻辑、SystemVerilog（含 16 位定点 `fixed_lif_neuron.sv` 教学扩展）、时间复用、有界 FIFO、CSR 稀疏查找、4 神经元事件机、综合与时序预算、内存层次、DDR、AXI 子集到连接组、缩放瓶颈、1D 闭环玩具模型与基准指标协议的全部具体算例、代码与 SVG 图解。
- **能支持的事实 / 不能支持的推论**：能准确支持全部教学数值算例、教学 RTL 代码与 2026-09-30 `LESSON_TEACHING_REVIEW.md` 134 项记录及本机实测 `check_rtl_learning.sh` / 自动化检验结果；第 19–23 课的合成缩放与基准数字明确标为教学契约模型，不得当作真实 166.7K FPGA 测量值。
- **来源权利与隐私风险**：MIT License，无隐私风险。
- **对应**：`SRC-007`–`SRC-010` / `CLM-019`–`CLM-034` / `RQ-008`

### MAT-003｜本地仓库 KV260 实体实验 Notebook 与板级支持脚本（`labs/zh/00..10` & `boards/kv260/`）
- **资料类别**：用户提供本地工作区板级教材与辅助脚本
- **直接发布者**：`FPGA-FlyBrain contributors`
- **文件路径 / 访问日期**：`labs/zh/00_vendor_toolchain_preflight.ipynb`–`10_axi_burst_measurement.ipynb`、`boards/kv260/rtl/*.sv`、`boards/kv260/constraints/bank45_gpio.xdc`、`boards/kv260/fixtures/lab08_four_neuron_replay_v1.json`、`boards/kv260/runtime/*`；`2026-11-25`
- **实际打开**：`YES`
- **原文定位和简短准确摘要**：提供基于 AMD Kria KV260（`xck26-sfvc784-2LV-c`）的 11 个零基础物理实验脚本、Bank 45 5-bit GPIO 引脚映射（`J11/J10/K13/F11/A12`）、`0xA0000000` BRAM、`0xA0010000` AXI GPIO loopback、`0xA0020000` AXI CDMA Simple DMA 与 `S_AXI_HP0_FPD` 256 KiB 连续与随机置换对比工作负载。
- **能支持的事实 / 不能支持的推论**：能支持上述冻结的接口契约、实验流程、静态 CI 校验与本机 Vivado 2026.1 BD 校验状态；不能推论已在真实 KV260 板卡上测出加速比或已完成 Ubuntu 镜像官方校验和核验。
- **来源权利与隐私风险**：MIT License，无隐私风险。
- **对应**：`SRC-011`–`SRC-012` / `CLM-035`–`CLM-041` / `RQ-007`, `RQ-008`

### MAT-004｜EPFL《Neuronal Dynamics》第 1.3 节（Integrate-and-Fire Models）
- **资料类别**：公开在线学术教材
- **直接发布者**：EPFL / Wulfram Gerstner 等（© Cambridge University Press 在线公开阅读）
- **URL / 访问日期**：`https://neuronaldynamics.epfl.ch/online/Ch1.S3.html`；`2026-11-25`
- **实际打开**：`YES`（HTTP 200，正文 28,438 字符）
- **原文定位和简短准确摘要**：第 1.3 节开篇指出神经元动力学可先近似为输入积分（summation/integration）与达到形式阈值 $\vartheta$ 触发脉冲的结合，漏电积分发放（LIF）模型剥离复杂离子通道细节以描述膜电位演化。
- **能支持的事实 / 不能支持的推论**：支持第 1 章对 LIF 作为经典简化现象学模型的学术渊源与缩写说明；不可复制其受版权保护的大段原文或图表。
- **来源权利与隐私风险**：在线版注明 Cambridge University Press 版权，仅作规范概念引用与事实核对，不复制原文段落。
- **对应**：`SRC-013` / `CLM-001` / `RQ-005`

### MAT-005｜Janelia Male CNS Connectome 门户与版本说明
- **资料类别**：公开科研项目官方门户与数据发布说明
- **直接发布者**：HHMI Janelia Research Campus (FlyEM)、University of Cambridge、MRC LMB、Google Research
- **URL / 访问日期**：`https://male-cns.janelia.org/`、`https://male-cns.janelia.org/release/`、`https://male-cns.janelia.org/build/dimorphism_overview/`（注：bioRxiv 预印本返回 HTTP 429 未能直接打开）；`2026-11-25`
- **实际打开**：门户与 Release Notes `YES`（HTTP 200）；具体全篇论文数字（166,691 神经元、约 1.25 亿突触、11,691 细胞类型）来自 `QRY-008` 搜索结果中对 Berg et al., *Cell* (2026) 的公开摘要与项目网站说明，已在台账中明确区分。
- **原文定位和简短准确摘要**：证实 MaleCNS v0.9 发布于 2025-10-05，v1.0 发布于 2026-06-08，正式 *Cell* 论文发表于 2026-09-03，数据集采用 CC-BY 许可，覆盖雄性果蝇完整中枢神经系统（视叶、中央脑与腹神经索），用于与雌性 FlyWire 连接组对比性二态结构。
- **能支持的事实 / 不能支持的推论**：支持 MaleCNS 公开存在、版本演进与全中枢神经系统规模级别；连接组只反映结构拓扑，不能直接等价为活体动态生理状态。
- **来源权利与隐私风险**：数据集为 CC-BY；书中不批量转贴原图或原始电子显微数据。
- **对应**：`SRC-014`, `SRC-015` / `CLM-042`, `CLM-043` / `RQ-003`

### MAT-006｜FlyWire 果蝇全脑连接组细胞类型论文（Schlegel et al., *Nature* 2024）
- **资料类别**：开放获取（Open Access）同行评审论文
- **直接发布者**：*Nature* / Philipp Schlegel 等与 FlyWire Consortium
- **URL / 访问日期**：`https://www.nature.com/articles/s41586-024-07686-5`（发表日 2024-10-02）；`2026-11-25`
- **实际打开**：`YES`（HTTP 200，可读取标题、作者与摘要正文）
- **原文定位和简短准确摘要**：报道雌性果蝇全脑连接组的系统性分层注释，共标注 8,453 种细胞类型（其中 3,643 种此前见于部分半脑 hemibrain 连接组，4,581 种为跨脑区新发现类型）。
- **能支持的事实 / 不能支持的推论**：支持第 12 章解释“连接组不仅有节点和边，还携带细胞类型与脑区元数据”，并与 MaleCNS 形成对比背景。
- **来源权利与隐私风险**：Open Access 论文，作准确数字引用与改写。
- **对应**：`SRC-016` / `CLM-044` / `RQ-004`

### MAT-007｜MIT 公理设计（Axiomatic Design）概念页
- **资料类别**：大学研究组公开网页
- **直接发布者**：MIT Axiomatic Design Group
- **URL / 访问日期**：`https://web.mit.edu/axiom/www/introduction.shtml`；`2026-11-25`
- **实际打开**：`YES`（HTTP 200，正文 6,512 字符）
- **原文定位和简短准确摘要**：明确划分 Customer / Functional / Physical / Process 四个域，定义 Functional Requirement（FR）、Design Parameter（DP）、Constraint（C），以及 Axiom 1（Independence Axiom）下 uncoupled 与 decoupled（按顺序调整 DP 满足 FR）设计。
- **能支持的事实 / 不能支持的推论**：准确支持序章与第 8 章关于公理设计、独立性公理与下三角解耦设计的概念来源；不可把软件设计效率夸大为商业成功保证。
- **来源权利与隐私风险**：公开教学网页，仅作概念定义引用。
- **对应**：`SRC-017` / `CLM-045` / `RQ-006`

### MAT-008｜AMD Kria KV260 Starter Kit (UG1089) 与 Amazon KDP 官方帮助页
- **资料类别**：硬件厂商官方文档（JS 门户）+ 出版平台官方帮助页
- **直接发布者**：AMD / Xilinx 与 Amazon KDP
- **URL / 访问日期**：`https://docs.amd.com/r/en-US/ug1089-kv260-starter-kit/Interfaces`、`https://kdp.amazon.com/en_US/help/topic/G200673300`、`https://kdp.amazon.com/en_US/help/topic/G200672390`；`2026-11-25`
- **实际打开**：KDP 两页 `YES`（HTTP 200，完整正文）；AMD UG1089 门户因需前端 JS 渲染仅返回 153 字符壳，标为 `INACCESSIBLE_RAW_HTML`，通过 `QRY-012` 搜索结果与本地 `docs/zh/KV260_REFERENCE_PLATFORM.md` 交叉印证 J12（12 V 电源）、J4（FTDI USB UART/JTAG）、SW2（POR_B SOM reset）、DS34（PS done LED）。
- **对应**：`SRC-018`–`SRC-020` / `CLM-046`–`CLM-048` / `RQ-002`, `RQ-007`
