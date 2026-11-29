# Research Gaps & Truth Boundaries (`RESEARCH_GAPS.md`)

本文件集中列出当前核查中客观存在的研究缺口与工具限制，说明它们为何不构成“虚构理由”，以及本书架构如何正面消化这些边界。

| GAP-ID | 缺口或未核实项 | 当前状态 | 为什么不能补造或绕过 | 本书的正向处理策略 |
|---|---|---|---|---|
| GAP-001 | 实体 KV260 物理板实测（`T-HW-001~011`）、Bank 45 物理极性、Vivado 2026.1 升格为实测支持基线与 Ubuntu 24.04 官方 expected SHA-256 | `UNVERIFIED`（本地已通过 Vivado 2026.1 `check_vivado.tcl`、`LAB-HW-03` 构建与 5 个 BD `validate_bd_design`；实体板上 `T-HW` 仍待执行） | 无物理板连接与实测采集，任何实板现象或带宽测量数字一旦写入即属编造 | 第 9–11 章重点写透底层工程原理、冻结接口（引脚、地址、DMA 契约、两批稳定度门禁），清晰区分“主机 Vivado 构建/BD 校验已通”与“实板实测尚待执行”，不虚构 LED 极性或 DMA 加速比 |
| GAP-002 | 正式生产模块 `MOD-001~014` 与全量 166.7K MaleCNS 上板运行（`RMD-017~028`） | 仓库尚未声明完成 | 仓库第 19–23 课当前交付的是教学 fixture、合成规模分析与 1D 玩具闭环 | 第 12–13 章讲清从生物连接到可校验硬件镜像的工程方法和瓶颈模型，明确指出全脑实跑是面向读者的北极星工程路径，而非已完成跑分 |
| GAP-003 | Berg et al. (*Cell*, 2026) bioRxiv 预印本原文直接抓取与 AMD UG1089 HTML 门户正文渲染 | bioRxiv 返回 HTTP 429 (`INACCESSIBLE`)；UG1089 为 JS 门户 (`INACCESSIBLE_RAW_HTML`) | 不可把被反爬挡住或 JS 未渲染的页面假称为“已逐页通读” | MaleCNS 发布时间线与 CC-BY 许可取自直接打开的 `male-cns.janelia.org/release/`，具体规模数据标注为公开摘要交叉确认；KV260 接口细节以仓库一贯使用的 `KV260_REFERENCE_PLATFORM.md` 与检索印证为边界 |
| GAP-004 | 本机环境缺少 `pandoc`、`epubcheck` 与阅读器视觉预览软件 | `NOT_FOUND`（注：OSS CAD Suite 与 Vivado 2026.1 已在本机实配并运行通过） | 不可用普通 ZIP 脚本替代 `epubcheck`，亦不可略过视觉预览直标 `G11=PASS` | 诚实维持 `G11=REWORK` 并保留自建脚本与标准 `pandoc`/`epubcheck` 验收命令；HDL 与 BD 工具链按真实实测结果记录 |
| GAP-005 | Amazon KDP 不支持简体中文出版且目标出版语种暂未由用户选定 | `TARGET_LANGUAGE=UNDECIDED`，KDP 官方支持列表核实无 `zh-CN` | 不得擅自替出版者决定改成英文书或隐藏平台语言限制 | 完成严谨的 `zh-CN` 母稿与《翻译准备清单》（`TRANSLATION_READINESS.md`），并将 `G10` 诚实标为 `REWORK` 交由 `OWNER_HANDOFF.md` 决策 |
| GAP-006 | 无真人学生试读、无教师课堂对照实验、无专家署名审核 | 能力边界（RUNBOOK A） | AI Agent 无法进行真人试验 | 全书所有认知走查与消融试验严格标记 `AGENT_STRUCTURAL_SIMULATION` 或 `AGENT_SIMULATION`，绝不出现虚构读者反馈 |
