import { defineConfig } from 'vitepress'
import mathjax3 from 'markdown-it-mathjax3'

export default defineConfig({
  title: '从零构建大语言模型',
  description: 'Build a Large Language Model (From Scratch) 中文翻译 · 本地学习版',
  lang: 'zh-CN',
  // 多书仓库：项目站点下每本书占一个子路径，须与 deploy-pages.yml 中 _site/ 下的目录名一致
  base: process.env.GITHUB_PAGES === 'true' ? '/bookshelf/Build-a-large-language-models/' : '/',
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
    nav: [
      { text: '首页', link: '/' },
      { text: '前言', link: '/preface' },
      { text: '第 1 章', link: '/chapters/01-understanding-large-language-models' },
      { text: '关于本书', link: '/about-this-book' }
    ],
    sidebar: [
      {
        text: '卷首',
        items: [
          { text: '前言', link: '/preface' },
          { text: '致谢', link: '/acknowledgements' },
          { text: '关于本书', link: '/about-this-book' },
          { text: '关于作者与封面', link: '/about-the-author' }
        ]
      },
      {
        text: '正文',
        items: [
          { text: '第 1 章 理解大语言模型', link: '/chapters/01-understanding-large-language-models' },
          { text: '第 2 章 处理文本数据', link: '/chapters/02-working-with-text-data' },
          { text: '第 3 章 编写注意力机制', link: '/chapters/03-coding-attention-mechanisms' },
          { text: '第 4 章 从零实现 GPT 模型', link: '/chapters/04-implementing-a-gpt-model' },
          { text: '第 5 章 在无标注数据上预训练', link: '/chapters/05-pretraining-on-unlabeled-data' },
          { text: '第 6 章 针对分类任务微调', link: '/chapters/06-fine-tuning-for-classification' },
          { text: '第 7 章 针对指令遵循微调', link: '/chapters/07-fine-tuning-to-follow-instructions' }
        ]
      },
      {
        text: '附录',
        items: [
          { text: '附录 A PyTorch 入门', link: '/appendices/a-introduction-to-pytorch' }
        ]
      }
    ],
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
    socialLinks: [
      { icon: 'github', link: 'https://github.com/rasbt/LLMs-from-scratch' }
    ],
    footer: {
      message: '原书 © Sebastian Raschka · Manning Publications · 本译文仅供个人学习，请勿公开传播',
      copyright: '本地私有构建 · 未获得公开传播授权'
    }
  }
})
