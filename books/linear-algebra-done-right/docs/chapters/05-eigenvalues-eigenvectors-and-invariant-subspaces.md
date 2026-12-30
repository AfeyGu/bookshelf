# 第 5 章 特征值、特征向量与不变子空间

从向量空间到另一个向量空间的线性映射是第 3 章的研究对象。现在，我们开始研究从有限维向量空间到自身的线性映射。对它们的研究构成了线性代数中最重要的部分。

我们的基本假设如下：

5.1 记号 F，V

F 表示 R 或 C。

V 表示 F 上的向量空间。

## 本章学习目标

不变子空间

特征值、特征向量与特征空间

有限维复向量空间上的每个算子都有特征值，并且关于某个基有上三角矩阵

## 5.A 不变子空间

在本章中，我们将发展有助于理解算子结构的工具。回忆一下，算子是从向量空间到自身的线性映射。还要回忆一下，我们用 ${ \mathcal { L } } ( V )$ 表示 V 上算子的集合；换句话说，$\mathcal { L } ( V ) = \mathcal { L } ( V , V )$

让我们看看如何更好地理解算子的样子。假设 $T \in { \mathcal { L } } ( V )$ 。如果我们有直和分解

$$
V = U _ {1} \oplus \dots \oplus U _ {m},
$$

其中每个 $U _ { j }$ 都是 V 的真子空间，那么要理解 T 的行为，我们只需理解每个 $T | _ { U _ { j } }$ 的行为；这里 $T | _ { U _ { j } }$ 表示 T 到较小定义域 $U _ { j }$ 的限制。处理 $T | _ { U _ { j } }$ 应该比处理 T 更容易，因为 $U _ { j }$ 是比 V 更小的向量空间。

然而，如果我们打算应用研究算子时有用的工具（例如取幂），那么就会遇到一个问题：$T | _ { U _ { j } }$ 可能不会把 $U _ { j }$ 映射到自身；换句话说，$T | _ { U _ { j } }$ 可能不是 $U _ { j }$ 上的算子。因此，我们只能考虑 V 的上述形式的分解，其中 $T$ 把每个 $U _ { j }$ 映射到自身。

被映射到自身的子空间这一概念足够重要，值得给它一个名称。

## 5.2 定义 不变子空间

设 $T \in { \mathcal { L } } ( V )$。V 的子空间 U 称为在 T 下不变的，如果 $u \in U$ 蕴含 $T u \in U .$。

换句话说，U 在 T 下不变，如果 $T | _ { U }$ 是 U 上的算子。

5.3 例 设 $T ~ \in ~ { \mathcal { L } } ( V )$。证明 V 的下列每个子空间在 T 下都是不变的：

(a) f0g；

(b) V；

(c) null T；

(d) range T。

泛函分析中最著名的未解决问题称为不变子空间问题。它研究的是无限维向量空间上算子的不变子空间。

解

(a) 如果 $u \in \{ 0 \}$，那么 $u = 0$，从而 $T u = 0 \in \{ 0 \}$。因此 f0g 在 T 下不变。

(b) 如果 $u \in V ,$，那么 $T u \in V .$。因此 V 在 $T .$ 下不变。

(c) 如果 $u \in \mathrm { { n u l l } } T ,$，那么 $T u = 0$，从而 $T u \in \mathrm { n u l l } T .$。因此 null $T$ 在 $T .$ 下不变。

(d) 如果 $u \in { \mathrm { r a n g e } } T ,$，那么 $T u \in { \mathrm { r a n g e } } T .$。因此 range $T$ 在 T 下不变。

算子 $T \in { \mathcal { L } } ( V )$ 是否必须有除 f0g 和 V 之外的不变子空间？稍后我们将看到，如果 V 是有限维的且 dim $V > 1 ( \mathrm { f o r } \mathbf { F } = \mathbf { C } )$ 或 dim $V > 2 \left( \mathrm { f o r } \mathbf { F } = \mathbf { R } \right)$ ，那么这个问题有肯定答案；见 5.21 和 9.8。

尽管零空间 null T 和值域 $T$ 在 $T ,$ 下不变，但它们不一定能轻易回答关于是否存在除 f0g 和 $V _ { ; }$ 之外的不变子空间的问题，因为 null $T$ 可能等于 f0g，而值域 $T$ 可能等于 V（当 $T$ 可逆时就会发生这种情况）。

5.4 例 假设 $T \ \in \ { \mathcal { L } } { \big ( } { \mathcal { P } } ( \mathbf { R } ) { \big ) }$ 由 $T p \ = \ p ^ { \prime } .$ 定义。那么 ${ \mathcal { P } } _ { 4 } ( \mathbf { R } )$ 是 $\mathcal { P } ( \mathbf { R } )$ 的子空间，它在 T 下不变，因为如果 $p \in { \mathcal { P } } ( \mathbf { R } )$ 的次数至多为 4，那么 $p ^ { \prime }$ 的次数也至多为 4。

## 特征值与特征向量

稍后我们将回到对不变子空间的更深入研究。现在我们来考察最简单的非平凡不变子空间——维数为 1 的不变子空间。

取任意满足 $\nu \neq 0$ 的 $\nu \in V$ ，并令 U 等于 v 的所有标量倍构成的集合：

$$
U = \{\lambda v: \lambda \in \mathbf {F} \} = \operatorname{span} (v).
$$

那么 $U$ 是 V 的 1 维子空间（并且 $V$ 的每个 1 维子空间都可通过适当选取 v 而具有这种形式）。如果 U 在算子 $T \in { \mathcal { L } } ( V )$ 下不变，那么 $T \nu \in U ,$ ，因此存在标量 $\lambda \in \mathbf { F }$ 使得

$$
T v = \lambda v.
$$

反过来，如果对某个 $T \nu = \lambda \nu$ 有 $\lambda \in \mathbf { F }$，那么 span.v/ 是 V 的一个在 T 下不变的 1 维子空间。

方程

$$
T v = \lambda v,
$$

我们刚才看到它与 1 维不变子空间密切相关，它足够重要，以至于满足它的向量 v 和标量 - 被赋予了专门的名称。

## 5.5 定义 特征值

假设 $T \in { \mathcal { L } } ( V )$。数 $\lambda \in \mathbf { F }$ 称为 T 的特征值，如果存在 $\nu \in V$ 使得 $\nu \neq 0$ 且 $T \nu = \lambda \nu$

eigenvalue 一词一半是德语，一半是英语。德语形容词 eigen 的意思是「自己的」，即刻画某种内在性质。一些数学家使用术语 characteristic value 而不是 eigenvalue。

上面的评论表明，T 有 1 维不变子空间当且仅当 T 有特征值。

在上面的定义中，我们要求 $\nu \neq 0$，因为每个标量 $\lambda \in \mathbf { F }$ 都满足 $T 0 = \lambda 0$

## 5.6 成为特征值的等价条件

假设 V 是有限维的，$T ~ \in ~ { \mathcal { L } } ( V )$，且 $\lambda ~ \in ~ F$。那么以下条件等价：

(a) - 是 T 的特征值；

(b) $T - \lambda I$ 不是单射的；

(c) $T - \lambda I$ 不是满射的；

回忆一下，$I \in { \mathcal { L } } ( V )$ 是由 $I \nu = \nu f o r$ 对所有 v 2 V 定义的恒等算子。

(d) $T - \lambda I$ 不是可逆的。

证明 条件 (a) 和 (b) 等价，因为方程 $T \nu = \lambda \nu$ 等价于方程 $( T - \lambda I ) \nu = 0$。条件 (b)、(c) 和 (d) 由 3.69 等价。

## 5.7 定义 特征向量

假设 $T \in { \mathcal { L } } ( V )$ 且 $\lambda \in \mathbf { F }$ 是 T 的一个特征值。向量 $\nu \in V$ 称为 T 的对应于 - 的特征向量，如果 $\nu \neq 0$ 且 $T \nu = \lambda \nu$

因为 $T \nu = \lambda \nu$ 当且仅当 $( T - \lambda I ) \nu = 0 .$，所以满足 $\nu \neq 0$ 的向量 $\nu \in V$ 是 $T$ 的对应于 - 的特征向量，当且仅当 $\nu \in \mathrm { n u l l } ( T - \lambda I )$

5.8 例 假设 $T \in \mathcal { L } ( \mathbf { F } ^ { 2 } )$ 由下式定义

$$
T (w, z) = (- z, w).
$$

(a) 求 $T \operatorname { i f } \mathbf { F } = \mathbf { R }$ 的特征值与特征向量

(b) 求 $T \ { \mathrm { i f } } \ \mathbf { F } = \mathbf { C } .$ 的特征值与特征向量

解

(a) 若 $\textbf { F } = \textbf { R }$，则 $T$ 是 ${ \bf R } ^ { 2 }$ 中绕原点逆时针旋转 $9 0 ^ { \circ }$ 的旋转。一个算子有特征值，当且仅当其定义域中存在一个非零向量，该向量被该算子映为自身的标量倍。${ \bf R } ^ { 2 }$ 中非零向量的 $9 0 ^ { \circ }$ 逆时针旋转显然绝不等于自身的标量倍。结论：若 $\mathbf { F } = \mathbf { R }$，则 $T$ 没有特征值（因而没有特征向量）。

(b) 为求 $T ,$ 的特征值，我们必须找出标量 -，使得

$$
T (w, z) = \lambda (w, z)
$$

有除 $w = z = 0$ 以外的某个解。上述方程等价于联立方程组

5.9

$$
- z = \lambda w, \quad w = \lambda z.
$$

