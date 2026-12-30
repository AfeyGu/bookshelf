# 第 2 章 处理文本数据

到目前为止，我们已了解大语言模型（LLM）的总体结构，并知道它们是在海量文本上预训练的。具体来说，我们聚焦的是基于 Transformer 架构、仅含解码器的 LLM——ChatGPT 及其他流行的 GPT 类模型都以该架构为基础。

在预训练阶段，LLM 一次处理一个词。使用下一词预测任务训练拥有数百万到数十亿参数的 LLM，可以得到能力惊人的模型。随后，这些模型还可以进一步微调，以遵循通用指令或执行特定目标任务。但在实现和训练 LLM 之前，我们需要先准备好训练数据集，如图 2.1 所示。

### 本章内容

- 为大语言模型训练准备文本
- 将文本拆分为词 token 与子词 token
- 字节对编码（Byte Pair Encoding）：一种更高级的文本分词方式
- 用滑动窗口方法采样训练样本
- 将 token 转换为输入大语言模型的向量

你将学习如何为训练 LLM 准备输入文本：把文本拆成单个词或子词 token，再编码为 LLM 可使用的向量表示。你还会学到字节对编码等高级分词方案，GPT 等流行 LLM 正是采用它。最后，我们将实现一种采样与数据加载策略，生成训练 LLM 所需的输入—输出对。

## 2.1 理解词嵌入

包括 LLM 在内的深度神经网络模型无法直接处理原始文本。由于文本是类别型数据，它与实现和训练神经网络所用的数学运算不兼容。因此，我们需要一种把词表示为连续值向量的方法。

> **注** 对计算语境下的向量和张量不熟悉的读者，可以参阅附录 A 的 A.2.2 节。

把数据转换为向量形式的概念通常称为**嵌入**（embedding）。借助特定的神经网络层或其他预训练神经网络模型，我们可以嵌入不同类型的数据——例如视频、音频和文本，如图 2.2 所示。但要注意，不同数据格式需要不同的嵌入模型。例如，为文本设计的嵌入模型并不适合嵌入音频或视频数据。

![图 2.1](/figures/ch02/figure-2-1.png)

> **图 2.1** 编写 LLM 的三个主要阶段。本章聚焦阶段 1 的第 1 步：实现数据采样流水线。

从根本上说，嵌入是从离散对象（如词、图像，甚至整篇文档）到连续向量空间中某个点的映射——嵌入的主要目的，就是把非数值数据转换成神经网络能够处理的格式。

词嵌入是最常见的文本嵌入形式，此外还有句子、段落乃至整篇文档的嵌入。句子或段落嵌入是检索增强生成（Retrieval-Augmented Generation，RAG）的常用选择。检索增强生成把生成（如产出文本）与检索（如搜索外部知识库）结合起来，在生成文本时拉取相关信息；这项技术超出本书范围。由于我们的目标是训练逐词生成文本的 GPT 类 LLM，因此将聚焦于词嵌入。

已经发展出多种生成词嵌入的算法与框架，其中较早且最流行的例子之一是 Word2Vec。Word2Vec 训练神经网络架构，通过「给定目标词预测其上下文」或反过来来生成词嵌入。其核心思想是：出现在相似上下文中的词往往具有相似含义。因此，若把词投影到二维词嵌入空间做可视化，相似词会聚集在一起，如图 2.3 所示。

词嵌入的维度可以变化，从一维到数千维不等。维度越高，可能捕捉到越细腻的关系，但代价是计算效率下降。

![图 2.2](/figures/ch02/figure-2-2.png)

> **图 2.2** 深度学习模型无法以原始形式处理视频、音频、文本等数据格式。因此，我们使用嵌入模型把原始数据转换为稠密向量表示，便于深度学习架构理解和处理。本图具体展示了把原始数据转换为三维数值向量的过程。

虽然可以用 Word2Vec 等预训练模型为机器学习模型生成嵌入，但 LLM 通常自己产生嵌入：它们是输入层的一部分，并在训练过程中不断更新。把嵌入作为 LLM 训练的一部分来优化，而不是使用 Word2Vec，好处在于嵌入是针对手头的具体任务和数据优化得到的。本章后面会实现这样的嵌入层。（LLM 也能创建上下文相关的输出嵌入，我们将在第 3 章讨论。）

遗憾的是，高维嵌入给可视化带来挑战，因为我们的感知能力和常见图形表示天然限于三维或更低，所以图 2.3 用二维散点图展示二维嵌入。不过在 LLM 实践中，用到的嵌入维度要高得多。以 GPT-2 和 GPT-3 为例，嵌入大小（常称为模型隐藏状态的维度）取决于具体模型变体与规模，是性能与效率之间的权衡。举几个具体例子：最小的 GPT-2 模型（1.17 亿和 1.25 亿参数）使用 768 维嵌入；最大的 GPT-3 模型（1750 亿参数）使用 12,288 维嵌入。

接下来，我们将逐步走完为 LLM 准备嵌入所需的步骤：把文本拆成词、把词转换为 token、再把 token 转换为嵌入向量。

![图 2.3](/figures/ch02/figure-2-3.png)

> **图 2.3** 若词嵌入是二维的，就可以像图中这样画成二维散点图来可视化。使用 Word2Vec 等词嵌入技术时，对应相似概念的词在嵌入空间中往往彼此靠近。例如，不同种类的鸟在嵌入空间中的距离，比它们与国家、城市之间的距离更近。

## 2.2 文本分词

现在讨论如何把输入文本拆分为单个 token——这是为 LLM 创建嵌入的必要预处理步骤。这些 token 既可以是单个词，也可以是包含标点在内的特殊字符，如图 2.4 所示。

