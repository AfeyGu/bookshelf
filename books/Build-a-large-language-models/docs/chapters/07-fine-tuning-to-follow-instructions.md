# 第 7 章 针对指令遵循微调

前面我们实现了 LLM 架构、完成预训练，并把外部预训练权重导入模型；接着聚焦一个具体分类任务——区分垃圾短信与非垃圾短信，对 LLM 做了微调。现在要实现让 LLM 遵循人类指令的微调流程（图 7.1）。指令微调是开发聊天机器人、个人助理及其他对话类 LLM 应用的主要技术之一。

### 本章内容

- LLM 的指令微调流程
- 为监督式指令微调准备数据集
- 把指令数据组织成训练批次
- 加载预训练 LLM 并微调其遵循人类指令
- 抽取 LLM 生成的指令回复以供评估
- 评估经指令微调的 LLM

![图 7.1](/figures/ch07/figure-7-1.png)

> **图 7.1** 微调 LLM 的两条主要路线：分类微调（第 8 步）与指令微调（第 9 步）。第 6 章实现了第 8 步；本章使用指令数据集对 LLM 做微调。

## 7.1 指令微调简介

我们知道，预训练 LLM 的过程是让它学会逐词生成文本，得到的预训练 LLM 擅长文本补全——给定片段作为输入，它能续写句子或段落。但预训练 LLM 往往难以执行具体指令，例如「修正这段文字的语法」或「把这段文字改成被动语态」。后面会看一个具体例子：加载预训练 LLM 作为指令微调（也称**监督式指令微调**）的基础。

这里聚焦于提升 LLM 遵循这类指令并生成期望回复的能力（图 7.2）。准备数据集是指令微调的关键环节；随后按图 7.3 完成指令微调三阶段的全部步骤，从数据集准备开始。

![图 7.2](/figures/ch07/figure-7-2.png)

> **图 7.2** LLM 处理指令以生成期望回复的例子：把 45 公里换算成米 →「45 kilometers is 45000 meters.」；把「The song was composed by the artist.」改为主动语态 →「The artist composed the song.」。指令作为 LLM 的输入，目标是生成期望回复。

![图 7.3](/figures/ch07/figure-7-3.png)

> **图 7.3** LLM 指令微调的三阶段流程：阶段 1 准备数据集，阶段 2 配置模型并微调，阶段 3 评估模型。我们从阶段 1 的第 1 步开始：下载并格式化数据集。

## 7.2 为监督式指令微调准备数据集

下载并格式化指令数据集，用于微调预训练 LLM。该数据集包含 1,100 条「指令—回复」对，形式类似图 7.2。它是专门为本书制作的；有兴趣的读者可在附录 B 找到其他公开可用的指令数据集。

下面的代码下载这一数据集，它是一个较小的 JSON 文件（仅 204 KB）。JSON（JavaScript Object Notation）的结构与 Python 字典相仿，是一种既便于人阅读又便于机器处理的简单数据交换格式。

```python
import json
import os
import urllib.request

def download_and_load_file(file_path, url):
    if not os.path.exists(file_path):  # 已下载则跳过
        with urllib.request.urlopen(url) as response:
            text_data = response.read().decode("utf-8")
        with open(file_path, "w", encoding="utf-8") as file:
            file.write(text_data)
    else:
        with open(file_path, "r", encoding="utf-8") as file:
            text_data = file.read()
    with open(file_path, "r") as file:
        data = json.load(file)
    return data

file_path = "instruction-data.json"
url = (
    "https://raw.githubusercontent.com/rasbt/LLMs-from-scratch"
    "/main/ch07/01_main-chapter-code/instruction-data.json"
)
data = download_and_load_file(file_path, url)
print("Number of entries:", len(data))
print("Example entry:\n", data[50])
```

输出：

```text
Number of entries: 1100
```

从 JSON 加载的 `data` 列表包含 1,100 条指令数据。打印其中一条查看结构：

```text
Example entry:
{'instruction': 'Identify the correct spelling of the following word.',
 'input': 'Ocassion',
 'output': "The correct spelling is 'Occasion.'"}
```

可以看到每条是包含 `'instruction'`、`'input'`、`'output'` 三个键的 Python 字典。再看另一条：

```python
print("Another example entry:\n", data[999])
```

```text
Another example entry:
{'instruction': "What is an antonym of 'complicated'?",
 'input': '',
 'output': "An antonym of 'complicated' is 'simple'."}
```

可见 `'input'` 字段有时为空。

指令微调就是在显式提供「输入—输出」对的数据集上训练模型。把这些条目格式化为 LLM 可用输入的方式有多种；图 7.4 展示了两种常见的**提示风格**（prompt styles），分别用于 Alpaca 与 Phi-3 等知名 LLM 的训练。

![图 7.4](/figures/ch07/figure-7-4.png)

> **图 7.4** LLM 指令微调的提示风格对比：Alpaca 风格（左）用结构化的 Instruction / Input / Response 分节；Phi-3 风格（右）用更简洁的 `<|user|>` 与 `<|assistant|>` 标记。

Alpaca 是早期公开详细说明指令微调过程的 LLM 之一；Microsoft 开发的 Phi-3 则用于展示提示风格的多样性。本章其余部分采用 Alpaca 风格，因为它是最流行的风格之一，很大程度上奠定了最初的微调范式。

定义 `format_input` 函数把 `data` 中条目转换为 Alpaca 风格输入格式：

```python
def format_input(entry):
    instruction_text = (
        f"Below is an instruction that describes a task. "
        f"Write a response that appropriately completes the request."
        f"\n\n### Instruction:\n{entry['instruction']}"
    )
    input_text = (
        f"\n\n### Input:\n{entry['input']}" if entry["input"] else ""
    )
    return instruction_text + input_text

model_input = format_input(data[50])
desired_response = f"\n\n### Response:\n{data[50]['output']}"
print(model_input + desired_response)
```

清单 7.2 实现提示格式化函数。对前面看过的 `data[50]` 测试，格式化结果为：

```text
Below is an instruction that describes a task. Write a response that appropriately completes the request.

### Instruction: Identify the correct spelling of the following word.

### Input: Ocassion

### Response: The correct spelling is 'Occasion.'
```

注意当 `'input'` 为空时，`format_input` 会跳过可选的 `### Input:` 分节；可对 `data[999]` 验证：

