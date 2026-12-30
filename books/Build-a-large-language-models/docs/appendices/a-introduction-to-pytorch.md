# 附录 A PyTorch 入门

本附录旨在为你提供把深度学习付诸实践、从零实现大语言模型（LLM）所需的技能与知识。PyTorch 是一个流行的基于 Python 的深度学习库，将是本书的主要工具。我会带你搭建配备 PyTorch 与 GPU 支持的深度学习工作环境。

随后你将学习张量这一核心概念及其在 PyTorch 中的用法；我们还会深入 PyTorch 的自动微分引擎——它让我们方便高效地使用反向传播，而反向传播是神经网络训练的关键。

本附录面向初次接触 PyTorch 深度学习的读者。它从基础讲起，但并非对 PyTorch 库的详尽覆盖，而是聚焦实现 LLM 所需的 PyTorch 基础。如果你已熟悉深度学习，可跳过本附录直接从第 2 章开始。

## A.1 什么是 PyTorch？

PyTorch（https://pytorch.org/）是一个开源的、基于 Python 的深度学习库。根据跟踪与分析研究论文的平台 Papers With Code（https://paperswithcode.com/trends），自 2019 年以来 PyTorch 一直是研究领域使用最广泛的深度学习库，且遥遥领先；根据 2022 年 Kaggle 数据科学与机器学习调查（https://www.kaggle.com/c/kaggle-survey-2022），约 40% 的受访者使用 PyTorch，且比例逐年增长。

PyTorch 如此流行的一个原因是它用户友好的接口与效率。尽管易于上手，它并不牺牲灵活性，高级用户可调整模型底层细节以定制与优化。简言之，对许多实践者与研究者而言，PyTorch 在易用性与功能之间提供了恰到好处的平衡。

### A.1.1 PyTorch 的三个核心组件

PyTorch 是一个相当全面的库，可以从它的三大宽泛组件入手来理解（图 A.1）。

首先，PyTorch 是一个**张量库**，扩展了面向数组编程库 NumPy 的概念，并增加了 GPU 加速计算能力，从而在 CPU 与 GPU 之间无缝切换。其次，PyTorch 是一个**自动微分引擎**（autograd），能自动计算张量运算的梯度，简化反向传播与模型优化。最后，PyTorch 是一个**深度学习库**，提供模块化、灵活且高效的构件（包括预训练模型、损失函数与优化器），用于设计与训练各类深度学习模型，兼顾研究者与开发者。

![图 A.1](/figures/appa/figure-a-1.png)

> **图 A.1** PyTorch 的三大主要组件：作为计算基础构件的张量库、用于模型优化的自动微分，以及深度学习工具函数，使深度神经网络模型的实现与训练更容易。

### A.1.2 定义深度学习

新闻中 LLM 常被称为 AI 模型；但 LLM 同时也是一种深度神经网络，而 PyTorch 是深度学习库。听起来有点绕？在继续之前，先简要厘清这些术语之间的关系。

**人工智能**（AI）本质上是创建能够执行通常需要人类智能才能完成的任务的计算机系统，包括理解自然语言、识别模式、做出决策等。（尽管进展显著，AI 距离这种通用智能仍很遥远。）

**机器学习**是 AI 的一个子领域（图 A.2），专注于开发和改进学习算法。其核心思想是让计算机从数据中学习并做出预测或决策，而无需显式编程来完成该任务：开发能识别模式、从历史数据学习、并随更多数据与反馈持续改进性能的算法。

![图 A.2](/figures/appa/figure-a-2.png)

> **图 A.2** 深度学习是机器学习的子类别，聚焦实现深度神经网络；机器学习是 AI 的子类别，关注从数据中学习的算法；AI 则是机器能够执行通常需要人类智能的任务这一更广义概念。

机器学习在 AI 演进中至关重要，支撑着当今许多进步，包括 LLM；它也是在线零售与流媒体推荐系统、邮件垃圾过滤、虚拟助手语音识别乃至自动驾驶汽车背后的技术。机器学习的引入与发展显著增强了 AI 的能力，使其超越严格的基于规则的系统，能够适应新输入或变化的环境。

**深度学习**是机器学习的子类别，聚焦深度神经网络的训练与应用。这类网络最初受人类大脑工作方式（尤其是大量神经元之间的互联）启发。「深度」指人工神经元或节点的多层隐藏层，使其能建模数据中复杂的非线性关系。与传统机器学习擅长简单模式识别不同，深度学习尤其擅长处理图像、音频、文本等非结构化数据，因此特别适合 LLM。

