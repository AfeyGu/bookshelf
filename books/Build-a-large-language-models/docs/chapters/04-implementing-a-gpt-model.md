# 第 4 章 从零实现 GPT 模型以生成文本

你已经学习并编写了多头注意力机制——LLM 的核心组件之一。现在，我们将编写 LLM 的其余构件，把它们组装成一个类似 GPT 的模型；下一章会对它进行训练，使其生成类人文本。

图 4.1 所引用的 LLM 架构由若干构件组成。我们先从模型架构的自上而下视角看起，再详细讨论各个组件。

### 本章内容

- 编写一个可训练生成类人文本的类似 GPT 的大语言模型（LLM）
- 对层激活值做归一化以稳定神经网络训练
- 在深度神经网络中添加捷径连接
- 实现 Transformer 块，以构建不同规模的 GPT 模型
- 计算 GPT 模型的参数量与存储需求

## 4.1 编写 LLM 架构

LLM（例如 GPT，即 Generative Pretrained Transformer，生成式预训练 Transformer）是大型深度神经网络架构，设计用于逐个词（或 token）生成新文本。不过，尽管规模庞大，其模型架构并不像想象中那么复杂，因为许多组件是重复使用的，稍后我们会看到这一点。图 4.2 给出了一个 GPT 类 LLM 的自上而下视图，并高亮了主要组件。

我们已经介绍了 LLM 架构的若干方面，如输入分词与嵌入、带掩码的多头注意力模块。现在要实现 GPT 模型的核心结构，包括其 Transformer 块，随后训练它生成类人文本。

此前为简洁起见，我们使用了较小的嵌入维度，确保概念与示例能舒适地放进单页。现在要放大到小型 GPT-2 模型的规模，具体来说是 Radford 等人在《Language Models Are Unsupervised Multitask Learners》（https://mng.bz/yoBq）中描述的最小版本——1.24 亿参数。注意，原始报告提到的是 1.17 亿参数，后来作了修正。第 6 章将聚焦把预训练权重加载进我们的实现，并适配 3.45 亿、7.62 亿和 15.42 亿参数的更大 GPT-2 模型。

在深度学习与 GPT 这类 LLM 的语境中，「参数」指模型的可训练权重。这些权重本质上是模型的内部变量，在训练过程中被调整与优化，以最小化某个损失函数，从而使模型从训练数据中学习。

![图 4.1](/figures/ch04/figure-4-1.png)

> **图 4.1** 编写 LLM 的三个主要阶段。本章聚焦阶段 1 的第 3 步：实现 LLM 架构。

例如，在一个由 2,048 × 2,048 维权重矩阵（或张量）表示的神经网络层中，矩阵的每个元素都是一个参数；因为有 2,048 行和 2,048 列，该层参数总数为 2,048 × 2,048 = 4,194,304 个。

> **GPT-2 与 GPT-3** 这里聚焦 GPT-2，因为 OpenAI 公开了它的预训练权重，我们将在第 6 章加载进自己的实现。GPT-3 在模型架构上与之基本相同，只是从 GPT-2 的 15 亿参数扩展到 1,750 亿参数，并在更多数据上训练；截至本书写作时，GPT-3 的权重并未公开。GPT-2 也是学习 LLM 实现的更好选择：它可以在单台笔记本电脑上运行，而 GPT-3 的训练和推理需要 GPU 集群。据 Lambda Labs（https://lambdalabs.com/）估计，在单块 V100 数据中心 GPU 上训练 GPT-3 需要 355 年，在消费级 RTX 8000 GPU 上需要 665 年。

![图 4.2](/figures/ch04/figure-4-2.png)

> **图 4.2** 一个 GPT 模型：除嵌入层外，它还包含一个或多个 Transformer 块，其中包含我们此前实现的带掩码多头注意力模块。

我们用下面的 Python 字典指定小型 GPT-2 模型的配置，后续代码示例都会用到它：

```python
GPT_CONFIG_124M = {
    "vocab_size": 50257,    # 词表大小
    "context_length": 1024, # 上下文长度
    "emb_dim": 768,         # 嵌入维度
    "n_heads": 12,          # 注意力头数
    "n_layers": 12,         # 层数
    "drop_rate": 0.1,       # dropout 率
    "qkv_bias": False       # 查询-键-值偏置
}
```

在 `GPT_CONFIG_124M` 字典中，我们使用简洁的变量名以保持代码清晰、避免过长行：

- `vocab_size`：BPE 分词器使用的 50,257 词词表（见第 2 章）。
- `context_length`：模型通过位置嵌入能处理的最大输入 token 数（见第 2 章）。
- `emb_dim`：嵌入大小，把每个 token 转换为 768 维向量。
- `n_heads`：多头注意力机制中的注意力头数（见第 3 章）。
- `n_layers`：模型中 Transformer 块的数量，下文会介绍。
- `drop_rate`：dropout 强度（0.1 表示随机丢弃 10% 的隐藏单元）以防止过拟合（见第 3 章）。
- `qkv_bias`：多头注意力中查询、键、值计算的 `Linear` 层是否包含偏置向量。遵循现代 LLM 的惯例，先禁用它；第 6 章从 OpenAI 加载预训练 GPT-2 权重时会重新讨论。

利用这份配置，我们实现一个 GPT 占位架构 `DummyGPTModel`（图 4.3），以便先从全局看清各部分如何拼合，以及还需编写哪些组件才能组装出完整的 GPT 模型架构。

![图 4.3](/figures/ch04/figure-4-3.png)

> **图 4.3** 编写 GPT 架构的顺序：从作为占位架构的 GPT 主干开始，再逐一实现核心部件，最终组装进 Transformer 块，得到完整的 GPT 架构。

图 4.3 中带编号的方框标出了实现最终 GPT 架构时逐个处理各概念的顺序。我们从步骤 1 开始：一个占位 GPT 主干，称为 `DummyGPTModel`。

