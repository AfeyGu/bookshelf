# 第 5 章 在无标注数据上预训练

至此，我们已实现数据采样与注意力机制，并编写了 LLM 架构。现在是时候实现训练函数并对 LLM 进行预训练了。我们将学习基本的模型评估技术，用以衡量生成文本的质量——这是在训练过程中优化 LLM 的前提。此外，还会讨论如何加载预训练权重，为 LLM 的微调打下扎实起点。图 5.1 给出了整体计划，高亮了本章要讨论的内容。

### 本章内容

- 计算训练集与验证集损失，评估训练过程中 LLM 生成文本的质量
- 实现训练函数并预训练 LLM
- 保存与加载模型权重，以便继续训练 LLM
- 加载来自 OpenAI 的预训练权重

## 5.1 评估生成式文本模型

在简要回顾第 4 章的文本生成之后，我们会为文本生成配置好 LLM，然后讨论评估生成文本质量的基本方法，接着计算训练损失与验证损失。图 5.2 展示了本章涵盖的主题，其中前三个步骤已高亮。

> **权重参数** 在 LLM 及其他深度学习模型中，「权重」指学习过程所调整的可训练参数，也称权重参数或简称参数。在 PyTorch 等框架中，这些权重存储在线性层里；第 3 章用它们实现了多头注意力模块，第 4 章用它们实现了 `GPTModel`。初始化一个层（`new_layer = torch.nn.Linear(...)`）后，可通过 `.weight` 属性访问其权重（`new_layer.weight`）。此外，PyTorch 允许通过 `model.parameters()` 直接访问模型全部可训练参数（含权重与偏置），稍后实现模型训练时会用到。

![图 5.1](/figures/ch05/figure-5-1.png)

> **图 5.1** 编写 LLM 的三个主要阶段。本章聚焦阶段 2：预训练 LLM（第 4 步），包括实现训练代码（第 5 步）、评估性能（第 6 步），以及保存与加载模型权重（第 7 步）。

![图 5.2](/figures/ch05/figure-5-2.png)

> **图 5.2** 本章主题概览：先回顾文本生成（第 1 步），再讨论基本模型评估技术（第 2 步）以及训练集与验证集损失（第 3 步）。

### 5.1.1 用 GPT 生成文本

配置好 LLM，简要回顾第 4 章实现的文本生成流程。先用 `GPTModel` 类与 `GPT_CONFIG_124M` 字典（见第 4 章）初始化稍后要评估和训练的 GPT 模型：

```python
import torch
from chapter04 import GPTModel

GPT_CONFIG_124M = {
    "vocab_size": 50257,
    "context_length": 256,   # 缩短上下文长度
    "emb_dim": 768,
    "n_heads": 12,
    "n_layers": 12,
    "drop_rate": 0.1,
    "qkv_bias": False
}
torch.manual_seed(123)
model = GPTModel(GPT_CONFIG_124M)
model.eval()
```

与上一章相比，唯一的调整是把 `context_length` 从 1,024 缩短到 256 个 token，以降低训练计算需求，使训练能在普通笔记本电脑上完成。原始的 1.24 亿参数 GPT-2 配置为支持最多 1,024 个 token；训练完成后，我们会更新上下文长度设置并加载为 1,024 token 上下文配置的预训练权重。（也可以把 dropout 设为 0，这是常见做法。）

使用 `GPTModel` 实例，沿用第 4 章的 `generate_text_simple` 函数，并引入两个便捷函数 `text_to_token_ids` 与 `token_ids_to_text`，用于文本与 token 表示之间的转换——本章会反复用到。

![图 5.3](/figures/ch05/figure-5-3.png)

> **图 5.3** 生成文本涉及三步：先用分词器把文本编码为 token ID，再由 LLM 处理为 logit 向量，最后把 logit 向量转回 token ID 并由分词器解码成文本。

清单 5.1 文本与 token ID 转换工具函数：

```python
import tiktoken
from chapter04 import generate_text_simple

def text_to_token_ids(text, tokenizer):
    encoded = tokenizer.encode(text, allowed_special={'<|endoftext|>'})
    encoded_tensor = torch.tensor(encoded).unsqueeze(0)  # 添加批次维度
    return encoded_tensor

def token_ids_to_text(token_ids, tokenizer):
    flat = token_ids.squeeze(0)  # 去掉批次维度
    return tokenizer.decode(flat.tolist())

start_context = "Every effort moves you"
tokenizer = tiktoken.get_encoding("gpt2")
token_ids = generate_text_simple(
    model=model,
    idx=text_to_token_ids(start_context, tokenizer),
    max_new_tokens=10,
    context_size=GPT_CONFIG_124M["context_length"]
)
print("Output text:\n", token_ids_to_text(token_ids, tokenizer))
```

使用这段代码，模型生成如下文本：

```text
Output text: Every effort moves you rentingetic wasn? refres RexMeCHicular stren
```

显然模型尚未产出连贯文本，因为它还没经过训练。要定义怎样的文本算「连贯」或「高质量」，必须实现一种数值化方法来评估生成内容；这让我们能在整个训练过程中监控并提升模型表现。

接下来计算生成输出的损失指标，作为训练进度与成功与否的指标；后续章节微调 LLM 时，还会介绍评估模型质量的其他方法。

### 5.1.2 计算文本生成损失

现在通过一个实际例子逐步探讨如何在训练中以数值评估文本质量，即计算文本生成损失。先简要回顾数据加载与 `generate_text_simple` 函数生成文本的方式。

![图 5.4](/figures/ch05/figure-5-4.png)

> **图 5.4** 用 7 个 token 的小词表（为适应单页版面）概述从输入文本到 LLM 生成文本的五步流程：用词表把输入文本映射为 token ID；对每个输入 token 得到 7 维概率行向量；用 `argmax` 找出每行概率最大的索引位置；取得所有预测 token ID；再通过逆词表映射回文本。我们的 `GPTModel` 实际使用 50,257 词的大词表，因此后续代码中的 token ID 范围是 0 到 50,256，而非 0 到 6。为简化，图中只展示一条输入文本（"every effort moves"），下面的实操示例会使用两条输入（"every effort moves" 与 "I really like"）。

考虑这两条已映射为 token ID 的输入示例（图 5.4，步骤 1）：

```python
inputs = torch.tensor([[16833, 3626, 6100],  # ["every effort moves",
                       [40, 1107, 588]])    #  "I really like"]
```

与输入对应，目标 `targets` 包含我们希望模型产出的 token ID：

```python
targets = torch.tensor([[3626, 6100, 345],   # [" effort moves you",
                        [1107, 588, 11311]]) #  " really like chocolate"]
```

注意目标就是输入向前平移一个位置——第 2 章实现数据加载器时已介绍过这一策略，它对教模型预测序列中的下一个 token 至关重要。

现在把输入送入模型，为两条各含 3 个 token 的输入计算 logits 向量，再施加 softmax 把 logits 转为概率分数（`probas`；图 5.4，步骤 2）：

```python
with torch.no_grad():  # 尚未训练，禁用梯度跟踪
    logits = model(inputs)
probas = torch.softmax(logits, dim=-1)
print(probas.shape)
```

概率张量的维度为：