机器学习与深度学习中典型的预测建模工作流（也称**监督学习**）总结于图 A.3：使用学习算法，在由样本及对应标签组成的训练数据集上训练模型。例如邮件垃圾分类器，训练集由邮件及人工标注的「垃圾」「非垃圾」标签组成；训练好的模型随后可用于新观测（新邮件）预测其未知标签。当然，在训练与推理之间还应加入模型评估，确保模型在投入真实应用前满足性能指标。

![图 A.3](/figures/appa/figure-a-3.png)

> **图 A.3** 预测建模的监督学习工作流：训练阶段在有标签示例上训练模型；训练完成后，可用模型预测新观测的标签。

如果训练 LLM 做文本分类，训练与使用流程与图 A.3 类似；若训练 LLM 生成文本（本书重点），图 A.3 依然适用：此时预训练阶段的标签可从文本自身导出（第 1 章介绍的下一词预测任务），推理时 LLM 给定输入提示生成全新文本（而非预测标签）。

### A.1.3 安装 PyTorch

PyTorch 可像其他 Python 库一样安装；但因为它同时支持 CPU 与 GPU 代码，安装过程需要额外说明。

**Python 版本** 许多科学计算库不会立即支持最新的 Python 版本，因此安装 PyTorch 时建议使用比最新版落后一到两个版本的 Python。例如若最新是 Python 3.13，推荐用 3.11 或 3.12。

PyTorch 有两个版本：仅支持 CPU 计算的精简版，以及同时支持 CPU 与 GPU 计算的完整版。如果机器有可用于深度学习的 CUDA 兼容 GPU（理想为 NVIDIA T4、RTX 2080 Ti 或更新型号），建议安装 GPU 版本。无论如何，在终端安装 PyTorch 的默认命令是：

```bash
pip install torch
```

若计算机支持 CUDA 兼容 GPU，且 Python 环境已安装必要依赖（如 pip），会自动安装支持 CUDA GPU 加速的 PyTorch 版本。

> **注** 截至本书写作时，PyTorch 还通过 ROCm 添加了对 AMD GPU 的实验性支持，更多说明见 https://pytorch.org。

要显式安装 CUDA 兼容版本，通常最好指定希望 PyTorch 兼容的 CUDA 版本。PyTorch 官网（https://pytorch.org）提供针对不同操作系统安装带 CUDA 支持版本的命令，图 A.4 展示的命令还会一并安装 `torchvision` 与 `torchaudio`（本书可选）。选择最新稳定版本，并选与显卡兼容的 CUDA 版本；若没有支持 CUDA 的 NVIDIA 显卡，选 CPU 版本。

![图 A.4](/figures/appa/figure-a-4.png)

> **图 A.4** 在 https://pytorch.org 访问 PyTorch 安装推荐，自定义并选择适合系统的安装命令。

本书示例使用 PyTorch 2.4.0，建议用以下命令安装确切版本以保证兼容：

```bash
pip install torch==2.4.0
```

不过如前所述，因操作系统不同，安装命令可能与此略有差异；建议访问 https://pytorch.org 用安装菜单（图 A.4）选择对应系统的命令，并把 `torch` 替换为 `torch==2.4.0`。检查版本：

```python
import torch
torch.__version__
```

打印 `'2.4.0'`。关于配置 Python 环境或安装本书其他库的更多建议，请见本书补充 GitHub 仓库 https://github.com/rasbt/LLMs-from-scratch。

安装后，可在 Python 中检查是否识别到内置 NVIDIA GPU：

```python
import torch
torch.cuda.is_available()
```

返回 `True` 即就绪；若返回 `False`，可能是计算机没有兼容 GPU，或 PyTorch 未识别到它。虽然本书前几章以教学为目的实现 LLM 时不强制要求 GPU，但 GPU 能显著加速深度学习相关计算。

> **PyTorch 与 Torch** Python 库之所以叫 PyTorch，主要是因为它源自 Torch 库并适配 Python（故名「PyTorch」）。「Torch」致敬该库起源于科学计算框架 Torch——最初用 Lua 编写、广泛支持机器学习算法。

若没有 GPU，可使用多家按小时计费提供 GPU 计算的云服务商。一个流行的类 Jupyter notebook 环境是 Google Colab（https://colab.research.google.com），写作时它提供限时 GPU 访问；通过 Runtime 菜单选择 GPU（图 A.5）。

![图 A.5](/figures/appa/figure-a-5.png)

> **图 A.5** 在 Google Colab 的 Runtime / Change Runtime Type 菜单中选择 GPU 设备（若 A100 不可用，选其他 GPU 亦可）。

> **Apple Silicon 上的 PyTorch** 如果使用的是配备 Apple Silicon 芯片（M1、M2、M3 或更新）的 Mac，可利用其加速 PyTorch 代码执行。先按常规安装 PyTorch，然后在 Python 中运行：
> ```python
> print(torch.backends.mps.is_available())
> ```
> 返回 `True` 表示 Mac 的 Apple Silicon 芯片可用于加速 PyTorch 代码。

