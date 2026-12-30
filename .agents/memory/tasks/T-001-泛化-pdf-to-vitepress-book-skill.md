# T-001: 泛化 pdf-to-vitepress-book skill

- Status: completed
- Created: 2026-12-30
- Updated: 2026-12-30

## Objective
把 `.agents/skills/pdf-to-vitepress-book/` 从「为 Build-a-large-language-models 单书写的」泛化为可复用于任意（文字层）PDF 的书级工作流：
配置外置（book.json）+ 自动探测（init_book.py）+ 输入脚本化（extract_pdf.py）+ 三个配套脚本参数化 + SKILL.md 改写；
并完成仓库级多书化（根 package.json、deploy workflow、sidebar 生成）。

## Background
用户 2026-12-30 指出配套脚本只为这一本书而写，未来书目会变多。研究后提出方案，用户回复「1 2 3 4 ok」批准。

## Scope and Constraints
- 不修改 `books/Build-a-large-language-models/docs`（DEC-004）。
- 回归验证输出到临时目录，与现有 docs 做统计对拍。
- 第二本验证书：`D:\GXD\工作区\其他\Linear Algebra Done Right_Axler, Sheldon_5820635_zhelper-search.pdf`（352 页，有书签，文字层但有编码缺陷）。
- 不采用「完全零配置全自动」方案（DEC-001）。

## Current Approach
1. 初始化 .agents/memory
2. 重写 skill 脚本（scripts/ 子目录）：common/book.json 读取、init_book.py、extract_pdf.py、build_source.py、extract_figures.py、proofread.py、gen_sidebar.py
3. 为 Build-a-large-language-models 建 book.json（回填原硬编码常量）
4. 回归对拍：book1 → 临时目录，对比现有 docs 统计指标
5. 泛化验证：book2 → 临时目录，确认无本书常量
6. 仓库级多书化：tools/bookshelf.mjs + 根 package.json + deploy-pages.yml
7. SKILL.md 改写
8. 汇报

## Decisions
- DEC-001、DEC-002、DEC-003、DEC-004（见 DECISIONS.md）

## Findings
- 原三个脚本的硬编码清单见方案说明与 SKILL 改写（已完成）。
- SKILL.md 未提及三个配套脚本；上游输入（book.md + structure.json）无 schema 定义。
- book2 文字层编码异常：`.a; b/` = `(a, b)`、`2` = `∈`、`�` = `−`，有控制字符 5113 个；init_book 报告已列出可疑页（12-15, 19-23, ...）。
- pymupdf 的 `TEXT_FONT_MONOSPACED` flags 在此 PDF 上对 CourierStd 为 False（不可靠），等宽检测需配置+多信号。
- book1 的 `doc.get_toc()` 有 109 条书签，一级条目正好是章（23/39/72/114/150/191/226/273）。
- book1 图注大小写启发式：正文「Figure 3.7 shows ...」与真图注同形，需 `captions.skip_lowercase_rest` 过滤（17 处）。
- book1 表注在表上方（Table 1.1），extract_figures 需「图在注下方」回退分支；裁剪 834×289 已目视核对。
- 回归对拍（book1，输出到临时目录）：12 个章节 md；140 张图片文件名与 docs 完全一致；140 图注/140 图片引用；
  代码块 208 个 / 3173 行（docs 404 块 / 2675 行——docs 为翻译阶段人工拆分 python+text，块数不可比）。
- proofread 对现有 docs：0 错误（旧规则）→ 修正为完整图注标签后 1 条：`表 1.1 详解` 图注无对应图片（docs 既有问题，未改 docs）。
- 两书 build:all 实测：`_site/<slug>/` 两本均生成，sidebar 链接全部可解析，book1 图片路径 `/bookshelf/Build-a-large-language-models/figures/...` 正确。
- `docs` 源文件 md5 前后一致（仅 dist 被重新构建，gitignore）。

## Open Questions
- 现有 docs 的 `> **表 1.1 详解**` 图注无对应图片：proofread 报 1 条，是否修 docs 由用户决定。
- 第二本书文字层编码缺陷：是否要 OCR 由用户决定。

## Progress
- 2026-12-30：完成研究与方案批准；初始化记忆。
- 2026-12-30：重写 skill 脚本到 scripts/（common/init_book/extract_pdf/build_source/extract_figures/proofread/gen_sidebar），
  旧 3 个根脚本删除；book1 book.json；SKILL.md 重写。
- 2026-12-30：仓库级多书化：tools/bookshelf.mjs、package.json、deploy-pages.yml。
- 2026-12-30：回归对拍 + book2 泛化冒烟 + 两书 build:all 验证；advisor 复核意见已处理。

## Next Actions
- 等用户验收；如需可修 docs 的 表 1.1 详解 图注问题。

## Related Topics
（暂无）

## Sources
- `.agents/skills/pdf-to-vitepress-book/SKILL.md` 与 `scripts/`
- `books/Build-a-large-language-models/docs/`（现有成品）
- `books/Build-a-large-language-models/book.json`
- `tools/bookshelf.mjs`、根 `package.json`、`.github/workflows/deploy-pages.yml`