```python
import torch
import torch.nn as nn

class DummyGPTModel(nn.Module):
    def __init__(self, cfg):
        super().__init__()
        self.tok_emb = nn.Embedding(cfg["vocab_size"], cfg["emb_dim"])
        self.pos_emb = nn.Embedding(cfg["context_length"], cfg["emb_dim"])
        self.drop_emb = nn.Dropout(cfg["drop_rate"])
        self.trf_blocks = nn.Sequential(
            *[DummyTransformerBlock(cfg)
              for _ in range(cfg["n_layers"])]
        )
        self.final_norm = DummyLayerNorm(cfg["emb_dim"])
        self.out_head = nn.Linear(
            cfg["emb_dim"], cfg["vocab_size"], bias=False
        )

    def forward(self, in_idx):
        batch_size, seq_len = in_idx.shape
        tok_embeds = self.tok_emb(in_idx)
        pos_embeds = self.pos_emb(
            torch.arange(seq_len, device=in_idx.device)
        )
        x = tok_embeds + pos_embeds
        x = self.drop_emb(x)
        x = self.trf_blocks(x)
        x = self.final_norm(x)
        logits = self.out_head(x)
        return logits
```

占位类（稍后会被真正的 `TransformerBlock` 与 `LayerNorm` 替换）：

```python
class DummyTransformerBlock(nn.Module):
    def __init__(self, cfg):
        super().__init__()

    def forward(self, x):
        return x  # 什么也不做，直接返回输入

class DummyLayerNorm(nn.Module):
    def __init__(self, normalized_shape, eps=1e-5):
        super().__init__()  # 参数仅用于模拟 LayerNorm 接口

    def forward(self, x):
        return x
```

`DummyGPTModel` 用 PyTorch 的 `nn.Module` 定义了一个简化版 GPT 类模型：由 token 嵌入、位置嵌入、dropout、一系列 Transformer 块（`DummyTransformerBlock`）、最终层归一化（`DummyLayerNorm`）和线性输出层（`out_head`）组成。配置通过 Python 字典传入，例如前面创建的 `GPT_CONFIG_124M`。`forward` 方法描述了数据流经模型的过程：为输入索引计算 token 与位置嵌入、施加 dropout、经 Transformer 块处理、归一化，最后用线性输出层产出 logits。

清单 4.1 的代码已经可运行，但 Transformer 块与层归一化目前仍是占位类，稍后开发。接下来准备输入数据并初始化一个新的 GPT 模型来演示用法。在第 2 章编写分词器的基础上，先看看数据如何进出 GPT 模型（图 4.4）。

为实现这些步骤，用第 2 章的 `tiktoken` 分词器对含两条文本输入的批次分词：

```python
import tiktoken
tokenizer = tiktoken.get_encoding("gpt2")
batch = []
txt1 = "Every effort moves you"
txt2 = "Every day holds a"
batch.append(torch.tensor(tokenizer.encode(txt1)))
batch.append(torch.tensor(tokenizer.encode(txt2)))
batch = torch.stack(batch, dim=0)
print(batch)
```

两条文本得到的 token ID 如下：

```text
tensor([[6109, 3626, 6100, 345],
        [6109, 1110, 6622, 257]])
```

接着初始化一个 1.24 亿参数的 `DummyGPTModel` 实例，送入分词后的批次：

```python
torch.manual_seed(123)
model = DummyGPTModel(GPT_CONFIG_124M)
logits = model(batch)
print("Output shape:", logits.shape)
print(logits)
```

![图 4.4](/figures/ch04/figure-4-4.png)

> **图 4.4** 输入数据如何分词、嵌入并送入 GPT 模型的全局视图。注意，前面编写的 `DummyGPTModel` 中 token 嵌入是在 GPT 模型内部完成的。在 LLM 中，嵌入后的输入 token 维度通常与输出维度一致。此处的输出嵌入表示上下文向量（见第 3 章）。

模型输出（通常称为 **logits**）如下：

```text
Output shape: torch.Size([2, 4, 50257])
tensor([[[-1.2034,  0.3201, -0.7130, ..., -1.5548, -0.2390, -0.4667],
         [-0.1192,  0.4539, -0.4432, ...,  0.2392,  1.3469,  1.2430],
         [ 0.5307,  1.6720, -0.4695, ...,  1.1966,  0.0111,  0.5835],
         [ 0.0139,  1.6755, -0.3388, ...,  1.1586, -0.0435, -1.0400]],
        [[-1.0908,  0.1798, -0.9484, ..., -1.6047,  0.2439, -0.4530],
         [-0.7860,  0.5581, -0.0610, ...,  0.4835, -0.0077,  1.6621],
         [ 0.3567,  1.2698, -0.6398, ..., -0.0162, -0.1296,  0.3717],
         [-0.2407, -0.7349, -0.5102, ...,  2.0057, -0.3694,  0.1814]]],
       grad_fn=<UnsafeViewBackward0>)
```

输出张量有两行，对应两条文本样本；每条样本含 4 个 token，每个 token 是 50,257 维向量，与分词器词表大小一致。之所以是 50,257 维，是因为每一维对应词表中的一个唯一 token。后面编写后处理代码时，会把这些 50,257 维向量转回 token ID，再解码为词。

现在已从自上而下看过 GPT 架构及其输入输出，接下来逐个替换占位模块，从真正替代 `DummyLayerNorm` 的层归一化类开始。

## 4.2 用层归一化稳定激活值

训练层数很多的深度神经网络有时会很困难，原因是梯度消失或梯度爆炸等问题。这些问题导致训练动态不稳定，使网络难以有效调整权重，也就难以找到能最小化损失函数的一组参数；换句话说，网络难以充分学到数据中的底层规律，以做出准确预测或决策。

> **注** 如果不熟悉神经网络训练与梯度概念，可读附录 A 的 A.4 节作简要了解；但理解本书内容并不需要深入的梯度数学。

现在实现**层归一化**（layer normalization）以提升神经网络训练的稳定性与效率。其核心思想是：把某一神经网络层的激活（输出）调整为均值 0、方差 1（也称单位方差）。这种调整能加快收敛到有效权重，保证训练一致可靠。在 GPT-2 与现代 Transformer 架构中，层归一化通常施加在多头注意力模块之前和之后，以及（如 `DummyLayerNorm` 占位符所示）最终输出层之前。图 4.5 直观展示了层归一化的作用。

可以用以下代码复现图 4.5 的例子：实现一个有 5 个输入、6 个输出的神经网络层，并施加到两条输入样本上：

```python
torch.manual_seed(123)
batch_example = torch.randn(2, 5)  # 创建两条训练样本，每条 5 维（特征）
layer = nn.Sequential(nn.Linear(5, 6), nn.ReLU())
out = layer(batch_example)
print(out)
```

