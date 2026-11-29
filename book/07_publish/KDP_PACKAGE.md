# Publishing Package (`KDP_PACKAGE.md`, T13 / S10)

- **对应正文版本 / 根哈希 / 核查日期**：`fpga-flybrain-zh-CN` (`SOURCE_ORIGINAL`, `S09-REV3`) / `a4ea5c5b4edff156fff914d0ba1c28f48d96089168fccbd71daa99a6f8a6c518` / `2026-11-26`
- **EDITION_ID / 目标语言与市场现状**：`fpga-flybrain-zh-CN` / `SOURCE_LANGUAGE=zh-CN` / `TARGET_LANGUAGE=UNDECIDED` / `MARKET_SCOPE=PROVISIONAL`
- **当前平台闸门裁决 (`G10`)**：**`REWORK`**（原因见第四节：Amazon KDP 目前不支持简体中文电子书或纸质书，且商用版权归属、目标语言路线与生成式 AI 披露均需出版者签字裁定；本文件已完成面向读者的出版包装文字起草及政策证据查验，但**绝不冒充已满足 KDP 上架通过条件**）

---

## 一、拟定书名、副标题与内容简介（简体中文研究母稿版）

- **主标题**：《从膜电位到果蝇脑芯片》
- **副标题**：跨学科脉冲神经网络与 FPGA 硬件实现工程指南
- **英文参考拟译标题（仅供未来立项英文版参考，当前未启动译本）**：*From Membrane Potential to a Silicon Fly Brain: An Interdisciplinary Engineering Guide to Spiking Neural Networks on FPGA*

### 作品内容简介（面向读者之出版文案，已按 L01/L05/L07 审校）

一台普通电脑与一块可编程逻辑芯片之间，隔着的不只是一门硬件编程语言，更是一整套截然不同的时间观与存储观。对于具备大学基础生物学、微积分与编程常识，却从未写过一行硬件描述语言的读者而言，怎样从“细胞膜电位随时间漏电”这个经典公式出发，一步步走进寄存器、异步队列、外部内存总线与果蝇全脑连接组？

本书以开源工程项目 `FPGA-FlyBrain` 为依托，系统拆解将雄性果蝇中枢神经系统连接组（MaleCNS）映射为可综合 FPGA 脉冲计算系统的全链条设计方法：

- **第一部分建立确定性数值地基**：从生物膜电位方程出发，写出带阈值复位的离散更新循环，分析浮点数误差与 `Q4` / `Q8.8` 定点精度及移位衰减如何改变脉冲时刻，并落地纯整数参考模型 `simulate_q8_8_shift_lif` 冻结语义契约。
- **第二部分把变量翻译成时序电路**：区分无记忆组合逻辑与时钟边沿采样的寄存器反馈环，逐行解析 `clocked_accumulator` 与 `tutorial_if_neuron`，随后补全带移位衰减与饱和钳位的可综合 16 位有符号 `Q8.8` `fixed_lif_neuron` 模块，并介绍以 Python 真值模型、四态波形断言与分层金字塔检验硬件行为。
- **第三部分构造稀疏事件计算机**：解释如何用状态 RAM 与时间复用化解芯片面积瓶颈，结合有界 FIFO `valid/ready` 硬件握手、三类死锁防线与压缩稀疏行（CSR）查表跑通四神经元因果闭环，桥接安静期惰性漏电衰减公式，并从 MIT 公理设计视角揭示下三角可解耦架构图谱。
- **第四部分直面真实芯片与存储墙**：辨析建立与保持时间预算（含 `-0.80 ns` 违例含义），拆解参考开发板 AMD Kria KV260（`12 V / 3 A` 独立 `5.5 mm × 2.5 mm` 内正外负供电、散热/ESD/禁带电插拔 Pmod、`pl_clk0` PS 初始化规则）、开发机/PS 双域、`GPIO_TRI`、`0xA0000000` 同步读 BRAM、`0x01020201` 字节打包、AXI4 与非一致性 `u-dma-buf v5.5.0`（`O_SYNC` / `sync_mode`）门禁。
- **第五部分迈向科学连接组与公平对比**：依据 *Cell* 论文解释 MaleCNS（`~166,700` 个神经元、`11,710` 种细胞类型、`~2,560 万` 条聚合连接边与 `~1.24–1.25 亿` 突触接触点）及 FlyWire（`8,453` 类型）静态图结构，给出 K26 SOM（`2.88 MiB` 片上 RAM）× MaleCNS 全量存储与 DDR4 带宽可行性账本，并建立带清单与 SHA-256 的可溯源流水线及公平基准对比契约。