> **练习 A.1** 在你的计算机上安装并配置 PyTorch。
> **练习 A.2** 运行 https://mng.bz/o05v 的补充代码，检查环境是否正确配置。

## A.2 理解张量

张量是一个数学概念，把向量与矩阵推广到可能的更高维度。换言之，张量是可由其阶数（rank，即维度数）刻画的数学对象：标量（只是一个数）是 0 阶张量，向量是 1 阶张量，矩阵是 2 阶张量（图 A.6）。

从计算角度看，张量是数据容器：容纳多维数据，每个维度代表不同特征。PyTorch 这类张量库能高效创建、操作并计算这些数组；在此意义上，张量库就是数组库。

PyTorch 张量类似 NumPy 数组，但增加了若干对深度学习很重要的特性：例如自动微分引擎简化梯度计算（A.4 节），以及支持 GPU 计算加速深度神经网络训练（A.8 节）。

![图 A.6](/figures/appa/figure-a-6.png)

> **图 A.6** 不同阶数的张量：0D 对应 0 阶（标量，单个数字），1D 对应 1 阶（含 3 个元素的三维向量仍是 1 阶张量），2D 对应 2 阶（3 行 4 列的矩阵）。

### A.2.1 标量、向量、矩阵与张量

如前所述，PyTorch 张量是类数组结构的数据容器：标量是零维张量，向量是一维张量，矩阵是二维张量。更高维张量没有专门术语，通常直接称三维张量为 3D 张量，以此类推。可用 `torch.tensor` 创建 `Tensor` 类对象：

```python
import torch
tensor0d = torch.tensor(1)                    # 从 Python 整数创建 0D 张量（标量）
tensor1d = torch.tensor([1, 2, 3])            # 从列表创建 1D 张量（向量）
tensor2d = torch.tensor([[1, 2], [3, 4]])     # 从嵌套列表创建 2D 张量（矩阵）
tensor3d = torch.tensor([[[1, 2], [3, 4]],
                         [[5, 6], [7, 8]]])   # 从嵌套列表创建 3D 张量
```

> **PyTorch 采用类似 NumPy 的 API** 张量运算上，PyTorch 沿用了 NumPy 数组 API 与语法的大部分约定。若不熟悉 NumPy，可通过我的文章《Scientific Computing in Python: Introduction to NumPy and Matplotlib》（https://sebastianraschka.com/blog/2020/numpy-intro.html）快速了解核心概念。

### A.2.2 张量数据类型

PyTorch 沿用 Python 默认的 64 位整数类型；可通过张量的 `.dtype` 属性访问数据类型：

```python
tensor1d = torch.tensor([1, 2, 3])
print(tensor1d.dtype)
```

打印 `torch.int64`。若从 Python 浮点数创建张量，PyTorch 默认创建 32 位精度张量：

```python
floatvec = torch.tensor([1.0, 2.0, 3.0])
print(floatvec.dtype)
```

输出 `torch.float32`。这主要是精度与计算效率之间的平衡：32 位浮点数对大多数深度学习任务精度足够，且比 64 位消耗更少内存与计算资源；GPU 架构也针对 32 位计算优化，使用该类型可显著加速模型训练与推理。

还可用张量的 `.to` 方法更改精度，例如把 64 位整数张量转成 32 位浮点张量：

```python
floatvec = tensor1d.to(torch.float32)
print(floatvec.dtype)
```

返回 `torch.float32`。更多可用张量数据类型见官方文档 https://pytorch.org/docs/stable/tensors.html。

### A.2.3 常用 PyTorch 张量运算

全书完整介绍所有张量运算超出本书范围；我们会在用到时逐一简要说明。前面已介绍 `torch.tensor()` 创建新张量：

```python
tensor2d = torch.tensor([[1, 2, 3], [4, 5, 6]])
print(tensor2d)
```

打印：

```text
tensor([[1, 2, 3],
        [4, 5, 6]])
```

此外 `.shape` 属性可访问张量形状：

```python
print(tensor2d.shape)
```

输出 `torch.Size([2, 3])`，表示 2 行 3 列。要把张量重塑为 3 × 2，可用 `.reshape` 方法：

```python
print(tensor2d.reshape(3, 2))
```

打印：

```text
tensor([[1, 2],
        [3, 4],
        [5, 6]])
```

不过 PyTorch 中更常见的重塑命令是 `.view()`：

```python
print(tensor2d.view(3, 2))
```