```text
torch.Size([2, 3, 50257])
```

第一个数 2 对应输入中的两条样本（即批大小）；第二个数 3 对应每条输入的 token 数；最后一维对应词表大小决定的嵌入维度。经 softmax 把 logits 转为概率后，`generate_text_simple` 再把概率分数转回文本（图 5.4，步骤 3–5）。

对概率分数施加 `argmax` 得到对应 token ID（步骤 3 与 4）：

```python
token_ids = torch.argmax(probas, dim=-1, keepdim=True)
print("Token IDs:\n", token_ids)
```

因为有两条输入批次、每条 3 个 token，对概率分数施加 `argmax`（图 5.4，步骤 3）得到两组输出，每组 3 个预测 token ID：

```text
Token IDs:
tensor([[[16657],
         [  339],
         [42826]],
        [[49906],
         [29669],
         [41751]]])
```

最后，步骤 5 把 token ID 转回文本：

```python
print(f"Targets batch 1: {token_ids_to_text(targets[0], tokenizer)}")
print(f"Outputs batch 1: {token_ids_to_text(token_ids[0].flatten(), tokenizer)}")
```

解码后发现输出 token 与希望模型生成的目标 token 相差甚远：

```text
Targets batch 1: effort moves you
Outputs batch 1: Armed heNetflix
```

模型产生随机文本，因为它尚未训练。现在希望通过一个**损失**（图 5.5）以数值评估模型生成文本的性能：这不仅用于衡量生成质量，也是实现训练函数、据此更新模型权重以改进生成文本的基石。

![图 5.5](/figures/ch05/figure-5-5.png)

> **图 5.5** 本章主题概览：已完成第 1 步（文本生成），现在准备实现文本评估函数（第 2 步）。

我们实现的文本评估过程（图 5.5 所示）之一是衡量「生成 token 与正确预测（目标）相差多远」。稍后实现的训练函数会利用这一信息调整模型权重，使生成文本更接近（理想情况下匹配）目标文本。

模型训练的目标是**提高正确目标 token ID 对应位置的 softmax 概率**，如图 5.6 所示。这个 softmax 概率也用于接下来要实现的评估指标，以数值评估模型生成输出：正确位置概率越高越好。

![图 5.6](/figures/ch05/figure-5-6.png)

> **图 5.6** 训练前，模型产生随机的下一 token 概率向量；模型训练的目标是确保高亮的目标 token ID 对应的概率值最大化。

记住图 5.6 为了塞进单张图，展示的是 7 词小词表的 softmax 概率，因此初始随机值在 $1/7 \approx 0.14$ 附近。而 GPT-2 模型实际词表有 50,257 个 token，所以大多数初始概率在 $1/50{,}257 \approx 0.00002$ 附近。

对两条输入文本，可用以下代码打印目标 token 对应的初始 softmax 概率分数：

```python
text_idx = 0
target_probas_1 = probas[text_idx, [0, 1, 2], targets[text_idx]]
print("Text 1:", target_probas_1)
text_idx = 1
target_probas_2 = probas[text_idx, [0, 1, 2], targets[text_idx]]
print("Text 2:", target_probas_2)
```

每个批次中三个目标 token ID 的概率为：

```text
Text 1: tensor([7.4541e-05, 3.1061e-05, 1.1563e-05])
Text 2: tensor([1.0337e-05, 5.6776e-05, 4.7559e-06])
```

训练 LLM 的目标是最大化正确 token 的似然，即提高它相对于其他 token 的概率，从而确保 LLM 稳定选中目标 token（本质上就是句子中的下一个词）作为生成的下一个 token。

接下来计算两条示例批次的概率分数 `target_probas_1` 与 `target_probas_2` 的损失，主要步骤见图 5.7。由于步骤 1–3 已完成（得到目标 token 概率），现在执行步骤 4：对概率分数取对数：

```python
log_probas = torch.log(torch.cat((target_probas_1, target_probas_2)))
print(log_probas)
```

得到：

```text
tensor([ -9.5042, -10.3796, -11.3677, -11.4798, -9.7764, -12.2561])
```

![图 5.7](/figures/ch05/figure-5-7.png)

> **图 5.7** 计算损失涉及若干步骤：步骤 1–3 已算出目标张量对应的 token 概率；步骤 4–6 对这些概率取对数并求平均。

在数学优化中，处理概率的对数比直接处理概率分数更易于操作（超出本书范围，附录 B 中给出了相关讲座的进一步说明）。

接着把这些对数概率取平均，合并为单一分数（图 5.7，步骤 5）：

```python
avg_log_probas = torch.mean(log_probas)
print(avg_log_probas)
```

结果为 `tensor(-10.7940)`。目标是通过更新模型权重让平均对数概率尽可能接近 0；不过深度学习中的常见做法不是把平均对数概率推高到 0，而是把**负平均对数概率**降到 0，即乘以 −1（图 5.7，步骤 6）：

```python
neg_avg_log_probas = avg_log_probas * -1
print(neg_avg_log_probas)
```

打印 `tensor(10.7940)`。在深度学习中，把负值 −10.7940 变成 10.7940 的这一量称为**交叉熵损失**（cross entropy loss）。PyTorch 内置了 `cross_entropy` 函数，能一步完成图 5.7 中的全部六步。

> **反向传播** 如何最大化目标 token 对应的 softmax 概率？大体上说，就是更新模型权重，让模型对想生成的 token ID 输出更高的值。权重更新通过**反向传播**（backpropagation）完成——训练深度神经网络的标准技术（更多细节见附录 A 的 A.3 至 A.7 节）。反向传播需要一个损失函数，计算模型预测输出（此处为目标 token ID 对应的概率）与期望输出之间的差距，衡量预测偏离目标的程度。
>
> **交叉熵损失** 交叉熵是机器学习与深度学习中常用的度量，衡量两个概率分布之间的差异——通常是标签的真实分布（此处为数据集中的 token）与模型的预测分布（如 LLM 生成的 token 概率）。在 PyTorch 中，`cross_entropy` 为离散结果计算这一度量，相当于给定模型生成概率时目标 token 的负平均对数概率；因此实践中「交叉熵」与「负平均对数概率」常可互换使用。

在应用 `cross_entropy` 之前，回顾一下 logits 与目标张量的形状：

```python
print("Logits shape:", logits.shape)
print("Targets shape:", targets.shape)
```

结果是：

```text
Logits shape: torch.Size([2, 3, 50257])
Targets shape: torch.Size([2, 3])
```

logits 是三维（批大小、token 数、词表大小），目标是二维（批大小、token 数）。PyTorch 的 `cross_entropy` 要求沿批次维度把它们展平：

```python
logits_flat = logits.flatten(0, 1)
targets_flat = targets.flatten()
print("Flattened logits:", logits_flat.shape)
print("Flattened targets:", targets_flat.shape)
loss = torch.nn.functional.cross_entropy(logits_flat, targets_flat)
print(loss)
```

展平后的维度为：

```text
Flattened logits: torch.Size([6, 50257])
Flattened targets: torch.Size([6])
```

