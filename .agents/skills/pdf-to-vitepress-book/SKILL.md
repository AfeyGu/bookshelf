---
name: pdf-to-vitepress-book
description: 把技术书籍 PDF 拆章、结构化还原、翻译（可选）、校对并构建成 VitePress 在线电子书的完整工作流。适用于任意有文字层的 PDF（多书仓库 books/<slug>/）；书级配置在 book.json，配套脚本在 scripts/；每一步含执行动作、验收标准和避坑清单。
---

# PDF → VitePress 电子书工作流

## 0. 定位与红线

### 这条流水线做什么

```
PDF ──[Step 1 版面还原]──> 分章 Markdown + 图片
   ──[Step 2 翻译与校对]──> 目标语言 Markdown
   ──[Step 3 VitePress 装配]──> 静态站点源码
   ──[Step 4 构建与部署]──> 在线电子书
```

**书级配置驱动**：每本书一份 `books/<slug>/book.json`（Step 0 的产物），章节、字体、字号阈值、图注格式、页眉页脚、页面几何、代码语言全在里面；**脚本不含任何书的常量，换书不改代码**。

配套脚本在 `scripts/`（全部用 `--book <book.json 或书目录>` 指定书）：

| 脚本 | 用途 |
|---|---|
| `init_book.py` | 从 PDF 探测，生成 book.json 草稿 + 体检报告（Step 0） |
| `extract_pdf.py` | PDF → `docs-source/book.md` + `structure.json`（Step 1 输入） |
| `build_source.py` | 输入 → 分章源语言 Markdown 底稿（Step 1 清版面/代码/图注/插图） |
| `extract_figures.py` | 从 PDF 裁剪插图 + `figure_map.json`（Step 1） |
| `split_ocr_md.py` | OCR 整本 md → 按 book.json chapters 切章（OCR 路径，Step 1） |
| `proofread.py` | A/B/C 三层自动校对（Step 2） |
| `gen_sidebar.py` | 从 book.json 的 chapters 生成 VitePress sidebar（Step 3） |

### 工作区约定（多书仓库）

```
bookshelf/
├── package.json                 # 根 scripts：dev/build/preview/build:all（多书工具）
├── tools/bookshelf.mjs          # node tools/bookshelf.mjs <list|dev|build|preview|build-all> [slug]
├── .github/workflows/deploy-pages.yml
└── books/
    └── <slug>/                  # 目录名 = slug（= VitePress base 末段）
        ├── book.json            # 书级配置（Step 0）
        ├── <book>.pdf           # 原始 PDF（.gitignore 已忽略 *.pdf）
        ├── docs-source/         # 中间产物（.gitignore 已含 **/docs-source/）
        └── docs/                # VitePress 站点（成品）
            ├── index.md / preface.md / acknowledgements.md / about-*.md
            ├── chapters/01-....md
            ├── appendices/a-....md
            ├── public/figures/chNN/...png
            └── .vitepress/config.mts (+ sidebar.generated.mts)
```

- 章节相对路径由 `book.json` 的 `kind` 决定：`front` → `docs/<slug>.md`，`chapter` → `docs/chapters/<slug>.md`，`appendix` → `docs/appendices/<slug>.md`。
- 插图子目录默认由 slug 推出：`chapter` 的 `01-...` → `ch01`，`appendix` 的 `a-...` → `appa`（可用章节的 `figure_dir` 覆盖）。
- `GITHUB_PAGES=true` 时各书 `base` 应为 `/bookshelf/<目录名>/`。

### 不可逾越的红线

1. **凭据不入仓库**：API key、Token 一律走环境变量或 `.env.local`（并加入 `.gitignore`）。
2. **AI 承担校对，人工决定部署**：A/B/C 各层校对尽量由 AI 完成并输出校对报告；「是否公开上线、发布范围」属于人工判断，最终部署动作必须由人确认后执行。AI 的校对报告不要对外表述为「人工审校」。
3. **书级常量只进 book.json**：不要往脚本里写死章节/字体/页码/图注格式。
4. **中间产物进 `docs-source/`**：不要写进 `docs/`，也不要写进 skill 目录（多本书会互相覆盖）。

