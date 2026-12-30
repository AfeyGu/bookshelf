# 第 10 章 迹与行列式

在整本书中，我们的重点一直是线性映射和算子，而不是矩阵。在本章中，我们将更加关注矩阵，定义算子的迹和行列式，然后将这些概念与矩阵的相应概念联系起来。本书最后将解释行列式在体积与积分理论中所起的重要作用。

本章的假设如下：

10.1 记号 F，V

F 表示 R 或 C。

- V 表示 F 上的有限维非零向量空间。

## 本章学习目标

基变换及其对算子矩阵的影响

算子的迹与矩阵的迹

算子的行列式与矩阵的行列式

行列式与体积

```txt
10.A 迹
```

为了研究迹和行列式，我们需要知道算子的矩阵如何随基变换而变化。因此，我们通过展开关于基变换的必要内容来开始本章。

## 基变换

关于 V 的每个基，恒等算子 $I \in { \mathcal { L } } ( V )$ 的矩阵都是对角线上为 1、其余位置为 0 的对角矩阵。我们也用符号 I 表示这个矩阵的名称，如下一定义所示。

## 10.2 定义 单位矩阵，I

假设 n 是正整数。n 乘 n 对角矩阵

$$
\left( \begin{array}{c c c} 1 & & 0 \\ & \ddots & \\ 0 & & 1 \end{array} \right)
$$

称为单位矩阵，记作 I。

注意，我们用符号 I 表示恒等算子（在所有向量空间上）和单位矩阵（所有可能的尺寸）。你应该总能从上下文判断出 I 的具体含义。例如，考虑等式 $\mathcal { M } ( I ) = I$，左边 I 表示恒等算子，右边 I 表示单位矩阵。

如果 A 是一个方阵（和通常一样，元素在 F 中），且与 I 大小相同，那么 $A I = I A = A$，你应该验证这一点。

## 10.3 定义 可逆的、逆、$A ^ { - 1 }$

方阵 A 称为可逆的，如果存在一个同样大小的方阵 B 使得 $A B = B A = I$；我们称 B 为 A 的逆，并记作 $A ^ { - 1 }$

一些数学家使用术语非奇异的，其含义与可逆的相同，以及奇异的，其含义与不可逆的相同。

与 3.54 中相同的证明表明，如果 A 是可逆方阵，那么存在唯一的矩阵 B 使得 $A B = B A = I$（因此记号 $B = A ^ { - 1 }$ 是合理的）。

在 3.C 节中，我们定义了一个向量空间到另一个向量空间的线性映射关于两个基的矩阵——第一个向量空间的一个基和第二个向量空间的另一个基。当我们研究算子（即从向量空间到自身的线性映射）时，我们几乎总是对两个向量空间使用同一个基（毕竟，所讨论的两个向量空间是相等的）。因此，我们通常只提及算子关于一个基的矩阵，并且至多显示一个基，因为我们在两种角色中使用同一个基。

下一个结果是我们使用两个不同基的少见情形之一，尽管我们处理的是从向量空间到自身的算子。它只是 3.43 的一个方便的重述（其中 U 和 W 都等于 $V )$，但现在我们更仔细地在记号中明确包含各个基。下面的结果成立，是因为我们定义矩阵乘法正是为了使它成立——见 3.43 及其前面的内容。

## 10.4 线性映射乘积的矩阵

假设 $u _ { 1 } , \ldots , u _ { n }$ 和 $\nu _ { 1 } , \ldots , \nu _ { n }$ 以及 $w _ { 1 } , \ldots , w _ { n }$ 都是 V 的基。假设 S；$T \in { \mathcal { L } } ( V )$。那么

$$
\begin{array}{l} \mathcal {M} \big (S T, (u _ {1}, \ldots , u _ {n}), (w _ {1}, \ldots , w _ {n}) \big) = \\ \mathcal {M} \big (S, (v _ {1}, \ldots , v _ {n}), (w _ {1}, \ldots , w _ {n}) \big) \mathcal {M} \big (T, (u _ {1}, \ldots , u _ {n}), (v _ {1}, \ldots , v _ {n}) \big). \end{array}
$$

下一个结果处理恒等算子 I 关于两个不同基的矩阵。注意矩阵 $\mathcal { M } \big ( I , ( u _ { 1 } , \dots , u _ { n } ) , ( \nu _ { 1 } , \dots , \nu _ { n } ) \big )$ 的第 $k ^ { \mathrm { { t h } } }$ 列由将 $u _ { k }$ 写成 $\nu _ { 1 } , \ldots , \nu _ { n }$ 的线性组合所需的标量组成

## 10.5 恒等算子关于两个基的矩阵

假设 $u _ { 1 } , \ldots , u _ { n }$ 和 $\nu _ { 1 } , \ldots , \nu _ { n }$ 是 V 的基。那么矩阵 $\mathcal { M } \big ( I , ( u _ { 1 } , \ldots , u _ { n } ) , ( \nu _ { 1 } , \ldots , \nu _ { n } ) \big )$ 和 $\mathcal { M } \big ( I , ( \nu _ { 1 } , \dots , \nu _ { n } ) , ( u _ { 1 } , \dots , u _ { n } ) \big )$ 可逆，并且互为逆矩阵。

证明 在 10.4 中，将 $w _ { j }$ 替换为 $u _ { j }$，并将 S 和 T 替换为 I，得到

$$
I = \mathcal {M} \big (I, (v _ {1}, \dots , v _ {n}), (u _ {1}, \dots , u _ {n}) \big) \mathcal {M} \big (I, (u _ {1}, \dots , u _ {n}), (v _ {1}, \dots , v _ {n}) \big).
$$

现在交换 $u ^ { \prime } \mathrm { s }$ 和 $\nu \mathbf { \bar { s } } .$ 的角色，得到

$$
I = \mathcal {M} \big (I, (u _ {1}, \dots , u _ {n}), (v _ {1}, \dots , v _ {n}) \big) \mathcal {M} \big (I, (v _ {1}, \dots , v _ {n}), (u _ {1}, \dots , u _ {n}) \big).
$$

这两个等式给出了所需的结果。

10.6 例 考虑 $\mathbf { F } ^ { 2 }$ 的基 .4; 2/; .5; 3/ 和 .1; 0/; .0; 1/。显然

$$
\mathcal {M} \Big (I, \big ((4, 2), (5, 3) \big), \big ((1, 0), (0, 1) \big) \Big) = \left( \begin{array}{c c} 4 & 5 \\ 2 & 3 \end{array} \right),
$$

因为 $I ( 4 , 2 ) = 4 ( 1 , 0 ) + 2 ( 0 , 1 )$ 和 $I ( 5 , 3 ) = 5 ( 1 , 0 ) + 3 ( 0 , 1 )$

上述矩阵的逆为

$$
\left( \begin{array}{c c} \frac {3}{2} & - \frac {5}{2} \\ - 1 & 2 \end{array} \right),
$$

正如你应该验证的。因此 10.5 蕴含

$$
\mathcal {M} \Big (I, \big ((1, 0), (0, 1) \big), \big ((4, 2), (5, 3) \big) \Big) = \left( \begin{array}{c c} \frac {3}{2} & - \frac {5}{2} \\ - 1 & 2 \end{array} \right).
$$

现在我们可以看到，当我们改变基时，$T$ 的矩阵如何变化。在下面的结果中，我们有两个不同的 V 的基。回忆记号 $\mathcal { M } \big ( T , ( u _ { 1 } , \ldots , u _ { n } ) \big )$ 是 $\mathcal { M } \big ( T , ( u _ { 1 } , \dots , u _ { n } ) , ( u _ { 1 } , \dots , u _ { n } ) \big )$ 的简写

## 10.7 基变换公式

假设 $T \in { \mathcal { L } } ( V )$ 。设 $u _ { 1 } , \ldots , u _ { n }$ 和 $\nu _ { 1 } , \ldots , \nu _ { n }$ 是 V 的基。设 $A = \mathcal { M } \big ( I , ( u _ { 1 } , \ldots , u _ { n } ) , ( \nu _ { 1 } , \ldots , \nu _ { n } ) \big )$ 。则

$$
\mathcal {M} \big (T, (u _ {1}, \dots , u _ {n}) \big) = A ^ {- 1} \mathcal {M} \big (T, (v _ {1}, \dots , v _ {n}) \big) A.
$$

证明 在 10.4 中，将 $w _ { j }$ 替换为 $u _ { j }$ 并将 S 替换为 I，得到

$$
\mathcal {M} \big (T, (u _ {1}, \dots , u _ {n}) \big) = A ^ {- 1} \mathcal {M} \big (T, (u _ {1}, \dots , u _ {n}), (v _ {1}, \dots , v _ {n}) \big), \tag {10.8}
$$

其中我们使用了 10.5。

再次使用 10.4，这次将 $w _ { j }$ 替换为 $\nu _ { j }$ 。同时将 $T$ 替换为 I 并将 $S$ 替换为 T，得到

$$
\mathcal {M} \big (T, (u _ {1}, \dots , u _ {n}), (v _ {1}, \dots , v _ {n}) \big) = \mathcal {M} \big (T, (v _ {1}, \dots , v _ {n}) \big) A.
$$

将上述方程代入 10.8 即得所需结果。

## 迹：算子与矩阵之间的联系

假设 $T ~ \in ~ { \mathcal { L } } ( V )$ 且 - 是 T 的一个特征值。令 n = dim V。回忆我们定义 $\lambda$ 的重数为广义特征空间 $G ( \lambda , T )$ 的维数（见 8.24），且该重数等于 dim null $( T - \lambda I ) ^ { n }$（见 8.11）。还回忆若 $V$ 是复向量空间，则 $T$ 的所有特征值的重数之和等于 n（见 8.26）。

在下面的定义中，特征值「按其重数重复」求和的意思是：若 $\lambda _ { 1 } , \ldots , \lambda _ { m }$ 是 $T$（或当 $V$ 是实向量空间时为 $T _ { \mathbf { C } }$）的互异特征值，其重数分别为 $d _ { 1 } , \ldots , d _ { m }$，则和为

$$
d _ {1} \lambda_ {1} + \dots + d _ {m} \lambda_ {m}.
$$

或者，如果你更愿意按每个特征值按其重数重复的方式列出特征值，那么这些特征值可记为 $\lambda _ { 1 } , \ldots , \lambda _ { n }$（其中下标 n 等于 dim V），其和为

$$
\lambda_ {1} + \dots + \lambda_ {n}.
$$

## 10.9 定义 算子的迹

假设 $T \in { \mathcal { L } } ( V )$

若 F 为 C，则 T 的迹是 T 的特征值之和，其中每个特征值按其重数重复。

- 若 $\mathbf { F } = \mathbf { R }$，则 T 的迹是 $T _ { \mathbf { C } }$ 的特征值之和，其中每个特征值按其重数重复。

T 的迹记为 trace $T .$

10.10 例 假设 $T \in \mathcal { L } ( \mathbf { C } ^ { 3 } )$ 是矩阵如下的算子：

$$
\left( \begin{array}{c c c} 3 & - 1 & - 2 \\ 3 & 2 & - 3 \\ 1 & 2 & 0 \end{array} \right).
$$

那么，T 的特征值是 1、$2 + 3 i$ 和 $2 - 3 i$，每个的重数均为 1，正如你可以验证的那样。计算特征值之和，我们得到 trace $T = 1 + ( 2 + 3 i ) + ( 2 - 3 i )$；换言之，trace $T = 5$

