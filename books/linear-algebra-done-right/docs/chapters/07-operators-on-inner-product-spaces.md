# 第 7 章 内积空间上的算子

与内积空间相关的最深刻结果涉及我们现在要讨论的主题——内积空间上的算子。通过利用伴随的性质，我们将详细描述内积空间上的几类重要算子。

本章的一个新假设列在下面的第二个项目符号中：

7.1 记号 F，V

F 表示 R 或 C。

- V 和 W 表示 F 上的有限维内积空间。

## 本章学习目标

伴随

谱定理

正算子

等距同构

极分解

奇异值分解

## 7.A 自伴算子与正规算子

## 伴随

## 7.2 定义 伴随，$T ^ { * }$

假设 $T \in { \mathcal { L } } ( V , W )$。T 的伴随是函数 $T ^ { * } \colon W \to V$，使得

$$
\langle T v, w \rangle = \langle v, T ^ {*} w \rangle
$$

对每个 $\nu \in V$ 和每个 $w \in W .$ 成立

伴随一词在线性代数中还有另一种含义。本书不需要第二种含义。如果你在其他地方遇到伴随的第二种含义，请注意伴随的这两种含义彼此无关。

为了理解上述定义为何合理，假设 $T \in \mathcal { L } ( V , W )$ 固定 $w \in W .$ 考虑 V 上把 $\nu \in V$ 映到 $\langle T \nu , w \rangle$ 的线性泛函；这个线性泛函依赖于 T 和 w。由 Riesz 表示定理（6.42），V 中存在唯一一个向量，使得该线性泛函

由与该向量取内积给出。我们称这个唯一向量为 $T ^ { * } w$。换言之，$T ^ { * } w$ 是 V 中唯一满足 $\langle T \nu , w \rangle = \langle \nu , T ^ { * } w \rangle$ 对每个 $\nu \in V .$ 成立的向量

## 7.3 例 定义 $T \colon \mathbf { R } ^ { 3 }  \mathbf { R } ^ { 2 }$ 为

$$
T (x _ {1}, x _ {2}, x _ {3}) = (x _ {2} + 3 x _ {3}, 2 x _ {1}).
$$

求 $T ^ { * }$ 的公式。

解 这里 $T ^ { * }$ 将是一个从 ${ \bf R } ^ { 2 }$ 到 $\mathbf { R } ^ { 3 }$ 的函数。为计算 $T ^ { * } ,$，固定一点 $( y _ { 1 } , y _ { 2 } ) \in \mathbf { R } ^ { 2 }$。那么对每个 $( x _ { 1 } , x _ { 2 } , x _ { 3 } ) \in \mathbf { R } ^ { 3 }$，我们有

$$
\begin{array}{r l} & {\langle (x _ {1}, x _ {2}, x _ {3}), T ^ {*} (y _ {1}, y _ {2}) \rangle = \langle T (x _ {1}, x _ {2}, x _ {3}), (y _ {1}, y _ {2}) \rangle} \\ & {\qquad = \langle (x _ {2} + 3 x _ {3}, 2 x _ {1}), (y _ {1}, y _ {2}) \rangle} \\ & {\qquad = x _ {2} y _ {1} + 3 x _ {3} y _ {1} + 2 x _ {1} y _ {2}} \\ & {\qquad = \langle (x _ {1}, x _ {2}, x _ {3}), (2 y _ {2}, y _ {1}, 3 y _ {1}) \rangle .} \end{array}
$$

因此

$$
T ^ {*} (y _ {1}, y _ {2}) = (2 y _ {2}, y _ {1}, 3 y _ {1}).
$$

7.4 例 固定 $u \in V$ 和 $x \in W .$。定义 $T \in { \mathcal { L } } ( V , W )$ 为

$$
T v = \langle v, u \rangle x
$$

对每个 $\nu \in V .$。求 $T ^ { * } .$ 的公式。

解 固定 $w \in W .$。那么对每个 $\nu \in V$，我们有

$$
\begin{array}{r l} \langle v, T ^ {*} w \rangle & = \langle T v, w \rangle \\ & = \big \langle \langle v, u \rangle x, w \big \rangle \\ & = \langle v, u \rangle \langle x, w \rangle \\ & = \big \langle v, \langle w, x \rangle u \big \rangle . \end{array}
$$

因此

$$
T ^ {*} w = \langle w, x \rangle u.
$$

在上面两个例子中，$T ^ { * }$ 结果不仅是一个函数，而且是一个线性映射。一般情形下也是如此，如下一个结果所示。

接下来两个结果的证明使用一个共同技巧：把 $T ^ { * }$ 从内积的一侧移到另一侧，成为 $T$。

7.5 伴随是线性映射

若 $T \in { \mathcal { L } } ( V , W )$，则 $T ^ { * } \in { \mathcal { L } } ( W , V )$

证明 假设 $T \in { \mathcal { L } } ( V , W )$。固定 $w _ { 1 } , w _ { 2 } \in W .$。若 $\nu \in V ,$，则

$$
\begin{array}{r l} \langle v, T ^ {*} (w _ {1} + w _ {2}) \rangle & = \langle T v, w _ {1} + w _ {2} \rangle \\ & = \langle T v, w _ {1} \rangle + \langle T v, w _ {2} \rangle \\ & = \langle v, T ^ {*} w _ {1} \rangle + \langle v, T ^ {*} w _ {2} \rangle \\ & = \langle v, T ^ {*} w _ {1} + T ^ {*} w _ {2} \rangle , \end{array}
$$

这表明 $T ^ { * } ( w _ { 1 } + w _ { 2 } ) = T ^ { * } w _ { 1 } + T ^ { * } w _ { 2 }$

固定 $w \in W$ 和 $\lambda \in \mathbf { F } . \operatorname { I f } \nu \in V ,$，则

$$
\begin{array}{r l} \langle v, T ^ {*} (\lambda w) \rangle & = \langle T v, \lambda w \rangle \\ & = \bar {\lambda} \langle T v, w \rangle \\ & = \bar {\lambda} \langle v, T ^ {*} w \rangle \\ & = \langle v, \lambda T ^ {*} w \rangle , \end{array}
$$

这表明 $T ^ { * } ( \lambda w ) = \lambda T ^ { * } w$

因此 $T ^ { * }$ 是线性映射，正如所要求的那样。

7.6 伴随的性质

(a) 对所有 S，$( S + T ) ^ { * } = S ^ { * } + T ^ { * }$；$T \in { \mathcal { L } } ( V , W )$；

(b) 对所有 $\lambda \in \mathbf { F }$ 和 $T \in { \mathcal { L } } ( V , W )$，$( \lambda T ) ^ { * } = { \bar { \lambda } } T ^ { * }$；

(c) 对所有 $T \in { \mathcal { L } } ( V , W )$，$( T ^ { * } ) ^ { * } = T$；

(d) $I ^ { * } = I ,$，其中 I 是 $V$ 上的恒等算子

(e) 对所有 $( S T ) ^ { * } = T ^ { * } S ^ { * }$ 和 $T \in { \mathcal { L } } ( V , W )$ 有 $S \in { \mathcal { L } } ( W , U )$（这里 U 是 F 上的内积空间）。

证明

(a) 设 S；$T \in { \mathcal { L } } ( V , W )$。若 $\nu \in V$ 且 $w \in W ,$，则

$$
\begin{array}{r l} \langle v, (S + T) ^ {*} w \rangle & = \langle (S + T) v, w \rangle \\ & = \langle S v, w \rangle + \langle T v, w \rangle \\ & = \langle v, S ^ {*} w \rangle + \langle v, T ^ {*} w \rangle \\ & = \langle v, S ^ {*} w + T ^ {*} w \rangle . \end{array}
$$

因此 $( S + T ) ^ { * } w = S ^ { * } w + T ^ { * } w ,$，正如所愿。

(b) 设 $\lambda \in \mathbf { F }$ 且 $T \in { \mathcal { L } } ( V , W )$。若 $\nu \in V$ 且 $w \in W ,$，则

$$
\langle v, (\lambda T) ^ {*} w \rangle = \langle \lambda T v, w \rangle = \lambda \langle T v, w \rangle = \lambda \langle v, T ^ {*} w \rangle = \langle v, \bar {\lambda} T ^ {*} w \rangle .
$$

因此 $( \lambda T ) ^ { * } w = \bar { \lambda } T ^ { * } w .$，正如所愿。

(c) 设 $T \in { \mathcal { L } } ( V , W )$。若 $\nu \in V$ 且 $w \in W ,$，则

$$
\langle w, (T ^ {*}) ^ {*} v \rangle = \langle T ^ {*} w, v \rangle = \overline {{\langle v , T ^ {*} w \rangle}} = \overline {{\langle T v , w \rangle}} = \langle w, T v \rangle .
$$

因此 $( T ^ { * } ) ^ { * } \nu = T \nu .$，正如所愿。

(d) 若 $\nu , u \in V ,$，则

$$
\langle v, I ^ {*} u \rangle = \langle I v, u \rangle = \langle v, u \rangle .
$$

因此 $I ^ { * } u = u .$，正如所愿。

(e) 设 $T \in { \mathcal { L } } ( V , W )$ 且 $S \in { \mathcal { L } } ( W , U )$。若 $\nu \in V$ 且 $u \in U ,$，则

$$
\langle v, (S T) ^ {*} u \rangle = \langle S T v, u \rangle = \langle T v, S ^ {*} u \rangle = \langle v, T ^ {*} (S ^ {*} u) \rangle .
$$

因此 $( S T ) ^ { * } u = T ^ { * } ( S ^ { * } u )$，正如所愿。

下一个结果展示了线性映射及其伴随的零空间与值域之间的关系。证明中使用的符号 () 表示 ${ } ^ { 6 6 } \mathrm { \ddot { 1 } f }$ 且仅表示 $\mathrm { i f } ^ { \dag }$；该符号也可以读作「等价于」。

7.7 $T ^ { * }$ 的零空间与值域

假设 $T \in { \mathcal { L } } ( V , W )$。则

(a) null $T ^ { * } = ( { \mathrm { r a n g e } } T ) ^ { \perp } ;$

(b) range $T ^ { * } = ( \mathrm { n u l l } T ) ^ { \perp } ;$；

(c) null $T = ( { \mathrm { r a n g e } } T ^ { * } ) ^ { \perp } { \mathrm { ; } }$；

(d) range $T = ( \mathrm { n u l l } T ^ { * } ) ^ { \perp }$

证明 我们先证明 (a)。设 $w \in W .$。则

$$
\begin{array}{l} w \in \text { null }   T ^ {*} \iff T ^ {*} w = 0 \\ \qquad \iff \langle v, T ^ {*} w \rangle = 0 \text { for   all } v \in V \\ \qquad \iff \langle T v, w \rangle = 0 \text { for   all } v \in V \\ \qquad \iff w \in (\text { range }   T) ^ {\perp}. \end{array}
$$

因此 null $T ^ { * } = ( { \mathrm { r a n g e } } T ) ^ { \perp }$，这就证明了 (a)。

如果对 (a) 的两边取正交补，就得到 (d)，其中用到了 6.51。在 (a) 中用 $T ^ { * }$ 替换 T 便得到 (c)，其中用到了 7.6(c)。最后，在 (d) 中用 $T ^ { * }$ 替换 T 便得到 (b)。■

## 7.8 定义 共轭转置

一个 m 行 n 列矩阵的共轭转置，是交换其行与列、然后对每个元素取复共轭所得到的 n 行 m 列矩阵。

## 7.9 例

矩阵 $\left( \begin{array} { l l l } { 2 } & { 3 + 4 i } & { 7 } \\ { 6 } & { 5 } & { 8 i } \end{array} \right)$ 的共轭转置是矩阵

$$
\left( \begin{array}{c c} 2 & 6 \\ 3 - 4 i & 5 \\ 7 & - 8 i \end{array} \right).
$$

$I f \mathbf { F } = \mathbf { R }$，那么矩阵的共轭转置与其转置相同，而转置是通过交换行和列得到的矩阵。

线性映射的伴随不依赖于基的选择。这解释了为什么本书强调线性映射的伴随而不是矩阵的共轭转置。

下一个结果表明如何从 $T .$ 的矩阵计算 $T ^ { * }$ 的矩阵

注意：请记住，下面的结果仅适用于我们处理标准正交基的情形。对于非标准正交基，$T ^ { * }$ 的矩阵不一定等于 $T .$ 的矩阵的共轭转置

## 7.10 $T ^ { * }$ 的矩阵