书末另附 KV260 实体实验速查与十层排查（含 `LAB-HW-00~10` ↔ `T-HW-001~011` 追踪）、双语工程术语及仓库源码映射，以及学术文献引用与一键复算验证附录。书中诚实标明物理开发板实测与正式量产模块尚待完成的工程里程碑，供硬件实验室与跨学科学习者沿着确定步骤继续推进。

### 销售承诺对应正文证据核验

| 销售文案核心表述 | 正文对应章节与定位 | 支撑事实记录 |
|---|---|---|
| “`Q4`/`Q8.8` 定点语义与 `simulate_q8_8_shift_lif`” | `CH02` `2.2`–`2.4` | `CLM-003`, `CLM-004`, `gen_review_assets.py` |
| “`clocked_accumulator`、`tutorial_if_neuron` 与可综合 `fixed_lif_neuron` RTL” | `CH04` `4.1`–`4.4` | `CLM-006`, `rtl/learning/*.sv` |
| “有界 `valid/ready`、三类死锁、惰性衰减与 MIT 下三角可解耦架构” | `CH07`–`CH08` | `CLM-009`–`CLM-012` |
| “`-0.80 ns` 时序、KV260 供电/`pl_clk0`、`0xA0000000`、`u-dma-buf`” | `CH09`–`CH11`, `APP01` | `CLM-014`–`CLM-018` |
| “FlyWire `8,453`、MaleCNS *Cell* 口径与 K26 全脑资源带宽账本” | `CH12`, `CH13`, `APP03` | `CLM-020`–`CLM-023`, `CLM-026` |
| “诚实标明物理实板与正式模块尚待完成” | `00_PROLOGUE` 总表, `14_EPILOGUE` | `CLM-019` |

---

## 二、建议元数据与试读样章选择