输出同上。与 `.reshape`、`.view` 类似，PyTorch 常为同一计算提供多种语法：它最初沿袭 Lua Torch 的语法约定，后来应大众要求增加了类似 NumPy 的语法。（`.view()` 与 `.reshape()` 的细微差别在于内存布局处理：`.view()` 要求原始数据连续，否则失败；`.reshape()` 总能工作，必要时复制数据以得到目标形状。）

接着可用 `.T` 转置张量（沿对角线翻转）：

```python
print(tensor2d.T)
```

输出：

```text
tensor([[1, 4],
        [2, 5],
        [3, 6]])
```

最后，PyTorch 中两个矩阵相乘的常用方法是 `.matmul`：

```python
print(tensor2d.matmul(tensor2d.T))
```

输出：

```text
tensor([[14, 32],
        [32, 77]])
```

也可用更紧凑的 `@` 运算符完成同样的事：

```python
print(tensor2d @ tensor2d.T)
```

打印相同结果。如前所述，后续会在需要时介绍更多运算；想浏览全部张量运算（本书用不到大多数），可查阅官方文档 https://pytorch.org/docs/stable/tensors.html。

## A.3 把模型看作计算图

现在来看 PyTorch 的自动微分引擎 autograd。PyTorch 的 autograd 系统提供在动态计算图中自动计算梯度的功能。

**计算图**是一种有向图，用于表达与可视化数学表达式。在深度学习语境中，计算图列出计算神经网络输出所需的运算序列——这是通过反向传播（神经网络的主要训练算法）计算所需梯度的前提。

用一个具体例子说明计算图概念。清单 A.2 实现了一个简单逻辑回归分类器（可视为单层神经网络）的前向传播（预测步骤）：返回 0 到 1 之间的分数，计算损失时与真实类别标签（0 或 1）比较。

```python
import torch.nn.functional as F
y = torch.tensor([1.0])    # 真实标签
x1 = torch.tensor([1.1])   # 输入特征
w1 = torch.tensor([2.2])   # 权重参数
b = torch.tensor([0.0])    # 偏置单元
z = x1 * w1 + b            # 净输入
a = torch.sigmoid(z)       # 激活与输出
loss = F.binary_cross_entropy(a, y)
```

这里 `import torch.nn.functional as F` 是 PyTorch 常见约定，避免代码行过长。这个例子的目的不是实现逻辑回归分类器，而是演示如何把一连串计算看作计算图（图 A.7）。事实上 PyTorch 会在后台构建这样的计算图，我们据此可计算损失函数对模型参数（此处为 `w1` 与 `b`）的梯度以训练模型。

![图 A.7](/figures/appa/figure-a-7.png)

> **图 A.7** 逻辑回归前向传播作为计算图：输入特征 $x_1$ 乘以模型权重 $w_1$、加上偏置后经激活函数 $\sigma$，把模型输出 $a$ 与给定标签 $y$ 比较得到损失。

## A.4 自动微分变得简单

在 PyTorch 中执行计算时，只要某个终端节点的 `requires_grad` 设为 `True`，默认就会在内部构建计算图。当我们需要计算梯度时这很有用：通过流行的反向传播算法训练神经网络需要梯度，它可视为微积分链式法则在神经网络上的实现（图 A.8）。

> **偏导数与梯度** 图 A.8 展示偏导数，衡量函数相对某一个变量的变化率；梯度是包含多元函数（多个输入变量）全部偏导数的向量。
>
> 若不熟悉或不记得偏导数、梯度或链式法则，不必担心：就本书而言，高层面上只需知道链式法则是在计算图中给定模型参数计算损失函数梯度的方法，它为更新每个参数以最小化损失提供信息——损失是梯度下降等方法衡量模型性能的代理指标，我们将在 A.7 节重新讨论其在 PyTorch 中的计算实现。

![图 A.8](/figures/appa/figure-a-8.png)

> **图 A.8** 计算图中计算损失梯度最常见的方式是从右到左应用链式法则，也称反向模式自动微分或反向传播：从输出层（或损失本身）出发，沿网络反向回到输入层，计算损失对每个参数（权重与偏置）的梯度，以指导训练时的参数更新。

这与前面提到的 PyTorch 第二组件——自动微分（autograd）引擎——有何关系？PyTorch 的 autograd 引擎通过追踪对张量执行的每个操作，在后台构建计算图。随后调用 `grad` 函数即可计算损失对模型参数 `w1` 的梯度（清单 A.3）：

