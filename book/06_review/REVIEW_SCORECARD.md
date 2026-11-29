# Evidence & Editorial Review Scorecard (`REVIEW_SCORECARD.md`, T12)

- **项目 / 版本 / 根哈希 / 日期**：`fpga-flybrain-zh-CN` / `S09-REV3` / `a4ea5c5b4edff156fff914d0ba1c28f48d96089168fccbd71daa99a6f8a6c518` / `2026-11-26`
- **说明**：本评分表仅总结 S01–S08 已观察文本、脚本日志与可核来源；**所有未解决 P0 若存在不得由总分覆盖**（当前 S08 内部 P0 已清零，最终出版级事实与平台交付门控由 S09/S10/S11 独立把关）。

| 维度 | 判据 | 观察到的文本或工具日志 | 遗留 P0/P1/P2 | 行动 |
|---|---|---|---|---|
| 真实性 | 无假访谈 / 无假硬件跑板实测，事实逐条可追 | 所有算例来自本地仓库 `lessons/zh/`、`labs/zh/`、`rtl/`、`boards/kv260/` 实读与 Python 验证；明确标示 `T-HW-001~010`、`MOD-001~014` 尚未完成物理运行；`CH09` `-0.80 ns` 已修正 | 无未闭环 P0（移交 S09 对冻结根哈希执行 `G09` 逐条复审） | 移交 S09 出具 `FACT_CHECK_REPORT.md` |
| 主承诺 | 与内容一致，不虚夸全脑芯片成品 | `00_PROLOGUE` 给出跨学科“设计方法+教学硬件原型”契约，`CH01`–`CH13` 与 `14_EPILOGUE` 逐层兑现 | 无 | 保持；S10 销售文案严守同口径 |
| 章节信息增量 | 不空转，讲深科学/数学/RTL/总线机理 | 移除 `DSET` 教学外壳后，补齐 `CH03` 复位表、`CH06` 8 神经元单/双引擎对比、`CH08` Step 1 轨迹与 `AC-001`–`AC-005` | 无 | 已在 `M08-GATE` 验证 |
| 推理与例外 | 反证与研究过程留后台，正文紧贴主张给出实质边界与安全条件 | `CLAIM_LEDGER.md` 收纳全部分支条件与检索局限；正文仅在相关单元写明边界，7 处 `不等于` 经 `L06` 核查均为精确概念区分 | 无 | 见 `FOCUS_EDIT_LOG.md` & `NARRATIVE_INTEGRITY_REPORT.md` |
| 目标语言可读性 | 按 `EDITION_ID=fpga-flybrain-zh-CN` 执行 `ZH = 附录 A + L01 + L05 + L07`，保真且零禁用词/零训诫 | `audit_manuscript.py` 全书扫描 `banned("值得")=0`、`lecture=0`、`boilerplate=0`；`L07` 认知跳跃处已补齐 | 无 | 见 `LANGUAGE_EDIT_LOG.md` & `READER_RESPECT_REPORT.md` |
| 跨语言版本保真（如适用） | `EDITION_MODE=SOURCE_ORIGINAL`，`TARGET_LANGUAGE=UNDECIDED` | 已建立 `TRANSLATION_READINESS.md` 词汇对照并绑定最新 `SOURCE_MANUSCRIPT_HASH`；未强套英文规则 | 无（未来如衍生英/繁版本再启动 `L08/T26`） | 将来定稿目标语言时另立 `EDITION_ID` |
| 阅读路径与走查属性 | 仅记 `AGENT_SIMULATION` / `AGENT_TEXTUAL_REVIEW`，不冒充真人试读 | 所有设计、消融与可读性报告明确写明“无真人读者试读 / 未现场测板” | 无 | 交接时向出版者列明 `NOT_RUN` 项 |

## S08 关卡综合裁决

- **`F-GATE`**：**`PASS`**（见 `FOCUS_EDIT_LOG.md`：防御性冗余已清理，`00_PROLOGUE` 工程进度总表收拢现状，拒斥无休止徽章式防御，重大电气与缓存边界紧邻关键操作保留）
- **`N-GATE`**：**`PASS`**（见 `NARRATIVE_INTEGRITY_REPORT.md`：全书 11 组既有算例 + `fixed_lif_neuron` / `惰性衰减` / `K26 全脑预算` 3 项新增闭环算例、5 段真实 SV 模块、15 幅原生 SVG 完整无损，相邻章节衔接自然）
- **`R-GATE`**：**`PASS`**（见 `READER_RESPECT_REPORT.md`：`AUTHOR_HITS_AFTER=0`，`UNCLASSIFIED_HITS_AFTER=0`，`TOTAL_LECTURE_HITS=0`）
- **`L-GATE`**：**`PASS`**（见 `LANGUAGE_EDIT_LOG.md`：覆盖 `zh-CN` 全部 18 份文稿，`42,871` 中文字符 / `144,204` 总字符，S09-REV3 全项事实已重核）
- **`M08-GATE`**：**`PASS`**（见 `CHAPTER_ABLATION_REPORT.md`：成稿实测消融通过，补齐 `CH04 §4.4`、`CH08 §8.4`、`CH13 §13.2`、`APP03` 与 15 幅带浅底板/图号 SVG）
- **`G08`**：**`PASS`**（全部 5 项前置编辑门 `F/N/R/L/M08` 通过，外审提出之工程耦合与合同缺口及全仓审校同步项已在 `S09-REV3` 闭合，根哈希重新冻结为 `a4ea5c5b...6c518`）
