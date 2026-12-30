# 第 6 章 针对分类任务微调

到目前为止，我们已编写 LLM 架构、完成预训练，并学会了如何从 OpenAI 等外部来源导入预训练权重。现在开始收获成果：针对特定目标任务（如文本分类）对 LLM 做微调。具体例子是把短信分类为「垃圾短信」（spam）或「非垃圾短信」（not spam）。图 6.1 高亮了 LLM 微调的两条主要路线：分类微调（第 8 步）与指令微调（第 9 步）。

### 本章内容

- 介绍不同的 LLM 微调方式
- 为文本分类准备数据集
- 改造预训练 LLM 以便微调
- 微调 LLM 识别垃圾短信
- 评估微调后 LLM 分类器的准确率
- 用微调后的 LLM 对新数据分类

## 6.1 微调的不同类别

微调语言模型最常见的方式是**指令微调**与**分类微调**。指令微调是指用一组带具体指令的任务训练语言模型，提升它理解和执行自然语言提示所描述任务的能力，如图 6.2 所示。

![图 6.1](/figures/ch06/figure-6-1.png)

> **图 6.1** 编写 LLM 的三个主要阶段。本章聚焦阶段 3（第 8 步）：把预训练 LLM 微调为分类器。

![图 6.2](/figures/ch06/figure-6-2.png)

> **图 6.2** 两种指令微调场景：上图要求模型判断一段文本是否为垃圾短信；下图给出把英语句子翻译成德语的指令。

在分类微调中（如果你有机器学习背景，可能已经熟悉这一概念），模型被训练去识别一组特定的类别标签，例如「垃圾短信」与「非垃圾短信」。分类任务远不止 LLM 与邮件过滤：还包括从图像中识别植物种类、把新闻文章归类为体育/政治/科技等主题、在医学影像中区分良性与恶性肿瘤等。

关键在于：经过分类微调的模型只能预测训练时遇到过的类别。例如，它能判断一条消息是「垃圾短信」还是「非垃圾短信」（图 6.3），但无法就输入文本说出其他任何内容。

与图 6.3 的分类微调模型相比，指令微调模型通常能承担更广泛的任务。可以把分类微调模型看作高度专用化的模型；一般而言，开发专用模型比开发在各类任务上表现良好的通用模型更容易。

> **如何选择方案** 指令微调提升模型理解和响应具体用户指令的能力，最适合需要根据复杂用户指令处理多种任务的模型，可提高灵活性与交互质量。分类微调则适合需要把数据精确归入预定义类别的项目，例如情感分析或垃圾邮件检测。指令微调更通用，但需要更大数据集与更多计算资源；分类微调所需数据与算力较少，但用途局限于训练时所教的那些类别。

![图 6.3](/figures/ch06/figure-6-3.png)

> **图 6.3** 使用 LLM 做文本分类的场景：为垃圾短信分类微调的模型在输入旁无需额外指令；与指令微调模型不同，它只能回答「垃圾短信」或「非垃圾短信」。

## 6.2 准备数据集

我们将修改并分类微调此前实现、预训练过的 GPT 模型。首先从下载与准备数据集开始（图 6.4）。为了让分类微调的例子直观而实用，使用一个由垃圾短信与非垃圾短信组成的短信数据集。

> **注** 短信通常通过手机发送而非电子邮件；但相同步骤也适用于邮件分类，有兴趣的读者可在附录 B 中找到邮件垃圾分类数据集的链接。

![图 6.4](/figures/ch06/figure-6-4.png)

> **图 6.4** 对 LLM 进行分类微调的三阶段流程：阶段 1 准备数据集；阶段 2 配置模型；阶段 3 微调与评估模型。

清单 6.1 下载并解压数据集：

```python
import urllib.request
import zipfile
import os
from pathlib import Path

url = "https://archive.ics.uci.edu/static/public/228/sms+spam+collection.zip"
zip_path = "sms_spam_collection.zip"
extracted_path = "sms_spam_collection"
data_file_path = Path(extracted_path) / "SMSSpamCollection.tsv"

def download_and_unzip_spam_data(url, zip_path, extracted_path, data_file_path):
    if data_file_path.exists():
        print(f"{data_file_path} already exists. Skipping download and extraction.")
        return
    with urllib.request.urlopen(url) as response:
        with open(zip_path, "wb") as out_file:
            out_file.write(response.read())  # 下载文件
    with zipfile.ZipFile(zip_path, "r") as zip_ref:
        zip_ref.extractall(extracted_path)  # 解压文件
    original_file_path = Path(extracted_path) / "SMSSpamCollection"
    os.rename(original_file_path, data_file_path)  # 添加 .tsv 扩展名
    print(f"File downloaded and saved as {data_file_path}")

download_and_unzip_spam_data(url, zip_path, extracted_path, data_file_path)
```

执行后，数据集以制表符分隔文本文件 `SMSSpamCollection.tsv` 保存在 `sms_spam_collection` 文件夹中。加载为 pandas DataFrame：

```python
import pandas as pd
df = pd.read_csv(data_file_path, sep="\t", header=None, names=["Label", "Text"])
df  # 在 Jupyter notebook 中渲染 DataFrame；也可使用 print(df)
```