```python
import torch.nn.functional as F
from torch.autograd import grad
y = torch.tensor([1.0])
x1 = torch.tensor([1.1])
w1 = torch.tensor([2.2], requires_grad=True)
b = torch.tensor([0.0], requires_grad=True)
z = x1 * w1 + b
a = torch.sigmoid(z)
loss = F.binary_cross_entropy(a, y)
grad_L_w1 = grad(loss, w1, retain_graph=True)
grad_L_b = grad(loss, b, retain_graph=True)
print(grad_L_w1)
print(grad_L_b)
loss.backward()
print(w1.grad)
print(b.grad)
```

损失对参数的梯度结果为：

```text
(tensor([-0.0898]),)
(tensor([-0.0817]),)
```

这里手工使用 `grad` 函数对实验、调试与概念演示有用；实践中 PyTorch 提供了更高级的自动化工具：对损失调用 `.backward`，PyTorch 会计算图中所有叶节点的梯度，并存于张量的 `.grad` 属性：

```text
(tensor([-0.0898]),)
(tensor([-0.0817]),)
```

默认情况下，PyTorch 计算完梯度后会销毁计算图以释放内存；由于稍后还要复用这张图，这里设置 `retain_graph=True` 使其保留在内存中。

我给了你不少信息，微积分概念可能让人应接不暇，但别担心：这些术语只是为了解释 PyTorch 的 autograd 组件，你只需记住——PyTorch 通过 `.backward` 方法替我们处理了微积分，我们无需手工计算任何导数或梯度。

## A.5 实现多层神经网络

接下来聚焦 PyTorch 作为深度神经网络实现库的用法。以经典的多层感知机（全连接神经网络）为例（图 A.9）。

在 PyTorch 中实现神经网络时，可继承 `torch.nn.Module` 类定义自己的网络架构。这个 `Module` 基类提供大量功能，使模型构建与训练更轻松：例如封装层与操作、跟踪模型参数等。

在子类中，于 `__init__` 构造函数定义网络层，在 `forward` 方法指定各层如何交互：`forward` 描述输入数据穿过网络、组合成计算图的过程；而 `backward` 方法通常无需自己实现，训练时用它计算损失对模型参数的梯度（见 A.7 节）。清单 A.4 实现了一个含两个隐藏层的经典多层感知机，演示 `Module` 类的典型用法。

![图 A.9](/figures/appa/figure-a-9.png)

> **图 A.9** 含两个隐藏层的多层感知机：每个节点代表相应层中的一个单元，各处节点数刻意取很小以便示意；边代表权重连接，特殊节点代表该层的偏置单元。

```python
class NeuralNetwork(torch.nn.Module):
    def __init__(self, num_inputs, num_outputs):
        super().__init__()
        self.layers = torch.nn.Sequential(
            # 第 1 隐藏层
            torch.nn.Linear(num_inputs, 30),
            torch.nn.ReLU(),
            # 第 2 隐藏层
            torch.nn.Linear(30, 20),
            torch.nn.ReLU(),
            # 输出层
            torch.nn.Linear(20, num_outputs),
        )

    def forward(self, x):
        logits = self.layers(x)
        return logits
```

清单 A.4 含两个隐藏层的多层感知机。把输入/输出数写成变量，便于复用于不同特征数与类别数的数据集；`Linear` 层以输入与输出节点数为参数；非线性激活函数置于隐藏层之间；一层输出节点数必须与下一层输入节点数匹配；最后一层的输出称为 logits。

实例化网络对象并打印结构摘要：

```python
model = NeuralNetwork(50, 3)
print(model)
```

打印：

```text
NeuralNetwork(
  (layers): Sequential(
    (0): Linear(in_features=50, out_features=30, bias=True)
    (1): ReLU()
    (2): Linear(in_features=30, out_features=20, bias=True)
    (3): ReLU()
    (4): Linear(in_features=20, out_features=3, bias=True)
  )
)
```

这里使用了 `Sequential` 类（并非必需，但当有一系列层需按特定顺序执行时很方便）：在 `__init__` 中实例化 `self.layers = Sequential(...)` 后，`forward` 中只需调用 `self.layers`，不必逐层调用。

查看模型可训练参数总数：

```python
num_params = sum(p.numel() for p in model.parameters() if p.requires_grad)
print("Total number of trainable model parameters:", num_params)
```

打印：

```text
Total number of trainable model parameters: 2213
```

每个 `requires_grad=True` 的参数都计为可训练参数，将在训练中更新（A.7 节）。本模型的这些参数包含在 `torch.nn.Linear` 层中：`Linear` 层把输入乘以权重矩阵并加偏置向量，有时也称前馈层或全连接层。

从 `print(model)` 可知第一个 `Linear` 层位于 `layers` 属性索引 0，可访问其权重矩阵：

```python
print(model.layers[0].weight.shape)
```

