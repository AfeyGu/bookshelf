# 第 3 章 编写注意力机制

到这里，你已经知道如何为训练 LLM 准备输入文本：把文本拆成单个词或子词 token，再编码为 LLM 使用的向量表示（嵌入）。

接下来，我们将考察 LLM 架构本身的核心组成部分——注意力机制，如图 3.1 所示。我们会先从机制层面单独、细致地剖析注意力机制，然后把围绕自注意力机制的其余 LLM 部件代码补全，让整个模型真正跑起来、能够生成文本。

### 本章内容

- 在神经网络中使用注意力机制的原因
- 从基础自注意力框架，逐步进阶到增强版自注意力机制
- 使 LLM 能够逐 token 生成文本的因果注意力模块
- 用 dropout 随机遮蔽部分注意力权重以减轻过拟合
- 将多个因果注意力模块堆叠为多头注意力模块

我们将实现四种不同的注意力机制变体，如图 3.2 所示。这些变体层层递进，目标是得到一个紧凑、高效的多头注意力实现，随后即可把它接入下一章要编写的 LLM 架构中。

![图 3.1](/figures/ch03/figure-3-1.png)

> **图 3.1** 编写 LLM 的三个主要阶段。本章聚焦阶段 1 的第 2 步：实现注意力机制，它是 LLM 架构不可或缺的组成部分。

![图 3.2](/figures/ch03/figure-3-2.png)

> **图 3.2** 本章将要编写的不同注意力机制：先从自注意力的简化版本入手，再加入可训练权重；因果注意力为自注意力添加掩码，使 LLM 能逐词生成；最后，多头注意力把注意力机制组织为多个头，让模型并行捕捉输入数据的不同方面。

## 3.1 长序列建模的问题

在深入 LLM 核心的自注意力机制之前，先看看不含注意力机制的前 LLM 架构存在什么问题。假设我们要开发一个语言翻译模型，把文本从一种语言翻译成另一种语言。如图 3.3 所示，由于源语言和目标语言的语法结构不同，我们无法简单地逐词翻译。

为解决这个问题，通常使用带有两个子模块（编码器与解码器）的深度神经网络。编码器先读取并处理整段文本，解码器随后产出译文。

在 Transformer 出现之前，循环神经网络（Recurrent Neural Network，RNN）是机器翻译中最流行的编码器—解码器架构。RNN 是一类把上一步输出作为当前步输入的神经网络，因此非常适合文本这类序列数据。如果你不熟悉 RNN，不必担心——理解这里的讨论不需要掌握 RNN 的细节；我们更关注编码器—解码器这套设置的整体概念。

![图 3.3](/figures/ch03/figure-3-3.png)

> **图 3.3** 把文本从一种语言翻译成另一种语言（例如德语到英语）时，不能只做逐词翻译，而需要上下文理解与语法对齐。

在编码器—解码器 RNN 中，输入文本被送入编码器，由它按顺序处理。编码器每一步都更新隐藏状态（隐藏层中的内部值），试图在最终隐藏状态中捕捉整个输入句子的含义，如图 3.4 所示。解码器随后以这个最终隐藏状态为起点，逐词生成译句；它每一步也会更新自己的隐藏状态，该状态应携带预测下一个词所需的上下文。

我们不必了解这些编码器—解码器 RNN 的内部细节，关键思想在于：编码器把整段输入文本处理成一个隐藏状态（记忆单元），解码器再接收这个隐藏状态产出输出。你可以把这个隐藏状态看作第 2 章讨论过的嵌入向量。

编码器—解码器 RNN 的最大局限是：在解码阶段，RNN 无法直接访问编码器早期的隐藏状态。因此它只能依赖当前隐藏状态来承载全部相关信息。这会导致上下文丢失，尤其在依赖关系跨越较长距离的复杂句子中。

![图 3.4](/figures/ch03/figure-3-4.png)

> **图 3.4** Transformer 出现之前，编码器—解码器 RNN 是机器翻译的流行选择。编码器接收源语言 token 序列，其隐藏状态（中间的神经网络层）编码整个输入序列的压缩表示；解码器随后利用当前隐藏状态逐 token 开始翻译。

幸运的是，构建 LLM 并不需要理解 RNN。只需记住：编码器—解码器 RNN 存在这样一个缺陷，正是它催生了注意力机制的设计。

## 3.2 用注意力捕捉数据依赖关系

虽然 RNN 翻译短句尚可，但处理较长文本时表现不佳，因为它无法直接访问输入中较早的词。这一路线的一个主要缺点是：RNN 必须把编码后的整段输入塞进单个隐藏状态，再交给解码器（图 3.4）。

因此，研究者于 2014 年提出了用于 RNN 的 Bahdanau 注意力机制（以相关论文第一作者命名，更多信息见附录 B）：它改造了编码器—解码器 RNN，使解码器在每个解码步骤都能有选择地访问输入序列的不同部分，如图 3.5 所示。

有趣的是，仅仅三年后，研究者发现构建自然语言处理用的深度神经网络并不需要 RNN 架构，于是提出了第 1 章讨论的原始 Transformer 架构，其中包含受 Bahdanau 注意力启发的自注意力机制。

**自注意力**（self-attention）是这样一种机制：在计算序列表示时，输入序列中的每个位置都可以考量同序列中所有其他位置的相关性，即「关注」（attend to）它们。自注意力是 GPT 系列等基于 Transformer 的当代 LLM 的关键组件。

本章聚焦于编写和理解 GPT 类模型所用的这种自注意力机制，如图 3.6 所示；下一章再编写 LLM 的其余部分。

![图 3.5](/figures/ch03/figure-3-5.png)

> **图 3.5** 借助注意力机制，网络中负责生成文本的解码器部分可以有选择地访问所有输入 token：对于某个待生成的输出 token，某些输入 token 比其他更重要。重要性由注意力权重决定，后面我们会计算它。注意，此图展示的是注意力的一般思想，并未刻画 Bahdanau 机制的精确实现（该 RNN 方法超出本书范围）。

![图 3.6](/figures/ch03/figure-3-6.png)

> **图 3.6** 自注意力是 Transformer 中用于计算更高效输入表示的机制：让序列中每个位置与同序列中所有其他位置交互并权衡其重要性。本章将从零编写这一自注意力机制，下一章再补全 GPT 类 LLM 的其余部分。

## 3.3 用自注意力关注输入的不同部分

现在来剖析自注意力机制的内部工作原理，并学习如何从零编写它。自注意力是每一个基于 Transformer 架构的 LLM 的基石。这个主题可能确实需要你投入大量专注力（并非双关），但一旦掌握其基本原理，你就攻克了本书乃至 LLM 实现中最棘手的部分之一。

由于自注意力看起来可能很复杂，尤其是第一次接触时，我们先考察它的简化版本，再实现 LLM 中带可训练权重的自注意力机制。

### 3.3.1 不含可训练权重的简单自注意力

我们先实现一个不含任何可训练权重的简化版自注意力，如图 3.7 所示。目的是在加入可训练权重之前，先讲清自注意力中的几个关键概念。

> **自注意力中的「自」** 在自注意力中，「自」指该机制通过关联**单个输入序列**内部的不同位置来计算注意力权重的能力：它评估并学习输入自身各部分之间的关系与依赖，例如句子中的词或图像中的像素。这与传统注意力机制形成对比——传统注意力关注**两个不同序列**元素之间的关系，例如序列到序列模型中输入序列与输出序列之间的注意力（如图 3.5 的例子）。

![图 3.7](/figures/ch03/figure-3-7.png)

> **图 3.7** 自注意力的目标是为每个输入元素计算一个上下文向量，综合来自所有其他输入元素的信息。此例计算上下文向量 $z^{(2)}$：每个输入元素对 $z^{(2)}$ 的重要性由注意力权重 $\alpha_{21}$ 到 $\alpha_{2T}$ 决定。计算 $z^{(2)}$ 时，注意力权重是相对于输入元素 $x^{(2)}$ 与所有其他输入计算的。