```python
model_input = format_input(data[999])
desired_response = f"\n\n### Response:\n{data[999]['output']}"
print(model_input + desired_response)
```

输出中不含 `### Input:` 分节：

```text
Below is an instruction that describes a task. Write a response that appropriately completes the request.

### Instruction: What is an antonym of 'complicated'?

### Response: An antonym of 'complicated' is 'simple'.
```

> **练习 7.1 更换提示风格** 用 Alpaca 风格微调模型后，尝试图 7.4 所示的 Phi-3 风格，观察它是否影响模型回复质量。

在进入下一节设置 PyTorch 数据加载器之前，仿照上一章垃圾短信分类数据集的做法，划分为训练、验证、测试集：

```python
train_portion = int(len(data) * 0.85)  # 85% 训练
test_portion = int(len(data) * 0.1)    # 10% 测试
val_portion = len(data) - train_portion - test_portion  # 剩余 5% 验证
train_data = data[:train_portion]
test_data = data[train_portion:train_portion + test_portion]
val_data = data[train_portion + test_portion:]
print("Training set length:", len(train_data))
print("Validation set length:", len(val_data))
print("Test set length:", len(test_data))
```

清单 7.3 划分数据集，得到：

```text
Training set length: 935
Validation set length: 55
Test set length: 110
```

数据已下载、划分并明确了提示格式，接下来进入指令微调的核心实现：构建训练批次的方法。

## 7.3 把数据组织成训练批次

实现阶段的下一步（图 7.5）聚焦如何高效构造训练批次，确保模型在微调过程中收到格式化后的训练数据。

![图 7.5](/figures/ch07/figure-7-5.png)

> **图 7.5** 指令微调 LLM 的三阶段流程：接下来看阶段 1 的第 2 步——组装训练批次。

上一章中，训练批次由 PyTorch `DataLoader` 类自动创建，它使用默认 collate 函数把样本列表合并成批次。collate 函数负责把若干独立样本合并为一个可供模型高效处理的批次。

但指令微调的组批过程稍复杂，需要编写**自定义 collate 函数**，稍后接入 `DataLoader`。之所以如此，是因为指令数据的文本长度差异大、且需要把填充 token 从损失计算中排除。

![图 7.6](/figures/ch07/figure-7-6.png)

> **图 7.6** 实现组批过程的五个子步骤：(2.1) 应用提示模板；(2.2) 对格式化数据分词；(2.3) 用填充 token 调整到相同长度；(2.4) 创建目标 token ID；(2.5) 用占位符替换填充 token，以便在损失函数中屏蔽它们。

分几步实现组批过程（含自定义 collate 函数）。首先实现步骤 2.1 与 2.2：编写 `InstructionDataset` 类，应用 `format_input` 并对数据集中所有输入预分词，类似第 6 章的 `SpamDataset`；这两步在 `InstructionDataset` 的 `__init__` 构造函数中完成（图 7.7）。

![图 7.7](/figures/ch07/figure-7-7.png)

> **图 7.7** 组批过程的前两步：先用提示模板格式化条目（2.1），再分词（2.2），得到模型可处理的 token ID 序列。

清单 7.4 实现指令数据集类：

```python
import torch
from torch.utils.data import Dataset

class InstructionDataset(Dataset):
    def __init__(self, data, tokenizer):
        self.data = data
        self.encoded_texts = []
        for entry in data:
            instruction_plus_input = format_input(entry)
            response_text = f"\n\n### Response:\n{entry['output']}"
            full_text = instruction_plus_input + response_text
            self.encoded_texts.append(tokenizer.encode(full_text))  # 预分词

    def __getitem__(self, index):
        return self.encoded_texts[index]

    def __len__(self):
        return len(self.data)
```

与分类微调类似，为通过把多条训练样本收集到一个批次来加速训练，需要把所有输入填充到相近长度；同样使用 `<|endoftext|>` 作为填充 token。我们不必把 `<|endoftext|>` 字符串追加到文本输入，而是直接把对应 token ID 追加到预分词输入中；用分词器编码 `<|endoftext|>` 可确认其 ID：

```python
import tiktoken
tokenizer = tiktoken.get_encoding("gpt2")
print(tokenizer.encode("<|endoftext|>", allowed_special={"<|endoftext|>"}))
```

结果为 `[50256]`。

进入步骤 2.3（图 7.6）：采用更精细的做法——编写一个自定义 collate 函数传给数据加载器。它把每个批次内的训练样本填充到相同长度，但允许不同批次长度不同（图 7.8），从而只补齐到**本批次最长序列**，而非整个数据集最长序列，最大限度减少无谓填充。

![图 7.8](/figures/ch07/figure-7-8.png)

> **图 7.8** 用 token ID 50256 对批次内训练样本做填充，确保每批内部长度一致；不同批次长度可以不同（如第一批与第二批所示）。

实现自定义 collate 函数：

```python
def custom_collate_draft_1(batch, pad_token_id=50256, device="cpu"):
    batch_max_length = max(len(item) + 1 for item in batch)  # 找出批次最长序列
    inputs_lst = []
    for item in batch:
        new_item = item.copy()
        new_item += [pad_token_id]
        padded = new_item + [pad_token_id] * (batch_max_length - len(new_item))
        inputs = torch.tensor(padded[:-1])  # 去掉之前额外添加的填充 token
        inputs_lst.append(inputs)
    inputs_tensor = torch.stack(inputs_lst).to(device)
    return inputs_tensor
```

`custom_collate_draft_1` 既可集成进 PyTorch `DataLoader`，也可作为独立工具使用。这里先独立测试，把三条不同长度的输入组装成一批：

```python
inputs_1 = [0, 1, 2, 3, 4]
inputs_2 = [5, 6]
inputs_3 = [7, 8, 9]
batch = (inputs_1, inputs_2, inputs_3)
print(custom_collate_draft_1(batch))
```

结果：

```text
tensor([[ 0,  1,  2,  3,  4],
        [ 5,  6, 50256, 50256, 50256],
        [ 7,  8,  9, 50256, 50256]])
```

可见所有输入都补齐到了最长输入 `inputs_1` 的长度（5 个 token ID）。

![图 7.9](/figures/ch07/figure-7-9.png)

> **图 7.9** 组批过程的五个子步骤，现在聚焦步骤 2.4：创建目标 token ID。这一步使模型能够学习并预测需要生成的 token。