打印出如下张量，第一行是第一条输入的层输出，第二行对应第二条输入：

```text
tensor([[0.2260, 0.3470, 0.0000, 0.2216, 0.0000, 0.0000],
        [0.2133, 0.2394, 0.0000, 0.5198, 0.3297, 0.0000]],
       grad_fn=<ReluBackward0>)
```

这个神经网络层由一个 `Linear` 层接非线性激活函数 ReLU（Rectified Linear Unit，修正线性单元）组成——这是神经网络中的标准激活函数。若不熟悉 ReLU：它只是把负输入截断为 0，保证层输出只有非负值，这解释了为什么结果中没有负数。后面 GPT 会使用另一种更精细的激活函数。

![图 4.5](/figures/ch04/figure-4-5.png)

> **图 4.5** 层归一化示意图：把该层的 6 个输出（激活）归一化，使其均值为 0、方差为 1。

在施加层归一化之前，先查看均值与方差：

```python
mean = out.mean(dim=-1, keepdim=True)
var = out.var(dim=-1, keepdim=True)
print("Mean:\n", mean)
print("Variance:\n", var)
```

输出为：

```text
Mean:
tensor([[0.1324],
        [0.2170]], grad_fn=<MeanBackward1>)
Variance:
tensor([[0.0231],
        [0.0398]], grad_fn=<VarBackward0>)
```

均值张量第一行是第一条输入行的均值，第二行是第二条输入行的均值。在 `mean` 或方差计算中使用 `keepdim=True`，可让输出张量保持与输入相同的维数，即便沿 `dim` 指定的维度做了归约。例如不加 `keepdim=True`，返回的均值会是一维向量 `[0.1324, 0.2170]`，而不是 2 × 1 矩阵 `[[0.1324], [0.2170]]`。

`dim` 参数指定沿张量哪个维度计算统计量（此处为均值或方差）。如图 4.6 所示，对于二维张量（矩阵），`dim=-1` 与 `dim=1` 等价，因为 `-1` 指最后一个维度，即二维张量的列方向。之后把层归一化加入 GPT 模型时，模型产出形状为 `[batch_size, num_tokens, embedding_size]` 的三维张量，仍可用 `dim=-1` 沿最后一维归一化，无需从 `dim=1` 改成 `dim=2`。

![图 4.6](/figures/ch04/figure-4-6.png)

> **图 4.6** 计算张量均值时 `dim` 参数的示意：对于 `[行, 列]` 的二维张量，`dim=0` 沿行方向（纵向）计算，得到每列一个聚合值；`dim=1` 或 `dim=-1` 沿列方向（横向）计算，得到每行一个聚合值。

接下来把层归一化应用到刚才的层输出：减去均值，再除以方差的平方根（即标准差）：

```python
out_norm = (out - mean) / torch.sqrt(var)
mean = out_norm.mean(dim=-1, keepdim=True)
var = out_norm.var(dim=-1, keepdim=True)
print("Normalized layer outputs:\n", out_norm)
print("Mean:\n", mean)
print("Variance:\n", var)
```

可以看到，归一化后的层输出（现在也包含负值）均值为 0、方差为 1：

```text
Normalized layer outputs:
tensor([[ 0.6159,  1.4126, -0.8719,  0.5872, -0.8719, -0.8719],
        [-0.0189,  0.1121, -1.0876,  1.5173,  0.5647, -1.0876]],
       grad_fn=<DivBackward0>)
Mean: tensor([[-5.9605e-08], [1.9868e-08]], grad_fn=<MeanBackward1>)
Variance: tensor([[1.], [1.]], grad_fn=<VarBackward0>)
```

其中 `-5.9605e-08` 是科学计数法，表示 $-5.9605 \times 10^{-8} = -0.000000059605$，非常接近 0 但因计算机有限精度累积的微小数值误差而不严格等于 0。为便于阅读，可关闭科学计数法：

```python
torch.set_printoptions(sci_mode=False)
print("Mean:\n", mean)
print("Variance:\n", var)
```

输出：

```text
Mean:
tensor([[ 0.0000],
        [ 0.0000]], grad_fn=<MeanBackward1>)
Variance:
tensor([[1.],
        [1.]], grad_fn=<VarBackward0>)
```

至此我们已逐步编写并应用了层归一化。现在把这一过程封装成一个 PyTorch 模块，供后面 GPT 模型使用。清单 4.2 给出了层归一化类：

```python
class LayerNorm(nn.Module):
    def __init__(self, emb_dim):
        super().__init__()
        self.eps = 1e-5
        self.scale = nn.Parameter(torch.ones(emb_dim))
        self.shift = nn.Parameter(torch.zeros(emb_dim))

    def forward(self, x):
        mean = x.mean(dim=-1, keepdim=True)
        var = x.var(dim=-1, keepdim=True, unbiased=False)
        norm_x = (x - mean) / torch.sqrt(var + self.eps)
        return self.scale * norm_x + self.shift
```

这一实现作用在输入张量 `x` 的最后一维（即嵌入维度 `emb_dim`）。变量 `eps` 是一个加到方差上的小常数（epsilon），防止归一化时除以零；`scale` 与 `shift` 是两个可训练参数（与输入同维），如果 LLM 判断调整它们能提升训练任务上的表现，就会在训练中自动调整，从而让模型学到最适合所处理数据的缩放与平移。

> **有偏方差** 方差计算中设置了 `unbiased=False`：在方差公式里除以输入个数 $n$，而不做贝塞尔校正（样本方差无偏估计通常用 $n-1$ 作分母）。这得到所谓的「有偏方差估计」。对 LLM 而言，嵌入维度 $n$ 很大，$n$ 与 $n-1$ 的差别实际上可以忽略。选择这一做法是为了与 GPT-2 的归一化层兼容，也因为原始 GPT-2 是用 TensorFlow 默认行为实现的；相同设置能确保我们与第 6 章加载的预训练权重兼容。

现在实际试试 `LayerNorm` 模块，应用到批次输入：

```python
ln = LayerNorm(emb_dim=5)
out_ln = ln(batch_example)
mean = out_ln.mean(dim=-1, keepdim=True)
var = out_ln.var(dim=-1, unbiased=False, keepdim=True)
print("Mean:\n", mean)
print("Variance:\n", var)
```

结果表明层归一化代码按预期工作，把两条输入的值归一化为均值 0、方差 1：