---

## Step 0：前置体检与决策

**动作**

1. 把 PDF 放进 `books/<slug>/`（目录名即 slug）。跑：
   ```bash
   python .agents/skills/pdf-to-vitepress-book/scripts/init_book.py \
       books/<slug>/<book>.pdf --slug <slug> \
       --out books/<slug>/book.json --report books/<slug>/docs-source/init-report.md
   ```
   得到 `book.json` 草稿 + 体检报告（stdout / --report）。
2. 对照报告复核并锁定 `book.json`：章节清单（slug/kind/start/end）、`fonts`、`captions`、`page`、`header_footer_patterns`、`code.languages`；书名 `title`、是否翻译、`target_lang` 由人定。
3. 从目录页抄出**权威章节清单**（章号、标题、起始页），与草稿核对一致后锁定，作为后续切分与验收基准。
4. 建立术语表（`docs/translation-glossary.md`）：术语中英对照 + 「保留英文」清单（专有名词、库名、API、类名、变量名）。
5. 明确决策：是否翻译、目标语言、是否公开、站点 base、是否保留原书公式编号与图号。

**注意**

- 不要一上来就全量转换。先跑 1 章试点，把 Step 1→3 全链路打通再铺开。
- 扫描件 / 双栏 / 大量矢量图的书，Step 1 成本会成倍上升，先评估再承诺。
- 体检报告若提示**文字层可疑**（U+FFFD、控制字符、乱码如 `.a; b/`、`2` 代替 `∈`）→ 先 OCR 或换源，本脚本链只处理有文字层的 PDF。
- 无书签的 PDF：`init_book.py` 会尝试解析目录页文本生成章节草稿（页码需核对）；仍失败时报告会明确提示，需人工整理 `chapters`。
- 书签层级不是 1 的书：用 `--toc-level N` 指定拿哪一级书签当章节。
- 草稿永远要人工确认：字体阈值、图注格式、页面几何都可能需要微调。

**验收门**：`book.json` 已锁定（章节清单已确认）；授权结论已记录；术语表 v1 已建立；试点章已选定。

---

## Step 1：PDF → 结构化分章 Markdown

**动作**

1. **抽输入**（pymupdf + pymupdf4llm）：
   ```bash
   python .../scripts/extract_pdf.py --book books/<slug>/book.json
   ```
   产出 `docs-source/book.md`（每页 `<!-- Page N -->` 分隔）与 `docs-source/structure.json`
   （sections/blocks/runs，含 font/size_points/box/text；下游的字体/字号/坐标判断都靠它）。
   调试可加 `--pages 23-38`。
2. **还原分章底稿**：
   ```bash
   python .../scripts/build_source.py --book books/<slug>/book.json
   ```
   读 `docs-source/book.md` + `structure.json`（+ 可选 `figure_map.json`），按 `book.json` 的 chapters
   输出 `docs-source/<与 docs 相同的相对路径>.md`。它会自动：
   - 清页眉页脚（`header_footer_patterns` + 纯数字/加粗页码行）与图内小字噪声（`fonts.noise_max_size`）；
   - 去掉 pymupdf4llm 的 `<!-- Start/End of picture text -->` 图内文字块（可跨页）；
   - 代码块从 `structure` 的等宽字体 runs 直接生成（保留缩进；`fonts.mono_size` 可指定字号，默认取该页等宽字号众数）；
   - 图注改写成 `> **Figure 1.1** ...`（`captions` 的标签 + `number_pattern`；正文里「Figure 3.7 shows ...」这类小写开头的句子不算图注）；
   - 按 `figure_map.json` 在对应图注前插入 `![Figure 1.1](/figures/ch01/figure-1-1.png)`。
3. **抽图**：
   ```bash
   python .../scripts/extract_figures.py --book books/<slug>/book.json
   ```
   输出 `docs/public/figures/<chNN>/figure-1-1.png` 与 `docs-source/figure_map.json`。
   图在注上方（常见）与图在注下方（表注常在表上方）都会尝试；版面边界用 `page` 的页面几何 + `fonts.body`/`body_min_size`。
   抽完后再跑一次 `build_source.py`，把图片链接插进 md。