记住：目标是希望 LLM 生成的 token ID，logits 是进入 softmax 得到概率前的未缩放模型输出。前面我们手动施加 softmax、选取目标 ID 对应概率、计算负平均对数概率；PyTorch 的 `cross_entropy` 把全部步骤一次完成，得到与之前手动计算相同的结果：

```text
tensor(10.7940)
```

> **困惑度（Perplexity）** 困惑度常与交叉熵损失一起用于评估语言建模等任务中模型的表现，能更直观地理解模型预测下一个 token 时的不确定性。它衡量模型预测的概率分布与数据集中词的实际分布的吻合程度；与损失类似，困惑度越低表示预测越接近真实分布。计算方式为 `perplexity = torch.exp(loss)`，对上述损失得到 `tensor(48725.8203)`。它常比原始损失值更易解释：表示模型每一步在约 48,725 个 token 中不确定该生成哪一个。

至此我们为两条小文本输入计算了损失。接下来把损失计算应用到整个训练集与验证集。

### 5.1.3 计算训练集与验证集损失

首先要准备用于训练 LLM 的训练集与验证集；然后如图 5.8 所示，计算训练集与验证集的交叉熵——这是模型训练过程的重要组成部分。

这里使用一份很小的文本数据集：第 2 章已用过的 Edith Wharton 短篇小说《The Verdict》。选用公有领域文本规避了使用权问题；使用这么小的数据集能让代码示例在普通笔记本上几分钟内跑完，无需高端 GPU，特别适合教学。

![图 5.8](/figures/ch05/figure-5-8.png)

> **图 5.8** 完成步骤 1 与 2（含交叉熵损失计算）后，现在把这一损失计算应用到将用于模型训练的整个文本数据集上。

> **注** 有兴趣的读者还可以使用本书补充代码，准备一个包含超过 60,000 本古登堡计划公有领域书籍的更大规模数据集来训练 LLM（详见附录 D）。

加载《The Verdict》：

```python
file_path = "the-verdict.txt"
with open(file_path, "r", encoding="utf-8") as file:
    text_data = file.read()
total_characters = len(text_data)
total_tokens = len(tokenizer.encode(text_data))
print("Characters:", total_characters)
print("Tokens:", total_tokens)
```

输出：

```text
Characters: 20479
Tokens: 5145
```

只有 5,145 个 token 看似太小、不足以训练 LLM；但如前所述，这是出于教学目的，让代码几分钟而非几周即可运行。此外稍后还会从 OpenAI 加载预训练权重进 `GPTModel`。

> **预训练 LLM 的成本** 作为尺度参照，考虑 70 亿参数的 Llama 2 模型（一个较流行的开放 LLM）：它在昂贵的 A100 GPU 上耗费了 184,320 GPU 小时，处理了 2 万亿 token。写作时 AWS 上 8 × A100 云服务器约每小时 30 美元，粗算总训练成本约 69 万美元（184,320 小时 ÷ 8 × 30 美元）。

接下来把数据集划分为训练集与验证集，并使用第 2 章的数据加载器准备训练批次（图 5.9）。为适应版面，图中用 `max_length=6`；实际数据加载器会把 `max_length` 设为 LLM 支持的 256 token 上下文长度，让模型在训练中看到更长的文本。

![图 5.9](/figures/ch05/figure-5-9.png)

> **图 5.9** 准备数据加载器时，先把输入文本分为训练集与验证集，再分词（为简化仅展示训练集部分），把分词结果切成指定长度（此处为 6）的块，最后打乱行并组织成批次（此处批大小 2）供模型训练。

> **注** 为简洁与高效，我们用大小相近的文本块训练模型；实践中，用变长输入训练 LLM 也有助于提升其在使用时对各类输入的泛化能力。

先定义 `train_ratio`，用 90% 数据训练、10% 作为训练期间的模型评估验证数据：

```python
train_ratio = 0.90
split_idx = int(train_ratio * len(text_data))
train_data = text_data[:split_idx]
val_data = text_data[split_idx:]
```

用 `train_data` 与 `val_data` 子集，复用第 2 章的 `create_dataloader_v1` 创建对应的数据加载器：

```python
from chapter02 import create_dataloader_v1
torch.manual_seed(123)
train_loader = create_dataloader_v1(
    train_data,
    batch_size=2,
    max_length=GPT_CONFIG_124M["context_length"],
    stride=GPT_CONFIG_124M["context_length"],
    drop_last=True,
    shuffle=True,
    num_workers=0
)
val_loader = create_dataloader_v1(
    val_data,
    batch_size=2,
    max_length=GPT_CONFIG_124M["context_length"],
    stride=GPT_CONFIG_124M["context_length"],
    drop_last=False,
    shuffle=False,
    num_workers=0
)
```

作为可选检查，遍历数据加载器确认创建正确：

```python
print("Train loader:")
for x, y in train_loader:
    print(x.shape, y.shape)
print("\nValidation loader:")
for x, y in val_loader:
    print(x.shape, y.shape)
```

应看到如下输出：

```text
Train loader:
torch.Size([2, 256]) torch.Size([2, 256])
... (共 9 行)
Validation loader:
torch.Size([2, 256]) torch.Size([2, 256])
```

由于数据集很小，这里用了相对较小的批大小以降低计算资源需求；实践中用 1,024 或更大的批大小训练 LLM 并不少见。可以看到有 9 个训练批次（每批 2 条样本、256 个 token），而只分配了 10% 数据作验证，因此只有 1 个验证批次（含 2 条输入示例）。如预期，输入 `x` 与目标 `y` 形状相同，因为目标是输入平移一个位置（见第 2 章）。

接下来实现一个工具函数，计算训练/验证加载器返回的单个批次的交叉熵损失：

```python
def calc_loss_batch(input_batch, target_batch, model, device):
    input_batch = input_batch.to(device)
    target_batch = target_batch.to(device)
    logits = model(input_batch)
    loss = torch.nn.functional.cross_entropy(
        logits.flatten(0, 1), target_batch.flatten()
    )
    return loss
```

清单 5.2 计算训练集与验证集损失的函数。转移到指定设备使数据可送到 GPU。

再用 `calc_loss_batch` 实现 `calc_loss_loader`，计算给定数据加载器采样所有批次的损失：

```python
def calc_loss_loader(data_loader, model, device, num_batches=None):
    total_loss = 0.
    if len(data_loader) == 0:
        return float("nan")
    elif num_batches is None:
        num_batches = len(data_loader)
    else:
        num_batches = min(num_batches, len(data_loader))
    for i, (input_batch, target_batch) in enumerate(data_loader):
        if i < num_batches:
            loss = calc_loss_batch(input_batch, target_batch, model, device)
            total_loss += loss.item()
        else:
            break
    return total_loss / num_batches
```

默认情况下，`calc_loss_loader` 遍历给定加载器的所有批次，把损失累加到 `total_loss`，再除以总批次数得平均；也可通过 `num_batches` 指定较少批次以加快训练期间的评估。

实际应用到训练集与验证集加载器：

```python
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
model.to(device)
with torch.no_grad():  # 尚未训练，禁用梯度跟踪以提高效率
    train_loss = calc_loss_loader(train_loader, model, device)
    val_loss = calc_loss_loader(val_loader, model, device)
print("Training loss:", train_loss)
print("Validation loss:", val_loss)
```