图 6.5 展示了数据集预览。检查类别标签分布：

```python
print(df["Label"].value_counts())
```

![图 6.5](/figures/ch06/figure-6-5.png)

> **图 6.5** pandas DataFrame 中的 SMSSpamCollection 数据集预览，显示类别标签（"ham" 或 "spam"）与对应短信文本；共 5,572 行。

执行后发现 "ham"（即非垃圾短信）远多于 "spam"：

```text
Label
ham     4825
spam     747
Name: count, dtype: int64
```

为简单起见，也因为偏好较小数据集（可加快 LLM 微调），我们采用**欠采样**，让每个类别各保留 747 条。

> **注** 处理类别不平衡还有其他方法，但超出本书范围；有兴趣的读者可在附录 B 中找到更多资料。

清单 6.2 欠采样构建平衡数据集：

```python
def create_balanced_dataset(df):
    num_spam = df[df["Label"] == "spam"].shape[0]       # 统计 "spam" 数量
    ham_subset = df[df["Label"] == "ham"].sample(
        num_spam, random_state=123                      # 随机抽样等量 "ham"
    )
    balanced_df = pd.concat([ham_subset, df[df["Label"] == "spam"]])
    return balanced_df

balanced_df = create_balanced_dataset(df)
print(balanced_df["Label"].value_counts())
```

输出显示垃圾与非垃圾短信数量相等：

```text
Label
ham     747
spam    747
Name: count, dtype: int64
```

接着把字符串标签 `"ham"` 与 `"spam"` 分别转换为整数类别标签 0 与 1：

```python
balanced_df["Label"] = balanced_df["Label"].map({"ham": 0, "spam": 1})
```

这与把文本转换成 token ID 类似，只不过这里处理的不是 50,000 多词的 GPT 词表，而只是两个 token ID：0 与 1。

接下来定义 `random_split` 函数，把数据集按 70% 训练、10% 验证、20% 测试划分（这些比例在机器学习中常用于训练、调整与评估模型）：

```python
def random_split(df, train_frac, validation_frac):
    df = df.sample(frac=1, random_state=123).reset_index(drop=True)  # 打乱整个 DataFrame
    train_end = int(len(df) * train_frac)
    validation_end = train_end + int(len(df) * validation_frac)
    train_df = df[:train_end]
    validation_df = df[train_end:validation_end]
    test_df = df[validation_end:]  # 剩余部分即为测试集（隐含 0.2）
    return train_df, validation_df, test_df

train_df, validation_df, test_df = random_split(balanced_df, 0.7, 0.1)
```

清单 6.3 拆分数据集。保存为 CSV 文件以便日后复用：

```python
train_df.to_csv("train.csv", index=None)
validation_df.to_csv("validation.csv", index=None)
test_df.to_csv("test.csv", index=None)
```

至此已下载、平衡并划分数据集。接下来配置用于训练模型的 PyTorch 数据加载器。

## 6.3 创建数据加载器

我们将开发概念上类似于处理文本数据时所用的 PyTorch 数据加载器。此前用滑动窗口生成等长文本块，再分批以提高训练效率，每块都是一个独立训练样本。但现在垃圾短信数据集中的文本长度不一。要把这些消息像文本块那样组批，主要有两种选择：

- 把所有消息截断到数据集或批次中最短消息的长度；
- 把所有消息填充（pad）到数据集或批次中最长消息的长度。

第一种计算更省，但如果短消息远小于平均或最长消息，可能造成显著信息损失、降低模型性能；因此选择第二种，保留所有消息完整内容。

为实现填充，我们给所有较短消息添加填充 token。这里用 `"<|endoftext|>"` 作为填充 token，但不必直接把字符串追加到每条文本后——更简便的做法是把 `"<|endoftext|>"` 对应的 token ID 添加到编码后的消息序列中（图 6.6）。50256 就是填充 token `"<|endoftext|>"` 的 ID，可用 tiktoken 的 GPT-2 分词器验证：

```python
import tiktoken
tokenizer = tiktoken.get_encoding("gpt2")
print(tokenizer.encode("<|endoftext|>", allowed_special={"<|endoftext|>"}))
```

确实返回 `[50256]`。

![图 6.6](/figures/ch06/figure-6-6.png)

> **图 6.6** 输入文本准备过程：先把每条输入文本转为 token ID 序列，再统一用填充 token（此处为 token ID 50256）把较短序列补齐到最长序列长度。

在实例化数据加载器前，先实现 PyTorch `Dataset`  specifying 数据如何加载与处理。定义 `SpamDataset` 类实现图 6.6 的概念：找出训练数据集中最长序列、编码文本消息，并用填充 token 把所有其他序列补齐到最长序列长度。