将第二个方程给出的 w 的值代入第一个方程，得到

$$
- z = \lambda^ {2} z.
$$

现在 $z$ 不能等于 0［否则 5.9 将推出 $w = 0$；我们要找的是 5.9 中 $( w , z )$ 不是 0 向量的解］，因此上面的方程导出方程

$$
- 1 = \lambda^ {2}.
$$

该方程的解为 $\lambda = i$ 和 $\lambda = - i$。你应该很容易验证 i 和 i 是 T 的特征值。事实上，对应于特征值 i 的特征向量是形如 $( w , - w i )$ 的向量，其中 $w \in \mathbf { C }$ 且 $w \ne 0$；对应于特征值 i 的特征向量是形如 $( w , w i )$ 的向量，其中 $w \in \mathbf { C }$ 且 w $\neq 0$

现在我们证明对应于不同特征值的特征向量是线性无关的。

## 5.10 线性无关的特征向量

设 $T \in { \mathcal { L } } ( V )$。假设 $\lambda _ { 1 } , \ldots , \lambda _ { m }$ 是 $T$ 的互不相同的特征值，且 $\nu _ { 1 } , \ldots , \nu _ { m }$ 是对应的特征向量。那么 $\nu _ { 1 } , \ldots , \nu _ { m }$ 是线性无关的。

证明 假设 $\nu _ { 1 } , \ldots , \nu _ { m }$ 线性相关。设 k 是使得

## 5.11

$$
v _ {k} \in \mathrm{span} (v _ {1}, \ldots , v _ {k - 1});
$$

成立的最小正整数；具有此性质的 $k$ 的存在性由线性相关引理（2.21）推出。因此存在 $a _ { 1 } , \dotsc , a _ { k - 1 } \in \mathbf { F }$ 使得

## 5.12

$$
v _ {k} = a _ {1} v _ {1} + \dots + a _ {k - 1} v _ {k - 1}.
$$

将 T 作用于该方程两边，得到

$$
\lambda_ {k} v _ {k} = a _ {1} \lambda_ {1} v _ {1} + \dots + a _ {k - 1} \lambda_ {k - 1} v _ {k - 1}.
$$

将 5.12 两边乘以 $\lambda _ { k }$，然后减去上面的方程，得到

$$
0 = a _ {1} (\lambda_ {k} - \lambda_ {1}) v _ {1} + \dots + a _ {k - 1} (\lambda_ {k} - \lambda_ {k - 1}) v _ {k - 1}.
$$