图 3.7 展示了一个输入序列 $x$，由 $x^{(1)}$ 到 $x^{(T)}$ 共 $T$ 个元素组成，通常表示已经转换为 token 嵌入的文本（如一个句子）。例如输入文本「Your journey starts with one step.」中，每个元素（如 $x^{(1)}$）对应一个 $d$ 维嵌入向量，表示特定 token（如「Your」）。图 3.7 把这些输入向量画成三维嵌入。

在自注意力中，我们的目标是为输入序列中每个元素 $x^{(i)}$ 计算上下文向量 $z^{(i)}$。上下文向量可以理解为一种「增强后的嵌入向量」。

以第二个输入元素 $x^{(2)}$（对应 token「journey」）及其对应的上下文向量 $z^{(2)}$（图 3.7 底部）为例：这个增强的上下文向量 $z^{(2)}$ 是包含 $x^{(2)}$ 与所有其他输入元素 $x^{(1)}$ 到 $x^{(T)}$ 信息的嵌入。

上下文向量在自注意力中起关键作用：它们的目的是通过纳入序列中所有其他元素的信息，为输入序列（如句子）中每个元素构造更丰富的表示（图 3.7）。这对 LLM 至关重要——LLM 需要理解句中词与词之间的关系和相关性。后面我们会加入可训练权重，帮助 LLM 学会构造与生成下一个 token 相关的上下文向量。但首先，我们一步一步实现简化版自注意力，计算这些权重及由此得到的上下文向量。

考虑如下已嵌入为三维向量的输入句子（见第 2 章）。这里特意选用较小的嵌入维度，以免在页面上换行：

```python
import torch
inputs = torch.tensor(
    [[0.43, 0.15, 0.89],  # Your     (x^1)
     [0.55, 0.87, 0.66],  # journey  (x^2)
     [0.57, 0.85, 0.64],  # starts   (x^3)
     [0.22, 0.58, 0.33],  # with     (x^4)
     [0.77, 0.25, 0.10],  # one      (x^5)
     [0.05, 0.80, 0.55]]  # step     (x^6)
)
```

实现自注意力的第一步，是计算中间值 $\omega$，即**注意力分数**（attention scores），如图 3.8 所示。由于版面限制，图中对 `inputs` 张量的值作了截断，例如 0.87 显示为 0.8；在这种截断表示下，「journey」和「starts」的嵌入可能碰巧看起来很相似。

图 3.8 展示了如何计算查询 token 与每个输入 token 之间的中间注意力分数：用查询 $x^{(2)}$ 与其余每个输入 token 做点积：

```python
query = inputs[1]  # 第二个输入 token 作为查询
attn_scores_2 = torch.empty(inputs.shape[0])
for i, x_i in enumerate(inputs):
    attn_scores_2[i] = torch.dot(x_i, query)
print(attn_scores_2)
```

算出的注意力分数为：

```text
tensor([0.9544, 1.4950, 1.4754, 0.8434, 0.7070, 1.0865])
```

> **理解点积** 点积本质上是把两个向量按元素相乘再求和的简洁写法，如下所示：
> ```python
> res = 0.0
> for idx, x_i in enumerate(inputs[0]):
>     res += x_i * query[idx]
> print(res, torch.dot(inputs[0], query))
> ```
> 输出确认按元素相乘求和的结果与点积一致：`tensor(0.9544) tensor(0.9544)`。
>
> 除了把点积看成把两个向量合成一个标量的数学工具，它还是一种相似度度量：量化两个向量方向的一致程度——点积越大，说明向量越对齐、越相似。在自注意力中，点积决定序列中每个元素对其他元素的关注程度：点积越高，两个元素的相似度与注意力分数就越高。

![图 3.8](/figures/ch03/figure-3-8.png)

> **图 3.8** 目标是演示以第二个输入元素 $x^{(2)}$ 作为查询来计算上下文向量 $z^{(2)}$。此图展示第一个中间步骤：通过点积计算查询 $x^{(2)}$ 与所有其他输入元素之间的注意力分数 $\omega$。（为减少视觉杂乱，数字截断到小数点后一位。）

下一步（图 3.9），我们把前面算出的每个注意力分数归一化。归一化的主要目标是得到总和为 1 的注意力权重；这是一项便于解释、并有助于保持 LLM 训练稳定性的惯例。一种直接的归一化方法是：

```python
attn_weights_2_tmp = attn_scores_2 / attn_scores_2.sum()
print("Attention weights:", attn_weights_2_tmp)
print("Sum:", attn_weights_2_tmp.sum())
```

如输出所示，注意力权重之和现在为 1：

```text
Attention weights: tensor([0.1455, 0.2278, 0.2249, 0.1285, 0.1077, 0.1656])
Sum: tensor(1.0000)
```

![图 3.9](/figures/ch03/figure-3-9.png)

> **图 3.9** 计算相对于输入查询 $x^{(2)}$ 的注意力分数 $\omega_{21}$ 到 $\omega_{2T}$ 之后，下一步是通过归一化这些分数得到注意力权重 $\alpha_{21}$ 到 $\alpha_{2T}$。

实践中更常见、也更推荐使用 **softmax** 函数做归一化：它更善于处理极端值，并在训练时提供更友好的梯度性质。下面是 softmax 的基本实现：

```python
def softmax_naive(x):
    return torch.exp(x) / torch.exp(x).sum(dim=0)

attn_weights_2_naive = softmax_naive(attn_scores_2)
print("Attention weights:", attn_weights_2_naive)
print("Sum:", attn_weights_2_naive.sum())
```

输出显示 softmax 同样达到目标，把注意力权重归一化为和为 1：

```text
Attention weights: tensor([0.1385, 0.2379, 0.2333, 0.1240, 0.1082, 0.1581])
Sum: tensor(1.)
```

此外，softmax 保证注意力权重始终为正，从而可以把输出解释为概率或相对重要性——权重越高，重要性越大。

注意这个朴素实现 `softmax_naive` 在输入值很大或很小时可能遇到数值不稳定（溢出或下溢）。因此实践中建议使用 PyTorch 的 softmax 实现，它针对性能做了充分优化：

```python
attn_weights_2 = torch.softmax(attn_scores_2, dim=0)
print("Attention weights:", attn_weights_2)
print("Sum:", attn_weights_2.sum())
```

结果与之前的 `softmax_naive` 相同：

```text
Attention weights: tensor([0.1385, 0.2379, 0.2333, 0.1240, 0.1082, 0.1581])
Sum: tensor(1.)
```

现在已得到归一化注意力权重，可以进行最后一步（图 3.10）：把嵌入后的输入 token $x^{(i)}$ 与相应注意力权重相乘再求和，得到上下文向量 $z^{(2)}$。也就是说，$z^{(2)}$ 是所有输入向量按对应注意力权重加权求和的结果：

```python
query = inputs[1]
context_vec_2 = torch.zeros(query.shape)
for i, x_i in enumerate(inputs):
    context_vec_2 += attn_weights_2[i] * x_i
print(context_vec_2)
```

计算结果为：

```text
tensor([0.4419, 0.6515, 0.5683])
```

![图 3.10](/figures/ch03/figure-3-10.png)

> **图 3.10** 在算出并归一化注意力分数、得到查询 $x^{(2)}$ 的注意力权重之后，最后一步是计算上下文向量 $z^{(2)}$：把所有输入向量 $x^{(1)}$ 到 $x^{(T)}$ 按注意力权重加权组合。

### 3.3.2 为所有输入 token 计算注意力权重

目前我们只计算了输入 2 的注意力权重与上下文向量（图 3.11 高亮行）。现在把这一计算推广到所有输入。

![图 3.11](/figures/ch03/figure-3-11.png)

> **图 3.11** 高亮行显示以第二个输入元素作为查询时的注意力权重。现在把该计算推广，得到其余所有注意力权重。（注意图中数字截断到小数点后两位以减少视觉杂乱；每行数值之和应为 1.0 即 100%。）

我们沿用与之前相同的三个步骤（见图 3.12），只在代码上稍作修改，以同时计算所有上下文向量，而不只是第二个 $z^{(2)}$：

```python
attn_scores = torch.empty(6, 6)
for i, x_i in enumerate(inputs):
    for j, x_j in enumerate(inputs):
        attn_scores[i, j] = torch.dot(x_i, x_j)
print(attn_scores)
```

得到的注意力分数如下：

