# 第 4 章 多项式

这一短章包含我们理解算子所需的多项式材料。本章中的许多结果你在其他课程中已经熟悉；这里将它们收录进来以求完整。

由于本章不涉及线性代数，你的讲师可能会讲得很快。你可能不会被要求仔细推敲所有证明。然而，请务必至少阅读并理解本章中所有结果的陈述——它们将在后续章节中使用。

本章需要的基本假设如下：

## 4.1 记号 F

F 表示 R 或 C。

## 本章学习目标

多项式的带余除法

C 上多项式的因式分解

R 上多项式的因式分解

## 复共轭与绝对值

在讨论具有复系数或实系数的多项式之前，我们需要更多地了解复数。

## 4.2 定义 Re z, Im z

设 $z = a + b i$，其中 a 和 b 是实数。

- z 的实部，记作 $\mathbf { R e } z$，定义为 $\boldsymbol { \mathrm { R e } } \boldsymbol { z } = \boldsymbol { a }$

- z 的虚部，记作 Im z，定义为 $\operatorname { I m } z = b$。

因此，对每个复数 z，我们有

$$
z = \operatorname{Re} z + (\operatorname{Im} z) i.
$$

4.3 定义 复共轭, zN, 绝对值, $| z |$ 设 $z \in \mathbf { C }$

- $z \in \mathbf { C }$ 的复共轭，记作 zN，定义为

$$
\bar {z} = \operatorname{Re} z - (\operatorname{Im} z) i.
$$

- 复数 z 的绝对值，记作 $| z |$，定义为

$$
| z | = \sqrt {(\operatorname{Re} z) ^ {2} + (\operatorname{Im} z) ^ {2}}.
$$

4.4 例 设 $z = 3 + 2 i$。则

$\mathbf { R e } z = 3$ 和 Im z 2；

$\bar { z } = 3 - 2 i$

$| z | = { \sqrt { 3 ^ { 2 } + 2 ^ { 2 } } } = { \sqrt { 1 3 } } .$

注意，对每个 $z \in \mathbf { C }$，$| z |$ 都是非负数

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
你应该验证：$z = \bar{z}$ 当且仅当 $z$ 是实数。
</div>

实部、虚部、复共轭和绝对值具有以下性质：

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
$\overline{\bar{z}} = z;$
</div>

4.5 复数的性质

设 w；z 2 C。则

z 与 zN 的和

z 与 zN 的差

$$
z - \bar {z} = 2 (\mathrm{Im} z) i;
$$

z 与 zN 的积

复共轭的可加性与可乘性

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
$\overline{w + z} = \bar{w} +\bar{z}$ 和 $\overline{wz} = \bar{w}\bar{z};$
</div>

共轭的共轭

实部和虚部被 jzj 所界

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
$| \operatorname{Re} z | \leq |z| \text{ and } | \operatorname{Im} z | \leq |z|$
</div>

复共轭的绝对值

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
$|\bar{z}| = |z|$；
</div>

绝对值的可乘性

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
$|wz| = |w||z|$；
</div>

三角不等式

$$
| w + z | \leq | w | + | z |.
$$

![](/images/2c93d4b3d21a209bc8f6b150e0a5b88ed4937557435bc46b7d9fb6098739bbf9.jpg)

证明 除最后一项外，上述断言的常规验证留给读者。为验证最后一项，我们有

$$
\begin{array}{r l} & {| w + z | ^ {2} = (w + z) (\bar {w} + \bar {z})} \\ & {\qquad = w \bar {w} + z \bar {z} + w \bar {z} + z \bar {w}} \\ & {\qquad = | w | ^ {2} + | z | ^ {2} + w \bar {z} + \overline {{w \bar {z}}}} \\ & {\qquad = | w | ^ {2} + | z | ^ {2} + 2 \operatorname{Re} (w \bar {z})} \\ & {\qquad \leq | w | ^ {2} + | z | ^ {2} + 2 | w \bar {z} |} \\ & {\qquad = | w | ^ {2} + | z | ^ {2} + 2 | w | | z |} \\ & {\qquad = (| w | + | z |) ^ {2}.} \end{array}
$$

