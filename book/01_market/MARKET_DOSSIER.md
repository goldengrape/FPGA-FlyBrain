# Public Market Dossier (`MARKET_DOSSIER.md`, T02)

- **采集日期**：`2026-11-25`（PST）
- **`RESEARCH_AUDIENCE`**：具有生命科学、医学、神经科学或生物医学工程本科背景（知晓膜电位、动作电位、阈值、突触与基本微积分/矩阵），但无数字硬件设计、Verilog/SystemVerilog 或 FPGA 开发经验的学习者。
- **`RESEARCH_MARKET` / `RESEARCH_LANGUAGE` / `MARKET_SCOPE`**：`Amazon US 与公开中英文计算神经科学、FPGA 技术书及开源教材生态` / `zh-CN & en-US` / `PROVISIONAL`
- **检索边界与暂定原因（`MARKET_HYPOTHESIS_REASON`）**：
  - 实访 KDP 官方页面 `https://kdp.amazon.com/en_US/help/topic/G200673300`（QRY-006）确认：**Amazon KDP 不支持简体中文（`zh-CN`）电子书或纸书**；仅支持繁体中文（Beta，仅限横排 eBook `.doc/.docx`）及英文等语种。因此本次先以中文完成研究母稿与全书设计；`PROVISIONAL` 调研结论仅在研究范围内成立，待出版者选定最终出版语种（如转英文版 `en-US` 发行 KDP，或将中文版交其他允许简体中文的渠道）时，必须按 `L08` 对目标市场重做 G02 实查。
  - **严格禁止推理限制**：本台账绝不从搜索排名（BSR）、评论数量或平台摘要推断任何竞争图书的销量、收入或市场规模；所有竞品结论仅限公开页面及检索可见内容。

## 竞品与主要替代方案对比

| 竞品 / 替代方案 | 真实 URL | 作者 / 版本 | 公开可见标题与定位承诺 | 实际可见内容与门槛特征 | 采样范围与偏差说明 | 采集时间 |
|---|---|---|---|---|---|---|
| *Neuronal Dynamics*（开放在线教材） | `https://neuronaldynamics.epfl.ch/online/` | Wulfram Gerstner, Werner M. Kistler, Richard Naud, Liam Paninski（Cambridge University Press 在线版） | *From single neurons to networks and models of cognition*；提供 Python 练习与讲义 | 第 1.3 节详尽讲解 LIF 公式与阈值机理（已直接打开 `Ch1.S3.html` 核对），含 Python 练习，但不涉及定点数位宽、RTL 电路、FPGA 板上验证或外部 DDR 瓶颈 | 仅核对目录页与第 1.3 节原文；属权威免费学术教材，无商品评论体系 | 2026-11-25 |
| *Practical Spiking Neural Networks*（开源互动教材） | `https://snnbook.net/` | Ramashish Gaurav, Jens Egholm Pedersen, Petrut Bogdan（`v0.8` 草案，CC-BY-4.0） | 手把手介绍 SNN 设计、训练与模拟/硬件部署 | 直接打开主页与 Topic 1 确认：涵盖基础神经元模型、替代梯度训练与硬件部署大纲，目前标注为 `Version 0.8 - Work In Progress`；偏向 PyTorch/SNN 框架与一般部署，不从布尔逻辑、SystemVerilog 到 KV260 BRAM/AXI 逐层拆解 | 仅打开主页与 `/topics/foundations`；未付费或无法打开未发布章节 | 2026-11-25 |
| *FPGA Prototyping by SystemVerilog Examples*（工程教材） | 检索摘要（QRY-002，Wiley / Amazon / CSU Ohio） | Pong P. Chu | 面向计算机/电子工程学生的 SystemVerilog 与 FPGA SoC 原型设计教材 | 按检索摘要，默认读者已掌握组合/时序数字逻辑与 C/C++ 类编程，从硬件工程师路线讲外设与微处理器，不涉及神经生理学或连接组图计算 | **未直接打开全书正文**，仅据公开课程大纲与检索摘要；存在工程课程视角偏差 | 2026-11-25 |
| *Event-Based Neuromorphic Systems* & `snnTorch` 生态 | 检索摘要（QRY-003，Liu et al. / Jason Eshraghian） | Shih-Chii Liu 等；Jason Eshraghian | 类脑视觉/听觉芯片、AER 与 PyTorch 生态 SNN 训练部署教程 | 学术专著假设电路与亚阈值晶体管背景；`snnTorch` 依赖 PyTorch 张量与高层次综合（HLS）管线，缺少针对生物学生的单步 RTL 波形与物理板卡故障分层教学 | **仅检索摘要**，未逐章打开商业出版物与全部 Colab 笔记本 | 2026-11-25 |
| 中文 SNN/FPGA 文献与开源文档（SpikingJelly / 《软件学报》综述） | 检索摘要（QRY-005） | 李国齐、田永鸿团队等 | 面向中文开发者的 SNN 深度学习框架与边缘部署综述 | SpikingJelly（惊蛰）聚焦 PyTorch 深度学习与硬件加速接口；中文 FPGA 图书多从深度学习矩阵乘法或纯 Verilog 语法切入，少有面向生命科学本科生的完整“膜电位→硬件→连接组”跨学科书 | **仅检索摘要**，中文技术社区讨论多偏工程实现者而非生物专业学生 | 2026-11-25 |