```text
Mean:
tensor([[-0.0000],
        [ 0.0000]], grad_fn=<MeanBackward1>)
Variance:
tensor([[1.0000],
        [1.0000]], grad_fn=<VarBackward0>)
```

> **层归一化 vs. 批归一化** 若熟悉神经网络传统的批归一化（batch normalization），可能会好奇它与层归一化的区别：批归一化沿批次维度归一化，而层归一化沿特征维度归一化。LLM 通常需要可观的计算资源，训练或推理时的批次大小往往由可用硬件或具体用例决定；由于层归一化独立于批次大小、逐条输入归一化，在这些场景下更灵活、更稳定，对分布式训练或资源受限环境部署尤其有利。

![图 4.7](/figures/ch04/figure-4-7.png)

> **图 4.7** 构建 GPT 架构所需的各个构件。目前已完成 GPT 主干与层归一化；接下来聚焦 GELU 激活与前馈网络。

至此已完成实现 GPT 架构所需的两个构件（图 4.7）。接下来看 GELU 激活函数——LLM 用它替代此前使用的传统 ReLU。

## 4.3 用 GELU 激活实现前馈网络

接下来实现 LLM 中作为 Transformer 块一部分的小型神经网络子模块。先实现其中起关键作用的 GELU 激活函数。

> **注** 关于在 PyTorch 中实现神经网络的更多信息，见附录 A 的 A.5 节。

从历史上看，ReLU 因简洁且在各类神经网络架构中有效，长期是深度学习常用激活函数。但在 LLM 中，除传统 ReLU 外还采用若干其他激活函数，其中两个典型例子是 GELU（Gaussian Error Linear Unit，高斯误差线性单元）和 SwiGLU（Swish-Gated Linear Unit，Swish 门控线性单元）。

GELU 与 SwiGLU 是更复杂的平滑激活函数，分别融合了高斯分布与 sigmoid 门控线性单元，相比简单的 ReLU 能为深度学习模型带来更好的性能。

GELU 精确定义为 $\text{GELU}(x) = x \cdot \Phi(x)$，其中 $\Phi(x)$ 是标准高斯分布的累积分布函数。实践中常采用计算代价更低的近似（原始 GPT-2 模型也是用这个通过曲线拟合得到的近似训练的）：

$$\text{GELU}(x) \approx 0.5x\left(1 + \tanh\left[\sqrt{2/\pi}(x + 0.044715x^3)\right]\right)$$

清单 4.3 给出了用 PyTorch 模块实现的代码：

```python
class GELU(nn.Module):
    def __init__(self):
        super().__init__()

    def forward(self, x):
        return 0.5 * x * (1 + torch.tanh(
            torch.sqrt(torch.tensor(2.0 / torch.pi)) *
            (x + 0.044715 * torch.pow(x, 3))
        ))
```

为了直观比较 GELU 与 ReLU 的形状，把两个函数并排画出来：

```python
import matplotlib.pyplot as plt
gelu, relu = GELU(), nn.ReLU()
x = torch.linspace(-3, 3, 100)  # 在 -3 到 3 之间生成 100 个采样点
y_gelu, y_relu = gelu(x), relu(x)
plt.figure(figsize=(8, 3))
for i, (y, label) in enumerate(zip([y_gelu, y_relu], ["GELU", "ReLU"]), 1):
    plt.subplot(1, 2, i)
    plt.plot(x, y)
    plt.title(f"{label} activation function")
    plt.xlabel("x")
    plt.ylabel(f"{label}(x)")
    plt.grid(True)
plt.tight_layout()
plt.show()
```

从图 4.8 可以看到：ReLU（右）是分段线性函数，输入为正时直接输出输入，否则输出 0；GELU（左）是平滑的非线性函数，近似 ReLU，但对几乎所有负值都有非零梯度（除约 $x = -0.75$ 处）。

GELU 的平滑性能在训练中带来更好的优化特性，因为它允许对模型参数做更细腻的调整；相比之下 ReLU 在 0 处有尖角，有时会让优化更困难，尤其在很深或结构复杂的网络中。而且与 ReLU 对任何负输入都输出 0 不同，GELU 允许负值产生小的非零输出，这意味着训练时接收负输入的神经元仍能对学习有所贡献，只是程度小于正输入。

![图 4.8](/figures/ch04/figure-4-8.png)

> **图 4.8** 用 matplotlib 绘制的 GELU 与 ReLU 输出曲线。横轴为函数输入，纵轴为函数输出。

接下来用 GELU 实现 LLM 的 Transformer 块中要用到的小型神经网络模块 `FeedForward`：

```python
class FeedForward(nn.Module):
    def __init__(self, cfg):
        super().__init__()
        self.layers = nn.Sequential(
            nn.Linear(cfg["emb_dim"], 4 * cfg["emb_dim"]),
            GELU(),
            nn.Linear(4 * cfg["emb_dim"], cfg["emb_dim"]),
        )

    def forward(self, x):
        return self.layers(x)
```

清单 4.4 前馈神经网络模块。`FeedForward` 由两个 `Linear` 层和一个 GELU 激活函数组成。在 1.24 亿参数的 GPT 模型中，它通过 `GPT_CONFIG_124M["emb_dim"] = 768` 接收嵌入大小为 768 的 token 批次输入。图 4.9 展示了输入经过这个小型前馈网络时嵌入维度的变化。

![图 4.9](/figures/ch04/figure-4-9.png)

> **图 4.9** 前馈神经网络各层连接概览：该网络可适应可变的批次大小与 token 数，但每个 token 的嵌入大小在初始化权重时即已确定。

按照图 4.9 的例子，初始化一个 token 嵌入大小为 768 的 `FeedForward` 模块，送入含两条样本、每条 3 个 token 的批次：

```python
ffn = FeedForward(GPT_CONFIG_124M)
x = torch.rand(2, 3, 768)  # 创建含 2 条样本、每条 3 个 token 的输入
out = ffn(x)
print(out.shape)
```

输出张量形状与输入相同：

```text
torch.Size([2, 3, 768])
```

`FeedForward` 模块对增强模型从数据中学习并泛化的能力至关重要：尽管输入输出维度相同，它内部通过第一个线性层把嵌入维度扩展到更高维空间（图 4.10），接着是非线性 GELU 激活，再用第二个线性变换收缩回原维度。这种设计得以探索更丰富的表示空间。此外，输入输出维度一致简化了架构，使多层堆叠无需在层间调整维度，更具可扩展性。