通过 `device` 设置确保数据加载到与 LLM 模型相同的设备。结果：

```text
Training loss: 10.98758347829183
Validation loss: 10.98110580444336
```

损失值较高，因为模型尚未训练；作为对比，若模型学会按训练/验证集中的样子生成下一个 token，损失会趋近 0。

现在有了衡量生成文本质量的方法，接下来训练 LLM 以降低该损失（图 5.10）。如果有支持 CUDA 的 GPU，无需修改代码即可在 GPU 上训练。

![图 5.10](/figures/ch05/figure-5-10.png)

> **图 5.10** 已回顾文本生成过程（第 1 步）并实现基本模型评估技术（第 2 步）以计算训练集与验证集损失（第 3 步）；接下来进入训练函数与 LLM 预训练（第 4 步）。

## 5.2 训练 LLM

终于到了实现 LLM（`GPTModel`）预训练代码的时候。这里聚焦一个直截了当的训练循环，保持代码简洁可读。

> **注** 有兴趣的读者可在附录 D 中学习更高级的技术，包括学习率预热（warmup）、余弦退火（cosine annealing）与梯度裁剪（gradient clipping）。

图 5.11 的流程图展示了用于训练 LLM 的典型 PyTorch 神经网络训练工作流，共八步：遍历每个 epoch、处理批次、重置梯度、计算损失、反向传播计算梯度、用梯度更新权重，以及打印训练/验证损失、生成样本文本等监控步骤。（一个 epoch 是对训练集的一次完整遍历；批次数由训练集大小除以批大小决定。）

![图 5.11](/figures/ch05/figure-5-11.png)

> **图 5.11** PyTorch 中训练深度神经网络的典型训练循环：在若干 epoch 中遍历训练集批次，每轮计算损失以确定损失梯度，用梯度更新模型权重，使训练集损失最小化。

> **注** 若刚接触用 PyTorch 训练深度神经网络，对其中某些步骤不熟悉，可阅读附录 A 的 A.5 至 A.8 节。

可用 `train_model_simple` 函数实现这套训练流程：

```python
def train_model_simple(model, train_loader, val_loader,
                       optimizer, device, num_epochs,
                       eval_freq, eval_iter, start_context, tokenizer):
    train_losses, val_losses, track_tokens_seen = [], [], []
    tokens_seen, global_step = 0, -1

    for epoch in range(num_epochs):
        model.train()
        for input_batch, target_batch in train_loader:
            optimizer.zero_grad()  # 重置上一批次的损失梯度
            loss = calc_loss_batch(input_batch, target_batch, model, device)
            loss.backward()        # 计算损失梯度
            optimizer.step()       # 用梯度更新模型权重
            tokens_seen += input_batch.numel()
            global_step += 1

            if global_step % eval_freq == 0:  # 可选评估步骤
                train_loss, val_loss = evaluate_model(
                    model, train_loader, val_loader, device, eval_iter
                )
                train_losses.append(train_loss)
                val_losses.append(val_loss)
                track_tokens_seen.append(tokens_seen)
                print(f"Ep {epoch+1} (Step {global_step:06d}): "
                      f"Train loss {train_loss:.3f}, Val loss {val_loss:.3f}")
        generate_and_print_sample(  # 每个 epoch 后打印样本文本
            model, tokenizer, device, start_context
        )
    return train_losses, val_losses, track_tokens_seen
```

清单 5.3 LLM 预训练主函数。注意它用到了两个尚未定义的函数：`evaluate_model` 与 `generate_and_print_sample`。

`evaluate_model` 对应图 5.11 的步骤 7：每次模型更新后打印训练与验证损失，以判断训练是否改善了模型。计算损失时确保模型处于评估模式（禁用梯度跟踪与 dropout）：

```python
def evaluate_model(model, train_loader, val_loader, device, eval_iter):
    model.eval()
    with torch.no_grad():
        train_loss = calc_loss_loader(
            train_loader, model, device, num_batches=eval_iter
        )
        val_loss = calc_loss_loader(
            val_loader, model, device, num_batches=eval_iter
        )
    model.train()
    return train_loss, val_loss
```

与 `evaluate_model` 类似，`generate_and_print_sample` 是便于跟踪训练进展的辅助函数：把文本片段 `start_context` 转为 token ID，送入 LLM 用 `generate_text_simple` 生成样本文本。`evaluate_model` 给出训练进展的数值估计，而 `generate_and_print_sample` 提供具体的文本示例，便于直观判断模型能力。

> **AdamW** Adam 优化器是训练深度神经网络的流行选择；这里采用其变体 **AdamW**，改进了权重衰减（weight decay）的处理——通过对较大权重施加惩罚来降低模型复杂度、防止过拟合。这一调整让 AdamW 正则化更有效、泛化更好，因此常用于 LLM 训练。评估时禁用 dropout 以获得稳定、可复现的结果。

现在用 AdamW 优化器与上面的 `train_model_simple`，训练 `GPTModel` 实例 10 个 epoch：

```python
torch.manual_seed(123)
model = GPTModel(GPT_CONFIG_124M)
model.to(device)
optimizer = torch.optim.AdamW(
    model.parameters(), lr=0.0004, weight_decay=0.1
)
num_epochs = 10
train_losses, val_losses, tokens_seen = train_model_simple(
    model, train_loader, val_loader, optimizer, device,
    num_epochs=num_epochs, eval_freq=5, eval_iter=5,
    start_context="Every effort moves you", tokenizer=tokenizer
)
```

`.parameters()` 返回模型全部可训练权重参数。执行 `train_model_simple` 启动训练，在 MacBook Air 或类似笔记本上约需 5 分钟。打印输出如下（为节省篇幅省略中间结果）：

```text
Ep 1 (Step 000000): Train loss 9.781, Val loss 9.933
Ep 1 (Step 000005): Train loss 8.111, Val loss 8.339
Every effort moves you,,,,,,,,,,,,.
Ep 2 (Step 000010): Train loss 6.661, Val loss 7.048
Ep 2 (Step 000015): Train loss 5.961, Val loss 6.616
Every effort moves you, and, and, and, and, and, and, ...
[...]
Ep 9 (Step 000080): Train loss 0.541, Val loss 6.393
Every effort moves you?" "Yes--quite insensible to the irony. ...
Ep 10 (Step 000085): Train loss 0.391, Val loss 6.452
Every effort moves you know," was one of the axioms he laid down across ...
```

可以看到训练损失从 9.781 大幅下降并收敛到 0.391，模型的语言能力明显提升：起初只能在起始上下文后追加逗号或重复 `and`，训练结束时已能生成语法正确的文本。与训练集损失类似，验证损失也从 9.933 高位下降，但始终没降到训练集损失那么低，第 10 个 epoch 后仍为 6.452。

下面画一张训练与验证损失对比图：