迹与特征多项式有密切的联系。假设 $\lambda _ { 1 } , \ldots , \lambda _ { n }$ 是 $T$（或者，若 V 是实向量空间，则是 $T _ { \mathbf { C } }$）的特征值，每个特征值按其重数重复。那么根据定义（见 8.34 和 9.21），T 的特征多项式等于

$$
(z - \lambda_ {1}) \dots (z - \lambda_ {n}).
$$

展开上面的多项式，我们可以把 T 的特征多项式写成如下形式

## 10.11

$$
z ^ {n} - (\lambda_ {1} + \dots + \lambda_ {n}) z ^ {n - 1} + \dots + (- 1) ^ {n} (\lambda_ {1} \dots \lambda_ {n}).
$$

上面的表达式立即引出以下结果。

## 10.12 迹与特征多项式

假设 $T \in { \mathcal { L } } ( V )$。令 n dim V。那么 trace T 等于 T 的特征多项式中 $z ^ { n - 1 }$ 的系数的相反数。

本节其余部分大多致力于探究如何从 $T$ 的矩阵（关于任意基）计算 trace T。

让我们从最简单的情形开始。假设 V 是复向量空间，$T \in { \mathcal { L } } ( V )$，并且我们按 8.29 选取 V 的一组基。关于这组基，T 有一个上三角矩阵，其对角线恰好包含 $T ,$ 的特征值，每个按其重数重复。因此，关于这组基，trace $T$ 等于 ${ \mathcal { M } } ( T )$ 的对角线元素之和。

同一个公式也适用于例 10.10 中迹等于 5 的算子 $T \in \mathcal { L } ( \mathbf { C } ^ { 3 } )$。在那个例子中，矩阵不是上三角形式的。然而，该例中矩阵的对角线元素之和等于 5，这正是算子 T 的迹。

此时你应当猜测：trace T 等于 T 关于任意基的矩阵的对角线元素之和。值得注意的是，这个猜测是正确的。为了证明它，我们先给出如下定义。

## 10.13 定义 矩阵的迹

方阵 A 的迹，记作 trace A，定义为 A 的对角线元素之和。

现在我们已经定义了算子的迹和方阵的迹，在两个不同的语境中使用了同一个词「迹」。除非这两个概念本质上是相同的，否则这将是不好的术语。正如我们将看到的，trace $T = \operatorname { t r a c e } \mathcal { M } \big ( T , ( \nu _ { 1 } , \dots , \nu _ { n } ) \big )$ 确实成立，其中 $\nu _ { 1 } , \ldots , \nu _ { n }$ 是 V 的任意基。证明中我们需要下面的结果。

## 10.14 AB 的迹等于 BA 的迹

如果 A 和 B 是同样大小的方阵，那么

$$
\operatorname{trace} (A B) = \operatorname{trace} (B A).
$$

证明 假设

$$
A = \left( \begin{array}{c c c} A _ {1, 1} & \ldots & A _ {1, n} \\ \vdots & & \vdots \\ A _ {n, 1} & \ldots & A _ {n, n} \end{array} \right), \quad B = \left( \begin{array}{c c c} B _ {1, 1} & \ldots & B _ {1, n} \\ \vdots & & \vdots \\ B _ {n, 1} & \ldots & B _ {n, n} \end{array} \right).
$$

AB 的对角线上的第 $j ^ { \mathrm { t h } }$ 项等于

$$
\sum_ {k = 1} ^ {n} A _ {j, k} B _ {k, j}.
$$

因此

$$
\begin{array}{l} \operatorname{trace} (A B) = \sum_ {j = 1} ^ {n} \sum_ {k = 1} ^ {n} A _ {j, k} B _ {k, j} \\ \qquad = \sum_ {k = 1} ^ {n} \sum_ {j = 1} ^ {n} B _ {k, j} A _ {j, k} \\ \qquad = \sum_ {k = 1} ^ {n} k ^ {\text {th}} \text {term on the diagonal of BA} \\ \qquad = \operatorname{trace} (B A), \end{array}
$$

正如所愿。

现在我们可以证明，算子的矩阵的对角线元素之和与计算该矩阵所依据的基无关。

## 10.15 算子的矩阵的迹不依赖于基

设 $T \in { \mathcal { L } } ( V )$。假设 $u _ { 1 } , \ldots , u _ { n }$ 和 $\nu _ { 1 } , \ldots , \nu _ { n }$ 是 V 的基。则

$$
\operatorname{trace} \mathcal {M} \bigl (T, (u _ {1}, \dots , u _ {n}) \bigr) = \operatorname{trace} \mathcal {M} \bigl (T, (v _ {1}, \dots , v _ {n}) \bigr).
$$

证明 设 $A = \mathcal { M } \big ( I , ( u _ { 1 } , \ldots , u _ { n } ) , ( \nu _ { 1 } , \ldots , \nu _ { n } ) \big )$。则

$$
\begin{array}{l} \text {trace \mathcal {M} (T,(u_{1},\ldots,u_{n})) = trace\Big(A^{-1} (\mathcal {M} (T,(v_{1},\ldots,v_{n}))A)\Big)} \\ \qquad = \text {trace\Big((\mathcal {M} (T,(v_{1},\ldots,v_{n}))A)A^{-1}\Big)} \\ \qquad = \text {trace \mathcal {M} (T,(v_{1},\ldots,v_{n}))}, \end{array}
$$

其中第一个等式来自 10.7，第二个等式由 10.14 得出。第三个等式完成了证明。

下面的结果，即本节最重要的结果，指出算子的迹等于该算子的矩阵的对角线元素之和。这个定理没有指定基，因为根据上面的结果，算子的矩阵的对角线元素之和对每一种基的选择都是相同的。

## 10.16 算子的迹等于其矩阵的迹

设 $T \in { \mathcal { L } } ( V )$。则迹 $T = \mathrm { t r a c e } \mathcal { M } ( T )$。

证明 如上所述，迹 ${ \mathcal { M } } ( T )$ 与我们在 V 中选择哪个基无关（由 10.15）。因此，要证明

$$
\operatorname{trace} T = \operatorname{trace} \mathcal {M} (T)
$$

对 V 的每个基都成立，我们只需证明上述等式对 $V .$ 的某个基成立即可。

正如我们已经讨论过的，如果 V 是复向量空间，那么按 8.29 那样选择基即可得到所需结果。如果 V 是实向量空间，那么将复情形应用于复化 $T _ { \mathbf { C } }$（它被用来定义迹 $T )$）即可得到所需结果。■

如果我们知道复向量空间上某个算子的矩阵，那么上述结果使我们能够在不求出任何特征值的情况下求出所有特征值之和，如下一例所示。

10.17 例 考虑 $\mathbf { C } ^ { 5 }$ 上的算子，其矩阵为

$$
\left( \begin{array}{c c c c c} 0 & 0 & 0 & 0 & - 3 \\ 1 & 0 & 0 & 0 & 6 \\ 0 & 1 & 0 & 0 & 0 \\ 0 & 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 1 & 0 \end{array} \right).
$$

没有人能求出这个算子的任何特征值的精确公式。然而，我们确实知道特征值之和等于 0，因为上述矩阵的对角线元素之和等于 0。

我们可以利用 10.16，通过转换到矩阵的迹的语言来给出算子迹的一些有用性质的简便证明，其中某些性质已经得到证明或者是显然的。下一个结果的证明就是这种技巧的一个例子。$S + T$ 的特征值一般不是由 S 的特征值与 T 的特征值相加得到的。因此，如果不使用 10.16，下一个结果将难以证明。

10.18 迹是可加的

设 S; $T \in { \mathcal { L } } ( V )$ 。则 trace $( S + T ) = \operatorname { t r a c e } S + \operatorname { t r a c e } T .$

证明 选取 V 的一组基。则

$$
\begin{array}{r l} \operatorname{trace} (S + T) & = \operatorname{trace} \mathcal {M} (S + T) \\ & = \operatorname{trace} \bigl (\mathcal {M} (S) + \mathcal {M} (T) \bigr) \\ & = \operatorname{trace} \mathcal {M} (S) + \operatorname{trace} \mathcal {M} (T) \\ & = \operatorname{trace} S + \operatorname{trace} T, \end{array}
$$

其中首尾两个等式再次来自 10.16；第三个等式由矩阵的迹的定义是显然的。■

我们所发展的技巧有如下奇特的推论。这个结果到无限维向量空间的推广在现代物理学中，特别是在量子理论中，具有重要的推论。

下一个结果的陈述不涉及迹，尽管其简短证明使用了迹。每当数学中出现类似这样的情况时，我们可以确信背后隐藏着一个好的定义。

10.19 恒等算子不是 ST 与 TS 之差

不存在算子 $S , T \in { \mathcal { L } } ( V )$ 使得 $S T - T S = I .$

证明 假设 S; $T \in { \mathcal { L } } ( V )$ 。选取 V 的一组基。则

$$
\begin{array}{l} \operatorname{trace} (S T - T S) = \operatorname{trace} (S T) - \operatorname{trace} (T S) \\ \qquad = \operatorname{trace} \mathcal {M} (S T) - \operatorname{trace} \mathcal {M} (T S) \\ \qquad = \operatorname{trace} \bigl (\mathcal {M} (S) \mathcal {M} (T) \bigr) - \operatorname{trace} \bigl (\mathcal {M} (T) \mathcal {M} (S) \bigr) \\ \qquad = 0, \end{array}
$$

其中第一个等号来自 10.18，第二个等号来自 10.16，第三个等号来自 3.43，第四个等号来自 10.14。显然 I 的迹等于 dim V，而它不为 0。因为 $S T - T S$ 与 I 的迹不同，所以它们不可能相等。■

## 习题 10.A

1 设 $T \in { \mathcal { L } } ( V )$ 且 $\nu _ { 1 } , \ldots , \nu _ { n }$ 是 V 的一个基。证明矩阵 $\mathcal { M } \big ( T , ( \nu _ { 1 } , \dots , \nu _ { n } ) \big )$ 可逆当且仅当 T 可逆。

2 设 A 和 B 是大小相同的方阵且 $A B \ = \ I .$ 证明 $B A = I$

3 设 $T \in { \mathcal { L } } ( V )$ 关于 V 的每个基都有相同的矩阵。证明 T 是恒等算子的标量倍。

4 设 $u _ { 1 } , \ldots , u _ { n }$ 和 $\nu _ { 1 } , \ldots , \nu _ { n }$ 是 V 的基。令 $T \in { \mathcal { L } } ( V )$ 为满足 $T \nu _ { k } = u _ { k }$ 对 $k = 1 , \ldots , n$ 成立的算子。证明

$$
\mathcal {M} \big (T, (v _ {1}, \dots , v _ {n}) \big) = \mathcal {M} \big (I, (u _ {1}, \dots , u _ {n}), (v _ {1}, \dots , v _ {n}) \big).
$$

5 设 B 是元素为复数的方阵。证明存在元素为复数的可逆方阵 A，使得 $A ^ { - 1 } B A$ 是上三角矩阵。

6 给出一个实向量空间 V 和 $T \in { \mathcal { L } } ( V )$ 的例子，使得迹 $( T ^ { 2 } ) < 0$

7 设 V 是实向量空间，$T \in { \mathcal { L } } ( V )$，且 V 有一个由 T 的特征向量组成的基。证明迹 $( T ^ { 2 } ) \geq 0$