```python
import torch
from torch.utils.data import Dataset

class SpamDataset(Dataset):
    def __init__(self, csv_file, tokenizer, max_length=None, pad_token_id=50256):
        self.data = pd.read_csv(csv_file)
        self.encoded_texts = [
            tokenizer.encode(text) for text in self.data["Text"]
        ]  # 预分词
        if max_length is None:
            self.max_length = self._longest_encoded_length()
        else:
            self.max_length = max_length
            self.encoded_texts = [
                encoded_text[:self.max_length]  # 超过 max_length 则截断
                for encoded_text in self.encoded_texts
            ]
        self.encoded_texts = [
            encoded_text + [pad_token_id] * (self.max_length - len(encoded_text))
            for encoded_text in self.encoded_texts  # 补齐到最长序列
        ]

    def __getitem__(self, index):
        encoded = self.encoded_texts[index]
        label = self.data.iloc[index]["Label"]
        return (
            torch.tensor(encoded, dtype=torch.long),
            torch.tensor(label, dtype=torch.long)
        )

    def __len__(self):
        return len(self.data)

    def _longest_encoded_length(self):
        max_length = 0
        for encoded_text in self.encoded_texts:
            encoded_length = len(encoded_text)
            if encoded_length > max_length:
                max_length = encoded_length
        return max_length
```

`SpamDataset` 从前面创建的 CSV 文件加载数据，用 tiktoken 的 GPT-2 分词器分词，并按最长序列或预设最大长度把序列填充/截断到统一长度，确保每个输入张量尺寸相同：

```python
train_dataset = SpamDataset(
    csv_file="train.csv", max_length=None, tokenizer=tokenizer
)
print(train_dataset.max_length)
val_dataset = SpamDataset(
    csv_file="validation.csv", max_length=train_dataset.max_length, tokenizer=tokenizer
)
test_dataset = SpamDataset(
    csv_file="test.csv", max_length=train_dataset.max_length, tokenizer=tokenizer
)
```

最长序列长度存于数据集的 `max_length` 属性；代码输出 120，说明最长消息不超过 120 个 token，这是短信的常见长度。模型支持最长 1,024 token；若数据集含更长文本，可在创建训练数据集时传入 `max_length=1024`，确保不超过模型上下文长度。

接着把验证集与测试集填充到与最长训练序列相同的长度。重要的是，验证/测试集中超过最长训练样本的序列会被 `encoded_text[:self.max_length]` 截断；这是可选操作，只要这些集合中没有超过 1,024 token 的序列，也可以对验证/测试集设 `max_length=None`。

以这些数据集为输入，可类似处理文本数据时实例化数据加载器；不过此时目标是类别标签，而非文本中的下一个 token。例如批大小为 8 时，每批含 8 条长度 120 的训练样本及各自类别标签（图 6.7）。

![图 6.7](/figures/ch06/figure-6-7.png)

> **图 6.7** 单个训练批次：8 条以 token ID 表示的短信，每条 120 个 token ID；类别标签数组存储对应的 8 个标签，0 表示「非垃圾短信」、1 表示「垃圾短信」。

> **练习 6.1 增大上下文长度** 把输入填充到模型支持的最大 token 数，观察它对预测性能的影响。

清单 6.5 创建 PyTorch 数据加载器（批大小 8，`num_workers=0` 以兼容大多数计算机）：

```python
from torch.utils.data import DataLoader
num_workers = 0
batch_size = 8
torch.manual_seed(123)
train_loader = DataLoader(
    dataset=train_dataset, batch_size=batch_size,
    shuffle=True, num_workers=num_workers, drop_last=True
)
val_loader = DataLoader(
    dataset=val_dataset, batch_size=batch_size,
    num_workers=num_workers, drop_last=False
)
test_loader = DataLoader(
    dataset=test_dataset, batch_size=batch_size,
    num_workers=num_workers, drop_last=False
)
```

为确认数据加载器返回预期大小的批次，遍历训练加载器并打印最后一批的张量维度：

```python
for input_batch, target_batch in train_loader:
    pass
print("Input batch dimensions:", input_batch.shape)
print("Label batch dimensions:", target_batch.shape)
```

输出：

```text
Input batch dimensions: torch.Size([8, 120])
Label batch dimensions torch.Size([8])
```

如预期，输入批次含 8 条训练样本、每条 120 个 token；标签张量存储对应的 8 个类别标签。最后打印各数据集批次数：

```python
print(f"{len(train_loader)} training batches")
print(f"{len(val_loader)} validation batches")
print(f"{len(test_loader)} test batches")
```

结果：

```text
130 training batches
19 validation batches
38 test batches
```

数据已备好，接下来为微调配置模型。

## 6.4 用预训练权重初始化模型

要让预训练模型准备接受垃圾短信分类微调，先初始化预训练模型（图 6.8），使用与无标注数据预训练时相同的配置。

![图 6.8](/figures/ch06/figure-6-8.png)

> **图 6.8** 对 LLM 进行分类微调的三阶段流程：阶段 1 数据准备已完成，现在需要初始化 LLM，随后将其微调为垃圾短信分类器。

```python
CHOOSE_MODEL = "gpt2-small (124M)"
INPUT_PROMPT = "Every effort moves"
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
BASE_CONFIG.update(model_configs[CHOOSE_MODEL])
```

清单 6.6 加载预训练 GPT 模型。接着从 `gpt_download.py` 导入 `download_and_load_gpt2`，复用第 5 章预训练中的 `GPTModel` 类与 `load_weights_into_gpt` 函数，把下载的权重加载进 GPT 模型：