我们将用于 LLM 训练分词的文本是 Edith Wharton 的短篇小说《The Verdict》（《裁决》），它已进入公有领域，因此允许用于 LLM 训练任务。该文本可在 Wikisource 上获取：https://en.wikisource.org/wiki/The_Verdict，你可以复制粘贴到文本文件中；我已将其保存为 `the-verdict.txt`。

或者，你也可以在本书的 GitHub 仓库 https://mng.bz/Adng 找到 `the-verdict.txt`，用下面的 Python 代码下载：

```python
import urllib.request
url = ("https://raw.githubusercontent.com/rasbt/"
       "LLMs-from-scratch/main/ch02/01_main-chapter-code/"
       "the-verdict.txt")
file_path = "the-verdict.txt"
urllib.request.urlretrieve(url, file_path)
with open("the-verdict.txt", "r", encoding="utf-8") as f:
    raw_text = f.read()
print("Total number of character:", len(raw_text))
print(raw_text[:99])
```

![图 2.4](/figures/ch02/figure-2-4.png)

> **图 2.4** 在 LLM 语境下观察文本处理步骤：此处将输入文本拆分为单个 token，即词或标点等特殊字符。

接下来，我们可以用 Python 标准的文件读取工具加载 `the-verdict.txt`。`print` 命令会打印总字符数，以及该文件前 100 个字符作示例：

```text
Total number of character: 20479
I HAD always thought Jack Gisburn rather a cheap genius--though a good fellow enough--so it was no
```

我们的目标是把这个 20,479 字符的短篇小说分词为单个词和特殊字符，再把它们转换为用于 LLM 训练的嵌入。

> **注** 处理 LLM 时，通常会处理数百万篇文章和数十万本书——可达数 GB 文本。但出于教学目的，使用单本书这样较小的文本样本就足以说明文本处理步骤的主要思想，并保证能在消费级硬件上以合理时间运行。

怎样切分文本才能最好地得到 token 列表？为此我们稍作绕行，用 Python 的正则表达式库 `re` 来演示。（你不必学习或记忆任何正则语法，因为后面会改用现成的分词器。）

用一段简单示例文本，可以按如下语法使用 `re.split` 在空白字符处切分：

```python
import re
text = "Hello, world. This, is a test."
result = re.split(r'(\s)', text)
print(result)
```

结果是一个由单个词、空白和标点字符组成的列表：

```text
['Hello,', ' ', 'world.', ' ', 'This,', ' ', 'is', ' ', 'a', ' ', 'test.']
```

这个简单的分词方案基本能把示例文本拆成单个词；但有些词仍与标点连在一起，而我们希望标点成为独立的列表项。我们也不把所有文本转成小写，因为大小写有助于 LLM 区分专有名词与普通名词、理解句子结构，并学会生成大小写得当的文本。

修改正则表达式，让它在空白、逗号和句号处切分（`([,.]|\s)`）：

```python
result = re.split(r'([,.]|\s)', text)
print(result)
```

可以看到，词和标点现在如愿成为独立的列表项：

```text
['Hello', ',', '', ' ', 'world', '.', '', ' ', 'This', ',', '', ' ', 'is',
 ' ', 'a', ' ', 'test', '.', '']
```

还剩一个小问题：列表中仍包含空白字符。可以安全地去除这些冗余字符：

```python
result = [item for item in result if item.strip()]
print(result)
```

得到的无空白输出如下：

```text
['Hello', ',', 'world', '.', 'This', ',', 'is', 'a', 'test', '.']
```

> **注** 开发简单分词器时，是否把空白编码为独立字符还是直接移除，取决于具体应用及其要求。移除空白能降低内存与计算需求；但如果训练的模型对文本精确结构敏感（例如对缩进和空格敏感的 Python 代码），保留空白会更有用。这里为简洁和让分词输出更短，我们移除空白；后面会切换为包含空白的分词方案。

这里设计的分词方案对简单示例文本效果不错。再做一点扩展，让它也能处理其他标点，如问号、引号，以及 Edith Wharton 短篇小说前 100 个字符里出现的双连字符，还有其他特殊字符：

```python
text = "Hello, world. Is this-- a test?"
result = re.split(r'([,.:;?_!"()\']|--|\s)', text)
result = [item.strip() for item in result if item.strip()]
print(result)
```

输出为：

```text
['Hello', ',', 'world', '.', 'Is', 'this', '--', 'a', 'test', '?']
```

从图 2.5 汇总的结果可以看出，这个分词方案现在能成功处理文本中的各种特殊字符。

有了一个可用的基础分词器后，把它应用到 Edith Wharton 的整篇短篇小说：

```python
preprocessed = re.split(r'([,.:;?_!"()\']|--|\s)', raw_text)
preprocessed = [item.strip() for item in preprocessed if item.strip()]
print(len(preprocessed))
print(preprocessed[:30])
```

这条 `print` 语句输出 4690，即这篇文本（不含空白）的 token 数。再打印前 30 个 token 做快速目检：

```text
['I', 'HAD', 'always', 'thought', 'Jack', 'Gisburn', 'rather', 'a',
 'cheap', 'genius', '--', 'though', 'a', 'good', 'fellow', 'enough',
 '--', 'so', 'it', 'was', 'no', 'great', 'surprise', 'to', 'me', 'to',
 'hear', 'that', ',', 'in']
```

输出显示分词器处理得不错，所有词和特殊字符都被整齐地分开了。

![图 2.5](/figures/ch02/figure-2-5.png)

> **图 2.5** 我们目前实现的分词方案把文本拆成单个词与标点字符。在这个具体例子中，示例文本被拆成 10 个独立 token。

## 2.3 将 token 转换为 token ID

接下来，把这些 token 从 Python 字符串转换成整数表示，得到 token ID。这一步是把 token ID 转换为嵌入向量之前的中间环节。