4. **人工/AI 过一遍初稿**：pymupdf4llm 的标题级别可能不准（`##` / `####` 混用）、公式可能被转成 `<sup>`；对照原页修标题层级（章 `#`，节 `##`，小节 `###`，与 VitePress `outline: {level:[2,3]}` 对齐）、公式（行内 `$...$`，独立 `$$...$$`，`\tag{4.1}`）、表格（回看原页）。
5. **翻译**（见 Step 2）：译文写进 `docs/` 下**相同相对路径**（`chapters/`、`appendices/`、卷首）。

### OCR 路径（文字层有缺陷 / 扫描件）

`init_book.py` 报告「文字层可疑」（U+FFFD、控制字符、乱码）或扫描件时，`extract_pdf → build_source → extract_figures` 这条链不适用，改用 OCR（`pdf-split-ocr` 技能 / MinerU）：

1. 把 PDF 放进 `books/<slug>/<slug>.pdf`（文件名 stem 与书目录同名），跑：
   `python <skill_dir>/pdf-ocr/pdf_split_ocr.py <slug>.pdf --model vlm --language en`
   产物落在书目录：`<slug>_合并版.md`、`images/`、`<slug>_1-176.zip` 等 zip（保留为 OCR 原始凭证）。
2. 按 book.json 的 chapters 切章（按 `chapter.title` 找 md 里的 `#+ 标题` 行，自动去掉 "Chapter N " 前缀）：
   `python .../scripts/split_ocr_md.py --book books/<slug>/book.json --md books/<slug>/<slug>_合并版.md`
   输出 `docs-source/<章节>.md`，图片链接 `images/x` 改写成 `/images/x`（最后一章止于 Symbol Index/Index/Photo Credits 等后置内容）。
3. 把 `docs-source/` 的 md 复制到 `docs/` 同相对路径；把被引用的图片复制到 `docs/public/images/`；book.json 可记 `"source_type": "ocr"`。
4. 之后同 Step 3：config.mts（公式用 mathjax3）→ `gen_sidebar.py` → 构建。

OCR md **没有** `<!-- Page N -->` 标记、也没有 structure.json —— 不要再对它跑 `extract_pdf.py` / `build_source.py` / `extract_figures.py`。

**注意**

- 纯文本抽取对代码块、双栏、矢量图、脚注几乎必然丢信息；**「已提取出 573 KB 文本」不等于「已还原 299 页」**。
- pymupdf4llm 的 md 是「初稿」：标题、公式、脚注要人工/AI 核对。
- 图片顺序常与正文引用顺序不一致（如第 4 章图 4.2 出现在图 4.1 之前），按图号归档而不是按出现顺序。
- 表格里的合并单元格容易被拍平，含表格的页要回看原页。
- 图注识别用 `captions.skip_lowercase_rest`（默认 true）：图号后紧跟小写开头的句子（如「Figure 3.7 shows ...」）算正文引用，不算图注；某书图注一律小写时把它设为 false。

**验收门**

- 章节数 == `book.json` 的 chapters 数，每章起止页可追溯；
- 代码块数与原书基本一致，抽样 10% 逐行对照（缩进、变量名、括号）；
- 每处 `Figure/图 x.y` 引用都能找到对应图片文件（`figure_map.json` 全覆盖）；
- 公式抽样 10% 回对原页，编号无缺失；
- 无残留页眉页脚或 `<!-- ... -->` 占位注释。

---

## Step 2：翻译与分层校对（仅翻译书需要）

### 2.1 翻译

**动作**

1. **先定术语表**，再开翻；术语表作为 system prompt 的一部分注入，每章结束更新一次。
2. **按语义块切分**：以小节/段落为界，单块建议 1500–2500 字符，**禁止在公式、代码块、表格、图注中间断开**；每块带上前后文锚点（章节标题 + 上一小节末句）保证指代一致。
3. **保护不可译内容**：用占位符或严格指令锁定 LaTeX、代码、文件路径、URL、图号/方程号、「保留英文」清单；翻译后做**逐项 diff**，任何被改动的公式或代码直接判失败并重译该块。
4. **术语与风格**：首次出现术语附英文（如「反向传播（Backpropagation）」）；句子按中文语序重排，不保留英文长句骨架；图注中 `a)` `b)` 与正文的字母标注要对应。
5. **分批处理与断点续传**：记录每章状态（未翻/已翻/已校），避免长任务中途失败重来。