刚实现的只是从输入列表创建批次的 collate 函数；如前所述，还需要创建与输入 ID 批次对应的**目标 token ID**批次（图 7.9、7.10），它们代表希望模型生成的内容，也是训练时计算损失、更新权重所必需的。因此修改 collate 函数，让它同时返回输入与目标 token ID。

与预训练 LLM 时一样，目标 token ID 与输入 token ID 相同但向右平移一个位置（图 7.10），使 LLM 学会预测序列中的下一个 token。

![图 7.10](/figures/ch07/figure-7-10.png)

> **图 7.10** 指令微调中输入与目标的 token 对齐：每条输入序列对应的目标序列由 token ID 右移一位、去掉输入第一个 token 并追加一个文末 token 得到。

更新后的函数：

```python
def custom_collate_draft_2(batch, pad_token_id=50256, device="cpu"):
    batch_max_length = max(len(item) + 1 for item in batch)
    inputs_lst, targets_lst = [], []
    for item in batch:
        new_item = item.copy()
        new_item += [pad_token_id]
        padded = new_item + [pad_token_id] * (batch_max_length - len(new_item))
        inputs = torch.tensor(padded[:-1])  # 输入截断最后一个 token
        targets = torch.tensor(padded[1:])  # 目标右移 +1
        inputs_lst.append(inputs)
        targets_lst.append(targets)
    inputs_tensor = torch.stack(inputs_lst).to(device)
    targets_tensor = torch.stack(targets_lst).to(device)
    return inputs_tensor, targets_tensor

inputs, targets = custom_collate_draft_2(batch)
print(inputs)
print(targets)
```

应用到前面的三条输入示例，返回输入与目标批次：

```text
tensor([[ 0,  1,  2,  3,  4],
        [ 5,  6, 50256, 50256, 50256],
        [ 7,  8,  9, 50256, 50256]])
tensor([[ 1,  2,  3,  4, 50256],
        [ 6, 50256, 50256, 50256, 50256],
        [ 8,  9, 50256, 50256, 50256]])
```

下一步（图 7.11 的步骤 2.5）把所有填充 token 赋值为 `-100` 占位符。这个特殊值让这些填充 token 不参与训练损失计算，确保只有有意义的数据影响模型学习。（分类微调时不必担心这一点，因为只基于最后一个输出 token 训练。）

但注意：要在目标列表中**保留一个**文末 token（ID 50256），如图 7.12 所示。保留它使 LLM 学会在回复结束时生成文末 token，我们可以用它作为生成回复已完成的标志。

![图 7.11](/figures/ch07/figure-7-11.png)

> **图 7.11** 组批过程的五个子步骤：在把 token ID 右移一位并追加文末 token 得到目标序列后，步骤 2.5 用占位符值（-100）替换填充用的文末 token。

![图 7.12](/figures/ch07/figure-7-12.png)

> **图 7.12** 目标批次的 token 替换过程（步骤 2.4/2.5）：除每条目标序列中**第一个**文末（填充）token 外，其余全部替换为 -100，保留首个文末 token 以让模型学会停止生成。

最终版 `custom_collate_fn` 把目标列表中 ID 为 50256 的填充 token 替换为 `-100`，并新增 `allowed_max_length` 参数以便可选地限制样本长度（当你使用自己的、超过 GPT-2 支持的 1,024-token 上下文大小的数据集时很有用）：

```python
def custom_collate_fn(
        batch,
        pad_token_id=50256,
        ignore_index=-100,
        allowed_max_length=None,
        device="cpu"
):
    batch_max_length = max(len(item) + 1 for item in batch)
    inputs_lst, targets_lst = [], []
    for item in batch:
        new_item = item.copy()
        new_item += [pad_token_id]
        padded = new_item + [pad_token_id] * (batch_max_length - len(new_item))
        inputs = torch.tensor(padded[:-1])  # 输入截断最后一个 token
        targets = torch.tensor(padded[1:])  # 目标右移 +1
        mask = targets == pad_token_id
        indices = torch.nonzero(mask).squeeze()
        if indices.numel() > 1:
            targets[indices[1:]] = ignore_index  # 除首个外全部替换为 ignore_index
        if allowed_max_length is not None:
            inputs = inputs[:allowed_max_length]    # 可选截断到最大长度
            targets = targets[:allowed_max_length]
        inputs_lst.append(inputs)
        targets_lst.append(targets)
    inputs_tensor = torch.stack(inputs_lst).to(device)
    targets_tensor = torch.stack(targets_lst).to(device)
    return inputs_tensor, targets_tensor
```

再次在示例批次上测试：

```python
inputs, targets = custom_collate_fn(batch)
print(inputs)
print(targets)
```

第一个张量为输入，第二个为目标：

```text
tensor([[ 0,  1,  2,  3,  4],
        [ 5,  6, 50256, 50256, 50256],
        [ 7,  8,  9, 50256, 50256]])
tensor([[ 1,  2,  3,  4, 50256],
        [ 6, 50256, -100, -100, -100],
        [ 8,  9, 50256, -100, -100]])
```

修改如期生效：目标列表中插入了 `-100`。其背后的逻辑是什么？看一个自包含的小例子，每个输出 logit 对应词表中的一个潜在 token，用第 5 章引入的交叉熵损失计算：

```python
logits_1 = torch.tensor([[-1.0, 1.0], [-0.5, 1.5]])
targets_1 = torch.tensor([0, 1])  # 要生成的正确 token 索引
loss_1 = torch.nn.functional.cross_entropy(logits_1, targets_1)
print(loss_1)

logits_2 = torch.tensor([[-1.0, 1.0], [-0.5, 1.5], [-0.5, 1.5]])
targets_2 = torch.tensor([0, 1, 1])
loss_2 = torch.nn.functional.cross_entropy(logits_2, targets_2)
print(loss_2)

targets_3 = torch.tensor([0, 1, -100])
loss_3 = torch.nn.functional.cross_entropy(logits_2, targets_3)
print(loss_3)
print("loss_1 == loss_3:", loss_1 == loss_3)
```

前两个损失分别为 `tensor(1.1269)` 与 `tensor(0.7936)`：增加第三个 token 会影响损失计算。但把第三个目标 token ID 换成 -100 后：

```text
tensor(1.1269)
loss_1 == loss_3: tensor(True)
```

三个训练样本的损失与前面两个样本的损失完全相同。换言之，交叉熵损失忽略了 `targets_3` 中值为 -100 的第三项。（有兴趣的读者可把 -100 换成其他既非 0 也非 1 的 token ID，会报错。）