要把前面生成的 token 映射为 token ID，必须先构建**词表**（vocabulary）。词表定义了每个唯一词和特殊字符如何映射到一个唯一整数，如图 2.6 所示。

现在我们已经把 Edith Wharton 的短篇小说分词并存入 Python 变量 `preprocessed`，接着创建所有唯一 token 的列表并按字母排序，以确定词表大小：

```python
all_words = sorted(set(preprocessed))
vocab_size = len(all_words)
print(vocab_size)
vocab = {token: integer for integer, token in enumerate(all_words)}
for i, item in enumerate(vocab.items()):
    print(item)
    if i >= 50:
        break
```

这段代码确定词表大小为 1,130，然后构建词表并打印前 51 项作示例，输出为：

```text
('!', 0)
('"', 1)
("'", 2)
...
('Her', 49)
('Hermia', 50)
```

可以看到，字典中每个 token 都关联着一个唯一整数标签。下一步目标是把这个词表应用到新文本上，转换为 token ID（图 2.7）。

![图 2.6](/figures/ch02/figure-2-6.png)

> **图 2.6** 我们通过对训练数据集中整段文本分词，得到单个 token 来构建词表。随后把这些 token 按字母排序并去重，聚合为词表，定义每个唯一 token 到唯一整数值的映射。图中词表刻意做得很小，且不含标点或特殊字符，以简化说明。

当我们想将 LLM 的输出从数字还原为文本时，需要一种把 token ID 转回文本的方法。为此可以创建词表的逆映射，把 token ID 映射回对应的文本 token。

下面用 Python 实现一个完整的分词器类，包含 `encode` 方法（拆分文本并通过词表完成字符串到整数的映射，产出 token ID），以及 `decode` 方法（执行反向的整数到字符串映射，把 token ID 还原为文本）。代码如清单所示：

```python
class SimpleTokenizerV1:
    def __init__(self, vocab):
        self.str_to_int = vocab
        self.int_to_str = {i: s for s, i in vocab.items()}

    def encode(self, text):
        preprocessed = re.split(r'([,.?_!"()\']|--|\s)', text)
        preprocessed = [
            item.strip() for item in preprocessed if item.strip()
        ]
        ids = [self.str_to_int[s] for s in preprocessed]
        return ids

    def decode(self, ids):
        text = " ".join([self.int_to_str[i] for i in ids])
        text = re.sub(r'\s+([,.?!"()\'])', r'\1', text)
        return text
```

借助 `SimpleTokenizerV1` 类，我们可以通过已有词表实例化新的分词器对象，进而编码和解码文本，如图 2.8 所示。

从 `SimpleTokenizerV1` 实例化一个新分词器对象，并用它分词 Edith Wharton 短篇小说中的一段来实际试一试：

```python
tokenizer = SimpleTokenizerV1(vocab)
text = """"It's the last he painted, you know,"
       Mrs. Gisburn said with pardonable pride."""
ids = tokenizer.encode(text)
print(ids)
print(tokenizer.decode(ids))
```

前面的代码打印出如下 token ID：

```text
[1, 56, 2, 850, 988, 602, 533, 746, 5, 1126, 596, 5, 1, 67, 7, 38, 851, 1108,
 754, 793, 7]
```

接着用 `decode` 方法把这些 token ID 还原成文本：

```text
'" It\' s the last he painted, you know," Mrs. Gisburn said with pardonable pride.'
```

从输出可见，`decode` 方法成功把 token ID 还原为原文。

![图 2.8](/figures/ch02/figure-2-8.png)

> **图 2.8** 分词器实现通常有两个公共方法：`encode` 和 `decode`。`encode` 接收样本文本，拆成单个 token，再通过词表把 token 转换为 token ID；`decode` 接收 token ID，把它们还原为文本 token，再拼接成自然文本。

到目前为止一切顺利：我们基于训练集的一个片段，实现了一个能分词与反分词的解释器。现在把它用在一训练集中**没有**出现过的新文本样本上：

```python
text = "Hello, do you like tea?"
print(tokenizer.encode(text))
```

执行这段代码会报错：

```text
KeyError: 'Hello'
```

问题在于「Hello」这个词没有出现在《The Verdict》这篇短篇小说里，因此不在词表中。这凸显了在处理 LLM 时，需要考虑规模大、多样性足的训练集以扩充词表。

接下来，我们将进一步测试分词器处理未知词的情况，并讨论可用于在训练时为 LLM 提供更多上下文的额外特殊 token。

## 2.4 添加特殊上下文 token

我们需要修改分词器以处理未知词，还要解决特殊上下文 token 的使用与添加问题——它们能增强模型对上下文或文本中其他相关信息的理解。这类特殊 token 可以包括未知词标记和文档边界标记等。具体来说，我们将修改词表与分词器，得到 `SimpleTokenizerV2`，支持两个新 token：`<|unk|>` 和 `<|endoftext|>`，如图 2.9 所示。

当分词器遇到词表中没有的词时，可以用 `<|unk|>` token 替换它。此外，我们在不相关的文本之间插入 `<|endoftext|>` token。例如，在多个独立文档或书籍上训练 GPT 类 LLM 时，通常会在紧接前一段文本源的新文档或新书之前插入一个 `<|endoftext|>`，如图 2.10 所示。这有助于 LLM 理解：虽然这些文本源为了训练被拼接在一起，但它们事实上互不相关。

![图 2.9](/figures/ch02/figure-2-9.png)

> **图 2.9** 我们向词表添加特殊 token 以应对特定上下文。例如，加入 `<|unk|>` 表示未出现在训练数据中、因而也不在现有词表里的新词和未知词；再加入 `<|endoftext|>`，用于分隔两段不相关的文本源。