对不等式 $| w + z | ^ { 2 } \leq ( | w | + | z | ) ^ { 2 }$ 两边取平方根，即得所需的不等式。■

## 多项式的系数的唯一性

回忆一下，函数 $p \colon \mathbf { F }  \mathbf { F }$ 称为系数在 F 中的多项式，如果存在 $a _ { 0 } , \ldots , a _ { m } \in \mathbf { F }$ 使得

## 4.6

$$
p (z) = a _ {0} + a _ {1} z + a _ {2} z ^ {2} + \dots + a _ {m} z ^ {m}
$$

对所有 $z \in \mathbf { F }$

4.7 如果一个多项式是零函数，那么所有系数都是 0

假设 $a _ { 0 } , \ldots , a _ { m } \in \mathbf { F }$。如果

$$
a _ {0} + a _ {1} z + \dots + a _ {m} z ^ {m} = 0
$$

对每个 $z \in \mathbf { F }$ 都成立，那么 $a _ { 0 } = \cdots = a _ { m } = 0 .$

证明 我们将证明其逆否命题。如果并非所有系数都是 0，那么通过改变 m 我们可以假设 $a _ { m } \neq 0$。令

$$
z = \frac {| a _ {0} | + | a _ {1} | + \cdots + | a _ {m - 1} |}{| a _ {m} |} + 1.
$$

注意到 $z \geq 1$，因此对 $j = 0 , 1 , \dotsc , m - 1$ 有 $z ^ { j } \leq z ^ { m - 1 }$。利用三角不等式，我们有

$$
\begin{array}{c} | a _ {0} + a _ {1} z + \dots + a _ {m - 1} z ^ {m - 1} | \leq (| a _ {0} | + | a _ {1} | + \dots + | a _ {m - 1} |) z ^ {m - 1} \\ <   | a _ {m} z ^ {m} |. \end{array}
$$

因此 $a _ { 0 } + a _ { 1 } z + \dots + a _ { m - 1 } z ^ { m - 1 } \neq - a _ { m } z ^ { m }$。于是我们得出结论 $a _ { 0 } + a _ { 1 } z + \cdots + a _ { m - 1 } z ^ { m - 1 } + a _ { m } z ^ { m } \neq 0 .$ ■

上述结果意味着多项式的系数是唯一确定的（因为如果一个多项式有两组不同的系数，那么将该多项式的两种表示相减就会与上述结果矛盾）。

回忆一下，如果一个多项式 p 可以写成 4.6 的形式且 $a _ { m } \neq 0$，那么我们就说 p 的次数为 m，并记作 deg $p = m$

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
零多项式被规定其次数为 $-\infty$，这样在各种合理的结果中就不需要额外处理例外情况。例如，$\deg(pq) = \deg p + \deg q$，即使 $p = 0$。
</div>

零多项式的次数定义为 $- \infty$。必要时，使用关于 $- \infty$ 的显然算术运算。例如，$- \infty < m$ 以及 $- \infty + m =$ $- \infty$ 对每个整数 m 成立。

## 多项式的带余除法

如果 p 和 s 是非负整数，且 $s \neq 0$，那么存在非负整数 q 和 r，使得

$$
p = s q + r
$$

且 $r \ < s$。可以把它想作用 s 除 p，得到商 q 和余数 r。我们的下一个任务是证明多项式中的类似结果。

下面的结果通常称为多项式的带余除法，尽管这里所陈述的它并不是真正的算法，而只是一个有用的结果。

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
可以把多项式的带余除法理解为：当 $p$ 除以 $s$ 时，给出余式 $r$。
</div>

回忆一下，${ \mathcal { P } } ( \mathbf { F } )$ 表示系数在 F 中的所有多项式构成的向量空间，而 ${ \mathcal { P } } _ { m } ( \mathbf { F } )$ 是 ${ \mathcal { P } } ( \mathbf { F } )$ 的子空间，由系数在 F 中且次数至多为 m 的多项式组成。

下一个结果可以不用线性代数来证明，但这里给出的使用线性代数的证明适合线性代数教材。

## 4.8 多项式除法算法