```text
tensor([[0.9995, 0.9544, 0.9422, 0.4753, 0.4576, 0.6310],
        [0.9544, 1.4950, 1.4754, 0.8434, 0.7070, 1.0865],
        [0.9422, 1.4754, 1.4570, 0.8296, 0.7154, 1.0605],
        [0.4753, 0.8434, 0.8296, 0.4937, 0.3474, 0.6565],
        [0.4576, 0.7070, 0.7154, 0.3474, 0.6654, 0.2935],
        [0.6310, 1.0865, 1.0605, 0.6565, 0.2935, 0.9450]])
```

张量中每个元素表示每一对输入之间的注意力分数，如图 3.11 所示。注意图中数值是归一化后的，因此与上面未归一化的注意力分数不同；归一化稍后处理。

计算上述注意力分数张量时我们用了 Python 的 `for` 循环，但循环通常较慢；用矩阵乘法可以得到完全相同的结果：

```python
attn_scores = inputs @ inputs.T
print(attn_scores)
```

可以直观确认结果与之前一致（即上面的张量）。

![图 3.12](/figures/ch03/figure-3-12.png)

> **图 3.12** 步骤 1：把注意力分数计算为各输入之间的点积；步骤 2：对注意力分数归一化得到注意力权重；步骤 3：对输入加权求和得到上下文向量。

在步骤 2 中，我们对每一行归一化，使每行数值之和为 1：

```python
attn_weights = torch.softmax(attn_scores, dim=-1)
print(attn_weights)
```

返回如下注意力权重张量，与图 3.10 中的数值一致：

```text
tensor([[0.2098, 0.2006, 0.1981, 0.1242, 0.1220, 0.1452],
        [0.1385, 0.2379, 0.2333, 0.1240, 0.1082, 0.1581],
        [0.1390, 0.2369, 0.2326, 0.1242, 0.1108, 0.1565],
        [0.1435, 0.2074, 0.2046, 0.1462, 0.1263, 0.1720],
        [0.1526, 0.1958, 0.1975, 0.1367, 0.1879, 0.1295],
        [0.1385, 0.2184, 0.2128, 0.1420, 0.0988, 0.1896]])
```

在 PyTorch 中，`torch.softmax` 等函数的 `dim` 参数指定沿输入张量的哪个维度计算。设置 `dim=-1` 表示沿 `attn_scores` 的最后一个维度归一化；若 `attn_scores` 是二维张量（形状为 `[行, 列]`），就沿列方向归一化，使每行数值之和为 1。

我们可以验证各行确实都和为 1：

```python
row_2_sum = sum([0.1385, 0.2379, 0.2333, 0.1240, 0.1082, 0.1581])
print("Row 2 sum:", row_2_sum)
print("All row sums:", attn_weights.sum(dim=-1))
```

结果为：

```text
Row 2 sum: 1.0
All row sums: tensor([1.0000, 1.0000, 1.0000, 1.0000, 1.0000, 1.0000])
```

在图 3.12 的第三步（最后一步），用这些注意力权重通过矩阵乘法计算所有上下文向量：

```python
all_context_vecs = attn_weights @ inputs
print(all_context_vecs)
```

输出张量中每一行都是一个三维上下文向量：

```text
tensor([[0.4421, 0.5931, 0.5790],
        [0.4419, 0.6515, 0.5683],
        [0.4431, 0.6496, 0.5671],
        [0.4304, 0.6298, 0.5510],
        [0.4671, 0.5910, 0.5266],
        [0.4177, 0.6503, 0.5645]])
```

通过与 3.3.1 节计算的 $z^{(2)}$ 对比，可核验代码是否正确：

```python
print("Previous 2nd context vector:", context_vec_2)
```

结果为：

```text
Previous 2nd context vector: tensor([0.4419, 0.6515, 0.5683])
```

可以看到，先前计算的 `context_vec_2` 与上面张量的第二行完全一致。

简单自注意力机制的代码讲解到此结束。接下来加入可训练权重，使 LLM 能从数据中学习并提升在特定任务上的表现。

## 3.4 实现带可训练权重的自注意力

下一步实现原始 Transformer 架构、GPT 模型以及大多数流行 LLM 所使用的自注意力机制，它也叫**缩放点积注意力**（scaled dot-product attention）。图 3.13 展示了该机制在 LLM 实现全局中的位置。

![图 3.13](/figures/ch03/figure-3-13.png)

> **图 3.13** 此前我们编写了简化注意力机制以理解其基本原理；现在为它加入可训练权重，后续再通过因果掩码与多头扩展这一自注意力机制。

如图 3.13 所示，带可训练权重的自注意力建立在前面的概念之上：我们仍要把上下文向量计算为针对特定输入元素的输入向量加权和。与前面编写的基础自注意力相比，只有几处细微差别。

最显著的差别是引入了在模型训练中更新的权重矩阵。这些可训练权重矩阵至关重要，它们使模型（确切地说是模型内部的注意力模块）能够学会产出「好」的上下文向量。（我们将在第 5 章训练 LLM。）

分两个小节来处理这一自注意力机制：首先像之前一样逐步编写代码；随后把代码组织成一个紧凑的 Python 类，便于导入 LLM 架构。

### 3.4.1 逐步计算注意力权重

我们通过引入三个可训练权重矩阵 $W_q$、$W_k$、$W_v$ 来逐步实现自注意力。这三个矩阵分别把嵌入后的输入 token $x^{(i)}$ 投影为**查询**（query）、**键**（key）和**值**（value）向量，如图 3.14 所示。

前面计算简化注意力权重以得到 $z^{(2)}$ 时，我们把第二个输入元素 $x^{(2)}$ 定义为查询，随后推广到为「Your journey starts with one step.」这个六词输入句计算所有上下文向量 $z^{(1)} \dots z^{(T)}$。

![图 3.14](/figures/ch03/figure-3-14.png)

> **图 3.14** 在带可训练权重矩阵的自注意力第一步中，我们为输入元素 $x$ 计算查询 $q$、键 $k$、值 $v$ 向量。与前面各节类似，指定第二个输入 $x^{(2)}$ 作为查询输入：查询向量 $q^{(2)}$ 由输入 $x^{(2)}$ 与权重矩阵 $W_q$ 相乘得到；类似地，通过 $W_k$、$W_v$ 的矩阵乘法得到键和值向量。

类似地，这里也先只计算一个上下文向量 $z^{(2)}$ 作演示，随后修改代码以计算所有上下文向量。

先定义几个变量：

```python
x_2 = inputs[1]       # 第二个输入元素
d_in = inputs.shape[1]  # 输入嵌入维度 d=3
d_out = 2             # 输出嵌入维度
torch.manual_seed(123)
W_query = torch.nn.Parameter(torch.rand(d_in, d_out), requires_grad=False)
W_key = torch.nn.Parameter(torch.rand(d_in, d_out), requires_grad=False)
W_value = torch.nn.Parameter(torch.rand(d_in, d_out), requires_grad=False)
```

注意在 GPT 类模型中，输入与输出维度通常相同；但为便于看清计算过程，这里使用不同的输入（$d_{in}=3$）与输出（$d_{out}=2$）维度。我们设置 `requires_grad=False` 以减少输出杂乱；若要用于模型训练，应设为 `True` 以便在训练中更新这些矩阵。

接下来计算查询、键、值向量：

```python
query_2 = x_2 @ W_query
key_2 = x_2 @ W_key
value_2 = x_2 @ W_value
print(query_2)
```

因为通过 `d_out` 把相应权重矩阵的列数设为 2，查询的输出是一个二维向量：

```text
tensor([0.4306, 1.4551])
```

> **权重参数 vs. 注意力权重** 权重矩阵 $W$ 中的「权重」是「权重参数」（weight parameters）的简称，指神经网络在训练中被优化的值，不要与「注意力权重」混淆。如前所述，注意力权重决定一个上下文向量在多大程度上依赖输入的不同部分（即网络对输入各部分的关注程度）。简言之，权重参数是定义网络连接的基本可学习系数，而注意力权重是动态的、依赖具体上下文的值。

尽管眼下临时目标只是计算一个上下文向量 $z^{(2)}$，我们仍需要所有输入元素的键和值向量，因为它们参与计算相对于查询 $q^{(2)}$ 的注意力权重（见图 3.14）。通过矩阵乘法得到所有键和值：