8 设 V 是内积空间且 v；$w \in V .$ 定义 $T \in { \mathcal { L } } ( V )$ 为 $T u = \langle u , \nu \rangle w$。求 trace T 的公式。

9 设 $P \in { \mathcal { L } } ( V )$ 满足 $P ^ { 2 } = P$。证明

$$
\text { trace } P = \dim \text { range } P.
$$

10 设 V 是内积空间且 $T \in { \mathcal { L } } ( V )$。证明

$$
\operatorname{trace} T ^ {*} = \overline {{\operatorname{trace} T}}.
$$

11 设 V 是内积空间。设 $T \in { \mathcal { L } } ( V )$ 是正算子且迹 $T = 0$。证明 $T = 0$

12 设 V 是内积空间且 P；$Q \in { \mathcal { L } } ( V )$ 是正交投影。证明迹 $( P Q ) \ge 0$

13 设 $T \in \mathcal { L } ( \mathbf { C } ^ { 3 } )$ 是其矩阵为

$$
\left( \begin{array}{c c c} 5 1 & - 1 2 & - 2 1 \\ 6 0 & - 4 0 & - 2 8 \\ 5 7 & - 6 8 & 1 \end{array} \right).
$$

的算子。有人（准确地）告诉你 48 和 24 是 T 的特征值。不使用计算机也不写下任何东西，求 T 的第三个特征值。

14 设 $T \in { \mathcal { L } } ( V )$ 且 $c \in \mathbf { F }$。证明迹 $( c T ) = c$ 迹 T。

15 设 S；$T \in { \mathcal { L } } ( V )$。证明迹 $( S T ) = \operatorname { t r a c e } ( T S )$

16 证明或给出反例：若 $S , T \in { \mathcal { L } } ( V )$，则迹 $( S T ) =$。迹 S/。迹 T/。

17 设 $T \in { \mathcal { L } } ( V )$ 满足对所有 $S \in { \mathcal { L } } ( V )$ 都有 trace $( S T ) = 0$。证明 $T = 0$

18 设 V 是一个内积空间，具有标准正交基 $e _ { 1 } , \ldots , e _ { n }$ 和 $T \in { \mathcal { L } } ( V )$。证明

$$
\operatorname{trace} \left(T ^ {*} T\right) = \left\| T e _ {1} \right\| ^ {2} + \dots + \left\| T e _ {n} \right\| ^ {2}.
$$

由此得出：上述等式右边与为 V 选取哪个标准正交基 $e _ { 1 } , \ldots , e _ { n }$ 无关。

设 V 是一个内积空间。证明

$$
\langle S, T \rangle = \operatorname{trace} (S T ^ {*})
$$

在 ${ \mathcal { L } } ( V )$ 上定义了一个内积。

设 V 是一个复内积空间，且 $T ~ \in ~ { \mathcal { L } } ( V )$。设 $\lambda _ { 1 } , \ldots , \lambda _ { n }$ 是 T 的特征值，按重数重复列出。设

$$
\left( \begin{array}{c c c} A _ {1, 1} & \ldots & A _ {1, n} \\ \vdots & & \vdots \\ A _ {n, 1} & \ldots & A _ {n, n} \end{array} \right)
$$

是 T 关于 V 的某个标准正交基的矩阵。证明

$$
\left| \lambda_ {1} \right| ^ {2} + \dots + \left| \lambda_ {n} \right| ^ {2} \leq \sum_ {k = 1} ^ {n} \sum_ {j = 1} ^ {n} \left| A _ {j, k} \right| ^ {2}.
$$

21 设 V 是一个内积空间。设 $T \in { \mathcal { L } } ( V )$ 且

$$
\| T ^ {*} v \| \leq \| T v \|
$$

对每个 $\nu \in V .$ 成立。证明 T 是正规算子。

[上述习题在无限维内积空间上不成立，由此引出了所谓的亚正规算子，其理论已发展得相当完善。]

## 10.B 行列式

## 算子的行列式

现在我们准备定义算子的行列式。注意下面的定义模仿了我们定义迹时所采用的方法，用特征值的乘积代替特征值的和。

## 10.20 定义 算子的行列式，det $T$

假设 $T \in { \mathcal { L } } ( V )$ 。

若 $\mathbf { F } = \mathbf { C }$ ，则 $T$ 的行列式是 T 的特征值的乘积，其中每个特征值按其重数重复计算。

- 若 $\mathbf { F } = \mathbf { R }$ ，则 $T$ 的行列式是 $T _ { \mathbf { C } }$ 的特征值的乘积，其中每个特征值按其重数重复计算。

$T$ 的行列式记作 det $T .$

若 $\lambda _ { 1 } , \ldots , \lambda _ { m }$ 是 $T$ （或当 $V$ 是实向量空间时为 $T _ { \mathbf { C } }$ ）的互不相同的特征值，其重数分别为 $d _ { 1 } , \ldots , d _ { m }$ ，则上述定义蕴含

$$
\det T = \lambda_ {1} ^ {d _ {1}} \dots \lambda_ {m} ^ {d _ {m}}.
$$

或者，如果你更愿意把每个特征值按其重数重复列出，那么这些特征值可以记作 $\lambda _ { 1 } , \ldots , \lambda _ { n }$ （其中下标 n 等于 dim V），上述定义蕴含

$$
\det T = \lambda_ {1} \dots \lambda_ {n}.
$$

10.21 例 假设 $T \in \mathcal { L } ( \mathbf { C } ^ { 3 } )$ 是其矩阵为

$$
\left( \begin{array}{c c c} 3 & - 1 & - 2 \\ 3 & 2 & - 3 \\ 1 & 2 & 0 \end{array} \right).
$$

的算子。那么 $T$ 的特征值为 $1 , 2 + 3 i$ 和 $2 - 3 i$ ，每个的重数均为 1，这一点你可以验证。计算特征值的乘积，我们得到 det $T = 1 \cdot ( 2 + 3 i ) \cdot ( 2 - 3 i )$ ；换言之，det $T = 1 3 .$

行列式与特征多项式有密切的联系。假设 $\lambda _ { 1 } , \ldots , \lambda _ { n }$ 是 $T$ 的特征值（若 V 是实向量空间，则是 $T _ { \mathbf { C } }$ 的特征值），其中每个特征值按其重数重复出现。那么由 10.11 给出的 T 的特征多项式的表达式给出如下结果。

## 10.22 行列式与特征多项式

假设 $T \in { \mathcal { L } } ( V )$ 。令 n 为 dim V。则 det T 等于 $( - 1 ) ^ { n }$ 乘以 T 的特征多项式的常数项。

结合上述结果与 10.12，我们得到如下结果。

## 10.23 特征多项式、迹与行列式

假设 $T \in { \mathcal { L } } ( V )$ 则 T 的特征多项式可以写成

$$
z ^ {n} - (\operatorname{trace} T) z ^ {n - 1} + \dots + (- 1) ^ {n} (\det T).
$$

现在我们转向行列式的一些简单但重要的性质。稍后我们将发现如何由 T 的矩阵（关于任意基）计算 det T。

由于我们的定义，下面这个关键结果有一个简单的证明。

## 10.24 可逆等价于行列式非零

V 上的算子可逆当且仅当其行列式非零。

证明 首先假设 V 是复向量空间且 $T ~ \in ~ { \mathcal { L } } ( V )$ 算子 T 可逆当且仅当 0 不是 T 的特征值。显然这成立当且仅当 $T$ 的特征值之积不为 0。因此 $T$ 可逆当且仅当 det $T \neq 0$ ，正如所愿。

现在考虑 V 是实向量空间且 $T \in { \mathcal { L } } ( V )$ 的情形。同样，T 可逆当且仅当 0 不是 T 的特征值，而这当且仅当 0 不是 $T _ { \mathbf { C } }$ 的特征值（因为由 9.11，$T _ { \mathbf { C } }$ 与 T 有相同的实特征值）。于是我们再次看到，T 可逆当且仅当 det $T \neq 0$

有些教科书把下面的结果作为特征多项式的定义，然后把我们的特征多项式定义作为推论。

## 10.25 T 的特征多项式等于 det $( z I - T )$

设 $T \in { \mathcal { L } } ( V )$ 则 T 的特征多项式等于 $\operatorname* { d e t } ( z I - T )$

证明 首先设 V 是复向量空间。若 $\lambda , z \in \mathbf { C }$ ，则 - 是 $T$ 的特征值当且仅当 $\mathrm { i f } \ z - \lambda$ 是 $z I - T ,$ 的特征值，这可由方程

$$
- (T - \lambda I) = (z I - T) - (z - \lambda) I.
$$

看出。将此方程两边同时取 dim V 次幂，再对两边取零空间，就表明 - 作为 $T$ 的特征值的重数等于 $z - \lambda$ 作为 $z I - T .$ 的特征值的重数。

设 $\lambda _ { 1 } , \ldots , \lambda _ { n }$ 表示 $T ,$ 的按重数重复的特征值。于是对 $z \in \mathbf { C }$ ，上一段表明 $z I - T$ 的特征值为 $z - \lambda _ { 1 } , \ldots , z - \lambda _ { n }$ ，按重数重复。$z I - T$ 的行列式就是这些特征值的乘积。换句话说，

$$
\det (z I - T) = (z - \lambda_ {1}) \dots (z - \lambda_ {n}).
$$

上述等式右边按定义就是 $T ,$ 的特征多项式，从而在 V 是复向量空间时完成了证明。

现在假设 V 是实向量空间。将复情形应用于 $T _ { \mathbf { C } }$ 即得所需结果。

## 矩阵的行列式

我们的下一个任务是弄清楚如何从 T 的矩阵（关于任意基）计算 det T。让我们从最简单的情形开始。假设 V 是复向量空间，$T \in { \mathcal { L } } ( V )$，并且我们按 8.29 那样选取 V 的一个基。关于该基，T 有一个上三角矩阵，其对角线恰好包含 $T ,$ 的特征值，每个特征值按其重数重复出现。因此，det $T$ 等于 ${ \mathcal { M } } ( T )$ 关于该基的对角线元素之积。

在上一节处理迹时，我们发现，对由 8.29 给出的上三角矩阵成立的公式（迹 = 对角线元素之和）关于任意基也成立。这对行列式是否也成立？换言之，算子的行列式是否等于该算子关于任意基的矩阵的对角线元素之积？

不幸的是，行列式比迹更复杂。特别地，det $T$ 不必等于 ${ \mathcal { M } } ( T )$ 关于任意基的对角线元素之积。例如，例 10.21 中的算子行列式为 13，但其矩阵的对角线元素之积等于 0。

对于每个方阵 A，我们希望定义 $A .$ 的行列式，记作 det $A$，使得无论用哪个基来计算 ${ \mathcal { M } } ( T )$，都有 det $\boldsymbol { T } = \operatorname* { d e t } \boldsymbol { \mathcal { M } } ( \boldsymbol { T } )$。我们通过计算一些特殊算子的行列式，开始寻找矩阵行列式的正确定义。

10.26 例 设 $a _ { 1 } , \dotsc , a _ { n } \in \mathbf { F }$。令

$$
A = \left( \begin{array}{c c c c c} 0 & & & & a _ {n} \\ a _ {1} & 0 & & & \\ & a _ {2} & 0 & & \\ & & \ddots & \ddots & \\ & & & a _ {n - 1} & 0 \end{array} \right);
$$