因为我们选取 $k$ 为满足 5.11 的最小正整数，所以 $\nu _ { 1 } , \ldots , \nu _ { k - 1 }$ 线性无关。因此上述等式蕴含所有 $a \mathrm { { ' s } }$ 均为 0（回忆 $\lambda _ { k }$ 不等于任何 $\lambda _ { 1 } , \ldots , \lambda _ { k - 1 } )$）。然而，这意味着 $\nu _ { k }$ 等于 0（见 5.12），与我们关于 $\nu _ { k }$ 是特征向量的假设矛盾。因此我们关于 $\nu _ { 1 } , \ldots , \nu _ { m }$ 线性相关的假设是错误的。■

下面的推论指出，一个算子的不同特征值的个数不能超过它所作用的向量空间的维数。

## 5.13 特征值的个数

假设 V 是有限维的。那么 V 上的每个算子至多有 dim V 个不同的特征值。

证明 设 $T \in { \mathcal { L } } ( V )$。假设 $\lambda _ { 1 } , \ldots , \lambda _ { m }$ 是 $T .$ 的不同特征值。设 $\nu _ { 1 } , \ldots , \nu _ { m }$ 为相应的特征向量。那么 5.10 蕴含列表 $\nu _ { 1 } , \ldots , \nu _ { m }$ 线性无关。因此 $m \leq \dim V$（见 2.23），正如所愿。

## 限制算子与商算子

如果 $T \in { \mathcal { L } } ( V )$ 且 U 是 V 的在 $T ,$ 下不变的一个子空间，那么 $U$ 以自然的方式确定另外两个算子 $T | _ { U } \in { \mathcal { L } } ( U )$ 和 $T / U \in { \mathcal { L } } ( V / U )$，如下所定义。

## 5.14 定义 $T | _ { U }$ 和 $T / U$

假设 $T \in { \mathcal { L } } ( V )$ 且 U 是 V 的在 $T .$ 下不变的一个子空间

- 限制算子 $T | _ { U } \in { \mathcal { L } } ( U )$ 定义为

$$
T | _ {U} (u) = T u
$$

对于 $u \in U .$

- 商算子 $T / U \in { \mathcal { L } } ( V / U )$ 定义为

$$
(T / U) (v + U) = T v + U
$$

$$
\mathrm{for} v \in V.
$$

对于上面定义的两个算子，值得注意它们的定义域，并花点时间思考为什么它们作为各自定义域上的算子是良定义的。首先考虑限制算子 $T | _ { U } \in { \mathcal { L } } ( U )$，它是将 $T$ 的定义域限制到 $U ,$，并视为映射到 $U$ 而不是 $V .$。$U$ 在 $T$ 下不变这一条件，正是使我们能够把 $T | _ { U }$ 视为 $U ,$ 上的算子（即映射到与定义域相同空间的线性映射），而不仅仅是从一个向量空间到另一个向量空间的线性映射的原因。

为了说明上面商算子的定义是有意义的，我们需要验证：若 $\nu + U = w + U ,$，则 $T \nu + U = T w + U .$。因此假设 $\nu + U = w + U .$。于是 $\nu - w \in U$（见 3.85）。因为 $U$ 在 $T ,$ 下不变，我们也有 $T ( \nu - w ) \in U ,$，这意味着 $T \nu - T w \in U ,$，进而意味着 $T \nu + U = T w + U ,$，正如所愿。

假设 T 是有限维向量空间 V 上的算子，且 $U$ 是 $V$ 的子空间，在 $T ,$ 下不变，其中 $U \neq \{ 0 \}$ 且 $U \neq V .$。在某种意义上，我们可以通过研究算子 $T | _ { U }$ 和 $T / U ,$ 来了解 $T$，它们各自都是维数小于 $V .$ 的向量空间上的算子。例如，5.27 的证明 2 很好地利用了 $T / U .$。

然而，有时 $T | _ { U }$ 和 $T / U$ 并不能提供关于 $T .$ 的足够信息。在下一个例子中，$T | _ { U }$ 和 $T / U$ 都是 $_ 0$，尽管 $T$ 不是 0 算子。

5.15 例 定义算子 $T \in \mathcal { L } ( \mathbf { F } ^ { 2 } )$ / 为 $T ( x , y ) = ( y , 0 )$ 。令 $U = \{ ( x , 0 ) : x \in \mathbf { F } \}$ 。证明：

(a) U 在 T 下不变，且 $T | _ { U }$ 是 $U$ 上的 0 算子；

(b) 不存在 $\mathbf { F } ^ { 2 }$ 的子空间 W，使得 W 在 T 下不变且满足 $\mathbf { F } ^ { 2 } = U \oplus W$ ；

(c) $T / U$ 是 $\mathbf { F } ^ { 2 } / U .$ 上的 0 算子

解

(a) 对 $( x , 0 ) \in U ,$ ，我们有 $T ( x , 0 ) = ( 0 , 0 ) \in U$ 。因此 U 在 T 下不变，且 $T | _ { U }$ 是 U 上的 0 算子。

(b) 假设 W 是 V 的子空间，使得 $\mathbf { F } ^ { 2 } = { \boldsymbol { U } } \oplus { \boldsymbol { W } } .$ 。因为 dim $\mathbf { F } ^ { 2 } = 2$ 且 dim $U = 1$ ，我们有 dim W 1。如果 W 在 T 下不变，那么 W 中的每个非零向量都将是 T 的特征向量。然而，容易看出 0 是 T 的唯一特征值，且 T 的所有特征向量都在 U 中。因此 W 不在 T 下不变。

(c) 对 $( x , y ) \in \mathbf { F } ^ { 2 }$ ，我们有

$$
\begin{array}{c} (T / U) \bigl ((x, y) + U \bigr) = T (x, y) + U \\ = (y, 0) + U \\ = 0 + U, \end{array}
$$

其中最后一个等式成立是因为 $( y , 0 ) \in U .$ 上述等式表明 $T / U$ 是 0 算子。

## 习题 5.A

1 假设 $T \in { \mathcal { L } } ( V )$ 且 U 是 V 的子空间。

(a) 证明：如果 $U \subset$ null T，那么 U 在 T 下不变。

(b) 证明：如果 range $T \subset U ,$ 那么 U 在 T 下不变。

2 假设 S; $T \in { \mathcal { L } } ( V )$ 满足 $S T = T S$ 。证明 null S 在 T 下不变。

3 假设 S; $T \in { \mathcal { L } } ( V )$ 满足 $S T = T S$ 。证明 range S 在 T 下不变。

4 设 $T \in { \mathcal { L } } ( V )$ 和 $U _ { 1 } , \dots , U _ { m }$ 是 V 的子空间，且在 T 下不变。证明 $U _ { 1 } + \cdots + U _ { m }$ 在 T 下不变。

5 设 $T \in { \mathcal { L } } ( V )$。证明 V 的任意一族在 T 下不变的子空间的交在 T 下不变。

6 证明或给出反例：若 V 是有限维的，且 U 是 V 的子空间，使得 U 在 V 上的每个算子下都不变，则 $U = \{ 0 \}$ 或 $U = V .$

7 设 $T \in \mathcal { L } ( { \bf R } ^ { 2 } )$ 由 $T ( x , y ) \ = \ ( - 3 y , x )$ 定义。求 T 的特征值。

8 定义 $T \in \mathcal { L } ( \mathbf { F } ^ { 2 } )$ 为

$$
T (w, z) = (z, w).
$$

求 T 的所有特征值和特征向量。

9 定义 $T \in \mathcal { L } ( \mathbf { F } ^ { 3 } )$ 为

$$
T (z _ {1}, z _ {2}, z _ {3}) = (2 z _ {2}, 0, 5 z _ {3}).
$$

求 T 的所有特征值和特征向量。

10 定义 $T \in { \mathcal { L } } ( \mathbf { F } ^ { n } )$ 为

$$
T (x _ {1}, x _ {2}, x _ {3}, \dots , x _ {n}) = (x _ {1}, 2 x _ {2}, 3 x _ {3}, \dots , n x _ {n}).
$$

(a) 求 T 的所有特征值和特征向量。

(b) 求 T 的所有不变子空间。

定义 $T \colon { \mathcal { P } } ( \mathbf { R } ) \  \ { \mathcal { P } } ( \mathbf { R } )$ 为 $T p \ = \ p ^ { \prime } .$ 求 T 的所有特征值和特征向量。

12 定义 $T \in \mathcal { L } \big ( \mathcal { P } _ { 4 } ( { \bf R } ) \big )$ 为

$$
(T p) (x) = x p ^ {\prime} (x)
$$

对所有 $x \in \mathbf { R }$。求 T 的所有特征值和特征向量。

13 设 V 是有限维的，$T \in { \mathcal { L } } ( V )$，且 $\lambda \in \mathbf { F }$。证明存在 $\alpha \in \mathbf { F }$，使得 $\begin{array} { r } { | \alpha - \lambda | < \frac { 1 } { 1 0 0 0 } } \end{array}$ 且 $T - \alpha I$ 可逆。

设 $V = U \oplus W ,$，其中 U 和 W 是 V 的非零子空间。定义 $P \in { \mathcal { L } } ( V )$ 为：对 $u \in U$，$P ( u + w ) = u$，且 $w \in W .$。求 P 的所有特征值和特征向量。

15 设 $T \in { \mathcal { L } } ( V )$。设 $S \in { \mathcal { L } } ( V )$ 可逆。

(a) 证明 T 与 $S ^ { - 1 } T S$ 有相同的特征值。

(b) T 的特征向量与 $S ^ { - 1 } T S ?$ 的特征向量之间有什么关系？

设 V 是复向量空间，$T \in { \mathcal { L } } ( V )$，且 T 关于 V 的某个基的矩阵只含实元素。证明：若 - 是 T 的特征值，则 $\bar { \lambda }$ 也是。

给出一个算子 $T \in \mathcal { L } ( \mathbf { R } ^ { 4 } )$ 的例子，使得 T 没有（实）特征值。

18 证明由

$$
T (z _ {1}, z _ {2}, \ldots) = (0, z _ {1}, z _ {2}, \ldots)
$$

定义的算子 $T \in { \mathcal { L } } ( \mathbf { C } ^ { \infty } )$ 没有特征值。

设 n 是正整数，$T \in { \mathcal { L } } ( \mathbf { F } ^ { n } )$ 定义为

$$
T (x _ {1}, \dots , x _ {n}) = (x _ {1} + \dots + x _ {n}, \dots , x _ {1} + \dots + x _ {n});
$$

换言之，T 是这样一个算子，其（关于标准基的）矩阵由所有 $1 { \mathrm { : } } \mathrm { s }$ 组成。求 T 的所有特征值和特征向量。

求后移算子 $T \in { \mathcal { L } } ( \mathbf { F } ^ { \infty } )$ 的所有特征值和特征向量，其定义为

$$
T (z _ {1}, z _ {2}, z _ {3}, \dots) = (z _ {2}, z _ {3}, \dots).
$$

假设 $T \in { \mathcal { L } } ( V )$ 可逆。

(a) 假设 $\lambda \in \mathbf { F }$ 且 $\lambda \neq 0$。证明：- 是 $T$ 的特征值当且仅当 $\frac { 1 } { \lambda }$ 是 $T ^ { - 1 }$ 的特征值。

(b) 证明 $T$ 和 $T ^ { - 1 }$ 有相同的特征向量。

假设 $T \in { \mathcal { L } } ( V )$，且存在 V 中的非零向量 v 和 w 使得

$$
T v = 3 w \quad \text { and } \quad T w = 3 v.
$$

证明 3 或 3 是 T 的特征值。

假设 V 是有限维的，且 S；$T \in { \mathcal { L } } ( V )$。证明 $S T$ 和 $T S$ 有相同的特征值。

24 假设 A 是一个元素在 F 中的 $n { \mathrm { - } } \mathbf { b } \mathbf { y } { \mathrm { - } } n$ 矩阵。定义 $T \in { \mathcal { L } } ( \mathbf { F } ^ { n } )$ 为 $T x = A x$，其中 $\mathbf { F } ^ { n }$ 中的元素被视为 n×1 列向量。

(a) 假设 A 的每一行元素之和都等于 1。证明 1 是 T 的特征值。

(b) 假设 A 的每一列元素之和都等于 1。证明 1 是 T 的特征值。

假设 $T \in { \mathcal { L } } ( V )$，且 u；v 是 T 的特征向量，使得 $u + \nu$ 也是 T 的特征向量。证明 u 和 v 是 T 对应于同一特征值的特征向量。

26 假设 $T \in { \mathcal { L } } ( V )$ 使得 V 中每个非零向量都是 T 的特征向量。证明 T 是恒等算子的标量倍。

27 设 V 是有限维的，且 $T \in { \mathcal { L } } ( V )$ 满足 V 的每个维数为 dim $V - 1$ 的子空间在 T 下不变。证明 $T$ 是恒等算子的标量倍。

28 设 V 是有限维的，dim $V \geq 3$，且 $T \in { \mathcal { L } } ( V )$ 满足 V 的每个二维子空间在 T 下不变。证明 T 是恒等算子的标量倍。

29 设 $T \in { \mathcal { L } } ( V )$ 且 dim range $T = k$。证明 T 至多有 $k + 1$ 个不同的特征值。

30 设 $T \in \mathcal { L } ( { \mathbf { R } } ^ { 3 } )$，且 4、5 和 $\sqrt { 7 }$ 是 T 的特征值。证明存在 $\boldsymbol { x } \in \mathbf { R } ^ { 3 }$ 使得 $T x - 9 x = ( - 4 , 5 , \sqrt { 7 } )$

31 设 V 是有限维的，且 $\nu _ { 1 } , \ldots , \nu _ { m }$ 是 V 中的一个向量列表。证明 $\nu _ { 1 } , \ldots , \nu _ { m }$ 线性无关当且仅当存在 $T \in { \mathcal { L } } ( V )$ 使得 $\nu _ { 1 } , \ldots , \nu _ { m }$ 是 T 对应于不同特征值的特征向量。

设 $\lambda _ { 1 } , \ldots , \lambda _ { n }$ 是一个由互不相同的实数组成的列表。证明列表 $e ^ { \lambda _ { 1 } x } , \ldots , e ^ { \lambda _ { n } x }$ 在 R 上的实值函数构成的向量空间中线性无关。

提示：令 $V = \operatorname { s p a n } ( e ^ { \lambda _ { 1 } x } , \dots , e ^ { \lambda _ { n } x } )$，并定义算子 $T \in { \mathcal { L } } ( V )$ 为 $T f = f ^ { \prime } .$。求 T 的特征值和特征向量。

设 $T \in { \mathcal { L } } ( V )$。证明 $T / ( \mathrm { r a n g e } T ) = 0$

假设 $T \in { \mathcal { L } } ( V )$。证明 $T / ( \mathrm { n u l l } T )$ 是单射的当且仅当 .null T/ \ .range T/ = f0g。

35 设 V 是有限维的，$T \in { \mathcal { L } } ( V )$，且 U 在 T 下不变。证明 $T / U$ 的每个特征值都是 T 的特征值。

[下面的习题要求你验证：上面的习题中 V 是有限维的这一假设是必要的。]

36 给出一个向量空间 V、一个算子 $T ~ \in ~ { \mathcal { L } } ( V )$ 以及 V 的在 T 下不变的子空间 U 的例子，使得 $T / U$ 有一个不是 T 的特征值的特征值。

## 5.B 特征向量与上三角矩阵

## 应用于算子的多项式

算子（把向量空间映到自身）之所以比更一般的线性映射有更丰富的理论，主要原因是算子可以取幂。我们以定义这一概念以及把多项式应用于算子的关键概念来开始本节。

如果 $T \in { \mathcal { L } } ( V )$，那么 $T T$ 有意义并且也在 ${ \mathcal { L } } ( V )$ 中。我们通常把 TT 写成 $T ^ { 2 }$。更一般地，我们有下面的定义。

## 5.16 定义 $T ^ { m }$

设 $T \in { \mathcal { L } } ( V )$ 且 m 是正整数。

- $T ^ { m }$ 由下式定义

$$
T ^ {m} = \underbrace {T \cdots T} _ {m \text { times}}.
$$

- $T ^ { 0 }$ 定义为 $V .$ 上的恒等算子 I

- 如果 T 可逆且其逆为 $T ^ { - 1 }$，那么 $T ^ { - m }$ 由下式定义

$$
T ^ {- m} = (T ^ {- 1}) ^ {m}.
$$

你应该验证，如果 T 是算子，那么

$$
T ^ {m} T ^ {n} = T ^ {m + n} \quad \text { and } \quad (T ^ {m}) ^ {n} = T ^ {m n},
$$

其中，如果 \( T \) 可逆，则 \( m \) 和 \( n \) 允许为任意整数；如果 \( T \) 不可逆，则 \( m \) 和 \( n \) 为非负整数。

## 5.17 定义 $p ( T )$

设 $T \in { \mathcal { L } } ( V )$ 且 $p \in { \mathcal { P } } ( \mathbf { F } )$ 是由下式给出的多项式

$$
p (z) = a _ {0} + a _ {1} z + a _ {2} z ^ {2} + \dots + a _ {m} z ^ {m}
$$

其中 $z \in \mathbf { F }$。则 $p ( T )$ 是由下式定义的算子

$$
p (T) = a _ {0} I + a _ {1} T + a _ {2} T ^ {2} + \dots + a _ {m} T ^ {m}.
$$

这是符号 $p$ 的一种新用法，因为我们将其应用于算子，而不仅仅是 F 中的元素。

5.18 例 设 $D \in \mathcal { L } \big ( \mathcal { P } ( \mathbf { R } ) \big )$ 是由 $D q = q ^ { \prime }$ 定义的微分算子，且 $p$ 是由 $p ( x ) = 7 - 3 x + 5 x ^ { 2 }$ 定义的多项式。则 $p ( D ) = 7 I - 3 D + 5 D ^ { 2 }$；因此

$$
(p (D)) q = 7 q - 3 q ^ {\prime} + 5 q ^ {\prime \prime}
$$

对每个 $q \in { \mathcal { P } } ( \mathbf { R } )$ 成立。

如果我们固定一个算子 $T \in { \mathcal { L } } ( V )$，那么由 $p \mapsto p ( T )$ 给出的从 ${ \mathcal { P } } ( \mathbf { F } )$ 到 ${ \mathcal { L } } ( V )$ 的函数是线性的，这一点你应该验证。

## 5.19 定义 多项式的乘积

如果 $p , q \in { \mathcal { P } } ( \mathbf { F } )$，则 $p q \in { \mathcal { P } } ( \mathbf { F } )$ 是由下式定义的多项式

$$
(p q) (z) = p (z) q (z)
$$

其中 $z \in \mathbf { F }$。

一个算子的任意两个多项式都是可交换的，如下所示。

## 5.20 乘法性质

设 $p , q \in { \mathcal { P } } ( \mathbf { F } )$ 且 $T \in { \mathcal { L } } ( V )$。则

(a) $( p q ) ( T ) = p ( T ) q ( T )$；

(a) 成立，因为在使用分配律展开多项式的乘积时，符号$b o l \ i s \ z \ o r \ T .$

(b) $p ( T ) q ( T ) = q ( T ) p ( T ) .$

证明

(a) 假设$\textstyle p ( z ) = \sum _ { j = 0 } ^ { m } a _ { j } z ^ { j }$且$\begin{array} { r } { q ( z ) = \sum _ { k = 0 } ^ { n } b _ { k } z ^ { k } } \end{array}$对$z \in \textbf { F }$成立。则

$$
(p q) (z) = \sum_ {j = 0} ^ {m} \sum_ {k = 0} ^ {n} a _ {j} b _ {k} z ^ {j + k}.
$$

因此

$$
\begin{array}{l} (p q) (T) = \sum_ {j = 0} ^ {m} \sum_ {k = 0} ^ {n} a _ {j} b _ {k} T ^ {j + k} \\ \qquad = \Big (\sum_ {j = 0} ^ {m} a _ {j} T ^ {j} \Big) \Big (\sum_ {k = 0} ^ {n} b _ {k} T ^ {k} \Big) \\ \qquad = p (T) q (T). \end{array}
$$

(b) (a) 部分蕴含$p ( T ) q ( T ) = ( p q ) ( T ) = ( q p ) ( T ) = q ( T ) p ( T )$

## 特征值的存在性

现在我们来看关于复向量空间上算子的一个核心结果。

## 5.21 复向量空间上的算子有特征值

有限维非零复向量空间上的每个算子都有特征值。

证明 假设 V 是维数为$n > 0$的复向量空间，且$T \in { \mathcal { L } } ( V )$。选取$\nu \in V$使得$\nu \neq 0$。则

$$
v, T v, T ^ {2} v, \ldots , T ^ {n} v
$$

不是线性无关的，因为 V 的维数为 n，而我们有$n + 1$个向量。因此存在不全为 0 的复数$a _ { 0 } , \ldots , a _ { n }$，使得

$$
0 = a _ {0} v + a _ {1} T v + \dots + a _ {n} T ^ {n} v.
$$

注意$a _ { 1 } , \ldots , a _ { n }$不可能全为 0，否则上述等式将变为$0 = a _ { 0 } \nu _ { \cdot }$，这会迫使$a _ { 0 }$也为 0。

令 $\boldsymbol { a } ^ { \prime } \boldsymbol { \mathrm { s } }$ 为多项式的系数，根据代数基本定理（4.14），该多项式有分解

$$
a _ {0} + a _ {1} z + \dots + a _ {n} z ^ {n} = c (z - \lambda_ {1}) \dots (z - \lambda_ {m}),
$$

其中 c 是非零复数，每个 $\lambda _ { j }$ 都在 C 中，且该等式对所有 $z \in \mathbf { C }$ 成立（这里 m 不一定等于 n，因为 $a _ { n }$ 可能等于 0）。于是我们有

$$
\begin{array}{l} 0 = a _ {0} v + a _ {1} T v + \dots + a _ {n} T ^ {n} v \\ \qquad = (a _ {0} I + a _ {1} T + \dots + a _ {n} T ^ {n}) v \\ \qquad = c (T - \lambda_ {1} I) \dots (T - \lambda_ {m} I) v. \end{array}
$$

因此至少有一个 j 使得 $T - \lambda _ { j } I$ 不是单射的。换言之，$T$ 有一个特征值。

上述证明依赖于代数基本定理，这是该结果证明的典型做法。关于用略有不同的形式改写上述证明的可能方法，见习题 16 和 17。

## 上三角矩阵

在第 3 章中，我们讨论了一个向量空间到另一个向量空间的线性映射的矩阵。该矩阵依赖于两个向量空间各自的基的选择。现在我们研究的是将向量空间映射到自身的算子，重点在于只使用一个基。

## 5.22 定义 算子的矩阵，${ \mathcal { M } } ( T )$

假设 $T \in { \mathcal { L } } ( V )$ 且 $\nu _ { 1 } , \ldots , \nu _ { n }$ 是 V 的一个基。T 关于这个基的矩阵是 n 乘 n 矩阵

$$
\mathcal {M} (T) = \left( \begin{array}{c c c} A _ {1, 1} & \ldots & A _ {1, n} \\ \vdots & & \vdots \\ A _ {n, 1} & \ldots & A _ {n, n} \end{array} \right)
$$

其元素 $A _ { j , k }$ 由下式定义

$$
T v _ {k} = A _ {1, k} v _ {1} + \dots + A _ {n, k} v _ {n}.
$$

如果从上下文中不能明确看出基，则使用记号 $\mathcal { M } \big ( T , ( \nu _ { 1 } , \dots , \nu _ { n } ) \big )$。

注意，算子的矩阵是方阵，而不是我们之前为线性映射考虑的更为一般的矩形阵列。

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
矩阵 $\mathcal{M}(T)$ 的第 $k^{th}$ 列由将 $Tv_{k}$ 写成 $v_{1},\ldots ,v_{n}$ 的线性组合时所用的系数构成。
</div>

如果 T 是 $\mathbf { F } ^ { n }$ 上的算子且未指定基，则假定所讨论的基是标准基（其中第 $j ^ { \mathrm { t h } }$ 个基向量在第 $j ^ { \mathrm { t h } }$ 个位置为 1，在所有其他位置为 0）。于是你可以

把 ${ \mathcal { M } } ( T )$ 的第 $j ^ { \mathrm { t h } }$ 列看作将 $T$ 作用于第 $j ^ { \mathrm { t h } }$ 个基向量。

5.23 例 定义 $T \in \mathcal { L } ( \mathbf { F } ^ { 3 } )$ 为 $T ( x , y , z ) = ( 2 x + y , 5 y + 3 z , 8 z )$ 则

$$
\mathcal {M} (T) = \left( \begin{array}{c c c} 2 & 1 & 0 \\ 0 & 5 & 3 \\ 0 & 0 & 8 \end{array} \right).
$$

线性代数的一个核心目标是证明：给定算子 $T \in { \mathcal { L } } ( V )$，存在 $V$ 的一个基，使得 $T$ 关于该基具有相当简单的矩阵。为了使这个模糊的表述稍微精确一些，我们可以尝试选择 V 的一个基，使得 ${ \mathcal { M } } ( T )$ 有许多 $0 ^ { \prime } s$

如果 V 是有限维复向量空间，那么我们已经知道足够多的内容来证明：存在 V 的一个基，使得 T 关于该基的矩阵在第一列中除第一个元素外处处为 $0 \mathrm { { ^ , } s }$。换言之，存在 V 的一个基，使得 T 关于该基的矩阵形如

$$
\left( \begin{array}{c c c c} \lambda & & \\ 0 & * & \\ \vdots & & \\ 0 & & \end{array} \right);
$$

这里 表示除第一列之外所有列中的元素。为证明这一点，设 - 是 $T$ 的一个特征值（由 5.21 可知其存在），并设 v 是相应的特征向量。将 v 扩充为 V 的一个基。那么 $T$ 关于该基的矩阵具有上述形式。

很快我们就会看到，我们可以选择 V 的一个基，使得 T 关于该基的矩阵具有更多的 $0 ^ { \circ } \mathrm { s }$

## 5.24 定义 矩阵的对角线

方阵的对角线由从左上角到右下角的直线上的元素组成。

例如，5.23 中矩阵的对角线由元素 2、5、8 组成。

## 5.25 定义 上三角矩阵

如果矩阵中对角线以下的所有元素都等于 0，则称该矩阵为上三角的。

例如，5.23 中的矩阵是上三角的。

通常我们将上三角矩阵表示为如下形式

$$
\left( \begin{array}{c c c} \lambda_ {1} & & * \\ & \ddots & \\ 0 & & \lambda_ {n} \end{array} \right);
$$

上述矩阵中的 0 表示这个 n 乘 n 矩阵中对角线以下的所有元素都等于 0。上三角矩阵可以认为是相当简单的——当 n 很大时，n 乘 n 上三角矩阵中几乎一半的元素都是 0。

我们常用 来表示我们不知道的或与所讨论问题无关的矩阵元素。

下面的命题展示了上三角矩阵与不变子空间之间的一个有用联系。

## 5.26 上三角矩阵的条件

设 $T \in { \mathcal { L } } ( V )$ 且 $\nu _ { 1 } , \ldots , \nu _ { n }$ 是 V 的一个基。则下列命题等价：

(a) T 关于 $\nu _ { 1 } , \ldots , \nu _ { n }$ 的矩阵是上三角的；

(b) $T \nu _ { j } \in \operatorname { s p a n } ( \nu _ { 1 } , \dots , \nu _ { j } ) { \mathrm { ~ f o r ~ e a c h ~ } } j = 1 , \dots , n ;$

(c) 对每个 $j = 1 , \dots , n$ ，$\operatorname { s p a n } ( \nu _ { 1 } , \ldots , \nu _ { j } )$ 在 T 下不变。

证明 (a) 与 (b) 的等价性由定义稍加思考即可得出。显然 (c) 蕴含 (b)。因此为完成证明，我们只需证明 (b) 蕴含 (c)。

于是假设 (b) 成立。固定 $j \in \{ 1 , \dotsc , n \}$ 。由 (b)，我们知道

$$
T v _ {1} \in \operatorname{span} (v _ {1}) \subset \operatorname{span} (v _ {1}, \dots , v _ {j});
$$

$$
T v _ {2} \in \operatorname{span} (v _ {1}, v _ {2}) \subset \operatorname{span} (v _ {1}, \dots , v _ {j});
$$

$$
T v _ {j} \in \operatorname{span} (v _ {1}, \dots , v _ {j}).
$$

因此若 v 是 $\nu _ { 1 } , \dots , \nu _ { j }$ 的一个线性组合，则

$$
T v \in \operatorname{span} (v _ {1}, \dots , v _ {j}).
$$

换言之，span $( \nu _ { 1 } , \ldots , \nu _ { j } )$ 在 T 下不变，证明完成。

下一个结果在实向量空间上不成立，因为若一个算子关于某个基具有上三角矩阵，则该基中的第一个向量是该算子的特征向量。因此，如果一个实向量空间上的算子没有特征值［例子见 5.8(a)］，那么就不存在使该算子具有上三角矩阵的基。

现在我们可以证明，对于有限维复向量空间上的每个算子，都存在该向量空间的一个基，使得该算子关于这个基的矩阵在对角线以下只有 0。在第 8 章中，我们还将进一步改进这一结果。

有时，看到同一个定理的多个证明会带来更多的洞见。因此，下面给出下一个结果的两个证明。你可以选用更合你心意的那一个。

## 5.27 在 C 上，每个算子都有上三角矩阵

设 V 是有限维复向量空间，且 $T \in { \mathcal { L } } ( V )$ 则 T 关于 V 的某个基具有上三角矩阵。

证明 1 我们将对 V 的维数使用归纳法。显然，若 dim $V = 1$ 则所需结果成立。

现在假设 dim $V > 1$ 且所需结果对所有维数小于 V 的维数的复向量空间成立。设 - 是 T 的任意特征值（5.21 保证 T 有特征值）。令

$$
U = \mathrm{range} (T - \lambda I).
$$

因为 $T - \lambda I$ 不是满射的（见 3.69），所以 dim $U \ <$ dim V。此外，U 在 T 下不变。为证明这一点，假设 $u \in U .$ 。则

$$
T u = (T - \lambda I) u + \lambda u.
$$

显然 $( T - \lambda I ) u \in U$（因为 U 等于 $T - \lambda I )$ 的值域且 $\lambda u \in U$ 。因此上面的等式表明 $T u \in U .$ 。于是，如所断言，U 在 T 下不变。

因此 $T | _ { U }$ 是 U 上的一个算子。由归纳假设，存在 U 的一个基 $u _ { 1 } , \ldots , u _ { m }$，使得 $T | _ { U }$ 关于该基具有上三角矩阵。于是对每个 j，我们有（利用 5.26）

## 5.28

$$
T u _ {j} = (T | _ {U}) (u _ {j}) \in \operatorname{span} (u _ {1}, \dots , u _ {j}).
$$

将 $u _ { 1 } , \ldots , u _ { m }$ 扩充为 V 的一个基 $u _ { 1 } , \ldots , u _ { m } , \nu _ { 1 } , \ldots , \nu _ { n }$。对每个 $k$，我们有

$$
T v _ {k} = (T - \lambda I) v _ {k} + \lambda v _ {k}.
$$

U 的定义表明 $( T - \lambda I ) \nu _ { k } \in U = \operatorname { s p a n } ( u _ { 1 } , \dots , u _ { m } )$。因此上述等式表明

## 5.29

$$
T v _ {k} \in \operatorname{span} (u _ {1}, \dots , u _ {m}, v _ {1}, \dots , v _ {k}).
$$

由 5.28 和 5.29，我们得出结论（利用 5.26）：T 关于 $V ,$ 的基 $u _ { 1 } , \ldots , u _ { m } , \nu _ { 1 } , \ldots , \nu _ { n }$ 具有上三角矩阵，正如所愿。■

证明 2 我们将对 V 的维数使用归纳法。显然，若 dim $V = 1$，则所需结果成立。

现在假设 dim $V = n > 1$，且所需结果对所有维数为 $n - 1$ 的复向量空间成立。设 $\nu _ { 1 }$ 是 $T$ 的任一特征向量（5.21 保证 T 有特征向量）。令 $U = \operatorname { s p a n } ( \nu _ { 1 } )$。则 U 是 T 的不变子空间，且 dim $U = 1$

因为 dim $V / U = n - 1$（见 3.89），我们可以对 $T / U \in { \mathcal { L } } ( V / U )$ 应用归纳假设。因此存在 $V / U$ 的一个基 $\nu _ { 2 } + U , \ldots , \nu _ { n } + U$，使得 $T / U$ 关于该基具有上三角矩阵。于是由 5.26，

$$
(T / U) (v _ {j} + U) \in \operatorname{span} (v _ {2} + U, \dots , v _ {j} + U)
$$

对每个 $j = 2 , \ldots , n$。展开上述包含关系的含义，我们看到

$$
T v _ {j} \in \operatorname{span} (v _ {1}, \dots , v _ {j})
$$

对每个 $j = 1 , \dotsc , n$。因此由 5.26，$T$ 关于 $V ,$ 的基 $\nu _ { 1 } , \ldots , \nu _ { n }$ 具有上三角矩阵，正如所愿（容易验证 $\nu _ { 1 } , \ldots , \nu _ { n }$ 是 V 的基；更一般的结果见 3.E 节习题 13）。

如何通过观察算子的矩阵来判断该算子是否可逆？如果我们有幸拥有一个基，使得算子关于该基的矩阵是上三角的，那么这个问题就变得容易了，如下命题所示。

## 5.30 由上三角矩阵判定可逆性

假设 $T \in { \mathcal { L } } ( V )$ 关于 V 的某个基具有上三角矩阵。则 T 可逆当且仅当该上三角矩阵对角线上的所有元素都非零。

证明 假设 $\nu _ { 1 } , \ldots , \nu _ { n }$ 是 V 的基，T 关于该基具有上三角矩阵

$$
\mathcal {M} (T) = \left( \begin{array}{c c c c} \lambda_ {1} & & & * \\ & \lambda_ {2} & & \\ & & \ddots & \\ 0 & & & \lambda_ {n} \end{array} \right).\tag{5.31}
$$

我们需要证明 T 可逆当且仅当所有 $\lambda _ { j } \mathrm { ^ { \circ } s }$ 都非零。

首先假设对角元 $\lambda _ { 1 } , \ldots , \lambda _ { n }$ 全都非零。5.31 中的上三角矩阵蕴含 $T \nu _ { 1 } = \lambda _ { 1 } \nu _ { 1 }$。由于 $\lambda _ { 1 } \neq 0$，我们有 $T ( \nu _ { 1 } / \lambda _ { 1 } ) = \nu _ { 1 }$；因此 $\nu _ { 1 } ~ \in$ 属于 range T。

现在

$$
T (v _ {2} / \lambda_ {2}) = a v _ {1} + v _ {2}
$$

对某个 $a \in \mathbf { F }$ 成立。上述方程的左边和 $a \nu _ { 1 }$ 都在 range $T$ 中；因此 $\nu _ { 2 } \in$ 属于 range $T .$

类似地，我们看到

$$
T (v _ {3} / \lambda_ {3}) = b v _ {1} + c v _ {2} + v _ {3}
$$

对某个 $b , c \in \mathbf { F }$ 成立。上述方程的左边和 $b \nu _ { 1 } , c \nu _ { 2 }$ 都在 range $T$ 中；因此 $\nu _ { 3 } \in$ 属于 range T。

依此类推，我们得出结论 $\nu _ { 1 } , . . . , \nu _ { n } \in \mathrm { r a n g e } T .$。因为 $\nu _ { 1 } , \ldots , \nu _ { n }$ 是 $V ,$ 的基，这意味着 range $T = V .$。换言之，$T$ 是满射的。因此 $T$ 是可逆的（由 3.69），正如所愿。

为证明另一方向，现在假设 T 是可逆的。这意味着 $\lambda _ { 1 } \neq 0$，否则我们将有 $T \nu _ { 1 } = 0$

令 $1 < j \le n$，并假设 $\lambda _ { j } = 0$。那么 5.31 蕴含 T 将 $\operatorname { s p a n } ( \nu _ { 1 } , \ldots , \nu _ { j } )$ 映射到 span $\left( \nu _ { 1 } , \ldots , \nu _ { j - 1 } \right)$ 中。因为

dim span.v1; : : : ; v<sub>j</sub> / = j 且 dim span $( \nu _ { 1 } , . . . , \nu _ { j - 1 } ) = j - 1$

这意味着 $( \nu _ { 1 } , \ldots , \nu _ { j } )$ 限制在 dim span 上不是单射的（由 3.23）。因此存在 $\nu \in \operatorname { s p a n } ( \nu _ { 1 } , \ldots , \nu _ { j } )$ 使得 $\nu \neq 0$ 且 $T \nu = 0$。于是 $T$ 不是单射的，这与我们（对这一方向）的假设 $T$ 可逆相矛盾。这一矛盾意味着我们关于 $\lambda _ { j } = 0$ 的假设必定为假。因此 $\lambda _ { j } \neq 0$，正如所愿。■

作为上述结果的一个例子，我们看到例 5.23 中的算子是可逆的。

遗憾的是，不存在从算子的矩阵精确计算其特征值的方法。然而，如果我们有幸找到一个基，使得算子关于该基的矩阵是上三角的，那么计算特征值的问题就变得微不足道，如下命题所示。

```txt
存在强大的数值技术，可以从算子的矩阵求出其特征值的良好近似。
```

## 5.32 由上三角矩阵确定特征值

假设 $T \in { \mathcal { L } } ( V )$ 关于 V 的某个基有上三角矩阵。那么 $T$ 的特征值恰好是该上三角矩阵对角线上的元素。

证明 假设 $\nu _ { 1 } , \ldots , \nu _ { n }$ 是 V 的一个基，$T$ 关于该基有上三角矩阵

$$
\mathcal {M} (T) = \left( \begin{array}{c c c c} \lambda_ {1} & & & * \\ & \lambda_ {2} & & \\ & & \ddots & \\ 0 & & & \lambda_ {n} \end{array} \right).
$$

令 $\lambda \in \mathbf { F }$。那么

$$
\mathcal {M} (T - \lambda I) = \left( \begin{array}{c c c c} \lambda_ {1} - \lambda & & & * \\ & \lambda_ {2} - \lambda & & \\ & & \ddots & \\ 0 & & & \lambda_ {n} - \lambda \end{array} \right).
$$

因此，$T - \lambda I$ 不可逆当且仅当 - 等于数 $\lambda _ { 1 } , \ldots , \lambda _ { n }$ 之一（由 5.30）。于是，- 是 T 的特征值当且仅当 - 等于数 $\lambda _ { 1 } , \ldots , \lambda _ { n }$ 之一。■

5.33 例 定义 $T \in \mathcal { L } ( \mathbf { F } ^ { 3 } )$ 为 $T ( x , y , z ) = ( 2 x + y , 5 y + 3 z , 8 z )$ $T ?$ 的特征值是什么？

解 T 关于标准基的矩阵是

$$
\mathcal {M} (T) = \left( \begin{array}{c c c} 2 & 1 & 0 \\ 0 & 5 & 3 \\ 0 & 0 & 8 \end{array} \right).
$$

因此 ${ \mathcal { M } } ( T )$ 是上三角矩阵。现在 5.32 表明 T 的特征值是 2、5 和 8。

一旦知道了 $\mathbf { F } ^ { n }$ 上算子的特征值，就可以用高斯消元法容易地求出特征向量。

1 设 $T \in { \mathcal { L } } ( V )$ 且存在正整数 n 使得 $T ^ { n } = 0$

(a) 证明 $I - T$ 可逆且

$$
(I - T) ^ {- 1} = I + T + \dots + T ^ {n - 1}.
$$

(b) 说明你会如何猜出上面的公式。

2 设 $T \in { \mathcal { L } } ( V )$ 且 $( T - 2 I ) ( T - 3 I ) ( T - 4 I ) = 0$。设 - 是 T 的特征值。证明 $\lambda = 2 \operatorname { o r } \lambda = 3 \operatorname { o r } \lambda = 4$

3 设 $T \in { \mathcal { L } } ( V )$ 且 $T ^ { 2 } = I$ 且 1 不是 T 的特征值。证明 $T = I .$

4 设 $P \in { \mathcal { L } } ( V )$ 且 $P ^ { 2 } = P$。证明 $V = { \mathrm { n u l l } } P \oplus$ range P。

5 设 $S , T \in { \mathcal { L } } ( V )$ 且 S 可逆。设 $p \in { \mathcal { P } } ( \mathbf { F } )$ 是多项式。证明

$$
p (S T S ^ {- 1}) = S p (T) S ^ {- 1}.
$$

6 设 $T \in { \mathcal { L } } ( V )$ 且 U 是 V 在 T 下不变子空间。证明对每个多项式 $p \in { \mathcal { P } } ( \mathbf { F } )$，U 在 $p ( T )$ 下不变。

7 设 $T \in { \mathcal { L } } ( V )$。证明 9 是 $T ^ { 2 }$ 的特征值当且仅当 3 或 3 是 T 的特征值。

8 给出一个 $T \in \mathcal { L } ( { \mathbf { R } } ^ { 2 } )$ 的例子，使得 $T ^ { 4 } = - 1$

9 设 V 是有限维的，$T \in { \mathcal { L } } ( V )$，且 $\nu \in V$ 满足 $\nu \neq 0$。设 p 是使 $p ( T ) \nu = 0$ 成立的最小次数的非零多项式。证明 p 的每个零点都是 T 的特征值。

10 设 $T \in { \mathcal { L } } ( V )$ 且 v 是 T 的对应于特征值 - 的特征向量。设 $p \in { \mathcal { P } } ( \mathbf { F } )$。证明 $p ( T ) \nu = p ( \lambda ) \nu$

11 设 $\mathbf { F } = \mathbf { C } , T \in \mathcal { L } ( V ) , p \in \mathcal { P } ( \mathbf { C } )$ 是多项式，且 $\alpha \in \mathbf { C }$。证明 α 是 $p ( T )$ 的特征值当且仅当对 T 的某个特征值 - 有 $\alpha = p ( \lambda )$。

12 证明若将 C 替换为 R，则上一习题中的结果不成立。

设 W 是复向量空间且 $T \in { \mathcal { L } } ( W )$ 没有特征值。证明 W 在 T 下不变的每个子空间要么是 f0g，要么是无限维的。

14 给出一个算子的例子，其关于某个基的矩阵对角线上只有 0，但该算子可逆。

[上面和下面的习题表明，如果没有假设所考虑的是上三角矩阵，5.30 就不成立。]

15 给出一个算子的例子，它关于某个基的矩阵对角线上只有非零数，但该算子不可逆。

16 使用将 $p \in \mathcal { P } _ { n } ( \mathbf { C } )$ 映到 $\big ( p ( T ) \big ) \nu \in V$ 的线性映射重写 5.21 的证明（并使用 3.23）。

17 使用将 $p \in \mathcal { P } _ { n ^ { 2 } } ( \mathbf { C } )$ 映到 $p ( T ) \in \mathcal { L } ( V )$ 的线性映射重写 5.21 的证明（并使用 3.23）。

18 设 V 是有限维复向量空间，且 $T \in { \mathcal { L } } ( V )$ 定义函数 $f \colon \mathbf { C }  \mathbf { R } \quad$ 为

$$
f (\lambda) = \dim \operatorname{range} (T - \lambda I).
$$

证明 f 不是连续函数。

设 V 是有限维的，dim V > 1，且 $T \in { \mathcal { L } } ( V )$ 。证明

$$
\{p (T): p \in \mathcal {P} (\mathbf {F}) \} \neq \mathcal {L} (V).
$$

设 V 是有限维复向量空间，且 $T \in { \mathcal { L } } ( V )$ 证明对每个 $k =$ 1; : : : ; dim V，T 都有一个维数为 k 的不变子空间。

## 5.C 特征空间与对角矩阵

## 5.34 定义 对角矩阵

对角矩阵是除对角线外处处为 0 的方阵。

## 5.35 例

$$
\left( \begin{array}{c c c} 8 & 0 & 0 \\ 0 & 5 & 0 \\ 0 & 0 & 5 \end{array} \right)
$$

是对角矩阵。

显然每个对角矩阵都是上三角的。一般来说，对角矩阵比上三角矩阵有更多的 $0 ^ { \circ } \mathrm { s }$。

如果一个算子关于某个基具有对角矩阵，那么对角线上的元素恰好是该算子的特征值；这可由 5.32 推出（或者对对角矩阵给出一个更简单的证明）。

## 5.36 定义 特征空间，$E ( \lambda , T )$

设 $T \in { \mathcal { L } } ( V )$ 且 $\lambda \in \mathbf { F }$。$T$ 对应于 - 的特征空间记作 $E ( \lambda , T )$，定义为

$$
E (\lambda , T) = \operatorname{null} (T - \lambda I).
$$

换言之，$E ( \lambda , T )$ 是 T 对应于 - 的所有特征向量连同 0 向量组成的集合。

对 $T \in { \mathcal { L } } ( V )$ 和 $\lambda \in \mathbf { F }$，特征空间 $E ( \lambda , T )$ 是 V 的子空间（因为 V 上每个线性映射的零空间都是 V 的子空间）。由定义可知，$\lambda$ 是 $T$ 的特征值当且仅当 $E ( \lambda , T ) \neq \{ 0 \}$

5.37 例 设算子 $T \in { \mathcal { L } } ( V )$ 关于 V 的基 $\nu _ { 1 } , \nu _ { 2 } , \nu _ { 3 }$ 的矩阵是上面例 5.35 中的矩阵。则

$$
E (8, T) = \operatorname{span} (v _ {1}), \quad E (5, T) = \operatorname{span} (v _ {2}, v _ {3}).
$$

如果 - 是算子 $T ~ \in ~ { \mathcal { L } } ( V )$ 的特征值，那么 $T$ 限制在 $E ( \lambda , T )$ 上就是乘以 - 的算子。

## 5.38 特征空间之和是直和

设 V 是有限维的且 $T ~ \in ~ { \mathcal { L } } ( V )$。又设 $\lambda _ { 1 } , \ldots , \lambda _ { m }$ 是 T 的互不相同的特征值。则

$$
E (\lambda_ {1}, T) + \dots + E (\lambda_ {m}, T)
$$

是直和。此外，

$$
\dim E \left(\lambda_ {1}, T\right) + \dots + \dim E \left(\lambda_ {m}, T\right) \leq \dim V.
$$

证明 为说明 $E ( \lambda _ { 1 } , T ) + \cdots + E ( \lambda _ { m } , T )$ 是直和，假设

$$
u _ {1} + \dots + u _ {m} = 0,
$$

其中每个 $u _ { j }$ 都属于 $E ( \lambda , T )$。由于对应于不同特征值的特征向量线性无关（见 5.10），这意味着每个 $u _ { j }$ 都等于 0。由此（利用 1.44）可知 $E ( \lambda _ { 1 } , T ) + \cdot \cdot \cdot + E ( \lambda _ { m } , T )$ 是直和，正如所愿。

现在

$$
\begin{array}{c} \dim E (\lambda_ {1}, T) + \dots + \dim E (\lambda_ {m}, T) = \dim \bigl (E (\lambda_ {1}, T) \oplus \dots \oplus E (\lambda_ {m}, T) \bigr) \\ \leq \dim V, \end{array}
$$

其中上面的等式由 2.C 节的习题 16 得出。

## 5.39 定义 可对角化的

若算子 $T ~ \in ~ { \mathcal { L } } ( V )$ 关于 V 的某个基具有对角矩阵，则称该算子是可对角化的。

5.40 例 定义 $T \in \mathcal { L } ( { \mathbf { R } } ^ { 2 } )$ 为

$$
T (x, y) = (4 1 x + 7 y, - 2 0 x + 7 4 y).
$$

T 关于 ${ \bf R } ^ { 2 }$ 的标准基的矩阵是

$$
\left( \begin{array}{c c} 4 1 & 7 \\ - 2 0 & 7 4 \end{array} \right),
$$

它不是对角矩阵。然而，T 是可对角化的，因为 T 关于基 $( 1 , 4 ) , ( 7 , 5 )$ 的矩阵是

$$
\left( \begin{array}{c c} 6 9 & 0 \\ 0 & 4 6 \end{array} \right),
$$

这一点你应该验证。

## 5.41 可对角化的等价条件

假设 $V$ 是有限维的且 $T \in { \mathcal { L } } ( V )$。令 $\lambda _ { 1 } , \ldots , \lambda _ { m }$ 表示 T 的互不相同的特征值。则以下条件等价：

(a) T 是可对角化的；

(b) V 有一个由 $T$ 的特征向量组成的基；

(c) 存在 $V ,$ 的 1 维子空间 $U _ { 1 } , \dots , U _ { n }$，每个都在 $T ,$ 下不变，使得

$$
V = U _ {1} \oplus \dots \oplus U _ {n};
$$

(d) $V = E ( \lambda _ { 1 } , T ) \oplus \cdots \oplus E ( \lambda _ { m } , T )$ ；

(e) dim $V = \dim E ( \lambda _ { 1 } , T ) + \cdots + \dim E ( \lambda _ { m } , T )$

证明 算子 $T \in { \mathcal { L } } ( V )$ 关于 V 的某个基 $\nu _ { 1 } , \ldots , \nu _ { n }$ 有对角矩阵

$$
\left( \begin{array}{c c c} \lambda_ {1} & & 0 \\ & \ddots & \\ 0 & & \lambda_ {n} \end{array} \right)
$$

当且仅当对每个 $j$ 都有 $T \nu _ { j } = \lambda _ { j } \nu _ { j }$。因此 (a) 与 (b) 等价。

假设 (b) 成立；于是 V 有一个由 T 的特征向量组成的基 $\nu _ { 1 } , \ldots , \nu _ { n }$。对每个 $j$，令 $U _ { j } = \operatorname { s p a n } ( \nu _ { j } )$。显然每个 $U _ { j }$ 都是 V 的 1 维子空间，且在 $T .$ 下不变。因为 $\nu _ { 1 } , \ldots , \nu _ { n }$ 是 $V ,$ 的基，所以 V 中的每个向量都可以唯一地写成 $\nu _ { 1 } , \ldots , \nu _ { n }$ 的线性组合。换言之，V 中的每个向量都可以唯一地写成和 $u _ { 1 } + \cdots + u _ { n }$，其中每个 $u _ { j }$ 都在 $U _ { j }$ 中。因此 $V = U _ { 1 } \oplus \cdots \oplus U _ { n }$。故 (b) 蕴含 (c)。

现在假设 (c) 成立；于是存在 $V ,$ 的 1 维子空间 $U _ { 1 } , \dots , U _ { n }$，它们在 T 下各自不变，使得 $V = U _ { 1 } \oplus \cdots \oplus U _ { n }$ 对每个 $j$，令 $\nu _ { j }$ 为 $U _ { j }$ 中的非零向量。那么每个 $\nu _ { j }$ 都是 $T .$ 的特征向量。因为 $V$ 中的每个向量都可以唯一地写成和 $u _ { 1 } + \cdots + u _ { n }$，其中每个 $u _ { j }$ 属于 $U _ { j }$（因此每个 $u _ { j }$ 都是 $\nu _ { j } )$ 的标量倍），我们看到 $\nu _ { 1 } , \ldots , \nu _ { n }$ 是 V 的一个基。因此 (c) 蕴含 (b)。

