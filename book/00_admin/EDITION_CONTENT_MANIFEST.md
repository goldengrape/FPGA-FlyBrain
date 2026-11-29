# Edition Content Manifest (`EDITION_CONTENT_MANIFEST.md`, T27 / RUNBOOK G2)

- **`EDITION_ID / EDITION_MODE / MANIFEST_SCHEMA_VERSION`**：`fpga-flybrain-zh-CN` / `SOURCE_ORIGINAL` / `edition-content-manifest/v1`
- **`PROJECT_ROOT`**：`/run/media/goldengrape/mobile_disk/code/FPGA-FlyBrain/book`
- **`INPUT_REVIEW_DATE`**：`2026-11-26`
- **`ACTUAL_FILES_READ`**：全部 18 份有序正文章节与附录 Markdown 文件（实际由 `book/00_admin/scripts/edition_manifest.py` 按原始字节读取并校验 UTF-8）。
- **`CONTENT_REVISION_ID`**：`S09-REV3`

| order | path（相对 `book/` 的 POSIX 路径） | bytes | file_sha256 |
|---:|---|---:|---|
| 1 | `05_manuscript/00_PROLOGUE.md` | 9260 | `a181f6323b4a15b0b31462167cbad855da6dabf3422c3e9b1041f4eba4c36f58` |
| 2 | `05_manuscript/CH01.md` | 17034 | `2bbe118b64ba16c0cd2c14753672630fceb81fc883e097db9f56dbfdb2b1bced` |
| 3 | `05_manuscript/CH02.md` | 21611 | `7a32b0f50500ac41a0fa6cd842c0143e851e14830a07944e87d0beea5b8f4759` |
| 4 | `05_manuscript/CH03.md` | 10992 | `4a0ef74f469a80cad79aaf3d0ee05f0c4d7a590a60e921e67856e23d17f356db` |
| 5 | `05_manuscript/CH04.md` | 16898 | `7e10764cae5d8f907082f6f5f339351b640ae4ef91cbf3cb00aebe5149a7b322` |
| 6 | `05_manuscript/CH05.md` | 17914 | `008f1b6fa92bdcf1c167771ccce58a36523fb84add59242dbe5b619f654daddf` |
| 7 | `05_manuscript/CH06.md` | 9612 | `64e94b855401b67099a3e1af9dbf9070223bf6d7429dadd6c274d1d2c505cae4` |
| 8 | `05_manuscript/CH07.md` | 12174 | `d37aeacd7a4fa2fa1e18fadb07f116ab7fceab5433277f02ed8bb20df7124e32` |
| 9 | `05_manuscript/CH08.md` | 18195 | `c15121f74ef6cfee84bdd62d8b3998eeac9bba3c0f83c3ec1e3c1a1f418de573` |
| 10 | `05_manuscript/CH09.md` | 14889 | `13fa046084776607d7437d49db04180c65eae79097ed7a5c3e49d95f0581a7ed` |
| 11 | `05_manuscript/CH10.md` | 14630 | `e98a0509bc108407911d2f345cbe452af57c5c1bd50119e9bf635fa48362094e` |
| 12 | `05_manuscript/CH11.md` | 14470 | `e0bc1150a54f4316a316bc61eb87925104d97f5b888990faab4314fcafb6ed7f` |
| 13 | `05_manuscript/CH12.md` | 11703 | `28885aed5c59a4c9348439084c24d0ad238d021da506904be52dd3a892ba3e91` |
| 14 | `05_manuscript/CH13.md` | 20860 | `6baf497cd8a5717f918d9b14b73f3749a1ad4c06f21351d6ca518f2ee2c6b7a6` |
| 15 | `05_manuscript/14_EPILOGUE.md` | 3409 | `615add712f9ca923a1c526d0291ab8ce4ac1d666dbbe7a77e37acec6cc812a23` |
| 16 | `05_manuscript/APP01_KV260_LAB_GUIDE.md` | 9972 | `5b4f5733380900afd36b11b5c23875e8c0fa715f7a09cd6aed8de4ece3749f72` |
| 17 | `05_manuscript/APP02_GLOSSARY_AND_REPO_MAP.md` | 9858 | `92277a2647c921ad7bbdf022a53fdf080cbbac0e8f82395069f5adc67eb71be4` |
| 18 | `05_manuscript/APP03_REFERENCES_AND_REPRO.md` | 5537 | `64d690fdc41ad919b49aa99db3673998070e6d05441b275c804741f52ee78cd4` |

- **`MANUSCRIPT_SHA256`（G2 规范根哈希）**：`a4ea5c5b4edff156fff914d0ba1c28f48d96089168fccbd71daa99a6f8a6c518`
- **`SOURCE_MANUSCRIPT_HASH / TARGET_MANUSCRIPT_HASH`**：`a4ea5c5b4edff156fff914d0ba1c28f48d96089168fccbd71daa99a6f8a6c518` / `N/A`（未启动外语译本）
- **非正文资产及 G11 哈希**：正文内所有 15 张结构与数据图均以文本态 inline SVG 直接嵌入对应章节（全部含浅底板与 `图 X-Y：` 标号，无外部二进制图像或自定义字体包资产）；导出产物 `book/07_publish/fpga-flybrain-zh-CN.epub`（`246,450` bytes，SHA-256 `e9ba22dee681ed0651581a4ee59233dc517979f94c55febe07e4f8154016f523`）与 `book/07_publish/fpga-flybrain-zh-CN.md`（`249,526` bytes，SHA-256 `f5197b030221aeb3fdf9f0fa79e642cd9e3d38781707a72ef41449191408d3da`）。
- **上一根哈希 / DIFF 文件**：`79642576b134a7cf3c6f5df36354aa790f547355c544bb334684fd37c3f8a332`（`S09-REV2`，18 文件版本；本次 `S09-REV3` 为全仓综合审校同步版，对齐 `rtl/learning/fixed_lif_neuron.sv` 实仓零告警源码、OSS CAD Suite + Vivado 2026.1 BD 校验实况及 11 张 SVG 浅底板/标号）
- **`FORMAT_ONLY_DIFF`**：`NOT_APPLICABLE`（`S09-REV3` 为内容、代码与 SVG 图形同步修订版，已重算全部正文与打包清单哈希并重跑事实/口径核验）
- **`G09` 版本绑定**：`REVISED`（`S09-REV3` 重绑定，覆盖 `05_manuscript/` 全 18 文件及 `G10`/`G11` 导出清单）