**注意**

- 盲切 2500 字符 + 一次性 LLM 翻译容易切坏公式、丢失编号、前后术语漂移，不要照抄。
- 大部头不可能一次进上下文；分批是硬约束，不是偷懒。
- API 调用走环境变量，设置限速与重试，避免限流和费用失控。

### 2.2 AI 主导的分层校对

把「校对」拆成四层：A/B/C 尽量全部由 AI 完成，D 留给人工决策。

| 层次 | 执行者 | 检查内容 | 覆盖 |
|---|---|---|---|
| A. 结构硬校验 | AI 自动化 | .md 标题层级、死链、图片文件存在、图号/方程号连续、代码块围栏闭合 | 100% |
| B. 内容硬校验 | AI 自动化 | LaTeX 与原文逐条 diff；代码块逐行 diff；数字/单位/超参数比对；代码块数量与源稿一致 | 100% |
| C. 语言与语义 | AI 尽量完成（人工按需抽检） | 术语语境取舍、专业语义、译名一致性、机翻腔、长句重排、可读性润色 | 全书逐段过一遍 |
| D. 授权与部署决策 | 人工 | 是否公开、发布范围 | 公开前必做 |

**自动检查脚本**（A/B 的机械部分 + C 的英文残留）：

```bash
python .agents/skills/pdf-to-vitepress-book/scripts/proofread.py --book books/<slug>/book.json
```

- A：代码围栏闭合、图片链接存在、`> **图 1.1**` 图注与 `![图 1.1]` 图片配对（用 `captions_target`，默认按 `target_lang`）；
- B：`$$` 平衡、`header_footer_patterns` / 占位注释残留、与 `docs-source/` 源稿的代码块数量差（< 2 容忍）；
- C：`target_lang == zh` 时，中文段落中混入的英文虚词（排除代码、行内代码、URL）。
- 术语一致性（术语表）与语义层（C）仍由 AI 逐章对照完成，输出校对报告（改动清单、存疑清单、术语表更新）。

**C 层执行方式**：逐章做「原文 ↔ 译文」语义对照与回译抽查，结合术语表修正语境译名；对含公式推导、代码、密集术语的段落做二次精读与润色；每章输出校对报告。AI 拿不准的条目集中列入「存疑清单」，不擅自臆断，供人工按需抽检与裁定。

**边界**：AI 负责把 A/B/C 做到尽可能完整，但最终是否公开由人决定；AI 的校对报告不要对外表述为「人工审校」。

**验收门**：`proofread.py` 零问题；C 全书已逐段校对并产出校对报告与存疑清单；D 由人工依据情况决定是否进入部署。

---

## Step 3：VitePress 站点装配

**目录结构**（每本书）

```
books/<slug>/
├── book.json
├── <book>.pdf
├── docs-source/                 # 中间产物（gitignore）
└── docs/
    ├── index.md                 # 首页
    ├── preface.md
    ├── acknowledgements.md
    ├── chapters/01-....md       # 正文
    ├── appendices/a-....md
    ├── public/
    │   ├── figures/ch01/...     # 图片
    │   ├── logo.svg
    │   └── favicon.ico
    └── .vitepress/
        ├── config.mts
        └── sidebar.generated.mts
```

**生成 sidebar**（从 book.json 的 chapters，不用手抄章节列表）：

```bash
python .agents/skills/pdf-to-vitepress-book/scripts/gen_sidebar.py --book books/<slug>/book.json
```

输出 `docs/.vitepress/sidebar.generated.mts`；在 `config.mts` 里 `import sidebar from './sidebar.generated.mts'`，`themeConfig: { sidebar, ... }`。
分组标题可用 `book.json` 的 `sidebar_groups` 覆盖（默认 zh：卷首/正文/附录）。