现在把这两个特殊 token 加入唯一词列表，以扩充词表：

```python
all_tokens = sorted(list(set(preprocessed)))
all_tokens.extend(["<|endoftext|>", "<|unk|>"])
vocab = {token: integer for integer, token in enumerate(all_tokens)}
print(len(vocab.items()))
for i, item in enumerate(list(vocab.items())[-5:]):
    print(item)
```

输出为：

```text
1132
('younger', 1127)
('your', 1128)
('yourself', 1129)
('<|endoftext|>', 1130)
('<|unk|>', 1131)
```

由输出可确认，新词表大小为 1,132（此前为 1,130），且两个新特殊 token 确实已成功加入词表。

![图 2.10](/figures/ch02/figure-2-10.png)

> **图 2.10** 处理多个独立文本源时，我们在这些文本之间添加 `<|endoftext|>` token。这些标记表明某一段内容的起始或结束，使 LLM 能更有效地处理和理解。

接下来相应调整分词器，如清单所示：

```python
class SimpleTokenizerV2:
    def __init__(self, vocab):
        self.str_to_int = vocab
        self.int_to_str = {i: s for s, i in vocab.items()}

    def encode(self, text):
        preprocessed = re.split(r'([,.:;?_!"()\']|--|\s)', text)
        preprocessed = [
            item.strip() for item in preprocessed if item.strip()
        ]
        preprocessed = [
            item if item in self.str_to_int else "<|unk|>"
            for item in preprocessed
        ]
        ids = [self.str_to_int[s] for s in preprocessed]
        return ids

    def decode(self, ids):
        text = " ".join([self.int_to_str[i] for i in ids])
        text = re.sub(r'\s+([,.:;?!"()\'])', r'\1', text)
        return text
```

与前面实现的 `SimpleTokenizerV1` 相比，新的 `SimpleTokenizerV2` 会用 `<|unk|>` 替换未知词。

现在用两个互不相关的简单句子拼接成的文本样本，实际试试这个新分词器：

```python
text1 = "Hello, do you like tea?"
text2 = "In the sunlit terraces of the palace."
text = " <|endoftext|> ".join((text1, text2))
print(text)
tokenizer = SimpleTokenizerV2(vocab)
print(tokenizer.encode(text))
print(tokenizer.decode(tokenizer.encode(text)))
```

输出为：

```text
Hello, do you like tea? <|endoftext|> In the sunlit terraces of the palace.
```

用前面创建的词表（清单 2.2）对样本文本分词，打印出的 token ID 为：

```text
[1131, 5, 355, 1126, 628, 975, 10, 1130, 55, 988, 956, 984, 722, 988, 1131, 7]
```

可以看到，token ID 列表里包含 `<|endoftext|>` 分隔符对应的 1130，以及两个 1131——用于未知词。

再做一次反分词以快速核验：

```text
<|unk|>, do you like tea? <|endoftext|> In the sunlit terraces of the <|unk|>.
```

把这段反分词文本与原始输入比较可知，训练数据集（Edith Wharton 的《The Verdict》）中不含「Hello」和「palace」这两个词。

视具体 LLM 而定，一些研究者还会考虑以下额外特殊 token：

- `[BOS]`（beginning of sequence，序列起始）——标记一段文本的开头，向 LLM 表明内容从何处开始。
- `[EOS]`（end of sequence，序列结束）——放在文本末尾，在拼接多段不相关文本时尤其有用，作用类似于 `<|endoftext|>`。例如合并两篇不同的维基百科文章或两本书时，`[EOS]` 标明一篇在哪结束、下一篇从哪开始。
- `[PAD]`（padding，填充）——当 LLM 以大于 1 的批大小训练时，批次内文本长度可能不同。为让所有文本等长，较短文本会用 `[PAD]` 扩展或「填充」到批次中最长文本的长度。

GPT 模型使用的分词器并不需要这些 token，它只使用一个 `<|endoftext|>` 以保持简洁：`<|endoftext|>` 类似于 `[EOS]`，也用于填充。不过正如后续章节会看到的，在批量输入训练时我们通常会使用掩码，即不关注填充 token，因此具体选哪个 token 做填充并不重要。

此外，GPT 的分词器也不使用 `<|unk|>` 处理词表外词，而是使用字节对编码（BPE）分词器，把词拆成子词单元——下面就来讨论它。

## 2.5 字节对编码

来看一种基于**字节对编码**（Byte Pair Encoding，BPE）概念的更高明分词方案。BPE 分词器曾用于训练 GPT-2、GPT-3 以及 ChatGPT 最初使用的模型。

由于自己实现 BPE 相对复杂，我们将使用现成的 Python 开源库 `tiktoken`（https://github.com/openai/tiktoken），它基于 Rust 源码高效实现了 BPE 算法。与其他 Python 库一样，可在终端通过 pip 安装：

```bash
pip install tiktoken
```

本书代码基于 tiktoken 0.7.0。可用以下代码检查当前安装的版本：

```python
from importlib.metadata import version
import tiktoken
print("tiktoken version:", version("tiktoken"))
```

安装好之后，可以这样实例化 tiktoken 的 BPE 分词器：

```python
tokenizer = tiktoken.get_encoding("gpt2")
```

这个分词器的用法与前面实现的 `SimpleTokenizerV2` 类似，同样通过 `encode` 方法：

```python
text = (
    "Hello, do you like tea? <|endoftext|> In the sunlit terraces"
    "of someunknownPlace."
)
integers = tokenizer.encode(text, allowed_special={"<|endoftext|>"})
print(integers)
```

代码打印出如下 token ID：

```text
[15496, 11, 466, 345, 588, 8887, 30, 220, 50256, 554, 262, 4252, 18250,
 8812, 2114, 286, 617, 34680, 27271, 13]
```

