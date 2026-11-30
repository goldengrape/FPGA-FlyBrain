# Chapter Continuity Log (`CONTINUITY_LOG.md`, T10)

- **当前锁定版本 / 根哈希**：`fpga-flybrain-zh-CN` (`S09-REV4`) / `59c4f8868c7ecd455ca8767202b791925d10bf7afa557da209c5935193f20cc7`

| 事实或术语 | 当前规范写法 | 首次出现位置 | 其他章节是否一致 | 来源 / 版本 | 处理结论 |
|---|---|---|---|---|---|
| 核心器件与参考板 | AMD Kria KV260 Vision AI Starter Kit (`xck26-sfvc784-2LV-c`) | `00_PROLOGUE` / `CH09` | 一致（`CH09`, `CH10`, `CH11`, `APP01`, `APP02` 全文统一） | `KV260_REFERENCE_PLATFORM.md` | 已核对一致 |
| 三个冻结物理映射基地址 | `0xA0000000` (4 KiB BRAM), `0xA0010000` (AXI GPIO), `0xA0020000` (AXI CDMA) | `CH10` / `CH11` | 一致（`CH10`, `CH11`, `APP01` 无冲突） | `PHYSICAL_FPGA_LABS.md`, `MDD.md` | 已核对一致 |
| Bank 45 五引脚映射 | `J11`, `J10`, `K13`, `F11`, `A12` (`LVCMOS33`, `5'b10101`) | `CH09` | 一致（`CH09`, `APP01` 完全吻合） | `boards/kv260/constraints/bank45_gpio.xdc` | 已核对一致 |
| 教学定点数与 RTL 演化边界 | `clocked_accumulator.sv` 与 `tutorial_if_neuron.sv` 采用 8 位补码绕回且非正式 `MOD-003`；`CH02 §2.4` + `CH04 §4.4 fixed_lif_neuron` 补全 16 位有符号 `Q8.8` 移位衰减饱和 LIF，并已同步入仓（仍属教学验证示范，非正式 `MOD-003`） | `CH02` / `CH04` | 一致（`CH02`, `CH04`, `CH05`, `14_EPILOGUE`, `APP02`, `APP03`） | `rtl/learning/fixed_lif_neuron.sv`, `tb/learning/fixed_lif_neuron_tb.sv`, `gen_review_assets.py` | S09-REV3 已入仓并零告警通过实测 |
| 教学四神经元重放事件机 | `threshold=[99,2,1,3]`, `records=[(1,+2),(2,+1),(3,+2),(3,+1)]`, `spike_order=[0,1,2,3]` | `CH08` | 一致（`CH08` 与 `CH10`、`APP01` 无缝衔接同一拓扑与事件编码 `0x01020201` `[15:8]` 复位前累加与 4-bit `<=16` 限制） | `lessons/zh/12_one_spike_journey.ipynb`, `lab08_four_neuron_replay_v1.json`, `kv260_small_replay_engine.sv` | S09-REV2 澄清位域与限宽 |
| MaleCNS 与 FlyWire 规模数字 | MaleCNS: `v1.0` (2026-06-08), *Cell* (2026-09-03, DOI `10.1016/j.cell.2026.08.015`), `~166,700` 神经元、`11,710` 类型、`~2,560 万` 聚合连接边 vs `~1.24–1.25 亿` 突触接触点；FlyWire: `8,453` 类型 | `00_PROLOGUE` / `CH12` | 一致（`00_PROLOGUE`, `CH06`, `CH12`, `CH13`, `APP03` 均区分聚合边与接触点，另记预印本 `166,691` / `11,691` 口径演进） | `male-cns.janelia.org/release/`, `DOI: 10.1016/j.cell.2026.08.015`, `DS987` | S09-REV2 已核对一致 |
| 公理设计已接受耦合 | `FR1–FR8 / DP1–DP8` 下三角形式可解耦设计矩阵 + `AC-001` 至 `AC-005` 共五项 | `CH08` | 一致（`CH08 §8.2–8.3` 写明模块替换测试约束与完整 5 项已接受耦合） | `docs/zh/ADD.md` §7 | S09-REV2 已修正表述 |
| 工程验收边界 | LAB-HW-00~10、MaleCNS 1,024 神经元子图和 166,700 神经元全镜像均已实板验证。全脑证据覆盖三个有刺激时间步，持续吞吐、长期稳定性与闭环仍待验证 | `00_PROLOGUE` | 一致（`00_PROLOGUE`, `CH12`, `CH13`, `14_EPILOGUE`, `APP01`, `APP02`, `APP03` 已同步） | `fullbrain/README.md`, `boards/kv260/evidence/malecns-baseline/` | S09-REV4 已审校锁定 |
| 缩写首次展开规则 | `中文全称（English Full Name, ABBR）` | 全书各首现章 | 一致（FPGA, LIF, bit, RTL, HDL, DUT, RAM, FIFO, CSR, FR/DP, I/O, SoC, PS, PL, MMIO, BRAM, URAM, DDR SDRAM, AXI, SHA-256, CPU, GPU, SNN） | `LEARNING_PATH.md` LP-T1 | 已核对一致 |
| 自称体例（本书 vs 原仓库课程） | 本书统称“本书”，引用仓库原课程时才称“课程/仓库” | 全书 | 一致（`CH03.md` 等全篇无“本课程”误混） | `VOICE_PROFILE.md` | 已核对一致 |
| 相邻章节过渡链 | `00→01→02→03→04→05→06→07→08→09→10→11→12→13→14→APP01→APP02→APP03` | 各章末/章首 | 连贯自然，每章末的问题由下一章开篇直接承接，15 幅 SVG 统一浅底色与 `图 X-Y：` 标号 | S09-REV3 全 18 文件核对 | 已核对一致 |