在证明的这一阶段，我们知道 (a)、(b) 和 (c) 全都等价。我们将通过证明 (b) 蕴含 (d)、(d) 蕴含 (e) 以及 (e) 蕴含 (b) 来完成证明。

假设 (b) 成立；于是 V 有一个由 T 的特征向量组成的基。因此 V 中的每个向量都是 T 的特征向量的线性组合，这意味着

$$
V = E \left(\lambda_ {1}, T\right) + \dots + E \left(\lambda_ {m}, T\right).
$$

现在 5.38 表明 (d) 成立。

(d) 蕴含 (e) 可由 2.C 节中的习题 16 立即推出。最后，假设 (e) 成立；于是

## 5.42

$$
\dim V = \dim E (\lambda_ {1}, T) + \dots + \dim E (\lambda_ {m}, T).
$$

选取每个 $E ( \lambda _ { j } , T )$ 的一个基；将所有这些基放在一起，构成 T 的特征向量的一个列表 $\nu _ { 1 } , \ldots , \nu _ { n }$，其中 n = dim V（由 5.42）。为证明这个列表线性无关，假设

$$
a _ {1} v _ {1} + \dots + a _ {n} v _ {n} = 0,
$$

其中 $a _ { 1 } , \dotsc , a _ { n } \in \mathbf { F }$。对每个 $j = 1 , \dots , m$，令 $u _ { j }$ 表示所有满足 $\nu _ { k } \in E ( \lambda _ { j } , T )$ 的项 $a _ { k } \nu _ { k }$ 之和。因此每个 $u _ { j }$ 都属于 $E ( \lambda _ { j } , T )$，并且