这里矩阵的所有元素都是 0，除了右上角以及紧邻对角线下方的那条线上的元素。设 $\nu _ { 1 } , \ldots , \nu _ { n }$ 是 $V$ 的一个基，且 $T \in { \mathcal { L } } ( V )$ 满足 $\mathcal { M } ( T , ( \nu _ { 1 } , \ldots , \nu _ { n } ) ) = A$。求 $T .$ 的行列式

解 首先假设对每个 $j = 1 , \dotsc , n - 1$ 都有 $a _ { j } \neq 0$。注意列表 $\nu _ { 1 } , T \nu _ { 1 } , T ^ { 2 } \nu _ { 1 } , . . . , T ^ { n - 1 } \nu _ { 1 }$ 等于 $\nu _ { 1 } , a _ { 1 } \nu _ { 2 } , a _ { 1 } a _ { 2 } \nu _ { 3 } , \ldots , a _ { 1 } \cdots a _ { n - 1 } \nu _ { n }$

```txt
计算极小多项式通常是求特征多项式的一种有效方法，正如本例所做的那样。
```

因此 $\nu _ { 1 } , T \nu _ { 1 } , \ldots , T ^ { n - 1 } \nu _ { 1 }$ 是线性无关的（因为 $\boldsymbol { a } ^ { \prime } \boldsymbol { \mathrm { s } }$ 都非零）。所以，如果 $p$ 是次数至多为 $n - 1$ 的首一多项式，那么 $p ( T ) \nu _ { 1 } \neq 0$ 。因此 T 的极小多项式的次数不可能小于 n。

正如你应该验证的，对每个 $j$ 都有 $T ^ { n } \nu _ { j } = a _ { 1 } \cdot \cdot \cdot a _ { n } \nu _ { j }$ 。于是我们有 $T ^ { n } = a _ { 1 } \cdots a _ { n } I .$ 。因此 $z ^ { n } - a _ { 1 } \cdots a _ { n }$ 是 $T .$ 的极小多项式。因为 $n = \dim V$ 且特征多项式是极小多项式的多项式倍（9.26），这意味着 $z ^ { n } - a _ { 1 } \cdots a _ { n }$ 也是 $T .$ 的特征多项式。

因此 10.22 蕴含

$$
\det T = (- 1) ^ {n - 1} a _ {1} \dots a _ {n}.
$$

如果某个 $a _ { j }$ 等于 $0 ,$ ，那么对某个 $j$ 有 $T \nu _ { j } = 0$ ，这意味着 0 是 $T$ 的特征值，从而 det $T = 0$ 。换言之，如果某个 $a _ { j }$ 等于 0，上面的公式也成立。

因此，为了使 det $T = \operatorname* { d e t } \mathcal { M } ( T )$ ，我们必须使例 10.26 中矩阵的行列式等于 $( - 1 ) ^ { n - 1 } a _ { 1 } \cdot \cdot \cdot a _ { n }$ 。然而，我们目前还没有足够的证据来对任意方阵的行列式的恰当定义作出合理的猜测。

为了计算更复杂一类算子的行列式，我们引入排列的概念。

## 10.27 定义 排列，perm n

$( 1 , \ldots , n )$ 的一个排列是一个列表 $( m _ { 1 } , \ldots , m _ { n } )$ ，它恰好包含数字 $1 , \ldots , n$ 中的每一个一次。

- $( 1 , \ldots , n )$ 的所有排列构成的集合记为 perm n。

例如，.2; 3; 4; 5; 1/ 2 perm 5。你应当把 perm n 中的元素看作前 n 个整数的一种重排。

10.28 例 设 $a _ { 1 } , \dotsc , a _ { n } \in \mathbf { F }$ 且 $\nu _ { 1 } , \ldots , \nu _ { n }$ 是 V 的一个基。考虑一个排列 $( p _ { 1 } , \ldots , p _ { n } ) \in$ perm n，它可以按如下方式得到：把 $( 1 , \ldots , n )$ 分成若干由连续整数组成的列表，并在每个列表中把第一项移到该列表的末尾。例如，取 $n = 9 .$ ，排列

$$
(2, 3, 1, 5, 6, 7, 4, 9, 8)
$$

是由 .1; 2; 3/; .4; 5; 6; 7/; .8; 9/ 通过把每个列表的第一项移到末尾而得到的，产生 .2; 3; 1/; .5; 6; 7; 4/; .9; 8/，然后再把它们拼在一起形成上面显示的排列。

设 $T \in { \mathcal { L } } ( V )$ 是满足

$$
T v _ {k} = a _ {k} v _ {p _ {k}}
$$

（其中 $k = 1 , \ldots , n$ ）的算子。求 det T。

解 这是例 10.26 的推广，因为如果 $( p _ { 1 } , \ldots , p _ { n } )$ 是排列 $( 2 , 3 , \ldots , n , 1 )$ ，那么我们的算子 T 与例 10.26 中的算子 $T$ 相同。

关于基 $\nu _ { 1 } , \ldots , \nu _ { n }$ ，算子 $T$ 的矩阵是一个分块对角矩阵

$$
A = \left( \begin{array}{c c c} A _ {1} & & 0 \\ & \ddots & \\ 0 & & A _ {M} \end{array} \right),
$$

其中每个块都是 10.26 中矩阵形式的一个方阵。

相应地，我们可以写成 $V = V _ { 1 } \oplus \cdots \oplus V _ { M }$，其中每个 $V _ { j }$ 在 $T$ 下不变，且每个 $T | _ { V _ { j } }$ 具有 10.26 中算子的形式。因为 det $T = ( \mathrm { d e t } T | _ { V _ { 1 } } ) \cdot \cdot \cdot$ .det $T | _ { V _ { M } } )$（因为 $V _ { j }$ 中广义特征空间的维数之和等于 dim $V )$，我们有

$$
\det T = (- 1) ^ {n _ {1} - 1} \dots (- 1) ^ {n _ {M} - 1} a _ {1} \dots a _ {n},
$$

其中 $V _ { j }$ 的维数为 $n _ { j }$（相应地，每个 $A _ { j }$ 的大小为 $n _ { j } { \mathrm { - } } \mathsf { b y } { \mathrm { - } } n _ { j } )$，并且我们使用了 10.26 中的结果。

上面出现的数 $( - 1 ) ^ { n _ { 1 } - 1 } \cdots ( - 1 ) ^ { n _ { M } - 1 }$ 称为相应排列 $( p _ { 1 } , \ldots , p _ { n } )$ 的符号，记作 sign $( p _ { 1 } , \ldots , p _ { n } )$［这是一个临时定义，稍后当我们定义任意排列的符号时，我们会将其改为一个等价的定义］。

为了将其化为不依赖于特定排列 $( p _ { 1 } , \ldots , p _ { n } )$ 的形式，令 $A _ { j , k }$ 表示例 10.28 中矩阵 A 的第 $j$ 行、第 $k$ 列的元素。于是

$$
A _ {j, k} = \left\{ \begin{array}{l l} 0 & \text { if } j \neq p _ {k}; \\ a _ {k} & \text { if } j = p _ {k}. \end{array} \right.
$$

例 10.28 表明我们希望

10.29

$$
\det A = \sum_ {(m _ {1}, \dots , m _ {n}) \in \operatorname{perm} n} \left(\operatorname{sign} (m _ {1}, \dots , m _ {n})\right) A _ {m _ {1}, 1} \dots A _ {m _ {n}, n};
$$

注意，除对应于排列 $( p _ { 1 } , \ldots , p _ { n } )$ 的那一项外，其余各项均为 0［这就是为什么其他排列的符号尚未定义也无妨］。

现在我们可以猜测，对于任意方阵 A，det A 应由 10.29 定义。这将被证明是正确的。现在我们将抛开动机，开始更形式化的方法。首先我们需要定义任意排列的符号。

## 10.30 定义 排列的符号

- 排列 $( m _ { 1 } , \ldots , m _ { n } )$ 的符号定义为：若满足 $1 \leq j < k \leq n$ 且 j 在列表 $( m _ { 1 } , \ldots , m _ { n } )$ 中出现在 $k$ 之后的整数对 .j; k/ 的个数为偶数，则符号为 1；若这样的整数对的个数为奇数，则符号为 1。

- 换言之，若自然顺序被改变了偶数次，则排列的符号等于 1；若自然顺序被改变了奇数次，则符号等于 1。

## 10.31 例 排列的符号

- 在列表 .2; 1; 3; 4/ 中，满足 j < k 且 j 出现在 k 之后的唯一整数对 .j; k/ 是 .1; 2/。因此排列 .2; 1; 3; 4/ 的符号为 −1。

- 在排列 .2; 3; : : : ; n; 1/ 中，满足 j < k that appear with changed order are .1; 2/; .1; 3/; : : : ; .1; n/; because we have n 1 such pairs, the sign of this permutation equals . 1/<sup>n-1</sup> 的唯一整数对 .j; k/（注意同一量曾出现在例 10.26 中）。

下一个结果表明，交换排列中的两个元素会改变排列的符号。

## 10.32 交换排列中的两个元素

交换排列中的两个元素会使排列的符号乘以 1。

证明 假设我们有两个排列，其中第二个排列是通过交换第一个排列中的两个元素得到的。如果被交换的两个元素在第一个排列中处于自然顺序，那么在第二个排列中它们就不再处于自然顺序，反之亦然，因此（到目前为止）不处于自然顺序的数对数量的净变化为 1 或 1（都是奇数）。

考虑两个被交换元素之间的每个元素。如果一个中间元素原本相对于两个被交换元素都处于自然顺序

有些教材使用术语 signum，其含义与 sign 相同。

那么它现在相对于两个被交换元素都不处于自然顺序。类似地，如果一个中间元素原本相对于两个被交换元素都不处于自然顺序，那么它现在相对于两个被交换元素都处于自然顺序。如果一个中间元素原本相对于恰好一个被交换元素处于自然顺序，那么这一点仍然成立。因此，每个中间元素在不处于自然顺序的数对数量上的净变化为 2、2 或 0（都是偶数）。

对于所有其他元素，不处于自然顺序的数对数量没有变化。因此，不处于自然顺序的数对总数的净变化是奇数。因此，第二个排列的符号等于第一个排列的符号乘以 1。■

我们对下一个定义的动机来自 10.29。

## 10.33 定义 矩阵的行列式，det A

假设 A 是一个 n 乘 n 矩阵

$$
A = \left( \begin{array}{c c c} A _ {1, 1} & \ldots & A _ {1, n} \\ \vdots & & \vdots \\ A _ {n, 1} & \ldots & A _ {n, n} \end{array} \right).
$$

A 的行列式，记作 det A，定义为

$$
\det A = \sum_ {(m _ {1}, \dots , m _ {n}) \in \operatorname{perm} n} \left(\operatorname{sign} (m _ {1}, \dots , m _ {n})\right) A _ {m _ {1}, 1} \dots A _ {m _ {n}, n}.
$$

## 10.34 例 行列式

- 如果 A 是 1 乘 1 矩阵 $[ A _ { 1 , 1 } ]$ ，那么 det $A = A _ { 1 , 1 }$ ，因为 perm 1 只有一个元素，即 .1/，其符号为 1。

- 显然 perm 2 只有两个元素，即 .1; 2/，其符号为 1，以及 .2; 1/，其符号为 −1。因此

$$
\det \left( \begin{array}{c c} A _ {1, 1} & A _ {1, 2} \\ A _ {2, 1} & A _ {2, 2} \end{array} \right) = A _ {1, 1} A _ {2, 2} - A _ {2, 1} A _ {1, 2}.
$$

集合 perm 3 包含六个元素。一般地，perm n 包含 nŠ 个元素。注意 nŠ 随 n 增大而迅速变大。

为确保你理解这一过程，你现在应当仅使用上面给出的定义，求出任意 3 乘 3 矩阵的行列式公式。

10.35 例 计算上三角矩阵的行列式

$$
A = \left( \begin{array}{c c c} A _ {1, 1} & & * \\ & \ddots & \\ 0 & & A _ {n, n} \end{array} \right).
$$

解 排列 $( 1 , 2 , \ldots , n )$ 的符号为 1，因此在 10.33 中定义 det A 的和式中贡献一项 $A _ { 1 , 1 } \cdots A _ { n , n }$ 。任何其他排列 $( m _ { 1 } , \ldots , m _ { n } ) \in$ perm n 至少包含一个满足 $m _ { j } > j$ 的条目 $m _ { j }$ ，这意味着 $A _ { m _ { j } , j } = 0$ （因为 A 是上三角的）。因此 10.33 的和式中所有其他项都不作贡献。

因此 det $A = A _ { 1 , 1 } \cdots A _ { n , n }$ 。换言之，上三角矩阵的行列式等于其对角元素的乘积。

设 V 是复向量空间，$T \in { \mathcal { L } } ( V )$，并且我们如 8.29 中那样选取 V 的一组基。关于这组基，$T$ 有上三角矩阵，且该矩阵的对角线恰好包含 $T ,$ 的特征值，每个特征值按其重数重复出现。于是例 10.35 告诉我们 det $T = \operatorname* { d e t } \mathcal { M } ( T )$，其中矩阵是关于这组基的。

我们的目标是证明对 $V ,$ 的每一组基（而不仅仅是 8.29 中的那组基）都有 det $T = \operatorname* { d e t } \mathcal { M } ( T )$。为此，我们需要建立矩阵行列式的一些性质。下面的结果是我们所需要的第一个性质。

## 10.36 交换矩阵中的两列

设 A 是方阵，B 是由 A 交换两列得到的矩阵。则

$$
\det A = - \det B.
$$

证明 考虑 10.33 中定义 det A 的和式，以及定义 det B 的相应和式。两个和式中出现同样的 $\boldsymbol { A } _ { j , \boldsymbol { k } } \mathrm { \tilde { \Sigma } }$ 的乘积，尽管它们对应于不同的排列。在计算 det B 时，与给定的 $\boldsymbol { A } _ { j , \boldsymbol { k } } \mathrm { \tilde { s } }$ 乘积相对应的排列，是由计算 det A 时相应的排列交换两个元素得到的，因此排列的符号乘以 1（见 10.32）。于是我们得到 det $A = - \operatorname* { d e t } B$ ■

若 $T \in { \mathcal { L } } ( V )$ 且 T 的矩阵（关于某个基）有两列相等，则 $T$ 不是单射的，因此 det $T = 0$。尽管这一评述使下一个结果显得可信，但它不能用于证明中，因为我们尚不知道 det $T = \operatorname* { d e t } \mathcal { M } ( T )$ 对每一种基的选择都成立。

## 10.37 有两列相等的矩阵

若 A 是有两列相等的方阵，则 det $A = 0$

证明 设 A 是有两列相等的方阵。交换 A 的两列相等列得到原矩阵 A。因此由 10.36（取 $B = A )$），我们有