为什么 -100 会被交叉熵忽略？因为 PyTorch `cross_entropy` 的默认设置是 `cross_entropy(..., ignore_index=-100)`：它忽略标签为 -100 的目标。我们正是利用这一 `ignore_index` 忽略为让批次内训练样本等长而添加的额外文末（填充）token；同时保留一个 50256，让 LLM 学会生成文末 token 以表示回复结束。

除了屏蔽填充 token，通常还可以屏蔽与**指令部分**对应的目标 token ID（图 7.13）：这样交叉熵损失只对生成回复的目标 ID 计算，模型会专注于生成准确回复而非记忆指令，有助于减轻过拟合。

![图 7.13](/figures/ch07/figure-7-13.png)

> **图 7.13** 左：训练时分词并送入 LLM 的格式化输入文本；右：为 LLM 准备的目标文本，可选择把指令部分对应的 token ID 替换为 -100 屏蔽掉，使计算损失时不考虑指令。

截至本书写作时，研究者对指令微调中屏蔽指令是否普遍有益仍有分歧。例如 Shi 等人 2024 年的论文《Instruction Tuning With Loss Over Instructions》（https://arxiv.org/abs/2405.14394）表明不屏蔽指令反而有利于 LLM 性能（详见附录 B）。这里不施加该屏蔽，留作有兴趣读者的可选练习。

> **练习 7.2 指令与输入屏蔽** 完成本章并用 `InstructionDataset` 微调模型后，把指令与输入对应的 token 替换为 -100 掩码，采用图 7.13 所示的指令屏蔽方法，评估它是否对模型性能有正面影响。

## 7.4 为指令数据集创建数据加载器

已完成 `InstructionDataset` 类与 `custom_collate_fn` 函数（图 7.14）。现在把它们接入 PyTorch 数据加载器，自动完成打乱与组批。

![图 7.14](/figures/ch07/figure-7-14.png)

> **图 7.14** 指令微调 LLM 的三阶段流程：数据集已备好并实现了自定义 collate 函数，现在可为训练、验证、测试集创建并应用数据加载器。

实现前先简要讨论 `custom_collate_fn` 的设备设置：其中包含把输入与目标张量转移到指定设备（如 `torch.stack(inputs_lst).to(device)`）的代码，`device` 可为 `"cpu"`、`"cuda"`（NVIDIA GPU），或在 Apple Silicon Mac 上可选 `"mps"`。

> **注** 由于 PyTorch 对 Apple Silicon 的支持仍属实验性，使用 `"mps"` 设备可能导致与本章结果存在数值差异。

以前我们在主训练循环里把数据转移到目标设备；把这一步放进 collate 函数的好处是，设备转移作为训练循环之外的后台过程执行，不会阻塞 GPU 训练。

```python
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
# if torch.backends.mps.is_available():
#     device = torch.device("mps")  # 取消注释可在 Apple Silicon 芯片上使用 GPU
print("Device:", device)
```

根据机器不同，打印 `"Device: cpu"` 或 `"Device: cuda"`。为了在把函数接入 `DataLoader` 时复用选定的设备，用 Python `functools` 标准库的 `partial` 预填 `device` 参数，同时把 `allowed_max_length` 设为 1024，把数据截断到稍后要微调的 GPT-2 支持的最大上下文长度：

```python
from functools import partial
customized_collate_fn = partial(
    custom_collate_fn,
    device=device,
    allowed_max_length=1024
)
```

现在用自定义 collate 函数设置数据加载器（如果操作系统支持并行 Python 进程，可尝试增大 `num_workers`）：

```python
from torch.utils.data import DataLoader
num_workers = 0
batch_size = 8
torch.manual_seed(123)
train_dataset = InstructionDataset(train_data, tokenizer)
train_loader = DataLoader(
    train_dataset, batch_size=batch_size,
    collate_fn=customized_collate_fn,
    shuffle=True, drop_last=True, num_workers=num_workers
)
val_dataset = InstructionDataset(val_data, tokenizer)
val_loader = DataLoader(
    val_dataset, batch_size=batch_size,
    collate_fn=customized_collate_fn,
    shuffle=False, drop_last=False, num_workers=num_workers
)
test_dataset = InstructionDataset(test_data, tokenizer)
test_loader = DataLoader(
    test_dataset, batch_size=batch_size,
    collate_fn=customized_collate_fn,
    shuffle=False, drop_last=False, num_workers=num_workers
)
```

检查训练加载器产生的输入与目标批次维度：

```python
print("Train loader:")
for inputs, targets in train_loader:
    print(inputs.shape, targets.shape)
```

输出（为节省篇幅截断）：

```text
Train loader:
torch.Size([8, 61]) torch.Size([8, 61])
torch.Size([8, 76]) torch.Size([8, 76])
torch.Size([8, 73]) torch.Size([8, 73])
...
torch.Size([8, 74]) torch.Size([8, 74])
torch.Size([8, 69]) torch.Size([8, 69])
```

第一批输入与目标维度为 8 × 61：8 是批大小，61 是该批每条训练样本的 token 数；第二批则是 76。得益于自定义 collate 函数，数据加载器能创建长度各异的批次。下一节加载预训练 LLM，随后用这些数据加载器微调它。

## 7.5 加载预训练 LLM

我们花了很多时间准备指令微调数据集，这是监督式微调的关键；其余许多方面与预训练相同，可复用前几章大量代码。

开始指令微调前，先加载要微调的预训练 GPT 模型（图 7.15）。与之前不同，这次不加载最小的 1.24 亿参数模型，而是加载 3.55 亿参数的中等模型：1.24 亿模型容量太有限，难以通过指令微调取得令人满意的结果——较小模型缺乏学习并保留高质量指令遵循所需的复杂模式与细腻行为的能力。

![图 7.15](/figures/ch07/figure-7-15.png)

> **图 7.15** 指令微调 LLM 的三阶段流程：数据集准备之后，先加载预训练 LLM 作为后续训练的基础。

加载代码与预训练（5.5 节）、分类微调（6.4 节）相同，只需把 `"gpt2-small (124M)"` 改为 `"gpt2-medium (355M)"`。

> **注** 执行以下代码会开始下载中型 GPT 模型，约占 1.42 GB 存储空间，大致是小型模型的三倍。

清单 7.7 加载预训练模型：