假设 $p , s \in { \mathcal { P } } ( \mathbf { F } )$，其中 $s \neq 0$。那么存在唯一的多项式 $q , r \in \mathcal { P } ( \mathbf { F } )$，使得

$$
p = s q + r
$$

且 deg r < deg s。

证明 令 $n = \deg p$ 且 $m = \deg s$。如果 $n < m$，则取 $q = 0$ 和 $r = p$ 即可得到所需结果。因此我们可以假设 $n \geq m$。

定义 $T \colon { \mathcal { P } } _ { n - m } ( \mathbf { F } ) \times { \mathcal { P } } _ { m - 1 } ( \mathbf { F } ) \to { \mathcal { P } } _ { n } ( \mathbf { F } )$ 为

$$
T (q, r) = s q + r.
$$

读者可以很容易地验证 T 是线性映射。如果 $( q , r ) \in$ null T，那么 $s q + r = 0$，这意味着 $q \ = \ 0$ 且 $r \ = \ 0$［因为否则 deg $s q \ge m$，从而 sq 不可能等于 r］。因此 dim null $T = 0$（这证明了结果中「唯一」的部分）。

由 3.76 我们有

$$
\dim \left(P _ {n - m} (\mathbf {F}) \times \mathcal {P} _ {m - 1} (\mathbf {F})\right) = (n - m + 1) + (m - 1 + 1) = n + 1.
$$

线性映射基本定理（3.22）以及上面显示的等式现在蕴含 dim range $T = n + 1$ ，它等于 dim ${ \mathcal { P } } _ { n } ( \mathbf { F } )$ 。因此 range $T = \mathcal { P } _ { n } ( \mathbf { F } )$ ，从而存在 $q \in \mathcal { P } _ { n - m } ( \mathbf { F } )$ 和 $r \in \mathscr { P } _ { m - 1 } ( \mathbf { F } )$ 使得 $p = T ( q , r ) = s q + r$ ■

## 多项式的零点

方程 $p ( z ) = 0$ 的解在多项式 $p \in { \mathcal { P } } ( \mathbf { F } )$ 的研究中起着至关重要的作用。因此这些解有一个特殊的名称。

## 4.9 定义 多项式的零点

数 $\lambda \in \mathbf { F }$ 称为多项式 $p \in { \mathcal { P } } ( \mathbf { F } )$ 的零点（或根），如果

$$
p (\lambda) = 0.
$$

## 4.10 定义 因式

多项式 $s \in \mathcal { P } ( \mathbf { F } )$ 称为 $p \in { \mathcal { P } } ( \mathbf { F } )$ 的因式，如果存在多项式 $q \in { \mathcal { P } } ( \mathbf { F } )$ 使得 $p = s q$

我们首先证明，- 是多项式 $p \in { \mathcal { P } } ( \mathbf { F } )$ 的零点当且仅当 $z - \lambda$ 是 $p$ 的因式。

## 4.11 多项式的每个零点对应一个一次因式

假设 $p \in { \mathcal { P } } ( \mathbf { F } )$ 且 $\lambda \in \mathbf { F }$ 则 $p ( \lambda ) = 0$ 当且仅当存在多项式 $q \in { \mathcal { P } } ( \mathbf { F } )$ 使得

$$
p (z) = (z - \lambda) q (z)
$$

对每个 $z \in \mathbf { F }$

证明 一个方向是显然的。即，假设存在多项式 $q \in { \mathcal { P } } ( \mathbf { F } )$ 使得对所有 $z \in \mathbf { F }$ 都有 $p ( z ) = ( z - \lambda ) q ( z )$ 。那么

$$
p (\lambda) = (\lambda - \lambda) q (\lambda) = 0,
$$

正如所愿。

为证明另一方向，假设 $p ( \lambda ) = 0$ 。多项式 $z - \lambda$ 的次数为 1。由于次数小于 1 的多项式是常值函数，多项式除法算法（4.8）蕴含存在多项式 $q \in { \mathcal { P } } ( \mathbf { F } )$ 和数 $r \in \mathbf { F }$ 使得

$$
p (z) = (z - \lambda) q (z) + r
$$