结果 `torch.Size([30, 50])`（类似地可通过 `model.layers[0].bias` 访问偏置向量）。权重矩阵是 30 × 50，且 `requires_grad=True`——这是 `torch.nn.Linear` 中权重与偏置的默认设置。

若在你机器上运行，权重矩阵中的数字很可能与书中不同：模型权重用小随机数初始化，每次实例化都不同。深度学习中，用小随机数初始化是为了在训练中**打破对称性**；否则各节点执行相同操作与更新，网络无法学到从输入到输出的复杂映射。不过，仍可用 `torch.manual_seed` 为 PyTorch 随机数生成器设种子，使随机初始化可复现：

```python
torch.manual_seed(123)
model = NeuralNetwork(50, 3)
print(model.layers[0].weight)
```

现在简要看看如何通过前向传播使用 `NeuralNetwork` 实例：

```python
torch.manual_seed(123)
X = torch.rand((1, 50))
out = model(X)
print(out)
```

结果：

```text
tensor([[-0.1262, 0.1080, -0.1792]], grad_fn=<AddmmBackward0>)
```

上面生成了一个随机训练样本 `X` 作为玩具输入（网络期望 50 维特征向量）并送入模型，返回三个分数。调用 `model(x)` 会自动执行模型的前向传播——即从输入张量计算输出张量：输入数据从输入层经隐藏层直到输出层。

返回的三个数对应三个输出节点各自的分数。注意输出张量还包含 `grad_fn` 值：`grad_fn=<AddmmBackward0>` 表示计算图中计算该变量最后使用的函数——此处张量是通过矩阵乘法与加法创建的，PyTorch 在反向传播计算梯度时会用到这一信息；`Addmm` 代表矩阵乘法（mm）后接加法（Add）。

如果只想使用网络而不训练或反向传播（例如训练后做预测），为反向传播构建计算图会造成浪费（执行不必要计算、消耗额外内存）。因此模型用于推理（做预测）时，最佳实践是使用 `torch.no_grad()` 上下文管理器，告诉 PyTorch 无需跟踪梯度，可显著节省内存与计算：

```python
with torch.no_grad():
    out = model(X)
print(out)
```

结果：

```text
tensor([[-0.1262, 0.1080, -0.1792]])
```

PyTorch 中通常让模型返回最后一层输出（logits），而不在模型内部施加非线性激活函数：因为 PyTorch 常用损失函数出于数值效率与稳定性考虑，把 softmax（二分类为 sigmoid）与负对数似然损失合并在一个类中。因此若要得到类别归属概率，需显式调用 softmax：

```python
with torch.no_grad():
    out = torch.softmax(model(X), dim=1)
print(out)
```

打印：

```text
tensor([[0.3113, 0.3934, 0.2952]])
```

这些值可解释为和为 1 的类别归属概率。对于这个随机输入，各值大致相等——对未经训练的随机初始化模型而言符合预期。

## A.6 搭建高效的数据加载器

训练模型前，需要简要讨论在 PyTorch 中创建高效的数据加载器，训练时会对它迭代。PyTorch 数据加载的总体思路见图 A.10。

![图 A.10](/figures/appa/figure-a-10.png)

> **图 A.10** PyTorch 实现了 `Dataset` 与 `DataLoader` 类：`Dataset` 用于定义每条数据记录如何加载；`DataLoader` 处理数据打乱与组批等。

按照图 A.10，我们将实现自定义 `Dataset` 类，用它创建训练与测试数据集，再据此创建数据加载器。先创建一个含 5 条训练样本、每条 2 个特征的简单玩具数据集，以及对应类别标签张量（3 条属类别 0，2 条属类别 1）；再创建一个含 2 条数据的测试集：

```python
X_train = torch.tensor([
    [-1.2, 3.1],
    [-0.9, 2.9],
    [-0.5, 2.6],
    [2.3, -1.1],
    [2.7, -1.5]
])
y_train = torch.tensor([0, 0, 0, 1, 1])
X_test = torch.tensor([
    [-0.8, 2.8],
    [2.6, -1.6],
])
y_test = torch.tensor([0, 1])
```

> **注** PyTorch 要求类别标签从 0 开始，且最大标签值不超过输出节点数减 1（Python 索引从 0 开始）。例如若有 0、1、2、3、4 五个类别标签，网络输出层应有 5 个节点。

接着继承 PyTorch 的 `Dataset` 父类，创建自定义数据集类 `ToyDataset`（清单 A.6）：

```python
from torch.utils.data import Dataset

class ToyDataset(Dataset):
    def __init__(self, X, y):
        self.features = X
        self.labels = y

    def __getitem__(self, index):
        one_x = self.features[index]
        one_y = self.labels[index]
        return one_x, one_y  # 返回一条数据记录及对应标签

    def __len__(self):
        return self.labels.shape[0]  # 返回数据集总长度

train_ds = ToyDataset(X_train, y_train)
test_ds = ToyDataset(X_test, y_test)
print(len(train_ds))
```

