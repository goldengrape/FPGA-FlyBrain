# Fact Check Report (`FACT_CHECK_REPORT.md`, S09 / `G09`)

## S09-REV4 实板主张增量复核（根哈希 `59c4f8868c7ecd455ca8767202b791925d10bf7afa557da209c5935193f20cc7`）

已核对 166,700 个神经元、25,582,938 条有向连接、三帧脉冲数（4 / 37 / 638）与 ID，以及 150.624、152.647、324.720 ms 的主机计时。递质符号（含果蝇中枢常见的抑制性谷氨酸启发式与 `gain=16`，即 `16/256 = 0.0625`）按镜像清单中的模型选择表述；第 13 章已注明整步均摊约 `0.90 μs`/神经元与多出约 `174 ms` 包含 1 ms 步长主机轮询等待且精确拆分需硬件分阶段周期计数器；附录一已明确区分 `/dev/mem` 窄写与 `O_SYNC` DMA `memcpy`/对齐异常两类约束。三步结果只覆盖指定刺激下的数值一致性，持续吞吐与闭环仍在待验范围；附录三封面图来源说明已同步更新为 `fpga-flybrain-zh-CN-cover-v3.jpg`。见 [实板日志与环境摘要](../../boards/kv260/evidence/README.md)。以下既有判定绑定其原稿哈希。

- **对应版本 / 根哈希 / 核查日期**：`fpga-flybrain-zh-CN` (`SOURCE_ORIGINAL`, `S09-REV3`) / `a4ea5c5b4edff156fff914d0ba1c28f48d96089168fccbd71daa99a6f8a6c518` / `2026-11-26`
- **核查身份与作用边界**：AI Agent 基于本地仓源码真实复算、开源 EDA/Vivado 主机实跑、网页 HTTP 200 原件核验、官方芯片数据手册（`DS987`/`DS986`/`UG1089`）与 *Cell* 论文检索交叉比对形成的事实审查报告；**不能替代法律顾问、硬件实验室实测工程师或学术期刊审稿人签署**。
- **G09 依赖锁定**：本报告直接绑定上述 `EDITION_CONTENT_MANIFEST` 根哈希 `a4ea5c5b4edff156fff914d0ba1c28f48d96089168fccbd71daa99a6f8a6c518`（`18` 个正文与附录文件，含新增 `APP03_REFERENCES_AND_REPRO.md`）；`S09-REV3` 全仓同步修订已全部经 `gen_review_assets.py`、`audit_manuscript.py`、`edition_manifest.py`、`check_rtl_learning.sh`、`check_kv260_rtl_static.sh` 与 Vivado 5-BD 校验逐项重核锁定。

## 一、S08 `G09_RECHECK_QUEUE`（修订条目复核结论）

