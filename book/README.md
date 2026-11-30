# 《从膜电位到果蝇脑芯片》全书文稿与工程档案索引

本目录将开源项目 `FPGA-FlyBrain` 重构为面向跨学科读者的简体中文非虚构技术专著研究母稿（版本标识 `fpga-flybrain-zh-CN` / `S09-REV4`），并完整留存立项、市场检索、事实主张、结构消融、语言审校与出版前核查文档（全仓库同步审校修订记录见各工程/课程目录）。

- **冻结书稿根哈希（18 份有序正文章节与附录，含 `APP03`、`15` 幅 SVG 及 `2026-11-29` KV260 真板实测与全脑基线更新）**：`59c4f8868c7ecd455ca8767202b791925d10bf7afa557da209c5935193f20cc7`
- **审稿用 EPUB3 电子书**：[`fpga-flybrain-zh-CN.epub`](07_publish/fpga-flybrain-zh-CN.epub)（`542,231` 字节，SHA-256 `30f9bfbf1cdd683520b3bc21f1aa6ef969624131b60b3267887097f0fcc964c8`，固定 ZIP 时间戳可重复构建，`24` 个 XML 解析通过、`89` 条导航链接，内嵌 `1024×1536` 复眼版 JPEG 封面 [`fpga-flybrain-zh-CN-cover-v3.jpg`](07_publish/fpga-flybrain-zh-CN-cover-v3.jpg)，由 [`build_epub.py`](00_admin/scripts/build_epub.py) 生成）
- **审稿用 Markdown 整本合并版**：[`fpga-flybrain-zh-CN.md`](07_publish/fpga-flybrain-zh-CN.md)（`259,895` 字节，SHA-256 `fbc8a59ee1dcd87494830ece73cad4dfd395287382274385145bceb4bb64d5a6`，由 [`build_merged_md.py`](00_admin/scripts/build_merged_md.py) 生成）
- **当前状态**：`ARTIFACT_STATUS = RESEARCH_DRAFT` ｜ 书稿已同步 KV260 教学实验、真实 MaleCNS 全脑差分与 DMA 运行时故障复盘 ｜ 此前版本的编辑门结果见审校档案 ｜ `G10 = REWORK`（Amazon KDP 官方暂不支持简体中文，待出版者选定发行通道或衍生语言）｜ `G11 = REWORK`（审稿用 `.epub` 已更新生成并通过内部 `24` XML/`89` 链接/`15` SVG/禁用词与零泄漏自检；当前环境未安装 `epubcheck` 且未做阅读器视觉预览）

---

## 一、全书正文与附录（`book/05_manuscript/`）