设 $T \in { \mathcal { L } } ( V , W )$。假设 $e _ { 1 } , \ldots , e _ { n }$ 是 $V$ 的标准正交基，且 $f _ { 1 } , \ldots , f _ { m }$ 是 W 的标准正交基。那么

$$
\mathcal {M} \big (T ^ {*}, (f _ {1}, \dots , f _ {m}), (e _ {1}, \dots , e _ {n}) \big)
$$

是……的共轭转置

$$
\mathcal {M} \big (T, (e _ {1}, \dots , e _ {n}), (f _ {1}, \dots , f _ {m}) \big).
$$

证明 在本证明中，我们将用 ${ \mathcal { M } } ( T )$ 代替较长的表达式 $\mathcal { M } \big ( T , ( e _ { 1 } , \ldots , e _ { n } ) , ( f _ { 1 } , \ldots , f _ { m } ) \big )$；我们也将用 ${ \mathcal { M } } ( T ^ { * } )$ 代替 $\mathcal { M } \big ( T ^ { * } , ( f _ { 1 } , \dots , f _ { m } ) , ( e _ { 1 } , \dots , e _ { n } ) \big )$

-回忆一下，我们通过将 $T e _ { k }$ 写成 $f _ { j } \mathrm { \mathrm { ' s } } ;$ 的线性组合来得到 ${ \mathcal { M } } ( T )$ 的第 $k ^ { \mathrm { { t h } } }$ 列；这个线性组合中使用的标量随后成为 ${ \mathcal { M } } ( T )$ 的第 $k ^ { \mathrm { { t h } } }$ 列。因为 $f _ { 1 } , \ldots , f _ { m }$ 是 $W ,$ 的标准正交基，我们知道如何将 $T e _ { k }$ 写成 $f _ { j } \mathrm { ' s }$ 的线性组合（见 6.30）：

$$
T e _ {k} = \langle T e _ {k}, f _ {1} \rangle f _ {1} + \dots + \langle T e _ {k}, f _ {m} \rangle f _ {m}.
$$

因此，${ \mathcal { M } } ( T )$ 的第 $j$ 行、第 $k$ 列的元素是 $\langle T e _ { k } , f _ { j } \rangle$

将 $T$ 替换为 $T ^ { * }$ 并交换 $e \mathrm { { : } } \mathrm { { s } }$ 与 $f ^ { \ast } { \mathbf { s } }$ 所扮演的角色，我们看到 $\mathcal { M } ( T ^ { * } )$ 的第 $j$ 行、第 $k$ 列的元素是 $\langle T ^ { * } f _ { k } , e _ { j } \rangle$，它等于 $\langle f _ { k } , T e _ { j } \rangle$，又等于 $\overline { { \langle T e _ { j } , f _ { k } \rangle } }$，还等于 ${ \mathcal { M } } ( T )$ 的第 $k$ 行、第 $j$ 列元素的复共轭。换句话说，$\mathcal { M } ( T ^ { * } )$ 是 ${ \mathcal { M } } ( T )$ 的共轭转置

## 自伴算子

现在我们将注意力转向内积空间上的算子。因此，我们不再考虑从 V 到 W 的线性映射，而是关注从 V 到 V 的线性映射；回忆一下，这样的线性映射称为算子。

## 7.11 定义 自伴的

算子 $T \in { \mathcal { L } } ( V )$ 称为自伴的，如果 $T = T ^ { * }$。换言之，$T \in { \mathcal { L } } ( V )$ 是自伴的当且仅当

$$
\langle T v, w \rangle = \langle v, T w \rangle
$$

对所有 $\nu , w \in V .$ 成立。

7.12 例 设 $T$ 是 $\mathbf { F } ^ { 2 }$ 上的算子，其（关于标准基的）矩阵为

$$
\left( \begin{array}{c c} 2 & b \\ 3 & 7 \end{array} \right).
$$

求所有数 b，使得 T 是自伴的。

解 算子 T 是自伴的当且仅当 $b \ = \ 3$（因为 $\mathcal { M } ( T ) = \mathcal { M } ( T ^ { * } )$ 当且仅当 $b = 3$；回忆 ${ \mathcal { M } } ( T ^ { * } )$ 是 ${ \mathcal { M } } ( T ) { \mathrm { - s e e } } 7 { \mathrm { . } } 1 0 )$ 的共轭转置）。

你应当验证：两个自伴算子之和是自伴的，且实数标量与自伴算子的乘积是自伴的。

一个值得记住的良好类比（尤其当 $\mathbf { F } = \mathbf { C } )$ 时）是：${ \mathcal { L } } ( V )$ 上的伴随所起的作用类似于 C 上的复共轭。复数 z 是实数当且仅当 $z = \bar { z }$；因此自伴算子 $( T = T ^ { * } )$ 类似于实数。

一些数学家使用 Hermitian 一词而不是自伴的，以纪念法国数学家 Charles Hermite，他于 1873 年发表了第一个证明：e 不是任何整系数多项式的零点。

我们将看到，上述类比反映在自伴算子的一些重要性质中，从下一个结果中的特征值开始。

若 $\mathbf { F } = \mathbf { R }$，则按定义每个特征值都是实数，因此下一个结果只在 $\mathbf { F } = \mathbf { C }$ 时才有意义。

## 7.13 自伴算子的特征值是实数

自伴算子的每个特征值都是实数。

证明 设 T 是 V 上的自伴算子。设 - 是 T 的一个特征值，并设 v 是 V 中的非零向量，使得 $T \nu = \lambda \nu .$。则

$$
\lambda \| v \| ^ {2} = \langle \lambda v, v \rangle = \langle T v, v \rangle = \langle v, T v \rangle = \langle v, \lambda v \rangle = \bar {\lambda} \| v \| ^ {2}.
$$

因此 $\lambda = \bar { \lambda }$，这意味着 - 是实数，正如所愿。

下一个结果对实内积空间不成立。例如，考虑算子 $T \in \mathcal { L } ( { \mathbf { R } } ^ { 2 } )$，它是绕原点逆时针旋转 $9 0 ^ { \circ }$；因此 $T ( x , y ) = ( - y , x )$。显然，对每个 $ { \boldsymbol \nu } \in { \mathbf { R } ^ { 2 } }$，$T \nu$ 都与 v 正交，尽管 $T \neq 0 .$

## 7.14 在 C 上，对所有 v 都有 Tv 与 v 正交只对 0 算子成立

设 V 是复内积空间，且 $T \in { \mathcal { L } } ( V )$。假设

$$
\langle T v, v \rangle = 0
$$

对所有 $\nu \in V .$ 成立。则 $T = 0$

证明 我们有

$$
\begin{array}{c} \langle T u, w \rangle = \frac {\langle T (u + w) , u + w \rangle - \langle T (u - w) , u - w \rangle}{4} \\ + \frac {\langle T (u + i w) , u + i w \rangle - \langle T (u - i w) , u - i w \rangle}{4}   i \end{array}
$$

对所有的 $u , w \in V ,$，这可以通过计算右侧来验证。注意右侧的每一项都具有 $\langle T \nu , \nu \rangle$ 的形式，其中 $\nu \in V .$ 是适当的。因此我们的假设蕴含对所有 u 有 $\langle T u , w \rangle = 0$；$w \in V .$。这意味着 $T = 0 ( { \mathrm { t a k e } } w = T u )$

下一个结果对实内积空间不成立，考虑实内积空间上任何非自伴的算子即可看出这一点。

7.15 在 C 上，$\langle T \nu , \nu \rangle$ 对所有 v 为实数仅对自伴算子成立

假设 V 是复内积空间且 $T \in { \mathcal { L } } ( V )$。那么 T 是自伴的当且仅当

$$
\langle T v, v \rangle \in \mathbf {R}
$$

对每个 $\nu \in V .$ 成立

证明 令 $\nu \in V .$。那么

$$
\langle T v, v \rangle - \overline {{\langle T v , v \rangle}} = \langle T v, v \rangle - \langle v, T v \rangle = \langle T v, v \rangle - \langle T ^ {*} v, v \rangle = \langle (T - T ^ {*}) v, v \rangle .
$$

如果对每个 $\nu \in V ,$ 有 $\left. T \nu , \nu \right. \in \mathbf { R }$，那么上述方程的左侧等于 0，所以对每个 $\nu \in V .$ 有 $\langle ( T - T ^ { * } ) \nu , \nu \rangle = 0$。这意味着 $T - T ^ { * } = 0$（由 7.14）。因此 T 是自伴的。

反之，如果 T 是自伴的，那么上述方程的右侧等于 0，所以对每个 $\nu \in V .$ 有 $\langle T \nu , \nu \rangle = { \overline { { \langle T \nu , \nu \rangle } } }$。这意味着对每个 $\nu \in V ,$ 有 $\left. T \nu , \nu \right. \in \mathbf { R }$，正如所愿。■

在实内积空间 V 上，非零算子 T 可能对所有 $\nu \in V .$ 满足 $\langle T \nu , \nu \rangle = 0$。然而，下一个结果表明这对自伴算子不可能发生。

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
7.16 若对所有 $v$ 都有 $T = T^{*}$ 且 $\langle Tv, v \rangle = 0$，则 $T = 0$。假设 $T$ 是 $V$ 上的自伴算子，且对所有 $v \in V$ 都有 $\langle Tv, v \rangle = 0$。则 $T = 0$。
</div>

证明 当 V 是复内积空间时，我们已经证明了这一点（无需假设 T 是自伴的）（见 7.14）。因此我们可以假设 V 是实内积空间。若 u；$w \in V ,$，则

## 7.17

$$
\langle T u, w \rangle = \frac {\langle T (u + w) , u + w \rangle - \langle T (u - w) , u - w \rangle}{4};
$$

这可以通过使用方程

$$
\langle T w, u \rangle = \langle w, T u \rangle = \langle T u, w \rangle ,
$$

计算右侧来证明，其中第一个等号成立是因为 T 是自伴的，第二个等号成立是因为我们在实内积空间中工作。

7.17 右侧的每一项都具有 $\langle T \nu , \nu \rangle$ 的形式，其中 v 取适当的值。因此对所有 $u , w \in V .$ 都有 $\langle T u , w \rangle = 0$。这意味着 $T = 0 ( { \mathrm { t a k e } } w = T u )$。

## 正规算子

## 7.18 定义 正规

- 内积空间上的算子如果与其伴随可交换，则称为正规的。

- 换言之，$T \in { \mathcal { L } } ( V )$ 是正规的，如果

$$
T T ^ {*} = T ^ {*} T.
$$

显然每个自伴算子都是正规的，因为如果 T 是自伴的，则 $T ^ { * } = T .$

7.19 例 设 $T$ 是 $\mathbf { F } ^ { 2 }$ 上的算子，其（关于标准基的）矩阵为

$$
\left( \begin{array}{c c} 2 & - 3 \\ 3 & 2 \end{array} \right).
$$

证明 T 不是自伴的，且 T 是正规的。

解 这个算子不是自伴的，因为第 2 行第 1 列的条目（等于 3）不等于第 1 行第 2 列的条目（等于 3）的复共轭。

$T T ^ { * }$ 的矩阵等于

$$
\left( \begin{array}{c c} 2 & - 3 \\ 3 & 2 \end{array} \right) \left( \begin{array}{c c} 2 & 3 \\ - 3 & 2 \end{array} \right), \text {   which   equals   } \left( \begin{array}{c c} 1 3 & 0 \\ 0 & 1 3 \end{array} \right).
$$

类似地，$T ^ { * } T$ 的矩阵等于

$$
\left( \begin{array}{c c} 2 & 3 \\ - 3 & 2 \end{array} \right) \left( \begin{array}{c c} 2 & - 3 \\ 3 & 2 \end{array} \right), \text {   which   equals   } \left( \begin{array}{c c} 1 3 & 0 \\ 0 & 1 3 \end{array} \right).
$$

因为 $T T ^ { * }$ 和 $T ^ { * } T$ 有相同的矩阵，我们看到 $T T ^ { * } = T ^ { * } T .$ 因此 T 是正规的。

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
下一个结果表明，对每个正规算子 $T$，都有 null $T =$ null $T^{*}$。
</div>

在下一节中，我们将看到为什么正规算子值得特别关注。

下一个结果给出了正规算子的一个简单刻画。

## 7.20 T 是正规的当且仅当对所有 v 都有 $\| T \nu \| = \| T ^ { * } \nu \|$

算子 $T \in { \mathcal { L } } ( V )$ 是正规的当且仅当

