# bookshelf

多本 VitePress 电子书共用的仓库：每本书一个目录，独立配置、独立构建，可一起部署到 GitHub Pages。

## 在线访问

书架入口：<https://afeygu.github.io/bookshelf/>

- 从零构建大语言模型：<https://afeygu.github.io/bookshelf/Build-a-large-language-models/>
- Linear Algebra Done Right：<https://afeygu.github.io/bookshelf/linear-algebra-done-right/>

## 收录的书

| 目录 | 书名 | 来源 | 语言 |
|---|---|---|---|
| `books/Build-a-large-language-models` | 从零构建大语言模型（*Build a Large Language Model (From Scratch)*，Sebastian Raschka / Manning） | PDF 版面还原 + 逐章翻译 | 中文 |
| `books/linear-algebra-done-right` | *Linear Algebra Done Right*（第三版，Sheldon Axler / Springer） | OCR 还原 + 逐章翻译 | 中文 |

> 两本书均为个人学习用途的还原/翻译，**版权归原作者与出版方所有**。仓库不含原始 PDF，也不代表获得公开传播授权。

## 快速开始

需要 Node.js 20+；只做阅读和构建不需要 Python。

```bash
npm ci                     # 安装依赖（vitepress + markdown-it-mathjax3）

npm run books              # 列出 books/ 下可构建的书
npm run dev -- <slug>      # 本地开发服务器，例如 npm run dev -- linear-algebra-done-right
npm run build -- <slug>    # 单书构建 → books/<slug>/docs/.vitepress/dist
npm run preview -- <slug>  # 预览构建产物
npm run build:all          # 全部书一起构建（GITHUB_PAGES=true）→ _site/<slug>/ + _site/index.html 书架入口
```

只有一本书时 `<slug>` 可以省略。

## 目录结构

```text
bookshelf/
├── package.json              # scripts 转发给 tools/bookshelf.mjs
├── tools/bookshelf.mjs       # list / dev / build / preview / build-all
├── .github/workflows/        # deploy-pages.yml：构建全部书并发布到 GitHub Pages
├── .agents/
│   ├── skills/pdf-to-vitepress-book/   # PDF → 电子书的完整流水线与脚本
│   └── memory/                         # 工作区记忆（决策、任务进度）
└── books/
    └── <slug>/               # 目录名 = slug = VitePress base 末段
        ├── book.json         # 书级配置：章节与起止页、字体、图注格式、页面几何
        ├── translation-glossary.md  # 中译术语表（有中译的书）
        ├── docs-source/      # 中间产物（不入库）
        └── docs/             # VitePress 站点源码
            ├── index.md / chapters/ / appendices/
            ├── public/       # 图片等静态资源
            └── .vitepress/config.mts
```

## 新增一本书

流程与配套脚本写在 `.agents/skills/pdf-to-vitepress-book/SKILL.md`：把 PDF 放进 `books/<slug>/` → `init_book.py` 探测并生成 `book.json` 草稿 → 抽取（有文字层用 `extract_pdf.py` / `build_source.py` / `extract_figures.py`，扫描件走 OCR + `split_ocr_md.py`）→ `gen_sidebar.py` → `npm run build -- <slug>`。需要中译时按 SKILL.md 的 Step 2 走（术语表放 `books/<slug>/translation-glossary.md`，再分批翻译与校对）。

各书 `config.mts` 的 `base` 在 `GITHUB_PAGES=true` 时为 `/bookshelf/<slug>/`，必须与 `books/` 下的目录名一致。