$$
\det A = - \det A,
$$

这意味着 det $A = 0$

回忆 3.44，若 A 是 n 行 n 列的矩阵

$$
A = \left( \begin{array}{c c c} A _ {1, 1} & \ldots & A _ {1, n} \\ \vdots & & \vdots \\ A _ {n, 1} & \ldots & A _ {n, n} \end{array} \right),
$$

则我们可以把 A 的第 $k ^ { \mathrm { { t h } } }$ 列看作一个 n 行 1 列的矩阵，记作 $A _ { \cdot , k }$：

$$
A _ {., k} = \left( \begin{array}{c} A _ {1, k} \\ \vdots \\ A _ {n, k} \end{array} \right).
$$

有些书把行列式定义为定义在方阵上的函数，它作为每一列的函数分别是线性的，并且满足 10.38 和 det I 1。证明这样的函数存在且唯一需要相当多的工作。

注意，$A _ { j , k }$ 带有两个下标，表示 A 的一个元素；而 $A _ { \cdot , k }$ 带有一个点作为占位符和一个下标，表示 A 的一列。这种记号使我们能够把 A 写成形式

$$
( \begin{array}{c c c} A _ {., 1} & \ldots & A _ {., n} \end{array} ),
$$

这将很有用。

下一个结果表明，矩阵列的排列会使行列式乘以该排列的符号因子。

## 10.38 矩阵列的排列

假设 $A = \left( \begin{array} { l l l } { A . , 1 } & { \ldots } & { A . , n } \end{array} \right)$ 是一个 n 乘 n 矩阵，$( m _ { 1 } , \ldots , m _ { n } )$ 是一个排列。那么

$$
\det (A _ {\cdot , m _ {1}} \dots A _ {\cdot , m _ {n}}) = (\operatorname{sign} (m _ {1}, \dots , m _ {n})) \det A.
$$

证明 我们可以通过一系列步骤将矩阵 $\left( \begin{array} { l l l } { A . , . m _ { 1 } } & { \ldots } & { A . , . m _ { n } } \end{array} \right)$ 变换为 A。在每一步中，我们交换两列，从而将行列式乘以 1（见 10.36）。所需步骤数等于通过每一步交换两个元素将排列 $( m _ { 1 } , \ldots , m _ { n } )$ 变换为排列 $( 1 , \ldots , n )$ 所需的步骤数。注意到若 $( m _ { 1 } , \ldots , m _ { n } )$ 的符号为 1，则此类步骤数为偶数；若 $( m _ { 1 } , \ldots , m _ { n } )$ 的符号为 1，则为奇数（这由 10.32 以及排列 $( 1 , \ldots , n )$ 的符号为 1 这一观察得出），证明即完成。

下一个关于行列式的结果也将有用。

## 10.39 行列式是每一列的线性函数

假设 k；n 是正整数，且 $1 \leq k \leq n$。固定 n 乘 1 矩阵 $A \cdot , _ { 1 } , \ldots , A \cdot , _ { n }$，但 $A _ { \cdot , k }$ 除外。那么将 n 乘 1 列向量 $A _ { \cdot , k }$ 映为

$$
\det (A _ {., 1} \dots A _ {., k} \dots A _ {., n})
$$

的函数是从元素在 F 中的 n 乘 1 矩阵构成的向量空间到 F 的线性映射。

证明 线性性容易由 10.33 推出，其中和式中的每一项恰好包含 A 的 $k ^ { \mathrm { { t h } } }$ 列中的一个元素。■

现在我们已经准备好证明关于方阵行列式的一个关键性质。这个性质将使我们能够把一个算子的行列式与其

下面的结果最早由法国数学家 Jacques Binet 和 Augustin-Louis Cauchy 于 1812 年证明。

矩阵的行列式联系起来。注意，这个证明比关于迹的相应结果的证明（见 10.14）要复杂得多。

## 10.40 行列式是乘性的

假设 A 和 B 是同样大小的方阵。那么

$$
\det (A B) = \det (B A) = (\det A) (\det B).
$$

证明 记 $A = \left( \begin{array} { l l l } { A . , } & { \ . \cdot } & { A . , n } \end{array} \right)$，其中每个 $A _ { \cdot , k }$ 是 A 的一个 n×1 列。又记

$$
B = \left( \begin{array}{c c c} B _ {1, 1} & \ldots & B _ {1, n} \\ \vdots & & \vdots \\ B _ {n, 1} & \ldots & B _ {n, n} \end{array} \right) = ( \begin{array}{c c c} B _ {\cdot , 1} & \ldots & B _ {\cdot , n} \end{array} ),
$$

其中每个 $B _ { \cdot , k }$ 是 B 的一个 n×1 列。令 $e _ { k }$ 表示在第 $k ^ { \mathrm { { t h } } }$ 行为 1、其余位置为 0 的 n×1 矩阵。注意 $A e _ { k } = A . _ { , k }$ 和 $B { e } _ { k } = B _ { \cdot , k }$。此外，$\begin{array} { r } { B _ { \cdot , k } = \sum _ { m = 1 } ^ { n } B _ { m , k } e _ { m } } \end{array}$

