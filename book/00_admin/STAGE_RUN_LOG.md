# Stage Run Log (`STAGE_RUN_LOG.md`, T17)

- **项目 / 版本标识 / 执行日期**：`FPGA-FlyBrain-Book` / `fpga-flybrain-zh-CN` (`S09-REV3`) / `2026-11-26`
- **WORKING_LANGUAGE / SOURCE_LANGUAGE / TARGET_LANGUAGE / TARGET_LOCALE / EDITION_ID**：`zh-CN` / `zh-CN` / `UNDECIDED` / `UNDECIDED` / `fpga-flybrain-zh-CN`
- **TASK_SCOPE / EDIT_LEVEL / 授权交付范围**：`FULL_BOOK` / `BOOK` / 归档于 `book/` 目录；在后续全仓审校阶段，亦已同步修订原仓文档、Vivado/RTL/runtime 脚本与教学测试套件
- **EDITION_CONTENT_MANIFEST (T27) 根哈希**：`a4ea5c5b4edff156fff914d0ba1c28f48d96089168fccbd71daa99a6f8a6c518`
- **实际具备与调动工具**：本地文件系统读写、`python3`（`.venv/bin/python3` 含 `numpy`、`pytest`、`matplotlib`）、OSS CAD Suite（`~/oss-cad-suite/bin`：`iverilog 14.0`、`vvp 14.0`、`verilator 5.055`、`yosys 0.71+115`）、`/tools/Xilinx/2026.1/Vivado/bin/vivado`（`Vivado v2026.1`）、`curl` / `search_web`、自研审校与打包脚本 [`audit_manuscript.py`](file:///run/media/goldengrape/mobile_disk/code/FPGA-FlyBrain/book/00_admin/scripts/audit_manuscript.py) / [`edition_manifest.py`](file:///run/media/goldengrape/mobile_disk/code/FPGA-FlyBrain/book/00_admin/scripts/edition_manifest.py)；缺失工具：`pandoc`、`epubcheck`、`ebook-convert`、`calibre`、`rg`（均为 `NOT_FOUND`）。

---

## 分阶段真实运行日志

### 1. S00–S04：环境探明、立项、市场与证据锁定（`G01`–`G04 = PASS`）
- **实测动作**：
  - 检测本机电子书工具及仿真器可用性，记录真实能力报告 [`AGENT_CAPABILITY_REPORT.md`](file:///run/media/goldengrape/mobile_disk/code/FPGA-FlyBrain/book/00_admin/AGENT_CAPABILITY_REPORT.md)。
  - 逐一实读仓库 `LICENSE`、`README.zh-CN.md`、`docs/zh/*`（14 份治理与技术文档）、`rtl/learning/*.sv`、`tb/learning/*.sv`、`boards/kv260/{rtl/*.sv,constraints/*.xdc,fixtures/*.json}` 及 `lessons/zh/01..23.ipynb`、`labs/zh/00..10.ipynb`。
  - 网页直访验证外部地址（`QRY-001`–`QRY-012`）：EPFL *Neuronal Dynamics* §1.3、Nature FlyWire (Schlegel et al. 2024)、Janelia MaleCNS Release Notes (`v0.9`/`v1.0` + 2026-09-03 *Cell* 论文摘要)、MIT Axiomatic Design、`snnbook.net`、Amazon KDP `G200673300` & `G200672390`。记录 bioRxiv 返回 HTTP 429 (`INACCESSIBLE`) 与 AMD UG1089 HTML 壳局限。
- **核心成果**：确立 `MARKET_SCOPE=PROVISIONAL` 边界，建成 `SRC-001`–`SRC-021` 与 `CLM-001`–`CLM-025`（全部 `VERIFIED_FOR_CLAIM` / 明确透明摘要归属）。

### 2. S05–S06：结构消融、单元地图与逐章设计（`G05/A-GATE=PASS`, `G06/M06-GATE=PASS`）
- **实测动作**：执行宏观大纲反事实消融（`OUTLINE_ABLATION_REPORT.md`），裁定将原始 15 正文章精简重组为 13 正文章 + 序章 + 尾声 + 2 附录（合并公理设计大纲入 `CH08`、集中 KV260 操作入 `APP01`），冻结叙事资产与 `CHAPTER_UNIT_MAP.md` / `CHAPTER_CARDS.md` / `TRANSLATION_READINESS.md`。

### 3. S07–S08：全书分批起草、数值验算、编辑修订与根哈希冻结（`G07–G08=PASS`）
- **实测批次 (`BATCH_MANIFEST.md`)**：按 `B1` (`00_PROLOGUE`, `CH01`–`CH02`) → `B2` (`CH03`–`CH05`) → `B3` (`CH06`–`CH08`) → `B4` (`CH09`–`CH11`, `APP01`) → `B5` (`CH12`–`CH13`, `14_EPILOGUE`, `APP02`) → `S08-MERGE` 完成全 17 份文稿实写，并在 `.venv/bin/python3` 中验算正文涉及全部数学算例（`-56.5 mV`、`Q4 0.0625`、FIFO `[2,5,7,9]`、4 神经元事件机 `[0,1,2,3]` 等）。
- **S08 实地修订与自动化检验**：
  - 修正 `CH09.md` `200 MHz` 建立时间余量为 `-0.80 ns`；补齐 `CH08.md` Step 1 `accum=[0,0,0,0]` 与 `AC-001`–`AC-005`；为 `CH03.md` 增加同步复位表并改写“本课程”→“本书”；为 `CH06.md` 增补 8 神经元单/双引擎对比；清除 `CH02`, `CH04`, `CH07`–`CH10`, `APP01` 引导口吻词汇。
  - 运行 `python3 book/00_admin/scripts/audit_manuscript.py book/05_manuscript/*.md`：`TOTAL_CJK_CHARS=36155`、`TOTAL_CHARS=100360`、`TOTAL_LITERAL_HITS("值得")=0`、`TOTAL_LECTURE_HITS=0`、`TOTAL_MANUSCRIPT_BOILERPLATE_HITS=0`（仅存 7 处合法工程区分用词 `不等于`，逐一核定保留）。
  - 运行 `edition_manifest.py` 冻结根哈希：`2bce354c3baef514e78be1a81825080dc58e2be3e5335de6f8301c19efa54ef8`。
  - 输出全套 7 份 S08 审校报告（`DEVELOPMENTAL_EDIT.md`、`LANGUAGE_EDIT_LOG.md`、`FOCUS_EDIT_LOG.md`、`CHAPTER_ABLATION_REPORT.md`、`NARRATIVE_INTEGRITY_REPORT.md`、`READER_RESPECT_REPORT.md`、`REVIEW_SCORECARD.md`）。

### 4. S09–S11：事实合规复审、KDP 包装与诚实交接（`G09=PASS`, `G10=REWORK`, `G11=NOT_RUN`）
- **实测动作**：
  - 对冻结根哈希与 S08 4 项回核队列及全 25 条 `CLM` 出具 [`FACT_CHECK_REPORT.md`](file:///run/media/goldengrape/mobile_disk/code/FPGA-FlyBrain/book/06_review/FACT_CHECK_REPORT.md) 与 [`ETHICS_REPORT.md`](file:///run/media/goldengrape/mobile_disk/code/FPGA-FlyBrain/book/06_review/ETHICS_REPORT.md)。
  - 完成 [`KDP_PACKAGE.md`](file:///run/media/goldengrape/mobile_disk/code/FPGA-FlyBrain/book/07_publish/KDP_PACKAGE.md)、[`EPUB_QA.md`](file:///run/media/goldengrape/mobile_disk/code/FPGA-FlyBrain/book/07_publish/EPUB_QA.md)、[`OWNER_HANDOFF.md`](file:///run/media/goldengrape/mobile_disk/code/FPGA-FlyBrain/book/07_publish/OWNER_HANDOFF.md)、[`EDITION_GATE_LEDGER.md`](file:///run/media/goldengrape/mobile_disk/code/FPGA-FlyBrain/book/00_admin/EDITION_GATE_LEDGER.md) 与 [`book/README.md`](file:///run/media/goldengrape/mobile_disk/code/FPGA-FlyBrain/book/README.md)。
  - 针对 `KDP_PACKAGE.md` 与 `book/README.md` 同步加跑 `audit_manuscript.py`，确保所有面向读者与包装文本均保持禁用词 `0` 命中、训诫 `0` 命中。

- **后续增量（S11 初版 EPUB 构建与整合 MD 导出，2026-11-25 22:21）**：
  - 按用户审稿需求，构建第一轮 EPUB3（`221,702` B）与整合 MD 审稿稿。

### 5. S09-REV2：三方外审分诊、缺失核心承诺补全与重打包（`G08/G09=PASS`, `G10=REWORK`, `G11=REWORK`）
- **实测动作**：
  - 结合 Gemini / ChatGPT / Qwen 三份外部审稿意见与 `git`/`wc -l`/`UG1089`/数据手册对照核查：采纳缺失承诺补全与技术精度修正，拒斥 ChatGPT 病态防御（章前徽章化堆砌/破坏节律/越界内容）与已证伪警报（`HEAD` 长度、`18/38` 行模块计数、`DS34`、GFM 表格）。
  - 编写并执行 [`gen_review_assets.py`](file:///run/media/goldengrape/mobile_disk/code/FPGA-FlyBrain/book/00_admin/scripts/gen_review_assets.py)，完成纯整数 `Q8.8` 移位 LIF 轨迹（步 3、9 发放，`-32768 + (-5000) -> -32768` 饱和）、惰性漏电 10 拍分歧（精确 `53.9305` / 一次 `54` / 右移 `56` / 舍偶 `53`）、K26 SOM (`2.88 MiB`) × MaleCNS (*Cell*, `~166,700` 神经元 / `~2,560 万` 聚合边 / `0.205–20.480 GB/s` DDR4 持续带宽) 与 4 张新建 SVG 数据验证。
  - 更新全部 18 份 `book/05_manuscript/*.md`（含新增 `CH04 §4.4 fixed_lif_neuron` RTL、`CH07 §7.1` 有界 `valid/ready` 与死锁、`CH08 §8.4` 惰性衰减、`CH13 §13.2` 全脑预算、`APP03_REFERENCES_AND_REPRO.md`），运行 `audit_manuscript.py`（`TOTAL_CJK_CHARS=42687`, `TOTAL_CHARS=142107`, `值得=0`, `lecture=0`, `boilerplate=0`）与 `edition_manifest.py`（重冻结根哈希 `79642576b134a7cf3c6f5df36354aa790f547355c544bb334684fd37c3f8a332`）。
  - 更新并重跑 `build_epub.py` 与 `build_merged_md.py`，产出 [`fpga-flybrain-zh-CN.epub`](file:///run/media/goldengrape/mobile_disk/code/FPGA-FlyBrain/book/07_publish/fpga-flybrain-zh-CN.epub)（`245,044` B，SHA-256 `b888f8a9d800a5118461812f78b17f255a75b282d96d314fc0865e46b119fcda`，`24` XML/`86` nav/`77` ncx/`15` SVG/`banned=0`）与 [`fpga-flybrain-zh-CN.md`](file:///run/media/goldengrape/mobile_disk/code/FPGA-FlyBrain/book/07_publish/fpga-flybrain-zh-CN.md)（`245,472` B，SHA-256 `e08793cebad95fcf461d7b54b7da8ec6befaef3923b2d7bad04f63c7e7c68346`，`18` 章/`80` 锚点/`15` SVG/`banned=0`）。`G10`/`G11` 仍诚实保持 `REWORK`。

### 6. S09-REV3：全仓综合审校同步与图表/构建规范升级（`G08/G09=PASS`, `G10=REWORK`, `G11=REWORK`）
- **实测动作**：
  - 将 `fixed_lif_neuron.sv` 与自检测试台 `fixed_lif_neuron_tb.sv` 正式收入 `rtl/learning/` 与 `tb/learning/`（采用 `always_comb` 外部连续赋值扩展，通过 Icarus `14.0`、Verilator `5.055 -Wall` 与 Yosys `0.71+115` 零告警验证），同步更新 `CH04 §4.4` 与 `APP02`。
  - 如实更新 `00_PROLOGUE`、`CH05`、`CH09`、`14_EPILOGUE`、`APP01`、`APP03` 中的工具链与构建验证记录：本机已完成 OSS CAD Suite 教学仿真/综合与 `Vivado 2026.1` `check_vivado.tcl`、`LAB-HW-03` 比特流构建、5 个 Block Design 脚本 `validate_bd_design` 零错误验证（禁用未用 `M_AXI_GP0/1` 并为 BRAM 接口补齐 `MASTER_TYPE BRAM_CTRL`）；物理上板 `T-HW-001~011` 与 `MOD-001~014` 保持待实测口径。
  - 为全部 11 张透明架构 SVG 增加 `#f8fafc` 浅底板 `<rect>` 与 `图 X-Y：` 标号；修复 `audit_manuscript.py` `<svg\s` 正则与 XML/图注/浅底板断言；为 `build_merged_md.py` 补充图注渲染并将双产物脚本升版 `S09-REV3`。
  - 重跑 `audit_manuscript.py`（`TOTAL_CJK_CHARS=42871`, `TOTAL_CHARS=144204`, `值得=0`, `lecture=0`, `boilerplate=0`, `svg_issues=0`）、`edition_manifest.py`（根哈希 `a4ea5c5b4edff156fff914d0ba1c28f48d96089168fccbd71daa99a6f8a6c518`）、`build_epub.py`（`246,450` B，SHA-256 `e9ba22dee681ed0651581a4ee59233dc517979f94c55febe07e4f8154016f523`）与 `build_merged_md.py`（`249,526` B，SHA-256 `f5197b030221aeb3fdf9f0fa79e642cd9e3d38781707a72ef41449191408d3da`）。

---

## 本阶段明确无法执行的线下动作

- 真人读者试读、有声朗读实验与教育成效统计（`NOT_RUN`）；
- AMD Kria KV260 实体开发板上电烧录与 PS/Linux 物理实测 `T-HW-001~011`（`NOT_RUN`；本机仅已完成 OSS CAD Suite 仿真/静态与 Vivado 2026.1 host 构建/BD 校验）；
- `epubcheck` 官方标准校验、软件与真机预览（`NOT_RUN`）；
- KDP 后台设置、税务、商用版权签署及 AI 内容声明与实际提交（`NOT_RUN` / `OWNER_HANDOFF`）。

## 后续最小步骤

- **交由出版者 / 项目所有者执行 (`OWNER_HANDOFF`)**：① 在阅读器打开 `fpga-flybrain-zh-CN.epub` 审稿；② 决定出版平台或批准繁体中文/英文衍生版本以解决 `G10=REWORK`；③ 在装有 `epubcheck` 的环境中执行规范校验与视觉校样以关闭 `G11=REWORK`。