$$
\| T v \| = \| T ^ {*} v \|
$$

对所有 $\nu \in V .$

证明 设 $T \in { \mathcal { L } } ( V )$。我们将同时证明这个结果的两个方向。注意

$$
\begin{array}{l} T \text {   is   normal   } \Longleftrightarrow T ^ {*} T - T T ^ {*} = 0 \\ \qquad \Longleftrightarrow \langle (T ^ {*} T - T T ^ {*}) v, v \rangle = 0 \quad \text { for   all   } v \in V \\ \qquad \Longleftrightarrow \langle T ^ {*} T v, v \rangle = \langle T T ^ {*} v, v \rangle \quad \text { for   all   } v \in V \\ \qquad \Longleftrightarrow \| T v \| ^ {2} = \| T ^ {*} v \| ^ {2} \quad \text { for   all   } v \in V, \end{array}
$$

其中我们使用了 7.16 来确立第二个等价关系（注意算子 $T ^ { * } T - T T ^ { * }$ 是自伴的）。上述第一个条件与最后一个条件的等价性给出了所需结果。■

将下一个推论与习题 2 进行比较。该习题指出，每个算子的伴随的特征值（作为集合）等于该算子的特征值的复共轭。该习题没有提及特征向量，因为一个算子与其伴随可能具有不同的特征向量。然而，下一个推论表明，正规算子与其伴随具有相同的特征向量。

## 7.21 对于正规的 T，T 与 $T ^ { * }$ 具有相同的特征向量

假设 $T \in { \mathcal { L } } ( V )$ 是正规的，且 $\nu \in V$ 是 $T$ 的特征向量，特征值为 -。那么 v 也是 $T ^ { * }$ 的特征向量，特征值为 $\bar { \lambda }$

证明 因为 $T$ 是正规的，所以 $T - \lambda I ,$ 也是正规的，这一点你应该验证。利用 7.20，我们有

$$
0 = \| (T - \lambda I) v \| = \| (T - \lambda I) ^ {*} v \| = \| (T ^ {*} - \bar {\lambda} I) v \|.
$$

因此 v 是 $T ^ { * }$ 的特征向量，特征值为 $\bar { \lambda }$，正如所需。

因为每个自伴算子都是正规的，所以下一个结果特别适用于自伴算子。

## 7.22 正规算子的正交特征向量

假设 $T \in { \mathcal { L } } ( V )$ 是正规的。那么 $T$ 对应于不同特征值的特征向量是正交的。

证明 假设 α；$\beta$ 是 T 的不同特征值，对应的特征向量为 u；v。于是 $T u = \alpha u$ 且 $T \nu = \beta \nu$。由 7.21 我们有 $T ^ { * } \nu = \bar { \beta } \nu$。因此

$$
\begin{array}{r l} & {(\alpha - \beta) \langle u, v \rangle = \langle \alpha u, v \rangle - \langle u, \bar {\beta} v \rangle} \\ & {\qquad = \langle T u, v \rangle - \langle u, T ^ {*} v \rangle} \\ & {\qquad = 0.} \end{array}
$$

因为 $\alpha \neq \beta$，上述等式蕴含 $\langle u , \nu \rangle = 0$。因此 u 和 v 正交，正如所愿。■

## 习题 7.A

1 假设 n 是正整数。定义 $T \in { \mathcal { L } } ( \mathbf { F } ^ { n } )$ 为

$$
T (z _ {1}, \dots , z _ {n}) = (0, z _ {1}, \dots , z _ {n - 1}).
$$

求 $T ^ { * } ( z _ { 1 } , \ldots , z _ { n } )$ 的公式。

2 假设 $T \in { \mathcal { L } } ( V )$ 且 $\lambda \in \mathbf { F }$。证明 - 是 T 的特征值当且仅当 $\bar { \lambda }$ 是 $T ^ { * }$ 的特征值。

3 假设 $T \in { \mathcal { L } } ( V )$ 且 U 是 V 的子空间。证明 U 在 T 下不变当且仅当 $U ^ { \perp }$ 在 $T ^ { * }$ 下不变。

4 假设 $T \in { \mathcal { L } } ( V , W )$。证明

(a) T 是单射的当且仅当 $T ^ { * }$ 是满射的；

(b) T 是满射的当且仅当 $T ^ { * }$ 是单射的。

5 证明

$$
\dim \operatorname{null} T ^ {*} = \dim \operatorname{null} T + \dim W - \dim V
$$

以及

$$
\dim \text { range } T ^ {*} = \dim \text { range } T
$$

对每个 $T \in { \mathcal { L } } ( V , W )$ 成立。

6 通过定义

$$
\langle p, q \rangle = \int_ {0} ^ {1} p (x) q (x) d x.
$$

使 $\mathcal { P } _ { 2 } ( \mathbf { R } )$ 成为内积空间。定义 $T \in \mathcal { L } \big ( \mathcal { P } _ { 2 } ( { \bf R } ) \big )$ 为 $T ( a _ { 0 } + a _ { 1 } x + a _ { 2 } x ^ { 2 } ) = a _ { 1 } x .$

(a) 证明 T 不是自伴的。

(b) T 关于基 $( 1 , x , x ^ { 2 } )$ 的矩阵是

$$
\left( \begin{array}{c c c} 0 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 0 \end{array} \right).
$$

该矩阵等于其共轭转置，尽管 T 不是自伴的。解释为什么这并不矛盾。

7 设 $S , T \in { \mathcal { L } } ( V )$ 是自伴的。证明 ST 是自伴的当且仅当 $S T = T S$

8 设 V 是实内积空间。证明 V 上自伴算子的集合是 ${ \mathcal { L } } ( V )$ 的子空间。

9 设 V 是复内积空间，且 $V \neq \{ 0 \}$。证明 V 上自伴算子的集合不是 ${ \mathcal { L } } ( V )$ 的子空间。

10 设 dim $V \geq 2$。证明 V 上正规算子的集合不是 ${ \mathcal { L } } ( V )$ 的子空间。

11 设 $P \in { \mathcal { L } } ( V )$ 满足 $P ^ { 2 } = P$。证明存在 V 的子空间 U 使得 $P = P _ { U }$ 当且仅当 P 是自伴的。

12 设 T 是 V 上的正规算子，且 3 和 4 是 T 的特征值。证明存在向量 $\nu \in V$ 使得 $\| \nu \| = { \sqrt { 2 } }$ 且 $\| T \nu \| = 5$

13 给出一个算子 $T \in \mathcal { L } ( \mathbf { C } ^ { 4 } )$ 的例子，使得 T 是正规的但不是自伴的。

14 设 T 是 V 上的正规算子。又设 v；$w \in V$ 满足方程

$$
\| v \| = \| w \| = 2, \quad T v = 3 v, \quad T w = 4 w.
$$

证明 $\| T ( \nu + w ) \| = 1 0$

15 固定 $u , x \in V .$ 定义 $T \in { \mathcal { L } } ( V )$ 为

$$
T v = \langle v, u \rangle x
$$

对每个 $\nu \in V .$

(a) 假设 $\mathbf { F } = \mathbf { R }$。证明 $T$ 是自伴的当且仅当 $u , x$ 线性相关。

(b) 证明 T 是正规的当且仅当 u; x 线性相关。

假设 $T \in { \mathcal { L } } ( V )$ 是正规的。证明

$$
\text { range } T = \text { range } T ^ {*}.
$$

17 假设 $T \in { \mathcal { L } } ( V )$ 是正规的。证明

$$
\text { null } T ^ {k} = \text { null } T \quad \text { and } \quad \text { range } T ^ {k} = \text { range } T
$$

对每个正整数 k。

18 证明或给出反例：如果 $T \in { \mathcal { L } } ( V )$ 且存在 V 的一个标准正交基 $e _ { 1 } , \ldots , e _ { n }$ 使得对每个 $j$ 都有 $\| T e _ { j } \| = \| T ^ { * } e _ { j } \|$，那么 T 是正规的。

19 假设 $T \in \mathcal { L } ( \mathbf { C } ^ { 3 } )$ 是正规的且 $T ( 1 , 1 , 1 ) \ : = \ : ( 2 , 2 , 2 )$。假设 $( z _ { 1 } , z _ { 2 } , z _ { 3 } ) \in \mathrm { n u l l } \ T .$ 证明 $z _ { 1 } + z _ { 2 } + z _ { 3 } = 0$

20 设 $T \in { \mathcal { L } } ( V , W )$ 且 $\mathbf { F } = \mathbf { R }$。令 $\Phi _ { V }$ 为 6.B 节习题 17 给出的从 V 到对偶空间 $V ^ { \prime }$ 的同构，并令 $\Phi _ { W }$ 为从 $W$ 到 $W ^ { \prime } .$ 的相应同构。证明：如果用 $\Phi _ { V }$ 和 $\Phi _ { W }$ 将 $V$ 和 W 分别等同于 $V ^ { \prime }$ 和 $W ^ { \prime } ,$，那么 $T ^ { * }$ 等同于对偶映射 $T ^ { \prime } .$。更确切地说，证明 $\Phi _ { V } \circ T ^ { * } = T ^ { \prime } \circ \Phi _ { W } .$

21 固定正整数 n。在 $[ - \pi , \pi ]$ 上连续实值函数的内积空间（内积为

$$
\langle f, g \rangle = \int_ {- \pi} ^ {\pi} f (x) g (x) d x,
$$

）中，令

$$
V = \operatorname{span} (1, \cos x, \cos 2 x, \dots , \cos n x, \sin x, \sin 2 x, \dots , \sin n x).
$$

(a) 通过 $D f = f ^ { \prime } .$ 定义 $D \in { \mathcal { L } } ( V )$。证明 $D ^ { * } = - D$。由此得出 $D$ 是正规的但不是自伴的。

(b) 通过 $T f = f ^ { \prime \prime } .$ 定义 $T \in { \mathcal { L } } ( V )$。证明 T 是自伴的。

## 7.B 谱定理

回忆一下，对角矩阵是除对角线外处处为 0 的方阵。还要回忆，V 上的算子在某个基下具有对角矩阵，当且仅当该基由该算子的特征向量组成（见 5.41）。

V 上最好的算子是那些存在 V 的一个标准正交基，使得该算子关于这个基具有对角矩阵的算子。这些恰好是满足以下条件的算子 $T \in { \mathcal { L } } ( V )$：存在由 T 的特征向量组成的 V 的标准正交基。本节的目标是证明谱定理，该定理将这些算子刻画为当 $\mathbf { F } = \mathbf { C }$ 时的正规算子以及当 $\mathbf { F } = \mathbf { R }$ 时的自伴算子。谱定理大概是研究内积空间上算子时最有用的工具。

由于谱定理的结论依赖于 F，我们将把谱定理分成两部分，称为复谱定理和实谱定理。正如线性代数中常见的情形，复向量空间比实向量空间更容易处理。因此我们先介绍复谱定理。

## 复谱定理

复谱定理（7.24）的关键部分指出，如果 $\mathbf { F } = \mathbf { C }$ 且 $T \in { \mathcal { L } } ( V )$ 是正规的，那么 T 关于 V 的某个标准正交基具有对角矩阵。下面的例子说明了这一结论。

7.23 例 考虑例 7.19 中的正规算子 $T \in \mathcal { L } ( \mathbf { C } ^ { 2 } )$，其（关于标准基的）矩阵为

$$
\left( \begin{array}{c c} 2 & - 3 \\ 3 & 2 \end{array} \right).
$$

正如你可以验证的，$\textstyle { \frac { ( i , 1 ) } { \sqrt { 2 } } } , { \frac { ( - i , 1 ) } { \sqrt { 2 } } }$ 是由 T 的特征向量组成的 $\mathbf { C } ^ { 2 }$ 的标准正交基，并且关于这个基，T 的矩阵是对角矩阵

$$
\left( \begin{array}{c c} 2 + 3 i & 0 \\ 0 & 2 - 3 i \end{array} \right).
$$

在下一个结果中，(b) 与 (c) 的等价性是容易的（见 5.41）。因此我们只证明 (c) 蕴含 (a) 以及 (a) 蕴含 (c)。

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
7.24 复谱定理
假设 $\mathbf{F} = \mathbf{C}$ 且 $T \in \mathcal{L}(V)$。则以下条件等价：
(a) $T$ 是正规的。
(b) $V$ 有一个由 $T$ 的特征向量组成的标准正交基。
(c) $T$ 关于 $V$ 的某个标准正交基有对角矩阵。
</div>