## 公开学习者讨论与痛点采集（附严格偏差披露）

- **来源与检索式**：`QRY-004`（Reddit `r/FPGA`、`r/Verilog` 公开讨论摘要，涉及生命科学/软件背景学习者转入 FPGA 的困难）。
- **核心观察（仅归属公开论坛讨论汇总，不作为真人访谈或总体统计）**：
  1. **思维范式障碍**：熟悉 Python/MATLAB 顺序执行的科学背景学生，最容易把 Verilog/SystemVerilog 当成普通软件语言来写循环，忽略硬件的并行本质（“Verilog is not a programming language; it is a Hardware Description Language”）。
  2. **工具链与调试落差**：生物学/计算软件背景者习惯用 `print()` 调试，面对 Vivado 工程设置、`.xdc` 约束、综合报错以及必须另写 testbench 看波形时极易卡死。
  3. **知识断层**：生科培养方案很少覆盖布尔代数、触发器、有限状态机与定点数饱和/量化，直接看懂神经网络加速器论文十分吃力。
- **采样偏差**：`r/FPGA` 样本集中于英语互联网主动发帖求助的进阶自学者或工程师，不能代表国内高校全体生命科学专业学生，也不能量化市场购买意愿。

## 反例审查：读者是否已有更好免费方案？

- **支持免费替代的强反例**：如果读者只需要在电脑上用 Python 跑计算神经模型，EPFL *Neuronal Dynamics* 和 SpikingJelly 已是免费且高度权威的方案；如果读者已是电子工程系学生，Pong P. Chu 或 Harris & Harris 加上 HDLBits 足以解决数字电路训练。
- **本书仍然不可替代的具体缝隙**：目前缺少一部**不把数字逻辑和体系结构当成默认前提、也不止步于软件深度学习框架**的跨学科叙事指南——它必须从生物学学生熟悉的静息电位与动作电位出发，遵守“每次只跨一个主要新概念”的认知梯度，同时用真实开源仓库里可验证的 Python/SystemVerilog 代码与 KV260 物理实验边界做支撑。

## 定位候选（1–2 项）

- **定位 A（推荐用于母稿与后续双语出版）**：**《从膜电位到硅》跨学科神经形态硬件工程入门书**。面向具备基础生理学与 Python 常识的读者，以“三层翻译（生物→数学→硬件）＋单概念阶梯＋分层验证（浮点→定点→RTL 仿真→FPGA 上板与连接组镜像）”为核心路线，填补生命科学与数字硬件之间的跨学科桥梁空白。
- **定位 B（备选工具导向）**：纯 AMD Kria KV260 SNN 实战手册。**不推荐作为主定位**：原因在于仓库内真实 KV260 板上实验尚待教师/作者实地 dry-run（且 KDP/大众跨学科读者不一定拥有实体 KV260），若把卖点押注在“实板操作手册”，既与当前证据深度不符，也会缩小读者群。

## 市场关卡判定

- **`MARKET_SCOPE`**：`PROVISIONAL`
- **`G02`**：**`PASS`（仅限研究范围 / PROVISIONAL SCOPE）**——已实际访问 EPFL *Neuronal Dynamics*、*Practical Spiking Neural Networks* 与 KDP 官方页面，记录搜索路径、强反例与采样偏差，未编造销量或访谈。**若后续决定正式出版渠道与语种（如 KDP 英文版或繁体版），必须按对应目标市场重查竞品与读者评论。**