**config.mts 关键配置**

```ts
import { defineConfig } from 'vitepress'
import mathjax3 from 'markdown-it-mathjax3'
import sidebar from './sidebar.generated.mts'

export default defineConfig({
  title: '书名',
  lang: 'zh-CN',
  // 多书仓库：base 末段必须等于 books/ 下的目录名（部署脚本 _site/<slug>/ 与之一致）
  base: process.env.GITHUB_PAGES === 'true' ? '/bookshelf/<slug>/' : '/',
  markdown: { config: (md) => { md.use(mathjax3) } },
  vue: {
    template: { compilerOptions: { isCustomElement: (tag) => tag.startsWith('mjx-') } }
  },
  themeConfig: {
    sidebar,
    outline: { level: [2, 3], label: '本章目录' },
    docFooter: { prev: '上一章', next: '下一章' },
    search: { provider: 'local' },
    footer: { message: '许可协议与版权说明' }
  }
})
```

**注意**

- **必须加 `isCustomElement`**：MathJax 输出 `<mjx-container>` 等标签，不声明会让 Vue 编译器报未知组件警告。
- **公式引擎选择**：VitePress 默认内置 KaTeX；若原书公式带 `\tag{}` 或依赖 MathJax 宏，显式 `md.use(mathjax3)` 更稳，但二者不要混用导致样式冲突。
- **base 路径**：GitHub Pages 项目站点在 `/<repo-name>/` 下，不设 `base` 会导致 CSS/JS/图片 404；用环境变量区分本地与 CI；`base` 末段要与目录名、`_site/<slug>` 完全一致。
- **搜索**：`provider: 'local'` 在构建期生成索引，无需后端；中文全文搜索靠内置分词，长书要检查索引体积和查询结果。
- **暗色模式、响应式侧栏、上下章导航、标题锚点**均为默认主题能力，无需写自定义组件；除非确有定制排版需求，否则不要引入额外主题增加维护成本。
- 图片放 `docs/public/`，正文引用写 `/figures/...`（VitePress 把 `docs/public/` 原样映射到站点根）。

**验收门**：`npm run dev -- <slug>` 本地打开首页、任意章、含公式章、含代码章、含图章均正常；侧栏顺序与纸书目录一致。

---

## Step 4：构建、验证与部署

**动作**

1. 本地开发/构建/预览（从仓库根）：
   ```bash
   npm run dev -- <slug>      # 开发服务器
   npm run build -- <slug>    # 单书构建 → books/<slug>/docs/.vitepress/dist
   npm run preview -- <slug>  # 预览构建产物
   npm run build:all          # 全部书构建（GITHUB_PAGES=true）→ _site/<slug>/
   npm run books              # 列出 books/ 下的书
   ```
   （只有一本书时 `<slug>` 可省略。）
2. 本地预览：`npm run preview -- <slug>`，按上线时的 `base` 路径做一次实测（`build:all` 已经带 `GITHUB_PAGES=true`）。
3. 上线前逐项检查：
   - 所有站内链接、锚点、图片无 404；
   - 公式在亮色/暗色模式下均可读，无溢出；
   - 代码块在窄屏可横向滚动，缩进未塌；
   - 搜索能命中正文与标题；
   - 侧栏折叠、上一章/下一章、返回顶部正常；
   - 页脚版权与许可声明准确。
4. 部署（**仅在人工确认后执行**）：`.github/workflows/deploy-pages.yml` 为 `workflow_dispatch` 手动触发，
   内部 `npm run build:all` → `actions/upload-pages-artifact` 上传 `_site` → `actions/deploy-pages`。

**注意**

- 在 GitHub 仓库 Settings → Pages 中把 Source 设为 GitHub Actions。
- 提交前扫描仓库，确认没有 API key、Token、`.env`、临时提取产物被提交。
- `docs-source/`、`*.pdf`、`node_modules/`、`**/docs/.vitepress/dist/`、`_site/` 都在 `.gitignore` 里。

**验收门**：构建零报错；预览检查清单全通过；人工已就发布范围作出决定；若上线，随机抽 3 章实测。

