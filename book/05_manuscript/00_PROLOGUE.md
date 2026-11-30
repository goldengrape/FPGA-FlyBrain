# 序章｜把一只果蝇的大脑翻译成硅片

学习生命科学的人，熟悉细胞膜两侧的电位差、突触后电位的叠加与衰减，以及膜电位跨过阈值后爆发的动作电位。可一旦推开神经形态计算（neuromorphic computing）或人工智能硬件的大门，迎面而来的却是截然不同的词库：寄存器传输级（RTL）、有限位宽定点数、先进先出队列（FIFO）、块随机存取存储器（BRAM）、双倍数据速率内存（DDR）、高级可扩展接口（AXI）。两个学科明明都在描述同一个脉冲传递系统，中间却横着一道很少有人系统架桥的沟壑。

传统计算机体系结构教材往往默认读者受过数字逻辑与微处理器训练，生命科学教材又往往止步于生理现象或软件模拟。本书的任务就是架起这座桥：带着具备大学基础生理学、微积分和矩阵常识，却从未写过一行硬件代码的读者，从单个神经元的离散膜电位方程出发，一步步亲手推演、验证并理解一套运行在**现场可编程门阵列（Field-Programmable Gate Array, FPGA）**上的脉冲神经系统，最终将目光投向由真实雄性果蝇中枢神经系统连接组（MaleCNS）约束的大规模网络。

书中的核心工程目标明确而克制：以真实生物学连接拓扑约束硅片上的脉冲神经网络计算，由普通电脑承担感觉输入编码、输出行为解码与实验控制，让硬件专心负责低延迟的脉冲传播与状态更新。这并不是试图复制完整的生物大脑，更不涉及意识上传或全离子通道生物物理模拟。果蝇之所以成为理想载体，在于现代连接组学已经将这只微小动物的中枢神经系统描绘到突触分辨率——美国霍华德·休斯医学研究所（HHMI）珍妮莉亚研究园区等团队构建的 MaleCNS 数据集在早期公开预览（2025 年 10 月 `v0.9`）之后，于 2026 年 6 月发布 `v1.0` 并于同年 9 月在《细胞》（*Cell*）发表完整雄性果蝇中枢神经系统论文（见附录三参考文献）；正式文献报道其涵盖约 `166,700` 个经校对的神经元（早期预印本报道 `166,691` 个）、`11,710` 种细胞类型（预印本 `11,691` 种），以及约 `2,560 万`条按神经元对聚合的有向连接边（对应约 `1.24–1.25 亿`个单突触接触点）。对计算与硬件学习者而言，这是一个既有真实生物拓扑复杂性、又在工程尺度上可分析的天然实验场。

要跨过生命科学与硬件工程之间的鸿沟，本书始终依托一种“三层翻译”视角。几乎每一个核心概念，都会在生物语言、数学语言与硬件语言之间建立对应关系：

| 生物语言 | 数学语言 | 硬件语言 |
|---|---|---|
| 膜电位（membrane potential） | 随时间演化的状态变量 $V$ | 寄存器（register）或存储器中的状态字 |
| 突触连接强度（synaptic weight） | 权重标量 $w$ | 有限位宽的定点数（fixed-point value） |
| 动作电位发放（action potential firing） | 阈值比较事件 | 比较器（comparator）与脉冲标志位 |
| 不应期（refractory period） | 状态更新约束条件 | 计数器（counter）或有限状态机 |
| 神经环路连接（neural connectivity） | 稀疏有向图（sparse graph） | 源索引表与邻接记录镜像 |
| 神经脉冲（spike） | 离散时间或异步事件 | 在队列（FIFO）中流动的消息包 |
| 神经系统（neural network） | 耦合动力系统 | 存储系统 + 算力单元 + 事件路由器 |

仅有翻译表还不够。跨学科自学者最常在两处跌倒：第一处是一口气同时遭遇三四个互为前置的新硬件概念——比如尚未搞清时钟边沿，就被迫同时阅读高级总线协议和板卡引脚约束；第二处是代码能跑却说不清它为什么算对，或者直接把人工智能生成的硬件代码照单全收，结果失去了对模型语义和工程边界的控制。

因此，本书遵循两项贯穿全书的工程纪律。第一项是“每次只跨一个主要新概念”的渐进顺序，并在软件向电路、单神经元向稀疏事件流、逻辑仿真向实体芯片、片上存储向外部内存这四处陡坡设置桥接章节。全书按“从计算神经元起步→构建数字硬件电路→组织大规模事件驱动计算机→走进真实 FPGA 与内存层次→接入连接组与公平对比”的五个阶段逐级展开，对应架构图如下：