随后可用 `decode` 方法把 token ID 还原为文本，与 `SimpleTokenizerV2` 一样：

```python
strings = tokenizer.decode(integers)
print(strings)
```

代码打印：

```text
Hello, do you like tea? <|endoftext|> In the sunlit terraces of someunknownPlace.
```

从 token ID 和解码文本中，可以得到两个值得注意的观察。第一，`<|endoftext|>` 被赋予了一个相对较大的 token ID：50,256。事实上，用于训练 GPT-2、GPT-3 及 ChatGPT 初始模型的 BPE 分词器，词表总大小为 50,257，而 `<|endoftext|>` 被分配到最大的那个 token ID。第二，BPE 分词器能正确编解码 `someunknownPlace` 这样的未知词。它能处理任意未知词——不用 `<|unk|>` 是怎么做到的？

BPE 背后的算法会把不在预定义词表中的词拆解为更小的子词单元甚至单个字符，从而处理词表外词。因此，借助 BPE 算法，分词器遇到陌生词时，可以把它表示为一系列子词 token 或字符，如图 2.11 所示。

把未知词拆解为单个字符的能力，确保分词器以及用它训练的 LLM 能够处理任何文本，即便文本中含有训练数据里从未出现的词。

BPE 的详细讨论与实现超出本书范围，简要来说，它通过迭代地把高频字符合并成子词、再把高频子词合并成词来构建词表。例如，BPE 先把每个单字符加入词表（「a」「b」等），下一阶段把经常共现的字符组合合并成子词：比如「d」和「e」可能合并为子词「de」，这在「define」「depend」「made」「hidden」等许多英语单词中都很常见。合并由频率阈值决定。

> **练习 2.1 未知词的字节对编码**
> 试用 tiktoken 库中的 BPE 分词器处理未知词「Akwirw ier」，打印各个 token ID；然后对列表中每个整数调用 `decode` 函数，复现图 2.11 所示的映射；最后对 token ID 列表调用 `decode` 方法，检查能否重建原始输入「Akwirw ier」。

![图 2.11](/figures/ch02/figure-2-11.png)

> **图 2.11** BPE 分词器把未知词拆成子词和单个字符。这样，BPE 分词器就能解析任意词，无需用 `<|unk|>` 之类的特殊 token 替换未知词。

## 2.6 用滑动窗口采样数据

为 LLM 准备嵌入的下一步，是生成训练 LLM 所需的输入—目标对（input–target pairs）。这些输入—目标对长什么样？前面已经学过，LLM 是通过预测文本中的下一个词来预训练的，如图 2.12 所示。

下面实现一个数据加载器，用滑动窗口方法从训练数据集中取出图 2.12 所示的输入—目标对。首先用 BPE 分词器对整篇《The Verdict》分词：

```python
with open("the-verdict.txt", "r", encoding="utf-8") as f:
    raw_text = f.read()
enc_text = tokenizer.encode(raw_text)
print(len(enc_text))
enc_sample = enc_text[50:]
```

执行这段代码返回 5145，即应用 BPE 分词器后训练集中的 token 总数。为演示起见，接着去掉数据集前 50 个 token，因为这样能让后续步骤中的文本片段更有趣一些：

![图 2.12](/figures/ch02/figure-2-12.png)

> **图 2.12** 给定一段文本样本，抽取输入块作为 LLM 的输入；训练时 LLM 的预测任务是预测紧随输入块之后的下一个词。训练中会屏蔽目标词之后的所有词。注意，图中文本在交给 LLM 处理前必须经过分词；为清晰起见，此图省略了分词步骤。

为下一词预测任务创建输入—目标对，最直观的方法之一是设两个变量 `x` 和 `y`：`x` 存放输入 token，`y` 存放目标，也就是整体向后平移 1 位的输入：

```python
context_size = 4
x = enc_sample[:context_size]
y = enc_sample[1:context_size + 1]
print(f"x: {x}")
print(f"y: {y}")
for i in range(1, context_size + 1):
    context = enc_sample[:i]
    desired = enc_sample[i]
    print(context, "---->", desired)
for i in range(1, context_size + 1):
    context = enc_sample[:i]
    desired = enc_sample[i]
    print(tokenizer.decode(context), "---->", tokenizer.decode([desired]))
```

运行上面的代码打印出：

```text
x: [290, 4920, 2241, 287] y: [4920, 2241, 287, 257]
```

通过把输入与向后平移一位的目标配对，我们就构造出了下一词预测任务（见图 2.12）。代码打印：

```text
[290] ----> 4920
[290, 4920] ----> 2241
[290, 4920, 2241] ----> 287
[290, 4920, 2241, 287] ----> 257
```

箭头（`---->`）左侧是 LLM 收到的输入，右侧的 token ID 是 LLM 应当预测的目标 token ID。把 token ID 转换成文本后，输入与输出看起来是这样的：

```text
and ----> established
and established ----> himself
and established himself ----> in
and established himself in ----> a
```

现在我们已经构造出可用于 LLM 训练的输入—目标对。

在把 token 变成嵌入之前，还剩一项任务：实现一个高效的数据加载器，遍历输入数据集，以 PyTorch 张量（可视为多维数组）的形式返回输入与目标。具体来说，我们要返回两个张量：一个包含 LLM 所见文本的输入张量，以及一个包含待预测目标的目标张量，如图 2.13 所示。图中为说明起见以字符串形式展示 token，而代码实现将直接操作 token ID，因为 BPE 分词器的 `encode` 方法把分词与转换为 token ID 合为一步。

> **注** 为实现高效的数据加载器，我们将使用 PyTorch 内置的 `Dataset` 与 `DataLoader` 类。关于 PyTorch 安装的更多信息与指引，请参阅附录 A 的 A.6 节（以及 A.2.1.3 节）。