首先我们将证明 det $( A B ) = ( \operatorname * { d e t } A ) ( \operatorname * { d e t } B )$。正如我们之前所观察到的（见 3.49），矩阵乘法的定义容易推出 $A B = ( \ A B . , . . . . . . . . . . . . . . .$。因此

$$
\begin{array}{l} \det (A B) = \det (A B _ {\cdot , 1} \dots A B _ {\cdot , n}) \\ \qquad = \det (A (\sum_ {m _ {1} = 1} ^ {n} B _ {m _ {1}, 1} e _ {m _ {1}}) \dots A (\sum_ {m _ {n} = 1} ^ {n} B _ {m _ {n}, n} e _ {m _ {n}})) \\ \qquad = \det (\sum_ {m _ {1} = 1} ^ {n} B _ {m _ {1}, 1} A e _ {m _ {1}} \dots \sum_ {m _ {n} = 1} ^ {n} B _ {m _ {n}, n} A e _ {m _ {n}}) \\ \qquad = \sum_ {m _ {1} = 1} ^ {n} \dots \sum_ {m _ {n} = 1} ^ {n} B _ {m _ {1}, 1} \dots B _ {m _ {n}, n} \det (A e _ {m _ {1}} \dots A e _ {m _ {n}}), \end{array}
$$

其中最后一个等式来自将行列式作为单列函数的线性性反复应用（10.39）。在上面的最后一个求和中，所有满足对某个 $j \neq k$ 有 $m _ { j } = m _ { k }$ 的项都可以忽略，因为具有两列相同的矩阵的行列式为 0（由 10.37）。因此，我们不必对所有 $m _ { 1 } , \ldots , m _ { n }$ 求和（其中每个 $m _ { j }$ 取值于 $1 , \ldots , n$），而只需对排列求和，其中 $m _ { j } \mathbf { \bar { s } }$ 取互不相同的值。换言之，

$$
\begin{array}{l} \det (A B) = \sum_ {(m _ {1}, \dots , m _ {n}) \in \operatorname{perm} n} B _ {m _ {1}, 1} \dots B _ {m _ {n}, n} \det (A e _ {m _ {1}} \dots A e _ {m _ {n}}) \\ = \sum_ {(m _ {1}, \dots , m _ {n}) \in \operatorname{perm} n} B _ {m _ {1}, 1} \dots B _ {m _ {n}, n} (\operatorname{sign} (m _ {1}, \dots , m _ {n})) \det A \\ = (\det A) \sum_ {(m _ {1}, \dots , m _ {n}) \in \operatorname{perm} n} (\operatorname{sign} (m _ {1}, \dots , m _ {n})) B _ {m _ {1}, 1} \dots B _ {m _ {n}, n} \\ = (\det A) (\det B), \end{array}
$$

其中第二个等式来自 10.38。

在上面那段中，我们证明了 de $( A B ) = ( \operatorname* { d e t } A ) ( \operatorname* { d e t } B )$ 。交换 A 和 B 的角色，我们有 $\operatorname* { d e t } ( B A ) = ( \operatorname* { d e t } B ) ( \operatorname* { d e t } A )$ 。最后一个等式可以改写为 det $( B A ) = ( \operatorname* { d e t } A ) ( \operatorname* { d e t } B )$ ，从而完成证明。

注意下一个结果的证明与关于迹的类似结果的证明（见 10.15）的相似性。

现在我们可以证明，算子的矩阵的行列式与计算该矩阵所依据的基无关。

## 10.41 算子的矩阵的行列式与基无关

设 $T \in { \mathcal { L } } ( V )$ 。假设 $u _ { 1 } , \ldots , u _ { n }$ 和 $\nu _ { 1 } , \ldots , \nu _ { n }$ 是 V 的基。则

$$
\det \mathcal {M} \big (T, (u _ {1}, \dots , u _ {n}) \big) = \det \mathcal {M} \big (T, (v _ {1}, \dots , v _ {n}) \big).
$$

证明 设 $A = \mathcal { M } \big ( I , ( u _ { 1 } , \ldots , u _ { n } ) , ( \nu _ { 1 } , \ldots , \nu _ { n } ) \big )$ 。则

$$
\begin{array}{l} \det \mathcal {M} \big (T, (u _ {1}, \ldots , u _ {n}) \big) = \det \Big (A ^ {- 1} \big (\mathcal {M} \big (T, (v _ {1}, \ldots , v _ {n}) \big) A \big) \Big) \\ \qquad = \det \Big (\big (\mathcal {M} \big (T, (v _ {1}, \ldots , v _ {n}) \big) A \big) A ^ {- 1} \Big) \\ \qquad = \det \mathcal {M} \big (T, (v _ {1}, \ldots , v _ {n}) \big), \end{array}
$$

其中第一个等式由 10.7 得出，第二个等式由 10.40 得出。第三个等式完成证明。■

下面的结果说明，算子的行列式等于该算子的矩阵的行列式。这个定理没有指定基，因为根据上面的结果，算子的矩阵的行列式对任意选择的基都是相同的。

10.42 算子的行列式等于其矩阵的行列式

设 $T \in { \mathcal { L } } ( V )$。则 det $T = \operatorname* { d e t } \mathcal { M } ( T )$

证明 如上所述，10.41 表明 det ${ \mathcal { M } } ( T )$ 与 V 的基的选择无关。因此，要证明对 V 的每个基都有 det $T = \operatorname* { d e t } \mathcal { M } ( T )$，我们只需证明该结果对 V 的某个基成立即可。

正如我们已经讨论过的，如果 V 是复向量空间，那么按 8.29 选取 V 的一个基即可得到所需结果。如果 V 是实向量空间，那么将复情形应用于复化 $T _ { \mathbf { C } }$（它用于定义 det T）即可得到所需结果。■

如果我们知道复向量空间上某个算子的矩阵，那么上面的结果使我们能够在不求出任何特征值的情况下求出所有特征值的乘积。

10.43 例 设 $T$ 是 $\mathbf { C } ^ { 5 }$ 上的算子，其矩阵为

$$
\left( \begin{array}{c c c c c} 0 & 0 & 0 & 0 & - 3 \\ 1 & 0 & 0 & 0 & 6 \\ 0 & 1 & 0 & 0 & 0 \\ 0 & 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 1 & 0 \end{array} \right).
$$

没有人知道这个算子的任何特征值的精确公式。然而，我们确实知道其特征值的乘积等于 3，因为上面矩阵的行列式等于 3。

我们可以利用 10.42，通过转换到矩阵行列式的语言来给出关于算子行列式的一些有用性质的简单证明，其中某些性质已经得到证明或者是显然的。我们在下一个结果中执行这一过程。

## 10.44 行列式是乘性的

假设 S; $T \in { \mathcal { L } } ( V )$ 。则

$$
\det (S T) = \det (T S) = (\det S) (\det T).
$$

证明 选取 V 的一组基。则

$$
\begin{array}{r l} \det (S T) & = \det \mathcal {M} (S T) \\ & = \det \bigl (\mathcal {M} (S) \mathcal {M} (T) \bigr) \\ & = \bigl (\det \mathcal {M} (S) \bigr) \bigl (\det \mathcal {M} (T) \bigr) \\ & = (\det S) (\det T), \end{array}
$$

其中第一个和最后一个等式来自 10.42，第三个等式来自 10.40。

在上面的段落中，我们证明了 de $( S T ) = ( \operatorname * { d e t } S ) ( \operatorname * { d e t } T )$ 。交换 S 和 T 的角色，我们有 det $( T S ) = ( \operatorname * { d e t } T ) ( \operatorname * { d e t } S )$ 。由于 F 中元素的乘法是可交换的，最后一个等式可以改写为 det $( T S ) = ( \operatorname * { d e t } S ) ( \operatorname * { d e t } T )$ ，从而完成证明。■

## 行列式的符号

我们在引入行列式之前已经证明了线性代数的基本结果，而将行列式放在这最后一章。尽管行列式作为研究工具在更高级的学科中有其价值，但它们在基础线性代数中作用甚微（当这门学科被正确地讲授时）。

大多数应用数学家都同意，在严肃的数值计算中应当很少使用行列式。

行列式在本科数学中确实有一个重要应用，即计算某些体积和积分。在本小节中，我们解释实向量空间上

行列式符号的含义。然后在最后一个小节中，我们将利用所学的线性代数来阐明行列式与这些应用之间的联系。因此，我们将处理分析学中使用线性代数的一部分内容。

我们将从一些纯线性代数的结果开始，这些结果在研究体积时也会有用。我们的设定将是内积空间。回忆一下，内积空间上的等距同构是保持范数的算子。下一个结果表明，每个等距同构的行列式的绝对值为 1。

## 10.45 等距同构的行列式绝对值为 1

假设 $S \in { \mathcal { L } } ( V )$ 是内积空间 V 上的等距同构。则 jdet $S | = 1$

证明 首先考虑 V 是复内积空间的情形。此时 S 的所有特征值的绝对值均为 1（见 7.43 的证明）。因此，S 的特征值之积（计重数）的绝对值为 1。换言之，jdet $S | = 1$，正如所愿。

现在假设 V 是实内积空间。我们在此情形下给出两种不同的证明。

证明 1：关于复化 $V _ { \mathbf { C } }$ 上由 9.B 节习题 3 给出的内积，容易看出 $S _ { \mathbf { C } }$ 是 $V _ { \mathbf { C } }$ 上的等距同构。因此由已经完成的复情形，我们有 jdet $S _ { \mathbf { C } } | = 1$。根据实向量空间上行列式的定义，我们有 det $S = \operatorname* { d e t } S _ { \mathbf { C } }$，从而 jdet $S | = 1$，完成证明。

证明 2：由 9.36，存在 V 的一个标准正交基，使得 ${ \mathcal { M } } ( S )$ 关于该基是分块对角矩阵，其中对角线上的每个块要么是包含 1 $\mathrm { o r } - 1$ 的 1×1 矩阵，要么是形如

$$
\left( \begin{array}{c c} \cos \theta & - \sin \theta \\ \sin \theta & \cos \theta \end{array} \right),
$$

的 2×2 矩阵，其中 $\theta \in ( 0 , \pi )$。注意，上述形式的每个 2×2 矩阵的行列式都等于 1（因为 $\cos ^ { 2 } \theta + \sin ^ { 2 } \theta = 1 )$）。因此，$S$ 的行列式（它是各块行列式的乘积，见习题 6）是 $1 \mathrm { { } } \mathrm { { } } \mathrm { { s } }$ 与 $- 1 \ ' _ { \mathrm { s } }$ 的乘积。于是，jdet $S | = 1$，正如所要求的那样。■

实谱定理 7.29 指出，实内积空间上的自伴算子 $T$ 有一个由特征向量组成的标准正交基。关于这样的基，每个特征值在 ${ \mathcal { M } } ( T )$ 的对角线上出现的次数就是它的重数。因此，det $T$ 等于其特征值的乘积，按重数计算（当然，这对复向量空间上的每个算子都成立，无论是否自伴）。

回忆一下，如果 V 是内积空间且 $T \in { \mathcal { L } } ( V )$，那么 $T ^ { * } T$ 是正算子，因而有唯一的正平方根，记作 $\sqrt { T ^ { * } T }$（见 7.35 和 7.36）。因为 $\sqrt { T ^ { * } T }$ 是正的，所以它的所有特征值都非负（同样见 7.35），因此 det $\sqrt { T ^ { * } T } \geq 0$。这些考虑在下一个例子中起作用。

10.46 例 设 V 是实内积空间，且 $T \in { \mathcal { L } } ( V )$ 可逆（因此 det T 要么为正，要么为负）。赋予 det T 的符号一个几何意义。

解 首先考虑一个等距同构 $S \in { \mathcal { L } } ( V )$ 。由 10.45，S 的行列式等于 1 或 1。注意

$$
\{v \in V: S v = - v \}
$$

```txt
我们并没有正式定义「反转方向」这个说法，因为这些评论只是为了帮助直观理解。
```

是特征空间 $E ( - 1 , S )$ 。从几何上考虑，我们可以说这是 S 反转方向的子空间。考察 10.45 的证明 2 可知，如果这个子空间具有偶维数，则 det $S ~ = ~ 1$；如果这个子空间具有奇维数，则 det $S ~ = ~ - 1$。

回到我们任意的可逆算子 $T \in { \mathcal { L } } ( V )$ ，由极分解（7.45），存在一个等距同构 $S \in { \mathcal { L } } ( V )$ 使得

$$
T = S \sqrt {T ^ {*} T}.
$$

现在 10.44 告诉我们

$$
\det T = (\det S) (\det \sqrt {T ^ {*} T}).
$$

本例之前的评注指出 det $\sqrt { T ^ { * } T } \geq 0$ 。因此 det T 是正还是负取决于 det S 是正还是负。正如我们在上一段中所看到的，这取决于 S 反转方向的子空间的维数是偶数还是奇数。

由于 T 是 S 与一个从不反转方向的算子（即 $\sqrt { T ^ { * } T } )$ ）的乘积，我们可以合理地说，det $T$ 是正还是负取决于 T 反转向量的次数是偶数还是奇数。

## 体积

下一个结果将是我们研究体积的关键工具。回忆一下，我们在例 10.46 之前的评注中指出 det $\sqrt { T ^ { * } T } \geq 0$

10.47 |det T| = det <sup>p</sup>TT

假设 V 是内积空间且 $T \in { \mathcal { L } } ( V )$。那么

$$
| \det T | = \det \sqrt {T ^ {*} T}.
$$

证明

由极分解（7.45），存在一个等距同构 $S ~ \in ~ { \mathcal { L } } ( V )$ 使得

$$
T = S \sqrt {T ^ {*} T}.
$$

因此

$$
\begin{array}{c} | \det T | = | \det S | \det \sqrt {T ^ {*} T} \\ = \det \sqrt {T ^ {*} T}, \end{array}
$$

其中第一个等式由 10.44 得出，第二个等式由 10.45 得出。本结果的另一个证明在习题 8 中给出提示。

现在我们转向 $\mathbf { R } ^ { n }$ 中体积的问题。在本小节的剩余部分，固定一个正整数 n。我们将只考虑实内积空间 $\mathbf { R } ^ { n }$，并赋予其标准内积。

我们希望给 $\mathbf { R } ^ { n }$ 的每个子集 $\Omega$ 指定其 n 维体积（当 $n = 2$ 时，这通常称为面积而不是体积）。我们从盒子开始，对盒子的体积我们有良好的直观概念。