```python
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator

def plot_losses(epochs_seen, tokens_seen, train_losses, val_losses):
    fig, ax1 = plt.subplots(figsize=(5, 3))
    ax1.plot(epochs_seen, train_losses, label="Training loss")
    ax1.plot(epochs_seen, val_losses, linestyle="-.", label="Validation loss")
    ax1.set_xlabel("Epochs")
    ax1.set_ylabel("Loss")
    ax1.legend(loc="upper right")
    ax1.xaxis.set_major_locator(MaxNLocator(integer=True))
    ax2 = ax1.twiny()  # 创建共享同一 y 轴的第二条 x 轴
    ax2.plot(tokens_seen, train_losses, alpha=0)  # 用于对齐刻度的不可见图
    ax2.set_xlabel("Tokens seen")
    fig.tight_layout()
    plt.show()

epochs_tensor = torch.linspace(0, num_epochs, len(train_losses))
plot_losses(epochs_tensor, tokens_seen, train_losses, val_losses)
```

![图 5.12](/figures/ch05/figure-5-12.png)

> **图 5.12** 训练初期训练与验证损失都急剧下降，说明模型在学习；但第 2 个 epoch 之后两者开始分化：训练集损失继续下降，验证损失却停滞。这表明模型仍在学，但已对训练集过拟合。

如图 5.12 所示，训练与验证损失在第 1 个 epoch 都开始改善，但第 2 个 epoch 之后开始分化，且验证损失远高于训练损失，说明模型对训练数据过拟合。在《The Verdict》文本中搜索生成片段（如 `quite insensible to the irony`）即可确认模型逐字记住了训练数据。这种记忆现象在意料之中：训练数据集极小，却训练了多个 epoch。通常做法是在大得多的数据集上只训练一个 epoch。

> **注** 如前所述，有兴趣的读者可尝试在古登堡计划的 60,000 本公有领域书籍上训练模型，此时不会出现这种过拟合；详见附录 B。

如图 5.13 所示，本章前四个目标已完成。接下来讨论 LLM 的文本生成策略，以减少对训练数据的记忆、提高生成文本的原创性，然后再介绍权重保存/加载与从 OpenAI 加载预训练权重。

![图 5.13](/figures/ch05/figure-5-13.png)

> **图 5.13** 实现训练函数后，模型已能生成连贯文本，但常逐字记忆训练集段落；接下来讨论生成更多样输出的策略。

## 5.3 控制随机性的解码策略

来看文本生成策略（也称**解码策略**），以生成更具原创性的文本。先简要回顾前面在 `generate_and_print_sample` 中使用的 `generate_text_simple`，再介绍两项改进技术：**温度缩放**（temperature scaling）与 **top-k 采样**。

先把模型从 GPU 移回 CPU（相对较小的模型做推理不需要 GPU），训练后进入评估模式以关闭 dropout 等随机组件：

```python
model.to("cpu")
model.eval()
```

再把 `GPTModel` 实例接入 `generate_text_simple`：

```python
tokenizer = tiktoken.get_encoding("gpt2")
token_ids = generate_text_simple(
    model=model,
    idx=text_to_token_ids("Every effort moves you", tokenizer),
    max_new_tokens=25,
    context_size=GPT_CONFIG_124M["context_length"]
)
print("Output text:\n", token_ids_to_text(token_ids, tokenizer))
```

生成文本为：

```text
Output text: Every effort moves you know," was one of the axioms he laid down across the Sevres and silver of an exquisitely appointed lun
```

如前所述，每个生成步骤都选择词表中概率分数最高的 token。这意味着即便对相同起始上下文多次运行 `generate_text_simple`，LLM 也总产出相同输出。

### 5.3.1 温度缩放

现在看**温度缩放**：为下一 token 生成任务引入概率选择过程。此前 `generate_text_simple` 总是用 `torch.argmax` 选概率最高的 token，即贪心解码。为生成更具多样性的文本，可以把 `argmax` 换成一个从概率分布中采样的函数（即 LLM 在每个生成步骤为词表各项生成的概率分数）。

用一个很小的词表具体演示概率采样：

```python
vocab = {
    "closer": 0, "every": 1, "effort": 2, "forward": 3,
    "inches": 4, "moves": 5, "pizza": 6, "toward": 7, "you": 8,
}
inverse_vocab = {v: k for k, v in vocab.items()}
```

假设 LLM 收到起始上下文 `"every effort moves you"`，生成如下下一 token logits：

```python
next_token_logits = torch.tensor(
    [4.51, 0.89, -1.90, 6.75, 1.63, -1.62, -1.89, 6.28, 1.79]
)
```

如第 4 章所述，`generate_text_simple` 用 softmax 把 logits 转为概率，再用 `argmax` 取得生成 token 的 ID，通过逆词表映射回文本：

```python
probas = torch.softmax(next_token_logits, dim=0)
next_token_id = torch.argmax(probas).item()
print(inverse_vocab[next_token_id])
```

最大 logit 及相应最大 softmax 概率位于第 4 个位置（Python 从 0 索引，即索引 3），因此生成词是 `"forward"`。

要实现概率采样，可把 `argmax` 换成 PyTorch 的 `multinomial` 函数：

```python
torch.manual_seed(123)
next_token_id = torch.multinomial(probas, num_samples=1).item()
print(inverse_vocab[next_token_id])
```

打印输出仍是 `"forward"`。怎么回事？`multinomial` 按概率分数的比例采样下一个 token：换言之，`"forward"` 仍是概率最高的 token，多数时候会被选中，但并非每次。为说明这一点，实现一个重复采样 1,000 次的函数：

```python
def print_sampled_tokens(probas):
    torch.manual_seed(123)
    sample = [torch.multinomial(probas, num_samples=1).item()
              for i in range(1_000)]
    sampled_ids = torch.bincount(torch.tensor(sample))
    for i, freq in enumerate(sampled_ids):
        print(f"{freq} x {inverse_vocab[i]}")

print_sampled_tokens(probas)
```

采样输出：

```text
73 x closer
0 x every
0 x effort
582 x forward
2 x inches
0 x moves
0 x pizza
343 x toward
```

可以看到，`forward` 被采样最多（1,000 次中 582 次），但 `closer`、`inches`、`toward` 等其他 token 有时也会被选中。这意味着若在 `generate_and_print_sample` 中用 `multinomial` 替换 `argmax`，LLM 有时会生成 `every effort moves you toward`、`every effort moves you inches`、`every effort moves you closer`，而不总是 `every effort moves you forward`。

还可以通过**温度缩放**进一步控制分布与选择过程：它其实就是把 logits 除以一个大于 0 的数：

```python
def softmax_with_temperature(logits, temperature):
    scaled_logits = logits / temperature
    return torch.softmax(scaled_logits, dim=0)

temperatures = [1, 0.1, 5]
scaled_probas = [softmax_with_temperature(next_token_logits, T)
                 for T in temperatures]
x = torch.arange(len(vocab))
bar_width = 0.15
fig, ax = plt.subplots(figsize=(5, 3))
for i, T in enumerate(temperatures):
    rects = ax.bar(x + i * bar_width, scaled_probas[i],
                   bar_width, label=f'Temperature = {T}')
ax.set_ylabel('Probability')
ax.set_xticks(x)
ax.set_xticklabels(vocab.keys(), rotation=90)
ax.legend()
plt.tight_layout()
plt.show()
```

![图 5.14](/figures/ch05/figure-5-14.png)

> **图 5.14** 温度为 1 表示词表中各 token 未缩放的概率分数；降低到 0.1 会使分布更尖锐，最可能 token（此处为 "forward"）概率更高；提高到 5 则让分布更均匀。

