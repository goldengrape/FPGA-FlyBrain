# Chapter Ablation Plan (`CHAPTER_ABLATION_PLAN.md`, T23 / S06 Plan Mode)

- **项目／版本／日期**：`fpga-flybrain-zh-CN` / `S06-PLAN-v1` / `2026-11-25`
- **阶段**：`S06 [计划]`
- **实验性质**：`AGENT_STRUCTURAL_SIMULATION`（基于设计映射的功能单元反事实推演，**无真人试读**）
- **基线依据**：`BOOK_BLUEPRINT.md`（G05/A-GATE=PASS）与 `CHAPTER_UNIT_MAP.md`
- **目标**：清除原教程 Notebook 带入的重复防御集 `DSET-P0` / `DSET-01`..`DSET-13`，同时确保每章留存完整的原理推导、数值算例、真实源代码与自然过渡，**不把正文剪成抽象大纲**。

## 全书各章关键功能单元（UNIT）与分散防御集（DSET）计划消融记录

| UAB-ID | 对象与操作 | 拟删去内容 | 理解差异 | 证据可信差异 | 行动 / 风险差异 | 推进 / 节奏差异 | 剩余承载位置或修复说明 | 决定 |
|---|---|---|---|---|---|---|---|---|
| `UAB-001` | 移去 `DSET-P0` + `DSET-01` (`00_PROLOGUE`, `CH01`) | Jupyter cell 使用说明、“今天不学 FPGA”、重复三遍的“本模型非完整生物神经元”套话 | `NO_MATERIAL_CHANGE` | `NO_MATERIAL_CHANGE`（生物学边界压成 1 句嵌于 LIF 定义主句） | `NO_MATERIAL_CHANGE` | **正向提升**：去掉教学平台旁白后开篇直接以生理学问题推进到 `run_leaky_integrator` | 生物学边界保留于 `U1-03` 主句；工程索引移 `APP02` | `CUT` + `MOVE_NOTES` |
| `UAB-002` | 移去 `U1-02`（`v_rest=-70 -> -56.5 mV` 抬高初值单独观察 Leak） | 具体数值手算与抬高初值实验 | `CRITICAL_LOSS` | `REPAIRABLE_GAP` | `REPAIRABLE_GAP` | `CRITICAL_LOSS`（失去“为什么静止时看不见衰减”的认知转折） | 不可替代，必须完整保留为叙事资产 | `KEEP` |
| `UAB-003` | 移去 `DSET-02` (`CH02`) | 重复尺子类比与脱离算例的“契约非常重要”口号 | `NO_MATERIAL_CHANGE` | `NO_MATERIAL_CHANGE` | `NO_MATERIAL_CHANGE` | **正向提升**：聚焦 8 位 Q4 分辨率 `0.0625` 与 `>=`/`>` 反例 | 数值表与两项语义反例均在 `U2-01`、`U2-02` | `CUT` |
| `UAB-004` | 移去 `U2-02` (`>=` vs `>`、更新次序反例) | 语义分歧实验 | `CRITICAL_LOSS` | `CRITICAL_LOSS` | `CRITICAL_LOSS` | `CRITICAL_LOSS` | 直接摧毁 `CR-02.2`，必须保留 | `KEEP` |
| `UAB-005` | 移去 `DSET-03` (`CH03`) | 多处“今天不教完整 SystemVerilog”预告表与重复变量对应口号 | `NO_MATERIAL_CHANGE` | `NO_MATERIAL_CHANGE` | `NO_MATERIAL_CHANGE` | **正向提升**：避免预告打断组合→时序电路的自然演进 | 下章 `CH04` 自然接续 SystemVerilog | `CUT` |
| `UAB-006` | 移去 `DSET-04` (`CH04`) & `DSET-05` (`CH05`) | 重复声明“本教学 RTL 非正式 `MOD-003`”与提前复述“仿真不是芯片” | `NO_MATERIAL_CHANGE` | `NO_MATERIAL_CHANGE`（`U4-02` 保留 1 句清楚说明：教学电路采用 8 位补码绕回且非正式 `MOD-003`） | `NO_MATERIAL_CHANGE` | `REPAIRABLE_GAP`（只留必要一句，避免读者读两段就碰一堵免责墙） | 准确边界嵌入 `U4-02` 源码注释旁；仿真与综合边界留交 `CH09` | `COMPRESS` + `CUT` |
| `UAB-007` | 移去 `U4-01/U4-02` (`clocked_accumulator.sv` & `tutorial_if_neuron.sv` 逐行代码) | 两段真实 SystemVerilog 源代码 | `CRITICAL_LOSS` | `CRITICAL_LOSS` | `CRITICAL_LOSS` | `CRITICAL_LOSS` | 全书核心硬件落地证据，不可缩水为伪代码 | `KEEP` |
| `UAB-008` | 移去 `DSET-06`/`DSET-07`/`DSET-08` (`CH06`–`CH08`) | 提前剧透 DDR 实现、重复两遍“不丢事件重要”、重复“今天不学正式 router”与冗余公理文献旁注 | `NO_MATERIAL_CHANGE` | `NO_MATERIAL_CHANGE`（四神经元事件机略去漏电与不应期之边界在 `U8-01` 一次写清） | `NO_MATERIAL_CHANGE` | **正向提升**：第三部专心走完复用→队列/稀疏→四神经元 `[0,1,2,3]`→公理全图 | `U8-01` 保留语义边界一句；`U8-02` 紧接揭示 `FR1–FR8` 解耦矩阵 | `CUT` + `COMPRESS` |
| `UAB-009` | 移去 `U8-02`（原 `CH03-BASE` 合并来的公理设计全图） | `FR1–FR8 / DP1–DP8` 矩阵与 4 项已接受耦合 | `CRITICAL_LOSS` | `REPAIRABLE_GAP` | `CRITICAL_LOSS` | `CRITICAL_LOSS`（合并后的唯一落点，删去则 `RC-07` 丢失） | 必须保留并与前 8 章经验呼应 | `KEEP` |
| `UAB-010` | 移去 `DSET-09`/`DSET-10`/`DSET-11` (`CH09`–`CH11`) | 逐条安装命令行、SD 卡写卡菜单、`/dev/mem` 脚本操作细节、重复解释 BRAM 容量不够 | `NO_MATERIAL_CHANGE`（概念原理均完整留在正文） | `NO_MATERIAL_CHANGE`（12 V 供电、SW2 复位与 `T-HW` 待实板状态全部准确保留于 `U9-02`、`U10-02`、`U11-02`） | `REPAIRABLE_GAP`（若直接丢弃，实板读者无步骤可用 → 故全量转入 `APP01`） | **大幅提升**：正文章节聚焦于综合时序、SoC 双域、BRAM 同步读与 AXI/DMA 内存瓶颈物理机理 | 全部硬件参数表、命令行与 10 层故障排查移入 `APP01_KV260_LAB_GUIDE.md` | `MOVE_NOTES` + `CUT` |
| `UAB-011` | 移去 `U9-02`、`U10-02`、`U11-02` 中关于“未实板验证”的 `MATERIAL_LIMIT` | 明确标示 `T-HW` 待物理实板跑通、LAB-HW-10 含软件轮询边界的陈述 | `CRITICAL_LOSS` | `CRITICAL_LOSS`（**P0 真实性风险**：删除则会把未验证的协议写成已实测成果） | `CRITICAL_LOSS` | `NO_MATERIAL_CHANGE` | 属于不可省略的真实边界，须自然融入对应章节核心主句，不写成免责长段 | `KEEP` |
| `UAB-012` | 移去 `DSET-12`/`DSET-13` (`CH12`–`CH13`) | 重复的“连接组不是活体大脑”口号与每表后重复的“以上为合成算例”免责段 | `NO_MATERIAL_CHANGE` | `NO_MATERIAL_CHANGE`（在 `U12-01`、`U13-01`、`U13-02` 的算例标题与导语直接标明“教学契约算例”与静态图属性） | `NO_MATERIAL_CHANGE` | **正向提升**：减少自辩打断，保持“连接组镜像→瓶颈迁移→1D 闭环→三机公平对比”完整叙事流 | `U12-01`、`U13-01`、`U13-02` 正文直接交代口径与边界 | `COMPRESS` + `CUT` |

