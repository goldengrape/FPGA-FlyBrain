# Edition Gate Ledger (`EDITION_GATE_LEDGER.md`, T28)

- **EDITION_ID / EDITION_MODE / SOURCE_EDITION_ID**：`fpga-flybrain-zh-CN` / `SOURCE_ORIGINAL` / `N/A`
- **WORKING_LANGUAGE / SOURCE_LANGUAGE / TARGET_LANGUAGE / TARGET_LOCALE**：`zh-CN` / `zh-CN` / `UNDECIDED` / `UNDECIDED`
- **RESEARCH_MARKET / MARKET_SCOPE**：`Amazon KDP & Cross-Disciplinary Technical Readers` / `PROVISIONAL`（2026-11-25 实查 KDP 不支持 `zh-CN`，定位暂保留作研究型母稿范围）
- **MANUSCRIPT_SHA256 / T27_PATH / CONTENT_REVISION_ID**：`a4ea5c5b4edff156fff914d0ba1c28f48d96089168fccbd71daa99a6f8a6c518` / [`book/00_admin/EDITION_CONTENT_MANIFEST.md`](file:///run/media/goldengrape/mobile_disk/code/FPGA-FlyBrain/book/00_admin/EDITION_CONTENT_MANIFEST.md) / `S09-REV3`
- **SOURCE_MANUSCRIPT_HASH / TARGET_MANUSCRIPT_HASH**：`a4ea5c5b4edff156fff914d0ba1c28f48d96089168fccbd71daa99a6f8a6c518` / `N/A`
- **PROFILE_ID / PROFILE_STATUS / ACTUAL_QA_COVERAGE**：`ZH-CN-APPENDIX-A-L01-L05-L07` / `ACTIVE` / 全书 18 份文稿（42,871 中文字符 / 144,204 总字符，15 幅带浅底板与标号的原生 SVG）及 `KDP_PACKAGE.md`、`book/README.md` 与双打包成品全量自动化正则扫描与 Agent 逐章通读核查
- **TRANSLATION_CHECK / T26_PATH / UNRESOLVED_UNMAPPED_COUNT**：`N/A`（`SOURCE_ORIGINAL` 母稿，`TARGET_LANGUAGE=UNDECIDED`；术语映射已备于 [`TRANSLATION_READINESS.md`](file:///run/media/goldengrape/mobile_disk/code/FPGA-FlyBrain/book/04_design/TRANSLATION_READINESS.md)） / `N/A` / `0`
- **SOURCE_RIGHTS_STATUS / TRANSLATION_RIGHTS_STATUS / TERRITORY_RIGHTS_STATUS / RIGHTS_EVIDENCE**：`VERIFIED_MIT_SOURCE` / `OWNER_REVIEW_REQUIRED` / `OWNER_REVIEW_REQUIRED` / [`LICENSE`](file:///run/media/goldengrape/mobile_disk/code/FPGA-FlyBrain/LICENSE)（MIT 开源代码与教案声明）与 [`ETHICS_REPORT.md`](file:///run/media/goldengrape/mobile_disk/code/FPGA-FlyBrain/book/06_review/ETHICS_REPORT.md)

## 核心阶段门禁台账（G01–G11）

| GATE | GATE_STATUS | 审查的根哈希 / 基线 | 实际完成范围与证据位置 | 来源证据复用标记 | 审查日期 | 失效原因 / 后续动作 |
|---|---|---|---|---|---|---|
| `G01` | `PASS` | `S01-INIT` | 立项承诺、读者范围与工作界限；[`PROJECT_CHARTER.md`](file:///run/media/goldengrape/mobile_disk/code/FPGA-FlyBrain/book/00_admin/PROJECT_CHARTER.md) | `NEW` | `2026-11-25` | 无；注意若未来修改 `TARGET_LANGUAGE`，需追加目标市场补充立项 |
| `G02` | `PASS` | `S02-MARKET-PROV` | 在 `MARKET_SCOPE=PROVISIONAL` 下完成同类竞品与 KDP 语言规则实查；[`MARKET_DOSSIER.md`](file:///run/media/goldengrape/mobile_disk/code/FPGA-FlyBrain/book/01_market/MARKET_DOSSIER.md) | `NEW` | `2026-11-25` | 正式决定发布语种或国内发行通道后按真实市场补全 |
| `G03` | `PASS` | `S03-RESEARCH` | 12 组检索日志、8 份公开/本地来源包与真实场景台账；[`PUBLIC_SCENE_LEDGER.md`](file:///run/media/goldengrape/mobile_disk/code/FPGA-FlyBrain/book/02_research/PUBLIC_SCENE_LEDGER.md) | `NEW` | `2026-11-25` | 已隔离无真人访谈与 bioRxiv HTTP 429 边界 |
| `G04` | `PASS` | `S04-EVIDENCE` | 21 项登记来源与 25 条主张核验及缺口登记；[`CLAIM_LEDGER.md`](file:///run/media/goldengrape/mobile_disk/code/FPGA-FlyBrain/book/03_evidence/CLAIM_LEDGER.md) | `NEW` | `2026-11-25` | `GAP-001`–`GAP-006` 已全部隔离为明确正文边界 |
| `G05` | `PASS` | `S05-OUTLINE-MINIMAL` | 15→13+2 宏观消融实验与依赖链逆向复测；[`OUTLINE_ABLATION_REPORT.md`](file:///run/media/goldengrape/mobile_disk/code/FPGA-FlyBrain/book/04_design/OUTLINE_ABLATION_REPORT.md) | `NEW` | `2026-11-25` | `A-GATE=PASS`；S08 未破坏大纲，无需重开 |
| `G06` | `PASS` | `S06-PLAN-v1` | 全书单元映射、DSET 计划消融与逐章卡；[`CHAPTER_ABLATION_PLAN.md`](file:///run/media/goldengrape/mobile_disk/code/FPGA-FlyBrain/book/04_design/CHAPTER_ABLATION_PLAN.md) | `NEW` | `2026-11-25` | `M06-GATE=PASS` |
| `G07` | `PASS` | `S07-DRAFT`（已迭代至 `a4ea5c5b...`） | 全书 18 份文档起草、`S09-REV2` 补全与 `S09-REV3` 全仓同步完成，`gen_review_assets.py` 与 `fixed_lif_neuron` 仿真实测通过；[`BATCH_MANIFEST.md`](file:///run/media/goldengrape/mobile_disk/code/FPGA-FlyBrain/book/00_admin/BATCH_MANIFEST.md) | `REVISED` | `2026-11-26` | 与 S09-REV3 修订一并冻结于当前根哈希 |
| `G08` | `PASS` | `a4ea5c5b4edff156fff914d0ba1c28f48d96089168fccbd71daa99a6f8a6c518` | 发展、认知、防御裁决、反训诫、叙事保护与实稿消融（含 SVG/源码对齐重核）；[`REVIEW_SCORECARD.md`](file:///run/media/goldengrape/mobile_disk/code/FPGA-FlyBrain/book/06_review/REVIEW_SCORECARD.md) | `REVISED` | `2026-11-26` | `F/N/R/L/M08` 五项附属门全数 `PASS` |
| `G09` | `PASS` | `a4ea5c5b4edff156fff914d0ba1c28f48d96089168fccbd71daa99a6f8a6c518` | 全 26 条 `CLM`、全仓工具链实跑（OSS CAD Suite + Vivado 2026.1 BD）与论文/数据手册事实核查；[`FACT_CHECK_REPORT.md`](file:///run/media/goldengrape/mobile_disk/code/FPGA-FlyBrain/book/06_review/FACT_CHECK_REPORT.md) | `REVISED` | `2026-11-26` | 仅对当前中文母稿根哈希有效；译版不可沿用本 PASS |
| `G10` | `REWORK` | `a4ea5c5b4edff156fff914d0ba1c28f48d96089168fccbd71daa99a6f8a6c518` | 已完成文案、`LOCAL_R/L/N_CHECK=PASS` 及 KDP 政策实访；[`KDP_PACKAGE.md`](file:///run/media/goldengrape/mobile_disk/code/FPGA-FlyBrain/book/07_publish/KDP_PACKAGE.md) | `REVISED` | `2026-11-26` | **阻断**：KDP 不支持 `zh-CN`；商用版权/地区权利与 AI 申报待出版者决定与签署 |
| `G11` | `REWORK` | `a4ea5c5b4edff156fff914d0ba1c28f48d96089168fccbd71daa99a6f8a6c518` | 已重跑 `build_epub.py` 生成 `S09-REV3` 审稿 EPUB3（`246,450` B，SHA-256 `e9ba22dee681ed0651581a4ee59233dc517979f94c55febe07e4f8154016f523`）并过内部 `24` XML/`86` 链接/`15` SVG/XHTML 禁用词核查；[`EPUB_QA.md`](file:///run/media/goldengrape/mobile_disk/code/FPGA-FlyBrain/book/07_publish/EPUB_QA.md) | `REVISED` | `2026-11-26` | 缺失 `epubcheck` 且未做软件/真机视觉预览；须在装有 `epubcheck` 环境运行检验与人工预览后重审 |

## 专项附加门禁（绑定同一根哈希 `a4ea5c5b...6c518`）

- **`A-GATE`**：`PASS`（[`OUTLINE_ABLATION_REPORT.md`](file:///run/media/goldengrape/mobile_disk/code/FPGA-FlyBrain/book/04_design/OUTLINE_ABLATION_REPORT.md)）
- **`M06-GATE`**：`PASS`（[`CHAPTER_ABLATION_PLAN.md`](file:///run/media/goldengrape/mobile_disk/code/FPGA-FlyBrain/book/04_design/CHAPTER_ABLATION_PLAN.md)）
- **`M08-GATE`**：`PASS`（[`CHAPTER_ABLATION_REPORT.md`](file:///run/media/goldengrape/mobile_disk/code/FPGA-FlyBrain/book/06_review/CHAPTER_ABLATION_REPORT.md)，根哈希 `a4ea5c5b4edff156fff914d0ba1c28f48d96089168fccbd71daa99a6f8a6c518`）
- **`F-GATE`**：`PASS`（[`FOCUS_EDIT_LOG.md`](file:///run/media/goldengrape/mobile_disk/code/FPGA-FlyBrain/book/06_review/FOCUS_EDIT_LOG.md)）
- **`L-GATE`**：`PASS`（[`LANGUAGE_EDIT_LOG.md`](file:///run/media/goldengrape/mobile_disk/code/FPGA-FlyBrain/book/06_review/LANGUAGE_EDIT_LOG.md)）
- **`R-GATE`**：`PASS`（[`READER_RESPECT_REPORT.md`](file:///run/media/goldengrape/mobile_disk/code/FPGA-FlyBrain/book/06_review/READER_RESPECT_REPORT.md)，`AUTHOR_HITS_AFTER=0`，`UNCLASSIFIED_HITS_AFTER=0`）
- **`N-GATE`**：`PASS`（[`NARRATIVE_INTEGRITY_REPORT.md`](file:///run/media/goldengrape/mobile_disk/code/FPGA-FlyBrain/book/06_review/NARRATIVE_INTEGRITY_REPORT.md)，`BLOCKING_NARRATIVE_DEFENSE=0`）

## 最终交付状态摘要

- **`ARTIFACT_STATUS`**：**`RESEARCH_DRAFT`**
- **`OWNER_HANDOFF_STATUS`**：**`OWNER_REVIEW_REQUIRED`**
- **`PUBLICATION_STATUS`**：**`UNKNOWN`**
- **`VALIDATION_BINDING`**：`REVISED` (`S09-REV3`)
- **当前核心阻断与下游指引**：简体中文母稿的研究、结构、起草、审校与事实核查（`G01`–`G09`）已全部扎实完成并冻结根哈希，并已产出供审稿的 EPUB3 成品；如需完成正式商业发行，出版者须解除两项外部阻断：① 决定目标出版平台或批准新语种衍生版（解除 `G10=REWORK`）；② 在装有 `epubcheck` 的环境中完成正式规范校验并做软件与真机视觉预览（关闭 `G11=REWORK`）。