| 排序 | 文件名 | 内容主题 | 对应工程来源 |
|---|---|---|---|
| 00 | [`00_PROLOGUE.md`](05_manuscript/00_PROLOGUE.md) | 序章｜把一只果蝇的大脑翻译成硅片（三层翻译与项目现实边界） | `README.zh-CN.md`, `PROJECT_BIBLE.md` |
| 01 | [`CH01.md`](05_manuscript/CH01.md) | 第 1 章｜膜电位怎样变成一个可计算的神经元（LIF 离散循环与 `-56.5 mV` 算例） | `lessons/zh/01` |
| 02 | [`CH02.md`](05_manuscript/CH02.md) | 第 2 章｜硬件里的 0.22：有限位宽、定点数与冻结语义（`Q4` 量化与边界反例） | `lessons/zh/02–03` |
| 03 | [`CH03.md`](05_manuscript/CH03.md) | 第 3 章｜不靠“记在变量里”：组合逻辑、时钟边沿与寄存器反馈 | `lessons/zh/04–05` |
| 04 | [`CH04.md`](05_manuscript/CH04.md) | 第 4 章｜写下第一个硬件神经元：SystemVerilog 与 RTL（逐行拆解源码与绕回边界） | `lessons/zh/06–07`, `rtl/learning/` |
| 05 | [`CH05.md`](05_manuscript/CH05.md) | 第 5 章｜怎样证明硬件是对的：测试平台、波形与分层验证（L0–L7 验证金字塔） | `lessons/zh/08`, `TDD.md` |
| 06 | [`CH06.md`](05_manuscript/CH06.md) | 第 6 章｜如何装下十万神经元：存储分离与时间复用 | `lessons/zh/09`, `ADD.md` |
| 07 | [`CH07.md`](05_manuscript/CH07.md) | 第 7 章｜只为发生的脉冲干活：有界队列、背压与稀疏突触表 | `lessons/zh/10–11`, `MDD.md` |
| 08 | [`CH08.md`](05_manuscript/CH08.md) | 第 8 章｜一颗脉冲的旅程与全书公理设计蓝图（四神经元因果链与 `FR1–FR8` 解耦矩阵） | `lessons/zh/12`, `ADD.md`, `TRACE.md` |
| 09 | [`CH09.md`](05_manuscript/CH09.md) | 第 9 章｜仿真不是芯片：时序约束、壳层隔离与参考板 KV260（`-0.80 ns` 与安全前提） | `lessons/zh/13`, `labs/zh/00–04` |
| 10 | [`CH10.md`](05_manuscript/CH10.md) | 第 10 章｜电脑怎样与硅片对话：SoC 架构、片上 BRAM 与板上重放（`0xA0000000` / `0xA0010000`） | `lessons/zh/14–15`, `labs/zh/05–08` |
| 11 | [`CH11.md`](05_manuscript/CH11.md) | 第 11 章｜为什么搬数据比加法更难：内存层次、DDR 与 AXI 突发传输（DMA 与完整性门禁） | `lessons/zh/16–18`, `labs/zh/09–10` |
| 12 | [`CH12.md`](05_manuscript/CH12.md) | 第 12 章｜什么是连接组：把 MaleCNS 变成可校验的硬件镜像 | `lessons/zh/19–20`, MaleCNS / FlyWire |
| 13 | [`CH13.md`](05_manuscript/CH13.md) | 第 13 章｜规模、闭环与公平对比：瓶颈漂移、虚拟世界与 CPU/GPU/FPGA | `lessons/zh/21–23`, `TDD.md` |
| 14 | [`14_EPILOGUE.md`](05_manuscript/14_EPILOGUE.md) | 尾声｜从一台机器到一种看问题的方式（生物复杂度阶梯与当前未完成里程碑） | `PROJECT_BIBLE.md`, `RMD.md` |
| A1 | [`APP01_KV260_LAB_GUIDE.md`](05_manuscript/APP01_KV260_LAB_GUIDE.md) | 附录一｜AMD Kria KV260 实体实验速查与十层故障排查指南 | `PHYSICAL_FPGA_LABS.md`, `boards/kv260/` |
| A2 | [`APP02_GLOSSARY_AND_REPO_MAP.md`](05_manuscript/APP02_GLOSSARY_AND_REPO_MAP.md) | 附录二｜三层翻译术语表与课程仓库映射 | `GLOSSARY.md`, `README.zh-CN.md` |
| A3 | [`APP03_REFERENCES_AND_REPRO.md`](05_manuscript/APP03_REFERENCES_AND_REPRO.md) | 附录三｜参考文献、知识产权隔离与可复现校验清单 | *Cell* 2026 MaleCNS, AMD `DS987`/`UG1089`, `u-dma-buf` |

---

## 二、规划、研究、设计、审校与出版前交付文档