证明 首先假设 (c) 成立，于是 $T$ 关于 V 的某个标准正交基有对角矩阵。$T ^ { * }$ 的矩阵（关于同一组基）可通过取 $T$ 的矩阵的共轭转置得到；因此 $T ^ { * }$ 也有对角矩阵。任意两个对角矩阵可交换；于是 $T$ 与 $T ^ { * } ,$ 可交换，这意味着 $T$ 是正规的。换言之，(a) 成立。

现在假设 (a) 成立，于是 $T$ 是正规的。由舒尔定理（6.38），存在 $V$ 的一个标准正交基 $e _ { 1 } , \ldots , e _ { n }$，使得 T 关于该基有上三角矩阵。于是我们可以写出

$$
\mathcal {M} \big (T, (e _ {1}, \ldots , e _ {n}) \big) = \left( \begin{array}{c c c} a _ {1, 1} & \ldots & a _ {1, n} \\ & \ddots & \vdots \\ 0 & & a _ {n, n} \end{array} \right).
$$

## 7.25

我们将证明这个矩阵实际上是对角矩阵。

从上面的矩阵我们看到

$$
\| T e _ {1} \| ^ {2} = | a _ {1, 1} | ^ {2}
$$

以及

$$
\left\| T ^ {*} e _ {1} \right\| ^ {2} = \left| a _ {1, 1} \right| ^ {2} + \left| a _ {1, 2} \right| ^ {2} + \dots + \left| a _ {1, n} \right| ^ {2}.
$$

因为 $T$ 是正规的，$\| T e _ { 1 } \| = \| T ^ { * } e _ { 1 } \|$（见 7.20）。因此，上面的两个等式蕴含 7.25 中矩阵第一行的所有元素（可能除第一个元素 $^ { a _ { 1 , 1 } }$ 外）都等于 0。

现在由 7.25 我们看到

$$
\| T e _ {2} \| ^ {2} = | a _ {2, 2} | ^ {2}
$$

（因为 $a _ { 1 , 2 } = 0 \nonumber$，正如我们在上一段中所证明的）以及

$$
\| T ^ {*} e _ {2} \| ^ {2} = | a _ {2, 2} | ^ {2} + | a _ {2, 3} | ^ {2} + \dots + | a _ {2, n} | ^ {2}.
$$

因为 $T$ 是正规的，$\| T e _ { 2 } \| = \| T ^ { * } e _ { 2 } \|$。因此，上面的两个等式蕴含 7.25 中矩阵第二行的所有元素（可能除对角元素 $_ { a _ { 2 , 2 } }$ 外）都等于 0。

依此类推，我们看到矩阵 7.25 中所有非对角元素都等于 0。因此 (c) 成立。■

## 实谱定理

在证明实谱定理时，我们需要几个预备结果，它们对实内积空间和复内积空间都适用。

你可以猜到下一个结果是正确的，甚至可以通过思考实系数二次多项式来发现它的证明。具体地说，假设 $b , c \in \mathbf { R }$ 且 $b ^ { 2 } < 4 c$。设 x 为实数。那么

这种配方法可以用来推导二次公式。

$$
x ^ {2} + b x + c = \left(x + \frac {b}{2}\right) ^ {2} + \left(c - \frac {b ^ {2}}{4}\right) > 0.
$$

特别地，$x ^ { 2 } + b x + c$ 是可逆实数（这是「它不是 0」的一种绕弯说法）。把实数 x 替换为自伴算子（回想实数与自伴算子之间的类比），我们就得到了下面的结果。

## 7.26 可逆二次表达式

假设 $T \in { \mathcal { L } } ( V )$ 是自伴的，且 $b , c \in \mathbf { R }$ 满足 $b ^ { 2 } < 4 c$。那么

$$
T ^ {2} + b T + c I
$$

是可逆的。

证明 设 v 是 V 中的非零向量。那么

$$
\begin{array}{l} \langle (T ^ {2} + b T + c I) v, v \rangle = \langle T ^ {2} v, v \rangle + b \langle T v, v \rangle + c \langle v, v \rangle \\ \qquad = \langle T v, T v \rangle + b \langle T v, v \rangle + c \| v \| ^ {2} \\ \qquad \geq \| T v \| ^ {2} - | b | \| T v \| \| v \| + c \| v \| ^ {2} \\ \qquad = \Big (\| T v \| - \frac {| b | \| v \|}{2} \Big) ^ {2} + \Big (c - \frac {b ^ {2}}{4} \Big) \| v \| ^ {2} \\ \qquad > 0, \end{array}
$$

其中上面第三行由柯西-施瓦茨不等式（6.15）成立。最后一个不等式蕴含 $( T ^ { 2 } + b T + c I ) \nu \neq 0$。因此 $T ^ { 2 } + b T + c I$ 是单射的，这意味着它是可逆的（见 3.69）。■

我们知道，有限维非零复向量空间上的每个算子，无论是否自伴，都有特征值（见 5.21）。因此下一个结果只对实内积空间告诉我们一些新东西。

## 7.27 自伴算子有特征值

假设 $V \neq \{ 0 \}$ 且 $T \in { \mathcal { L } } ( V )$ 是自伴算子。那么 $T$ 有特征值。

证明 我们可以假设 V 是实内积空间，正如我们已经指出的。设 $n = \dim V$ 并选取 $\nu \in V$ 使得 $\nu \neq 0$。那么

$$
v, T v, T ^ {2} v, \ldots , T ^ {n} v
$$

不可能线性无关，因为 V 的维数为 n，而我们有 $n + 1$ 个向量。因此存在不全为 0 的实数 $a _ { 0 } , \ldots , a _ { n }$，使得

$$
0 = a _ {0} v + a _ {1} T v + \dots + a _ {n} T ^ {n} v.
$$

令 $\boldsymbol { a } ^ { \prime } \boldsymbol { \mathrm { s } }$ 为多项式的系数，该多项式可以写成因式分解形式（见 4.17）

$$
\begin{array}{r l} & a _ {0} + a _ {1} x + \dots + a _ {n} x ^ {n} \\ & \qquad = c (x ^ {2} + b _ {1} x + c _ {1}) \dots (x ^ {2} + b _ {M} x + c _ {M}) (x - \lambda_ {1}) \dots (x - \lambda_ {m}), \end{array}
$$

其中 $c$ 是非零实数，每个 $b _ { j } , c _ { j }$ ，且 $\lambda _ { j }$ 是实数，每个 ${ b _ { j } } ^ { 2 }$ 小于 $4 c _ { j } , m + M \geq 1$ ，并且该等式对所有实数 x 成立。于是我们有

$$
\begin{array}{l} 0 = a _ {0} v + a _ {1} T v + \dots + a _ {n} T ^ {n} v \\ = (a _ {0} I + a _ {1} T + \dots + a _ {n} T ^ {n}) v \\ = c (T ^ {2} + b _ {1} T + c _ {1} I) \dots (T ^ {2} + b _ {M} T + c _ {M} I) (T - \lambda_ {1} I) \dots (T - \lambda_ {m} I) v. \end{array}
$$

由 7.26，每个 $T ^ { 2 } + b _ { j } T + c _ { j } I$ 都是可逆的。还回忆一下 $c \neq 0$ 。因此上面的等式蕴含 $m > 0$ 以及

$$
0 = (T - \lambda_ {1} I) \dots (T - \lambda_ {m} I) v.
$$

因此，对于至少一个 $j$ ，$T - \lambda _ { j } I$ 不是单射的。换句话说，$T$ 有一个特征值。

下一个结果表明，如果 U 是 V 的子空间且在自伴算子 $T ,$ 下不变，那么 $U ^ { \perp }$ 在 T 下也不变。稍后我们将证明，$T$ 是自伴的这一假设可以替换为较弱的假设：$T$ 是正规的（见 9.30）。

## 7.28 自伴算子与不变子空间

假设 $T ~ \in ~ { \mathcal { L } } ( V )$ 是自伴的，且 U 是 V 的子空间并在 T 下不变。那么

(a) $U ^ { \perp }$ 在 T 下不变；

(b) $T | _ { U } \in { \mathcal { L } } ( U )$ 是自伴的；

(c) $T | _ { U ^ { \perp } } \in \mathcal { L } ( U ^ { \perp } )$ 是自伴的。

证明 为证明 (a)，假设 $\nu \in U ^ { \perp }$。令 $u \in U .$。则

$$
\langle T v, u \rangle = \langle v, T u \rangle = 0,
$$

其中上面的第一个等式成立是因为 T 是自伴的，第二个等式成立是因为 U 在 T 下不变（从而 $T u \in U )$），并且因为 $\nu \in U ^ { \perp }$。由于上述等式对每个 $u \in U ,$ 都成立，我们得出 $T \nu \in U ^ { \perp }$。因此 $U ^ { \perp }$ 在 $T ,$ 下不变，从而完成了 (a) 的证明。

为证明 (b)，注意若 $u , \nu \in U ,$，则

$$
\langle (T | _ {U}) u, v \rangle = \langle T u, v \rangle = \langle u, T v \rangle = \langle u, (T | _ {U}) v \rangle .
$$

因此 $T | _ { U }$ 是自伴的。

现在，在 (b) 中用 $U ^ { \perp }$ 替换 U 即可得到 (c)，由 (a) 知这一替换是合理的。■

我们现在可以证明下一个结果，它是线性代数中的主要定理之一。

## 7.29 实谱定理

假设 $\mathbf { F } = \mathbf { R }$ 且 $T \in { \mathcal { L } } ( V )$。则以下条件等价：

(a) T 是自伴的。

(b) V 有一个由 T 的特征向量组成的标准正交基。

(c) T 关于 V 的某个标准正交基有对角矩阵。

证明 首先假设 (c) 成立，即 $T$ 关于 V 的某个标准正交基有对角矩阵。对角矩阵等于其转置。因此 $T = T ^ { * }$，从而 T 是自伴的。换言之，(a) 成立。

我们将通过对 dim V 的归纳来证明 (a) 蕴含 (b)。首先注意，若 dim $V = 1$，则 (a) 蕴含 (b)。现在假设 dim $V > 1$，并且 (a) 蕴含 (b) 对所有维数更小的实内积空间成立。