```python
keys = inputs @ W_key
values = inputs @ W_value
print("keys.shape:", keys.shape)
print("values.shape:", values.shape)
```

从输出可知，我们成功把 6 个输入 token 从三维嵌入空间投影到了二维嵌入空间：

```text
keys.shape: torch.Size([6, 2])
values.shape: torch.Size([6, 2])
```

第二步是计算注意力分数，如图 3.15 所示。先计算注意力分数 $\omega_{22}$（记住 Python 从 0 开始索引，所以 `keys[1]` 是第二个输入的键）：

```python
keys_2 = keys[1]
attn_score_22 = query_2.dot(keys_2)
print(attn_score_22)
```

未归一化的注意力分数结果为：

```text
tensor(1.8524)
```

![图 3.15](/figures/ch03/figure-3-15.png)

> **图 3.15** 注意力分数的计算与 3.3 节简化自注意力中的点积计算类似；新之处在于，我们不再直接计算输入元素之间的点积，而是使用经各自权重矩阵变换输入后得到的查询与键来计算。

同样可用矩阵乘法把这一计算推广到所有注意力分数：

```python
attn_scores_2 = query_2 @ keys.T
print(attn_scores_2)
```

快速核验：输出中的第二个元素与前面算出的 `attn_score_22` 一致：

```text
tensor([1.2705, 1.8524, 1.8111, 1.0795, 0.5577, 1.5440])
```

现在要从注意力分数得到注意力权重，如图 3.16 所示：先对注意力分数缩放，再使用 softmax。这里缩放方式是除以**键的嵌入维度的平方根**（开平方在数学上等同于 0.5 次方）：

```python
d_k = keys.shape[-1]
attn_weights_2 = torch.softmax(attn_scores_2 / d_k**0.5, dim=-1)
print(attn_weights_2)
```

得到的注意力权重为：

```text
tensor([0.1500, 0.2264, 0.2199, 0.1311, 0.0906, 0.1820])
```

> **缩放点积注意力的原理** 按嵌入维度归一化，是为了避免梯度过小、改善训练表现。例如当嵌入维度增大（GPT 类 LLM 中通常大于 1,000）时，大点积经 softmax 后可能导致反向传播梯度非常小：点积越大，softmax 越像阶跃函数，梯度趋近于零，从而大幅拖慢学习甚至令训练停滞。按嵌入维度的平方根缩放，正是这种自注意力被称为「缩放点积注意力」的原因。

![图 3.16](/figures/ch03/figure-3-16.png)

> **图 3.16** 算出注意力分数 $\omega$ 后，下一步是用 softmax 函数归一化这些分数，得到注意力权重 $\alpha$。

最后一步是计算上下文向量，如图 3.17 所示。与 3.3 节把输入向量加权求和类似，现在改为对**值向量**加权求和：注意力权重作为权重因子，衡量各值向量的相对重要性。同样可用矩阵乘法一步得到输出：

```python
context_vec_2 = attn_weights_2 @ values
print(context_vec_2)
```

结果向量内容为：

```text
tensor([0.3061, 0.8210])
```

![图 3.17](/figures/ch03/figure-3-17.png)

> **图 3.17** 自注意力计算的最后一步：通过注意力权重把所有值向量组合起来，得到上下文向量。

至此我们只计算了单个上下文向量 $z^{(2)}$。接下来把代码推广，计算输入序列中所有上下文向量 $z^{(1)}$ 到 $z^{(T)}$。

### 3.4.2 紧凑的自注意力 Python 类

前面为计算自注意力输出经历了许多步骤，主要是为了逐步讲解。实践中，考虑到下一章要实现的 LLM，把这些代码组织成一个 Python 类会更有用，如清单 3.1 所示。

> **查询、键、值的类比** 查询（query）类似数据库检索中的查询条件：代表模型当前聚焦或试图理解的对象（如句子中的某个词或 token），用来探测输入序列的其他部分，决定该给予多少关注。键（key）类似数据库中用于索引与搜索的键：输入序列中每个元素都有一个对应键，用来与查询匹配。值（value）类似键值对中的值：代表输入元素的实际内容或表示。当模型确定哪些键（也就是输入的哪些部分）与查询最相关后，便取出相应的值。

清单 3.1 紧凑的自注意力类：

```python
import torch.nn as nn

class SelfAttention_v1(nn.Module):
    def __init__(self, d_in, d_out):
        super().__init__()
        self.W_query = nn.Parameter(torch.rand(d_in, d_out))
        self.W_key = nn.Parameter(torch.rand(d_in, d_out))
        self.W_value = nn.Parameter(torch.rand(d_in, d_out))

    def forward(self, x):
        keys = x @ self.W_key
        queries = x @ self.W_query
        values = x @ self.W_value
        attn_scores = queries @ keys.T  # omega
        attn_weights = torch.softmax(
            attn_scores / keys.shape[-1]**0.5, dim=-1
        )
        context_vec = attn_weights @ values
        return context_vec
```

可以这样使用这个类：

```python
torch.manual_seed(123)
sa_v1 = SelfAttention_v1(d_in, d_out)
print(sa_v1(inputs))
```

输出为：

```text
tensor([[0.2996, 0.8053],
        [0.3061, 0.8210],
        [0.3058, 0.8203],
        [0.2948, 0.7939],
        [0.2927, 0.7891],
        [0.2990, 0.8040]], grad_fn=<MmBackward0>)
```

在这段 PyTorch 代码中，`SelfAttention_v1` 继承自 `nn.Module`——PyTorch 模型的基础构件，提供创建与管理模型层所需的功能。`__init__` 方法初始化查询、键、值的可训练权重矩阵（`W_query`、`W_key`、`W_value`），各自把输入维度 `d_in` 变换为输出维度 `d_out`。在前向传播（`forward` 方法）中，用查询与键相乘得到注意力分数，经 softmax 归一化，最后用归一化后的分数对值加权，得到上下文向量。

由于 `inputs` 包含 6 个嵌入向量，输出是一个存储 6 个上下文向量的矩阵。快速核验：第二行 `[0.3061, 0.8210]` 与上一节 `context_vec_2` 的内容一致。图 3.18 总结了刚实现的自注意力机制。

![图 3.18](/figures/ch03/figure-3-18.png)

> **图 3.18** 自注意力涉及可训练权重矩阵 $W_q$、$W_k$、$W_v$，它们把输入数据分别变换为查询、键、值。基于得到的查询 $Q$ 与键 $K$ 计算注意力权重矩阵，再用注意力权重与值 $V$ 计算上下文向量 $Z$。为视觉清晰，这里聚焦含 $n$ 个 token 的单条输入而非批次；因此三维输入张量简化为二维矩阵，便于直观理解。为与后续图示保持一致，注意力矩阵中的数值并非真实注意力权重。（数字截断到小数点后两位；每行之和应为 1.0 即 100%。）

自注意力包含可训练权重矩阵 $W_q$、$W_k$、$W_v$，它们把输入数据分别转换为查询、键和值——这是注意力机制的关键组件。随着训练中接触更多数据，模型会调整这些可训练权重，我们将在后续章节中看到。

我们还可以通过使用 PyTorch 的 `nn.Linear` 层进一步改进 `SelfAttention_v1`：在禁用偏置单元时，它实际上执行的正是矩阵乘法。而且，相比手工实现 `nn.Parameter(torch.rand(...))`，`nn.Linear` 还有一个显著优点：它采用经过优化的权重初始化方案，有助于更稳定、更有效地训练模型。

清单 3.2 使用 PyTorch Linear 层的自注意力类：

```python
class SelfAttention_v2(nn.Module):
    def __init__(self, d_in, d_out, qkv_bias=False):
        super().__init__()
        self.W_query = nn.Linear(d_in, d_out, bias=qkv_bias)
        self.W_key = nn.Linear(d_in, d_out, bias=qkv_bias)
        self.W_value = nn.Linear(d_in, d_out, bias=qkv_bias)

    def forward(self, x):
        keys = self.W_key(x)
        queries = self.W_query(x)
        values = self.W_value(x)
        attn_scores = queries @ keys.T
        attn_weights = torch.softmax(
            attn_scores / keys.shape[-1]**0.5, dim=-1
        )
        context_vec = attn_weights @ values
        return context_vec
```