![图 4.10](/figures/ch04/figure-4-10.png)

> **图 4.10** 前馈神经网络中层输出的扩展与收缩示意：先由第一个线性层把输入从 768 扩展 4 倍到 3,072 个值，再由第二层把 3,072 个值压缩回 768 维表示。

如图 4.11 所示，我们已经实现了 LLM 的大部分构件。接下来讨论插入神经网络不同层之间的**捷径连接**（shortcut connections），它对改善深度神经网络架构的训练表现很重要。

## 4.4 添加捷径连接

讨论捷径连接背后的概念，它也称**跳跃连接**（skip connections）或**残差连接**（residual connections）。捷径连接最初是为计算机视觉中的深度网络（具体是残差网络）提出的，用于缓解梯度消失问题。梯度消失指梯度（训练中引导权重更新的量）在反向传播穿过各层时逐渐变小，导致靠前的层难以得到有效训练。

![图 4.12](/figures/ch04/figure-4-12.png)

> **图 4.12** 对比含 5 层、不含（左）与含捷径连接（右）的深度神经网络。捷径连接把某层的输入加到其输出上，实际上创建了一条绕过若干层的替代路径。梯度表示各层的平均绝对梯度值，我们在清单 4.5 中计算。

捷径连接通过跳过一层或多层，为梯度在网络中流动开辟一条更短的替代路径：把某一层的输出加到更后面一层的输出上，因此也叫跳跃连接。它们在训练反向传播中维持梯度流动至关重要。

下面用代码实现图 4.12 中的神经网络，看看如何在 `forward` 方法中添加捷径连接：

```python
class ExampleDeepNeuralNetwork(nn.Module):
    def __init__(self, layer_sizes, use_shortcut):
        super().__init__()
        self.use_shortcut = use_shortcut
        self.layers = nn.ModuleList([
            nn.Sequential(nn.Linear(layer_sizes[0], layer_sizes[1]), GELU()),
            nn.Sequential(nn.Linear(layer_sizes[1], layer_sizes[2]), GELU()),
            nn.Sequential(nn.Linear(layer_sizes[2], layer_sizes[3]), GELU()),
            nn.Sequential(nn.Linear(layer_sizes[3], layer_sizes[4]), GELU()),
            nn.Sequential(nn.Linear(layer_sizes[4], layer_sizes[5]), GELU())
        ])

    def forward(self, x):
        for layer in self.layers:
            layer_output = layer(x)
            if self.use_shortcut and x.shape == layer_output.shape:
                x = x + layer_output
            else:
                x = layer_output
        return x
```

这段代码实现了含 5 层的深度神经网络，每层由一个 `Linear` 层与 GELU 激活函数组成。前向传播中迭代地把输入穿过各层，若 `self.use_shortcut` 为 `True` 且形状匹配，则加上捷径连接。

用它初始化一个**不含**捷径连接的网络：每层接受 3 个输入值、返回 3 个输出值，最后一层返回单个输出值。再实现一个计算反向传播梯度的函数：

```python
def print_gradients(model, x):
    output = model(x)
    target = torch.tensor([[0.]])
    loss = nn.MSELoss()
    loss = loss(output, target)
    loss.backward()
    for name, param in model.named_parameters():
        if 'weight' in name:
            print(f"{name} has gradient mean of {param.grad.abs().mean().item()}")
```

这段代码指定损失函数衡量模型输出与用户指定目标（这里为简便取 0）的接近程度；调用 `loss.backward()` 时，PyTorch 为模型中每一层计算损失梯度。通过 `model.named_parameters()` 遍历权重参数：假设某层是 3 × 3 权重矩阵，就有 3 × 3 个梯度值，打印这些梯度的平均绝对值，得到每层一个梯度值，便于层间比较。简言之，`.backward()` 是 PyTorch 中便捷的方法，自动计算训练所需的损失梯度，无需自己实现梯度数学。

> **注** 若不熟悉梯度与神经网络训练概念，建议阅读附录 A 的 A.4 与 A.7 节。

先把 `print_gradients` 应用到不含跳跃连接的模型：

```python
layer_sizes = [3, 3, 3, 3, 3, 1]
sample_input = torch.tensor([[1., 0., -1.]])
torch.manual_seed(123)
model_without_shortcut = ExampleDeepNeuralNetwork(
    layer_sizes, use_shortcut=False
)
print_gradients(model_without_shortcut, sample_input)
```

输出：

```text
layers.0.0.weight has gradient mean of 0.00020173587836325169
layers.1.0.weight has gradient mean of 0.0001201116101583466
layers.2.0.weight has gradient mean of 0.0007152041653171182
layers.3.0.weight has gradient mean of 0.001398873864673078
layers.4.0.weight has gradient mean of 0.005049646366387606
```

可以看到，从最后一层（`layers.4`）向第一层（`layers.0`）推进时梯度越来越小，这就是梯度消失现象。

再实例化一个含跳跃连接的模型作比较：

```python
torch.manual_seed(123)
model_with_shortcut = ExampleDeepNeuralNetwork(
    layer_sizes, use_shortcut=True
)
print_gradients(model_with_shortcut, sample_input)
```

输出：

```text
layers.0.0.weight has gradient mean of 0.22169792652130127
layers.1.0.weight has gradient mean of 0.20694105327129364
layers.2.0.weight has gradient mean of 0.32896995544433594
layers.3.0.weight has gradient mean of 0.2665732502937317
layers.4.0.weight has gradient mean of 1.3258541822433472
```

最后一层（`layers.4`）的梯度仍大于其他层，但向第一层（`layers.0`）推进时梯度值保持稳定，没有缩小到可忽略的程度。

总之，捷径连接对克服深度神经网络中的梯度消失限制至关重要；它是 LLM 这类超大规模模型的核心构件，将在下一章训练 GPT 模型时保障跨层梯度稳定流动。

接下来把所有已讨论的概念（层归一化、GELU 激活、前馈模块、捷径连接）组合进 **Transformer 块**——这是编写 GPT 架构所需的最后一个构件。

![图 4.11](/figures/ch04/figure-4-11.png)

> **图 4.11** 构建 GPT 架构所需的各个构件，黑色对勾表示已经完成的部分。