| 队列条目 | 稿件位置 | 核查来源与实算方法 | 核查状态 | 核查说明 |
|---|---|---|---|---|
| `Q-001` (`CLM-005`) | `CH03.md` `3.2` 同步复位波形对照表 | `SRC-007` (`04_state_and_clock.ipynb`, `05_logic_building_blocks.ipynb`), `rtl/learning/clocked_accumulator.sv` | **`VERIFIED_FOR_CLAIM`** | 表中精确体现同步低有效复位 `rst_n=0` 仅在有效 `posedge clk` 到来时将状态置零、时钟边沿之间不异步清零，与第 4 章 RTL `always_ff @(posedge clk)` 完全吻合 |
| `Q-002` (`CLM-008`) | `CH06.md` `6.2` 8 神经元单/双引擎对比 | `SRC-008` (`09_time_multiplex_many_neurons.ipynb`), `SRC-003` (`ADD.md`) | **`VERIFIED_FOR_CLAIM`** | 以 3 周期/神经元计算：8 神经元由 1 套引擎串行耗时 `24` 周期，2 套引擎并行耗时 `12` 周期，算术与面积-延迟权衡逻辑无误 |
| `Q-003` (`CLM-011`, `CLM-012`) | `CH08.md` `8.1` Step 1 `accum` 与 `8.3` `AC-001`–`AC-005` | `SRC-008` (`12_one_spike_journey.ipynb`), `SRC-012` (`lab08_four_neuron_replay_v1.json`), `SRC-002` (`PROJECT_BIBLE.md`), `SRC-004` (`TRACE.md`) | **`VERIFIED_FOR_CLAIM`** | Step 1 从 `accum=[0,0,0,0]` 出发逐边累加并产生脉冲 `[0,1,2,3]`、终态回归 `[0,0,0,0]`；`AC-001`–`AC-005` 名称与职责完全匹配仓库治理文件 |
| `Q-004` (`CLM-014`) | `CH09.md` `9.1` `200 MHz` (`5.0 ns`) `-0.80 ns` 时序余量与保持时间判据 | `SRC-009` (`13_simulation_is_not_chip.ipynb`), `SRC-006` (`LESSON_TEACHING_REVIEW.md` L27) | **`VERIFIED_FOR_CLAIM`** | 初稿误算已在 S08 修正为 `-0.80 ns`；`S09-REV2` 补齐完整建立时间裕量公式 `T_clk - (T_clk-to-q + T_comb + T_setup)`（对应简化线延时并入或显式拆出），并准确说明“降低时钟频率无法修复保持时间违例” |
| `Q-005` (`CLM-003`, `CLM-006`) | `CH02.md` `2.4` `simulate_q8_8_shift_lif` 与 `CH04.md` `4.4` `fixed_lif_neuron` RTL | `.venv/bin/python3 book/00_admin/scripts/gen_review_assets.py` | **`VERIFIED_FOR_CLAIM`** | 16 位有符号 `Q8.8` 移位衰减（`>>> 3`，即 `alpha = 0.875`）+ 饱和钳位（`[-32768, 32767]`）：输入 `[80]*7 + [0, 0, 200]` 在第 3、9 步准确发放脉冲（`cand=266, 343`），`-32768 + (-5000) -> -32768` 饱和无溢出 |
| `Q-006` (`CLM-011`, `CLM-008`) | `CH08.md` `8.4` 惰性衰减桥接与 `Q8.8` 分歧演练 | `gen_review_assets.py` | **`VERIFIED_FOR_CLAIM`** | 安静期闭式 `V_t^- = V_rest + alpha^(t-t_last)(V_last-V_rest)` 与逐拍推进对比（`V_0=205`, `alpha=0.875`, 10 拍）：精确浮点 `53.9305`、一次乘方舍入 `54`、逐拍算术右移截断 `56`（差 `-2 LSB`）、逐拍舍偶 `53`（差 `+1 LSB`），四组数值逐一核对精确 |
| `Q-007` (`CLM-020`, `CLM-026`) | `00_PROLOGUE`, `CH12` `12.1`, `CH13` `13.2` MaleCNS *Cell* 与 K26 资源带宽预算 | `SRC-022` (*Cell* `10.1016/j.cell.2026.08.015`), `SRC-023` (`DS987`), `gen_review_assets.py` | **`VERIFIED_FOR_CLAIM`** | `~166,700` 神经元、`11,710` 类型、`~2,560 万` 聚合连接边 vs `~1.24–1.25 亿` 接触点；K26 片上 `2.88 MiB`（`648 KiB BRAM + 2.25 MiB URAM`）容纳神经元状态（`651.2 KiB`/`1.27 MiB`）+ `source_index`（`1.27 MiB`），外部 DDR4 容纳 `204.8–409.6 MB` 连接边并核算 `1/10/20/50 Hz` 持续带宽 `0.205–20.480 GB/s` |

## 二、全书 26 项客观主张（`CLM-001`–`CLM-026`）逐条事实与引用核验