```python
from gpt_download import download_and_load_gpt2
from chapter04 import GPTModel
from chapter05 import load_weights_into_gpt

BASE_CONFIG = {
    "vocab_size": 50257,    # 词表大小
    "context_length": 1024, # 上下文长度
    "drop_rate": 0.0,       # dropout 率
    "qkv_bias": True        # 查询-键-值偏置
}
model_configs = {
    "gpt2-small (124M)":  {"emb_dim": 768,  "n_layers": 12, "n_heads": 12},
    "gpt2-medium (355M)": {"emb_dim": 1024, "n_layers": 24, "n_heads": 16},
    "gpt2-large (774M)":  {"emb_dim": 1280, "n_layers": 36, "n_heads": 20},
    "gpt2-xl (1558M)":    {"emb_dim": 1600, "n_layers": 48, "n_heads": 25},
}
CHOOSE_MODEL = "gpt2-medium (355M)"
BASE_CONFIG.update(model_configs[CHOOSE_MODEL])
model_size = CHOOSE_MODEL.split(" ")[-1].lstrip("(").rstrip(")")
settings, params = download_and_load_gpt2(
    model_size=model_size, models_dir="gpt2"
)
model = GPTModel(BASE_CONFIG)
load_weights_into_gpt(model, params)
model.eval()
```

执行后会下载若干文件（checkpoint、encoder.json、hparams.json、model.ckpt.data-00000-of-00001（1.42 GB）等）。

现在用验证集第一条任务评估预训练 LLM 的零样本表现，把它输出与期望回复对比，建立微调前的基线：

```python
torch.manual_seed(123)
input_text = format_input(val_data[0])
print(input_text)
from chapter05 import generate, text_to_token_ids, token_ids_to_text
token_ids = generate(
    model=model,
    idx=text_to_token_ids(input_text, tokenizer),
    max_new_tokens=35,
    context_size=BASE_CONFIG["context_length"],
    eos_id=50256,
)
generated_text = token_ids_to_text(token_ids, tokenizer)
response_text = generated_text[len(input_text):].strip()
print(response_text)
```

指令内容为：

```text
Below is an instruction that describes a task. Write a response that appropriately completes the request.

### Instruction: Convert the active sentence to passive: 'The chef cooks the meal every day.'
```

用第 5 章的 `generate` 函数生成模型回复。`generate` 返回的是**输入与输出拼接后的文本**——这在预训练 LLM 主要作为文本补全模型时很方便，但评估具体任务时往往只想看模型生成的回复。因此需要从 `generated_text` 开头减去输入指令的长度，再用 `.strip()` 去除首尾空白：

输出为：

```text
### Response:

The chef cooks the meal every day.

### Instruction:

Convert the active sentence to passive: 'The chef cooks the
```

可见预训练模型尚不能正确遵循指令：它虽然创建了 Response 分节，却只是重复原句和部分指令，没能把主动句改为被动语态。接下来实现微调流程，提升模型理解并恰当响应这类请求的能力。

## 7.6 在指令数据上微调 LLM

现在对 LLM 做指令微调（图 7.16）：把上一节加载的预训练模型，用本章前面准备的指令数据集进一步训练。数据集处理已经完成，训练本身可直接复用第 5 章的损失计算与训练函数。

![图 7.16](/figures/ch07/figure-7-16.png)

> **图 7.16** 指令微调 LLM 的三阶段流程：步骤 5 用准备好的指令数据集训练上一节加载的预训练模型。

训练前先计算训练集与验证集的初始损失：

```python
from chapter05 import calc_loss_loader, train_model_simple
model.to(device)
torch.manual_seed(123)
with torch.no_grad():
    train_loss = calc_loss_loader(train_loader, model, device, num_batches=5)
    val_loss = calc_loss_loader(val_loader, model, device, num_batches=5)
print("Training loss:", train_loss)
print("Validation loss:", val_loss)
```

初始损失：

```text
Training loss: 3.825908660888672
Validation loss: 3.7619335651397705
```

我们的目标是最小化该损失。

> **应对硬件限制** GPT-2 medium（3.55 亿参数）比 GPT-2 small（1.24 亿参数）更耗算力。若受硬件限制，可把 `CHOOSE_MODEL = "gpt2-medium (355M)"` 改回 `"gpt2-small (124M)"`（见 7.5 节）；或者用 GPU 加速训练。本书代码仓库的补充章节列出了若干云 GPU 选项：https://mng.bz/EOEq。在兼容 GPU 上运行无需改代码，可大幅提速。本章结果是在 A100 GPU 上用 GPT-2 medium 训练得到的。

清单 7.8 对预训练 LLM 做指令微调。初始化优化器、设置 epoch 数、评估频率，并以 7.5 节看过的验证集第一条指令 `val_data[0]` 作为起始上下文，在训练中评估生成回复：

```python
import time
start_time = time.time()
torch.manual_seed(123)
optimizer = torch.optim.AdamW(
    model.parameters(), lr=0.00005, weight_decay=0.1
)
num_epochs = 2
train_losses, val_losses, tokens_seen = train_model_simple(
    model, train_loader, val_loader, optimizer, device,
    num_epochs=num_epochs, eval_freq=5, eval_iter=5,
    start_context=format_input(val_data[0]), tokenizer=tokenizer
)
end_time = time.time()
execution_time_minutes = (end_time - start_time) / 60
print(f"Training completed in {execution_time_minutes:.2f} minutes.")
```

两个 epoch 在不同设备上的参考运行时间：

| 模型 | 设备 | 两个 epoch 运行时间 |
|---|---|---|
| gpt2-medium (355M) | CPU (M3 MacBook Air) | 15.78 分钟 |
| gpt2-medium (355M) | GPU (NVIDIA L4) | 1.83 分钟 |
| gpt2-medium (355M) | GPU (NVIDIA A100) | 0.86 分钟 |
| gpt2-small (124M) | CPU (M3 MacBook Air) | 5.74 分钟 |
| gpt2-small (124M) | GPU (NVIDIA L4) | 0.69 分钟 |
| gpt2-small (124M) | GPU (NVIDIA A100) | 0.39 分钟 |

训练输出（节选）：

