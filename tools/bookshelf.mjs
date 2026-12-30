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
// build-all 会对每本书以 GITHUB_PAGES=true 构建，并把 dist 复制到 _site/<slug>/。

import { readdirSync, existsSync, cpSync, rmSync, mkdirSync } from 'node:fs'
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