温度为 1 时，logits 除以 1 再进 softmax，与不做温度缩放相同：token 按原始 softmax 概率被 `multinomial` 采样，例如 `"forward"` 约 60% 被选中（图 5.14）。

如图 5.14 所示，采用很小温度（如 0.1）会得到更尖锐的分布，`multinomial` 几乎 100% 选中概率最高的 token（`"forward"`），逼近 `argmax`；而温度为 5 则分布更均匀，其他 token 更常被选中：这增加了生成文本的多样性，但也更常产生无意义文本，例如约 4% 的概率生成 `every effort moves you pizza`。

> **练习 5.1** 用 `print_sampled_tokens` 函数打印按图 5.14 中各温度缩放后的 softmax 概率采样频率：每种情况下 `pizza` 被采样多少次？能否想到更快、更准确地确定 `pizza` 采样频率的方法？

### 5.3.2 Top-k 采样

我们已经实现了概率采样配合温度缩放来提高输出多样性：温度越高，下一 token 概率越均匀，输出越多样，降低了模型反复选中最高概率 token 的可能性，得以探索生成过程中可能性较低但可能更有趣、更有创造性的路径。但缺点是有时会产生语法错误或完全无意义的输出，如 `every effort moves you pizza`。

**Top-k 采样**结合概率采样与温度缩放，可以改善生成结果：把采样范围限制在概率最高的前 $k$ 个 token，其余 token 通过把概率分数置零排除在选择之外，如图 5.15 所示。

top-k 做法把所有未入选 logits 替换为负无穷（`-inf`），这样计算 softmax 时，非 top-k token 的概率为 0，其余概率之和为 1。（细心读者可能记得第 3 章 3.5.1 节因果注意力模块中用到的这一遮蔽技巧。）

代码中先选出 logit 最大的 token：

```python
top_k = 3
top_logits, top_pos = torch.topk(next_token_logits, top_k)
print("Top logits:", top_logits)
print("Top positions:", top_pos)
```

按降序排列的前三个 token 的 logits 与位置为：

```text
Top logits: tensor([6.7500, 6.2800, 4.5100])
Top positions: tensor([3, 7, 0])
```

![图 5.15](/figures/ch05/figure-5-15.png)

> **图 5.15** 使用 $k=3$ 的 top-k 采样：聚焦 logits 最高的三个 token，在施加 softmax 前用负无穷（–inf）遮蔽其余 token，使非 top-k token 概率为 0。（数字截断到小数点后两位；「Softmax」行之和应为 1.0。）

随后用 PyTorch 的 `where` 函数把低于前三名中最小 logit 的 token 的 logit 设为负无穷：

```python
new_logits = torch.where(
    condition=next_token_logits < top_logits[-1],
    input=torch.tensor(float('-inf')),
    other=next_token_logits
)
print(new_logits)
```

九词词表中下一 token 的 logits 变为：

```text
tensor([4.5100,   -inf,   -inf, 6.7500,   -inf,   -inf,   -inf, 6.2800,   -inf])
```

最后施加 softmax 转为下一 token 概率：

```python
topk_probas = torch.softmax(new_logits, dim=0)
print(topk_probas)
```

前三名方法的结果是有三个非零概率分数：

```text
tensor([0.0615, 0.0000, 0.0000, 0.5775, 0.0000, 0.0000, 0.0000, 0.3610, 0.0000])
```

把非 top-k 位置概率置零，确保下一个 token 总是从 top-k 位置中采样。现在可以在这三个非零概率上应用温度缩放与 `multinomial` 做概率采样，选择下一 token。下面通过修改文本生成函数来实现。

### 5.3.3 修改文本生成函数

现在把温度采样与 top-k 采样结合起来，修改此前用于生成文本的 `generate_text_simple`，得到新的 `generate` 函数：

```python
def generate(model, idx, max_new_tokens, context_size,
             temperature=0.0, top_k=None, eos_id=None):
    for _ in range(max_new_tokens):
        idx_cond = idx[:, -context_size:]
        with torch.no_grad():
            logits = model(idx_cond)
        logits = logits[:, -1, :]

        if top_k is not None:  # 用 top_k 采样过滤 logits
            top_logits, _ = torch.topk(logits, top_k)
            min_val = top_logits[:, -1]
            logits = torch.where(
                logits < min_val,
                torch.tensor(float('-inf')).to(logits.device),
                logits
            )

        if temperature > 0.0:  # 施加温度缩放
            logits = logits / temperature
            probs = torch.softmax(logits, dim=-1)
            idx_next = torch.multinomial(probs, num_samples=1)
        else:  # 未启用温度缩放时仍按贪心选择
            idx_next = torch.argmax(logits, dim=-1, keepdim=True)

        if idx_next == eos_id:  # 遇到序列结束 token 则提前停止
            break

        idx = torch.cat((idx, idx_next), dim=1)
    return idx
```

试试新的 `generate` 函数：

```python
torch.manual_seed(123)
token_ids = generate(
    model=model,
    idx=text_to_token_ids("Every effort moves you", tokenizer),
    max_new_tokens=15,
    context_size=GPT_CONFIG_124M["context_length"],
    top_k=25,
    temperature=1.4
)
print("Output text:\n", token_ids_to_text(token_ids, tokenizer))
```

生成文本为：

```text
Output text:
Every effort moves you stand to work on surprise, a one of us had gone with random
```

可以看到，这与 5.3 节中 `generate_simple` 生成的文本（逐字记住训练集的 `"Every effort moves you know," was one of the axioms he laid...`）大不相同。

> **练习 5.2** 尝试不同的温度与 top-k 设置。根据观察，你能想到哪些应用希望采用较低的温度与 top-k 设置？又有哪些应用更偏好较高的温度与 top-k 设置？（建议读完本章加载 OpenAI 预训练权重后再回来重做此练习。）
>
> **练习 5.3** `generate` 函数有哪些设置组合能强制确定性行为，即禁用随机采样、使其总产出与 `generate_simple` 相同的输出？

## 5.4 在 PyTorch 中保存与加载模型权重

到目前为止，我们讨论了如何数值化评估训练进展，以及如何从零预训练 LLM。尽管 LLM 与数据集都相对较小，这个练习仍表明预训练 LLM 计算成本高昂。因此，必须能够保存 LLM，避免每次在新会话中使用它时都重新训练。

下面讨论如何保存与加载预训练模型（图 5.16）；稍后还会把一个能力更强的 OpenAI 预训练 GPT 模型加载进 `GPTModel` 实例。

![图 5.16](/figures/ch05/figure-5-16.png)

> **图 5.16** 训练并检查模型后，保存模型以便日后使用或继续训练通常很有帮助（第 6 步）。

保存 PyTorch 模型相当直接，推荐方式是保存模型的 `state_dict`（把每一层映射到其参数的字典），使用 `torch.save`：

```python
torch.save(model.state_dict(), "model.pth")
```

`"model.pth"` 是保存 `state_dict` 的文件名；`.pth` 是 PyTorch 文件的惯例扩展名，技术上也可以用其他扩展名。

随后可通过 `state_dict` 把权重加载到新的 `GPTModel` 实例：