```python
from gpt_download import download_and_load_gpt2
from chapter05 import GPTModel, load_weights_into_gpt
model_size = CHOOSE_MODEL.split(" ")[-1].lstrip("(").rstrip(")")
settings, params = download_and_load_gpt2(
    model_size=model_size, models_dir="gpt2"
)
model = GPTModel(BASE_CONFIG)
load_weights_into_gpt(model, params)
model.eval()
```

把权重加载进 `GPTModel` 后，复用第 4、5 章的文本生成工具函数，确认模型能生成连贯文本：

```python
from chapter04 import generate_text_simple
from chapter05 import text_to_token_ids, token_ids_to_text
text_1 = "Every effort moves you"
token_ids = generate_text_simple(
    model=model,
    idx=text_to_token_ids(text_1, tokenizer),
    max_new_tokens=15,
    context_size=BASE_CONFIG["context_length"]
)
print(token_ids_to_text(token_ids, tokenizer))
```

输出：

```text
Every effort moves you forward. The first step is to understand the importance of your work
```

模型生成连贯文本，表明权重加载正确。

在开始把它微调为垃圾短信分类器之前，先看看仅靠提示词它能否分类：

```python
text_2 = (
    "Is the following text 'spam'? Answer with 'yes' or 'no':"
    " 'You are a winner you have been specially"
    " selected to receive $1000 cash or a $2000 award.'"
)
token_ids = generate_text_simple(
    model=model,
    idx=text_to_token_ids(text_2, tokenizer),
    max_new_tokens=23,
    context_size=BASE_CONFIG["context_length"]
)
print(token_ids_to_text(token_ids, tokenizer))
```

模型输出：

```text
Is the following text 'spam'? Answer with 'yes' or 'no': 'You are a winner you have been specially selected to receive $1000 cash or a $2000 award.' The following text 'spam'? Answer with 'yes' or 'no': 'You are a winner
```

显然模型难以遵循指令。这符合预期：它只经过了预训练，尚未做指令微调。因此，接下来为分类微调做准备。

## 6.5 添加分类头

必须改造预训练 LLM 才能进行分类微调：把原来把隐藏表示映射到 50,257 词表的输出层，替换成一个映射到两个类别（0「非垃圾短信」、1「垃圾短信」）的更小输出层，如图 6.9 所示。模型其余部分不变。

![图 6.9](/figures/ch06/figure-6-9.png)

> **图 6.9** 通过修改架构把 GPT 模型改造成垃圾短信分类器：原线性输出层把 768 个隐藏单元映射到 50,257 个 token；为检测垃圾短信，替换为把同样 768 个隐藏单元映射到仅 2 个类别（「垃圾短信」与「非垃圾短信」）的新输出层。

> **输出层节点数** 由于是二分类任务，技术上可以用单个输出节点，但这需要修改损失函数（详见 https://mng.bz/NRZ2）。这里采用更通用的做法：输出节点数等于类别数。例如三分类问题（把新闻分为「科技」「体育」「政治」）就用三个输出节点，以此类推。

修改前先用 `print(model)` 查看模型架构：

```text
GPTModel(
  (tok_emb): Embedding(50257, 768)
  (pos_emb): Embedding(1024, 768)
  (drop_emb): Dropout(p=0.0, inplace=False)
  (trf_blocks): Sequential(
    ...
    (11): TransformerBlock(
      (att): MultiHeadAttention(
        (W_query): Linear(in_features=768, out_features=768, bias=True)
        ...
      )
      (ff): FeedForward(
        (layers): Sequential(
          (0): Linear(in_features=768, out_features=3072, bias=True)
          (1): GELU()
          (2): Linear(in_features=3072, out_features=768, bias=True)
        )
      )
      (norm1): LayerNorm()
      (norm2): LayerNorm()
      (drop_resid): Dropout(p=0.0, inplace=False)
    )
  )
  (final_norm): LayerNorm()
  (out_head): Linear(in_features=768, out_features=50257, bias=False)
)
```

输出清晰呈现了第 4 章搭起的架构：嵌入层、12 个相同 Transformer 块（为简洁只显示最后一块）、最终 LayerNorm 与输出层 `out_head`。

> **微调选定层还是全部层** 由于从预训练模型出发，不必微调所有层。在基于神经网络的语言模型中，较低层通常捕捉适用于广泛任务与数据集的基础语言结构与语义；因此只微调最靠近输出的最后几层往往就足以让模型适配新任务，而且计算更高效。关于微调哪些层的更多信息与实验，见附录 B。

清单 6.7 添加分类层。先冻结模型，使所有层不可训练：

```python
for param in model.parameters():
    param.requires_grad = False

torch.manual_seed(123)
num_classes = 2
model.out_head = torch.nn.Linear(
    in_features=BASE_CONFIG["emb_dim"],
    out_features=num_classes
)
```

然后替换原来映射到 50,257 维（词表大小）的输出层 `model.out_head`。为保持通用性，使用 `BASE_CONFIG["emb_dim"]`（在 "gpt2-small (124M)" 中为 768），这样同一代码也能用于更大的 GPT-2 变体。

