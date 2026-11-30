# 附录三｜参考文献、数据许可与可复现验证清单

本附录汇集全书引用的神经科学文献、工程规范、开源仓库出处与许可隔离表，并提供可供读者原地验算全书核心数值与摘要结论的可复现命令行。

## A3.1 参考文献与官方技术资料

1. **Gerstner, W., Kistler, W. M., Naud, R., & Paninski, L.** (2014+). *Neuronal Dynamics: From Single Neurons to Networks and Models of Cognition*, Chapter 1 Section 1.3 (Integrate-and-Fire Models). Cambridge University Press（EPFL 在线开放阅读版：https://neuronaldynamics.epfl.ch/online/Ch1.S3.html，检索与核验日期 `2026-11-25`）。
2. **Hodgkin, A. L., & Huxley, A. F.** (1952). A quantitative description of membrane current and its application to conduction and excitation in nerve. *The Journal of Physiology*, 117(4), 500–544（第 1 章生物物理级动作电位模型历史参照）。
3. **Schlegel, P., et al. & FlyWire Consortium** (2024-10-02). Whole-brain annotation and multi-connectome cell typing of *Drosophila*. *Nature*, DOI: `10.1038/s41586-024-07686-5`（https://www.nature.com/articles/s41586-024-07686-5，Open Access，核验日期 `2026-11-25`）。
4. **Berg, S., et al. & Janelia FlyEM / Cambridge / MRC LMB / Google Research** (2026-09-03). Sexual dimorphism in the complete *Drosophila* male central nervous system connectome. *Cell*, DOI: `10.1016/j.cell.2026.08.015`；公开版本门户：https://male-cns.janelia.org/release/（`v0.9` 发布日期 `2025-10-05`，`v1.0` 发布日期 `2026-06-08`；核验日期 `2026-11-25`）。
5. **Suh, N. P. / MIT Axiomatic Design Group**. *General Axiomatic Design Concepts*（MIT 公开教学页：https://web.mit.edu/axiom/www/introduction.shtml，检索日期 `2026-11-25`）。
6. **IEEE Std 1800-2012 / 1800-2017**. *IEEE Standard for SystemVerilog—Unified Hardware Design, Specification, and Verification Language*（第 4–5 章过程块与四态比较依据）。
7. **Arm Limited**. *AMBA AXI and ACE Protocol Specification*（第 11 章 `VALID / READY` 双向握手与 AXI4 非缓存一致 vs. ACE 一致性协议区分）。
8. **AMD / Xilinx Technical Documentation**：
   - *Kria KV260 Vision AI Starter Kit User Guide (UG1089)*（J12、J4、SW2、DS34 与载体卡接口定义）；
   - *Kria KV260 Vision AI Starter Kit Data Sheet (DS986)*（套件环境与外接电源规格）；
   - *Kria K26 System-on-Module Data Sheet (DS987)*（`xck26` 可编程逻辑 `117,120 LUT`、`234,240 FF`、`144` 个 `36 Kb BRAM`、`64` 个 `288 Kb URAM`、`1,248 DSP`）；
   - *AXI Central Direct Memory Access (AXI CDMA) LogiCORE IP Product Guide (PG034)*（`LAB-HW-10` Simple DMA 控制寄存器与最大突发配置）。
9. **Kawazome, I. (`ikwzm/u-dma-buf`)**. `u-dma-buf` Linux 内核连续 DMA 缓冲区驱动 `v5.5.0`（配套 `sync_mode` 与 `O_SYNC` 契约参考仓库 `docs/zh/KV260_UDMABUF_SETUP.md`）。
10. **FPGA-FlyBrain Contributors** (2026). *FPGA-FlyBrain* 开源教学与工程仓库：https://github.com/goldengrape/FPGA-FlyBrain（原始基线提交 `4dc3a4a9c3561b7112c32fd3d7654bfa9149fe26`，含 `LESSON_TEACHING_REVIEW.md` 历史 134 项记录及后续全量审校扩展的 `248+` 项 Python/RTL/文档自动化检验与 Vivado 2026.1 BD 验证脚本）。

## A3.2 知识产权与数据许可隔离表

| 资产对象 | 原始版权 / 发布方 | 适用许可证 | 本书使用范围 |
|---|---|---|---|
| **原项目源码、教学 Notebook、硬件脚本与书稿文本** | `FPGA-FlyBrain` contributors (`Copyright (c) 2026`) | **MIT License** | 允许在保留版权声明与 MIT 许可声明前提下使用、修改与重发行；商业出版具体权属由出版者核实 |
| **MaleCNS 连接组公开数据集** | HHMI Janelia FlyEM / 合作研究组 | **CC-BY** | 仅引用公开发布日期、版本、宏观统计尺度以及全脑基线差分中涉及的具体 `bodyId` 脉冲结果；仓库提供离线转换脚本但不随库分发原始 Feather 数据集，书中也未嵌入第三方原始配图 |
| **FlyWire 细胞类型注释论文摘要统计** | Schlegel et al. / *Nature* (2024) | **Open Access (CC-BY)** | 仅短引公开细胞类型计数，按作者—年份—DOI 规范署名 |
| **Gerstner 等人《Neuronal Dynamics》与 AMD/Arm 官方手册** | Cambridge University Press / AMD / Arm | 各自版权保留（商业/教学出版物） | 仅作标准科学模型、硬件电气边界与总线概念引证转述，未复制原文段落、配图或表格 |
| **全书 15 幅内嵌矢量插图（`<svg>`）** | 本书项目组 | 同书稿分发范围 | 100% 由程序化绘图生成，无外部商业图库版权依赖 |
| **整书封面图（`fpga-flybrain-zh-CN-cover-v3.jpg`）** | 本书项目组 | 同书稿分发范围 | 项目组专用视觉封面设计稿，无外部商业图库未授权依赖 |

## A3.3 可复现验证环境与关键数值一键复算清单

正文全部纯数值算例与摘要检验均可脱离实体开发板，在标准 Python 3 环境中按以下命令直接复现：

```bash
# 1. 克隆并同步仓库环境与自动化检查
git clone https://github.com/goldengrape/FPGA-FlyBrain.git
cd FPGA-FlyBrain
git rev-parse HEAD
uv sync && uv run pytest -q
./scripts/check_rtl_learning.sh && ./scripts/check_kv260_rtl_static.sh
uv run pytest tb/fullbrain -q
# 注：官方 MaleCNS v1.0 Feather 数据转换与 KV260 实板重放命令另见 fullbrain/README.md

# 2. 复现第 12 章 12.3 节 8 字节载荷 SHA-256 摘要
python3 -c "import hashlib; print(hashlib.sha256(bytes([19,20,1,0,3,2,7,11])).hexdigest())"
# 预期输出：768f20183a94ad3a490c15152f5efcc2394dce77ad84318776aaba0d7012d968

# 3. 复现第 2 / 4 章 Q8.8 纯整数移位 LIF 参考与第 8.4 节惰性舍入差异
uv run python book/00_admin/scripts/gen_review_assets.py

# 4. 校验本书分章源文稿根哈希与零禁用词审核
uv run python book/00_admin/scripts/audit_manuscript.py book/05_manuscript/*.md
```