假设 (a) 成立，因此 $T \in { \mathcal { L } } ( V )$ 是自伴的。设 u 是 $T$ 的一个特征向量，其中 $\Vert u \Vert = 1 ( 7 . 2 7$ 保证 $T$ 有特征向量，然后可以将其除以它的范数，得到范数为 1 的特征向量）。令 $U = \mathfrak { s p a n } ( u )$。那么 U 是 $V$ 的一个 1 维子空间，并且在 T 下不变。由 7.28(c)，算子 $T | _ { U ^ { \perp } } \in \mathcal { L } ( U ^ { \perp } )$ 是自伴的。

由归纳假设，存在 $U ^ { \perp }$ 的一个由 $T | _ { U ^ { \perp } }$ 的特征向量组成的标准正交基。将 u 添加到这个 $U ^ { \perp }$ 的标准正交基中，就得到 V 的一个由 $T ,$ 的特征向量组成的标准正交基，从而完成了 (a) 蕴含 (b) 的证明。

我们已经证明了 (c) 蕴含 (a) 以及 (a) 蕴含 (b)。显然 (b) 蕴含 (c)，从而完成了证明。

7.30 例 考虑 $\mathbf { R } ^ { 3 }$ 上的自伴算子 $T$，其（关于标准基的）矩阵为

$$
\left( \begin{array}{c c c} 1 4 & - 1 3 & 8 \\ - 1 3 & 1 4 & 8 \\ 8 & 8 & - 7 \end{array} \right).
$$

正如你可以验证的，

$$
\frac {(1 , - 1 , 0)}{\sqrt {2}}, \frac {(1 , 1 , 1)}{\sqrt {3}}, \frac {(1 , 1 , - 2)}{\sqrt {6}}
$$

是 ${ \mathbf { R } } ^ { 3 }$ 的一个由 $T ,$ 的特征向量组成的标准正交基，并且关于这个基，T 的矩阵是对角矩阵

$$
\left( \begin{array}{c c c} 2 7 & 0 & 0 \\ 0 & 9 & 0 \\ 0 & 0 & - 1 5 \end{array} \right).
$$

若 $\mathbf { F } = \mathbf { C }$，则复谱定理给出了 V 上正规算子的完整刻画。于是 V 上自伴算子的完整刻画便容易得到（它们就是 V 上所有特征值均为实数的正规算子；见习题 6）。

若 $\mathbf { F } = \mathbf { R }$，则实谱定理给出了 V 上自伴算子的完整刻画。在第 9 章中，我们将给出 V 上正规算子的完整刻画（见 9.34）。

1 判断正误（并给出你的答案的证明）：存在 $T \in \mathcal { L } ( \mathbf { R } ^ { 3 } )$，使得 T 不是自伴的（关于通常的内积），并且存在由 T 的特征向量构成的 $\mathbf { R } ^ { 3 }$ 的基。

2 假设 T 是有限维内积空间上的自伴算子，且 2 和 3 是 T 仅有的特征值。证明 $T ^ { 2 } - 5 T + 6 I = 0$

3 给出一个算子 $T \in \mathcal { L } ( \mathbf { C } ^ { 3 } )$ 的例子，使得 2 和 3 是 T 仅有的特征值且 $T ^ { 2 } - 5 T + 6 I \neq 0$

4 假设 $\mathbf { F } = \mathbf { C }$ 且 $T \in { \mathcal { L } } ( V )$。证明 T 是正规的当且仅当 $T$ 的对应于不同特征值的所有特征向量对都正交，并且

$$
V = E (\lambda_ {1}, T) \oplus \dots \oplus E (\lambda_ {m}, T),
$$

其中 $\lambda _ { 1 } , \ldots , \lambda _ { m }$ 表示 T 的互不相同的特征值。

假设 $\mathbf { F } = \mathbf { R }$ 且 $T \in { \mathcal { L } } ( V )$。证明 T 是自伴的当且仅当 $T$ 的对应于不同特征值的所有特征向量对都正交，并且

$$
V = E (\lambda_ {1}, T) \oplus \dots \oplus E (\lambda_ {m}, T),
$$

其中 $\lambda _ { 1 } , \ldots , \lambda _ { m }$ 表示 T 的互不相同的特征值。

6 证明：复内积空间上的正规算子自伴当且仅当其所有特征值都是实数。

[上述习题加强了（对于正规算子而言）自伴算子与实数之间的类比。]

假设 V 是复内积空间，$T \in { \mathcal { L } } ( V )$ 是正规算子，且 $T ^ { 9 } = T ^ { 8 }$。证明 T 是自伴的且 $T ^ { 2 } = T .$

8 给出复向量空间上的一个算子 T 的例子，使得 $T ^ { 9 } = T ^ { 8 }$ 但 $T ^ { 2 } \neq T .$

9 假设 V 是复内积空间。证明 V 上的每个正规算子都有平方根。（算子 $S \in { \mathcal { L } } ( V )$ 称为 $T \in { \mathcal { L } } ( V ) { \mathrm { i f ~ } } S ^ { 2 } = T . )$ 的平方根）

给出一个实内积空间 V 以及 $T \in { \mathcal { L } } ( V )$ 和实数 b、c 的例子，满足 $b ^ { 2 } < 4 c$，使得 $T ^ { 2 } + b T + c I$ 不可逆。[上述习题表明，即使在实向量空间中，7.26 中 T 是自伴的这一假设也是必要的。]

11 证明或给出反例：V 上的每个自伴算子都有立方根。（算子 $S \in { \mathcal { L } } ( V )$ 称为 $T \in { \mathcal { L } } ( V )$ 的立方根，如果 $S ^ { 3 } = T . )$）

12 假设 $T \in { \mathcal { L } } ( V )$ 是自伴的，$\lambda \in \mathbf { F }$，且 $\epsilon > 0$。假设存在 $\nu \in V$ 使得 $\left\| \nu \right\| = 1$ 且

$$
\left\| T v - \lambda v \right\| <   \epsilon .
$$

证明 T 有一个特征值 $\lambda ^ { \prime }$ 使得 $| \lambda - \lambda ^ { \prime } | < \epsilon$

13 给出复谱定理的另一种证明，避免使用舒尔定理，而是遵循实谱定理证明的模式。

14 假设 U 是有限维实向量空间，且 $T \in { \mathcal { L } } ( U )$ 证明：U 有一个由 T 的特征向量组成的基，当且仅当 U 上存在一个内积使 T 成为自伴算子。

15 找出下面被遮盖的矩阵元素。

![](/images/ce1b715eb95719831f547e5a1f6136a422e667f72b9cfa220b901a9b155f15dd.jpg)

## 7.C 正算子与等距同构

## 正算子

## 7.31 定义 正算子

算子 $T \in { \mathcal { L } } ( V )$ 称为正的，如果 T 是自伴的且

$$
\langle T v, v \rangle \geq 0
$$

对所有 $\nu \in V .$

如果 V 是复向量空间，那么由 7.15，上述定义中要求 $T$ 是自伴的这一条件可以去掉。

## 7.32 例 正算子

(a) 如果 U 是 $V ,$ 的子空间，那么正交投影 $P _ { U }$ 是正算子，这一点你应该验证。

(b) 如果 $T \in { \mathcal { L } } ( V )$ 是自伴的且 $b , c \in \mathbf { R }$ 满足 $b ^ { 2 } < 4 c$，那么 $T ^ { 2 } + b T + c I$ 是正算子，如 7.26 的证明所示。

## 7.33 定义 平方根

算子 R 称为算子 T 的平方根，如果 $R ^ { 2 } = T .$

7.34 例 如果 $T \in \mathcal { L } ( \mathbf { F } ^ { 3 } )$ 由 $T ( z _ { 1 } , z _ { 2 } , z _ { 3 } ) = ( z _ { 3 } , 0 , 0 )$ 定义，那么由 $R ( z _ { 1 } , z _ { 2 } , z _ { 3 } ) = ( z _ { 2 } , z _ { 3 } , 0 )$ 定义的算子 $R \in \mathcal L ( \mathbf F ^ { 3 } )$ 是 T 的平方根。

下一个结果中正算子的刻画对应于 C 中非负数的刻画。具体地说，一个复数 z 是非负的，当且仅当它有一个非负的平方根，这对应于条件 (c)。此外，

正算子对应于数 [0; /，所以更好的术语是使用非负而不是正。然而，算子理论家一贯称这些为正算子，因此我们将遵循这一惯例。

$z$ 是非负的，当且仅当它有一个实的平方根，这对应于条件 (d)。最后，z 是非负的，当且仅当存在一个复数 w 使得 $z = { \bar { w } } w$，这对应于条件 (e)。

## 7.35 正算子的刻画

设 $T \in { \mathcal { L } } ( V )$。则以下条件等价：

(a) T 是正的；

(b) T 是自伴的，且 T 的所有特征值都是非负的；

(c) T 有一个正的平方根；

(d) T 有一个自伴的平方根；

(e) 存在一个算子 $R \in { \mathcal { L } } ( V )$ 使得 $T = R ^ { * } R$

证明 我们将证明 ${ \mathrm { ( a ) } } \Rightarrow { \mathrm { ( b ) } } \Rightarrow { \mathrm { ( c ) } } \Rightarrow { \mathrm { ( d ) } } \Rightarrow { \mathrm { ( e ) } } \Rightarrow { \mathrm { ( a ) } }$

首先假设 (a) 成立，即 T 是正的。显然 T 是自伴的（由正算子的定义）。为证明 (b) 中的另一个条件，假设 - 是 T 的一个特征值。设 v 是 $T$ 对应于 - 的一个特征向量。则

$$
0 \leq \langle T v, v \rangle = \langle \lambda v, v \rangle = \lambda \langle v, v \rangle .
$$

因此 - 是一个非负数。故 (b) 成立。

现在假设 (b) 成立，即 T 是自伴的且 T 的所有特征值都是非负的。由谱定理（7.24 和 7.29），存在 V 的一个由 T 的特征向量组成的标准正交基 $e _ { 1 } , \ldots , e _ { n }$。设 $\lambda _ { 1 } , \ldots , \lambda _ { n }$ 是 T 对应于 $e _ { 1 } , \ldots , e _ { n }$ 的特征值；因此每个 $\lambda _ { j }$ 都是非负数。设 R 是从 V 到 V 的线性映射，使得

$$
R e _ {j} = \sqrt {\lambda_ {j}} e _ {j}
$$

对 $j = 1 , \dotsc , n$ 成立（见 3.5）。那么 R 是正算子，这一点你应该验证。此外，对每个 j 有 $R ^ { 2 } e _ { j } = \lambda _ { j } e _ { j } = T e _ { j }$，这意味着 $R ^ { 2 } = T .$。因此 R 是 T 的一个正平方根。故 (c) 成立。

显然 (c) 蕴含 (d)（因为按定义，每个正算子都是自伴的）。

现在假设 (d) 成立，即存在 V 上的自伴算子 R 使得 $T = R ^ { 2 }$。那么 $T = R ^ { * } R$（因为 $R ^ { * } = R )$）。故 (e) 成立。

最后，假设 (e) 成立。设 $R \in { \mathcal { L } } ( V )$ 使得 $T = R ^ { * } R$。那么 $T ^ { * } = ( R ^ { * } R ) ^ { * } = R ^ { * } ( R ^ { * } ) ^ { * } = R ^ { * } R = T .$。因此 T 是自伴的。为完成 (a) 成立的证明，注意

$$
\langle T v, v \rangle = \langle R ^ {*} R v, v \rangle = \langle R v, R v \rangle \geq 0
$$

对每个 $\nu \in V .$ 成立。因此 T 是正的。

每个非负数都有唯一的非负平方根。下一个结果表明正算子也具有类似的性质。

有些数学家也使用术语正半定算子，其含义与正算子相同。

## 7.36 每个正算子只有一个正平方根

V 上的每个正算子都有唯一的正平方根。

证明 假设 $T \in { \mathcal { L } } ( V )$ 是正的。假设 $\nu \in V$ 是 T 的一个特征向量。于是存在 $\lambda \geq 0$ 使得 $T \nu =$ $\lambda \nu$

设 R 是 $T .$ 的一个正平方根。我们将证明 $R \nu = \sqrt { \lambda } \nu$。这

一个正算子可以有无穷多个平方根（尽管其中只有一个可以是正的）。例如，若 dim $V > 1$，则 V 上的恒等算子有无穷多个平方根。

将意味着 R 在 T 的特征向量上的行为被唯一确定。因为由谱定理，存在由 $T$ 的特征向量组成的 V 的基，这将意味着 R 被唯一确定。

为证明 $R \nu = \sqrt { \lambda } \nu .$，注意谱定理断言存在由 R 的特征向量组成的 V 的标准正交基 $e _ { 1 } , \ldots , e _ { n }$。因为 R 是正算子，它的所有特征值都是非负的。因此存在非负数 $\lambda _ { 1 } , \ldots , \lambda _ { n }$ 使得 $R e _ { j } = \sqrt { \lambda _ { j } } e _ { j }$ 对 $j = 1 , \dotsc , n$

因为 $e _ { 1 } , \ldots , e _ { n }$ 是 V 的基，我们可以写成

$$
v = a _ {1} e _ {1} + \dots + a _ {n} e _ {n}
$$

其中 $a _ { 1 } , \ldots , a _ { n } \in \mathbf { F }$ 是某些数。于是

$$
R v = a _ {1} \sqrt {\lambda_ {1}} e _ {1} + \dots + a _ {n} \sqrt {\lambda_ {n}} e _ {n}
$$

因此

$$
R ^ {2} v = a _ {1} \lambda_ {1} e _ {1} + \dots + a _ {n} \lambda_ {n} e _ {n}.
$$

但 $R ^ { 2 } = T ,$ 且 $T \nu = \lambda \nu$。因此上述方程蕴含

$$
a _ {1} \lambda e _ {1} + \dots + a _ {n} \lambda e _ {n} = a _ {1} \lambda_ {1} e _ {1} + \dots + a _ {n} \lambda_ {n} e _ {n}.
$$

上述等式意味着对于 $j = 1 , \dotsc , n$ 有 $a _ { j } ( \lambda - \lambda _ { j } ) = 0$。因此

$$
v = \sum_ {\{j: \lambda_ {j} = \lambda \}} a _ {j} e _ {j},
$$

从而

$$
R v = \sum_ {\{j: \lambda_ {j} = \lambda \}} a _ {j} \sqrt {\lambda} e _ {j} = \sqrt {\lambda} v,
$$

正如所愿。

## 等距同构

保持范数的算子足够重要，值得给它一个名称：

## 7.37 定义 等距同构

- 算子 $S \in { \mathcal { L } } ( V )$ 称为等距同构，如果

$$
\| S v \| = \| v \|
$$

对所有 $\nu \in V .$ 成立。