新的 `model.out_head` 默认 `requires_grad=True`，即它是模型中唯一会在训练中更新的层。理论上只训练新加的输出层就够；但实验发现，额外微调若干层能明显提升预测性能（详见附录 B）。我们也把最后一个 Transformer 块以及连接它与输出层的最终 `LayerNorm` 设为可训练：

```python
for param in model.trf_blocks[-1].parameters():
    param.requires_grad = True
for param in model.final_norm.parameters():
    param.requires_grad = True
```

![图 6.10](/figures/ch06/figure-6-10.png)

> **图 6.10** GPT 模型含 12 个重复的 Transformer 块。除输出层外，我们还把最终 LayerNorm 与最后一个 Transformer 块设为可训练，其余 11 个块与嵌入层保持不可训练。

> **练习 6.2 微调整个模型** 不只微调最后一个 Transformer 块，而是微调整个模型，评估对预测性能的影响。

尽管新增了输出层并标记了各层可训练与否，模型用法仍与之前类似。例如送入一条示例文本：

```python
inputs = tokenizer.encode("Do you have time")
inputs = torch.tensor(inputs).unsqueeze(0)
print("Inputs:", inputs)
print("Inputs dimensions:", inputs.shape)
```

输出表明输入被编码为含 4 个 token 的张量：

```text
Inputs: tensor([[5211,  345,  423,  640]])
Inputs dimensions: torch.Size([1, 4])
```

像往常一样把编码后的 token ID 传给模型：

```python
with torch.no_grad():
    outputs = model(inputs)
print("Outputs:\n", outputs)
print("Outputs dimensions:", outputs.shape)
print("Last output token:", outputs[:, -1, :])
```

输出张量如下：

```text
Outputs:
tensor([[[-1.5854,  0.9904],
         [-3.7235,  7.4548],
         [-2.2661,  6.6049],
         [-3.5983,  3.9902]]])
Outputs dimensions: torch.Size([1, 4, 2])
Last output token: tensor([[-3.5983,  3.9902]])
```

相似的输入此前会产生 `[1, 4, 50257]` 的输出张量（50257 为词表大小）；输出行数对应输入 token 数（此处 4），但每个输出的嵌入维度（列数）现在是 2 而非 50,257。

![图 6.11](/figures/ch06/figure-6-11.png)

> **图 6.11** 含 4 个 token 的输入与输出：由于替换了输出层，输出张量只有两列；为把模型微调为垃圾短信分类器，我们只关心对应最后一个 token 的最后一行。

回想我们的目标是微调模型返回一个类别标签，表明输入是否为「垃圾短信」。不需要微调全部 4 行输出，只需关注**最后一个输出 token**（最后一行，图 6.11）。为什么？前面已探讨注意力机制（建立每个输入 token 与其他所有输入 token 的关系）以及 GPT 类模型常用的因果注意力掩码（第 3 章）：该掩码把 token 的关注范围限制在当前位置及其之前，确保每个 token 只受自身与前面 token 影响。

![图 6.12](/figures/ch06/figure-6-12.png)

> **图 6.12** 因果注意力机制：输入 token 间的注意力分数以矩阵形式呈现，空格表示被因果注意力掩码遮蔽的位置，阻止 token 关注未来 token；单元格数值为注意力分数，最后一个 token（time）是唯一计算了与所有先前 token 注意力分数的 token。

在图 6.12 的因果注意力设置下，序列中的最后一个 token 累积了最多信息，因为它是唯一能访问所有先前 token 数据的 token。因此在垃圾短信分类任务中，微调时聚焦这个最后 token。

现在可以把最后 token 转换为类别标签预测，并计算模型初始预测准确率，随后进行针对垃圾短信分类的微调。

## 6.6 计算分类损失与准确率

微调前只剩一小项任务：实现微调期间使用的模型评估函数（图 6.13）。

![图 6.13](/figures/ch06/figure-6-13.png)

> **图 6.13** 对 LLM 进行分类微调的三阶段流程：前六步已完成，现在进行阶段 2 的最后一步——实现评估函数，以在微调前、中、后衡量模型的垃圾短信分类性能。

先简要讨论如何把模型输出转换为类别标签预测。此前我们用 softmax 把 50,257 维输出转为概率，再用 `argmax` 返回最大概率位置，得到下一个 token ID；这里采用同样方法判断模型输出「垃圾短信」还是「非垃圾短信」（图 6.14），唯一区别是输出维度从 50,257 变成 2。

![图 6.14](/figures/ch06/figure-6-14.png)

> **图 6.14** 最后 token 对应的模型输出被转换为每条输入文本的概率分数，通过查找最大概率的索引位置得到类别标签。由于模型尚未训练，此处预测是错误的。

> **练习 6.3 微调第一个 vs. 最后一个 token** 尝试微调第一个输出 token，观察与微调最后一个输出 token 相比预测性能的变化。

以具体例子看最后 token 的输出：

```python
print("Last output token:", outputs[:, -1, :])
probas = torch.softmax(outputs[:, -1, :], dim=-1)
label = torch.argmax(probas)
print("Class label:", label.item())
```

最后 token 对应的张量值为：

```text
Last output token: tensor([[-3.5983,  3.9902]])
```

由此得到类别标签：代码返回 1，即模型预测输入文本是「垃圾短信」。这里用 softmax 是可选的，因为最大输出直接对应最高概率；因此可简化为：