数据集类的代码如清单 2.5 所示：

```python
import torch
from torch.utils.data import Dataset, DataLoader

class GPTDatasetV1(Dataset):
    def __init__(self, txt, tokenizer, max_length, stride):
        self.input_ids = []
        self.target_ids = []

        token_ids = tokenizer.encode(txt)

        for i in range(0, len(token_ids) - max_length, stride):
            input_chunk = token_ids[i:i + max_length]
            target_chunk = token_ids[i + 1: i + max_length + 1]
            self.input_ids.append(torch.tensor(input_chunk))
            self.target_ids.append(torch.tensor(target_chunk))

    def __len__(self):
        return len(self.input_ids)

    def __getitem__(self, idx):
        return self.input_ids[idx], self.target_ids[idx]
```

`GPTDatasetV1` 类继承自 PyTorch 的 `Dataset` 类，定义了如何从数据集中取出单行：每行由 `max_length` 个 token ID 组成，赋给 `input_chunk` 张量；`target_chunk` 张量则存放对应目标。建议继续往下读，看看把这个数据集与 PyTorch `DataLoader` 结合后返回的数据长什么样，这会带来更直观的理解。

![图 2.13](/figures/ch02/figure-2-13.png)

> **图 2.13** 为实现高效的数据加载器，我们把输入收集到张量 `x` 中，其中每一行代表一个输入上下文；另一个张量 `y` 存放相应的预测目标（下一个词），由输入平移一个位置生成。

接着用 `GPTDatasetV1` 通过 PyTorch `DataLoader` 分批加载输入：

```python
def create_dataloader_v1(txt, batch_size=4, max_length=256,
                         stride=128, shuffle=True, drop_last=True,
                         num_workers=0):
    tokenizer = tiktoken.get_encoding("gpt2")
    dataset = GPTDatasetV1(txt, tokenizer, max_length, stride)
    dataloader = DataLoader(
        dataset,
        batch_size=batch_size,
        shuffle=shuffle,
        drop_last=drop_last,
        num_workers=num_workers
    )
    return dataloader
```

先用批大小为 1、上下文大小为 4 的设置测试数据加载器，以直观理解清单 2.5 的 `GPTDatasetV1` 类与清单 2.6 的 `create_dataloader_v1` 函数如何协同工作：

```python
with open("the-verdict.txt", "r", encoding="utf-8") as f:
    raw_text = f.read()
dataloader = create_dataloader_v1(
    raw_text, batch_size=1, max_length=4, stride=1, shuffle=False)
data_iter = iter(dataloader)
first_batch = next(data_iter)
print(first_batch)
second_batch = next(data_iter)
print(second_batch)
```

执行上述代码打印：

```text
[tensor([[  40,  367, 2885, 1464]]), tensor([[ 367, 2885, 1464, 1807]])]
[tensor([[ 367, 2885, 1464, 1807]]), tensor([[2885, 1464, 1807, 3619]])]
```

`first_batch` 包含两个张量：第一个存放输入 token ID，第二个存放目标 token ID。由于 `max_length` 设为 4，两个张量各含 4 个 token ID。注意输入大小 4 非常小，只是为了讲解简洁；训练 LLM 时通常使用至少 256 的输入长度。

为理解 `stride=1` 的含义，再从这个数据集中取一个批次：

第二个批次内容如上。比较第一、第二个批次可以发现，第二个批次的 token ID 整体平移了一个位置（例如第一批输入中的第二个 ID 是 367，正是第二批输入的第一个 ID）。`stride` 设置决定输入在各批次之间平移多少位置，模拟滑动窗口方法，如图 2.14 所示。

> **练习 2.2 不同步长与上下文大小的数据加载器**
> 为更直观理解数据加载器的工作，尝试用不同设置运行它，例如 `max_length=2, stride=2` 以及 `max_length=8, stride=2`。

到目前为止我们采样的批大小为 1，这对讲解很有用。如果你有深度学习经验，会知道小批大小训练时占用内存更少，但会导致模型更新噪声更大。和常规深度学习一样，批大小是一种权衡，也是训练 LLM 时需要试验的超参数。

下面简要看看如何用大于 1 的批大小采样：

```python
dataloader = create_dataloader_v1(
    raw_text, batch_size=8, max_length=4, stride=4,
    shuffle=False
)
data_iter = iter(dataloader)
inputs, targets = next(data_iter)
print("Inputs:\n", inputs)
print("\nTargets:\n", targets)
```

打印结果为：

```text
Inputs:
 tensor([[   40,   367,  2885,  1464], [ 1807,  3619,   402,   271],
         [10899,  2138,   257,  7026], [15632,   438,  2016,   257],
         [  922,  5891,  1576,   438], [  568,   340,   373,   645],
         [ 1049,  5975,   284,   502], [  284,  3285,   326,    11]])
Targets:
 tensor([[  367,  2885,  1464,  1807], [ 3619,   402,   271, 10899],
         [ 2138,   257,  7026, 15632], [  438,  2016,   257,   922],
         [ 5891,  1576,   438,   568], [  340,   373,   645,  1049],
         [ 5975,   284,   502,   284], [ 3285,   326,    11,   287]])
```

![图 2.14](/figures/ch02/figure-2-14.png)

> **图 2.14** 从输入数据集创建多个批次时，我们让一个输入窗口在文本上滑动。若步长（stride）为 1，创建下一批时输入窗口平移一个位置；若把步长设为与输入窗口大小相等，就能避免批次之间的重叠。

注意这里把步长增大到 4，是为了充分利用数据集（不跳过任何一个词）。这也避免了批次间重叠，因为重叠过多可能加剧过拟合。