对每个 $z \in \mathbf { F }$ 成立。上述等式和等式 $p ( \lambda ) = 0$ 蕴含 $r = 0$ 。因此 $p ( z ) = ( z - \lambda ) q ( z )$ 对每个 $z \in \mathbf { F }$ 成立 ■

现在我们可以证明多项式的零点不会太多。

## 4.12 多项式的零点数至多等于其次数

假设 $p \in { \mathcal { P } } ( \mathbf { F } )$ 是次数为 $m \geq 0$ 的多项式。则 $p$ 在 F 中至多有 m 个不同的零点。

证明 若 $m = 0$ ，则 $p ( z ) = a _ { 0 } \neq 0$ ，因此 p 没有零点。

若 $m = 1$ ，则 $p ( z ) = a _ { 0 } + a _ { 1 } z$ ，其中 $a _ { 1 } \neq 0$ ，因此 $p$ 恰有一个零点，即 $- a _ { 0 } / a _ { 1 }$

现在假设 $m \ > \ 1$ 。我们对 m 使用归纳法，假设每个次数为 m 1 的多项式至多有 m 1 个不同的零点。若 $p$ 在 $\mathbf { F } .$ 中没有零点，则结论成立。若 $p$ 有一个零点 $\lambda \in \mathbf { F }$ ，则由 4.11 存在多项式 $q$ 使得

$$
p (z) = (z - \lambda) q (z)
$$

对所有 $z \in \mathbf { F }$ 成立。显然 deg $q = m - 1$ 。上述等式表明，若 $p ( z ) = 0$ ，则要么 $z = \lambda$ ，要么 $q ( z ) = 0$ 。换言之，$p$ 的零点由 - 和 q 的零点组成。由归纳假设，$q$ 在 F 中至多有 $m - 1$ 个不同的零点。因此 $p$ 在 F 中至多有 m 个不同的零点。

## 复数域上多项式的因式分解

到目前为止，我们通过约定 F 表示 R 或 C，一直同时处理复系数多项式和实系数多项式。现在我们将看到这两种情形之间的一些差异。首先我们处理复系数多项式。然后我们将利用关于复系数多项式的结果来证明实系数多项式的相应结果。

下一个结果虽然被称为代数基本定理，但其证明要用到分析。这里给出的简短证明使用了复分析的工具。如果你没有修过复分析课程，这个证明对你来说几乎肯定没有意义。在这种情况下，只需接受代数基本定理是我们需要使用的结论，而其证明需要更高级的工具，你可以在以后的课程中学到。

代数基本定理是一个存在性定理。它的证明并不给出求零点的方法。二次公式明确给出了 2 次多项式的零点。对于 3 次和 4 次多项式，存在类似但更复杂的公式。对于 5 次及以上的多项式，不存在这样的公式。

## 4.13 代数基本定理

每个非常数复系数多项式都有一个零点。

证明 设 $p$ 是一个复系数非常数多项式。假设 p 没有零点。那么 $1 / p$ 是 C 上的解析函数。此外，当 $| z | \to \infty$ 时，$| p ( z ) | \to \infty$，这意味着当 $| z | \to \infty$ 时，$1 / p  0$。因此 $1 / p$ 是 C 上的有界解析函数。由刘维尔定理，每个这样的函数都是常数。但如果 $1 / p$ 是常数，那么 $p$ 是常数，这与我们关于 $p$ 是非常数的假设矛盾。

尽管上面给出的证明可能是代数基本定理的最短证明，但通过网络搜索可以找到使用不同技巧的若干其他证明。代数基本定理的所有证明都需要使用一些分析，因为如果例如把 C 替换为形如 $c + d i$ 的数集（其中 c、d 是有理数），该结果就不成立。

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
三次公式发现于 $16^{th}$ 世纪，下面给出仅供消遣。不要记住它。

假设

$p(x) = ax^3 + bx^2 + cx + d$，

其中 $a \neq 0$。令

$u = \frac{9abc - 2b^3 - 27a^2d}{54a^3}$

然后令

$v = u^2 + \left(\frac{3ac - b^2}{9a^2}\right)^3$。