$$
u _ {1} + \dots + u _ {m} = 0.
$$

由于对应于不同特征值的特征向量线性无关（见 5.10），这意味着每个 $u _ { j }$ 都等于 0。由于每个 $u _ { j }$ 都是项 $a _ { k } \nu _ { k }$ 之和，其中 $\nu _ { k } { } ^ { \prime } { \mathfrak { s } }$ 被选为 $E ( \lambda _ { j } , T )$ 的一组基，这意味着所有 $\boldsymbol { a } _ { k } \boldsymbol { ^ { \mathbf { \acute { s } } } }$ 都等于 0。因此 $\nu _ { 1 } , \ldots , \nu _ { n }$ 线性无关，从而由 2.39 知它是 V 的一组基。于是 (e) 蕴含 (b)，证明完成。

遗憾的是，并非每个算子都是可对角化的。如下一个例子所示，即使在复向量空间上，这种令人遗憾的情形也可能出现。

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
5.43 例 证明由 $T(w, z) = (z, 0)$ 定义的算子 $T \in \mathcal{L}(\mathbf{C}^2)$ 不是可对角化的。解 正如你应当验证的，0 是 $T$ 的唯一特征值，并且还有 $E(0, T) = \{(w, 0) \in \mathbf{C}^2 : w \in \mathbf{C}\}$。因此容易看出 5.41 的条件 (b)、(c)、(d) 和 (e) 都不成立（当然，由于这些条件等价，只需检查其中一个不成立即可）。于是 5.41 的条件 (a) 也不成立，从而 $T$ 不是可对角化的。
</div>