## 10.48 定义 盒子

$\mathbf { R } ^ { n }$ 中的盒子是形如

$$
\{(y _ {1}, \dots , y _ {n}) \in \mathbf {R} ^ {n}: x _ {j} <   y _ {j} <   x _ {j} + r _ {j} \text {   for   } j = 1, \dots , n \},
$$

的集合，其中 $r _ { 1 } , \ldots , r _ { n }$ 是正数且 $( x _ { 1 } , \ldots , x _ { n } ) \in \mathbf { R } ^ { n }$。数 $r _ { 1 } , \ldots , r _ { n }$ 称为盒子的边长。

你应该验证：当 $n = 2 .$ 时，盒子是边平行于坐标轴的矩形；当 $n = 3$ 时，盒子是边平行于坐标轴的熟悉的 3 维盒子。

下一个定义符合我们对体积的直观概念，因为我们把盒子的体积定义为盒子各边长的乘积。

## 10.49 定义 盒子的体积

$\mathbf { R } ^ { n }$ 中边长为 $r _ { 1 } , \ldots , r _ { n }$ 的盒子 B 的体积定义为 $r _ { 1 } \cdots r _ { n }$，记作 volume B。

```txt
熟悉外测度的读者会认出这里的概念。
```

为了定义任意集合 $\Omega \subset \mathbf { R } ^ { n }$ 的体积，其思路是把 $\Omega$ 写成许多小盒子之并的子集，然后把这些小盒子的体积相加

盒子。当我们用一些小盒子的并集更精确地逼近 $\Omega$ 时，我们得到对体积更好的估计。

## 10.50 定义 体积

假设 $\Omega \subset \mathbf { R } ^ { n }$。那么 $\Omega$ 的体积，记作 volume $\Omega$，定义为

$$
\text { volume } B _ {1} + \text { volume } B _ {2} + \dots ,
$$

的下确界，其中下确界取遍所有满足其并集包含 的 $\mathbf { R } ^ { n }$ 中的盒子序列 $B _ { 1 } , B _ { 2 } , \ldots$。

我们只使用直观的体积概念。本书的目的是理解线性代数，而体积的概念属于分析学（尽管体积与行列式密切相关，我们很快就会看到）。因此，在本节的其余部分，我们将依赖直观的体积概念，而不是严格的展开，尽管在接下来的线性代数部分中我们将保持一贯的严格性。这里关于体积所说的一切，如果加以适当的解释都是正确的——这里使用的直观方法可以通过分析学的工具转化为适当的正确定义、正确陈述和正确证明。

## 10.51 记号 T. /

对于定义在集合 上的函数 T，定义 $T ( \Omega )$ 为

$$
T (\Omega) = \{T x: x \in \Omega \}.
$$

对于 $T \in \mathcal { L } ( \mathbf { R } ^ { n } )$ 和 $\Omega \subset \mathbf { R } ^ { n }$，我们寻求用 $T$ 和体积 $\Omega$ 表示体积 $T ( \Omega )$ 的公式。我们首先考察正算子。

## 10.52 正算子将体积改变行列式倍

假设 $T \in { \mathcal { L } } ( \mathbf { R } ^ { n } )$ 是正算子且 $\Omega \subset \mathbf { R } ^ { n }$。则

$$
\text { volume } T (\Omega) = (\det T) (\text { volume } \Omega).
$$

证明 为了体会这个结果为何成立，首先考虑特殊情形，其中 $\lambda _ { 1 } , \ldots , \lambda _ { n }$ 是正数且 $T \in { \mathcal { L } } ( \mathbf { R } ^ { n } )$ 由下式定义

$$
T (x _ {1}, \ldots , x _ {n}) = (\lambda_ {1} x _ {1}, \ldots , \lambda_ {n} x _ {n}).
$$

该算子将 $j ^ { \mathrm { t h } }$ 标准基向量拉伸 $\lambda _ { j }$ 倍。如果 B 是 $\mathbf { R } ^ { n }$ 中边长为 $r _ { 1 } , \ldots , r _ { n }$ 的盒子，那么 $T ( B )$ 是 $\mathbf { R } ^ { n }$ 中边长为 $\lambda _ { 1 } r , \ldots , \lambda _ { n } r$ 的盒子。因此盒子 $T ( B )$ 的体积为 $\lambda _ { 1 } \cdots \lambda _ { n } r _ { 1 } \cdots r _ { n }$，而盒子 $\Omega$ 的体积为 $r _ { 1 } \cdots r _ { n }$。注意 det $T = \lambda _ { 1 } \cdots \lambda _ { n }$。于是

$$
\text { volume } T (B) = (\det T) (\text { volume } B)
$$

对 $\mathbf { R } ^ { n }$ 中的每个盒子 B 成立。由于 $\Omega$ 的体积可由盒子体积之和逼近，这意味着体积 $T ( \Omega ) = ( \operatorname * { d e t } T )$ .volume /.

现在考虑任意正算子 $T \in \mathcal { L } ( \mathbf { R } ^ { n } )$。由实谱定理（7.29），存在 $\mathbf { R } ^ { n }$ 的一个标准正交基 $e _ { 1 } , \ldots , e _ { n }$ 以及非负数 $\lambda _ { 1 } , \ldots , \lambda _ { n }$，使得 $T e _ { j } = \lambda _ { j } e _ { j }$ 对 $j = 1 , \dotsc , n$ 成立。在 $e _ { 1 } , \ldots , e _ { n }$ 是 $\mathbf { R } ^ { n }$ 的标准基的特殊情形下，该算子与上面段落中定义的算子相同。对于任意的标准正交基 $e _ { 1 } , \ldots , e _ { n }$，该算子的行为与上面段落中的算子相同——它把标准正交基中的 $j ^ { \mathrm { t h } }$ 基向量拉伸一个因子 $\lambda _ { j }$。你关于体积的直觉应当会使你相信，体积相对于每个标准正交基的行为是相同的。这种直觉，以及上面段落的特殊情形，应当会使你相信 $T$ 将体积乘以因子 $\lambda _ { 1 } \cdots \lambda _ { n }$，而这又等于 det $T .$ ■

我们的下一个工具是下面的结果，它表明等距同构不改变体积。

## 10.53 等距同构不改变体积

假设 $S \in { \mathcal { L } } ( \mathbf { R } ^ { n } )$ 是等距同构且 $\Omega \subset \mathbf { R } ^ { n }$。则

$$
\text { volume } S (\Omega) = \text { volume } \Omega .
$$

证明 对 $x , y \in \mathbf { R } ^ { n }$，我们有

$$
\begin{array}{c} \| S x - S y \| = \| S (x - y) \| \\ = \| x - y \|. \end{array}
$$

换言之，S 不改变点之间的距离。仅凭这一性质或许就足以使你相信 S 不改变体积。

然而，如果你需要更有力的说服，请考虑 9.36 给出的实内积空间上等距同构的完整描述。根据 9.36，S 可以分解成若干部分，每一部分要么是某个子空间上的恒等映射（这显然不改变体积），要么是某个子空间上的乘以 1（这显然也不改变体积），要么是 2 维子空间上的旋转（这同样不改变体积）。或者利用 9.36 并结合 9.B 节习题 7，把 S 写成若干个算子的乘积，其中每个算子都不改变体积。无论哪种方式，你都应该相信 S 不改变体积。■

现在我们可以证明算子 $T \in { \mathcal { L } } ( \mathbf { R } ^ { n } )$ 改变体积的因子为 jdet Tj。注意极分解在这个证明中的巨大重要性。

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
10.54 T 改变体积的因子为 $|\det T|$
设 $T \in \mathcal{L}(\mathbf{R}^{n})$ 且 $\Omega \subset R^{n}$。则
体积 $T(\Omega) = |\det T|$（体积 $\Omega$）。
</div>

证明 由极分解（7.45），存在等距同构 $S \in { \mathcal { L } } ( V )$ 使得

$$
T = S \sqrt {T ^ {*} T}.
$$

如果 $\Omega \subset \mathbf { R } ^ { n }$，则 $T ( \Omega ) = S \left( \sqrt { T ^ { * } T } ( \Omega ) \right)$。因此

$$
\begin{array}{r l} \text {volume} T (\Omega) & = \text {volume} S \big (\sqrt {T ^ {*} T} (\Omega) \big) \\ & = \text {volume} \sqrt {T ^ {*} T} (\Omega) \\ & = (\det \sqrt {T ^ {*} T}) (\text {volume} \Omega) \\ & = | \det T | (\text {volume} \Omega), \end{array}
$$

其中第二个等号成立是因为等距同构 S 不改变体积（由 10.53），第三个等号由 10.52 成立（应用于正算子 $\sqrt { T ^ { * } T } )$），第四个等号由 10.47 成立。■

我们刚刚证明的结果导致行列式出现在多变量积分变量替换公式中。为了描述这一点，我们仍将采用粗略而直观的方式。

在本书中，我们遇到的几乎所有函数都是线性的。因此请注意，下面内容中的函数 f 和 $\sigma$ 并不假定为线性的。

下一个定义旨在传达积分的概念；它并非一个严格的定义。

## 10.55 定义 积分，$\textstyle \int _ { \Omega } f$

如果 $\Omega \subset \mathbf { R } ^ { n }$ 且 $f$ 是 $\Omega$ 上的实值函数，那么 $f$ 在 $\Omega$ 上的积分，记作 $\textstyle \int _ { \Omega } f \operatorname { o r } \int _ { \Omega } f ( x ) d x$ ，定义为把 $\Omega$ 分成足够小的块 R，使得 $f$ 在每一块上几乎为常数。在每一块上，把 $f$ 的（几乎为常数的）值乘以该块的体积，然后把所有块的这些数加起来，得到积分的一个近似值，当 R 被分成更细的块时，这个近似值会变得更精确。

实际上，上面定义中的 $\Omega$ 需要是一个合理的集合（例如开集或可测集），而 $f$ 需要是一个合理的函数（例如连续函数或可测函数），但我们不会纠结于这些技术细节。另外，注意 $\textstyle \int _ { \Omega } f ( x )$ dx 中的 x 是一个哑变量，R 可以用任何其他符号替换。

现在我们定义可微与导数的概念。注意在此语境下，导数是一个算子，而不是一元微积分中那样的数。下面定义中 $T$ 的唯一性留作习题 9。

## 10.56 定义 可微、导数、$\sigma ^ { \prime } ( x )$

设 $\Omega$ 是 $\mathbf { R } ^ { n }$ 的开子集，$\sigma$ 是从 $\Omega$ 到 $\mathbf { R } ^ { n }$ 的函数。对 $x \in \Omega$，若存在算子 $T \in { \mathcal { L } } ( \mathbf { R } ^ { n } )$ 使得

$$
\lim _ {y \to 0} \frac {\| \sigma (x + y) - \sigma (x) - T y \|}{\| y \|} = 0.
$$

则称函数 $\sigma$ 在 x 处可微。若 $\sigma$ 在 x 处可微，则满足上式的唯一算子 $T \in { \mathcal { L } } ( \mathbf { R } ^ { n } )$ 称为 $\sigma$ 在 x 处的导数，记作 $\sigma ^ { \prime } ( x )$

$I f n = 1$，则上述定义意义下的导数就是 R 上乘以一元微积分通常意义下的导数的算子。

导数的思想是：当 x 固定且 $\| y \|$ 很小时，

$$
\sigma (x + y) \approx \sigma (x) + \bigl (\sigma^ {\prime} (x) \bigr) (y);
$$

