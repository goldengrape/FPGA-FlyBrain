# Actual EPUB QA (`EPUB_QA.md`, T14 / S11)

## S09-REV4 构建复核

本版根哈希为 `59c4f8868c7ecd455ca8767202b791925d10bf7afa557da209c5935193f20cc7`。审稿 EPUB 为 `542,231` 字节，SHA-256 为 `30f9bfbf1cdd683520b3bc21f1aa6ef969624131b60b3267887097f0fcc964c8`。[`build_epub.py`](../00_admin/scripts/build_epub.py) 已固定 ZIP 条目时间戳为 `2026-11-29 17:30:00` 与标准 POSIX 文件权限，实测连续两次重建产出完全一致的 SHA-256；已嵌入 `1024 × 1536` 渐进式 JPEG 复眼版封面（[`fpga-flybrain-zh-CN-cover-v3.jpg`](fpga-flybrain-zh-CN-cover-v3.jpg)，`392,452` 字节，SHA-256 `fbfa82879f962e5788e8238672631aaebdd1d7755472bd6bcc1f8e0e2f8903c3`），`OEBPS/content.opf` 已同步 `<dc:date>2026-11-29</dc:date>` 与 `<meta property="dcterms:modified">2026-11-29T17:30:00Z</meta>`。内部核验通过 24 个 XML 文件、89 条导航链接、80 条 NCX 链接、15 幅 SVG 及零禁用词/零讲授腔/零公式漏转自检。完整 `epubcheck` 与阅读器视觉校样仍待完成。以下为 S09-REV3 的历史记录。

- **正文版本 / 文件路径 / 根哈希**：`fpga-flybrain-zh-CN` (`S09-REV3`) / `book/05_manuscript/`（18 份有序 Markdown，含新增 `APP03_REFERENCES_AND_REPRO.md`，清单见 [`EDITION_CONTENT_MANIFEST.md`](../00_admin/EDITION_CONTENT_MANIFEST.md)） / `a4ea5c5b4edff156fff914d0ba1c28f48d96089168fccbd71daa99a6f8a6c518`
- **环境检测结果（2026-11-26 实测工具链）**：
  - `pandoc`：`NOT_FOUND`
  - `epubcheck`：`NOT_FOUND`
  - `ebook-convert` / `calibre`：`NOT_FOUND`
  - `.venv/bin/python3`（含 `mistune 3.3.4`、`pygments 2.21.0`、`pillow 12.3.0`、`zipfile`、`xml.etree.ElementTree`）：`AVAILABLE`