下一个结果表明，如果一个算子具有与其定义域维数同样多的不同特征值，那么该算子是可对角化的。

## 5.44 足够多的特征值蕴含可对角化

如果 $T \in { \mathcal { L } } ( V )$ 有 dim V 个不同的特征值，那么 T 是可对角化的。

证明 假设 $T \in { \mathcal { L } } ( V )$ 有 dim V 个不同的特征值 $\lambda _ { 1 } , \dots , \lambda _ { \dim V }$ 对每个 $j$，令 $\nu _ { j } \in V$ 为对应于特征值 $\lambda _ { j }$ 的特征向量。由于对应于不同特征值的特征向量线性无关（见 $5 . 1 0 ) , \nu _ { 1 } , \dots , \nu _ { \dim V }$ 线性无关。V 中 dim V 个线性无关向量构成的列表是 $V$ 的一组基（见 2.39）；因此 $\nu _ { 1 } , \dots , \nu _ { \dim V }$ 是 V 的一组基。关于这组由特征向量构成的基，$T$ 具有对角矩阵。■

5.45 例 定义 $T \in \mathcal { L } ( \mathbf { F } ^ { 3 } )$ 为 $T ( x , y , z ) = ( 2 x + y , 5 y + 3 z , 8 z )$ 求 $\mathbf { F } ^ { 3 }$ 的一组基，使得 T 关于这组基具有对角矩阵。