假设 $v \geq 0$。那么

$-\frac{b}{3a} + \sqrt[3]{u + \sqrt{v}} + \sqrt[3]{u - \sqrt{v}}$

是 $p$ 的一个零点。
</div>

值得注意的是，数学家已经证明，对于次数为 5 或更高的多项式，不存在求零点的公式。但计算机和计算器可以使用巧妙的数值方法，找到任何多项式零点的良好近似值，即使无法找到精确的零点。

例如，没有人能够给出由下式定义的 polynomial $p$ 的一个零点的精确公式：

$$
p (x) = x ^ {5} - 5 x ^ {4} - 6 x ^ {3} + 1 7 x ^ {2} + 4 x - 7.
$$

然而，计算机或符号计算器可以求出该多项式的近似零点。

代数基本定理引出以下关于复系数多项式的因式分解结果。注意，在此因式分解中，数 $\lambda _ { 1 } , \ldots , \lambda _ { m }$ 恰好是 $p$ 的零点，因为这些是使下一个结果中方程右侧等于 0 的 $z$ 的唯一取值。

## 4.14 多项式在 C 上的因式分解

若 $p \in \mathcal { P } ( \mathbf { C } )$ 是非常数多项式，则 $p$ 具有如下形式的唯一因式分解（除因子的次序外）

$$
p (z) = c (z - \lambda_ {1}) \dots (z - \lambda_ {m}),
$$

其中 $c , \lambda _ { 1 } , \ldots , \lambda _ { m } \in \mathbf { C } .$

证明 设 $p \in { \mathcal { P } } ( \mathbf { C } )$ 且 $m = \deg p$ 。我们将对 m 使用归纳法。若 $m = 1$ ，则显然所需的因式分解存在且唯一。因此假设 $m \ > \ 1$ ，并且对所有次数为 $m - 1$ 的多项式，所需的因式分解存在且唯一。

首先我们将证明 p 的所需因式分解存在。由代数基本定理（4.13），$p$ 有一个零点 -。由 4.11，存在多项式 $q$ 使得

$$
p (z) = (z - \lambda) q (z)
$$

对所有 $z \in \mathbf { C }$ 成立。因为 deg $q = m - 1$ ，我们的归纳假设蕴含 $q$ 具有所需的因式分解，将其代入上述方程即得到 $p$ 的所需因式分解。

现在我们转向唯一性的问题。显然，$c$ 作为 $p$ 中 $z ^ { m }$ 的系数是唯一确定的。因此我们只需证明，除顺序外，选择 $\lambda _ { 1 } , \ldots , \lambda _ { m }$ 的方式只有一种。如果

$$
(z - \lambda_ {1}) \dots (z - \lambda_ {m}) = (z - \tau_ {1}) \dots (z - \tau_ {m})
$$

对所有 $z \in \mathbf { C }$ 成立，那么由于当 $z = \lambda _ { 1 }$ 时上述等式左边等于 0，右边某个 $\tau { } ^ { \prime } \mathrm { s }$ 等于 $\lambda _ { 1 }$。重新标号后，我们可以假设 $\tau _ { 1 } = \lambda _ { 1 }$。现在对于 $z \neq \lambda _ { 1 }$，我们可以将上述等式两边除以 $z - \lambda _ { 1 }$，得到

$$
(z - \lambda_ {2}) \dots (z - \lambda_ {m}) = (z - \tau_ {2}) \dots (z - \tau_ {m})
$$

对所有 $z \in \mathbf { C }$ 成立，可能除 $z = \lambda _ { 1 }$ 外。实际上，上述等式对所有 $z \in \mathbf { C }$ 都成立，否则用左边减去右边就会得到一个有无穷多个根的非零多项式。上述等式和我们的归纳假设意味着，除顺序外，$\lambda \mathbf { \bar { s } }$ 与 $\tau ^ { \prime } \mathbf { s } .$ 相同，从而完成了唯一性的证明。■

## 实系数多项式的因式分解

```txt
代数基本定理对 R 不成立，这解释了实向量空间与复向量空间上算子的差异，我们将在后续章节中看到这一点。
```