---

## 配套脚本速查

所有脚本在 `.agents/skills/pdf-to-vitepress-book/scripts/`，从仓库根用相对路径调用：

| 脚本 | 命令 | 输入 | 输出 |
|---|---|---|---|
| `init_book.py` | `python .../init_book.py <pdf> --slug <slug> [--out book.json] [--report report.md] [--toc-level 1] [--force]` | PDF | book.json 草稿 + 体检报告 |
| `extract_pdf.py` | `python .../extract_pdf.py --book <book.json> [--source-dir DIR] [--pages 23-38]` | PDF + book.json | `docs-source/book.md`、`structure.json` |
| `build_source.py` | `python .../build_source.py --book <book.json> [--source-dir DIR] [--out-dir DIR]` | book.md + structure.json（+ figure_map.json） | `docs-source/<章节>.md` |
| `extract_figures.py` | `python .../extract_figures.py --book <book.json> [--docs-dir DIR] [--source-dir DIR] [--zoom 2.2]` | PDF + book.json | `docs/public/figures/**/*.png`、`docs-source/figure_map.json` |
| `split_ocr_md.py` | `python .../split_ocr_md.py --book <book.json> --md <OCR合并版.md> [--out-dir DIR]` | OCR 整本 md + book.json | `docs-source/<章节>.md`（图片链接改 `/images/...`） |
| `proofread.py` | `python .../proofread.py --book <book.json> [--docs-dir DIR] [--source-dir DIR] [--max-issues 60]` | docs + docs-source | 统计 + 问题清单（A/B/C） |
| `gen_sidebar.py` | `python .../gen_sidebar.py --book <book.json> [--out PATH] [--dry-run]` | book.json | `docs/.vitepress/sidebar.generated.mts` |

`--book` 可以给 `book.json` 的路径，也可以给书目录。`--source-dir` / `--docs-dir` 可临时覆盖 book.json 里的路径（回归对拍时把输出写到临时目录用）。

**回归验证**（改脚本后）：把 `--source-dir/--docs-dir` 指到临时目录，跑完整条链，与现有 docs 对比：
章节数、图片文件名集合（`docs/public/figures`）、代码块数量、图注/图片数量。**不要覆盖现有 docs。**

---

## book.json 字段说明

```jsonc
{
  "slug": "Build-a-large-language-models",   // 目录名，也是 VitePress base 末段
  "title": "从零构建大语言模型",
  "pdf": "Build-a-large-language-models.pdf", // 相对 book.json 所在目录
  "source_lang": "en",
  "target_lang": "zh",                        // 影响 proofread 的 C 层与 captions_target 默认值
  "translate": true,
  "docs_dir": "docs",
  "source_dir": "docs-source",
  "chapters": [
    // kind: front → docs/<slug>.md；chapter → docs/chapters/<slug>.md；appendix → docs/appendices/<slug>.md
    // 可选 figure_dir 覆盖插图子目录（默认 chapter 的 01-... → ch01，appendix 的 a-... → appa）
    {"slug": "preface", "title": "前言", "start": 13, "end": 14, "kind": "front"},
    {"slug": "01-understanding-large-language-models", "title": "第 1 章 理解大语言模型",
     "start": 23, "end": 38, "kind": "chapter"},
    {"slug": "a-introduction-to-pytorch", "title": "附录 A PyTorch 入门", "start": 273, "end": 299, "kind": "appendix"}
  ],
  "fonts": {
    "body": ["Baskerville"],       // 正文字体（子串匹配）；extract_figures 的图边界用
    "mono": ["Courier"],            // 等宽字体（子串匹配）；代码块识别用
    "noise_max_size": 7.6,          // 全部 run 字号 <= 该值的块视为图内小字噪声
    "body_min_size": 9.3,           // 正文判定最小字号
    "mono_size": 8.0                // 可选：代码字号；缺省取该页等宽字号众数
  },
  "captions": {
    "figure": ["Figure"],           // 图注前缀词（源语言）
    "table": ["Table"],
    "number_pattern": "(?:[A-Za-z]\\.)?\\d+(?:\\.\\d+)?",  // 图号正则（1.1 / A.1）
    "skip_lowercase_rest": true     // 可选，默认 true：图号后小写开头的句子算正文，不算图注
  },
  "captions_target": {"figure": ["图"], "table": ["表"]}, // 可选；默认按 target_lang
  "page": {
    "width": 531, "height": 666,
    "left_margin": 60, "right_margin": 475, "top_margin": 40, // 图区边界（PDF pt）
    "mono_char_width": 4.6,         // 无 text 缩进时按 x 偏移换算缩进的字宽
    "figure_zoom": 2.2              // 可选：渲染放大倍数
  },
  "header_footer_patterns": ["^\\d+\\s+CHAPTER\\s+\\d+", "MANN I N G"],  // 正则数组（逐行 re.search）
  "code": {"languages": ["python"]},  // 围栏语言 + 代码行识别词表；无代码的书留 []
  "glossary": null,                   // 可选：术语表路径
  "sidebar_groups": {"front": "卷首", "chapter": "正文", "appendix": "附录"}  // 可选
}
```