```text
Ep 1 (Step 000000): Train loss 2.637, Val loss 2.626
Ep 1 (Step 000005): Train loss 1.174, Val loss 1.103
Ep 1 (Step 000010): Train loss 0.872, Val loss 0.944
Ep 1 (Step 000015): Train loss 0.857, Val loss 0.906
...
Ep 1 (Step 000115): Train loss 0.520, Val loss 0.665
Below is an instruction that describes a task. Write a response that appropriately completes the request.
### Instruction: Convert the active sentence to passive: 'The chef cooks the meal every day.'
### Response: The meal is prepared every day by the chef.<|endoftext|>
Ep 2 (Step 000120): Train loss 0.438, Val loss 0.670
...
Ep 2 (Step 000230): Train loss 0.300, Val loss 0.657
Below is an instruction that describes a task. Write a response that appropriately completes the request.
### Instruction: Convert the active sentence to passive: 'The chef cooks the meal every day.'
### Response: The meal is cooked every day by the chef.<|endoftext|>
Training completed in 0.87 minutes.
```

训练与验证损失在两个 epoch 中持续下降，表明模型有效学习、逐步提升遵循指令的能力。（既然两个 epoch 内已有效学习，继续训练第三个 epoch 并非必要，甚至可能因过拟合而适得其反。）

每个 epoch 末尾生成的回复让我们能直观检查模型是否正确执行验证集任务：此处模型成功把主动句 "The chef cooks the meal every day." 转换为被动语态 "The meal is cooked every day by the chef."。

用第 5 章的 `plot_losses` 查看训练与验证损失曲线：

```python
from chapter05 import plot_losses
epochs_tensor = torch.linspace(0, num_epochs, len(train_losses))
plot_losses(epochs_tensor, tokens_seen, train_losses, val_losses)
```

![图 7.17](/figures/ch07/figure-7-17.png)

> **图 7.17** 两个 epoch 中训练与验证损失趋势：实线为训练损失，初期急剧下降后趋稳；虚线为验证损失，走势类似。

从图 7.17 可见，训练初期损失快速下降，说明模型迅速学到有意义的模式与表示；进入第二个 epoch 后损失继续下降但更缓慢，表明模型在细调已学表示、收敛到稳定解。

不过，比起损失曲线，更关键的是回复质量与正确性。接下来抽取回复并存储，以便评估与量化。

## 7.7 抽取并保存回复

模型已在指令数据集的训练部分完成微调，现在在留出测试集上评估其表现：先抽取模型对测试集各输入的回复以供人工分析，再量化评估回复质量（图 7.18）。

![图 7.18](/figures/ch07/figure-7-18.png)

> **图 7.18** 指令微调 LLM 的三阶段流程：先抽取微调后 LLM 的回复，再用另一个 LLM 自动评估这些回复。

> **练习 7.3 在原始 Alpaca 数据集上微调** Stanford 研究者的 Alpaca 数据集是最早、最流行的公开指令数据集之一，含 52,002 条数据，可作为这里 `instruction-data.json` 的替代：https://mng.bz/NBnE。它约有本章所用数据的 50 倍，且多数条目更长，强烈建议用 GPU 训练；若遇到显存不足，可把 `batch_size` 从 8 降到 4、2 甚至 1，也可把 `allowed_max_length` 从 1,024 降到 512 或 256。

用 `generate` 函数抽取回复，并打印测试集前三条的期望答案与模型回复以作对比：

```python
torch.manual_seed(123)
for entry in test_data[:3]:
    input_text = format_input(entry)
    token_ids = generate(
        model=model,
        idx=text_to_token_ids(input_text, tokenizer).to(device),
        max_new_tokens=256,
        context_size=BASE_CONFIG["context_length"],
        eos_id=50256
    )
    generated_text = token_ids_to_text(token_ids, tokenizer)
    response_text = (
        generated_text[len(input_text):]
        .replace("### Response:", "")
        .strip()
    )
    print(input_text)
    print(f"\nCorrect response:\n>> {entry['output']}")
    print(f"\nModel response:\n>> {response_text.strip()}")
    print("-------------------------------------")
```

如前所述，`generate` 返回输入与输出拼接的文本，因此通过切片与 `.replace()` 抽取出模型回复。对前三条指令（「用明喻改写句子」「雷暴通常与哪种云相关」「《傲慢与偏见》的作者是谁」），模型表现相对不错：第 1 与第 3 条明显正确；第 2 条接近但不完全准确——模型回答「积云（cumulus cloud）」而非「积雨云（cumulonimbus）」，不过积云确实可能发展为能产生雷暴的积雨云。

更重要的是，指令微调模型的评估不像分类微调那样简单（只需计算正确类别标签的百分比）。实践中，聊天机器人等指令微调 LLM 通常通过多种方式评估：

- **短答案与选择题基准**，如 MMLU（Measuring Massive Multitask Language Understanding，https://arxiv.org/abs/2009.03300），测试模型通用知识；
- **与人类偏好对比**，如 LMSYS Chatbot Arena（https://arena.lmsys.org）；
- **自动化对话基准**，用另一个 LLM（如 GPT-4）为回复打分，如 AlpacaEval（https://tatsu-lab.github.io/alpaca_eval/）。

实践中可同时考虑这三类：选择题问答、人工评估与自动化对话指标。由于我们主要关心对话表现而非仅选择题能力，人工评估与自动化指标更相关。

> **对话表现** LLM 的对话表现指其通过理解上下文、细微语义与意图进行类人交流的能力，涵盖给出相关连贯回复、保持一致、适应不同主题与交互风格等技能。

人工评估虽能提供宝贵洞见，但相当费力耗时，尤其面对大量回复时（例如读完并给全部 1,100 条回复打分需要巨大工作量）。因此，考虑到当前任务规模，我们采用类似自动化对话基准的方法：用另一个 LLM 自动评估回复，从而高效评估生成质量，省去大量人工投入。

这里借鉴 AlpacaEval 的思路，用另一个 LLM 评估微调模型的回复；但不依赖公开基准数据集，而是使用我们自己的自定义测试集，以便针对指令数据集所代表的预期用例做更有针对性的评估。

为准备评估数据，把生成的模型回复追加到 `test_data` 字典并保存为 `instruction-data-with-response.json` 以便记录与日后分析。以下代码与之前一样使用 `generate`，但遍历整个 `test_data`，把回复写入字典而非打印：