<div style="max-width:820px; margin:1.2rem auto;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 820 170" role="img" aria-label="图 0-1：本书五个工程演进阶段总览" style="width:100%; height:auto; display:block;">
  <rect width="100%" height="100%" rx="8" fill="#f8fafc" stroke="#e2e8f0"/>
  <defs>
    <marker id="pro-arrow" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto">
      <path d="M0,0 L0,6 L7,3 z" fill="#2c4f6b"/>
    </marker>
  </defs>
  <g font-family="sans-serif" font-size="13" text-anchor="middle">
    <rect x="14" y="42" width="136" height="84" rx="8" fill="#eef4fa" stroke="#3c6e91" stroke-width="1.8"/>
    <text x="82" y="70" font-weight="bold" fill="#1b354b">第一部：计算神经元</text>
    <text x="82" y="92" fill="#2d4c66">LIF · 定点数</text>
    <text x="82" y="110" fill="#2d4c66">冻结语义契约</text>

    <rect x="178" y="42" width="136" height="84" rx="8" fill="#e9f5ee" stroke="#387552" stroke-width="1.8"/>
    <text x="246" y="70" font-weight="bold" fill="#1b3b28">第二部：数字神经元</text>
    <text x="246" y="92" fill="#2b523b">时钟 · 寄存器</text>
    <text x="246" y="110" fill="#2b523b">RTL · 测试平台</text>

    <rect x="342" y="42" width="136" height="84" rx="8" fill="#fdf3e6" stroke="#b06b23" stroke-width="1.8"/>
    <text x="410" y="70" font-weight="bold" fill="#4f2f0d">第三部：事件网络</text>
    <text x="410" y="92" fill="#6b4114">复用 · FIFO · CSR</text>
    <text x="410" y="110" fill="#6b4114">公理设计解耦</text>

    <rect x="506" y="42" width="136" height="84" rx="8" fill="#f3eef9" stroke="#6c4b9e" stroke-width="1.8"/>
    <text x="574" y="70" font-weight="bold" fill="#32204f">第四部：实体与内存</text>
    <text x="574" y="92" fill="#48316d">综合时序 · KV260</text>
    <text x="574" y="110" fill="#48316d">BRAM · DDR · AXI</text>

    <rect x="670" y="42" width="136" height="84" rx="8" fill="#fceeee" stroke="#a33f3f" stroke-width="1.8"/>
    <text x="738" y="70" font-weight="bold" fill="#4f1b1b">第五部：连接组系统</text>
    <text x="738" y="92" fill="#6b2828">MaleCNS · 瓶颈</text>
    <text x="738" y="110" fill="#6b2828">闭环 · 基准协议</text>
  </g>
  <line x1="150" y1="84" x2="174" y2="84" stroke="#2c4f6b" stroke-width="2" marker-end="url(#pro-arrow)"/>
  <line x1="314" y1="84" x2="338" y2="84" stroke="#2c4f6b" stroke-width="2" marker-end="url(#pro-arrow)"/>
  <line x1="478" y1="84" x2="502" y2="84" stroke="#2c4f6b" stroke-width="2" marker-end="url(#pro-arrow)"/>
  <line x1="642" y1="84" x2="666" y2="84" stroke="#2c4f6b" stroke-width="2" marker-end="url(#pro-arrow)"/>
</svg>
</div>

第二项工程纪律是“分层真值与责任边界”。工程中允许借助人工智能工具编写样板代码、测试脚本和实验分析，但人始终掌握需求定义、模型假设、模块接口与验收标准。为了守住这条底线，整套系统先用 Python 浮点代码确立概念参考，再用定点数模型模拟硬件位宽误差，接着用硬件仿真波形逐拍比对软件真值，最后才进入参考开发板（AMD Kria KV260）的平台框架。

关于事实边界与工程进展，全书统一采用下表划分当前状态，避免在后续各章重复赘述：

| 工程层级与代表资产 | 当前验证状态 | 真实含义与边界说明 |
|---|---|---|
| **Python 数值模型与教学算例**（第 1–3、6–8、12–13 课及第 2/4 章定点 LIF 扩展代码） | **软件已运行验证** | 基于 `numpy` 与 Python 标准库实跑复现；其中第 12/13 章规模与对比表使用显式标注的合成契约参数，不充当真实芯片跑分 |
| **教学硬件 RTL 与平台壳源码**（`rtl/learning/`、`boards/kv260/rtl/`、测试台与 Vivado 块设计脚本） | **仿真、静态检查、Vivado 综合与真板 `LAB-HW-00~10` 实测通过** | 本机已通过 OSS CAD Suite（`Icarus Verilog 14.0`、`Verilator 5.055`、`Yosys 0.71+115`）全套教学仿真/综合检查；并于 2026-11-29 在实体 **AMD Kria KV260**（`revB`、`Vivado 2026.1`、`Ubuntu 24.04.2 LTS` `6.8.0-1015-xilinx`）完成 **LAB-HW-00~10** 全流程比特流实现与真板实测（`T-HW-001~011` 原始证据见 `boards/kv260/evidence/`） |
| **真实 MaleCNS 全脑基线**（DDR 状态表、稀疏连接镜像与定点 LIF） | **实体 KV260 差分通过** | 166,700 个神经元、25,582,938 条有向连接。三个有刺激时间步逐状态字、逐脉冲编号吻合。长期稳定性、突发吞吐与感觉行为闭环仍待验证 |

准备工作只要求带好神经生理学常识和读懂基础 Python 循环的耐心。现在先回到生命科学者最熟悉的起点：如果目标是在硅片上运行十余万个神经元的脉冲传播，单独一个神经元最少需要保留哪几条性质？