```python
model = GPTModel(GPT_CONFIG_124M)
model.load_state_dict(torch.load("model.pth", map_location=device))
model.eval()
```

如第 4 章所述，dropout 通过在训练时随机「丢弃」层的神经元来防止模型过拟合训练数据；但在推理时，不希望随机丢弃网络学到的任何信息。调用 `model.eval()` 切换到评估模式，禁用模型的 dropout 层。

如果计划日后继续预训练（例如用本章前面定义的 `train_model_simple`），还建议保存优化器状态。AdamW 等自适应优化器会为每个模型权重存储额外参数，利用历史数据动态调整各参数学习率；不保存的话优化器会重置，模型可能学习次优甚至无法正常收敛，丧失生成连贯文本的能力。用 `torch.save` 同时保存模型与优化器的 `state_dict`：

```python
torch.save({
    "model_state_dict": model.state_dict(),
    "optimizer_state_dict": optimizer.state_dict(),
}, "model_and_optimizer.pth")
```

再通过 `torch.load` 加载保存的数据，并用 `load_state_dict` 恢复模型与优化器状态：

```python
checkpoint = torch.load("model_and_optimizer.pth", map_location=device)
model = GPTModel(GPT_CONFIG_124M)
model.load_state_dict(checkpoint["model_state_dict"])
optimizer = torch.optim.AdamW(model.parameters(), lr=5e-4, weight_decay=0.1)
optimizer.load_state_dict(checkpoint["optimizer_state_dict"])
model.train()
```

> **练习 5.4** 保存权重后，在新的 Python 会话或 Jupyter notebook 中加载模型与优化器，用 `train_model_simple` 再继续预训练一个 epoch。

## 5.5 加载 OpenAI 的预训练权重

前面用仅含一篇短小说的有限数据集训练了一个小型 GPT-2 模型，这让我们无需大量时间与计算资源就能聚焦基本原理。幸运的是，OpenAI 公开分享了 GPT-2 模型权重，免去了自己花数万至数十万美元在大型语料上重训模型的必要。现在把这些权重加载进 `GPTModel` 类并用它生成文本。此处「权重」指存储在 PyTorch `Linear` 与 `Embedding` 层 `.weight` 属性中的权重参数，前面训练时已通过 `model.parameters()` 访问过它们。第 6 章将复用这些预训练权重，把模型微调用于文本分类与类似 ChatGPT 的指令遵循。

注意 OpenAI 最初用 TensorFlow 保存 GPT-2 权重，因此在 Python 中加载需要安装 TensorFlow；下载过程还会用到进度条工具 `tqdm`。在终端执行：

```bash
pip install tensorflow>=2.15.0 tqdm>=4.66
```

下载代码较长且多为样板，这里不从本书在线仓库直接下载 `gpt_download.py` 模块：

```python
import urllib.request
url = (
    "https://raw.githubusercontent.com/rasbt/"
    "LLMs-from-scratch/main/ch05/"
    "01_main-chapter-code/gpt_download.py"
)
filename = url.split('/')[-1]
urllib.request.urlretrieve(url, filename)
```

把文件下载到本地后，应简要检查内容，确认保存正确且是有效的 Python 代码。随后从 `gpt_download.py` 导入 `download_and_load_gpt2`，把 GPT-2 架构设置（`settings`）与权重参数（`params`）加载进当前 Python 会话：

```python
from gpt_download import download_and_load_gpt2
settings, params = download_and_load_gpt2(
    model_size="124M", models_dir="gpt2"
)
```

执行这段代码会下载 124M 参数 GPT-2 模型对应的 7 个文件（checkpoint、encoder.json、hprams.json、model.ckpt.data-00000-of-00001、model.ckpt.index、model.ckpt.meta、vocab.bpe）。

> **注** 若下载失败，可能是网络间歇性问题、服务器问题，或 OpenAI 分享开源 GPT-2 权重的方式有变。此时请访问本章在线代码仓库 https://github.com/rasbt/LLMs-from-scratch 获取替代与更新说明，或通过 Manning 论坛进一步提问。

假设上一步已完成，检查 `settings` 与 `params` 内容：

```python
print("Settings:", settings)
print("Parameter dictionary keys:", params.keys())
print(params["wte"])
print("Token embedding weight tensor dimensions:", params["wte"].shape)
```

内容为：

```text
Settings: {'n_vocab': 50257, 'n_ctx': 1024, 'n_embd': 768, 'n_head': 12, 'n_layer': 12}
Parameter dictionary keys: dict_keys(['blocks', 'b', 'g', 'wpe', 'wte'])
Token embedding weight tensor dimensions: (50257, 768)
```

`settings` 与 `params` 都是 Python 字典：`settings` 存放类似我们手工定义的 `GPT_CONFIG_124M` 的架构设置，`params` 存放实际权重张量。这里只打印了字典键，因为打印权重内容会占满屏幕；可以通过 `print(params)` 或指定键（如 `params["wte"]`）查看具体张量。

我们用 `download_and_load_gpt2(model_size="124M", ...)` 下载了最小 GPT-2 模型的权重；OpenAI 还分享了 355M、774M、1558M 更大模型的权重，核心架构相同，只是嵌入大小与各组件（注意力头、Transformer 块）重复次数不同（图 5.17），本章其余代码也兼容这些更大模型。

![图 5.17](/figures/ch05/figure-5-17.png)

> **图 5.17** GPT-2 LLM 有若干不同规模，从 1.24 亿到 15.58 亿参数不等。核心架构相同，区别仅在嵌入大小与注意力头、Transformer 块等组件的重复次数。

把权重从 `settings`、`params` 字典转移到 `GPTModel` 实例之前，先创建一个字典列出图 5.17 中各规模 GPT 模型的差异：

```python
model_configs = {
    "gpt2-small (124M)":  {"emb_dim": 768,  "n_layers": 12, "n_heads": 12},
    "gpt2-medium (355M)": {"emb_dim": 1024, "n_layers": 24, "n_heads": 16},
    "gpt2-large (774M)":  {"emb_dim": 1280, "n_layers": 36, "n_heads": 20},
    "gpt2-xl (1558M)":    {"emb_dim": 1600, "n_layers": 48, "n_heads": 25},
}
model_name = "gpt2-small (124M)"
NEW_CONFIG = GPT_CONFIG_124M.copy()
NEW_CONFIG.update(model_configs[model_name])
```

细心的读者会记得前面用了 256 的上下文长度，而 OpenAI 原始 GPT-2 模型以 1,024 token 训练，因此更新 `NEW_CONFIG`：

```python
NEW_CONFIG.update({"context_length": 1024})
```

此外，OpenAI 在多头注意力模块的线性层中使用偏置向量实现查询、键、值矩阵计算。如今 LLM 已不常用偏置向量，因为它们不提升建模性能、没有必要；但既然要使用预训练权重，就必须匹配相应设置以保持一致：

```python
NEW_CONFIG.update({"qkv_bias": True})
gpt = GPTModel(NEW_CONFIG)
gpt.eval()
```