实系数多项式可能没有实根。例如，多项式 $1 + x ^ { 2 }$ 没有实根。

为了得到 R 上的因式分解定理，我们将使用 C 上的因式分解定理。我们从以下结果开始。

## 4.15 实系数多项式的零点成对出现

设 $p \in \mathcal { P } ( \mathbf { C } )$ 是实系数多项式。若 $\lambda \in \mathbf { C }$ 是 p 的零点，则 $\bar { \lambda }$ 也是 p 的零点。

证明 设

$$
p (z) = a _ {0} + a _ {1} z + \dots + a _ {m} z ^ {m},
$$

其中 $a _ { 0 } , \ldots , a _ { m }$ 是实数。设 $\lambda \in \mathbf { C }$ 是 $p$ 的零点。则

$$
a _ {0} + a _ {1} \lambda + \dots + a _ {m} \lambda^ {m} = 0.
$$

对该等式两边取复共轭，得到

$$
a _ {0} + a _ {1} \bar {\lambda} + \dots + a _ {m} \bar {\lambda} ^ {m} = 0,
$$

其中我们使用了复共轭的基本性质（见 4.5）。上述等式表明 $\bar { \lambda }$ 是 $p$ 的零点。

思考二次公式与 4.16 之间的联系。

我们希望得到一个关于实系数多项式的因式分解定理。首先，我们需要刻画那些可以写成两个实系数一次多项式乘积的实系数二次多项式。

## 4.16 二次多项式的因式分解

设 $b , c \in \mathbf { R }$。则存在形如

$$
x ^ {2} + b x + c = (x - \lambda_ {1}) (x - \lambda_ {2})
$$

的因式分解，其中 $\lambda _ { 1 } , \lambda _ { 2 } \in \mathbf { R }$，当且仅当 $b ^ { 2 } \geq 4 c$。

证明 注意到

$$
x ^ {2} + b x + c = \left(x + \frac {b}{2}\right) ^ {2} + \left(c - \frac {b ^ {2}}{4}\right).
$$

首先假设 $b ^ { 2 } < 4 c$。那么显然上述方程的右侧对每个 $x \in \textbf { R }$ 都是正的。因此多项式 $x ^ { 2 } + b x + c$ 没有实零点，从而不能分解为 $( x - \lambda _ { 1 } ) ( x - \lambda _ { 2 } )$ 的形式，其中 $\lambda _ { 1 } , \lambda _ { 2 } \in \mathbf { R }$

上述方程是称为配方法的技术的基础。

反之，现在假设 $b ^ { 2 } \geq 4 c$。那么存在实数 d 使得 $\begin{array} { r } { d ^ { 2 } = \frac { b ^ { 2 } } { 4 } - c } \end{array}$。由上面显示的方程，我们有

$$
\begin{array}{c} x ^ {2} + b x + c = \Big (x + \frac {b}{2} \Big) ^ {2} - d ^ {2} \\ = \Big (x + \frac {b}{2} + d \Big) \Big (x + \frac {b}{2} - d \Big), \end{array}
$$

这就给出了所需的分解。

下一个结果给出了多项式在 R 上的分解。证明的思路是利用 4.14 中 $p$ 作为复系数多项式的分解。$p$ 的复但非实零点成对出现；见 4.15。因此，如果 $p$ 作为 $\mathcal { P } ( \mathbf { C } )$ 中元素的分解包含形如 $( x - \lambda )$ 的项，其中 $\lambda$ 是非实复数，那么 $( x - { \bar { \lambda } } )$ 也是分解中的一项。将这两项相乘，我们得到

$$
\left(x ^ {2} - 2 (\operatorname{Re} \lambda) x + | \lambda | ^ {2}\right),
$$

这是所需形式的二次项。

上面那段话中勾勒的想法几乎给出了我们所期望的分解存在的证明。然而，我们需要小心一点。假设 $\lambda$ 是一个非实复数，且 $( x - \lambda )$ 是 $p$ 作为 $\mathcal { P } ( \mathbf { C } )$ 的元素分解中的一项。4.15 保证 $( x - { \bar { \lambda } } )$ 也作为分解中的一项出现，但 4.15 并未说明这两个因子出现的次数相同，而这正是使上述想法成立所需要的。不过，证明绕过了这一点。