- **立项与版本管理（`book/00_admin/`）**：
  - [`PROJECT_CHARTER.md`](00_admin/PROJECT_CHARTER.md)、[`VOICE_PROFILE.md`](00_admin/VOICE_PROFILE.md)、[`DECISION_LOG.md`](00_admin/DECISION_LOG.md)、[`AGENT_CAPABILITY_REPORT.md`](00_admin/AGENT_CAPABILITY_REPORT.md)
  - [`EDITION_CONTENT_MANIFEST.md`](00_admin/EDITION_CONTENT_MANIFEST.md)、[`BATCH_MANIFEST.md`](00_admin/BATCH_MANIFEST.md)、[`CONTINUITY_LOG.md`](00_admin/CONTINUITY_LOG.md)
  - [`EDITION_GATE_LEDGER.md`](00_admin/EDITION_GATE_LEDGER.md)、[`STAGE_RUN_LOG.md`](00_admin/STAGE_RUN_LOG.md)
  - 辅助校验、绘图与打包脚本：`book/00_admin/scripts/audit_manuscript.py`、`book/00_admin/scripts/edition_manifest.py`、`book/00_admin/scripts/gen_review_assets.py`、`book/00_admin/scripts/build_epub.py` 与 `book/00_admin/scripts/build_merged_md.py`
- **市场与公开研究（`book/01_market/`, `book/02_research/`, `book/03_evidence/`）**：
  - [`MARKET_DOSSIER.md`](01_market/MARKET_DOSSIER.md)、[`SEARCH_LOG.md`](02_research/SEARCH_LOG.md)、[`PUBLIC_SOURCE_BANK.md`](02_research/PUBLIC_SOURCE_BANK.md)、[`PUBLIC_SCENE_LEDGER.md`](02_research/PUBLIC_SCENE_LEDGER.md)
  - [`SOURCE_REGISTER.md`](03_evidence/SOURCE_REGISTER.md)、[`CLAIM_LEDGER.md`](03_evidence/CLAIM_LEDGER.md)、[`RESEARCH_GAPS.md`](03_evidence/RESEARCH_GAPS.md)
- **结构设计（`book/04_design/`）**：
  - [`OUTLINE_ABLATION_REPORT.md`](04_design/OUTLINE_ABLATION_REPORT.md)、[`BOOK_BLUEPRINT.md`](04_design/BOOK_BLUEPRINT.md)、[`CHAPTER_UNIT_MAP.md`](04_design/CHAPTER_UNIT_MAP.md)、[`CHAPTER_ABLATION_PLAN.md`](04_design/CHAPTER_ABLATION_PLAN.md)、[`CHAPTER_CARDS.md`](04_design/CHAPTER_CARDS.md)、[`TRANSLATION_READINESS.md`](04_design/TRANSLATION_READINESS.md)
- **质量审校与事实核查（`book/06_review/`）**：
  - [`NARRATIVE_ASSET_MAP.md`](06_review/NARRATIVE_ASSET_MAP.md)、[`DEVELOPMENTAL_EDIT.md`](06_review/DEVELOPMENTAL_EDIT.md)、[`LANGUAGE_EDIT_LOG.md`](06_review/LANGUAGE_EDIT_LOG.md)、[`FOCUS_EDIT_LOG.md`](06_review/FOCUS_EDIT_LOG.md)、[`CHAPTER_ABLATION_REPORT.md`](06_review/CHAPTER_ABLATION_REPORT.md)、[`NARRATIVE_INTEGRITY_REPORT.md`](06_review/NARRATIVE_INTEGRITY_REPORT.md)、[`READER_RESPECT_REPORT.md`](06_review/READER_RESPECT_REPORT.md)、[`REVIEW_SCORECARD.md`](06_review/REVIEW_SCORECARD.md)、[`FACT_CHECK_REPORT.md`](06_review/FACT_CHECK_REPORT.md)、[`ETHICS_REPORT.md`](06_review/ETHICS_REPORT.md)
- **出版包装与所有权交接（`book/07_publish/`）**：
  - [`fpga-flybrain-zh-CN.epub`](07_publish/fpga-flybrain-zh-CN.epub)、[`fpga-flybrain-zh-CN.md`](07_publish/fpga-flybrain-zh-CN.md)、[`KDP_PACKAGE.md`](07_publish/KDP_PACKAGE.md)、[`EPUB_QA.md`](07_publish/EPUB_QA.md)、[`OWNER_HANDOFF.md`](07_publish/OWNER_HANDOFF.md)