- 换言之，算子是等距同构，如果它保持范数。

希腊词 isos 意为相等；希腊词 metron 意为度量。因此等距同构字面意思就是相等的度量。

例如，只要 $\lambda \in \mathbf { F }$ 满足 $| \lambda | = 1$，-I 就是等距同构。我们很快会看到，如果 $\mathbf { F } = \mathbf { C }$，那么下一个例子包含了所有等距同构。

7.38 例 假设 $\lambda _ { 1 } , \ldots , \lambda _ { n }$ 是绝对值为 1 的标量，且 $S \in { \mathcal { L } } ( V )$ 对 V 的某个标准正交基 $e _ { 1 } , \ldots , e _ { n }$ 满足 $S e _ { j } = \lambda _ { j } e _ { j }$。证明 S 是等距同构。

解 假设 $\nu \in V .$。则

7.39

$$
v = \langle v, e _ {1} \rangle e _ {1} + \dots + \langle v, e _ {n} \rangle e _ {n}
$$

以及

7.40

$$
\| v \| ^ {2} = | \langle v, e _ {1} \rangle | ^ {2} + \dots + | \langle v, e _ {n} \rangle | ^ {2},
$$

其中我们使用了 6.30。对 7.39 两边应用 S 得到

$$
\begin{array}{c} S v = \langle v, e _ {1} \rangle S e _ {1} + \dots + \langle v, e _ {n} \rangle S e _ {n} \\ = \lambda_ {1} \langle v, e _ {1} \rangle e _ {1} + \dots + \lambda_ {n} \langle v, e _ {n} \rangle e _ {n}. \end{array}
$$

最后一个等式连同等式 $| \lambda _ { j } | = 1$ 表明

## 7.41

$$
\| S v \| ^ {2} = | \langle v, e _ {1} \rangle | ^ {2} + \dots + | \langle v, e _ {n} \rangle | ^ {2}.
$$

比较 7.40 和 7.41 可得 $\| \nu \| = \| S \nu \|$。换言之，$S$ 是等距同构。

下一个结果给出了若干与等距同构等价的条件。(a) 与 (b) 的等价性表明，一个算子是等距同构当且仅当它保持内积。(a) 与 (c)［或 (d)］的等价性表明，一个算子是等距同构当且仅当其关于每个［或某个］基的矩阵的列列表是标准正交的。

```txt
实内积空间上的等距同构通常称为正交算子。复内积空间上的等距同构通常称为酉算子。我们使用等距同构这一术语，以便我们的结果能同时适用于实内积空间和复内积空间。
```

习题 10 表明，在上一句话中我们可以把「列」替换为「行」。

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
7.42 等距同构的刻画
假设 $S \in \mathcal{L}(V)$。则下列条件等价：
(a) S 是等距同构；
(b) 对所有 $u, v \in V$，$\langle Su, Sv \rangle = \langle u, v \rangle$；
(c) 对 V 中每个标准正交向量列表 $e_{1}, \ldots, e_{n}$，$Se_{1}, \ldots, Se_{n}$ 是标准正交的；
(d) 存在 V 的一个标准正交基 $e_{1}, \ldots, e_{n}$，使得 $Se_{1}, \ldots, Se_{n}$ 是标准正交的；
(e) $S^{*}S = I$；
(f) $SS^{*} = I$；
(g) $S^{*}$ 是等距同构；
(h) S 可逆且 $S^{-1} = S^{*}$。
</div>

证明 首先假设 (a) 成立，即 S 是等距同构。6.A 节的习题 19 和 20 表明内积可以由范数计算得出。因为 S 保持范数，这意味着 S 保持内积，从而 (b) 成立。更确切地说，如果 V 是实内积空间，那么对每个 $u , \nu \in V$，我们有

$$
\begin{array}{r l} \langle S u, S v \rangle & = (\| S u + S v \| ^ {2} - \| S u - S v \| ^ {2}) / 4 \\ & = (\| S (u + v) \| ^ {2} - \| S (u - v) \| ^ {2}) / 4 \\ & = (\| u + v \| ^ {2} - \| u - v \| ^ {2}) / 4 \\ & = \langle u, v \rangle , \end{array}
$$

其中第一个等号来自 6.A 节的习题 19，第二个等号来自 S 的线性性，第三个等号成立是因为 $S$ 是等距同构，最后一个等号同样来自 6.A 节的习题 19。如果 V 是复内积空间，则用 6.A 节的习题 20 代替习题 19 即可得到相同的结论。无论哪种情形，我们都看到 (b) 成立。

现在假设 (b) 成立，即 $S$ 保持内积。假设 $e _ { 1 } , \ldots , e _ { n }$ 是 V 中的标准正交向量列表。那么我们看到列表 $S e _ { 1 } , \ldots , S e _ { n }$ 是标准正交的，因为 $\langle S e _ { j } , S e _ { k } \rangle = \langle e _ { j } , e _ { k } \rangle$ 。因此 (c) 成立。显然 (c) 蕴含 (d)。

现在假设 (d) 成立。设 $e _ { 1 } , \ldots , e _ { n }$ 是 V 的标准正交基，使得 $S e _ { 1 } , \ldots , S e _ { n }$ 是标准正交的。于是

$$
\langle S ^ {*} S e _ {j}, e _ {k} \rangle = \langle e _ {j}, e _ {k} \rangle
$$

对 $j , k \ = \ 1 , \ldots , n$ 成立 [因为左边的项等于 $\langle S e _ { j } , S e _ { k } \rangle$ ，且 $( S e _ { 1 } , \ldots , S e _ { n } )$ 是标准正交的]。所有向量 $u , \nu \in \ V$ 都可以写成 $e _ { 1 } , \ldots , e _ { n }$ 的线性组合，因此上述等式蕴含 $\langle S ^ { * } S u , \nu \rangle = \langle u , \nu \rangle$ 。于是 $S ^ { * } S = I$ ；换言之，(e) 成立。

现在假设 (e) 成立，因此 $S ^ { * } S = I .$ 。一般而言，算子 S 不必与 $S ^ { * }$ 交换。然而，$S ^ { * } S = I$ 当且仅当 $S S ^ { * } = I$ ；这是 3.D 节习题 10 的一个特例。因此 $S S ^ { * } = I ,$ ，表明 (f) 成立。

现在假设 (f) 成立，因此 $S S ^ { * } = I . \operatorname { I f } \nu \in V ,$ ，那么

$$
\| S ^ {*} v \| ^ {2} = \langle S ^ {*} v, S ^ {*} v \rangle = \langle S S ^ {*} v, v \rangle = \langle v, v \rangle = \| v \| ^ {2}.
$$

因此 $S ^ { * }$ 是等距同构，表明 (g) 成立。

现在假设 (g) 成立，因此 $S ^ { * }$ 是等距同构。我们知道 $\mathbf { \eta } ( \mathbf { a } ) \Rightarrow \mathbf { \eta } ( \mathbf { e } )$ 和 $\mathrm { { ( a ) \Rightarrow ( f ) } }$，因为我们已经证明了 ${ \mathrm { ( a ) } } \Rightarrow { \mathrm { ( b ) } } \Rightarrow { \mathrm { ( c ) } } \Rightarrow { \mathrm { ( d ) } } \Rightarrow { \mathrm { ( e ) } } \Rightarrow { \mathrm { ( f ) } }$。利用蕴含关系 $\mathbf { \eta } ( \mathbf { a } ) \Rightarrow \mathbf { \eta } ( \mathbf { e } )$ 和 $\mathbf { \eta } ( \mathbf { a } ) \Rightarrow \mathbf { \eta } ( \mathbf { f } )$，但将 S 替换为 $S ^ { * }$［并使用等式 $\left( S ^ { * } \right) ^ { * } = S ]$］，我们得出结论：$S S ^ { * } = I$ 和 $S ^ { * } S = I$。因此 S 可逆且 $S ^ { - 1 } = S ^ { * }$；换言之，(h) 成立。

现在假设 (h) 成立，因此 S 可逆且 $S ^ { - 1 } = S ^ { * }$。于是 $S ^ { * } S = I .$。如果 $\nu \in V ,$，那么

$$
\| S v \| ^ {2} = \langle S v, S v \rangle = \langle S ^ {*} S v, v \rangle = \langle v, v \rangle = \| v \| ^ {2}.
$$

因此 $S$ 是等距同构，这表明 (a) 成立。

我们已经证明了 ${ \mathrm { ( a ) } } \Rightarrow { \mathrm { ( b ) } } \Rightarrow { \mathrm { ( c ) } } \Rightarrow { \mathrm { ( d ) } } \Rightarrow { \mathrm { ( e ) } } \Rightarrow { \mathrm { ( f ) } } \Rightarrow { \mathrm { ( g ) } } \Rightarrow { \mathrm { ( h ) } } \Rightarrow { \mathrm { ( a ) } } ,$，从而完成了证明。

上述结果表明每个等距同构都是正规的［见 7.42 的 (a)、(e) 和 (f)］。因此，正规算子的刻画可以用来给出等距同构的描述。我们将在下一个结果中处理复情形，并在第 9 章处理实情形（见 9.36）。

## 7.43 当 F = C 时等距同构的描述

假设 V 是复内积空间且 $S \in { \mathcal { L } } ( V )$。则以下条件等价：

(a) S 是等距同构。

(b) V 存在由 S 的特征向量组成的标准正交基，且这些特征向量对应的特征值的绝对值均为 1。

证明 我们已经证明了（见例 7.38）(b) 蕴含 (a)。

为证明另一方向，假设 (a) 成立，即 S 是等距同构。由复谱定理（7.24），V 存在由 S 的特征向量组成的标准正交基 $e _ { 1 } , \ldots , e _ { n }$。对 $j ~ \in ~ \{ 1 , \dotsc , n \}$，令 $\lambda _ { j }$ 为对应于 $e _ { j }$ 的特征值。则

$$
| \lambda_ {j} | = \| \lambda_ {j} e _ {j} \| = \| S e _ {j} \| = \| e _ {j} \| = 1.
$$

因此 S 的每个特征值的绝对值均为 1，证毕。

## 习题 7.C

1 证明或给出反例：若 $T \in { \mathcal { L } } ( V )$ 是自伴的，且存在 V 的标准正交基 $e _ { 1 } , \ldots , e _ { n }$ 使得对每个 j 都有 $\langle T e _ { j } , e _ { j } \rangle \geq 0$，则 T 是正算子。

2 假设 T 是 V 上的正算子。假设 v、$w \in V$ 满足

$$
T v = w \quad \text { and } \quad T w = v.
$$

证明 $\nu = w .$

3 假设 T 是 V 上的正算子，且 U 是 V 的在 T 下不变子空间。证明 $T | _ { U } \in { \mathcal { L } } ( U )$ 是 U 上的正算子。

4 假设 $T \in { \mathcal { L } } ( V , W )$。证明 $T ^ { * } T$ 是 V 上的正算子，且 $T T ^ { * }$ 是 W 上的正算子。

5 证明 V 上两个正算子之和是正的。

6 设 $T \in { \mathcal { L } } ( V )$ 是正的。证明对每个正整数 k，$T ^ { k }$ 都是正的。

7 设 T 是 V 上的正算子。证明 T 可逆当且仅当

$$
\langle T v, v \rangle > 0
$$

对每个满足 $\nu \neq 0$ 的 $\nu \in V$ 成立。

8 设 $T \in { \mathcal { L } } ( V )$。对 $u , \nu \in V ,$，定义 $\langle u , \nu \rangle _ { T }$ 为

$$
\langle u, v \rangle_ {T} = \langle T u, v \rangle .
$$

证明 $\langle \cdot , \cdot \rangle _ { T }$ 是 V 上的内积当且仅当 T 是可逆正算子（关于原来的内积 $\langle \cdot , \cdot \rangle )$）。

证明或否定：$\mathbf { F } ^ { 2 }$ 上的恒等算子有无穷多个自伴平方根。

10 设 $S \in { \mathcal { L } } ( V )$。证明下列命题等价：

(a) S 是等距同构；

(b) 对所有 u、$\nu \in V$，有 hSu; Svi = hu; vi；

(c) 对 V 中每个标准正交向量列表 $e _ { 1 } , \ldots , e _ { m }$，$S ^ { * } e _ { 1 } , \ldots , S ^ { * } e _ { m }$ 都是标准正交列表；

(d) 对 V 的某个标准正交基 $e _ { 1 } , \ldots , e _ { n }$，$S ^ { * } e _ { 1 } , \ldots , S ^ { * } e _ { n }$ 是标准正交基。

