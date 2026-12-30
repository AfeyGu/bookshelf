#!/usr/bin/env node
// bookshelf 多书工具：列出 / 开发 / 构建 / 预览 books/<slug>/docs
//
// 用法:
//   node tools/bookshelf.mjs list
//   node tools/bookshelf.mjs dev <slug>
//   node tools/bookshelf.mjs build <slug>
//   node tools/bookshelf.mjs preview <slug>
//   node tools/bookshelf.mjs build-all
//
// <slug> 可省略：仓库里只有一本书时自动选中。
// build-all 会对每本书以 GITHUB_PAGES=true 构建，把 dist 复制到 _site/<slug>/，
// 并在 _site/index.html 生成列出全部书的书架入口页。

import { readdirSync, existsSync, cpSync, rmSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs'
import { join, dirname } from 'node:path'
import { fileURLToPath } from 'node:url'
import { spawnSync } from 'node:child_process'

const root = dirname(dirname(fileURLToPath(import.meta.url)))
const booksDir = join(root, 'books')
const vitepressBin = join(root, 'node_modules', 'vitepress', 'bin', 'vitepress.js')

function fail(msg) {
  console.error(`[bookshelf] ${msg}`)
  process.exit(1)
}

function findBooks() {
  if (!existsSync(booksDir)) return []
  return readdirSync(booksDir, { withFileTypes: true })
    .filter((d) => d.isDirectory() && existsSync(join(booksDir, d.name, 'docs', '.vitepress', 'config.mts')))
    .map((d) => d.name)
    .sort()
}

function resolveBook(slug) {
  const books = findBooks()
  if (!slug) {
    if (books.length === 1) return books[0]
    if (books.length === 0) fail('books/ 下没有书（需要 books/<slug>/docs/.vitepress/config.mts）')
    fail(`有 ${books.length} 本书，请指定 slug：${books.join(', ')}`)
  }
  const hit = books.find((b) => b === slug || b.toLowerCase() === String(slug).toLowerCase())
  if (!hit) fail(`找不到书 "${slug}"。可选：${books.join(', ') || '(无)'}`)
  return hit
}

function runVite(command, slug, env = process.env) {
  const docs = join(booksDir, slug, 'docs')
  console.log(`[bookshelf] vitepress ${command} ${slug}`)
  const r = spawnSync(process.execPath, [vitepressBin, command, docs], { stdio: 'inherit', env })
  if (r.status !== 0) process.exit(r.status ?? 1)
}

function escapeHtml(s) {
  return String(s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]))
}

// 书架总入口页：每本书的标题取自 book.json（缺失时退回 slug），链接到 _site/<slug>/
function writeLanding(books) {
  const items = books
    .map((slug) => {
      let title = slug
      try {
        const cfg = JSON.parse(readFileSync(join(booksDir, slug, 'book.json'), 'utf8'))
        if (cfg.title) title = String(cfg.title)
      } catch {}
      return `      <li><a href="./${encodeURIComponent(slug)}/"><span class="title">${escapeHtml(title)}</span><span class="slug">${escapeHtml(slug)}</span></a></li>`
    })
    .join('\n')
  const html = `<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>bookshelf</title>
  <style>
    body { margin: 0; font-family: system-ui, -apple-system, "Segoe UI", "PingFang SC", "Microsoft YaHei", sans-serif; color: #2c3e50; background: #f6f6f7; }
    main { max-width: 640px; margin: 0 auto; padding: 64px 24px; }
    h1 { margin: 0 0 4px; font-size: 28px; }
    p.sub { margin: 0 0 32px; color: #6b7280; }
    ul { list-style: none; margin: 0; padding: 0; display: grid; gap: 12px; }
    a { display: block; padding: 16px 20px; border: 1px solid #e5e7eb; border-radius: 8px; background: #fff; text-decoration: none; color: inherit; }
    a:hover { border-color: #3451b2; box-shadow: 0 2px 8px rgba(0, 0, 0, 0.06); }
    .title { display: block; font-size: 17px; font-weight: 600; }
    .slug { display: block; margin-top: 4px; font-size: 13px; color: #6b7280; }
    footer { margin-top: 40px; font-size: 13px; color: #6b7280; }
  </style>
</head>
<body>
  <main>
    <h1>bookshelf</h1>
    <p class="sub">电子书架</p>
    <ul>
${items}
    </ul>
    <footer>个人学习用途整理，版权归原作者与出版方所有。</footer>
  </main>
</body>
</html>
`
  writeFileSync(join(root, '_site', 'index.html'), html)
  console.log('[bookshelf] -> _site/index.html')
}

function buildAll() {
  const books = findBooks()
  if (!books.length) fail('books/ 下没有书')
  rmSync(join(root, '_site'), { recursive: true, force: true })
  for (const slug of books) {
    runVite('build', slug, { ...process.env, GITHUB_PAGES: 'true' })
    const dist = join(booksDir, slug, 'docs', '.vitepress', 'dist')
    const dest = join(root, '_site', slug)
    mkdirSync(dest, { recursive: true })
    cpSync(dist, dest, { recursive: true })
    console.log(`[bookshelf] -> _site/${slug}`)
  }
  writeLanding(books)
  console.log(`[bookshelf] build-all 完成：${books.length} 本书 -> _site/`)
}

const [cmd, arg] = process.argv.slice(2)
switch (cmd) {
  case 'list':
    for (const b of findBooks()) console.log(b)
    break
  case 'dev':
  case 'build':
  case 'preview':
    runVite(cmd, resolveBook(arg))
    break
  case 'build-all':
    buildAll()
    break
  default:
    console.log('用法: node tools/bookshelf.mjs <list|dev|build|preview|build-all> [slug]')
    process.exit(cmd ? 1 : 0)
}