---

## 角色分工速查

| 环节 | AI 尽量完成 | 人工决策 / 按需介入 |
|---|---|---|
| 输入体检与 book.json | 跑 `init_book.py`、核对报告、起草 book.json | 确认章节清单与范围 |
| PDF → Markdown 版面还原 | 跑 extract/build/extract_figures，抽样回对原页，修标题/公式 | 高难度版面裁定（按需） |
| 翻译 | 分批高质量翻译、术语表维护、语境译名修正 | 存疑术语裁定（按需） |
| 校对 | 跑 `proofread.py` + C 全书逐段语义校对与润色，输出校对报告 | 存疑清单抽检与裁定（按需） |
| VitePress 搭建与构建 | 配置、`gen_sidebar.py` 生成侧栏、构建、本地排错 | 仓库授权 |
| 最终部署 | 私有构建与上线前检查 | 依据是否部署、发布范围与时机 |

## 常见故障速查

| 现象 | 原因 | 处理 |
|---|---|---|
| `init_book.py` 报告「文字层可疑」 | 字体编码缺陷（U+FFFD/控制字符） | 先 OCR 或换源；不要硬走本流水线 |
| 章节草稿为空 / 起止页不对 | PDF 无书签或书签层级不规范 | 从目录页手工整理 `chapters` |
| 提取出文本但代码块全变正文 | 等宽字体没匹配上 | 调 `fonts.mono`；看 `fonts.mono_size` |
| 代码块缩进丢失 | 缩进在 x 偏移而非文本空格 | 调 `page.mono_char_width` |
| 图号对不上正文 | 图注格式不是配置的 `number_pattern` | 调 `captions`（label/数字格式） |
| 图注被当成正文 / 正文被当成图注 | 大写开头启发式不适用 | 调 `captions.skip_lowercase_rest`（默认 true） |
| 表注在表上方没抽到图 | 只按「图在注上方」处理 | 现已支持下方回退；仍失败时看 `page.top_margin` / 边界 |
| 图片裁剪范围不对 | 页面几何/正文字体阈值不准 | 调 `page.left_margin/right_margin/top_margin`、`fonts.body`/`body_min_size` |
| 公式报 Vue 组件警告 | 缺 `isCustomElement` | 配置 `tag.startsWith('mjx-')` |
| 部署后样式/图片全 404 | 未设 `base` 或路径写错 | 设 `/bookshelf/<slug>/`，图片放 `docs/public/` 并用 `/figures/...` |
| 译文公式/代码被改坏 | 翻译块切在公式/代码中间 | 按语义块重切，加占位符保护，翻译后 diff 拦截 |
| 前后译名不一致 | 无术语表或上下文断裂 | 建立术语表并注入每批 prompt，做全量术语扫描 |
| `npm run dev` 报「有多本书，请指定 slug」 | 多书仓库未传 slug | `npm run dev -- <slug>` |
| `build:all` 后 `_site` 缺书 | 书的 config.mts 不在 `books/<slug>/docs/.vitepress/` | 检查目录结构；`npm run books` 应列出该书 |
