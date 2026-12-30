# T-002: Linear Algebra Done Right 接入（OCR → 书）

- Status: active
- Created: 2026-12-30
- Updated: 2026-12-30

## Objective
把第二本书 `Linear Algebra Done Right`（Axler）放进 `books/linear-algebra-done-right/`，先用 OCR 解决文字层编码缺陷，产出可用的 md 源，后续走 pdf-to-vitepress-book 流程。

## Background
原 PDF（`D:\GXD\工作区\其他\Linear Algebra Done Right_Axler, Sheldon_5820635_zhelper-search.pdf`，352 页）文字层有字体编码缺陷（`.a; b/` = `(a, b)`，`2` = `∈`，控制字符 5113 个），pymupdf/pymupdf4llm 提取的公式是乱码。
用户要求：用 pdf-split-ocr 技能做 OCR，OCR 返回的 zip 也当源保留在书本文件夹下。

## Scope and Constraints
- 书本目录：`books/linear-algebra-done-right/`
- 书本目录名 = PDF 文件名 stem（`linear-algebra-done-right.pdf`），这样 pdf-split-ocr 的输出目录规则输出到书本目录本身。
- ZIP 保留作为 OCR 源凭证。

## Current Approach
1. 建 `books/linear-algebra-done-right/`，复制并改名 PDF。
2. 用 pdf-split-ocr 技能 OCR（`--model vlm --language en`），中途 401 → 用户给新 key → 写入 pdf-ocr/.env → `--resume` → 完成。
3. 下一步：用 OCR 的 `_合并版.md` 作为这本书的源，建立 book.json / 切章 / docs。

## Findings
- pdf-ocr/.env 原 key（sk-D…）401；vision/.env 的 MINERU_API_KEY 是 2026-09-06 过期的 JWT。
- 用户 2026-12-30 提供新 key（sk-9ucK…，51 字符）→ 写入 `pdf-ocr/.env` → 鉴权通过；OCR 用时约 2 分 45 秒。
- OCR 产物（books/linear-algebra-done-right/）：
  - `linear-algebra-done-right_合并版.md` 738,186 字节 / 12,517 行
  - `images/` 953 张
  - `linear-algebra-done-right_1-176.zip` 4,910,066 字节；`linear-algebra-done-right_177-352.zip` 6,113,759 字节
  - progress.json status=done；ocr.log 无凭据泄漏
- OCR md 无 `<!-- Page N -->` 标记、无 structure.json（字体/字号/坐标），与 extract_pdf→build_source 的输入格式不同；
  MinerU 的 md 公式是 LaTeX（`$...$`），但仍残留 OCR 噪声（如 `˛`、<sup>、标题带页码等）。

## Open Questions
- 用 OCR md 接入：是否新建 `docs-source/`，按 book.json chapters 切章？（待用户定下一步）

## Progress
- 2026-12-30：拷贝 PDF；OCR 完成（含 2 个 zip 保留在书目录）。
- 2026-12-30：建 `book.json`（bookmarks 切章，title 改 "Chapter N …"，`source_type: ocr`）；
  新增 skill 脚本 `split_ocr_md.py`（OCR 路径）；切章到 `docs-source/`（13 个 md）；
  复制到 `docs/`，35 张被引用图片 → `docs/public/images/`；
  建 `docs/index.md`、`docs/.vitepress/config.mts`、`sidebar.generated.mts`（gen_sidebar）。
- 2026-12-30：`npm run build -- linear-algebra-done-right`（55.8s）与 `npm run build:all`（2 本书，60.7s）均成功；
  `_site/linear-algebra-done-right/` 生成，资源/图片前缀 `/bookshelf/linear-algebra-done-right/` 正确；`proofread.py` 0 问题。
- SKILL.md 增加「OCR 路径」小节 + split_ocr_md.py 一行。

## Next Actions
- 等用户确认是否继续：OCR 噪声校对（标题层级 / 残留符号）、翻译（Book1 有中文翻译，这本尚未）。

## Related Topics
（暂无）

## Sources
- pdf-split-ocr 技能：`D:/GXD/工作区/Sisyphus/Sisyph/.sisyph/skills/pdf-ocr/`
- `books/linear-algebra-done-right/`（book.json / docs-source / docs / 合并版 md / images / 2 zip）
- `.agents/skills/pdf-to-vitepress-book/scripts/split_ocr_md.py`