```python
logits = outputs[:, -1, :]
label = torch.argmax(logits)
print("Class label:", label.item())
```

把这一思路推广到整个数据集，即可定义 `calc_accuracy_loader` 计算分类准确率（正确预测占比）：

```python
def calc_accuracy_loader(data_loader, model, device, num_batches=None):
    model.eval()
    correct_predictions, num_examples = 0, 0
    if num_batches is None:
        num_batches = len(data_loader)
    else:
        num_batches = min(num_batches, len(data_loader))
    for i, (input_batch, target_batch) in enumerate(data_loader):
        if i < num_batches:
            input_batch = input_batch.to(device)
            target_batch = target_batch.to(device)
            with torch.no_grad():
                logits = model(input_batch)[:, -1, :]  # 最后输出 token 的 logits
                predicted_labels = torch.argmax(logits, dim=-1)
            num_examples += predicted_labels.shape[0]
            correct_predictions += (
                (predicted_labels == target_batch).sum().item()
            )
        else:
            break
    return correct_predictions / num_examples
```

清单 6.8 计算分类准确率。为效率起见，用 10 个批次估计各数据集分类准确率：

```python
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
model.to(device)
torch.manual_seed(123)
train_accuracy = calc_accuracy_loader(train_loader, model, device, num_batches=10)
val_accuracy = calc_accuracy_loader(val_loader, model, device, num_batches=10)
test_accuracy = calc_accuracy_loader(test_loader, model, device, num_batches=10)
print(f"Training accuracy: {train_accuracy*100:.2f}%")
print(f"Validation accuracy: {val_accuracy*100:.2f}%")
print(f"Test accuracy: {test_accuracy*100:.2f}%")
```

通过 `device` 设置，若有支持 Nvidia CUDA 的 GPU 模型自动在 GPU 上运行，否则在 CPU 上。输出：

```text
Training accuracy: 46.25%
Validation accuracy: 45.00%
Test accuracy: 48.75%
```

准确率接近随机猜测（本例为 50%）。要提高准确率，需要微调模型。

但在开始微调前，必须定义在训练中优化的损失函数。目标是最大化垃圾短信分类准确率，即让上面的代码输出正确类别标签：0 表示非垃圾，1 表示垃圾。由于分类准确率不可微，我们用交叉熵损失作为代理来最大化准确率。相应地，`calc_loss_batch` 与第 5 章基本一致，只需一处改动：只优化最后一个 token `model(input_batch)[:, -1, :]`，而非所有 token `model(input_batch)`：

```python
def calc_loss_batch(input_batch, target_batch, model, device):
    input_batch = input_batch.to(device)
    target_batch = target_batch.to(device)
    logits = model(input_batch)[:, -1, :]  # 只取最后输出 token 的 logits
    loss = torch.nn.functional.cross_entropy(logits, target_batch)
    return loss
```

清单 6.9 计算分类损失。用 `calc_loss_batch` 计算单个批次损失；再定义 `calc_loss_loader` 计算加载器中所有批次的损失（确保批次数不超过加载器中的批次数）：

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

与计算初始准确率类似，计算各数据集初始损失（尚未训练，禁用梯度跟踪以提高效率）：

```python
with torch.no_grad():
    train_loss = calc_loss_loader(train_loader, model, device, num_batches=5)
    val_loss = calc_loss_loader(val_loader, model, device, num_batches=5)
    test_loss = calc_loss_loader(test_loader, model, device, num_batches=5)
print(f"Training loss: {train_loss:.3f}")
print(f"Validation loss: {val_loss:.3f}")
print(f"Test loss: {test_loss:.3f}")
```

初始损失值为：

```text
Training loss: 2.453
Validation loss: 2.583
Test loss: 2.322
```

接下来实现训练函数以微调模型，即调整模型以最小化训练集损失，从而提高分类准确率。

## 6.7 在监督数据上微调模型

定义并使用训练函数微调预训练 LLM，提升垃圾短信分类准确率。图 6.15 所示训练循环与预训练时总体相同，唯一区别是计算分类准确率而非生成样本文本来评估模型。

![图 6.15](/figures/ch06/figure-6-15.png)

> **图 6.15** PyTorch 中训练深度神经网络的典型循环：在若干 epoch 中遍历训练集批次，每轮计算损失以确定损失梯度，用其更新模型权重以最小化训练集损失。

清单 6.10 微调模型做垃圾短信分类。实现该训练函数的代码与预训练用的 `train_model_simple` 高度相似，仅两处不同：跟踪已见训练**样本数** `examples_seen`（而非 token 数），以及每个 epoch 后计算**准确率**（而非打印样本文本）。