`SelfAttention_v2` 的用法与 `SelfAttention_v1` 类似：

```python
torch.manual_seed(789)
sa_v2 = SelfAttention_v2(d_in, d_out)
print(sa_v2(inputs))
```

输出为：

```text
tensor([[-0.0739,  0.0713],
        [-0.0748,  0.0703],
        [-0.0749,  0.0702],
        [-0.0760,  0.0685],
        [-0.0763,  0.0679],
        [-0.0754,  0.0693]], grad_fn=<MmBackward0>)
```

注意 `SelfAttention_v1` 与 `SelfAttention_v2` 的输出不同，因为 `nn.Linear` 使用了更精细的权重初始化方案，二者初始权重不同。

> **练习 3.1 比较 SelfAttention_v1 与 SelfAttention_v2**
> `SelfAttention_v2` 中的 `nn.Linear` 与 `SelfAttention_v1` 中的 `nn.Parameter(torch.rand(d_in, d_out))` 采用不同的权重初始化方案，导致两者结果不同。为检验两种实现除此之外是否等价，可以把 `SelfAttention_v2` 对象的权重矩阵转移给 `SelfAttention_v1`，使二者产出相同结果。任务：正确地把一个 `SelfAttention_v2` 实例的权重赋给一个 `SelfAttention_v1` 实例。提示：`nn.Linear` 以转置形式存储权重矩阵。赋值完成后，应观察到两个实例输出一致。

接下来对自注意力机制做增强，重点是加入**因果**（causal）与**多头**（multi-head）要素。因果方面要修改注意力机制，防止模型访问序列中的未来信息——这对语言建模至关重要，因为每个词的预测只应依赖之前的词。多头方面则把注意力机制拆分成多个「头」，每个头学习数据的不同方面，使模型能同时关注不同位置上不同表示子空间的信息，从而提升在复杂任务上的表现。

## 3.5 用因果注意力隐藏未来词

对许多 LLM 任务，我们希望自注意力机制在预测序列中下一个 token 时，只考虑出现在当前位置之前的 token。**因果注意力**（causal attention），又称**掩码注意力**（masked attention），是自注意力的一种特殊形式：在计算任意给定 token 的注意力分数时，它限制模型只考虑序列中先前和当前的输入。这与标准自注意力形成对比——后者允许一次性访问整个输入序列。

现在修改标准自注意力机制，构造因果注意力机制——这是后续章节开发 LLM 的关键。在 GPT 类 LLM 中，做法是对每个被处理的 token，把输入文本中位于它之后的未来 token 遮蔽掉，如图 3.19 所示：把对角线以上的注意力权重置零，再重新归一化未被遮蔽的权重，使每行之和为 1。稍后我们用代码实现这一遮蔽与归一化流程。

![图 3.19](/figures/ch03/figure-3-19.png)

> **图 3.19** 在因果注意力中，对角线以上的注意力权重被遮蔽，使 LLM 在用注意力权重计算上下文向量时无法访问未来 token。例如对第二行的「journey」一词，只保留它之前的词（「Your」）与当前位置（「journey」）的注意力权重。

### 3.5.1 施加因果注意力掩码

下一步在代码中实现因果注意力掩码。为得到图 3.20 所示的带掩码注意力权重，我们沿用上一节的注意力分数与权重来编写代码。

第一步，像之前一样用 softmax 计算注意力权重（为方便起见，复用上一节 `SelfAttention_v2` 对象的查询与键权重矩阵）：

```python
queries = sa_v2.W_query(inputs)
keys = sa_v2.W_key(inputs)
attn_scores = queries @ keys.T
attn_weights = torch.softmax(attn_scores / keys.shape[-1]**0.5, dim=-1)
print(attn_weights)
```

得到的注意力权重为：

```text
tensor([[0.1921, 0.1646, 0.1652, 0.1550, 0.1721, 0.1510],
        [0.2041, 0.1659, 0.1662, 0.1496, 0.1665, 0.1477],
        [0.2036, 0.1659, 0.1662, 0.1498, 0.1664, 0.1480],
        [0.1869, 0.1667, 0.1668, 0.1571, 0.1661, 0.1564],
        [0.1830, 0.1669, 0.1670, 0.1588, 0.1658, 0.1585],
        [0.1935, 0.1663, 0.1666, 0.1542, 0.1666, 0.1529]],
       grad_fn=<SoftmaxBackward0>)
```

![图 3.20](/figures/ch03/figure-3-20.png)

> **图 3.20** 在因果注意力中获得带掩码注意力权重矩阵的一种方法：先对注意力分数施加 softmax，把对角线以上元素置零，再对结果矩阵归一化。

第二步，用 PyTorch 的 `tril` 函数创建一个对角线以上元素为 0 的掩码：

```python
context_length = attn_scores.shape[0]
mask_simple = torch.tril(torch.ones(context_length, context_length))
print(mask_simple)
```

得到的掩码为：

```text
tensor([[1., 0., 0., 0., 0., 0.],
        [1., 1., 0., 0., 0., 0.],
        [1., 1., 1., 0., 0., 0.],
        [1., 1., 1., 1., 0., 0.],
        [1., 1., 1., 1., 1., 0.],
        [1., 1., 1., 1., 1., 1.]])
```

把这个掩码与注意力权重相乘，即可把对角线以上的值置零：

```python
masked_simple = attn_weights * mask_simple
print(masked_simple)
```

可以看到对角线以上元素成功置零：

```text
tensor([[0.1921, 0.0000, 0.0000, 0.0000, 0.0000, 0.0000],
        [0.2041, 0.1659, 0.0000, 0.0000, 0.0000, 0.0000],
        [0.2036, 0.1659, 0.1662, 0.0000, 0.0000, 0.0000],
        [0.1869, 0.1667, 0.1668, 0.1571, 0.0000, 0.0000],
        [0.1830, 0.1669, 0.1670, 0.1588, 0.1658, 0.0000],
        [0.1935, 0.1663, 0.1666, 0.1542, 0.1666, 0.1529]],
       grad_fn=<MulBackward0>)
```

第三步，重新归一化注意力权重，使每行再次和为 1：用每行元素除以该行之和：

```python
row_sums = masked_simple.sum(dim=-1, keepdim=True)
masked_simple_norm = masked_simple / row_sums
print(masked_simple_norm)
```

结果是对角线以上权重为零、且每行和为 1 的注意力权重矩阵：

```text
tensor([[1.0000, 0.0000, 0.0000, 0.0000, 0.0000, 0.0000],
        [0.5517, 0.4483, 0.0000, 0.0000, 0.0000, 0.0000],
        [0.3800, 0.3097, 0.3103, 0.0000, 0.0000, 0.0000],
        [0.2758, 0.2460, 0.2462, 0.2319, 0.0000, 0.0000],
        [0.2175, 0.1983, 0.1984, 0.1888, 0.1971, 0.0000],
        [0.1935, 0.1663, 0.1666, 0.1542, 0.1666, 0.1529]],
       grad_fn=<DivBackward0>)
```

> **信息泄漏？** 先施加掩码再重新归一化，乍看似乎未来 token（我们本想遮蔽的 token）仍可能通过参与 softmax 计算而影响当前 token。但关键在于：遮蔽后重新归一化，本质上是在更小的子集上重算 softmax（被遮蔽位置不再对 softmax 值有贡献）。softmax 数学上的优雅之处在于，尽管分母最初包含所有位置，遮蔽并重新归一化后，被遮蔽位置的影响被完全消除——它们没有以任何有意义的方式参与注意力得分。简单说，遮蔽与归一化之后的注意力权重分布，就如同从一开始就只在未遮蔽位置上计算一样，因此不会像担心的那样发生未来 token 的信息泄漏。

到这里本可以结束因果注意力的实现，但还能改进。利用 softmax 的一条数学性质，可以用更少步骤更高效地算出带掩码的注意力权重，如图 3.21 所示。

