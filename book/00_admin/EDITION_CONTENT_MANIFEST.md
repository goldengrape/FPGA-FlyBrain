# Edition Content Manifest (`EDITION_CONTENT_MANIFEST.md`, T27 / RUNBOOK G2)

- **`EDITION_ID / EDITION_MODE / MANIFEST_SCHEMA_VERSION`**：`fpga-flybrain-zh-CN` / `SOURCE_ORIGINAL` / `edition-content-manifest/v1`
- **`PROJECT_ROOT`**：`book/`
- **`INPUT_REVIEW_DATE`**：`2026-11-29`
- **`ACTUAL_FILES_READ`**：全部 18 份有序正文章节与附录 Markdown 文件（实际由 `book/00_admin/scripts/edition_manifest.py` 按原始字节读取并校验 UTF-8）。
- **`CONTENT_REVISION_ID`**：`S09-REV4`

| order | path（相对 `book/` 的 POSIX 路径） | bytes | file_sha256 |
|---:|---|---:|---|
| 1 | `05_manuscript/00_PROLOGUE.md` | 9374 | `6e5f8a5b33dd4fe55d9637a7d819d7beed98cc78af1a5a06a241681d13009595` |
| 2 | `05_manuscript/CH01.md` | 17034 | `2bbe118b64ba16c0cd2c14753672630fceb81fc883e097db9f56dbfdb2b1bced` |
| 3 | `05_manuscript/CH02.md` | 21611 | `7a32b0f50500ac41a0fa6cd842c0143e851e14830a07944e87d0beea5b8f4759` |
| 4 | `05_manuscript/CH03.md` | 10992 | `4a0ef74f469a80cad79aaf3d0ee05f0c4d7a590a60e921e67856e23d17f356db` |
| 5 | `05_manuscript/CH04.md` | 16898 | `7e10764cae5d8f907082f6f5f339351b640ae4ef91cbf3cb00aebe5149a7b322` |
| 6 | `05_manuscript/CH05.md` | 17914 | `008f1b6fa92bdcf1c167771ccce58a36523fb84add59242dbe5b619f654daddf` |
| 7 | `05_manuscript/CH06.md` | 9612 | `64e94b855401b67099a3e1af9dbf9070223bf6d7429dadd6c274d1d2c505cae4` |
| 8 | `05_manuscript/CH07.md` | 12174 | `d37aeacd7a4fa2fa1e18fadb07f116ab7fceab5433277f02ed8bb20df7124e32` |
| 9 | `05_manuscript/CH08.md` | 18195 | `c15121f74ef6cfee84bdd62d8b3998eeac9bba3c0f83c3ec1e3c1a1f418de573` |
| 10 | `05_manuscript/CH09.md` | 14974 | `888846a584658d58eff4ac4b778428f8e8e4d09f1cb83292e5e324096a3bb180` |
| 11 | `05_manuscript/CH10.md` | 14630 | `e98a0509bc108407911d2f345cbe452af57c5c1bd50119e9bf635fa48362094e` |
| 12 | `05_manuscript/CH11.md` | 15931 | `0ee68a68df1d1d9f3a72da6166fdf8c0886f4c50b48cb46d360a35bfb2e6c5b0` |
| 13 | `05_manuscript/CH12.md` | 13142 | `4eb2e3855dc9b7e3d8d0d5b7963acf03e551b49323eb7ac1e6b86c19985d380b` |
| 14 | `05_manuscript/CH13.md` | 22940 | `73c3b8ae6cfdbbf060a90ebaa098a2fba8e40af24e0545d90b31e7a2a3ecb0be` |
| 15 | `05_manuscript/14_EPILOGUE.md` | 3507 | `e1a857b5f5a106b2ca1d741606bc7713b6e3f7847231008a15fc98becebfd3a4` |
| 16 | `05_manuscript/APP01_KV260_LAB_GUIDE.md` | 14075 | `703013c5b3726ad5c79649427e755e5f615d40d2869ab02b7f65a45c8d3ffa19` |
| 17 | `05_manuscript/APP02_GLOSSARY_AND_REPO_MAP.md` | 10132 | `f069a484878088ca089a811cc99f8a0376bed2e6be11658c84d419cfea3a183e` |
| 18 | `05_manuscript/APP03_REFERENCES_AND_REPRO.md` | 5978 | `603837a2d78576ff13ce4358bca8243a9ecbddcc80de5df623e862c79f241f69` |

- **`MANUSCRIPT_SHA256`（G2 规范根哈希）**：`59c4f8868c7ecd455ca8767202b791925d10bf7afa557da209c5935193f20cc7`
- **`SOURCE_MANUSCRIPT_HASH / TARGET_MANUSCRIPT_HASH`**：`59c4f8868c7ecd455ca8767202b791925d10bf7afa557da209c5935193f20cc7` / `N/A`
- **EPUB**：`542,231` 字节，SHA-256 `30f9bfbf1cdd683520b3bc21f1aa6ef969624131b60b3267887097f0fcc964c8`（固定 ZIP 条目时间戳，可重复构建；嵌入 JPEG 复眼封面 `fpga-flybrain-zh-CN-cover-v3.jpg`，`392,452` 字节）
- **合并 Markdown**：`259,895` 字节，SHA-256 `fbc8a59ee1dcd87494830ece73cad4dfd395287382274385145bceb4bb64d5a6`
- **上一导出根哈希**：`b5e91b0930ef3c546bfc43aa11776007cd718b62ce93850256cacaa8caa97472`
- **本次修订**：更新序章、尾声、第 12、13 章和附录一至三的真实 MaleCNS 实板证据与审稿润色（收紧第 13 章归因边界与附录一 `SIGBUS` 约束区分），优化复眼封面为 JPEG 并固定 EPUB ZIP 条目时间戳实现字节级可重复构建；18 份正文与附录已重算清单并重建两种审稿产物。