## 2.7 创建 token 嵌入

为 LLM 训练准备输入文本的最后一步，是把 token ID 转换为嵌入向量，如图 2.15 所示。作为前置步骤，我们必须先用随机值初始化这些嵌入权重；这个初始化是 LLM 学习过程的起点。在第 5 章中，我们将在 LLM 训练过程中优化嵌入权重。

类似 GPT 的 LLM 是用反向传播算法训练的深度神经网络，因此必须有连续的向量表示（即嵌入）。

> **注** 如果不熟悉如何用反向传播训练神经网络，请阅读附录 A 的 B.4 节。

![图 2.15](/figures/ch02/figure-2-15.png)

> **图 2.15** 准备工作包括文本分词、把文本 token 转为 token ID，再把 token ID 转为嵌入向量。这里使用前面创建的 token ID 来生成 token 嵌入向量。

下面通过一个动手示例看看 token ID 到嵌入向量的转换。假设有 4 个输入 token，ID 分别为 2、3、5、1。为简单起见，假设词表很小，只有 6 个词（而非 BPE 分词器的 50,257 个词），并希望创建维度为 3 的嵌入（GPT-3 的嵌入维度是 12,288）：

```python
input_ids = torch.tensor([2, 3, 5, 1])
vocab_size = 6
output_dim = 3
torch.manual_seed(123)
embedding_layer = torch.nn.Embedding(vocab_size, output_dim)
print(embedding_layer.weight)
print(embedding_layer(torch.tensor([3])))
```

利用 `vocab_size` 和 `output_dim`，可以在 PyTorch 中实例化一个嵌入层，并设随机种子为 123 以保证可复现性。`print` 语句打印嵌入层底层权重矩阵：

```text
Parameter containing:
tensor([[ 0.3374, -0.1778, -0.1690],
        [ 0.9178,  1.5810,  1.3010],
        [ 1.2753, -0.2010, -0.1606],
        [-0.4015,  0.9666, -1.1481],
        [-1.1589,  0.3255, -0.6315],
        [-2.8400, -0.7849, -1.4096]], requires_grad=True)
```

嵌入层的权重矩阵包含较小的随机值，这些值会在 LLM 训练中作为模型优化的一部分被更新。可以看到该矩阵有 6 行 3 列：词表中 6 个可能 token 各对应一行，3 个嵌入维度各对应一列。

现在把它应用到一个 token ID 上，得到嵌入向量：

```text
tensor([[-0.4015,  0.9666, -1.1481]], grad_fn=<EmbeddingBackward0>)
```

把这个 token ID 3 的嵌入向量与上面的嵌入矩阵对比，会发现它与第 4 行完全相同（Python 从 0 开始索引，所以是索引 3 对应的行）。换言之，嵌入层本质上是一次**查表操作**：通过 token ID 从嵌入层的权重矩阵中取出对应行。

> **注** 熟悉独热编码（one-hot encoding）的读者会发现，这里描述的嵌入层本质上只是「独热编码 + 全连接层矩阵乘法」的更高效实现，GitHub 上的补充代码（https://mng.bz/ZEB5）对此作了演示。由于嵌入层只是等价的高效实现，它可视为能通过反向传播优化的神经网络层。

我们已经看到如何把单个 token ID 转为三维嵌入向量。现在把它应用到全部 4 个输入 ID（`torch.tensor([2, 3, 5, 1])`）：

```python
print(embedding_layer(input_ids))
```

打印输出结果是一个 4 × 3 矩阵：

```text
tensor([[ 1.2753, -0.2010, -0.1606],
        [-0.4015,  0.9666, -1.1481],
        [-2.8400, -0.7849, -1.4096],
        [ 0.9178,  1.5810,  1.3010]], grad_fn=<EmbeddingBackward0>)
```

输出矩阵中的每一行，都通过查表操作来自嵌入权重矩阵，如图 2.16 所示。

![图 2.16](/figures/ch02/figure-2-16.png)

> **图 2.16** 嵌入层执行查表操作，从权重矩阵中取出与 token ID 对应的嵌入向量。例如，token ID 5 的嵌入向量是权重矩阵的第 6 行（是第 6 行而非第 5 行，因为 Python 从 0 开始计数）。这里假设 token ID 由 2.3 节的小词表生成。

有了从 token ID 生成的嵌入向量后，接下来要对这些向量做一个小修改，以编码 token 在文本中的位置信息。

## 2.8 编码词的位置

原则上，token 嵌入已经可以作为 LLM 的输入。但 LLM 有一个小缺陷：它的自注意力机制（见第 3 章）对序列中 token 的位置或顺序没有概念。前面介绍的嵌入层的工作方式是：同一个 token ID 无论出现在输入序列的哪个位置，总被映射到同一个向量表示，如图 2.17 所示。

原则上，这种确定性的、与位置无关的 token ID 嵌入有利于可复现性；但由于 LLM 的自注意力机制本身也与位置无关，因此向 LLM 注入额外的位置信息很有帮助。

为此我们可以使用两大类位置感知嵌入：**相对位置嵌入**与**绝对位置嵌入**。绝对位置嵌入直接关联序列中的具体位置：对输入序列中的每个位置，都在 token 嵌入上叠加一个唯一嵌入，以传达其精确位置。例如第一个 token 有特定的位置嵌入，第二个 token 有另一个不同的嵌入，依此类推，如图 2.18 所示。

相对位置嵌入关注的不是 token 的绝对位置，而是 token 之间的相对位置或距离：模型学习的是「相隔多远」而非「处于哪个精确位置」。其优势在于，即便训练时没见过某些长度，模型也能更好地泛化到不同长度的序列。