softmax 函数把输入转换为概率分布：当某一行出现负无穷（$-\infty$）时，softmax 将其视为零概率（数学上因为 $e^{-\infty} \to 0$）。因此可以先创建一个对角线以上为 1 的掩码，再把这些 1 替换为负无穷（`-inf`）：

```python
mask = torch.triu(torch.ones(context_length, context_length), diagonal=1)
masked = attn_scores.masked_fill(mask.bool(), -torch.inf)
print(masked)
```

得到的带掩码注意力分数为：

```text
tensor([[0.2899,   -inf,   -inf,   -inf,   -inf,   -inf],
        [0.4656, 0.1723,   -inf,   -inf,   -inf,   -inf],
        [0.4594, 0.1703, 0.1731,   -inf,   -inf,   -inf],
        [0.2642, 0.1024, 0.1036, 0.0186,   -inf,   -inf],
        [0.2183, 0.0874, 0.0882, 0.0177, 0.0786,   -inf],
        [0.3408, 0.1270, 0.1290, 0.0198, 0.1290, 0.0078]],
       grad_fn=<MaskedFillBackward0>)
```

现在只需对这些结果施加 softmax 即可，无需额外归一化：

```python
attn_weights = torch.softmax(masked / keys.shape[-1]**0.5, dim=1)
print(attn_weights)
```

从输出可见，每行之和为 1，且对角线以上全为 0：

```text
tensor([[1.0000, 0.0000, 0.0000, 0.0000, 0.0000, 0.0000],
        [0.5517, 0.4483, 0.0000, 0.0000, 0.0000, 0.0000],
        [0.3800, 0.3097, 0.3103, 0.0000, 0.0000, 0.0000],
        [0.2758, 0.2460, 0.2462, 0.2319, 0.0000, 0.0000],
        [0.2175, 0.1983, 0.1984, 0.1888, 0.1971, 0.0000],
        [0.1935, 0.1663, 0.1666, 0.1542, 0.1666, 0.1529]],
       grad_fn=<SoftmaxBackward0>)
```

![图 3.21](/figures/ch03/figure-3-21.png)

> **图 3.21** 在因果注意力中获得带掩码注意力权重矩阵的更高效做法：在施加 softmax **之前**，用负无穷值遮蔽注意力分数。

现在可以用修改后的注意力权重按 `context_vec = attn_weights @ values` 计算上下文向量（如 3.4 节）。不过，我们先介绍因果注意力机制的另一个小调整，它有助于在训练 LLM 时减轻过拟合。

### 3.5.2 用 dropout 遮蔽额外的注意力权重

深度学习中的 **dropout** 是一种在训练时随机忽略部分隐藏层单元的技术，相当于把它们「丢弃」。它通过防止模型过度依赖某一组特定隐藏单元来减轻过拟合。需要强调：dropout 只在训练阶段使用，训练完成后禁用。

在包括 GPT 在内的 Transformer 架构中，注意力机制里的 dropout 通常施加在两个时点之一：算出注意力权重之后，或把注意力权重应用到值向量之后。这里采用实践中更常见的做法——在计算注意力权重之后施加 dropout 掩码，如图 3.22 所示。

下面的例子使用 50% 的 dropout 率，即遮蔽一半注意力权重。（后面各章训练 GPT 模型时会使用更低的 dropout 率，如 0.1 或 0.2。）为简单起见，先对一个由 1 组成的 6 × 6 张量施加 PyTorch 的 dropout：

```python
torch.manual_seed(123)
dropout = torch.nn.Dropout(0.5)  # 选择 50% 的 dropout 率
example = torch.ones(6, 6)       # 创建全 1 矩阵
print(dropout(example))
```

可以看到约一半的值被置零：

```text
tensor([[2., 2., 0., 2., 2., 0.],
        [0., 0., 0., 2., 0., 2.],
        [2., 2., 2., 2., 0., 2.],
        [0., 2., 2., 0., 0., 2.],
        [0., 2., 0., 2., 0., 2.],
        [0., 2., 2., 2., 2., 0.]])
```

以 50% 的比率对注意力权重矩阵施加 dropout 时，矩阵中一半元素被随机置零；为补偿活跃元素的减少，其余元素会按 $1/0.5 = 2$ 放大。这一缩放至关重要：它维持注意力权重的整体平衡，确保训练与推理阶段注意力的平均影响保持一致。

现在把 dropout 直接施加到注意力权重矩阵本身：

```python
torch.manual_seed(123)
print(dropout(attn_weights))
```

得到的注意力权重矩阵中有更多元素被置零，其余元素被重新缩放：

```text
tensor([[2.0000, 0.0000, 0.0000, 0.0000, 0.0000, 0.0000],
        [0.0000, 0.0000, 0.0000, 0.0000, 0.0000, 0.0000],
        [0.7599, 0.6194, 0.6206, 0.0000, 0.0000, 0.0000],
        [0.0000, 0.4921, 0.4925, 0.0000, 0.0000, 0.0000],
        [0.0000, 0.3966, 0.0000, 0.3775, 0.0000, 0.0000],
        [0.0000, 0.3327, 0.3331, 0.3084, 0.3331, 0.0000]],
       grad_fn=<MulBackward0>)
```

注意不同操作系统下 dropout 输出可能略有差异，详见 PyTorch issue 跟踪页：https://github.com/pytorch/pytorch/issues/121595。

![图 3.22](/figures/ch03/figure-3-22.png)

> **图 3.22** 在因果注意力掩码（左上）基础上，再施加额外的 dropout 掩码（右上），随机将更多注意力权重置零，以减轻训练时的过拟合。

理解了因果注意力与 dropout 掩码之后，就可以把它们封装成一个简洁的 Python 类，以便高效应用这两项技术。

### 3.5.3 紧凑的因果注意力类

现在把因果注意力与 dropout 的修改整合进 3.4 节开发的 `SelfAttention` 类；这个类随后将成为开发多头注意力的模板——那是我们最终要实现的注意力类。

在此之前，先确保代码能处理包含多条输入的批次，使 `CausalAttention` 类支持第 2 章数据加载器产出的批量输出。为简单起见，把输入文本复制一份来模拟批量输入：

```python
batch = torch.stack((inputs, inputs), dim=0)
print(batch.shape)
```

结果是三维张量：两条输入文本，每条 6 个 token，每个 token 是三维嵌入向量：

```text
torch.Size([2, 6, 3])
```

下面的 `CausalAttention` 类与前面实现的 `SelfAttention` 类似，只是增加了 dropout 与因果掩码部分：

```python
class CausalAttention(nn.Module):
    def __init__(self, d_in, d_out, context_length, dropout, qkv_bias=False):
        super().__init__()
        self.d_out = d_out
        self.W_query = nn.Linear(d_in, d_out, bias=qkv_bias)
        self.W_key = nn.Linear(d_in, d_out, bias=qkv_bias)
        self.W_value = nn.Linear(d_in, d_out, bias=qkv_bias)
        self.dropout = nn.Dropout(dropout)
        self.register_buffer(
            "mask",
            torch.triu(torch.ones(context_length, context_length), diagonal=1)
        )

    def forward(self, x):
        b, num_tokens, d_in = x.shape
        keys = self.W_key(x)
        queries = self.W_query(x)
        values = self.W_value(x)
        attn_scores = queries @ keys.transpose(1, 2)
        attn_scores.masked_fill_(
            self.mask.bool()[:num_tokens, :num_tokens], -torch.inf
        )
        attn_weights = torch.softmax(
            attn_scores / keys.shape[-1]**0.5, dim=-1
        )
        attn_weights = self.dropout(attn_weights)
        context_vec = attn_weights @ values
        return context_vec
```

与之前的 `SelfAttention_v1` 相比，新增了 dropout 层与 `register_buffer` 调用。`register_buffer` 并非所有场景都必需，但在这里很有优势：当我们在 LLM 中使用 `CausalAttention` 时，缓冲区会随模型自动移动到相应设备（CPU 或 GPU）——这在训练 LLM 时很重要，省去手动确保张量与模型参数处于同一设备的麻烦，避免设备不匹配错误。这里把维度 1 与 2 转置，保持批次维度在第 0 位；带末尾下划线的操作（如 `masked_fill_`）是原地操作，避免不必要的内存拷贝。

可以像前面使用 `SelfAttention` 一样使用 `CausalAttention`：