```python
def train_classifier_simple(
        model, train_loader, val_loader, optimizer, device,
        num_epochs, eval_freq, eval_iter):
    train_losses, val_losses, train_accs, val_accs = [], [], [], []
    examples_seen, global_step = 0, -1

    for epoch in range(num_epochs):
        model.train()  # 设为训练模式
        for input_batch, target_batch in train_loader:
            optimizer.zero_grad()  # 重置上一批次梯度
            loss = calc_loss_batch(input_batch, target_batch, model, device)
            loss.backward()        # 计算损失梯度
            optimizer.step()       # 用梯度更新模型权重
            examples_seen += input_batch.shape[0]  # 新：跟踪样本数而非 token 数
            global_step += 1

            if global_step % eval_freq == 0:  # 可选评估步骤
                train_loss, val_loss = evaluate_model(
                    model, train_loader, val_loader, device, eval_iter
                )
                train_losses.append(train_loss)
                val_losses.append(val_loss)
                print(f"Ep {epoch+1} (Step {global_step:06d}): "
                      f"Train loss {train_loss:.3f}, Val loss {val_loss:.3f}")

        train_accuracy = calc_accuracy_loader(
            train_loader, model, device, num_batches=eval_iter
        )
        val_accuracy = calc_accuracy_loader(
            val_loader, model, device, num_batches=eval_iter
        )
        print(f"Training accuracy: {train_accuracy*100:.2f}% | ", end="")
        print(f"Validation accuracy: {val_accuracy*100:.2f}%")
        train_accs.append(train_accuracy)
        val_accs.append(val_accuracy)
    return train_losses, val_losses, train_accs, val_accs, examples_seen
```

`evaluate_model` 与预训练时完全一致：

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

接着初始化优化器、设置训练 epoch 数，并用 `train_classifier_simple` 启动训练。在 M3 MacBook Air 上约需 6 分钟，在 V100 或 A100 GPU 上不到半分钟：

```python
import time
start_time = time.time()
torch.manual_seed(123)
optimizer = torch.optim.AdamW(model.parameters(), lr=5e-5, weight_decay=0.1)
num_epochs = 5
train_losses, val_losses, train_accs, val_accs, examples_seen = \
    train_classifier_simple(
        model, train_loader, val_loader, optimizer, device,
        num_epochs=num_epochs, eval_freq=50, eval_iter=5
    )
end_time = time.time()
execution_time_minutes = (end_time - start_time) / 60
print(f"Training completed in {execution_time_minutes:.2f} minutes.")
```

训练期间输出如下（省略中间步骤）：

```text
Ep 1 (Step 000000): Train loss 2.153, Val loss 2.392
Ep 1 (Step 000050): Train loss 0.617, Val loss 0.637
Ep 1 (Step 000100): Train loss 0.523, Val loss 0.557
Training accuracy: 70.00% | Validation accuracy: 72.50%
Ep 2 (Step 000150): Train loss 0.561, Val loss 0.489
Ep 2 (Step 000200): Train loss 0.419, Val loss 0.397
Ep 2 (Step 000250): Train loss 0.409, Val loss 0.353
Training accuracy: 82.50% | Validation accuracy: 85.00%
Ep 3 (Step 000300): Train loss 0.333, Val loss 0.320
Ep 3 (Step 000350): Train loss 0.340, Val loss 0.306
Training accuracy: 90.00% | Validation accuracy: 90.00%
Ep 4 (Step 000400): Train loss 0.136, Val loss 0.200
Ep 4 (Step 000450): Train loss 0.153, Val loss 0.132
Ep 4 (Step 000500): Train loss 0.222, Val loss 0.137
Training accuracy: 100.00% | Validation accuracy: 97.50%
Ep 5 (Step 000550): Train loss 0.207, Val loss 0.143
Ep 5 (Step 000600): Train loss 0.083, Val loss 0.074
Training accuracy: 100.00% | Validation accuracy: 97.50%
Training completed in 5.65 minutes.
```

用 Matplotlib 绘制训练与验证损失曲线（清单 6.11）：

```python
import matplotlib.pyplot as plt

def plot_values(epochs_seen, examples_seen, train_values, val_values,
                label="loss"):
    fig, ax1 = plt.subplots(figsize=(5, 3))
    ax1.plot(epochs_seen, train_values, label=f"Training {label}")
    ax1.plot(epochs_seen, val_values, linestyle="-.",
             label=f"Validation {label}")
    ax1.set_xlabel("Epochs")
    ax1.set_ylabel(label.capitalize())
    ax1.legend()
    ax2 = ax1.twiny()  # 为已见样本数创建第二条 x 轴
    ax2.plot(examples_seen, train_values, alpha=0)  # 用于对齐刻度的不可见图
    ax2.set_xlabel("Examples seen")
    fig.tight_layout()
    plt.savefig(f"{label}-plot.pdf")
    plt.show()

epochs_tensor = torch.linspace(0, num_epochs, len(train_losses))
examples_seen_tensor = torch.linspace(0, examples_seen, len(train_losses))
plot_values(epochs_tensor, examples_seen_tensor, train_losses, val_losses)
```

![图 6.16](/figures/ch06/figure-6-16.png)

> **图 6.16** 模型在 5 个训练 epoch 中的训练与验证损失：实线为训练损失，虚线为验证损失，两者在第 1 个 epoch 急剧下降，到第 5 个 epoch 逐渐趋稳，表明学习良好且对未见验证数据泛化不错。

从图 6.16 的陡降趋势可见模型从训练数据中学得很好，几乎没有过拟合迹象：训练与验证损失间没有明显差距。