设 $T _ { 1 } , T _ { 2 }$ 是 $\mathcal { L } ( \mathbf { F } ^ { 3 } )$ 上的正规算子，且两个算子都以 2、5、7 为特征值。证明存在等距同构 $S \in \mathcal { L } ( \mathbf { F } ^ { 3 } )$ 使得 $T _ { 1 } = S ^ { * } T _ { 2 } S$。

12 给出两个自伴算子 $T _ { 1 } , T _ { 2 } \in \mathcal { L } ( \mathbf { F } ^ { 4 } )$ 的例子，使得这两个算子的特征值都是 2；5；7，但不存在等距同构 $S \in \mathcal { L } ( \mathbf { F } ^ { 4 } )$ 使得 $T _ { 1 } = S ^ { * } T _ { 2 } S$ 。务必解释为什么不存在具有所需性质的等距同构。

13 证明或给出反例：如果 $S \in { \mathcal { L } } ( V )$ 且存在 V 的一个标准正交基 $e _ { 1 } , \ldots , e _ { n }$ 使得对每个 $e _ { j }$ 都有 $\| S e _ { j } \| = 1$ ，那么 S 是等距同构。

14 设 T 是 7.A 节习题 21 中的二阶导数算子。证明 $- T$ 是正算子。

## 7.D 极分解与奇异值分解

## 极分解

回想我们在 C 与 ${ \mathcal { L } } ( V )$ 之间的类比。在这个类比下，复数 z 对应于算子 T，而 zN 对应于 $T ^ { * } .$ 实数 $( z = { \bar { z } } )$ 对应于自伴算子 $( T = T ^ { * } )$ ，而非负数对应于（名称不恰当的）正算子。

C 的另一个特殊子集是单位圆，它由满足 $| z | = 1$ 的复数 z 组成。条件 $| z | = 1$ 等价于条件 $\bar { z } z = 1$ 。在我们的类比下，这将对应于条件 $T ^ { * } T = I { \mathrm { . } }$ ，而该条件等价于 T 是等距同构（见 7.42）。换言之，C 中的单位圆对应于等距同构。

继续我们的类比，注意除 0 外的每个复数 z 都可以写成如下形式

$$
z = \Big (\frac {z}{| z |} \Big) | z | = \Big (\frac {z}{| z |} \Big) \sqrt {\bar {z} z},
$$

其中第一个因子，即 $z / | z |$，是单位圆上的一个元素。我们的类比引导我们猜测每个算子 $T \in { \mathcal { L } } ( V )$ 都可以写成一个等距同构乘以 $\sqrt { T ^ { * } T }$。这个猜测确实正确，下面我们在定义了显然的记号之后加以证明，该记号的合理性由 7.36 保证。

## 7.44 记号 $\sqrt { T }$

若 $T$ 是正算子，则 $\sqrt { T }$ 表示 T 的唯一正平方根。

现在我们可以陈述并证明极分解，它给出了 V 上任意算子的一个优美描述。注意，对每个 $T \in { \mathcal { L } } ( V )$，$T ^ { * } T$ 都是正算子，因此 $\sqrt { T ^ { * } T }$ 是有定义的。

## 7.45 极分解

$$
T = S \sqrt {T ^ {*} T}.
$$

假设 $T \in { \mathcal { L } } ( V )$。则存在等距同构 $S \in { \mathcal { L } } ( V )$ 使得

证明 若 $\nu \in V ,$，则

$$
\begin{array}{r l} & {\| T v \| ^ {2} = \langle T v, T v \rangle = \langle T ^ {*} T v, v \rangle} \\ & {\qquad = \langle \sqrt {T ^ {*} T} \sqrt {T ^ {*} T} v, v \rangle} \\ & {\qquad = \langle \sqrt {T ^ {*} T} v, \sqrt {T ^ {*} T} v \rangle} \\ & {\qquad = \| \sqrt {T ^ {*} T} v \| ^ {2}.} \end{array}
$$

因此

7.46

$$
\| T v \| = \| \sqrt {T ^ {*} T} v \|
$$

对所有 $\nu \in V .$

定义线性映射 $S _ { 1 }$ W 值域 ${ \sqrt { T ^ { * } T } } \to \operatorname { r a n g e } T$ 为

7.47

$$
S _ {1} (\sqrt {T ^ {*} T} v) = T v.
$$

证明的思路是将 $S _ { 1 }$ 延拓为等距同构 $S \in { \mathcal { L } } ( V )$，使得 $T = S \sqrt { T ^ { * } T }$。下面给出细节。

首先我们必须检验 $S _ { 1 }$ 是良定义的。为此，假设 $\nu _ { 1 } , \nu _ { 2 } \in V$ 满足 $\sqrt { T ^ { * } T } \nu _ { 1 } = \sqrt { T ^ { * } T } \nu _ { 2 }$。为了使 7.47 给出的定义有意义，我们必须证明 $T \nu _ { 1 } = T \nu _ { 2 }$。注意

$$
\begin{array}{r l} & {\| T v _ {1} - T v _ {2} \| = \| T (v _ {1} - v _ {2}) \|} \\ & {\qquad = \| \sqrt {T ^ {*} T} (v _ {1} - v _ {2}) \|} \\ & {\qquad = \| \sqrt {T ^ {*} T} v _ {1} - \sqrt {T ^ {*} T} v _ {2} \|} \\ & {\qquad = 0,} \end{array}
$$

其中第二个等号由 7.46 成立。上式表明 $T \nu _ { 1 } = T \nu _ { 2 }$，因此 $S _ { 1 }$ 确实是良定义的。你应当验证 $S _ { 1 }$ 是线性映射。

由 7.47 我们看到，$S _ { 1 }$ 将 range $\sqrt { T ^ { * } T }$ 满射到 range T 上。显然，7.46 和 7.47 蕴含

$$
\| S _ {1} u \| = \| u \|
$$

对所有 $u \in$ range $\sqrt { T ^ { * } T }$

证明的其余部分将 $S _ { 1 }$ 延拓为整个 V 上的等距同构 S。

特别地，$S _ { 1 }$ 是单射的。因此，将线性映射基本定理（3.22）应用于 $S _ { 1 }$，我们得到

$$
\sqrt {T ^ {*} T} = \dim \text { range } T.
$$

这意味着 dim $\begin{array} { l l l } { { ( \mathrm { r a n g e } \sqrt { T ^ { * } T } ) ^ { \perp } } } & { { = } } & { { \mathrm { d i m } ( \mathrm { r a n g e } T ) ^ { \perp } } } \end{array}$（见 6.50）。因此可以选取 $( \mathrm { r a n g e } \sqrt { T ^ { * } T } ) ^ { \perp }$ 的标准正交基 $e _ { 1 } , \ldots , e _ { m }$ 以及 $T ) ^ { \perp }$.range 的标准正交基 $f _ { 1 } , \ldots , f _ { m }$；这里的关键在于这两个标准正交基具有相同的长度（记为 m）。现在通过下式定义线性映射 $S _ { 2 } \colon ( \mathrm { r a n g e } \sqrt { T ^ { * } T } ) ^ { \perp } \to ( \mathrm { r a n g e } T ) ^ { \perp }$

$$
S _ {2} \left(a _ {1} e _ {1} + \dots + a _ {m} e _ {m}\right) = a _ {1} f _ {1} + \dots + a _ {m} f _ {m}.
$$

对所有 $w \in ( \mathrm { r a n g e } \sqrt { T ^ { * } T } ) ^ { \perp }$，我们有 $\| S _ { 2 } w \| = \| w \|$（由 6.25）。

现在令 S 为 V 上的算子，它在 range $\sqrt { T ^ { * } T }$ 上等于 $S _ { 1 }$，在 $( \mathrm { r a n g e } \sqrt { T ^ { * } T } ) ^ { \perp }$ 上等于 $S _ { 2 }$。更确切地说，回忆每个 $\nu \in V$ 都可以唯一地写成如下形式

## 7.48

$$
v = u + w,
$$

其中 $u \in { \mathrm { r a n g e } } \sqrt { T ^ { * } T }$ 且 $w \in ( \mathrm { r a n g e } \sqrt { T ^ { * } T } ) ^ { \perp } \ : ( \mathrm { s e e } \ : 6 . 4 7 )$。对于具有上述分解的 $\nu \in V$，定义 Sv 为

$$
S v = S _ {1} u + S _ {2} w.
$$

对每个 $\nu \in V$，我们有

$$
S (\sqrt {T ^ {*} T} v) = S _ {1} (\sqrt {T ^ {*} T} v) = T v,
$$

因此 $T = S { \sqrt { T ^ { * } T } }$，正如所愿。剩下的只需证明 S 是等距同构。然而，这很容易由两次使用勾股定理得到：如果 $\nu \in V$ 具有如 7.48 中的分解，那么

$$
\| S v \| ^ {2} = \| S _ {1} u + S _ {2} w \| ^ {2} = \| S _ {1} u \| ^ {2} + \| S _ {2} w \| ^ {2} = \| u \| ^ {2} + \| w \| ^ {2} = \| v \| ^ {2};
$$

第二个等号成立是因为 $S _ { 1 } u \in \mathrm { r a n g e } T$ 和 $S _ { 2 } w \in ( \mathrm { r a n g e } T ) ^ { \perp } . \perp$

极分解（7.45）表明，V 上的每个算子都是一个等距同构与一个正算子的乘积。因此，我们可以把 V 上的每个算子写成两个算子的乘积，其中每个算子都属于一个我们可以完全描述并且理解得相当好的类。等距同构由 7.43 和 9.36 描述；正算子由谱定理（7.24 和 7.29）描述。

具体来说，考虑 $\mathbf { F } = \mathbf { C }$ 的情形，并假设 $T = S { \sqrt { T ^ { * } T } }$ 是算子 $T \in { \mathcal { L } } ( V )$ 的一个极分解，其中 S 是等距同构。那么存在 V 的一个标准正交基，使得 S 关于该基有对角矩阵；并且存在 V 的一个标准正交基，使得 $\sqrt { T ^ { * } T }$ 关于该基有对角矩阵。注意：可能不存在一个标准正交基能同时使 S 和 $\sqrt { T ^ { * } T }$ 的矩阵都成为这些良好的对角形式。换言之，S 可能需要一个标准正交基，而 $\sqrt { T ^ { * } T }$ 可能需要另一个不同的标准正交基。

## 奇异值分解

算子的特征值告诉我们关于算子行为的一些信息。另一组数，称为奇异值，也很有用。回忆一下，特征空间和记号 E 在 5.36 中定义。

## 7.49 定义 奇异值

假设 $T ~ \in ~ { \mathcal { L } } ( V )$ $T$ 的奇异值是 $\sqrt { T ^ { * } T }$ 的特征值，其中每个特征值重复 dim $E ( \lambda , { \sqrt { T ^ { * } T } } )$ 次。

$T$ 的奇异值都是非负的，因为它们是正算子 $\sqrt { T ^ { * } T }$ 的特征值。

7.50 例 定义 $T \in \mathcal { L } ( \mathbf { F } ^ { 4 } )$ 为

$$
T (z _ {1}, z _ {2}, z _ {3}, z _ {4}) = (0, 3 z _ {1}, 2 z _ {2}, - 3 z _ {4}).
$$

求 $T .$ 的奇异值。

解 计算表明 $T ^ { * } T ( z _ { 1 } , z _ { 2 } , z _ { 3 } , z _ { 4 } ) = ( 9 z _ { 1 } , 4 z _ { 2 } , 0 , 9 z _ { 4 } )$，这一点你应当验证。因此

$$
\sqrt {T ^ {*} T} (z _ {1}, z _ {2}, z _ {3}, z _ {4}) = (3 z _ {1}, 2 z _ {2}, 0, 3 z _ {4}),
$$

我们看到 $\sqrt { T ^ { * } T }$ 的特征值是 3；2；0，并且

dim $E ( 3 , { \sqrt { T ^ { * } T } } ) = 2$ ；dim $E ( 2 , \sqrt { T ^ { * } T } ) = 1$ ；dim $E ( 0 , \sqrt { T ^ { * } T } ) = 1$

因此 $T$ 的奇异值是 3；3；2；0。

注意 3 和 0 是 T 仅有的特征值。因此在这种情况下，特征值的集合没有捕捉到出现在 $T ,$ 的定义（因而其行为）中的数 2，但奇异值的集合确实包含 2。