```python
torch.manual_seed(123)
context_length = batch.shape[1]
ca = CausalAttention(d_in, d_out, context_length, 0.0)
context_vecs = ca(batch)
print("context_vecs.shape:", context_vecs.shape)
```

所得上下文向量是三维张量，其中每个 token 现在由二维嵌入表示：

```text
context_vecs.shape: torch.Size([2, 6, 2])
```

![图 3.23](/figures/ch03/figure-3-23.png)

> **图 3.23** 我们已从简化注意力出发，加入可训练权重，再加入因果注意力掩码；接下来将把因果注意力扩展为多头注意力并用于 LLM。

## 3.6 从单头注意力扩展到多头注意力

最后一步，把前面实现的因果注意力类扩展到多个头，即**多头注意力**（multi-head attention）。

「多头」指把注意力机制拆分成多个独立运行的「头」。在这一语境下，单个因果注意力模块可视为单头注意力：只有一组注意力权重依次处理输入。

我们分两步从因果注意力扩展到多头注意力：先直观地通过堆叠多个 `CausalAttention` 模块构建多头注意力；再以一种稍复杂但计算效率更高的方式实现同样的模块。

### 3.6.1 堆叠多个单头注意力层

从实践角度，实现多头注意力就是创建多个自注意力机制实例（见图 3.18），每个都有独立权重，再组合它们的输出。使用多个自注意力实例计算量较大，但对基于 Transformer 的 LLM 所擅长的复杂模式识别至关重要。

![图 3.24](/figures/ch03/figure-3-24.png)

> **图 3.24** 多头注意力模块由多个单头注意力模块（如图 3.18 所示）上下堆叠组成。以两个头为例，不再只有单个 $W_v$ 矩阵，而是有两个值权重矩阵 $W_{v1}$、$W_{v2}$，$W_Q$、$W_k$ 同理；由此得到两组上下文向量 $Z_1$、$Z_2$，可合并成一个上下文向量矩阵 $Z$。

如前所述，多头注意力的核心思想是：用不同的、可学习的线性投影（即把输入数据——注意力中的查询、键、值向量——乘以权重矩阵）并行多次运行注意力机制。在代码中，可以实现一个简单的 `MultiHeadAttentionWrapper` 类来堆叠前面实现的多个 `CausalAttention` 实例：

```python
class MultiHeadAttentionWrapper(nn.Module):
    def __init__(self, d_in, d_out, context_length,
                 dropout, num_heads, qkv_bias=False):
        super().__init__()
        self.heads = nn.ModuleList(
            [CausalAttention(d_in, d_out, context_length, dropout, qkv_bias)
             for _ in range(num_heads)]
        )

    def forward(self, x):
        return torch.cat([head(x) for head in self.heads], dim=-1)
```

例如，用这个类设置两个注意力头（`num_heads=2`），且 `CausalAttention` 的输出维度 `d_out=2`，就能得到四维上下文向量（$d_{out} \times \text{num\_heads} = 4$），如图 3.25 所示。

![图 3.25](/figures/ch03/figure-3-25.png)

> **图 3.25** 使用 `MultiHeadAttentionWrapper` 指定注意力头数 `num_heads`。本例设 `num_heads=2`，得到两组上下文向量矩阵；每组中行对应各 token 的上下文向量，列对应由 `d_out=2` 指定的嵌入维度。沿列维度拼接这些矩阵，最终嵌入维度为 $2 \times 2 = 4$。

用具体例子演示 `MultiHeadAttentionWrapper` 的用法，与之前使用 `CausalAttention` 类似：

```python
torch.manual_seed(123)
context_length = batch.shape[1]  # token 数
d_in, d_out = 3, 2
mha = MultiHeadAttentionWrapper(
    d_in, d_out, context_length, 0.0, num_heads=2
)
context_vecs = mha(batch)
print(context_vecs)
print("context_vecs.shape:", context_vecs.shape)
```

得到表示上下文向量的张量：

```text
tensor([[[-0.4519,  0.2216,  0.4772,  0.1063],
         [-0.5874,  0.0058,  0.5891,  0.3257],
         [-0.6300, -0.0632,  0.6202,  0.3860],
         [-0.5675, -0.0843,  0.5478,  0.3589],
         [-0.5526, -0.0981,  0.5321,  0.3428],
         [-0.5299, -0.1081,  0.5077,  0.3493]],
        [[-0.4519,  0.2216,  0.4772,  0.1063],
         [-0.5874,  0.0058,  0.5891,  0.3257],
         [-0.6300, -0.0632,  0.6202,  0.3860],
         [-0.5675, -0.0843,  0.5478,  0.3589],
         [-0.5526, -0.0981,  0.5321,  0.3428],
         [-0.5299, -0.1081,  0.5077,  0.3493]]], grad_fn=<CatBackward0>)
context_vecs.shape: torch.Size([2, 6, 4])
```

结果 `context_vecs` 张量的第一维是 2，因为有两条输入文本（输入文本被复制了一份，所以上下文向量完全相同）；第二维指每条输入中的 6 个 token；第三维指每个 token 的四维嵌入。

> **练习 3.2 返回二维嵌入向量**
> 在保持 `num_heads=2` 的前提下，修改 `MultiHeadAttentionWrapper(..., num_heads=2)` 的调用参数，使输出上下文向量为二维而非四维。提示：不必修改类实现，只需改动另一个输入参数即可。

至此我们实现的 `MultiHeadAttentionWrapper` 通过堆叠多个单头注意力模块得到多头注意力，但在 `forward` 方法中是通过 `[head(x) for head in self.heads]` 顺序处理的。可以通过并行处理各个头来改进：一种做法是借助矩阵乘法同时计算所有注意力头的输出。

### 3.6.2 用权重拆分实现多头注意力

到目前为止，我们用 `MultiHeadAttentionWrapper` 通过堆叠多个 `CausalAttention` 对象实现了多头注意力。其实不必维护 `MultiHeadAttentionWrapper` 和 `CausalAttention` 两个独立类，可以把这些概念合并进一个 `MultiHeadAttention` 类，同时做一些改动以更高效地实现多头注意力。

在 `MultiHeadAttentionWrapper` 中，多头通过创建 `CausalAttention` 对象列表（`self.heads`）实现，每个对象代表一个独立注意力头，各自执行注意力机制，最后把各头结果拼接。相比之下，下面的 `MultiHeadAttention` 类把多头功能集成在单个类中：它通过对投影后的查询、键、值张量做重塑（reshape）与转置，把输入拆分到多个头，计算注意力后再合并各头结果。

先来看 `MultiHeadAttention` 类的代码：

```python
class MultiHeadAttention(nn.Module):
    def __init__(self, d_in, d_out,
                 context_length, dropout, num_heads, qkv_bias=False):
        super().__init__()
        assert (d_out % num_heads == 0), \
            "d_out must be divisible by num_heads"
        self.d_out = d_out
        self.num_heads = num_heads
        self.head_dim = d_out // num_heads
        self.W_query = nn.Linear(d_in, d_out, bias=qkv_bias)
        self.W_key = nn.Linear(d_in, d_out, bias=qkv_bias)
        self.W_value = nn.Linear(d_in, d_out, bias=qkv_bias)
        self.out_proj = nn.Linear(d_out, d_out)
        self.dropout = nn.Dropout(dropout)
        self.register_buffer(
            "mask",
            torch.triu(torch.ones(context_length, context_length), diagonal=1)
        )

    def forward(self, x):
        b, num_tokens, d_in = x.shape
        keys = self.W_key(x)
        queries = self.W_query(x)
        values = self.W_value(x)

        keys = keys.view(b, num_tokens, self.num_heads, self.head_dim)
        values = values.view(b, num_tokens, self.num_heads, self.head_dim)
        queries = queries.view(b, num_tokens, self.num_heads, self.head_dim)

        keys = keys.transpose(1, 2)
        queries = queries.transpose(1, 2)
        values = values.transpose(1, 2)

        attn_scores = queries @ keys.transpose(2, 3)
        mask_bool = self.mask.bool()[:num_tokens, :num_tokens]
        attn_scores.masked_fill_(mask_bool, -torch.inf)

        attn_weights = torch.softmax(
            attn_scores / keys.shape[-1]**0.5, dim=-1
        )
        attn_weights = self.dropout(attn_weights)

        context_vec = (attn_weights @ values).transpose(1, 2)
        context_vec = context_vec.contiguous().view(
            b, num_tokens, self.d_out
        )
        context_vec = self.out_proj(context_vec)
        return context_vec
```

