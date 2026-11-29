# Translation Readiness & Cross-Language Preparation (`TRANSLATION_READINESS.md`, L08 §4)

- **`SOURCE_EDITION_ID / SOURCE_LANGUAGE / SOURCE_MANUSCRIPT_HASH`**：`fpga-flybrain-zh-CN / zh-CN / a4ea5c5b4edff156fff914d0ba1c28f48d96089168fccbd71daa99a6f8a6c518`（见 `00_admin/EDITION_CONTENT_MANIFEST.md`）
- **`TARGET_LANGUAGE / TARGET_LOCALE / TRANSLATION_MODE`**：`UNDECIDED / UNDECIDED / ADAPTIVE_FAITHFUL`
- **`SOURCE_RIGHTS_STATUS / TRANSLATION_RIGHTS_STATUS / TERRITORY_RIGHTS_STATUS`**：`GRANTED`（仓库根目录 `LICENSE` 为 `MIT License, Copyright (c) 2026 FPGA-FlyBrain contributors`） / `UNKNOWN`（待出版者决策翻译发行计划） / `UNKNOWN`（待确定出版地域与平台）
- **`RIGHTS_EVIDENCE`**：`LICENSE`（MIT 授权）+ `README.zh-CN.md` 双语仓声明；商业署名、第三方图片引用审查及特定区域授权仍需出版者确认（`USER_ATTESTED` 范围外无代理授权）。
- **`COVERED_CHAPTERS / SEGMENTATION_PLAN`**：覆盖 `05_manuscript/` 全 18 个文件（含 `APP03_REFERENCES_AND_REPRO.md`）；正式启动 `L08` 翻译时按章节自然语义段组编排 `SRCSEG-<CH>-NNN`。
- **`READINESS_CHECK`**：`PASS`（仅指源母稿跨语言锁定准备清单完备；**不代表译稿存在或任意目标语种 GATE PASS**）

## 核心术语对照锁（`TERM-ID` — 严格对齐仓库 `docs/zh/GLOSSARY.md` 与 `docs/en/GLOSSARY.md`）

| TERM-ID | 中文规范写法 | 目标英文规范写法（已内置于仓库英文档案） | 首次出现位置 | 翻译保护约束 |
|---|---|---|---|---|
| `TERM-001` | 现场可编程门阵列（Field-Programmable Gate Array, FPGA） | Field-Programmable Gate Array (FPGA) | `00_PROLOGUE` / `CH01` | 不得译为普通微处理器或专用集成电路（ASIC） |
| `TERM-002` | 漏电积分发放模型（Leaky Integrate-and-Fire, LIF） | Leaky Integrate-and-Fire (LIF) model | `CH01` | 必须保留三词对应含义，不得偷换为 Hodgkin–Huxley 模型 |
| `TERM-003` | 定点数 / 浮点数（fixed point / floating point） | fixed-point / floating-point representation | `CH02` | 精确保留 Q-format、quantization、rounding、saturation 语义 |
| `TERM-004` | 寄存器传输级（Register-Transfer Level, RTL） | Register-Transfer Level (RTL) | `CH04` | 不可误译为“实时逻辑”或软件层抽象 |
| `TERM-005` | 组合逻辑 / 时序逻辑（combinational / sequential logic） | combinational logic / sequential logic | `CH03` | 严守“无记忆 vs 时钟边沿采样的状态记忆”边界 |
| `TERM-006` | 测试平台 / 测试真值依据（testbench / test oracle） | testbench / test oracle | `CH02` / `CH05` | `test oracle` 指独立定义正确性的真值基准，不简化为“测试用例” |
| `TERM-007` | 时间复用（time multiplexing） | time multiplexing | `CH06` | 与单纯并行复制区分 |
| `TERM-008` | 先进先出队列 / 背压（FIFO / backpressure） | First-In, First-Out (FIFO) / backpressure | `CH07` | 必须保留下游反压阻止静默丢弃事件的因果 |
| `TERM-009` | 压缩稀疏行 / source 索引（CSR / source index） | Compressed Sparse Row (CSR) / source index | `CH07` | 保留 `(start_offset, fanout_count)` 结构含义 |
| `TERM-010` | 公理设计 / 独立性公理 / 下三角解耦设计 | Axiomatic Design / Independence Axiom / decoupled design | `00_PROLOGUE` / `CH08` | 区分 `uncoupled`（对角）与 `decoupled`（下三角按序可解） |
| `TERM-011` | 综合 / 实现 / 时序裕量（synthesis / implementation / slack） | synthesis / implementation / timing slack | `CH09` | 禁止混同 `simulation` 与 `synthesis` |
| `TERM-012` | 块随机存取存储器（Block RAM, BRAM）/ 外部内存（DDR4） | Block RAM (BRAM) / DDR4 SDRAM | `CH10` / `CH11` | 保留 synchronous read 与 read-first 语义 |
| `TERM-013` | 高级可扩展接口 / `VALID/READY` 握手 / 突发传输 | Advanced eXtensible Interface (AXI) / VALID/READY handshake / burst | `CH11` | 发送方不得等待 READY 才置 VALID 的规范不可在译文中反写 |
| `TERM-014` | 连接组 / 清单 / 校验摘要（connectome / manifest / checksum） | connectome / manifest / checksum (SHA-256) | `CH12` | 保留“相同 SHA-256 只证字节一致，不证模型正确”的限定 |
| `TERM-015` | 利用率 / 热点 / 闭环（utilization / hotspot / closed loop） | utilization / hotspot / closed loop | `CH13` | 明确 `utilization = demand / capacity` 可大于 1 |

## 关键事实与地域本地化标记（`LOCALIZATION_FLAG`）

1. **不可升格的进展边界（`CLM-019`）**：无论转为 `en-US` 还是 `zh-TW`，第 9–13 章中所有“教学契约 / 尚待实体 KV260 跑通 `T-HW-001~011` / 合成基准算例”的边界条件必须逐项保真，不得为了欧美技术书卖点改成“已在硬件上全面跑通 16.67 万神经元果蝇全脑”。
2. **数据与单位换算**：所有十六进制地址（`0xA0000000`、`0xA0010000`、`0xA0020000`）、二进制后缀（`5'b10101`）、KiB/MiB/GB 与百万/亿换算（`~2,560 万` 聚合连接边 ↔ `~25.6 million edges` vs `~1.24–1.25 亿` 突触接触点 ↔ `~124–125 million synapse contacts`，`~166,700` ↔ `~166.7K`，`11,710` 类型）须在译稿中按 `T26` 逐项核对数量级，严禁混淆聚合连接边与物理突触接触点。
3. **KDP 目标通道提示**：
   - 若未来选择 **`en-US`**：仓库本就存在 `docs/en/`、`lessons/en/`、`labs/en/` 作为高质量英文对照参考（但本书正文经过了非虚构书籍化结构重组，必须以中文定稿与英文参考双线对齐并独立走完 `L08` + `en-US-explanatory-v1` 六域检验，不得直接拷贝旧版 Notebook 英文文本冒充新书译本）。
   - 若未来选择 **`zh-TW`（繁体中文）**：KDP 目前处于 Beta 且仅支持左向右横排 `.doc/.docx` 电子书、不支持纸书；同时须重核繁体技术用词习惯（如内存→記憶體、寄存器→暫存器、仿真→模擬等），不得只做机翻简繁转换就上架。
4. **反训诫规则迁移**：中文母稿禁用字形 `值得` 的规则**不机械翻译为对英文 *worth / worthwhile / valuable* 的禁用**，英/繁体版均按 `L05` 反训诫语义规范独立审查。
