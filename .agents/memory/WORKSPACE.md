# Workspace Background

## Purpose
多本 VitePress 电子书共用的仓库（根 `package.json` name=bookshelf）。
每本书占 `books/<slug>/`：原始 PDF + `docs/`（VitePress 站点）。

## Shared Context
- GitHub 仓库：https://github.com/AfeyGu/bookshelf（public，默认分支 main，初始提交 086a7ca）。
- GitHub Pages：https://afeygu.github.io/bookshelf/（根为书架入口页 `_site/index.html`，各书在 `/bookshelf/<slug>/`）。
- 已有书：`books/Build-a-large-language-models`（中文翻译已成稿）。
- 第二本书：`books/linear-algebra-done-right` —— OCR 路径：`book.json`（source_type=ocr，13 章）+ `docs/`（已中译，中文首页/config/sidebar/35 图）+ `docs-source/`（本机英文源快照，gitignore）+ `linear-algebra-done-right_合并版.md` + `images/`(953) + 2 个 zip；`translation-glossary.md` 为术语表（73 条）。`npm run build:all` 可通过。更深的 OCR 数学噪声（`.1; 0/`、`f0g` 等）未清（见 T-003）。
- MinerU API Key 已写入 `D:/GXD/工作区/Sisyphus/Sisyph/.sisyph/skills/pdf-ocr/.env`（sk-… 新 key，2026-12-30）；旧 key 与 vision/.env 的 JWT 都已失效。
- 技能：`.agents/skills/pdf-to-vitepress-book/`（工作流 SKILL.md + 配套脚本）。
- 根 `package.json` 的 scripts 由 `tools/bookshelf.mjs` 管理：`dev/build/preview <slug>`、`build:all` → `_site/<slug>/`（GITHUB_PAGES=true）+ 站根 `_site/index.html` 书架入口（列出各书链接，标题取自 book.json）。
- `.github/workflows/deploy-pages.yml` 为 GitHub Pages 部署（push 到 main 自动触发，也支持 `workflow_dispatch` 手动），内部跑 `npm run build:all` 后上传 `_site`。
- `.gitignore` 已含 `**/docs-source/`，约定为中间产物目录。

## General Constraints

- 凭据不入仓库。
- 部署动作必须由人确认后执行。

## Conventions
- 书籍目录名 = slug；VitePress base = `/bookshelf/<BookDir>/`（`GITHUB_PAGES=true` 时）。
- 书级配置：`books/<slug>/book.json`；中间产物：`books/<slug>/docs-source/`。
- 成品：`books/<slug>/docs/`（chapters/、appendices/、public/figures/…）。

## Out of Scope