解 关于标准基，T 的矩阵为

$$
\left( \begin{array}{c c c} 2 & 1 & 0 \\ 0 & 5 & 3 \\ 0 & 0 & 8 \end{array} \right).
$$

上面的矩阵是上三角的。因此由 5.32，T 的特征值为 2、5 和 8。因为 T 是维数为 3 的向量空间上的算子，且 T 有三个不同的特征值，5.44 保证存在 $\mathbf { F } ^ { 3 }$ 的一组基，使得 T 关于这组基具有对角矩阵。

为求出这组基，我们只需为每个特征值求出一个特征向量。换句话说，我们需要求出方程

$$
T (x, y, z) = \lambda (x, y, z)
$$

对于 $\lambda = 2$，然后对于 $\lambda = 5$，再对于 $\lambda = 8$。这些简单的方程很容易求解：对于 $\lambda = 2$，我们有特征向量 $( 1 , 0 , 0 )$；对于 $\lambda = 5$，我们有特征向量 .1; 3; 0/；对于 $\lambda = 8$，我们有特征向量 .1; 6; 6/。

因此 $( 1 , 0 , 0 ) , ( 1 , 3 , 0 ) , ( 1 , 6 , 6 )$ 是 $\mathbf { F } ^ { 3 }$ 的一个基，并且关于这个基，$T$ 的矩阵是