## 4.5 在 Transformer 块中连接注意力层与线性层

现在实现 Transformer 块——GPT 及其他 LLM 架构的基础构件。在 1.24 亿参数的 GPT-2 架构中，这个块会重复十余次，它综合了此前讨论的多个概念：多头注意力、层归一化、dropout、前馈层与 GELU 激活。随后把这个 Transformer 块接入 GPT 架构其余部分。

![图 4.13](/figures/ch04/figure-4-13.png)

> **图 4.13** Transformer 块示意图：输入 token 已嵌入为 768 维向量，每行对应一个 token 的向量表示；Transformer 块的输出与输入同维，可继续送入 LLM 后续层。

其思想是：多头注意力块中的自注意力机制识别并分析输入序列各元素之间的关系；而前馈网络则在每个位置上独立地变换数据。二者结合，不仅带来更细致的输入理解与处理，也增强了模型处理复杂数据模式的整体能力。

代码中的 `TransformerBlock` 如下：

```python
class TransformerBlock(nn.Module):
    def __init__(self, cfg):
        super().__init__()
        self.att = MultiHeadAttention(
            d_in=cfg["emb_dim"],
            d_out=cfg["emb_dim"],
            context_length=cfg["context_length"],
            num_heads=cfg["n_heads"],
            dropout=cfg["drop_rate"],
            qkv_bias=cfg["qkv_bias"]
        )
        self.ff = FeedForward(cfg)
        self.norm1 = LayerNorm(cfg["emb_dim"])
        self.norm2 = LayerNorm(cfg["emb_dim"])
        self.drop_shortcut = nn.Dropout(cfg["drop_rate"])

    def forward(self, x):
        shortcut = x
        x = self.norm1(x)
        x = self.att(x)
        x = self.drop_shortcut(x)
        x = x + shortcut  # 把原始输入加回

        shortcut = x
        x = self.norm2(x)
        x = self.ff(x)
        x = self.drop_shortcut(x)
        x = x + shortcut  # 把原始输入加回
        return x
```

清单 4.6 GPT 的 Transformer 块组件。给定的代码用 PyTorch 定义了 `TransformerBlock` 类，包含多头注意力机制（`MultiHeadAttention`）和前馈网络（`FeedForward`），二者都根据传入的配置字典 `cfg`（如 `GPT_CONFIG_124M`）配置。在这两个组件之前各施加一次层归一化，之后各施加一次 dropout 以正则化模型、防止过拟合；这称为 **Pre-LayerNorm**。较老的架构（如原始 Transformer）是在自注意力与前馈网络**之后**施加层归一化，即 Post-LayerNorm，通常导致更差的训练动态。

`forward` 方法中，每个组件后都紧跟一条捷径连接，把块的输入加到输出上；这一关键特征有助于训练时梯度流经网络，改善深层模型的学习（见 4.4 节）。

用前面定义的 `GPT_CONFIG_124M` 实例化一个 Transformer 块并喂入示例数据：

```python
torch.manual_seed(123)
x = torch.rand(2, 4, 768)  # 创建形状为 [batch_size, num_tokens, emb_dim] 的示例输入
block = TransformerBlock(GPT_CONFIG_124M)
output = block(x)
print("Input shape:", x.shape)
print("Output shape:", output.shape)
```

输出：

```text
Input shape: torch.Size([2, 4, 768])
Output shape: torch.Size([2, 4, 768])
```

可以看到 Transformer 块在输出中保持了输入维度，说明 Transformer 架构处理数据序列时在网络中始终不改变其形状。这种形状保持并非偶然，而是设计的关键：它使该架构能广泛应用于各类序列到序列任务，每个输出向量与一个输入向量一一对应。不过输出向量是上下文向量，封装了整个输入序列的信息（见第 3 章）；因此尽管序列的物理维度（长度与特征大小）穿过 Transformer 块后不变，每个输出向量的内容已被重新编码，融入了全序列的上下文信息。

实现 Transformer 块后，编写 GPT 架构所需的全部构件都已齐备。如图 4.14 所示，Transformer 块整合了层归一化、前馈网络、GELU 激活与捷径连接，它将构成 GPT 架构的主体。

![图 4.14](/figures/ch04/figure-4-14.png)

> **图 4.14** 构建 GPT 架构所需的各个构件，黑色对勾表示已完成的部分。

## 4.6 编写 GPT 模型

本章开头以 `DummyGPTModel` 给出了 GPT 架构的全局视图：展示了 GPT 模型的输入输出，但内部构件仍是用 `DummyTransformerBlock` 与 `DummyLayerNorm` 类占位的黑箱。

现在用此前真正编写的 `TransformerBlock` 与 `LayerNorm` 类替换这些占位符，组装出可完整运行的原始 1.24 亿参数版 GPT-2。第 5 章将预训练一个 GPT-2 模型，第 6 章加载 OpenAI 的预训练权重。

在代码中组装 GPT-2 模型之前，先看它的整体结构（图 4.15），其中包含目前讨论过的所有概念。可以看到，Transformer 块在 GPT 模型架构中重复多次：在 1.24 亿参数的 GPT-2 模型中重复 12 次，由 `GPT_CONFIG_124M` 中的 `n_layers` 指定；在 15.42 亿参数的最大 GPT-2 模型中重复 48 次。

最后一个 Transformer 块的输出经过最终层归一化，再进入线性输出层；该层把 Transformer 的输出映射到高维空间（此处为 50,257 维，对应模型词表大小），以预测序列中的下一个 token。

图 4.15 展示了完整架构，接下来编写代码：

![图 4.15](/figures/ch04/figure-4-15.png)

> **图 4.15** GPT 模型架构概览，展示数据流经 GPT 模型的过程：从底部开始，分词后的文本先转换为 token 嵌入，再叠加位置嵌入；合成后的张量穿过中间一系列上下堆叠、重复 12 次的 Transformer 块（每个包含多头注意力与前馈神经网络层，以及 dropout 与层归一化），最后经最终层归一化与线性输出层产出 logits。