现在用更新后的 `NEW_CONFIG` 初始化新的 `GPTModel` 实例。默认情况下它以随机权重初始化（用于预训练）；使用 OpenAI 模型权重的最后一步，是用加载到 `params` 字典中的权重覆盖这些随机权重。为此先定义一个小型 `assign` 工具函数，检查两个张量/数组（`left` 与 `right`）形状是否一致，并把右侧返回为可训练的 PyTorch 参数：

```python
def assign(left, right):
    if left.shape != right.shape:
        raise ValueError(f"Shape mismatch. Left: {left.shape}, "
                         f"Right: {right.shape}")
    return torch.nn.Parameter(torch.tensor(right))
```

清单 5.5 把 OpenAI 权重加载到我们的 GPT 模型代码中。接着定义 `load_weights_into_gpt` 函数，把 `params` 字典中的权重载入 `GPTModel` 实例 `gpt`：

```python
import numpy as np

def load_weights_into_gpt(gpt, params):
    gpt.pos_emb.weight = assign(gpt.pos_emb.weight, params['wpe'])
    gpt.tok_emb.weight = assign(gpt.tok_emb.weight, params['wte'])

    for b in range(len(params["blocks"])):
        q_w, k_w, v_w = np.split(
            (params["blocks"][b]["attn"]["c_attn"])["w"], 3, axis=-1
        )
        gpt.trf_blocks[b].att.W_query.weight = assign(
            gpt.trf_blocks[b].att.W_query.weight, q_w.T
        )
        gpt.trf_blocks[b].att.W_key.weight = assign(
            gpt.trf_blocks[b].att.W_key.weight, k_w.T
        )
        gpt.trf_blocks[b].att.W_value.weight = assign(
            gpt.trf_blocks[b].att.W_value.weight, v_w.T
        )
        q_b, k_b, v_b = np.split(
            (params["blocks"][b]["attn"]["c_attn"])["b"], 3, axis=-1
        )
        gpt.trf_blocks[b].att.W_query.bias = assign(
            gpt.trf_blocks[b].att.W_query.bias, q_b
        )
        gpt.trf_blocks[b].att.W_key.bias = assign(
            gpt.trf_blocks[b].att.W_key.bias, k_b
        )
        gpt.trf_blocks[b].att.W_value.bias = assign(
            gpt.trf_blocks[b].att.W_value.bias, v_b
        )
        gpt.trf_blocks[b].att.out_proj.weight = assign(
            gpt.trf_blocks[b].att.out_proj.weight,
            params["blocks"][b]["attn"]["c_proj"]["w"].T
        )
        gpt.trf_blocks[b].att.out_proj.bias = assign(
            gpt.trf_blocks[b].att.out_proj.bias,
            params["blocks"][b]["attn"]["c_proj"]["b"]
        )
        gpt.trf_blocks[b].ff.layers[0].weight = assign(
            gpt.trf_blocks[b].ff.layers[0].weight,
            params["blocks"][b]["mlp"]["c_fc"]["w"].T
        )
        gpt.trf_blocks[b].ff.layers[0].bias = assign(
            gpt.trf_blocks[b].ff.layers[0].bias,
            params["blocks"][b]["mlp"]["c_fc"]["b"]
        )
        gpt.trf_blocks[b].ff.layers[2].weight = assign(
            gpt.trf_blocks[b].ff.layers[2].weight,
            params["blocks"][b]["mlp"]["c_proj"]["w"].T
        )
        gpt.trf_blocks[b].ff.layers[2].bias = assign(
            gpt.trf_blocks[b].ff.layers[2].bias,
            params["blocks"][b]["mlp"]["c_proj"]["b"]
        )
        gpt.trf_blocks[b].norm1.scale = assign(
            gpt.trf_blocks[b].norm1.scale, params["blocks"][b]["ln_1"]["g"]
        )
        gpt.trf_blocks[b].norm1.shift = assign(
            gpt.trf_blocks[b].norm1.shift, params["blocks"][b]["ln_1"]["b"]
        )
        gpt.trf_blocks[b].norm2.scale = assign(
            gpt.trf_blocks[b].norm2.scale, params["blocks"][b]["ln_2"]["g"]
        )
        gpt.trf_blocks[b].norm2.shift = assign(
            gpt.trf_blocks[b].norm2.shift, params["blocks"][b]["ln_2"]["b"]
        )
    gpt.final_norm.scale = assign(gpt.final_norm.scale, params["g"])
    gpt.final_norm.shift = assign(gpt.final_norm.shift, params["b"])
    gpt.out_head.weight = assign(gpt.out_head.weight, params["wte"])
```

在 `load_weights_into_gpt` 中，我们仔细把 OpenAI 实现中的权重与 `GPTModel` 实现一一对应。例如 OpenAI 把第一个 Transformer 块输出投影层的权重存为 `params["blocks"][0]["attn"]["c_proj"]["w"]`，在我们的实现中对应 `gpt.trf_blocks[b].att.out_proj.weight`。编写该函数颇费了一些猜测，因为 OpenAI 的命名约定与我们的略有不同；不过 `assign` 会在形状不匹配时报错，而且若映射有误，产出的 GPT 模型将无法生成连贯文本，因此也容易察觉。注意 OpenAI 原始 GPT-2 通过权重绑定在输出层复用 token 嵌入权重，以减少总参数量，所以最后 `gpt.out_head.weight` 也取自 `params["wte"]`。

现在实际调用 `load_weights_into_gpt`，把 OpenAI 权重加载进 `gpt` 实例：

```python
load_weights_into_gpt(gpt, params)
gpt.to(device)
```

若模型加载正确，就可以用前面的 `generate` 函数生成新文本：

```python
torch.manual_seed(123)
token_ids = generate(
    model=gpt,
    idx=text_to_token_ids("Every effort moves you", tokenizer).to(device),
    max_new_tokens=25,
    context_size=NEW_CONFIG["context_length"],
    top_k=50,
    temperature=1.5
)
print("Output text:\n", token_ids_to_text(token_ids, tokenizer))
```

生成文本如下：

```text
Output text: Every effort moves you toward finding an ideal new way to practice something! What makes us want to be on top of that?
```

模型能生成连贯文本，说明权重加载正确——过程中哪怕出一点小错，模型都会失效。后续章节将继续使用这个预训练模型，并对它做微调以完成文本分类与指令遵循。

> **练习 5.5** 用从 OpenAI 加载的预训练权重，计算 `GPTModel` 在《The Verdict》数据集上的训练集与验证集损失。
>
> **练习 5.6** 尝试不同规模的 GPT-2 模型（例如最大的 15.58 亿参数模型），并将其生成文本与 1.24 亿参数模型作比较。

## 小结

- LLM 生成文本时一次输出一个 token。
- 默认情况下，下一个 token 通过把模型输出转为概率分数、选取词表中概率最高者生成，这称为「贪心解码」。
- 借助概率采样与温度缩放，可以影响生成文本的多样性与连贯性。
- 训练集与验证集损失可用于衡量训练过程中 LLM 生成文本的质量。
- 预训练 LLM 就是调整其权重以最小化训练损失。
- LLM 的训练循环本身是深度学习中的标准流程，使用常规交叉熵损失与 AdamW 优化器。
- 在大型文本语料上预训练 LLM 耗时且耗资源，因此可以直接加载公开可用的权重，替代自己在大数据集上从头预训练。