自定义 `Dataset` 类的三个主要组成部分是 `__init__` 构造函数、`__getitem__` 方法与 `__len__` 方法：`__init__` 设置后续可访问的属性（可为文件路径、文件对象、数据库连接等；这里数据已在内存中，直接赋值为张量）；`__getitem__` 定义如何按索引返回恰好一条数据（特征与类别标签，索引由数据加载器提供）；`__len__` 返回数据集长度，这里用张量 `.shape` 返回特征数组行数，训练集为 5 行。

自定义 `ToyDataset` 类的目的是实例化 PyTorch `DataLoader`（清单 A.7）：

```python
from torch.utils.data import DataLoader
torch.manual_seed(123)
train_loader = DataLoader(
    dataset=train_ds,
    batch_size=2,
    shuffle=True,     # 是否打乱数据
    num_workers=0     # 后台进程数
)
test_loader = DataLoader(
    dataset=test_ds,
    batch_size=2,
    shuffle=False,    # 测试集无需打乱
    num_workers=0
)
for idx, (x, y) in enumerate(train_loader):
    print(f"Batch {idx+1}:", x, y)
```

结果：

```text
Batch 1: tensor([[-1.2000,  3.1000],
                 [-0.5000,  2.6000]]) tensor([0, 0])
Batch 2: tensor([[ 2.3000, -1.1000],
                 [-0.9000,  2.9000]]) tensor([1, 0])
Batch 3: tensor([[ 2.7000, -1.5000]]) tensor([1])
```

`train_loader` 遍历训练集，每条训练样本恰好访问一次，这称为一个**训练 epoch**。这里设了 `torch.manual_seed(123)`，因此打乱顺序可复现；第二次遍历时打乱顺序会变化，这有利于防止深度神经网络陷入重复更新循环。

这里批大小设为 2，但第三批只有 1 条样本，因为 5 条训练样本不能被 2 整除。实践中，epoch 最后一批显著偏小可能干扰训练收敛；可设置 `drop_last=True` 丢弃每轮最后一批（清单 A.8）：

```python
train_loader = DataLoader(
    dataset=train_ds,
    batch_size=2,
    shuffle=True,
    num_workers=0,
    drop_last=True
)
for idx, (x, y) in enumerate(train_loader):
    print(f"Batch {idx+1}:", x, y)
```

结果只剩两批：

```text
Batch 1: tensor([[-0.9000,  2.9000],
                 [ 2.3000, -1.1000]]) tensor([0, 1])
Batch 2: tensor([[ 2.7000, -1.5000],
                 [-0.5000,  2.6000]]) tensor([1, 0])
```

最后讨论 `DataLoader` 的 `num_workers=0` 设置：该参数对数据加载与预处理的并行化至关重要。设为 0 时，数据加载在主进程而非独立 worker 进程中完成；在 GPU 上训练较大网络时，这可能导致明显变慢——CPU 既要加载预处理数据，又无法让 GPU 专注计算，GPU 可能空等 CPU。设为大于 0 时，会启动多个 worker 进程并行加载数据，释放主进程专注训练，更好利用系统资源（图 A.11）。

![图 A.11](/figures/appa/figure-a-11.png)

> **图 A.11** 不启用多 worker（`num_workers=0`）时，数据加载成为瓶颈，模型需等待下一批加载（左）；启用多 worker 后，数据加载器可在后台准备好后续批次排队（右）。

不过，处理很小的数据集时，把 `num_workers` 设为 1 或更大未必必要（总训练时间本就只有零点几秒），在 Jupyter notebook 等交互环境中还可能带来进程间资源共享问题、甚至报错或崩溃；启动多个 worker 的开销也可能超过小数据集的加载时间。因此需要权衡，按数据集规模与计算环境决定。根据我的经验，在许多真实数据集上 `num_workers=4` 通常性能较佳，但最优值取决于硬件与 `Dataset` 类中加载单条样本的代码。

## A.7 典型的训练循环

现在在玩具数据集上训练神经网络（清单 A.9）：