- **建议试读样章（仅基于实际文本提取）**：[`00_PROLOGUE.md`](file:///run/media/goldengrape/mobile_disk/code/FPGA-FlyBrain/book/05_manuscript/00_PROLOGUE.md)（共 1,787 中文字符）+ [`CH01.md`](file:///run/media/goldengrape/mobile_disk/code/FPGA-FlyBrain/book/05_manuscript/CH01.md)（共 2,659 中文字符）。
- **建议关键词候选（最多 7 组；注意若转向中文其他平台或未来英/繁体KDP，需按实际语种站点重新匹配）**：
  1. `脉冲神经网络` / `Spiking Neural Network`
  2. `FPGA 硬件设计` / `SystemVerilog RTL`
  3. `果蝇连接组` / `Drosophila Connectome MaleCNS`
  4. `计算神经科学工程` / `Neuromorphic Computing`
  5. `AMD Kria KV260` / `AXI DMA 存储架构`
  6. `数字电路与可编程逻辑`
  7. `跨学科硬件原型开发`
- **建议类目方向候选（平台帐号后台实际可选节点仍属 `ACCOUNT_UI_UNVERIFIED`）**：
  - Computers & Technology > Computer Hardware & Microprocessors > Logic Design / FPGA
  - Science > Life Sciences > Neuroscience / Computational Biology
  - Engineering > Electrical & Electronics > Digital Design

---

## 三、封面制作简报与素材版权边界

- **当前封面图片资产状态**：**未购买或生成外部图库封面图**（目前零版权纠纷资产；审稿 EPUB 内含由脚本基于 `Noto Sans CJK SC` 与 `Noto Serif CJK SC` 绘制的自研审稿封面图）。正文中含 15 幅原创原生矢量 `<svg>` 结构与数据图表。
- **建议封面设计方向（纯矢量几何风，由出版者制图或确认版权后交付）**：
  - 深炭黑与芯片深蓝为底，采用极简白色/金橙双色 SVG 连线：左侧为简约果蝇中枢神经节（视叶—中央脑—腹神经索）几何节点网络，经一条清晰三步折线转换桥梁过渡到右侧同步时钟脉冲与 BRAM/AXI 方格阵列。
  - 主标与副标字体须采用可确认商业授权的免费开源字体（如思源黑体 / Noto Sans CJK 等核实 SIL OFL 许可字体后由出版者制版）。

---

## 四、实访 KDP 官方政策记录与发行闸门说明

| 政策页标题 | 实访 URL | 实际访问时间与 HTTP 状态 | 关键适用条款实录 |
|---|---|---|---|
| **Supported Languages for Books** (`G200673300`) | `https://kdp.amazon.com/en_US/help/topic/G200673300` | `2026-11-25`（HTTP 200 直读） | **电子书**：官方列出 `Chinese (Traditional) (eBook only)`，且明确标注属 **Beta 阶段并仅支持横排 `.doc/.docx`**；**官方支持列表不包含简体中文 (`Simplified Chinese`) 电子书**。<br>**平装/精装纸书**：官方列表不包含任何中文（既无简体也无繁体）。<br>**账户界面后台状态**：`ACCOUNT_UI_UNVERIFIED`（Agent 无 KDP 登录账户）。 |
| **Content Guidelines — Artificial intelligence content** (`G200672390`) | `https://kdp.amazon.com/en_US/help/topic/G200672390` | `2026-11-25`（HTTP 200 直读） | 平台要求出版者在发布时区分并主动声明 **AI-generated**（由 AI 工具直接创作之文本、图像或译文，即便后续做过大幅编辑）与 **AI-assisted** 内容；Agent 不能替代出版者本人登录账户填写该项声明。 |

### 本包装文档局部语言与反训诫检查

- **`LOCAL_R_CHECK`（S10 文案专扫）**：已对本 `KDP_PACKAGE.md` 执行 `audit_manuscript.py` 同款字词检视，作者生成文字中硬禁词（字符「值」+「得」）出现次数为 `0`，无命令式训诫或“仅供参考/因人而异”防御推诿，所有能力宣称严格对齐正文章节证据。
- **`LOCAL_L_CHECK`**：简介与目录采用中文精准陈述（L01+L05+L07），语言清晰流畅，无机器腔堆砌词。
- **`LOCAL_N_CHECK`**：承诺范围与正文及 `00_PROLOGUE` 严密闭合，未夸大尚未完成的实板跑分。
- **整书 `G10` 正式判定**：**`REWORK`**。原因有三项必须由出版者拍板的真实阻断：
  1. **语种与平台不匹配**：若目标平台定为 Amazon KDP，当前 `zh-CN` 简体中文母稿不能直接提交，须由出版者决定转向支持简体中文的国内/数字发行渠道，或正式批准基于本母稿启动 `L08` 繁体中文横排 `.docx` / 英文衍生版（独立立项新 `EDITION_ID` 并完成对应语言 `S07–S11`）；
  2. **商业版权与署权确认**：需出版者核实除 `FPGA-FlyBrain` MIT 许可声明外自身持有全部商业图书出版及署名权属；
  3. **真实出版者身份、税务、封面成图与 KDP AI 内容正式申报**待由人类所有者亲手完成。

---

## 五、出版者必须亲自确认与签署的事项清单

- [ ] **决定发行通道或衍生语言**：确认是在简体中文平台发行，还是立项面向 KDP 的繁体中文 / 英文衍生版本。
- [ ] **权利与开源声明归属**：核对原仓库 `MIT License`（`Copyright (c) 2026 FPGA-FlyBrain contributors`）保留方式，并签署自身商业出版权利与署名资格声明。
- [ ] **KDP AI 内容合规申报**：由出版者本人登录 KDP 后台依据 `G200672390` 评估工具参与程度并完成准确申报。
- [ ] **封面与字体资产制版**：委托设计或使用自有商业授权字体（如 SIL OFL）渲染最终封面图文并保存授权凭据。
- [ ] **账户、定价、版税、税务与最终提交**：Agent 无法触碰平台帐号后台，全部账户操作归出版者执行。