| `CLM-ID` | 正文落点 | 主张摘要与事实来源 | 原文可访问性 | 核查状态 | 限定保留与说明 |
|---|---|---|---|---|---|
| `CLM-001` | `CH01` `1.1`, `14_EPILOGUE` | LIF 现象学模型剥离离子通道与波形，仅保留衰减、积分与阈值发放 (`SRC-013` EPFL *Neuronal Dynamics* §1.3, `SRC-007`) | 本地实读 + 外部 HTTP 200 | **`VERIFIED_FOR_CLAIM`** | 已在 `CH01` `1.1` 明示不适用于精细通道动力学或亚细胞树突建模 |
| `CLM-002` | `CH01` `1.2`–`1.4` | `v_rest=-70, v=-55, alpha=0.9, drive=0 -> -56.5 mV`，N 步输入产生 N+1 状态 (`SRC-007` 01 课) | 本地实读 + `.venv/bin/python3` 实算一致 | **`VERIFIED_FOR_CLAIM`** | `CH01` 已显式交代数值属于教学示范参数 |
| `CLM-003` | `CH02` `2.1`–`2.2` | Python `float` 非无限精度实数；`total_bits=8, frac_bits=4` 分辨率 `0.0625` (`SRC-007` 02 课, `SRC-005`) | 本地实读 + Python 复算一致 | **`VERIFIED_FOR_CLAIM`** | 正文交代采用定点数权衡硬件面积/存储成本 |
| `CLM-004` | `CH02` `2.3`–`2.4` | `>=` 与 `>`、先衰减或先输入决定过阈值输出，写硬件前须冻结语义 (`SRC-007` 03 课, `SRC-004`) | 本地实读 + Python 反例复算 | **`VERIFIED_FOR_CLAIM`** | 针对确定性硬件契约范围准确 |
| `CLM-005` | `CH03` `3.1`–`3.3` | 组合逻辑无记忆，时序逻辑借有效时钟边沿更新反馈寄存器（含同步复位）(`SRC-007` 04–05 课) | 本地实读 + RTL 源码印证 | **`VERIFIED_FOR_CLAIM`** | 限定在同步数字电路模型内 |
| `CLM-006` | `CH04` `4.1`–`4.3` | `clocked_accumulator.sv` 与 `tutorial_if_neuron.sv` 语法语义、`always_comb` 分支完整性及 8 位补码绕回（`120+120->-16`, `-106-100->+50`）(`SRC-006`, `rtl/learning/*`, `tb/learning/*`) | 本地逐行实读 SV 与 TB 文件 | **`VERIFIED_FOR_CLAIM`** | 已明确教学 RTL 采用绕回且非正式 `MOD-003` |
| `CLM-007` | `CH05` `5.1`–`5.4` | testbench 四态 `!==` 与 VCD；主机 OSS CAD Suite（`iverilog 14.0`/`verilator 5.055`/`yosys 0.71+115`）及 Vivado 2026.1 BD 校验与 2026-09-30 审校/CI 记录一致通过 (`SRC-001`, `SRC-006`) | 本机工具链实测 + 历史纪录 | **`VERIFIED_FOR_CLAIM`** | 已明确区分主机静态/仿真/BD 校验通过与实体板运行尚未执行 |
| `CLM-008` | `CH06` `6.1`–`6.2` | 时间复用状态存储与物理引擎隔离（4 神经元 3 周期=12 周期；8 神经元 1 引擎 24 周期 vs 2 引擎 12 周期）(`SRC-008` 09 课) | 本地实读 + 算术复算 | **`VERIFIED_FOR_CLAIM`** | 同时说明减少面积需用多周期扫描换取 |
| `CLM-009` | `CH07` `7.1` | 容量 3 有界 FIFO + `pending` 重试实现 `[2, 5, 7, 9]` 防静默丢包 (`SRC-008` 10 课) | 本地实读 + Python 运行一致 | **`VERIFIED_FOR_CLAIM`** | 清楚界定阻塞背压与确定性仿真要求 |
| `CLM-010` | `CH07` `7.2` | 稀疏 CSR 切片 `(0,2),(2,0),(3,1)` 跳过零出度源神经元 (`SRC-008` 11 课, `SRC-003`) | 本地实读 + Python 运行一致 | **`VERIFIED_FOR_CLAIM`** | 适用于高度稀疏生物图连接 |
| `CLM-011` | `CH08` `8.1`–`8.2` | `[99,2,1,3]` 4 神经元事件机产生 `[0,1,2,3]`、终态 `[0,0,0,0]` 及与批处理更新差异 (`SRC-008` 12 课, `SRC-012` `lab08_four_neuron_replay_v1.json`) | 本地实读 Notebook + JSON Fixture | **`VERIFIED_FOR_CLAIM`** | 已写明略去漏电与不应期，非完整 LIF |
| `CLM-012` | `CH08` `8.3` | MIT 公理 1 与 `FR1–FR8 / DP1–DP8` 下三角形式可解耦设计矩阵及 5 项已接受耦合 (`SRC-017` MIT 页面, `SRC-003` `ADD.md`, `SRC-004` `TRACE.md`) | 本地实读 + 外部 HTTP 200 | **`VERIFIED_FOR_CLAIM`** | 已修正“严格下三角”表述并注明模块替换测试约束与 `AC-001`–`AC-005` 全套对照 |
| `CLM-013` | `00_PROLOGUE`, `CH08` | Learning Independence Axiom 与四处课程架构跃迁桥接设计 (`SRC-002` `PROJECT_BIBLE.md`, `SRC-003`, `SRC-004`) | 本地实读设计规范 | **`VERIFIED_FOR_CLAIM`** | 如实写为工程设计准则，未冒称课堂对照实验结果 |
| `CLM-014` | `CH09` `9.1` | 仿真 vs 综合 vs 实现、`clocked_accumulator.sv` Yosys 综合演练、5 ns `-0.80 ns` 时序违例 (`SRC-009` 13 课, `SRC-006`) | 本地实读 + 公式核对 | **`VERIFIED_FOR_CLAIM`** | 明确交代教学公式省略时钟偏斜等物理次要项 |
| `CLM-015` | `CH09` `9.2`–`9.3`, `APP01` | KV260 (`xck26-sfvc784-2LV-c`) Platform Shell 隔离与 Bank 45 5-bit 引脚 `J11/J10/K13/F11/A12`、`26` 位分频 (`SRC-005`, `SRC-012` `.xdc` / `.sv`) | 本地实读 XDC 与 RTL 源码 | **`VERIFIED_FOR_CLAIM`** | 严格标明物理极性与板上执行待现场跑通 |
| `CLM-016` | `CH09` `9.3`, `APP01` | K26 SOM + Carrier（Rev 1.0/2.0）、J12 (`12 V / 3 A`、`5.5 mm × 2.5 mm` 内正外负)、J4 (FTDI UART+JTAG)、SW2 (`POR_B` ≠ 局部 `rst_n`)、DS34、`pl_clk0` 依赖 PS 启动、散热/ESD/禁带电插拔 Pmod (`SRC-005`, `SRC-023` `DS986`/`UG1089`) | 本地基准文档 + 官方数据手册核对 | **`VERIFIED_FOR_CLAIM`** | 已补齐工程安全与 Zynq 时钟启动前提 |
| `CLM-017` | `CH10` `10.1`–`10.4`, `APP01` | 开发主机 vs PS Ubuntu 24.04 双域；`0xA0000000` (4 KiB BRAM), `0xA0010000` (AXI GPIO 静态方向 preset 与 `GPIO_TRI`), `0xA0020000` (AXI CDMA)；`bram_we==4'hf` 与 `0x01020201` 位域表 (`SRC-004`, `SRC-005`, `SRC-011`, `SRC-012`) | 本地逐个核对板级 SV (`kv260_small_replay_engine.sv`)、TCL 与文档 | **`VERIFIED_FOR_CLAIM`** | 澄清 `[15:8]` 为复位前 `accumulator_after_add` 及 4-bit `<=16` 神经元教学限制 |
| `CLM-018` | `CH11` `11.1`–`11.4`, `APP01` | 存储层次（`80.4%`/五分之四）、AXI4 `VALID/READY`、4 KB 边界与突发/事务区分、`64 MiB` 完整性与 `256 KiB` vs `1024×256 B` CDMA `<= 10%` 稳定性门禁、`u-dma-buf v5.5.0` `O_SYNC`/`sync_mode` (`SRC-009`, `SRC-004`, `SRC-011`, `SRC-025`) | 本地实读源码与 `u-dma-buf` 驱动文档 | **`VERIFIED_FOR_CLAIM`** | **零编造真实跑分数据**，并明确 LAB-HW-10 计时含软件轮询 |
| `CLM-019` | 全书边界锚点（`00_PROLOGUE`, `CH09`–`CH11`, `14_EPILOGUE`, `APP01`） | 仓库物理测试 `T-HW-001~011` (`LAB-HW-00~10`)、Vivado 2026.1 升格与正式 `MOD-001~014` 在当前提交 `4dc3a4a9c3561b7112c32fd3d7654bfa9149fe26` 中均尚未完成 (`SRC-001`, `SRC-004`, `SRC-005`) | 本地实读 `README.zh-CN.md` & `RMD.md` & `TDD.md` | **`VERIFIED_FOR_CLAIM`** | 序章设统一进度总表，全书一致诚实陈述，无伪完成表述 |
| `CLM-020` | `00_PROLOGUE`, `CH05`, `CH12` `12.1`, `CH13` | Janelia **MaleCNS** 公开数据集采用 `CC-BY`、`v1.0` 于 `2026-06-08` 发布、*Cell* 正式论文 `2026-09-03`（`DOI: 10.1016/j.cell.2026.08.015`）发表；报道 `~166,700` 个神经元、`11,710` 种细胞类型、`~2,560 万` 条聚合连接边与 `~1.24–1.25 亿` 个突触接触点 (`SRC-014`, `SRC-022`, `SRC-004`) | 官网页面 + *Cell* 论文外部检索核验 DOI 与口径 | **`VERIFIED_FOR_CLAIM`** | 明确区分聚合边与物理突触接触点，消除规模估算歧义 |
| `CLM-021` | `CH12` `12.1` | 雌性果蝇全脑 **FlyWire**（Schlegel et al., *Nature* 2024-10-02）完成 `8,453` 种细胞类型注释（`3,643` 原半脑、`4,581` 新发现类型）(`SRC-016`) | Nature Open Access 论文页面 HTTP 200 直读 | **`VERIFIED_FOR_CLAIM`** | 准确标明仅指结构分类体系 |
| `CLM-022` | `CH12` `12.2`–`12.3` | `101/205/330` 小图、`payload=[19,20,1,0,3,2,7,11]`、`neuron ID`≠数组下标、边≠突触数、`SHA-256` 仅证字节不失真不证生物学正确 (`SRC-010` 20 课, `SRC-006`) | 本地实读 + Python 复算 | **`VERIFIED_FOR_CLAIM`** | 正文明确标注小图与 8 字节载荷均属教学契约算例 |
| `CLM-023` | `CH13` `13.1`–`13.3` | 阶段利用率对比、1D 玩具闭环（6 项轨迹）与编解码人工假设、CPU/GPU/FPGA 公平基准契约（`events=1,000,000` 合成对照表）(`SRC-010` 21–23 课, `SRC-004` `TDD.md`) | 本地实读 + Python 复算 | **`VERIFIED_FOR_CLAIM`** | 算例标题直接写明“纯合成算例，非真实 MaleCNS 跑分” |
| `CLM-024` | `MARKET_DOSSIER.md`, `KDP_PACKAGE.md`, `OWNER_HANDOFF.md` | Amazon KDP 目前支持繁体中文 Beta（仅横排 `.doc/.docx` 电子书），不支持简体中文与任何中文纸质书；含生成式 AI 内容须由出版者主动申报 (`SRC-019`, `SRC-020`) | `2026-11-25` HTTP 200 实访 KDP 官方帮助页原文 | **`VERIFIED_FOR_CLAIM`** | 直接触发 S10 `G10=REWORK` 决策，防止错误宣称可直发简体中文 KDP |
| `CLM-025` | `VOICE_PROFILE.md`, `LANGUAGE_EDIT_LOG.md` | 《通用写作标准 v1.2.0》系项目方法论作者整理，“叶圣陶式”仅作工作简称，不归名于叶圣陶本人 (`方法论 §10, §11.0`) | 本地实读方法论附件原文 | **`VERIFIED_FOR_CLAIM`** | 编辑档案与正文中未作不当历史人物归属 |
| `CLM-026` | `CH13` `13.2`, `APP03` | K26 SOM（`117,120` LUT、`234,240` FF、`648 KiB` BRAM + `2.25 MiB` URAM = `2.88 MiB` 片上 RAM、`1,248` DSP）vs MaleCNS 全量预算：神经元状态与索引留片上 URAM，`2,560 万` 聚合边（`204.8–409.6 MB`）驻留外部 DDR4（1–50 Hz 平均持续带宽 `0.205–20.480 GB/s`） (`SRC-022`, `SRC-023`, `gen_review_assets.py`) | 官方 `DS987` 规格 + 脚本验算 | **`VERIFIED_FOR_CLAIM`** | 正文明确写出属未含突发效率与周期开销的一阶下界预算 |