```python
import torch.nn.functional as F
torch.manual_seed(123)
model = NeuralNetwork(num_inputs=2, num_outputs=2)  # 两个输入特征、两个类别
optimizer = torch.optim.SGD(model.parameters(), lr=0.5)  # 优化器需知道优化哪些参数
num_epochs = 3
for epoch in range(num_epochs):
    model.train()
    for batch_idx, (features, labels) in enumerate(train_loader):
        logits = model(features)
        loss = F.cross_entropy(logits, labels)
        optimizer.zero_grad()  # 把上一轮梯度清零，防止意外累积
        loss.backward()        # 计算损失对模型参数的梯度
        optimizer.step()       # 优化器用梯度更新参数
        ### 日志
        print(f"Epoch: {epoch+1:03d}/{num_epochs:03d}"
              f" | Batch {batch_idx:03d}/{len(train_loader):03d}"
              f" | Train Loss: {loss:.2f}")
    model.eval()  # 此处可插入可选的模型评估代码
```

清单 A.9 PyTorch 中的神经网络训练。运行输出：

```text
Epoch: 001/003 | Batch 000/002 | Train Loss: 0.75
Epoch: 001/003 | Batch 001/002 | Train Loss: 0.65
Epoch: 002/003 | Batch 000/002 | Train Loss: 0.44
Epoch: 002/003 | Batch 001/002 | Train Loss: 0.13
Epoch: 003/003 | Batch 000/002 | Train Loss: 0.03
Epoch: 003/003 | Batch 001/002 | Train Loss: 0.00
```

3 个 epoch 后损失降到 0，说明模型在训练集上收敛。这里初始化了 2 输入、2 输出模型，因为玩具数据集有 2 个输入特征、2 个待预测类别；使用学习率 `lr=0.5` 的随机梯度下降（SGD）优化器。学习率是**超参数**——需要根据损失观察试验的可调设置；理想是让损失在一定 epoch 数后收敛，epoch 数本身也是需选择的超参数。实践中常使用第三个数据集（**验证集**）寻找最优超参数：验证集类似测试集，但为避免评估偏差，测试集应只精确使用一次，而验证集可多次使用以调整模型设置。

我们还引入了 `model.train()` 与 `model.eval()`：顾名思义，它们把模型设为训练模式与评估模式，对在训练与推理时行为不同的组件（如 dropout、批归一化层）是必需的。虽然 `NeuralNetwork` 中没有受这些设置影响的组件，此处使用它们是冗余的，但仍是最佳实践，可避免日后更改模型架构或复用代码训练其他模型时出现意外行为。

如前所述，我们把 logits 直接传入 `cross_entropy`，它出于效率与数值稳定性会在内部施加 softmax；`loss.backward()` 计算 PyTorch 后台构建的计算图中的梯度；`optimizer.step()` 用梯度更新模型参数以最小化损失——对 SGD 而言就是把梯度乘以学习率、把缩放后的负梯度加到参数上。

> **注** 为防止不希望的梯度累积，每轮更新都要调用 `optimizer.zero_grad()` 把梯度重置为 0，否则梯度会累积，这通常不是我们想要的。

训练后可用模型做预测：

```python
model.eval()
with torch.no_grad():
    outputs = model(X_train)
print(outputs)
```

结果：

```text
tensor([[ 2.8569, -4.1618],
        [ 2.5382, -3.7548],
        [ 2.0944, -3.1820],
        [-1.4814,  1.4816],
        [-1.7176,  1.7342]])
```

要得到类别归属概率，使用 PyTorch 的 softmax：

```python
torch.set_printoptions(sci_mode=False)
probas = torch.softmax(outputs, dim=1)
print(probas)
```

输出：

```text
tensor([[0.9991, 0.0009],
        [0.9982, 0.0018],
        [0.9949, 0.0051],
        [0.0491, 0.9509],
        [0.0307, 0.9693]])
```

看第一行：第一条训练样本属于类别 0 的概率为 99.91%，属于类别 1 的概率为 0.09%（`set_printoptions` 让输出更易读）。可用 `argmax` 转换为类别标签预测；设置 `dim=1` 返回每行最大值索引（`dim=0` 则返回每列最大值索引）：

```python
predictions = torch.argmax(probas, dim=1)
print(predictions)
```

打印 `tensor([0, 0, 0, 1, 1])`。注意求类别标签时无需计算 softmax 概率，也可直接对 logits（`outputs`）施加 `argmax`：

```python
predictions = torch.argmax(outputs, dim=1)
print(predictions)
```

输出同样是 `tensor([0, 0, 0, 1, 1])`。这里算的是训练集预测标签；因数据集很小，肉眼对比真值即可看出模型 100% 正确。用 `==` 比较运算符核验：

```python
predictions == y_train
```

结果 `tensor([True, True, True, True, True])`。用 `torch.sum` 统计正确预测数：

```python
torch.sum(predictions == y_train)
```

输出 `tensor(5)`：5 条训练样本中 5 条正确，预测准确率为 $5/5 \times 100\% = 100\%$。

为把预测准确率的计算一般化，下面实现 `compute_accuracy` 函数（原书随后给出清单）。
