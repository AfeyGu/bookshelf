# Memory Index

Last updated: 2026-12-30

## Workspace
bookshelf —— 多本 VitePress 电子书共用的仓库；每本书位于 `books/<slug>/`（PDF + docs/）。

## Active Tasks
（暂无）

## Other Tasks
| ID | 名称 | 状态 | 文件 |
|---|---|---|---|
| T-001 | 泛化 pdf-to-vitepress-book skill | completed | tasks/T-001-泛化-pdf-to-vitepress-book-skill.md |
| T-002 | Linear Algebra Done Right 接入（OCR → 书） | completed | tasks/T-002-线性代数-ocr接入.md |
| T-003 | Linear Algebra Done Right 翻译与校对 | completed | tasks/T-003-线性代数翻译与校对.md |

## Topics
（暂无）

## Workflows
（暂无；相关技能位于 `.agents/skills/pdf-to-vitepress-book/SKILL.md`）

## Important Decisions
- DEC-001：skill 泛化路线——每本书 `book.json` + `init_book.py` 自动探测草稿
- DEC-002：新增 `extract_pdf.py`（pymupdf）产出 `book.md` + `structure.json`
- DEC-003：仓库级多书化本轮一起做
- DEC-004：`books/Build-a-large-language-models/docs` 保持不动

## Recently Updated
- 2026-12-30：初始化记忆；建立 T-001 与 DEC-001~004。
- 2026-12-30：T-001 完成（skill 泛化 + 多书化 + 验证），状态 completed。
- 2026-12-30：新 key 写入 pdf-ocr/.env；第二本书 OCR 完成（T-002 active）。
- 2026-12-30：linear-algebra-done-right 建 book.json / docs-source / docs，两书 build:all 通过（T-002）。
- 2026-12-30：build-all 生成 `_site/index.html` 书架入口页（解决 Pages 根路径 404）；本地构建验证通过，未 push/部署。
- 2026-12-30：T-002 完成（接入）；新建 T-003 启动翻译与校对。
- 2026-12-30：T-003 完成：第二本书中译 + 轻校对（proofread 0 问题、build 通过）；docs/config/sidebar/首页中文化并去掉 OCR 类内部注记。
- 2026-12-30：DEC-005：面向读者的内容不写内部流程注记；第一本书 index.md/config.mts 同步清理（「PDF 还原」「校对范围」「本地私有构建」等）。
- 2026-12-30：README/AGENTS 同步（第二本中译状态、translation-glossary、DEC-005 约定）。

## Archive
（暂无）
