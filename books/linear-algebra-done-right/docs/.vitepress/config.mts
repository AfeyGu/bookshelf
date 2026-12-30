import { defineConfig } from 'vitepress'
import mathjax3 from 'markdown-it-mathjax3'
import sidebar from './sidebar.generated.mts'

export default defineConfig({
  title: 'Linear Algebra Done Right',
  description: 'Sheldon Axler · Third Edition',
  lang: 'zh-CN',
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
    outline: { level: [2, 3], label: '本章目录' },
    docFooter: { prev: '上一节', next: '下一节' },
    darkModeSwitchLabel: '主题',
    sidebarMenuLabel: '目录',
    returnToTopLabel: '返回顶部',
    search: {
      provider: 'local',
      options: {
        translations: {
          button: { buttonText: '搜索', buttonAriaLabel: '搜索' },
          modal: {
            noResultsText: '无法找到相关结果',
            resetButtonTitle: '清除查询条件',
            footer: { selectText: '选择', navigateText: '切换', closeText: '关闭' }
          }
        }
      }
    },
    footer: {
      message: '原书 © Sheldon Axler · Springer · 本电子书仅供个人学习',
      copyright: '版权归原作者与出版方所有'
    }
  }
})