## 三、S09 总结裁决

- **P0 事实或安全偏差**：**`0` 项**。
- **未直接打开全文或需官网查阅之外部来源标示**：原 `SRC-015` 已于 `S09-REV2` 通过 *Cell* 正式论文 `DOI: 10.1016/j.cell.2026.08.015` (`SRC-022`) 与官方 `DS987`/`DS986`/`UG1089` (`SRC-023`) 交叉补正并集中记录于 [`APP03_REFERENCES_AND_REPRO.md`](file:///run/media/goldengrape/mobile_disk/code/FPGA-FlyBrain/book/05_manuscript/APP03_REFERENCES_AND_REPRO.md)。
- **对衍生版本的明确隔离**：本核查结论**仅对应中文母稿 `fpga-flybrain-zh-CN`（根哈希 `a4ea5c5b4edff156fff914d0ba1c28f48d96089168fccbd71daa99a6f8a6c518`）**；若后续经 `L08` 生成繁体中文、英文或其他语种版本，目标版本必须依据 `T26` 与独立目标版 `S09` 重新执行核验。
- **`G09`**：**`PASS`**（本机研究母稿层面事实、算例、源码引用与真实进度边界全部闭合；下游发行权利与平台语言可行性由 `G10/S10` 与出版者交接承接）