在下一个结果中，m 或 M 都可能等于 0。数 $\lambda _ { 1 } , \ldots , \lambda _ { m }$ 恰好是 $p$ 的实零点，因为它们是使下一个结果中方程右侧等于 0 的唯一实数值 x。

## 4.17 多项式在 R 上的分解

假设 $p \in { \mathcal { P } } ( \mathbf { R } )$ 是一个非常数多项式。那么 $p$ 具有如下形式的唯一分解（除因子的次序外）

$$
p (x) = c (x - \lambda_ {1}) \dots (x - \lambda_ {m}) (x ^ {2} + b _ {1} x + c _ {1}) \dots (x ^ {2} + b _ {M} x + c _ {M}),
$$

其中 $c , \lambda _ { 1 } , \ldots , \lambda _ { m } , b _ { 1 } , \ldots , b _ { M } , c _ { 1 } , \ldots , c _ { M } \in \mathbf { R }$，且对每个 $j$ 有 ${ b _ { j } } ^ { 2 } < 4 c _ { j }$

证明 把 $p$ 视为 $\mathcal { P } ( \mathbf { C } )$ 的元素。如果 $p$ 的所有（复）零点都是实的，那么由 4.14 即得结论。因此假设 $p$ 有一个零点 $\lambda \in \mathbf { C }$ 满足 $\lambda \not \in \mathbf { R }$。由 4.15，$\bar { \lambda }$ 是 $p$ 的零点。于是我们可以写出

$$
\begin{array}{c} p (x) = (x - \lambda) (x - \bar {\lambda}) q (x) \\ = \bigl (x ^ {2} - 2 (\mathrm{Re} \lambda) x + | \lambda | ^ {2} \bigr) q (x) \end{array}
$$

其中 $q \in \mathcal { P } ( \mathbf { C } )$ 是某个次数比 $p$ 的次数小 2 的多项式。如果我们能证明 $q$ 具有实系数，那么通过对 $p$ 的次数进行归纳，我们可以得出结论：$( x - \lambda )$ 在 $p$ 的分解中出现的次数恰好与 $( x - { \bar { \lambda } } )$ 相同

为了证明 $q$ 具有实系数，我们由上述方程解出 $q$，得到

$$
q (x) = \frac {p (x)}{x ^ {2} - 2 (\mathrm{Re} \lambda) x + | \lambda | ^ {2}}
$$

对所有 $x \in \mathbf { R }$ 成立。上述方程蕴含 $q ( x ) \in \mathbf { R }$ 对所有 $x \in \mathbf { R }$ 成立。记

$$
q (x) = a _ {0} + a _ {1} x + \dots + a _ {n - 2} x ^ {n - 2},
$$

其中 $n = \deg p$ 且 $a _ { 0 } , \dotsc , a _ { n - 2 } \in \mathbf { C }$，于是我们有

$$
0 = \operatorname{Im} q (x) = (\operatorname{Im} a _ {0}) + (\operatorname{Im} a _ {1}) x + \dots + (\operatorname{Im} a _ {n - 2}) x ^ {n - 2}
$$

对所有 $x \in \mathbf { R }$ 成立。这意味着 Im $a _ { 0 } , . . . .$；Im $a _ { n - 2 }$ 都等于 0（由 4.7）。因此 $q$ 的所有系数都是实数，正如所愿。于是所需的分解存在。

现在我们转向分解的唯一性问题。形如 $p$ 的因子，其中 $x ^ { 2 } + b _ { j } x + c _ { j }$ 且 ${ b _ { j } } ^ { 2 } < 4 c _ { j }$ ，可以唯一地写成 $( x - \lambda _ { j } ) ( x - \overline { { \lambda _ { j } } } )$ ，其中 $\lambda _ { j } \in \mathbf { C }$ 。稍加思考便知，若 $p$ 作为 $\mathcal { P } ( \mathbf { R } )$ 中的元素有两种不同的分解，就会导致 $p$ 作为 $\mathcal { P } ( \mathbf { C } )$ 中的元素有两种不同的分解，这与 4.14 矛盾。

