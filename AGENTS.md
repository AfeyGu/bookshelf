# AGENTS.md

多书 VitePress 电子书仓库：每本书占 `books/<slug>/`（`<slug>` 即目录名），根 `package.json` 的 scripts 全部转发给 `tools/bookshelf.mjs`。

- 书籍流水线（PDF → 分章 md → 校对 → 站点 → 构建）的完整方法在 `.agents/skills/pdf-to-vitepress-book/SKILL.md`，动手前先读完它。
- 工作区记忆在 `.agents/memory/`，从 `INDEX.md` 读起（已确认的决策、任务进度、凭据位置都在里面）。

## 常用命令

```bash
npm ci                     # 首次；node_modules 不入库
npm run books              # 列出 books/ 下可构建的书
npm run dev -- <slug>      # 开发服务器（多本书时 slug 必填）
npm run build -- <slug>    # 单书构建 → books/<slug>/docs/.vitepress/dist
npm run preview -- <slug>
npm run build:all          # 全部书（内置 GITHUB_PAGES=true）→ _site/<slug>/
```

流水线脚本在 `.agents/skills/pdf-to-vitepress-book/scripts/`，一律 `python <脚本> --book books/<slug>/book.json`（`--book` 也接受书目录），各脚本参数见 SKILL.md 的「配套脚本速查」。

没有测试套件。可用的验证只有两条：`python .../proofread.py --book books/<slug>/book.json`（A/B/C 三层自动校对，零问题为通过）和 `npm run build -- <slug>`（零报错）。

## 架构要点

**配置 / 中间产物 / 成品三层**：`books/<slug>/book.json` 是唯一的书级配置（章节与起止页、字体字号、图注格式、页面几何、页眉页脚），有中译的书另有 `books/<slug>/translation-glossary.md` 术语表；`books/<slug>/docs-source/` 是中间产物（gitignore）；`books/<slug>/docs/` 是 VitePress 站点源码（入库成品）。脚本里不含任何书的常量——换书只改 book.json，不碰代码。

章节落地路径由 book.json 的 `kind` 决定：`front` → `docs/<slug>.md`，`chapter` → `docs/chapters/<slug>.md`，`appendix` → `docs/appendices/<slug>.md`；插图目录按 slug 前缀推出（`01-…` → `figures/ch01`，`a-…` → `figures/appa`），可用 `figure_dir` 覆盖。

**两条互斥的抽取路径**（一本书只用一条）：有可用文字层的走 `extract_pdf.py`（产 `docs-source/book.md` + `structure.json`）→ `build_source.py` → `extract_figures.py`；文字层损坏或扫描件（book.json 记 `"source_type": "ocr"`）走 `split_ocr_md.py` 切 OCR 的 `*_合并版.md`。OCR md 没有分页标记也没有 structure.json，不要再对它跑上面三件套。

**站点装配**：`gen_sidebar.py` 从 book.json 的 chapters 生成 `docs/.vitepress/sidebar.generated.mts`，config.mts 里 `import sidebar` 使用（`Build-a-large-language-models` 的 config.mts 仍是手写 sidebar，尚无 generated 文件，两套不要混）。公式用 `markdown-it-mathjax3`，且必须在 `vue.template.compilerOptions.isCustomElement` 中声明 `mjx-*`，否则 Vue 报未知组件。

**base 路径三处对齐**：config.mts 的 `base = process.env.GITHUB_PAGES === 'true' ? '/bookshelf/<slug>/' : '/'`（首段是 GitHub 仓库名，末段必须等于 `books/` 下的目录名）；`tools/bookshelf.mjs` 的 `build-all` 把各书 dist 复制到 `_site/<slug>/` 并生成书架入口 `_site/index.html`（列出全部书的链接，标题取自各书 book.json）；`.github/workflows/deploy-pages.yml` 上传 `_site`（push 到 main 自动部署，也可手动触发）。

## 约定与红线

- 凭据不入库（环境变量或 `.env.local`）。`.gitignore` 已忽略 `*.pdf`、`**/docs-source/`、`node_modules/`、`**/docs/.vitepress/dist/`、`_site/`。
- 面向读者的 `docs/` 内容不写制作过程注记（「OCR 还原」「PDF 还原」「校对范围」「本地私有构建」等，见 DEC-005）；这些只留在开发侧文件。
- 是否公开、何时部署由人决定，AI 不触发部署；AI 的校对报告不得表述为「人工审校」。
- 改脚本后的回归验证：用 `--source-dir` / `--docs-dir` 把输出指到临时目录跑完整条链，与现有 docs 对拍章节数、图片文件名集合、代码块数、图注/图片数。**不要覆盖现有 docs**。
- 新增一本书的骨架：`books/<slug>/book.json`（`init_book.py` 出草稿再人工锁定）→ 抽取链 → `docs/`（index.md、config.mts、sidebar）→ `npm run build -- <slug>`。