- **实际生成工具 / 命令 / 输出**：
  - 构建脚本：[`book/00_admin/scripts/build_epub.py`](file:///run/media/goldengrape/mobile_disk/code/FPGA-FlyBrain/book/00_admin/scripts/build_epub.py)（含 `white-space: pre; overflow-x: auto` 代码区排版与全 15 幅内嵌 SVG 显式浅底板及 `@media (prefers-color-scheme: dark)` 样式）
  - 执行命令：`.venv/bin/python3 book/00_admin/scripts/build_epub.py`
  - 输出成品：[`book/07_publish/fpga-flybrain-zh-CN.epub`](file:///run/media/goldengrape/mobile_disk/code/FPGA-FlyBrain/book/07_publish/fpga-flybrain-zh-CN.epub)
  - 实测大小：`246,450` 字节（`240.7 KiB`）
  - 实测 SHA-256：`e9ba22dee681ed0651581a4ee59233dc517979f94c55febe07e4f8154016f523`
- **EPUB 内部结构 / 目录 / 链接 / SVG / 禁用词自检（Python XML 与归档复检实测结果）**：
  - `mimetype` 首条目、`ZIP_STORED` 无压缩与负载 `application/epub+zip`：已验证通过；
  - OPF/NCX/NAV/XHTML 共 `24` 份 XML 文档严格解析（`xml.etree.ElementTree.fromstring`）：`0` 解析错误；
  - `nav.xhtml` 共 `86` 处链接、`toc.ncx` 共 `77` 处导航节点与全部 `#sec-N`/`#part-banner` 锚点连通：已验证通过；
  - 全书 `15` 幅内嵌 `<svg>` 图表及对应 `14` 章 `content.opf` `properties="svg"` 标记（`CH13` 含 2 幅 SVG）：已验证通过；
  - 审稿版纯矢量+网格工程封面图 `OEBPS/images/cover.png`（基于系统 `Noto Sans CJK SC` 与 `Noto Serif CJK SC` 生成）已嵌入并标记 `cover-image`；
  - 全部 LaTeX 公式（含 `\ll` / `\gg` / `\in` / `\cdot` 与 `CH05` 行内 `$timescale` / `$fatal` / `$dumpfile` 代码保护）及 CJK 强调标记无泄漏（`latex_leaks = 0`, `md_leaks = 0`, `ch05_tasks_present = true`）。
- **EPUB 最终禁用词（字符「值」+「得」）XHTML 全量复核**：已从 `.epub` 归档解包全部 `.xhtml` 与 `.ncx` 可阅读文字（含标题、图注、`aria-label` 与 `alt`）逐字检索：`banned_hits = 0`、`lecture_hits = 0`。
- **EPUB 专用规范校验工具（如 `epubcheck`）**：**`NOT_RUN`**（当前容器未安装 `epubcheck`；内部 ZIP/XML/链接检查**不能**替代 `epubcheck` 标准校验）。
- **软件预览工具 / 环境**：**`NOT_RUN` / `OWNER_PREVIEW_REQUIRED`**（可供出版者在 Calibre、Apple Books、Thorium 或微信读书/KOReader 直接打开审稿）。
- **真机测试**：**`NOT_RUN`**
- **构建日期**：`2026-11-26`
- **`G11`**：**`REWORK`**（按方法论规则：已产出供审稿的真实 `.epub` 成品与哈希并通过内部 XML/链接/XHTML 文字自检，但因缺失 `epubcheck` 与未执行视觉软件/阅读器预览，`G11` 保持 `REWORK` 而非 `PASS`，整体交付等级仍为 `RESEARCH_DRAFT`）

---

## 供出版者在完备环境复现与验收的标准命令（未在本机执行）

当出版者在装有 `pandoc`（建议 ≥ 3.x）与 `epubcheck` 的本地机器上就绪后，可在仓库根目录执行以下流程，再对解包后的所有 XHTML（含导航、图注、目录与标题）复扫禁用词与可读性：

```bash
# 1. 验证输入稿件根哈希未发生意外偏离
python3 book/00_admin/scripts/edition_manifest.py \
  /run/media/goldengrape/mobile_disk/code/FPGA-FlyBrain/book \
  05_manuscript/00_PROLOGUE.md \
  05_manuscript/CH01.md 05_manuscript/CH02.md 05_manuscript/CH03.md \
  05_manuscript/CH04.md 05_manuscript/CH05.md 05_manuscript/CH06.md \
  05_manuscript/CH07.md 05_manuscript/CH08.md 05_manuscript/CH09.md \
  05_manuscript/CH10.md 05_manuscript/CH11.md 05_manuscript/CH12.md \
  05_manuscript/CH13.md 05_manuscript/14_EPILOGUE.md \
  05_manuscript/APP01_KV260_LAB_GUIDE.md \
  05_manuscript/APP02_GLOSSARY_AND_REPO_MAP.md \
  05_manuscript/APP03_REFERENCES_AND_REPRO.md

# 2. 检查工具版本
pandoc --version
epubcheck --version

# 3. 编译 EPUB3（注意：若面向 KDP 繁体中文 Beta，须先按 L08 转换语言并导出横排 .docx）
pandoc --from markdown+tex_math_dollars --to epub3 --standalone --toc --toc-depth=2 \
  --metadata title="从膜电位到果蝇脑芯片" \
  --metadata subtitle="跨学科脉冲神经网络与 FPGA 硬件实现工程指南" \
  --metadata lang="zh-CN" \
  --mathml \
  -o book/07_publish/fpga-flybrain-zh-CN.epub \
  book/05_manuscript/00_PROLOGUE.md \
  book/05_manuscript/CH01.md book/05_manuscript/CH02.md book/05_manuscript/CH03.md \
  book/05_manuscript/CH04.md book/05_manuscript/CH05.md book/05_manuscript/CH06.md \
  book/05_manuscript/CH07.md book/05_manuscript/CH08.md book/05_manuscript/CH09.md \
  book/05_manuscript/CH10.md book/05_manuscript/CH11.md book/05_manuscript/CH12.md \
  book/05_manuscript/CH13.md book/05_manuscript/14_EPILOGUE.md \
  book/05_manuscript/APP01_KV260_LAB_GUIDE.md \
  book/05_manuscript/APP02_GLOSSARY_AND_REPO_MAP.md \
  book/05_manuscript/APP03_REFERENCES_AND_REPRO.md

# 4. 运行规范校验器与解包文字巡检
epubcheck book/07_publish/fpga-flybrain-zh-CN.epub
sha256sum book/07_publish/fpga-flybrain-zh-CN.epub
```

- **特别排版提示**：由于正文中含 15 幅 `<svg>` 图表及行内/块级数学公式，实际编译后须在软件阅读器（如 Calibre E-book Viewer、Apple Books 或 Thorium Reader）逐页抽检 SVG 缩放边界、夜间模式与 MathML 公式断行，完成人工确认后再考虑签署 `G11=PASS`。