```python
class GPTModel(nn.Module):
    def __init__(self, cfg):
        super().__init__()
        self.tok_emb = nn.Embedding(cfg["vocab_size"], cfg["emb_dim"])
        self.pos_emb = nn.Embedding(cfg["context_length"], cfg["emb_dim"])
        self.drop_emb = nn.Dropout(cfg["drop_rate"])
        self.trf_blocks = nn.Sequential(
            *[TransformerBlock(cfg) for _ in range(cfg["n_layers"])]
        )
        self.final_norm = LayerNorm(cfg["emb_dim"])
        self.out_head = nn.Linear(
            cfg["emb_dim"], cfg["vocab_size"], bias=False
        )

    def forward(self, in_idx):
        batch_size, seq_len = in_idx.shape
        tok_embeds = self.tok_emb(in_idx)
        pos_embeds = self.pos_emb(
            torch.arange(seq_len, device=in_idx.device)
        )
        x = tok_embeds + pos_embeds
        x = self.drop_emb(x)
        x = self.trf_blocks(x)
        x = self.final_norm(x)
        logits = self.out_head(x)
        return logits
```

清单 4.7 GPT 模型架构实现。多亏了 `TransformerBlock` 类，`GPTModel` 类相当小巧紧凑。`__init__` 构造函数按配置字典 `cfg` 初始化 token 与位置嵌入层，把输入 token 索引转为稠密向量并加入位置信息（见第 2 章）；接着按 `cfg` 指定的层数创建 `TransformerBlock` 的顺序堆叠，之后是 `LayerNorm` 层规范化 Transformer 块输出以稳定学习；最后定义无偏置的线性输出头，把 Transformer 输出投影到分词器词表空间，为每个 token 生成 logits。`forward` 方法接收一批输入 token 索引，计算嵌入、叠加位置嵌入、穿过 Transformer 块、归一化最终输出，再计算 logits（表示下一个 token 的未归一化概率）。下一节把这些 logits 转成 token 与文本输出。其中 `device=in_idx.device` 使模型能根据输入数据所在设备选择 CPU 或 GPU。

现在用 `GPT_CONFIG_124M` 初始化 1.24 亿参数的 GPT 模型，并送入前面创建的批次文本输入：

```python
torch.manual_seed(123)
model = GPTModel(GPT_CONFIG_124M)
out = model(batch)
print("Input batch:\n", batch)
print("\nOutput shape:", out.shape)
print(out)
```

代码打印输入批次内容，随后是输出张量：

```text
Input batch: tensor([[6109, 3626, 6100, 345],
                     [6109, 1110, 6622, 257]])
Output shape: torch.Size([2, 4, 50257])
tensor([[[ 0.3613,  0.4222, -0.0711, ...,  0.3483,  0.4661, -0.2838],
         [-0.1792, -0.5660, -0.9485, ...,  0.0477,  0.5181, -0.3168],
         [ 0.7120,  0.0332,  0.1085, ...,  0.1018, -0.4327, -0.2553],
         [-1.0076,  0.3418, -0.1190, ...,  0.7195,  0.4023,  0.0532]],
        [[-1.0908,  0.1798, -0.9484, ..., -1.6047,  0.2439, -0.4530],
         [-0.7860,  0.5581, -0.0610, ...,  0.4835, -0.0077,  1.6621],
         [ 0.3567,  1.2698, -0.6398, ..., -0.0162, -0.1296,  0.3717],
         [-0.2407, -0.7349, -0.5102, ...,  2.0057, -0.3694,  0.1814]]],
       grad_fn=<UnsafeViewBackward0>)
```

输出张量形状为 `[2, 4, 50257]`，因为输入是两条各含 4 个 token 的文本；最后一维 50,257 对应分词器词表大小。

在编写把模型输出转为文本的函数之前，先分析一下模型规模。用 `numel()`（「number of elements」的缩写）统计模型参数张量中的元素总数：

```python
total_params = sum(p.numel() for p in model.parameters())
print(f"Total number of parameters: {total_params:,}")
```

结果为：

```text
Total number of parameters: 163,009,536
```

细心的读者可能注意到差异：前面说的是初始化一个 1.24 亿参数的 GPT 模型，为什么实际有 1.63 亿？原因在于原始 GPT-2 架构采用的**权重绑定**（weight tying）：输出层复用 token 嵌入层的权重。查看刚才初始化的 token 嵌入层与线性输出层形状：

```python
print("Token embedding layer shape:", model.tok_emb.weight.shape)
print("Output layer shape:", model.out_head.weight.shape)
```

两层的权重张量形状相同：

```text
Token embedding layer shape: torch.Size([50257, 768])
Output layer shape: torch.Size([50257, 768])
```

因为词表有 50,257 行，这两个层都非常大。按权重绑定规则，从总参数中减去输出层的参数量：

```python
total_params_gpt2 = (
    total_params - sum(p.numel() for p in model.out_head.parameters())
)
print(f"Number of trainable parameters considering weight tying: {total_params_gpt2:,}")
```

输出：

```text
Number of trainable parameters considering weight tying: 124,412,160
```

可见模型现在是 1.24 亿参数，与原始 GPT-2 规模吻合。权重绑定降低了整体内存占用与计算复杂度；但根据我的经验，使用独立的 token 嵌入层与输出层会带来更好的训练与模型表现，因此 `GPTModel` 实现中采用独立层，现代 LLM 也大多如此。第 6 章加载 OpenAI 预训练权重时会重新实现权重绑定。

> **练习 4.1 前馈模块与注意力模块的参数量**
> 计算并比较前馈模块与多头注意力模块各自包含的参数数量。

最后，计算 `GPTModel` 中 1.63 亿参数的内存需求：

```python
total_size_bytes = total_params * 4       # 假设 float32，每参数 4 字节
total_size_mb = total_size_bytes / (1024 * 1024)
print(f"Total size of the model: {total_size_mb:.2f} MB")
```

结果：

```text
Total size of the model: 621.83 MB
```

假设每个参数是占 4 字节的 32 位浮点数，1.63 亿参数共需 621.83 MB——即便相对较小的 LLM，所需存储容量也相当可观。

现在已实现 `GPTModel` 架构，知道它输出形状为 `[batch_size, num_tokens, vocab_size]` 的数值张量；接下来编写把这些输出张量转换为文本的代码。

## 4.7 生成文本

现在实现把 GPT 模型的张量输出转回文本的代码。开始前简要回顾：像 LLM 这样的生成式模型是如何逐个词（或 token）生成文本的。

![图 4.16](/figures/ch04/figure-4-16.png)