两类位置嵌入都旨在增强 LLM 理解 token 顺序与相互关系的能力，从而做出更准确、更贴合上下文的预测。选择哪一种通常取决于具体应用与所处理数据的性质。

OpenAI 的 GPT 模型使用**绝对位置嵌入**，且是在训练过程中优化得到的，而非像原始 Transformer 的位置编码那样固定或预定义——这个优化过程本身就是模型训练的一部分。现在先创建初始位置嵌入，以构造 LLM 的输入。

![图 2.17](/figures/ch02/figure-2-17.png)

> **图 2.17** 无论 token ID 位于输入序列的哪个位置，嵌入层都把它转换为相同的向量表示。例如 token ID 5，无论位于 token ID 输入向量的第 1 位还是第 4 位，都会得到相同的嵌入向量。

前面为简洁起见使用了很小的嵌入维度。现在考虑更真实、更有用的规模：把输入 token 编码为 256 维向量表示，这比原始 GPT-3 模型所用的要小（GPT-3 的嵌入大小是 12,288 维），但用于实验已足够合理。此外假设 token ID 由前面实现的 BPE 分词器生成，其词表大小为 50,257：

```python
vocab_size = 50257
output_dim = 256
token_embedding_layer = torch.nn.Embedding(vocab_size, output_dim)
max_length = 4
dataloader = create_dataloader_v1(
    raw_text, batch_size=8, max_length=max_length,
    stride=max_length, shuffle=False
)
data_iter = iter(dataloader)
inputs, targets = next(data_iter)
print("Token IDs:\n", inputs)
print("\nInputs shape:\n", inputs.shape)
token_embeddings = token_embedding_layer(inputs)
print(token_embeddings.shape)
```

先实例化数据加载器（见 2.6 节），这段代码打印：

```text
Token IDs: tensor([[   40,   367,  2885,  1464], [ 1807,  3619,   402,   271],
                   [10899,  2138,   257,  7026], [15632,   438,  2016,   257],
                   [  922,  5891,  1576,   438], [  568,   340,   373,   645],
                   [ 1049,  5975,   284,   502], [  284,  3285,   326,    11]])
Inputs shape: torch.Size([8, 4])
```

可以看到 token ID 张量是 8 × 4 维，即数据批次包含 8 条文本样本，每条 4 个 token。

如图所示，位置向量与原始 token 嵌入维度相同；为简化，图中 token 嵌入的值都画成 1。现在用嵌入层把这些 token ID 嵌入为 256 维向量：

```text
torch.Size([8, 4, 256])
```

8 × 4 × 256 维的输出张量表明，每个 token ID 现在都被嵌入为 256 维向量。

对 GPT 模型的绝对嵌入方案，只需再创建一个与 `token_embedding_layer` 嵌入维度相同的嵌入层：

```python
context_length = max_length
pos_embedding_layer = torch.nn.Embedding(context_length, output_dim)
pos_embeddings = pos_embedding_layer(torch.arange(context_length))
print(pos_embeddings.shape)
input_embeddings = token_embeddings + pos_embeddings
print(input_embeddings.shape)
```

`pos_embeddings` 的输入通常是一个占位向量 `torch.arange(context_length)`，即 0, 1, …, 最大输入长度 − 1 的序列。`context_length` 表示 LLM 支持的输入大小；这里取与输入文本最大长度相同。实践中输入文本可能超过支持的上下文长度，此时必须截断文本。

打印语句输出 `torch.Size([4, 256])`。可以看到位置嵌入张量由 4 个 256 维向量组成。现在可以直接把它们加到 token 嵌入上：PyTorch 会把 4 × 256 维的 `pos_embeddings` 张量广播加到 8 个批次中每一个 4 × 256 维的 token 嵌入张量上。

打印输出为：

```text
torch.Size([8, 4, 256])
```

![图 2.18](/figures/ch02/figure-2-18.png)

> **图 2.18** 位置嵌入被加到 token 嵌入向量上，构成 LLM 的输入嵌入。位置向量与原始 token 嵌入具有相同维度。为简化，图中 token 嵌入的值取 1。

我们创建的 `input_embeddings` 如图 2.19 所示，就是可交给 LLM 主体模块处理的嵌入输入样本；下一章开始实现这些模块。

![图 2.19](/figures/ch02/figure-2-19.png)

> **图 2.19** 作为输入处理流水线的一部分，输入文本先被拆成单个 token，再通过词表转换为 token ID；token ID 转为嵌入向量后，再叠加尺寸相当的位置嵌入，得到输入嵌入，供 LLM 主体层使用。

## 小结

- LLM 无法处理原始文本，因此文本数据必须转换为称为嵌入的数值向量。嵌入把离散数据（如词或图像）映射到连续向量空间，使其与神经网络运算兼容。
- 第一步是把原始文本拆成 token，即词或字符；随后把 token 转换为整数表示，称为 token ID。
- 可以添加 `<|unk|>`、`<|endoftext|>` 等特殊 token，增强模型对上下文的理解，处理未知词或标记不相关文本之间的边界。
- GPT-2、GPT-3 等 LLM 使用的字节对编码（BPE）分词器，能把未知词拆成子词单元或单个字符，从而高效处理它们。
- 我们在分词后的数据上使用滑动窗口方法，生成训练 LLM 所需的输入—目标对。
- PyTorch 中的嵌入层起到查表作用，检索与 token ID 对应的向量；所得嵌入向量为 token 提供连续表示，这对训练 LLM 这类深度学习模型至关重要。
- token 嵌入为每个 token 提供一致的向量表示，但不含 token 在序列中的位置信息。为弥补这一点，主要有绝对与相对两类位置嵌入；OpenAI 的 GPT 模型使用绝对位置嵌入，将其加到 token 嵌入向量上，并在模型训练过程中一起优化。
