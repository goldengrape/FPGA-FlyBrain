# Developmental Edit Log (`DEVELOPMENTAL_EDIT.md`, T11)

- **项目 / 版本 / 根哈希 / 日期**：`fpga-flybrain-zh-CN` (`SOURCE_ORIGINAL`) / `S09-REV3` / `a4ea5c5b4edff156fff914d0ba1c28f48d96089168fccbd71daa99a6f8a6c518` / `2026-11-26`
- **读者理解走查类型**：`AGENT_SIMULATION`（基于文本、逻辑依赖与数值重算的认知路径走查，并整合 Gemini / ChatGPT / Qwen 三份外部审稿意见；**非真人读者群体试读**）
- **是否曾误称真实访谈 / 实验 / 真实读者**：`否`。全书所有数据均明确标注来源与合成算例属性，KV260 物理验证（`T-HW-001~011`）与 `MOD-001~014` 保持真实未完成状态。
- **L01/L07 差异核对**：[见 `LANGUAGE_EDIT_LOG.md` (T16)](file:///run/media/goldengrape/mobile_disk/code/FPGA-FlyBrain/book/06_review/LANGUAGE_EDIT_LOG.md)
- **L02 防御性段落裁决与篇幅返还**：[见 `FOCUS_EDIT_LOG.md` (T21)](file:///run/media/goldengrape/mobile_disk/code/FPGA-FlyBrain/book/06_review/FOCUS_EDIT_LOG.md)
- **L04 真实章稿单项 / DSET 联合消融、T23、M08-GATE**：[见 `CHAPTER_ABLATION_REPORT.md` (T23)](file:///run/media/goldengrape/mobile_disk/code/FPGA-FlyBrain/book/06_review/CHAPTER_ABLATION_REPORT.md)
- **L05 反训诫审查**：[见 `READER_RESPECT_REPORT.md` (T24)](file:///run/media/goldengrape/mobile_disk/code/FPGA-FlyBrain/book/06_review/READER_RESPECT_REPORT.md)
- **L06 叙事完整性审查**：[见 `NARRATIVE_INTEGRITY_REPORT.md` (T25)](file:///run/media/goldengrape/mobile_disk/code/FPGA-FlyBrain/book/06_review/NARRATIVE_INTEGRITY_REPORT.md)
- **`F-GATE`**：**`PASS`**（所有防御性冗余已清理或归入结构化附录，`CH03`、`CH06`、`CH08`、`CH09` 补齐核心机制、数值细节与正反对比后，正文篇幅集中服务于原理推理、可核代码与工程约束）

## 结构、论证与读者认知走查修订清单

| P 级 | 具体章节与位置 | 问题类型 | 可查证据 / 不合理推理 | 修改动作 | 复核后结果 |
|---|---|---|---|---|---|
| P0 | `CH09.md` 时序预算算例（初稿） | 事实与算术误差 | `5.0 ns` 时钟周期下若设置逻辑延时、线延时与建立时间之和超过 `5.0 ns`，却在初稿描述中错记正余量，违背建立时间余量定义（`CLK_PERIOD - T_co - T_comb - T_setup`） | 重新核对第 13 课原教案算式并实地修正为 `-0.80 ns`（以违例数值直观展示“仿真全过却无法在 200 MHz 收敛”的物理事实） | 已修复；数值自洽且与 `SRC-009` `13_simulation_is_not_chip.ipynb` 完全一致（P0 关闭） |
| P0 | `CH08.md` 四神经元事件机 Step 1 与架构验证契约表 | 数值步骤与来源对齐 | 初稿 Step 1 未完整显式写出 `accum = [0, 0, 0, 0]` 到目标叠加后的逐项变化，且 `AC-001`–`AC-005` 承接表仅列核心条目 | 参照 `SRC-008` `12_one_spike_journey.ipynb` 与 `SRC-002` `PROJECT_BIBLE.md` / `TRACE.md`，完整补齐 Step 1 `accum = [0, 0, 0, 0]` 初始态与全部 5 项架构契约（`AC-001`–`AC-005`） | 已修复；全步手算轨迹 `[0, 1, 2, 3]` 与终态 `[0, 0, 0, 0]` 无跳步（P0 关闭） |
| P1 | `CH03.md`（同步复位概念落点与载体词汇） | 读者理解 / 课程残留 | 组合逻辑到时序逻辑过渡后缺少同步复位波形对照表；另残留一处教程用词“本课程” | 新增同步复位（`rst_n=0` 仅在下一个 `posedge clk` 生效）对照表，并将“本课程”改为“本书” | 已修复；`audit_manuscript.py` 扫描 `本课程` 命中为 `0`（P1 关闭） |
| P1 | `CH06.md` 时间复用计算周期与并行度对照 | 论证深度 / 读者理解 | 初稿仅展示 4 神经元单引擎（3 周期/神经元，12 周期完成一轮），读者难直观理解“计算单元数量”如何连续调节延迟 | 在 4 神经元单引擎基础上增加 8 神经元对照：比较 1 套计算引擎（24 周期）与 2 套并行计算引擎（12 周期）在面积与总周期上的定量交换 | 已修复；“时间复用并非单极开关而是连续权衡”论证饱满（P1 关闭） |
| P1 | `CH02`, `CH04`, `CH07`, `CH08`, `CH09`, `CH10`, `APP01` | 语域 / 隐性指令清理 | 多处出现教程口吻过渡词（“不妨”“必须牢记”“需要注意”“注意……”） | 依据 L05 与 L07 删除空洞报幕，将有效工程前提改写为直接因果或条件句 | 已修复；全书 17 份文稿 `lecture=0`、`banned("值得")=0`（P1 关闭） |
| P2 | 全书相邻章节衔接（`00_PROLOGUE` → `CH13` → `14_EPILOGUE`） | 结构连贯性 | 检查是否因删除 `DSET` 导致前后章问题断链 | 逐一通读章末设问与下章首段回答，验证五部十三大章由单神经元→定点契约→时序RTL→自动验证→事件复用→SoC实板边界→连接组缩放的自然闭环 | 未改主章顺序与 `RC-01..10` 依赖链，无需重开 `S05/A-GATE`（P2 关闭） |
| P0 | `CH02`, `CH04` (`S09-REV2`) | 核心承诺断层（有 IF 无可综合带漏电饱和 LIF RTL） | 三家外审均指出第 4 章仅展示 8 位绕回 `tutorial_if_neuron.sv`，缺少带漏电 `alpha` 与饱和钳位的定点 LIF 可综合 RTL 及软件对照真值 | 在 `CH02` 2.4 新增纯整数 `simulate_q8_8_shift_lif` 与 `Q8.8` 参数合约表；在 `CH04` 新增 4.4 节完整可综合 16 位有符号 `Q8.8` `fixed_lif_neuron` RTL（`>>> 3` 与饱和保护），与 `gen_review_assets.py` 一致 | 已补全“从膜电位到可执行 RTL”最核心承诺（P0 关闭） |
| P1 | `CH07`, `CH08` (`S09-REV2`) | 模型闭合断层（无界重试队列 / 惰性衰减与硬件现实桥接） | `CH07` `pending = deque()` 无硬件有界对应、`CH08` 4 神经元整数机与全书漏电模型未闭合且原写“严格下三角” | `CH07` 7.1 补全有界 `valid/ready` RTL 草案及循环互锁三类死锁场景；`CH08` 新增 8.4 惰性漏电衰减闭式公式与 `Q8.8` `56` vs `54` vs `53` 对比，修正下三角可解耦表述 | 补全事件计算机模型闭环与真实电路风险认知（P1 关闭） |
| P1 | `CH09`–`CH13`, `APP01`, `APP03` (`S09-REV2`) | Zynq/DDR/全脑可行性预算与参考文献缺失 | 缺 `pl_clk0` PS 初始化规则、`GPIO_TRI`/`bram_we`/`0x01020201` 位域、`u-dma-buf O_SYNC`、K26/MaleCNS（`166,700` / `2,560 万` 聚合边）全量内存带宽预算及正式文献清单 | 分别在 `CH09`、`CH10`、`CH11` 补全硬件契约细节；在 `CH13` 新增 13.2 全量预算账本；新增 `APP03_REFERENCES_AND_REPRO.md` 与 4 张 SVG（`图 1-1/2-1/5-1/13-1`） | 兑现“果蝇脑芯片”规模可行性判断并补齐可溯源附录（P1 关闭） |

## S08 / S09-REV2 总评

- 结构层面保留 `S05` 确立的十三正文章 + 序章 + 尾声核心叙事脉络，仅顺应外审补齐工程可复现附录 **`APP03_REFERENCES_AND_REPRO.md`** 与三处缺失技术枢纽小节（`4.4`、`8.4`、`13.2`），未破坏 `RC-01`–`RC-10` 能力依赖链，故不重开 `A-GATE` 与 `G05`。
- 四项初审修补、`S09-REV2` 全部外审核心承诺补全与 `S09-REV3` 全仓同步（`rtl/learning/fixed_lif_neuron.sv` 零告警源码对齐、11 张透明 SVG 补齐 `#f8fafc` 底板与 `图 X-Y：` 标号及本机 OSS CAD / Vivado BD 校验现状更新）均已写入最终 `book/05_manuscript/*.md` 全 18 文件，并重新冻结为根哈希 `a4ea5c5b4edff156fff914d0ba1c28f48d96089168fccbd71daa99a6f8a6c518`，同步纳入 S09 事实核验。
- **`G08` 前置条件完备度**：`R-GATE=PASS`、`N-GATE=PASS`、`L-GATE=PASS`、`F-GATE=PASS`、`M08-GATE=PASS`。