$$
\left( \begin{array}{c c c} 2 & 0 & 0 \\ 0 & 5 & 0 \\ 0 & 0 & 8 \end{array} \right).
$$

5.44 的逆命题不成立。例如，定义在三维空间 $\mathbf { F } ^ { 3 }$ 上的算子 T 由

$$
T (z _ {1}, z _ {2}, z _ {3}) = (4 z _ {1}, 4 z _ {2}, 5 z _ {3})
$$

给出，它只有两个特征值（4 和 5），但该算子关于标准基具有对角矩阵。

在后面的章节中，我们将找到一些附加条件，它们蕴含某些算子是 可对角化的。

## 习题 5.C

1 假设 $T \in { \mathcal { L } } ( V )$ 是可对角化的。证明 $V = { \mathrm { n u l l } } T \oplus$ 值域 T。

2 证明上述习题中命题的逆命题，或者给出逆命题的反例。

3 假设 V 是有限维的且 $T \in { \mathcal { L } } ( V )$。证明下列命题等价：

(a) V = 零空间 T ⊕ 值域 T。

(b) V = 零空间 T C 值域 T。

(c) 零空间 T \ 值域 T f0g。

4 给出一个例子，说明上述习题在去掉 V 是有限维的这一假设后不成立。

5 假设 V 是有限维复向量空间且 $T \in { \mathcal { L } } ( V )$。证明 T 是可对角化的当且仅当

$$
V = \operatorname{null} (T - \lambda I) \oplus \operatorname{range} (T - \lambda I)
$$

对每个 $\lambda \in \mathbf { C }$

6 设 V 是有限维的，$T \in { \mathcal { L } } ( V )$ 有 dim V 个互不相同的特征值，且 $S \in { \mathcal { L } } ( V )$ 与 $T$ 有相同的特征向量（不一定有相同的特征值）。证明 $S T = T S$

7 设 $T \in { \mathcal { L } } ( V )$ 关于 V 的某个基有对角矩阵 A，且 $\lambda \in \mathbf { F }$。证明 - 在 A 的对角线上恰好出现 dim $E ( \lambda , T )$ 次。

8 设 $T \in \mathcal { L } ( \mathbf { F } ^ { 5 } )$ 且 dim $E ( 8 , T ) = 4$。证明 $T - 2 I$ 或 $T - 6 I$ 是可逆的。
9 设 $T \in { \mathcal { L } } ( V )$ 是可逆的。证明对每个满足 $\lambda \neq 0$ 的 $\lambda \in \mathbf { F }$，都有 $E ( \lambda , T ) = E ( \frac { 1 } { \lambda } , T ^ { - 1 } )$

10 设 V 是有限维的，且 $T \in { \mathcal { L } } ( V )$。令 $\lambda _ { 1 } , \ldots , \lambda _ { m }$ 表示 T 的互不相同的非零特征值。证明

$$
\dim E (\lambda_ {1}, T) + \dots + \dim E (\lambda_ {m}, T) \leq \dim \text { range } T.
$$

11 验证例 5.40 中的断言。

12 设 R、$T \in \mathcal { L } ( \mathbf { F } ^ { 3 } )$ 都以 2、6、7 为特征值。证明存在可逆算子 $S \in \mathcal { L } ( \mathbf { F } ^ { 3 } )$ 使得 $R = S ^ { - 1 } T S$

13 求 R、$T \in \mathcal { L } ( \mathbf { F } ^ { 4 } )$，使得 R 和 T 都以 2、6、7 为特征值，R 和 T 没有其他特征值，且不存在可逆算子 $S \in \mathcal { L } ( \mathbf { F } ^ { 4 } )$ 使得 $R = S ^ { - 1 } T S$

14 求 $T \in \mathcal { L } ( \mathbf { C } ^ { 3 } )$，使得 6 和 7 是 T 的特征值，并且 T 关于 ${ \bf C } ^ { 3 }$ 的任何基都没有对角矩阵

15 假设 $T \in \mathcal { L } ( \mathbf { C } ^ { 3 } )$ 使得 6 和 7 是 T 的特征值。此外，假设 T 关于 ${ \bf C } ^ { 3 }$ 的任何基都没有对角矩阵。证明存在 $( x , y , z ) \in \mathbf { F } ^ { 3 }$ 使得 $T ( x , y , z ) = ( 1 7 + 8 x , { \sqrt { 5 } } + 8 y , 2 \pi + 8 z )$

16 斐波那契数列 $F _ { 1 } , F _ { 2 } , \ldots$ 定义为

$$
F _ {1} = 1, F _ {2} = 1, \quad \text { and } \quad F _ {n} = F _ {n - 2} + F _ {n - 1} \text {   for   } n \geq 3.
$$

定义 $T \in \mathcal { L } ( \mathbf { R } ^ { 2 } )$ 为 $T ( x , y ) = ( y , x + y )$

(a) 证明对每个正整数 n，$T ^ { n } ( 0 , 1 ) = \left( F _ { n } , F _ { n + 1 } \right)$。

(b) 求 T 的特征值。

(c) 求 ${ \bf R } ^ { 2 }$ 的一个由 T 的特征向量组成的基。

(d) 利用 (c) 的解计算 $T ^ { n } ( 0 , 1 )$。由此得出

$$
F _ {n} = \frac {1}{\sqrt {5}} \left[ \left(\frac {1 + \sqrt {5}}{2}\right) ^ {n} - \left(\frac {1 - \sqrt {5}}{2}\right) ^ {n} \right]
$$

对每个正整数 n 成立。

(e) 利用 (d) 得出：对每个正整数 n，斐波那契数 $F _ { n }$ 是最接近

$$
\frac {1}{\sqrt {5}} \left(\frac {1 + \sqrt {5}}{2}\right) ^ {n}.
$$

![](/images/b6f397c341d681cfe0fe282e518e3978bfc984e6f677b5b1268b2561ce0e3d56.jpg)

第

![](/images/d9b82c464828b7ff3d422d45a0c6f52715c7ec8bb9f54278a161e76766f147d5.jpg)  
一位妇女在讲授几何学，出自十四世纪欧几里得几何书的一个版本。