## 计划期联合消融复测（所有 `DSET` 联合删除与转注后）

1. **全章 `CR → UNIT → CLM/SRC` 复测**：
   联合清理全部 13 个 `DSET` 后，每一章依然拥有明确的中心回答、至少 1 个完整可追踪的数值或代码算例（或真实工程结构表）、可验证的 `CLM/SRC` 支撑，以及推动至下一章的真实问题；`RC-01`–`RC-10` 与全部 `CR` 无任何漏项。
2. **跨章依赖与安全/真实性复查**：
   - 将 KV260 零基础操作细则移入 `APP01` 后，`CH09` 仍然明确给出 12 V / 3 A 供电边界与 `SW2` 全局复位区分，`CH10` 给出 `0xA0000000`/`0xA0010000` 与 `/dev/mem` 教学局限，`CH11` 给出非一致性 `S_AXI_HP0_FPD` 对 `O_SYNC u-dma-buf` 与两批 ≤10% 稳定度门禁的要求，安全与真实性边界一条未丢。
   - 合并公理设计矩阵入 `CH08` 后，前 7 章先建构具体的神经元与事件机经验，第 8 章再用 `FR1–FR8` 统合全盘，概念负载由高变顺。
3. **叙事资产保护审查**：
   对照 `NARRATIVE_ASSET_MAP.md`，全部核心算例（`-56.5 mV`、`0.0625`、`>=` vs `>`、`clocked_accumulator.sv`、`tutorial_if_neuron.sv`、4 神经元 `[0,1,2,3]`、5 ns 时序预算、256 KiB CDMA 对比、MaleCNS 16.67 万级与 FlyWire 8,453 类型、6 项 1D 闭环轨迹、3 平台 W/J 基准表）100% 处于 `KEEP` 状态；绝未把章节压成提纲。

## 关卡结论

- **`M06-GATE`**：**`PASS`**（计划阶段全单元映射、逐项与联合 DSET 消融、叙事资产保护及跨章依赖检查均完成，标为 `AGENT_STRUCTURAL_SIMULATION`；实际成稿后须在 S08 对真实 Markdown 章节再执行一次成稿消融以争取 `M08-GATE`）
- **`G06`**：**`PASS`**（依赖 `G05/A-GATE=PASS` 与 `M06-GATE=PASS`，同步完成 `CHAPTER_CARDS.md` 与 `TRANSLATION_READINESS.md`）