用同一个 `plot_values` 函数绘制分类准确率：

```python
epochs_tensor = torch.linspace(0, num_epochs, len(train_accs))
examples_seen_tensor = torch.linspace(0, examples_seen, len(train_accs))
plot_values(epochs_tensor, examples_seen_tensor, train_accs, val_accs,
            label="accuracy")
```

![图 6.17](/figures/ch06/figure-6-17.png)

> **图 6.17** 训练准确率（实线）与验证准确率（虚线）在早期 epoch 均大幅提升，随后趋于平稳，接近 1.0 的完美准确率；两条线在整个过程中十分接近，说明模型对训练数据没有明显过拟合。

注意训练时设了 `eval_iter=5`，因此训练与验证性能的估计仅基于 5 个批次以提高效率。现在不指定 `eval_iter`，在整个数据集上计算训练、验证、测试集性能：

```python
train_accuracy = calc_accuracy_loader(train_loader, model, device)
val_accuracy = calc_accuracy_loader(val_loader, model, device)
test_accuracy = calc_accuracy_loader(test_loader, model, device)
print(f"Training accuracy: {train_accuracy*100:.2f}%")
print(f"Validation accuracy: {val_accuracy*100:.2f}%")
print(f"Test accuracy: {test_accuracy*100:.2f}%")
```

结果：

```text
Training accuracy: 97.21%
Validation accuracy: 97.32%
Test accuracy: 95.67%
```

训练集与测试集表现几乎一致，细微差距说明对训练数据的过拟合极小。通常验证集准确率会略高于测试集，因为模型开发常围绕验证集调超参，未必能同样泛化到测试集；这是常见现象，也可通过调整模型设置（如提高 `drop_rate` 或优化器中的 `weight_decay`）缩小差距。

> **如何选择 epoch 数** 前面把训练 epoch 数设为 5。具体数值取决于数据集与任务难度，没有普适标准，但 5 个 epoch 通常是不错的起点。若损失图（图 6.16）显示前几个 epoch 后即过拟合，应减少 epoch 数；反之若验证损失仍有下降趋势，则应增加。本例中 5 个 epoch 合理：没有早期过拟合迹象，且验证损失已接近 0。

## 6.8 把 LLM 用作垃圾短信分类器

微调和评估完成后，就可以用模型分类新短信了（图 6.18）。`classify_review` 函数沿用 `SpamDataset` 的预处理步骤：把文本转为 token ID，用模型预测整数类别标签（如 6.6 节），再返回对应类别名称。

![图 6.18](/figures/ch06/figure-6-18.png)

> **图 6.18** 对 LLM 进行分类微调的三阶段流程：第 10 步是阶段 3 的最后一步——用微调后的模型对新短信分类。

```python
def classify_review(
        text, model, tokenizer, device, max_length=None, pad_token_id=50256):
    model.eval()
    input_ids = tokenizer.encode(text)                       # 准备模型输入
    supported_context_length = model.pos_emb.weight.shape[1]
    input_ids = input_ids[:min(max_length, supported_context_length)]  # 过长则截断
    input_ids += [pad_token_id] * (max_length - len(input_ids))        # 补齐到最长长度
    input_tensor = torch.tensor(input_ids).unsqueeze(0).to(device)     # 添加批次维度
    with torch.no_grad():                                             # 推理不跟踪梯度
        logits = model(input_tensor)[:, -1, :]                        # 最后输出 token 的 logits
    predicted_label = torch.argmax(logits, dim=-1).item()
    return "spam" if predicted_label == 1 else "not spam"
```

用示例文本试试 `classify_review`：

```python
text_1 = (
    "You are a winner you have been specially"
    " selected to receive $1000 cash or a $2000 award."
)
print(classify_review(
    text_1, model, tokenizer, device, max_length=train_dataset.max_length
))
text_2 = (
    "Hey, just wanted to check if we're still on"
    " for dinner tonight? Let me know!"
)
print(classify_review(
    text_2, model, tokenizer, device, max_length=train_dataset.max_length
))
```

第一条模型正确预测为 `"spam"`；第二条也正确预测为 `"not spam"`。

最后，为便于日后复用而不必重新训练，用 `torch.save` 保存模型：

```python
torch.save(model.state_dict(), "review_classifier.pth")
```

加载方式：

```python
model_state_dict = torch.load("review_classifier.pth", map_location=device)
model.load_state_dict(model_state_dict)
```

## 小结

- 微调 LLM 有不同策略，包括分类微调与指令微调。
- 分类微调通过用一个小的分类层替换 LLM 的输出层实现。
- 在把短信分为「垃圾短信」与「非垃圾短信」的例子中，新分类层只有 2 个输出节点；此前输出节点数等于词表中唯一 token 数（即 50,257）。
- 与预训练时预测文本中的下一个 token 不同，分类微调训练模型输出正确类别标签，例如「垃圾短信」或「非垃圾短信」。
- 微调的模型输入仍是转换为 token ID 的文本，与预训练类似。
- 微调 LLM 前，先加载预训练模型作为基础模型。
- 评估分类模型即计算分类准确率（正确预测的比例或百分比）。
- 微调分类模型使用与 LLM 预训练相同的交叉熵损失函数。