1 验证 4.5 中除最后一条外的所有断言。

2 设 m 是正整数。集合

$$
\{0 \} \cup \{p \in \mathcal {P} (\mathbf {F}): \deg p = m \}
$$

是 $\mathcal { P } ( \mathbf { F } ) \mathcal { ! }$ 的子空间吗？

3 集合

$$
\{0 \} \cup \{p \in \mathcal {P} (\mathbf {F}): \deg p \text {   is   even } \}
$$

是 $\mathcal { P } ( \mathbf { F } ) \mathcal { ! }$ 的子空间吗？

4 设 m 和 n 是正整数，且 $\textit { m } \leq \textit { n }$ ，并设 $\lambda _ { 1 } , \ldots , \lambda _ { m } \in \mathbf { F }$ 。证明存在多项式 $p \in { \mathcal { P } } ( \mathbf { F } )$ ，满足 deg $p = n$ ，使得 $0 = p ( \lambda _ { 1 } ) = \cdots = p ( \lambda _ { m } )$ ，并且 $p$ 没有其他零点。

5 设 m 是非负整数，$z _ { 1 } , \dots , z _ { m + 1 }$ 是 F 中互不相同的元素，且 $w _ { 1 } , \dotsc , w _ { m + 1 } \in \mathbf { F }$ 。证明存在唯一的多项式 $p \in \mathscr { P } _ { m } ( \mathbf { F } )$ ，使得

$$
p (z _ {j}) = w _ {j}
$$

对 $j = 1 , \ldots , m + 1$ 成立。

[这一结果可以不用线性代数来证明。不过，请尝试找出一个使用一些线性代数的更清晰、更简短的证明。]

6 设 $p \in \mathcal { P } ( \mathbf { C } )$ 的次数为 m。证明：p 有 m 个互不相同的零点，当且仅当 p 与其导数 $p ^ { \prime }$ 没有公共零点。

7 证明：每个奇数次实系数多项式都有一个实零点。

8 定义 $T \colon \mathcal { P } ( \mathbf { R } )  \mathbf { R } ^ { \mathbf { R } }$ 为

$$
T p = \left\{ \begin{array}{l l} \frac {p - p (3)}{x - 3} & \text { if } x \neq 3, \\ p ^ {\prime} (3) & \text { if } x = 3. \end{array} \right.
$$

证明：对每个多项式 $p \in { \mathcal { P } } ( \mathbf { R } )$，都有 $T p \in { \mathcal { P } } ( \mathbf { R } )$，并且 $T$ 是线性映射。

设 $p \in \mathcal { P } ( \mathbf { C } )$。定义 $q \colon \mathbf { C }  \mathbf { C }$ 为

$$
q (z) = p (z) \overline {{p (\bar {z})}}.
$$

证明：q 是实系数多项式。

设 m 是非负整数，且 $p \in \mathcal { P } _ { m } ( \mathbf { C } )$ 满足：存在互不相同的实数 $x _ { 0 } , x _ { 1 } , \ldots , x _ { m }$，使得对 $j = 0 , 1 , \ldots , m$ 有 $p ( x _ { j } ) \in \textbf { R }$。证明：p 的所有系数都是实数。

11 设 $p \in { \mathcal { P } } ( \mathbf { F } )$，其中 $p \neq 0 .$。令 $U = \{ p q : q \in { \mathcal { P } } ( \mathbf { F } ) \}$

(a) 证明：dim $\mathcal { P } ( \mathbf { F } ) / U = \deg p$

(b) 求 dim ${ \mathcal { P } } ( \mathbf { F } ) / U$ 的一组基

![](/images/6c15a96bda62bc0189449a3cbab195b1b219e80074af6964ed7e0328a7857b86.jpg)

![](/images/9484ff3050347dbd8f860c125f2187f4536463771c5e98d3eab985ed30468161.jpg)  
意大利数学家比萨的列奥纳多（约1170—1250）的雕像，他亦被称为斐波那契。5.C 节习题 16 展示了如何用线性代数求出斐波那契数列的显式公式。