```python
from tqdm import tqdm
for i, entry in tqdm(enumerate(test_data), total=len(test_data)):
    input_text = format_input(entry)
    token_ids = generate(
        model=model,
        idx=text_to_token_ids(input_text, tokenizer).to(device),
        max_new_tokens=256,
        context_size=BASE_CONFIG["context_length"],
        eos_id=50256
    )
    generated_text = token_ids_to_text(token_ids, tokenizer)
    response_text = (
        generated_text[len(input_text):]
        .replace("### Response:", "")
        .strip()
    )
    test_data[i]["model_response"] = response_text
with open("instruction-data-with-response.json", "w") as file:
    json.dump(test_data, file, indent=4)  # indent 用于美观打印
```

在 A100 GPU 上处理约 1 分钟，在 M3 MacBook Air 上约 6 分钟。查看一条确认 `model_response` 已正确加入：

```python
print(test_data[0])
```

```text
{'instruction': 'Rewrite the sentence using a simile.',
 'input': 'The car is very fast.',
 'output': 'The car is as fast as lightning.',
 'model_response': 'The car is as fast as a bullet.'}
```

最后保存模型以便日后项目复用：

```python
import re
file_name = f"{re.sub(r'[ ()]', '', CHOOSE_MODEL) }-sft.pth"
torch.save(model.state_dict(), file_name)
print(f"Model saved as {file_name}")
```

保存文件名为 `gpt2-medium355M-sft.pth`，可通过 `model.load_state_dict(torch.load("gpt2-medium355M-sft.pth"))` 加载。

## 7.8 评估微调后的 LLM

前面通过查看测试集三条样本的回复粗略判断模型表现；但这难以扩展到大量回复。因此实现一种方法，用另一个更大的 LLM 自动评估微调模型的回复质量（图 7.19）。

![图 7.19](/figures/ch07/figure-7-19.png)

> **图 7.19** 指令微调 LLM 三阶段的最后一步：抽取微调模型对测试集的回复后，用另一个 LLM 自动打分量化性能。

这里使用 Meta AI 开发的 8B 参数指令微调版 **Llama 3** 模型，可通过开源应用 Ollama（https://ollama.com）在本地运行。

> **注** Ollama 是在笔记本上运行 LLM 的高效应用，封装了开源 `llama.cpp` 库（https://github.com/ggerganov/llama.cpp），后者用纯 C/C++ 实现 LLM 以最大化效率。但 Ollama 只用于文本生成（推理），不支持训练或微调 LLM。

> **通过 Web API 使用更大的 LLM** 本地运行的 8B Llama 3 已相当强大，但不如 OpenAI 的 GPT-4 等大型闭源模型。有兴趣通过 OpenAI API 用 GPT-4 评估生成回复的读者，可在本书补充材料中找到可选 notebook：https://mng.bz/BgEv。

按 https://ollama.com 的说明安装 Ollama：macOS 与 Windows 用户打开下载的 Ollama 应用，若提示安装命令行用法请选择 Yes；Linux 用户使用官网安装命令。要运行下面的评估代码，需先启动 Ollama：要么启动 Ollama 应用，要么在单独终端执行 `ollama serve`（图 7.20）。

![图 7.20](/figures/ch07/figure-7-20.png)

> **图 7.20** 运行 Ollama 的两种方式：左为在单独终端执行 `ollama serve`；右为在 macOS 上让 Ollama 应用在后台运行。

在 Ollama 应用或 `ollama serve` 已运行的情况下，在命令行（而非 Python 会话）执行：

```bash
ollama run llama3
```

首次执行会自动下载约 4.7 GB 的模型。下载完成后进入命令行交互界面，可试着问「What do llamas eat?」。输入 `/bye` 结束 `ollama run llama3` 会话，但本章后续仍需保持 `ollama serve` 或 Ollama 应用运行。

> **其他 Ollama 模型** `ollama run llama3` 中的 `llama3` 指 8B 参数指令微调版 Llama 3，约需 16 GB 内存。若内存不足，可试更小的 3.8B 参数 `phi3` 模型（约 8 GB 内存）；更强大的机器可把 `llama3` 换成 `llama3:70b` 使用 700 亿参数模型，但资源需求显著更高。

用以下代码确认 Ollama 会话正在运行：

```python
import psutil

def check_if_running(process_name):
    running = False
    for proc in psutil.process_iter(["name"]):
        if process_name in proc.info["name"]:
            running = True
            break
    return running

ollama_running = check_if_running("ollama")
if not ollama_running:
    raise RuntimeError("Ollama not running. Launch ollama before proceeding.")
print("Ollama running:", check_if_running("ollama"))
```

确认输出 `Ollama running: True`；若为 `False`，检查 `ollama serve` 或 Ollama 应用是否在运行。

> **在新的 Python 会话中运行代码** 若已关闭之前的 Python 会话，或想在其他会话执行剩余代码，可加载先前保存的 `instruction-data-with-response.json` 并重新定义 `format_input`：
> ```python
> import json
> from tqdm import tqdm
> file_path = "instruction-data-with-response.json"
> with open(file_path, "r") as file:
>     test_data = json.load(file)
> def format_input(entry):
>     instruction_text = (
>         f"Below is an instruction that describes a task. "
>         f"Write a response that appropriately completes the request."
>         f"\n\n### Instruction:\n{entry['instruction']}"
>     )
>     input_text = (f"\n\n### Input:\n{entry['input']}" if entry["input"] else "")
>     return instruction_text + input_text
> ```

除 `ollama run` 外，还可通过 Python 调用其 REST API 与模型交互。清单 7.10 的 `query_model` 演示了用法：

```python
import urllib.request

def query_model(prompt, model="llama3", url="http://localhost:11434/api/chat"):
    data = {
        "model": model,
        "messages": [{"role": "user", "content": prompt}],
        "options": {"seed": 123, "temperature": 0, "num_ctx": 2048}
    }
    payload = json.dumps(data).encode("utf-8")
    request = urllib.request.Request(url, payload, method="POST")
    request.add_header("Content-Type", "application/json")
    response_data = ""
    with urllib.request.urlopen(request) as response:
        while True:
            line = response.readline().decode("utf-8")
            if not line:
                break
            response_json = json.loads(line)
            response_data += response_json["message"]["content"]
    return response_data

model = "llama3"
result = query_model("What do Llamas eat?", model)
print(result)
```

其中 `data` 字典构造请求载荷，`seed`、`temperature=0` 等选项用于获得确定性回复；`urllib.request.Request` 创建 POST 请求并添加 JSON 头部；随后逐行读取流式响应并拼接内容。

`query_model` 返回类似：

