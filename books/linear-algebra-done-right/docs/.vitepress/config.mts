import { defineConfig } from 'vitepress'
import mathjax3 from 'markdown-it-mathjax3'
import sidebar from './sidebar.generated.mts'

export default defineConfig({
  title: 'Linear Algebra Done Right',
  description: 'Sheldon Axler · Third Edition · OCR 还原 · 个人学习版',
  lang: 'en',
  base: process.env.GITHUB_PAGES === 'true' ? '/bookshelf/linear-algebra-done-right/' : '/',
  markdown: {
    config: (md) => {
      md.use(mathjax3)
    }
  },
  vue: {
    template: {
      compilerOptions: {
        isCustomElement: (tag) => tag.startsWith('mjx-')
      }
    }
  },
  themeConfig: {
    sidebar,
    outline: { level: [2, 3], label: 'On this page' },
    docFooter: { prev: 'Previous', next: 'Next' },
    search: { provider: 'local' },
    footer: {
      message: '原书 © Sheldon Axler · Springer · 本页为 OCR 还原，仅供个人学习',
      copyright: '本地私有构建 · 未获得公开传播授权'
    }
  }
})