每个 $T \in { \mathcal { L } } ( V )$ 都有 dim V 个奇异值，这可以通过将谱定理和 5.41［特别参见 (e) 部分］应用于正（因而自伴）算子 $\sqrt { T ^ { * } T }$ 看出。例如，例 7.50 中定义在四维向量空间 $\mathbf { F } ^ { 4 }$ 上的算子 $T$ 有四个奇异值（它们是 3；3；2；0），正如我们上面所见。

下一个结果表明，V 上的每个算子都可以用其奇异值和 $V .$ 的两组标准正交基来清晰地描述。

## 7.51 奇异值分解

假设 $T ~ \in ~ { \mathcal { L } } ( V )$ 的奇异值为 $s _ { 1 } , \ldots , s _ { n }$。则存在 $V$ 的标准正交基 $e _ { 1 } , \ldots , e _ { n }$ 和 $f _ { 1 } , \ldots , f _ { n }$，使得

$$
T v = s _ {1} \langle v, e _ {1} \rangle f _ {1} + \dots + s _ {n} \langle v, e _ {n} \rangle f _ {n}
$$

对每个 $\nu \in V .$ 成立。

证明 对 $\sqrt { T ^ { * } T }$ 应用谱定理，存在 $V$ 的标准正交基 $e _ { 1 } , \ldots , e _ { n }$，使得 $\sqrt { T ^ { * } T } e _ { j } = s _ { j } e _ { j }$ 对 $j = 1 , \dotsc , n$ 成立。

我们有

$$
v = \langle v, e _ {1} \rangle e _ {1} + \dots + \langle v, e _ {n} \rangle e _ {n}
$$

对每个 $\nu \in V$ 成立（见 6.30）。将 $\sqrt { T ^ { * } T }$ 作用于该等式两边，得到

$$
\sqrt {T ^ {*} T} v = s _ {1} \langle v, e _ {1} \rangle e _ {1} + \dots + s _ {n} \langle v, e _ {n} \rangle e _ {n}
$$

对每个 $\nu \in V .$ 成立。由极分解（见 7.45），存在等距同构 $S \in { \mathcal { L } } ( V )$，使得 $T = S { \sqrt { T ^ { * } T } }$。将 $S$ 作用于上述等式两边，得到

$$
T v = s _ {1} \langle v, e _ {1} \rangle S e _ {1} + \dots + s _ {n} \langle v, e _ {n} \rangle S e _ {n}
$$

对每个 $\nu \in V .$ 成立。对每个 $j$，令 $f _ { j } = { \cal S } e _ { j }$。因为 $S$ 是等距同构，所以 $f _ { 1 } , \ldots , f _ { n }$ 是 V 的标准正交基（见 7.42）。上述等式现在变为

$$
T v = s _ {1} \langle v, e _ {1} \rangle f _ {1} + \dots + s _ {n} \langle v, e _ {n} \rangle f _ {n}
$$

对每个 $\nu \in V ,$ 成立，从而完成了证明。

当我们处理从一个向量空间到另一个向量空间的线性映射时，我们考虑的是线性映射关于第一个向量空间的一个基和第二个向量空间的一个基的矩阵。当处理算子（即从向量空间到自身的线性映射）时，我们几乎总是只使用一个基，让它同时扮演这两个角色。

奇异值分解让我们难得有机会为算子的矩阵好好利用两个不同的基。为此，假设 $T \in { \mathcal { L } } ( V )$。令 $s _ { 1 } , \ldots , s _ { n }$ 表示 $T ,$ 的奇异值，并令 $e _ { 1 } , \ldots , e _ { n }$ 和 $f _ { 1 } , \ldots , f _ { n }$ 是 V 的标准正交基，使得奇异值分解 7.51 成立。因为对每个 $j$ 都有 $T e _ { j } = s _ { j } f _ { j }$，我们有

$$
\mathcal {M} \big (T, (e _ {1}, \ldots , e _ {n}), (f _ {1}, \ldots , f _ {n}) \big) = \left( \begin{array}{c c c} s _ {1} & & 0 \\ & \ddots & \\ 0 & & s _ {n} \end{array} \right).
$$

换言之，V 上的每个算子关于 V 的某组标准正交基都有对角矩阵，只要我们被允许使用两个不同的基，而不是处理算子时惯常使用的单个基。

奇异值与奇异值分解有许多应用（其中一些在习题中给出），包括在计算线性代数中的应用。要计算算子 $T ,$ 的奇异值的数值近似，先计算 $T ^ { * } T$，然后计算 $T ^ { * } T$ 的特征值的近似值（存在很好的技术来近似正算子的特征值）。这些 $T ^ { * } T$ 的（近似）特征值的非负平方根就是 $T .$ 的（近似）奇异值。换言之，$T$ 的奇异值可以在不计算 $T ^ { * } T$ 的平方根的情况下近似得到。下面的结果有助于说明为什么使用 $T ^ { * } T$ 而不是 $\sqrt { T ^ { * } T }$ 是合理的。

## 7.52 无需对算子开平方的奇异值

假设 $T \in { \mathcal { L } } ( V )$。那么 $T$ 的奇异值是 $T ^ { * } T _ { * }$ 的特征值的非负平方根，其中每个特征值重复 dim $E ( \lambda , T ^ { * } T )$ 次。

证明 谱定理蕴含存在标准正交基 $e _ { 1 } , \ldots , e _ { n }$ 和非负数 $\lambda _ { 1 } , \ldots , \lambda _ { n }$，使得对 $j = 1 , \dotsc , n$ 有 $T ^ { * } T e _ { j } = \lambda _ { j } e _ { j }$。容易看出对 $j = 1 , \dotsc , n$ 有 $\sqrt { T ^ { * } T } e _ { j } = \sqrt { \lambda _ { j } } e _ { j }$，这蕴含了所需结果。■

## 习题 7.D

1 固定 $u , x \in V$，其中 $u \ne 0$。定义 $T \in { \mathcal { L } } ( V )$ 为

$$
T v = \langle v, u \rangle x
$$

对每个 $\nu \in V .$。证明

$$
\sqrt {T ^ {*} T} v = \frac {\| x \|}{\| u \|} \langle v, u \rangle u
$$

对每个 $\nu \in V .$。

2 给出一个 $T \in \mathcal { L } ( \mathbf { C } ^ { 2 } )$ 的例子，使得 0 是 $T$ 的唯一特征值，且 $T$ 的奇异值为 5；0。

3 假设 $T \in { \mathcal { L } } ( V )$。证明存在一个等距同构 $S \in { \mathcal { L } } ( V )$，使得

$$
T = \sqrt {T T ^ {*}} S.
$$

4 假设 $T \in { \mathcal { L } } ( V )$，且 s 是 T 的一个奇异值。证明存在向量 $\nu \in V$，使得 $\| \nu \| = 1$ 且 $\| T \nu \| = s$

5 假设 $T \in \mathcal { L } ( \mathbf { C } ^ { 2 } )$ 由 $T ( x , y ) = ( - 4 y , x )$ 定义。求 T 的奇异值。

6 求微分算子 $D \in \mathcal { P } ( \mathbf { R } ^ { 2 } )$ 的奇异值，该算子由 $\begin{array} { r } { D p = p ^ { \prime } , } \end{array}$ 定义，其中 $\mathcal { P } ( \mathbf { R } ^ { 2 } )$ 上的内积如例 6.33 所示。

7 定义 $T \in \mathcal { L } ( \mathbf { F } ^ { 3 } )$ 为

$$
T (z _ {1}, z _ {2}, z _ {3}) = (z _ {3}, 2 z _ {1}, 3 z _ {2}).
$$

（显式地）求一个等距同构 $S \in \mathcal { L } ( \mathbf { F } ^ { 3 } )$，使得 $T = S \sqrt { T ^ { * } T }$

8 假设 $T \in \mathcal { L } ( V ) , S \in \mathcal { L } ( V )$ 是一个等距同构，且 $R \in { \mathcal { L } } ( V )$ 是一个正算子，满足 $T = S R$。证明 $R = \sqrt { T ^ { * } T }$

[上述习题表明，如果我们将 T 写成等距同构与正算子的乘积（如极分解 7.45 中那样），那么该正算子等于 $\sqrt { T ^ { * } T } . ]$

9 假设 $T \in { \mathcal { L } } ( V )$。证明 T 可逆当且仅当存在唯一的等距同构 $S \in { \mathcal { L } } ( V )$，使得 $T = S \sqrt { T ^ { * } T }$

10 设 $T \in { \mathcal { L } } ( V )$ 是自伴的。证明 T 的奇异值等于 T 的特征值的绝对值，并按适当方式重复。

11 设 $T \in { \mathcal { L } } ( V )$。证明 T 与 $T ^ { * }$ 有相同的奇异值。

12 证明或给出反例：若 $T \in { \mathcal { L } } ( V )$，则 $T ^ { 2 }$ 的奇异值等于 T 的奇异值的平方。

13 设 $T \in { \mathcal { L } } ( V )$。证明 T 可逆当且仅当 0 不是 T 的奇异值。

14 设 $T ~ \in ~ { \mathcal { L } } ( V )$。证明 dim range T 等于 T 的非零奇异值的个数。

15 设 $S \in { \mathcal { L } } ( V )$。证明 S 是等距同构当且仅当 S 的所有奇异值都等于 1。

设 $T _ { 1 } , T _ { 2 } \in { \mathcal { L } } ( V )$。证明 $T _ { 1 }$ 与 $T _ { 2 }$ 有相同的奇异值当且仅当存在等距同构 $S _ { 1 } , S _ { 2 } \in { \mathcal { L } } ( V )$ 使得 $T _ { 1 } = S _ { 1 } T _ { 2 } S _ { 2 }$

17 设 $T \in { \mathcal { L } } ( V )$ 的奇异值分解由下式给出

$$
T v = s _ {1} \langle v, e _ {1} \rangle f _ {1} + \dots + s _ {n} \langle v, e _ {n} \rangle f _ {n}
$$

对每个 $\nu \in V ,$ 成立，其中 $s _ { 1 } , \ldots , s _ { n }$ 是 $T$ 的奇异值，且 $e _ { 1 } , \ldots , e _ { n }$ 与 $f _ { 1 } , \ldots , f _ { n }$ 是 V 的标准正交基。

(a) 证明若 $\nu \in V ,$，则

$$
T ^ {*} v = s _ {1} \langle v, f _ {1} \rangle e _ {1} + \dots + s _ {n} \langle v, f _ {n} \rangle e _ {n}.
$$

(b) 证明若 $\nu \in V ,$，则

$$
T ^ {*} T v = s _ {1} ^ {2} \langle v, e _ {1} \rangle e _ {1} + \dots + s _ {n} ^ {2} \langle v, e _ {n} \rangle e _ {n}.
$$

(c) 证明若 $\nu \in V ,$，则

$$
\sqrt {T ^ {*} T} v = s _ {1} \langle v, e _ {1} \rangle e _ {1} + \dots + s _ {n} \langle v, e _ {n} \rangle e _ {n}.
$$

(d) 设 T 可逆。证明若 $\nu \in V ,$，则

$$
T ^ {- 1} v = \frac {\langle v , f _ {1} \rangle e _ {1}}{s _ {1}} + \dots + \frac {\langle v , f _ {n} \rangle e _ {n}}{s _ {n}}
$$

对每个 $\nu \in V .$

设 $T \in { \mathcal { L } } ( V )$。令 sO 表示 $T ,$ 的最小奇异值，并令 s 表示 T 的最大奇异值。

(a) 证明对每个 $\nu \in V .$ 有 ${ \hat { s } } \| \nu \| \leq \| T \nu \| \leq s \| \nu \|$

(b) 设 - 是 T 的特征值。证明 $\hat { s } \le | \lambda | \le s$

设 $T \in { \mathcal { L } } ( V )$。证明 T 关于 V 上由 $d ( u , \nu ) = \lVert u - \nu \rVert$ 定义的度量 d 是一致连续的。

设 S; $T \in { \mathcal { L } } ( V )$。令 s 表示 S 的最大奇异值，令 t 表示 T 的最大奇异值，并令 r 表示 $S + T .$ 的最大奇异值。证明 $r \leq s + t$

![](/images/038f211258cab6267f40878189e8a6ca8b85d86f43aaaff8bc2b38680ad4b702.jpg)

![](/images/97ea41bfb178b76953740db680caca55cef5d816029cccb5c3efac9481a43783.jpg)  
希帕提娅，5<sup>th</sup> 世纪埃及数学家与哲学家，约 1900 年由阿尔弗雷德·塞弗特所想象的形象。