```text
Llamas are ruminant animals, which means they have a four-chambered stomach that allows them to digest plant-based foods. Their diet typically consists of:
1. Grasses: Llamas love to graze on grasses, including tall grasses, short grasses, and even weeds. ...
```

利用 `query_model`，可让 Llama 3 以测试集正确答案为参照，给微调模型的回复打 0 到 100 分。先对前面看过的三条测试样本试试：

```python
for entry in test_data[:3]:
    prompt = (
        f"Given the input `{format_input(entry)}` "
        f"and correct output `{entry['output']}`, "
        f"score the model response `{entry['model_response']}`"
        f" on a scale from 0 to 100, where 100 is the best score. "
    )
    print("\nDataset response:")
    print(">>", entry['output'])
    print("\nModel response:")
    print(">>", entry["model_response"])
    print("\nScore:")
    print(">>", query_model(prompt))
    print("\n-------------------------")
```

输出（Ollama 目前并非完全确定性，生成文本可能略有差异）显示 Llama 3 给出了合理的评价，能在答案不完全正确时给部分分：例如「积云」的回答被认可了部分正确性，同时指出应为积雨云。

上面的提示会返回详细评价加分数；可修改提示让它只输出 0–100 的整数分，从而计算平均分，作为更简洁的量化指标。清单 7.11 的 `generate_model_scores` 在提示末尾加上「Respond with the integer number only.」：

```python
def generate_model_scores(json_data, json_key, model="llama3"):
    scores = []
    for entry in tqdm(json_data, desc="Scoring entries"):
        prompt = (
            f"Given the input `{format_input(entry)}` "
            f"and correct output `{entry['output']}`, "
            f"score the model response `{entry[json_key]}`"
            f" on a scale from 0 to 100, where 100 is the best score. "
            f"Respond with the integer number only."
        )
        score = query_model(prompt, model)
        try:
            scores.append(int(score))
        except ValueError:
            print(f"Could not convert score: {score}")
            continue
    return scores

scores = generate_model_scores(test_data, "model_response")
print(f"Number of scores: {len(scores)} of {len(test_data)}")
print(f"Average score: {sum(scores)/len(scores):.2f}\n")
```

应用到整个 `test_data`，在 M3 MacBook Air 上约 1 分钟：

```text
Scoring entries: 100%|██████████| 110/110 [01:10<00:00, 1.56it/s]
Number of scores: 110 of 110
Average score: 50.32
```

微调模型平均分略高于 50，可作为与其他模型或不同训练配置对比的基准。注意 Ollama 在不同操作系统上并非完全确定性，所得分数可能与上述略有出入；为得到更稳健结果，可多次评估取平均。

 > **参考对照** 用同样方法评估，未经任何微调的 Llama 3 8B 基础模型在本测试集上平均得 58.51 分；在通用指令遵循数据集上微调过的 Llama 3 8B instruct 模型平均得 82.6 分。

要进一步提升模型表现，可探索：
- 调整微调超参数，如学习率、批大小或 epoch 数；
- 增大训练数据集规模或丰富样本多样性，覆盖更广主题与风格；
- 尝试不同提示或指令格式，更有效引导模型回复；
- 使用更大的预训练模型，其容量更能捕捉复杂模式并生成准确回复。

## 7.9 结论

本章标志着我们走完 LLM 开发周期的完整旅程：实现 LLM 架构、预训练 LLM、针对具体任务微调，如图 7.21 所总结。下面讨论一些后续方向。

![图 7.21](/figures/ch07/figure-7-21.png)

> **图 7.21** 编写 LLM 的三个主要阶段。上一章把预训练 LLM 微调为文本分类器；本章把预训练 LLM 微调为遵循指令的模型。

### 7.9.1 接下来做什么

虽然覆盖了最核心步骤，指令微调之后还有一个可选步骤：**偏好微调**（preference fine-tuning），对让模型更贴合特定用户偏好特别有用。有兴趣可在本书补充 GitHub 仓库的 `04_preference-tuning-with-dpo` 文件夹查看：https://mng.bz/dZwD。

除正文外，GitHub 仓库还包含一个大型附加材料集合，详见 README 的 Bonus Material 章节：https://mng.bz/r12g。

> **练习 7.4 用 LoRA 做参数高效微调** 为更高效地指令微调 LLM，修改本章代码以使用附录 E 中的低秩适配方法（LoRA），比较修改前后的训练运行时间与模型性能。

### 7.9.2 在快速变化的领域保持更新

AI 与 LLM 研究正以极快（且视对象而言令人兴奋）的速度演进。跟进最新进展的一种方式是在 arXiv 浏览近期论文：https://arxiv.org/list/cs.LG/recent。此外，许多研究者与从业者在 X（原 Twitter）和 Reddit 上积极分享与讨论最新动态，其中 r/LocalLLaMA 子版块尤其适合连接社区、了解最新工具与趋势。我也会在博客 https://magazine.sebastianraschka.com 与 https://sebastianraschka.com/blog/ 定期分享 LLM 研究前沿洞见。

### 7.9.3 结语

希望你喜欢这段从零实现 LLM、亲手编写预训练与微调函数的旅程。在我看来，从零构建 LLM 是深入理解其工作原理最有效的方式；愿这种动手实践为你打下扎实的 LLM 开发基础。

本书主要出于教学目的；若希望将更强大的 LLM 用于真实应用，推荐探索 Axolotl（https://github.com/OpenAccess-AI-Collective/axolotl）或 LitGPT（https://github.com/Lightning-AI/litgpt，我也参与其开发）等流行工具。

感谢你与我一同走过这段学习旅程，祝你在 LLM 与 AI 这个激动人心的领域未来一切顺利！

## 小结

- 指令微调流程让预训练 LLM 学会遵循人类指令并生成期望回复。
- 准备数据集包括下载「指令—回复」数据集、格式化条目，并划分为训练、验证、测试集。
- 训练批次由自定义 collate 函数构造：填充序列、创建目标 token ID，并屏蔽填充 token。
- 加载 3.55 亿参数的预训练 GPT-2 medium 模型作为指令微调起点。
- 用与预训练类似的训练循环，在指令数据集上微调预训练模型。
- 评估包括抽取模型在测试集上的回复并打分（例如用另一个 LLM）。
- 使用 Ollama 运行的 8B 参数 Llama 模型可自动为测试集回复打分，以平均分量化性能。