因为 $\boldsymbol { \sigma } ^ { \prime } ( \boldsymbol { x } ) \ \in \ \mathcal { L } ( \mathbf { R } ^ { n } )$，这是合理的。

设 $\Omega$ 是 $\mathbf { R } ^ { n }$ 的开子集，$\sigma$ 是从 $\Omega$ 到 $\mathbf { R } ^ { n }$ 的函数。我们可以写

$$
\sigma (x) = \bigl (\sigma_ {1} (x), \dots , \sigma_ {n} (x) \bigr),
$$

其中每个 $\sigma _ { j }$ 都是从 $\Omega$ 到 R 的函数。$\sigma _ { j }$ 关于第 $k ^ { \mathrm { { t h } } }$ 个坐标的偏导数记为 $D _ { k } \sigma _ { j }$ 。在点 $x \in \Omega$ 处计算该偏导数得到 $D _ { k } \sigma _ { j } ( x )$ 。如果 $\sigma$ 在 x 处可微，那么 $\sigma ^ { \prime } ( x )$ 关于 $\mathbf { R } ^ { n }$ 的标准基的矩阵在第 $j$ 行、第 $k$ 列包含 $D _ { k } \sigma _ { j } ( x )$ （这留作习题）。换言之，

$$
\mathcal {M} \big (\sigma^ {\prime} (x) \big) = \left( \begin{array}{c c c} D _ {1} \sigma_ {1} (x) & \ldots & D _ {n} \sigma_ {1} (x) \\ \vdots & & \vdots \\ D _ {1} \sigma_ {n} (x) & \ldots & D _ {n} \sigma_ {n} (x) \end{array} \right).\tag{10.57}
$$

现在我们可以陈述变量代换积分公式。对 $f$ 和 $\sigma ^ { \prime }$ 还需要一些额外的温和假设（例如连续性或可测性），但我们不必担心这些，因为下面的证明实际上是一个伪证明，旨在传达该结果成立的原因。

下面的结果被称为变量代换公式，因为你可以把 $y = \sigma ( x )$ 看作变量代换，正如证明之后给出的两个例子所说明的那样。

## 10.58 积分中的变量代换

假设 $\Omega$ 是 $\mathbf { R } ^ { n }$ 的开子集，且 $\sigma \colon \Omega \to \mathbf { R } ^ { n }$ 在 的每一点处可微。如果 $f$ 是定义在 $\sigma ( \Omega )$ 上的实值函数，那么

$$
\int_ {\sigma (\Omega)} f (y) d y = \int_ {\Omega} f (\sigma (x)) | \det \sigma^ {\prime} (x) | d x.
$$

设 $x \in \Omega$，并设 是包含 x 的一个小集合，使得 $f$ 在集合 $\sigma ( \Gamma )$ 上近似等于常数 $f ( \sigma ( x ) )$

给集合中的每个向量加上一个固定向量［例如 $\sigma ( x ) ]$］会得到另一个体积相同的集合。因此，我们利用导数对 x 附近的 $\sigma$ 所作的近似表明

$$
\text { volume } \sigma (\Gamma) \approx \text { volume } \big [ \big (\sigma^ {\prime} (x) \big) (\Gamma) \big ].
$$

将 10.54 应用于算子 $\sigma ^ { \prime } ( x )$，上式变为

$$
\text { volume } \sigma (\Gamma) \approx | \det \sigma^ {\prime} (x) | (\text { volume } \Gamma).
$$

设 $y = \sigma ( x )$。将上式的左边乘以 $f ( y )$，右边乘以 $f ( \sigma ( x ) )$［因为 $y = \sigma ( x )$，这两个量相等］，得到

$$
f (y) \text {   volume   } \sigma (\Gamma) \approx f \big (\sigma (x) \big) | \det \sigma^ {\prime} (x) | (\text { volume   } \Gamma).
$$

现在将 $\Omega$ 分成许多小块，并把上式的相应版本相加，便得到所需结果。■

作变量代换的关键在于，在进行代换 $y = f ( x )$ 时必须包含因子 jdet $\sigma ^ { \prime } ( x ) |$，正如 10.58 的右边那样。最后我们用两个重要的例子来说明这一点。

## 10.59 例 极坐标

定义 $\sigma \colon { \mathbf { R } } ^ { 2 }  { \mathbf { R } } ^ { 2 }$ 为

$$
\sigma (r, \theta) = (r \cos \theta , r \sin \theta),
$$

这里我们使用 $r , \theta$ 作为坐标而不是 $x _ { 1 } , x _ { 2 }$，其原因对熟悉极坐标的人来说是显而易见的（对其他人来说则是个谜）。对于这种 $\sigma$ 的选择，对应于 10.57 的偏导数矩阵是

$$
\left( \begin{array}{c c} \cos \theta & - r \sin \theta \\ \sin \theta & r \cos \theta \end{array} \right),
$$

正如你应该验证的那样。上述矩阵的行列式等于 r，这就解释了为什么在极坐标下计算积分时需要因子 r。

例如，注意下面这个熟悉的公式中额外的因子 r，该公式涉及在 ${ \bf R } ^ { 2 }$ 中的圆盘上对函数 $f$ 进行积分：

$$
\int_ {- 1} ^ {1} \int_ {- \sqrt {1 - x ^ {2}}} ^ {\sqrt {1 - x ^ {2}}} f (x, y) d y d x = \int_ {0} ^ {2 \pi} \int_ {0} ^ {1} f (r \cos \theta , r \sin \theta) r d r d \theta .
$$

## 10.60 例 球坐标

定义
 W $\mathbf { R } ^ { 3 }  \mathbf { R } ^ { 3 }$ 为

$$
\sigma (\rho , \varphi , \theta) = (\rho \sin \varphi \cos \theta , \rho \sin \varphi \sin \theta , \rho \cos \varphi),
$$

其中我们使用 $\rho , \theta , \varphi$ 作为坐标而不是 $x _ { 1 } , x _ { 2 } , x _ { 3 }$，其原因对熟悉球坐标的人来说是显而易见的（对其他人来说则是个谜）。对于这种 $\sigma$ 的选择，对应于 10.57 的偏导数矩阵是

$$
\left( \begin{array}{c c c} \sin \varphi \cos \theta & \rho \cos \varphi \cos \theta & - \rho \sin \varphi \sin \theta \\ \sin \varphi \sin \theta & \rho \cos \varphi \sin \theta & \rho \sin \varphi \cos \theta \\ \cos \varphi & - \rho \sin \varphi & 0 \end{array} \right),
$$

正如你应该验证的那样，上述矩阵的行列式等于 $\rho ^ { 2 }$ sin $\varphi$，这就解释了为什么在球坐标中计算积分时需要因子 $\rho ^ { 2 }$ sin $\varphi$。

例如，注意下面这个熟悉的公式中多出的因子 $\rho ^ { 2 }$ sin $\varphi$，该公式涉及在 ${ \mathbf { R } } ^ { 3 }$ 中的球上对函数 f 积分：

$$
\begin{array}{l} \int_ {- 1} ^ {1} \int_ {- \sqrt {1 - x ^ {2}}} ^ {\sqrt {1 - x ^ {2}}} \int_ {- \sqrt {1 - x ^ {2} - y ^ {2}}} ^ {\sqrt {1 - x ^ {2} - y ^ {2}}} f (x, y, z)   d z   d y   d x \\ = \int_ {0} ^ {2 \pi} \int_ {0} ^ {\pi} \int_ {0} ^ {1} f (\rho \sin \varphi \cos \theta , \rho \sin \varphi \sin \theta , \rho \cos \varphi) \rho^ {2} \sin \varphi   d \rho   d \varphi   d \theta . \end{array}
$$

## 习题 10.B

1 设 V 是实向量空间。设 $T \in { \mathcal { L } } ( V )$ 没有特征值。证明 det $T > 0$

2 设 V 是偶数维的实向量空间，且 $T \in { \mathcal { L } } ( V )$ 设 det $T < 0$。证明 T 至少有两个不同的特征值。

3 设 $T \in { \mathcal { L } } ( V )$ 且 $n = \dim V > 2$。令 $\lambda _ { 1 } , \ldots , \lambda _ { n }$ 表示 T 的特征值（若 V 是实向量空间，则为 T 的特征值），按重数重复列出。

(a) 求 $T$ 的特征多项式中 $z ^ { n - 2 }$ 的系数的公式，用 $\lambda _ { 1 } , \ldots , \lambda _ { n }$ 表示。

(b) 求 $T$ 的特征多项式中 z 的系数的公式，用 $\lambda _ { 1 } , \ldots , \lambda _ { n }$ 表示。

4 设 $T \in { \mathcal { L } } ( V )$ 且 $c \in \mathbf { F }$。证明 det $( c T ) = c ^ { \dim V }$ det T。

5 证明或给出反例：若 S；$T \in { \mathcal { L } } ( V )$，则 det $( S + T ) =$ det $S +$ det T。

6 设 A 是分块上三角矩阵

$$
A = \left( \begin{array}{c c c} A _ {1} & & * \\ & \ddots & \\ 0 & & A _ {m} \end{array} \right),
$$

其中沿对角线的每个 $A _ { j }$ 都是方阵。证明

$$
\det A = (\det A _ {1}) \dots (\det A _ {m}).
$$

设 $A$ 是一个 n×n 实矩阵。令 $S \in { \mathcal { L } } ( \mathbf { C } ^ { n } )$ 表示 $\mathbf { C } ^ { n }$ 上矩阵等于 A 的算子，并令 $T \in \mathcal { L } ( \mathbf { R } ^ { n } )$ 表示 $\mathbf { R } ^ { n }$ 上矩阵等于 A 的算子。证明 trace S trace $T$ 且 det $S = \operatorname* { d e t } T .$

设 V 是内积空间且 $T \in { \mathcal { L } } ( V )$。证明

$$
\det T ^ {*} = \overline {{\det T}}.
$$

利用此结论证明 jdet $T | = \operatorname* { d e t } { \sqrt { T ^ { * } T } }$，给出与 10.47 中不同的证明。

9 设 是 $\mathbf { R } ^ { n }$ 的开子集，且 $\sigma$ 是从 $\Omega$ 到 $\mathbf { R } ^ { n }$ 的函数。设 $x \in \Omega$ 且 $\sigma$ 在 x 处可微。证明满足 10.56 中方程的算子 $T \in { \mathcal { L } } ( \mathbf { R } ^ { n } )$ 是唯一的。

[此习题表明记号 $\sigma ^ { \prime } ( x )$ 是合理的。]

设 $T \in { \mathcal { L } } ( \mathbf { R } ^ { n } )$ 且 $x \in \mathbf { R } ^ { n }$。证明 T 在 x 处可微且 $T ^ { \prime } ( x ) = T .$

11 对 找出一个合适的假设，然后证明 10.57。

12 设 $a , b , c$ 是正数。求椭球的体积

$$
\left\{(x, y, z) \in \mathbf {R} ^ {3}: \frac {x ^ {2}}{a ^ {2}} + \frac {y ^ {2}}{b ^ {2}} + \frac {z ^ {2}}{c ^ {2}} <   1 \right\}
$$

通过找到一个体积已知的集合 $\Omega \subset \mathbf { R } ^ { 3 }$ 和一个算子 $T \in \mathcal { L } ( { \mathbf { R } } ^ { 3 } )$，使得 $T ( \Omega )$ 等于上面的椭球。