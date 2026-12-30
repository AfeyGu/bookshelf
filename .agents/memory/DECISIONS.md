# Workspace Decisions

## DEC-001: skill 泛化路线——book.json + init_book.py 自动探测草稿

- Date: 2026-12-30
- Status: accepted
- Scope: workspace

### Decision
把 `pdf-to-vitepress-book` 的配套脚本从「写死 Build-a-large-language-models」改为读每本书的 `book.json` 配置；
新增 `init_book.py` 从 PDF 自动探测生成 book.json 草稿与体检报告（章节、字体、页眉页脚、图注格式、页面几何）。

### Rationale
原脚本把 CHAPTERS、字体名、字号阈值、出版社页眉、图注正则、页面几何全部写死；
换书需要改代码。配置化后脚本与书解耦，Step 0 体检产出配置。

### Conditions and Constraints
- 配置草稿由脚本探测，人/Agent 在 Step 0 复核锁定。
- 不采用「完全零配置全自动」方案（准确率不足，例外无处存放）。

### Source
用户 2026-12-30 回复「1 2 3 4 ok」。

## DEC-002: 新增 extract_pdf.py 产出 book.md + structure.json

- Date: 2026-12-30
- Status: accepted
- Scope: workspace

### Decision
用 pymupdf 从 PDF 直接产出 `docs-source/book.md`（`<!-- Page N -->` 分段）与 `docs-source/structure.json`
（sections/blocks/runs 含 font/size/box/text），补齐原来由外部 PDF 阅读工具提供、未定义 schema 的输入环节。

### Rationale
原 SKILL 未定义输入从何而来，流程不可复现；本机已有 pymupdf 2.0 与 pymupdf4llm。

### Source
用户 2026-12-30 回复「1 2 3 4 ok」。

## DEC-003: 仓库级多书化本轮一起做

- Date: 2026-12-30
- Status: accepted
- Scope: workspace

### Decision
根 package.json 的 scripts 改为遍历 `books/*/docs` 的工具脚本；deploy-pages.yml 改为复用同一构建脚本；
sidebar 可从 book.json 生成。

### Rationale
原根 package.json 硬编码第一本书，`build:all` 只构建一本；deploy workflow 的 cp 硬编码一本书。

### Source
用户 2026-12-30 回复「1 2 3 4 ok」。

## DEC-004: 现有 Build-a-large-language-models/docs 保持不动

- Date: 2026-12-30
- Status: accepted
- Scope: workspace

### Decision
本次只改 skill 与工作区构建链，不修改 `books/Build-a-large-language-models/docs` 下任何文件。
回归验证的输出写到临时目录，与现有 docs 做统计对拍。

### Source
用户 2026-12-30 回复「1 2 3 4 ok」。

## DEC-005: 面向读者的站点内容不出现内部流程注记

- Date: 2026-12-30
- Status: accepted
- Scope: workspace

### Decision
最终交付的 docs 站点内容（首页、config 文案、页脚等）不写流水线/制作过程注记（如「OCR 还原」「PDF 还原」「MinerU」「校对范围」「本地私有构建」「本地学习版」等）；读者可见内容只写书本身的信息与版权说明。

### Rationale
用户 2026-12-30：「不要有 OCR 还原 这种不应该出现在给用户看的内容里面，这是你自己的注记或注释」；随后同意同样清理第一本书。

### Conditions and Constraints
- 仅指面向读者的产物（`docs/`）；`book.json`、`docs-source/`、记忆等开发侧文件照旧。
- 版权/授权说明保留，改为面向读者的常规表述（版权归原作者与出版方所有、仅供个人学习）。

### Source
用户 2026-12-30 两轮指示；已应用于 `books/linear-algebra-done-right/docs/`（T-003）与 `books/Build-a-large-language-models/docs/` 的 `index.md` / `config.mts`。

### History
DEC-004 中「Build-a-large-language-models/docs 保持不动」只适用 T-001 那轮；本轮按用户要求修改了该书 docs 的首页与 config 文案。