> **图 4.16** 给定输入上下文（如「Hello, I am」），GPT 模型逐步生成文本的过程：每一次迭代输入上下文都会增长，使模型生成连贯、贴合语境的文本。到第 6 次迭代，模型构造出完整句子「Hello, I am a model ready to help.」。我们目前的 `GPTModel` 输出形状为 `[batch_size, num_token, vocab_size]`，接下来要问：GPT 模型如何从这些输出张量变成生成文本？

![图 4.17](/figures/ch04/figure-4-17.png)

> **图 4.17** 展示 token 生成过程中的单次迭代：把输入文本编码为 token ID 送入 GPT 模型；取对应下一个 token 的向量，经 softmax 转为概率分布；找到最大值所在索引即 token ID；再解码回文本，得到下一个 token；最后把这个 token 追加到之前输入后，构成下一轮的新输入序列。

> **练习 4.2 初始化更大的 GPT 模型**
> 我们初始化了 1.24 亿参数的 GPT 模型，即「GPT-2 small」。除了更新配置文件外不做任何代码修改，使用 `GPTModel` 类实现 GPT-2 medium（1,024 维嵌入、24 个 Transformer 块、16 个多头注意力头）、GPT-2 large（1,280 维嵌入、36 个块、20 个头）与 GPT-2 XL（1,600 维嵌入、48 个块、25 个头）。加分题：计算每个 GPT 模型的总参数量。

从输出张量到生成文本涉及若干步骤（图 4.17）：解码输出张量、基于概率分布选取 token、把 token 转为人类可读文本。

实际中我们会重复该过程许多次（如图 4.16），直到达到用户指定的生成 token 数。代码实现如下：

```python
def generate_text_simple(model, idx, max_new_tokens, context_size):
    for _ in range(max_new_tokens):
        idx_cond = idx[:, -context_size:]  # 超过支持长度时裁剪上下文
        with torch.no_grad():
            logits = model(idx_cond)
        logits = logits[:, -1, :]           # 只关注最后一个时间步
        probas = torch.softmax(logits, dim=-1)
        idx_next = torch.argmax(probas, dim=-1, keepdim=True)
        idx = torch.cat((idx, idx_next), dim=1)  # 把采样索引追加到序列
    return idx
```

这段代码演示了用 PyTorch 实现语言模型生成循环的简单方式：迭代指定 number of new tokens，把当前上下文裁剪到模型最大上下文长度，计算预测，再按最高概率选取下一个 token。

这里用 softmax 把 logits 转成概率分布，再用 `torch.argmax` 找出最大值位置。由于 softmax 是单调函数（保持输入顺序），其输出最大值所在位置与 logits 中最大值所在位置相同；因此实践中 softmax 步骤是冗余的，完全可以直接对 logits 做 `argmax`。这里保留转换是为了完整演示从 logits 到概率的过程，帮助直观理解模型生成最可能下一个 token——这称为**贪心解码**（greedy decoding）。下一章编写 GPT 训练代码时，会引入额外的采样技术修改 softmax 输出，使模型不总是选择最可能的 token，为生成文本带来变化与创造性。

以 `"Hello, I am"` 为上下文，先把输入上下文编码为 token ID：

```python
start_context = "Hello, I am"
encoded = tokenizer.encode(start_context)
print("encoded:", encoded)
encoded_tensor = torch.tensor(encoded).unsqueeze(0)  # 添加批次维度
print("encoded_tensor.shape:", encoded_tensor.shape)
```

编码后的 ID 为：

```text
encoded: [15496, 11, 314, 716]
encoded_tensor.shape: torch.Size([1, 4])
```

接着把模型设为 `.eval()` 模式（禁用仅在训练时使用的 dropout 等随机组件），对编码后的输入张量调用 `generate_text_simple`：

```python
model.eval()  # 不训练模型时禁用 dropout
out = generate_text_simple(
    model=model,
    idx=encoded_tensor,
    max_new_tokens=6,
    context_size=GPT_CONFIG_124M["context_length"]
)
print("Output:", out)
print("Output length:", len(out[0]))
```

得到的输出 token ID 为：

```text
Output: tensor([[15496, 11, 314, 716, 27018, 24086, 47843, 30961, 42348, 7267]])
Output length: 10
```

![图 4.18](/figures/ch04/figure-4-18.png)

> **图 4.18** token 预测循环的 6 次迭代：模型以一串初始 token ID 为输入，预测下一个 token，并将其追加到输入序列供下一轮使用。（为便于理解，token ID 也译成了对应文本。）

用分词器的 `.decode` 方法把 ID 转回文本：

```python
decoded_text = tokenizer.decode(out.squeeze(0).tolist())
print(decoded_text)
```

模型输出的文本形式为：

```text
Hello, I am Featureiman Byeswickattribute argue
```

可以看到，模型生成的是胡言乱语，与连贯的「Hello, I am a model ready to help.」相去甚远。怎么回事？原因是**我们还没有训练它**：目前只实现了 GPT 架构，用初始随机权重初始化了一个 GPT 模型实例。模型训练本身是个大话题，下一章就来攻克。

## 小结

- 层归一化通过保证每层输出具有一致的均值与方差来稳定训练。
- 捷径连接跳过一层或多层，把某层输出直接馈入更深层，有助于缓解训练 LLM 等深度神经网络时的梯度消失问题。
- Transformer 块是 GPT 模型的核心结构组件，把带掩码的多头注意力模块与使用 GELU 激活的全连接前馈网络结合起来。
- GPT 模型是含有许多重复 Transformer 块、参数量达数百万至数十亿的 LLM。
- GPT 模型有不同规模，例如 1.24 亿、3.45 亿、7.62 亿与 15.42 亿参数，都可用同一个 `GPTModel` Python 类实现。
- 类似 GPT 的 LLM 的文本生成能力，是根据给定输入上下文逐 token 顺序预测，再把输出张量解码为人类可读文本。
- 未经训练的 GPT 模型会生成不连贯的文本，这凸显了模型训练对连贯文本生成的重要性。

> **练习 4.3 使用独立的 dropout 参数**
> 本章开头在 `GPT_CONFIG_124M` 字典中定义了全局 `drop_rate`，统一设置 `GPTModel` 架构中多处 dropout 率。请修改代码，为模型架构中各个 dropout 层分别指定独立的 dropout 值。（提示：使用 dropout 层的位置有三处：嵌入层、捷径层与多头注意力模块。）