尽管 `MultiHeadAttention` 内部对张量的 `.view`（重塑）与 `.transpose`（转置）看起来数学上颇为繁复，它实现的概念与前面的 `MultiHeadAttentionWrapper` 完全相同。从宏观上看：`MultiHeadAttentionWrapper` 堆叠多个单头注意力层组合成多头层；`MultiHeadAttention` 则采取一体化思路，先建立一个多头层，再在内部把它拆分成各个注意力头，如图 3.26 所示。

![图 3.26](/figures/ch03/figure-3-26.png)

> **图 3.26** 在有两个注意力头的 `MultiHeadAttentionWrapper` 类中，我们初始化两个权重矩阵 $W_{q1}$、$W_{q2}$，计算两个查询矩阵 $Q_1$、$Q_2$（上图）；而在 `MultiHeadAttention` 类中，只初始化一个较大的权重矩阵 $W_q$，与输入做一次矩阵乘法得到查询矩阵 $Q$，再把 $Q$ 拆成 $Q_1$、$Q_2$（下图）。键和值的处理同理，为减少视觉杂乱未画出。

查询、键、值张量的拆分，是通过 PyTorch 的 `.view` 与 `.transpose` 做重塑与转置实现的：输入先经（查询、键、值的）线性层变换，再重塑以表示多个头。关键操作是把 `d_out` 维度拆成 `num_heads` 与 `head_dim`，其中 `head_dim = d_out / num_heads`：用 `.view` 把形状 `(b, num_tokens, d_out)` 重塑为 `(b, num_tokens, num_heads, head_dim)`，相当于隐式增加 `num_heads` 维度并展开最后一维。随后把张量转置为 `(b, num_heads, num_tokens, head_dim)`，把 `num_heads` 移到 `num_tokens` 之前；这一转置对正确对齐各头之间的查询、键、值并高效执行批量矩阵乘法至关重要。

为说明这种批量矩阵乘法，假设有如下张量：

```python
a = torch.tensor([[[[0.2745, 0.6584, 0.2775, 0.8573],
                    [0.8993, 0.0390, 0.9268, 0.7388],
                    [0.7179, 0.7058, 0.9156, 0.4340]],
                   [[0.0772, 0.3565, 0.1479, 0.5331],
                    [0.4066, 0.2318, 0.4545, 0.9737],
                    [0.4606, 0.5159, 0.4220, 0.5786]]]])
```

这个张量的形状是 `(b, num_heads, num_tokens, head_dim) = (1, 2, 3, 4)`。现在在它自身与「把最后两维 `num_tokens`、`head_dim` 转置后的视图」之间做批量矩阵乘法：

```python
print(a @ a.transpose(2, 3))
```

结果为：

```text
tensor([[[[1.3208, 1.1631, 1.2879],
           [1.1631, 2.2150, 1.8424],
           [1.2879, 1.8424, 2.0402]],
          [[0.4391, 0.7003, 0.5903],
           [0.7003, 1.3737, 1.0620],
           [0.5903, 1.0620, 0.9912]]]])
```

这种情况下，PyTorch 的矩阵乘法会处理四维输入张量：在最后两维 `(num_tokens, head_dim)` 之间做矩阵乘法，并对每个头分别重复。例如，下面是更紧凑地为各头分别做矩阵乘法的等价写法：

```python
first_head = a[0, 0, :, :]
first_res = first_head @ first_head.T
print("First head:\n", first_res)
second_head = a[0, 1, :, :]
second_res = second_head @ second_head.T
print("\nSecond head:\n", second_res)
```

结果与批量矩阵乘法 `a @ a.transpose(2, 3)` 完全一致：

```text
First head:
tensor([[1.3208, 1.1631, 1.2879],
        [1.1631, 2.2150, 1.8424],
        [1.2879, 1.8424, 2.0402]])
Second head:
tensor([[0.4391, 0.7003, 0.5903],
        [0.7003, 1.3737, 1.0620],
        [0.5903, 1.0620, 0.9912]])
```

继续看 `MultiHeadAttention`：算出注意力权重与上下文向量后，把所有头的上下文向量转置回 `(b, num_tokens, num_heads, head_dim)`，再重塑（展平）为 `(b, num_tokens, d_out)`，从而合并所有头的输出。此外，与 `CausalAttention` 不同，我们在合并各头之后增加了一个输出投影层 `self.out_proj`；它并非严格必需（更多细节见附录 B），但常见于许多 LLM 架构，因此为完整性也加上。

尽管 `MultiHeadAttention` 因额外的重塑与转置看起来比 `MultiHeadAttentionWrapper` 更复杂，它却更高效：例如计算键时只需一次矩阵乘法 `keys = self.W_key(x)`（查询和值同理），而 `MultiHeadAttentionWrapper` 必须对每个注意力头重复这一矩阵乘法——而这正是计算上最昂贵的步骤之一。

`MultiHeadAttention` 的用法与此前实现的 `SelfAttention`、`CausalAttention` 类似：

```python
torch.manual_seed(123)
batch_size, context_length, d_in = batch.shape
d_out = 2
mha = MultiHeadAttention(d_in, d_out, context_length, 0.0, num_heads=2)
context_vecs = mha(batch)
print(context_vecs)
print("context_vecs.shape:", context_vecs.shape)
```

结果显示输出维度直接由 `d_out` 参数控制：

```text
tensor([[[0.3190, 0.4858],
         [0.2943, 0.3897],
         [0.2856, 0.3593],
         [0.2693, 0.3873],
         [0.2639, 0.3928],
         [0.2575, 0.4028]],
        [[0.3190, 0.4858],
         [0.2943, 0.3897],
         [0.2856, 0.3593],
         [0.2693, 0.3873],
         [0.2639, 0.3928],
         [0.2575, 0.4028]]], grad_fn=<ViewBackward0>)
context_vecs.shape: torch.Size([2, 6, 2])
```

至此我们已实现后续实现与训练 LLM 时将使用的 `MultiHeadAttention` 类。注意，尽管代码完全可用，为了让输出可读，这里使用了相对较小的嵌入维度和注意力头数。

作为对比，最小的 GPT-2 模型（1.17 亿参数）有 12 个注意力头，上下文向量嵌入大小为 768；最大的 GPT-2 模型（15 亿参数）有 25 个注意力头，上下文向量嵌入大小为 1,600。在 GPT 模型中，token 输入嵌入与上下文嵌入的维度相同（$d_{in} = d_{out}$）。

> **练习 3.3 初始化 GPT-2 规模的注意力模块**
> 使用 `MultiHeadAttention` 类，初始化一个与最小 GPT-2 模型注意力头数相同（12 个头）的多头注意力模块，并采用与 GPT-2 相当的输入/输出嵌入大小（768 维）。注意，最小 GPT-2 模型支持的上下文长度为 1,024 个 token。

## 小结

- 注意力机制把输入元素变换为增强的上下文向量表示，其中融入了所有输入的信息。
- 自注意力机制把上下文向量表示计算为输入的加权和。
- 在简化注意力机制中，注意力权重通过点积计算；点积是把两个向量按元素相乘再求和的简洁方式。
- 矩阵乘法虽非严格必需，但能替代嵌套 `for` 循环，让计算更高效、更紧凑。
- LLM 所用的自注意力机制（也称缩放点积注意力）包含可训练权重矩阵，用于计算输入的中间变换：查询、值和键。
- 对从左到右读取并生成文本的 LLM，我们加入因果注意力掩码，防止 LLM 访问未来 token。
- 除因果注意力掩码外，还可以加入 dropout 掩码，将部分注意力权重置零以减轻 LLM 过拟合。
- 基于 Transformer 的 LLM 中的注意力模块包含多个因果注意力实例，称为多头注意力。
- 可以通过堆叠多个因果注意力模块创建多头注意力模块；更高效的方式则是使用批量矩阵乘法。
