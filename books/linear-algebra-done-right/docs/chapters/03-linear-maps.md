# 第 3 章 线性映射

到目前为止，我们的注意力一直集中在向量空间上。没有人会对向量空间感到兴奋。线性代数中有趣的部分是我们现在要转向的主题——线性映射。

在本章中，除了 V 之外，我们还会经常需要另一个向量空间，我们将其称为 W。因此，我们现在的基本假设如下：

3.1 记号 F, V, W

F 表示 R 或 C。

- V 和 W 表示 F 上的向量空间。

## 本章学习目标

线性映射基本定理

线性映射关于给定基的矩阵

同构的向量空间

积空间

商空间

向量空间的对偶空间以及线性映射的对偶

## 3.A 线性映射的向量空间

## 线性映射的定义与例子

现在我们准备给出线性代数中的一个关键定义。

3.2 定义 线性映射

从 V 到 W 的线性映射是一个具有下列性质的函数 $T \colon V \to W$：

可加性

$$
T (u + v) = T u + T v \text {   for   all   } u, v \in V;
$$

齐次性

$$
T (\lambda v) = \lambda (T v) \text {   for   all   } \lambda \in \mathbf {F} \text {   and   all   } v \in V.
$$

有些数学家使用术语线性变换，它与线性映射的含义相同。

注意，对于线性映射，我们经常使用记号 Tv，也使用更标准的函数记号 $T ( \nu )$

3.3 记号 ${ \mathcal { L } } ( V , W )$

从 V 到 W 的所有线性映射的集合记作 ${ \mathcal { L } } ( V , W )$

让我们看一些线性映射的例子。请确保验证下面定义的每个函数确实是线性映射：

3.4 例 线性映射

零

除了其他用途外，我们还用符号 0 表示将某个向量空间的每个元素映到另一个向量空间的加法单位元的函数。具体地说，$0 \in \mathcal { L } ( V , W )$ 定义为

$$
0 v = 0.
$$

上述等式左边的 0 是从 V 到 W 的函数，而右边的 0 是 W 中的加法单位元。通常，上下文应能让你区分符号 0 的多种用法。

## 恒等映射

恒等映射，记作 I，是某个向量空间上把每个元素映到自身的函数。具体地说，$I \in { \mathcal { L } } ( V , V )$ 定义为

$$
I v = v.
$$

## 微分

定义 $D \in \mathcal { L } \big ( \mathcal { P } ( \mathbf { R } ) , \mathcal { P } ( \mathbf { R } ) \big )$ 为

$$
D p = p ^ {\prime}.
$$

断言这个函数是线性映射，是陈述关于微分的一个基本结果的另一种方式：只要 $f , g$ 可微且 - 是常数，就有 $( f + g ) ^ { \prime } = f ^ { \prime } + g ^ { \prime }$ 和 $( \lambda f ) ^ { \prime } = \lambda f ^ { \prime }$。

## 积分

定义 $T \in \mathcal { L } ( \mathcal { P } ( { \bf R } ) , { \bf R } )$ 为

$$
T p = \int_ {0} ^ {1} p (x) d x.
$$

断言这个函数是线性的，是陈述关于积分的一个基本结果的另一种方式：两个函数之和的积分等于各自积分之和，常数乘以函数的积分等于该常数乘以该函数的积分。

## 乘以 $x ^ { 2 }$

定义 $T \in \mathcal { L } \big ( \mathcal { P } ( \mathbf { R } ) , \mathcal { P } ( \mathbf { R } ) \big )$ 为

$$
(T p) (x) = x ^ {2} p (x)
$$

其中 $x \in \mathbf { R }$

## 后移

回忆一下，$\mathbf { F } ^ { \infty }$ 表示由 F 中元素构成的所有序列组成的向量空间。定义 $T \in \mathcal { L } ( \mathbf { F } ^ { \infty } , \mathbf { F } ^ { \infty } )$ 为

$$
T (x _ {1}, x _ {2}, x _ {3}, \ldots) = (x _ {2}, x _ {3}, \ldots).
$$

从 ${ \mathbf { R } } ^ { 3 }$ 到 ${ \bf R } ^ { 2 }$

定义 $T \in \mathcal { L } ( \mathbf { R } ^ { 3 } , \mathbf { R } ^ { 2 } )$ 为

$$
T (x, y, z) = (2 x - y + 3 z, 7 x + 5 y - 6 z).
$$

## 从 $\mathbf { F } ^ { n }$ 到 $\mathbf { F } ^ { m }$

推广前面的例子，设 m 和 n 是正整数，对 $j = 1 , \dots ,$ 中的 m 和 $k = 1 , \ldots , n$ 令 $A _ { j , k } \in \mathbf { F }$，并定义 $T \in \mathcal { L } ( \mathbf { F } ^ { n } , \mathbf { F } ^ { m } )$ 为

$$
T \left(x _ {1}, \dots , x _ {n}\right) = \left(A _ {1, 1} x _ {1} + \dots + A _ {1, n} x _ {n}, \dots , A _ {m, 1} x _ {1} + \dots + A _ {m, n} x _ {n}\right)
$$

事实上，从 $\mathbf { F } ^ { n }$ 到 $\mathbf { F } ^ { m }$ 的每个线性映射都具有这种形式。

下一个结果的存在性部分意味着，我们可以找到一个线性映射，使其在基中的向量上取任意我们想要的值。下一个结果的唯一性部分意味着，线性映射完全由它在基上的值决定。

## 3.5 线性映射与定义域的基

设 $\nu _ { 1 } , \ldots , \nu _ { n }$ 是 V 的一个基，且 $w _ { 1 } , \ldots , w _ { n } \in W$。则存在唯一的线性映射 $T \colon V \to W$，使得

$$
T v _ {j} = w _ {j}
$$

对每个 $j = 1 , \dotsc , n$ 成立。

证明 首先我们证明存在具有所需性质的线性映射 T。定义 $T \colon V \to W$ 为

$$
T (c _ {1} v _ {1} + \dots + c _ {n} v _ {n}) = c _ {1} w _ {1} + \dots + c _ {n} w _ {n},
$$

其中 $c _ { 1 } , \ldots , c _ { n }$ 是 F 的任意元素。列表 $\nu _ { 1 } , \ldots , \nu _ { n }$ 是 V 的一个基，因此上述等式确实定义了一个从 V 到 W 的函数 $T$（因为 V 的每个元素都可以唯一地写成 $c _ { 1 } \nu _ { 1 } + \cdots + c _ { n } \nu _ { n } )$ 的形式）。

对每个 j，在上述等式中取 $c _ { j } = 1$ 而其余 $c \mathrm { { : } }$ 等于 0，可得 $T \nu _ { j } = w _ { j }$。

若 $u , \nu \in V$，其中 $u = a _ { 1 } \nu _ { 1 } + \cdots + a _ { n } \nu _ { n }$ 且 $\nu = c _ { 1 } \nu _ { 1 } + \cdots + c _ { n } \nu _ { n }$，则

$$
\begin{array}{r l} & T (u + v) = T \big ((a _ {1} + c _ {1}) v _ {1} + \dots + (a _ {n} + c _ {n}) v _ {n} \big) \\ & \qquad = (a _ {1} + c _ {1}) w _ {1} + \dots + (a _ {n} + c _ {n}) w _ {n} \\ & \qquad = (a _ {1} w _ {1} + \dots + a _ {n} w _ {n}) + (c _ {1} w _ {1} + \dots + c _ {n} w _ {n}) \\ & \qquad = T u + T v. \end{array}
$$

类似地，若 $\lambda \in \mathbf { F }$ 且 $\nu = c _ { 1 } \nu _ { 1 } + \cdots + c _ { n } \nu _ { n }$，则

$$
\begin{array}{r l} T (\lambda v) & = T (\lambda c _ {1} v _ {1} + \dots + \lambda c _ {n} v _ {n}) \\ & = \lambda c _ {1} w _ {1} + \dots + \lambda c _ {n} w _ {n} \\ & = \lambda (c _ {1} w _ {1} + \dots + c _ {n} w _ {n}) \\ & = \lambda T v. \end{array}
$$

因此 T 是从 V 到 W 的线性映射。

为证明唯一性，现在假设 $T \in { \mathcal { L } } ( V , W )$ 且对 $j = 1 , \dotsc , n$ 有 $T \nu _ { j } = w _ { j }$。令 $c _ { 1 } , \dotsc , c _ { n } \in \mathbf { F }$。$T$ 的齐性蕴含对 $j = 1 , \dotsc , n$ 有 $T ( c _ { j } \nu _ { j } ) = c _ { j } w _ { j }$。T 的可加性现在蕴含

$$
T (c _ {1} v _ {1} + \dots + c _ {n} v _ {n}) = c _ {1} w _ {1} + \dots + c _ {n} w _ {n}.
$$

因此，由上述方程，$T$ 在 span $( \nu _ { 1 } , \ldots , \nu _ { n } )$ 上被唯一确定。由于 $\nu _ { 1 } , \ldots , \nu _ { n }$ 是 $V ,$ 的基，这意味着 T 在 V 上被唯一确定。

## ${ \mathcal { L } } ( V , W )$ 上的代数运算

我们首先定义 ${ \mathcal { L } } ( V , W )$ 上的加法和标量乘法

## 3.6 定义 ${ \mathcal { L } } ( V , W )$ 上的加法和标量乘法

设 S; $T \in { \mathcal { L } } ( V , W )$ 和 $\lambda \in \mathbf { F }$ 。和 $S + T$ 与积 $\lambda T$ 是由下式定义的从 V 到 W 的线性映射

$$
(S + T) (v) = S v + T v \quad \text { and } \quad (\lambda T) (v) = \lambda (T v)
$$

对所有 $\nu \in V .$

你应当验证上面定义的 $S + T$ 和 $\lambda T$ 确实是线性映射。换言之，若 S; $T \in { \mathcal { L } } ( V , W )$ 和 $\lambda \in \textbf { F }$ ，则 $S + T \in { \mathcal { L } } ( V , W )$ 和 $\lambda T \in { \mathcal { L } } ( V , W )$

由于我们不厌其烦地定义了 ${ \mathcal { L } } ( V , W )$ 上的加法和标量乘法，下一个结果应当不会令人意外。

尽管线性映射在数学中无处不在，但它们并不像某些困惑的学生所想象的那样无所不在——这些学生似乎认为 cos 是从 R 到 R 的线性映射，因为他们写出 cos 2x 等于 2 cos x，以及 cos.x C y/ 等于 cos $x + \cos y .$

## 3.7 .V; W/ 是向量空间

以如上定义的加法和标量乘法为运算，${ \mathcal { L } } ( V , W )$ 是向量空间。

上述结果的常规证明留给读者。注意，${ \mathcal { L } } ( V , W )$ 的加法单位元是本节前面定义的零线性映射。

通常，把向量空间中的两个元素相乘是没有意义的，但对于某些线性映射对，存在有用的乘积。我们需要第三个向量空间，因此在本节余下部分，假设 $U$ 是 F 上的向量空间。

## 3.8 定义 线性映射的乘积

若 $T \in { \mathcal { L } } ( U , V )$ 且 $S \in { \mathcal { L } } ( V , W )$，则乘积 $S T \in { \mathcal { L } } ( U , W )$ 定义为

$$
(S T) (u) = S (T u)
$$

对 $u \in U .$

换言之，$S T$ 就是两个函数的通常复合 $S \circ T$，但当两个函数都是线性的时候，大多数数学家写 $S T$ 而不是 $S \circ T .$。你应当验证：只要 $T \in { \mathcal { L } } ( U , V )$ 且 $S \in { \mathcal { L } } ( V , W )$，$S T$ 确实是从 $U$ 到 $W$ 的线性映射。

注意，$S T$ 仅在 $T$ 映射到 S 的定义域时才有定义。

## 3.9 线性映射乘积的代数性质

结合律

$$
(T _ {1} T _ {2}) T _ {3} = T _ {1} (T _ {2} T _ {3})
$$

只要 $T _ { 1 } , T _ { 2 }$、$T _ { 3 }$ 是线性映射且乘积有意义（即 $T _ { 3 }$ 映射到 $T _ { 2 }$ 的定义域，且 $T _ { 2 }$ 映射到 $T _ { 1 } )$ 的定义域）。

恒等

$$
T I = I T = T
$$

只要 $T \in { \mathcal { L } } ( V , W )$（第一个 I 是 $V ,$ 上的恒等映射，第二个 I 是 $W )$ 上的恒等映射）。

分配性质

$$
(S _ {1} + S _ {2}) T = S _ {1} T + S _ {2} T \quad \text { and } \quad S (T _ {1} + T _ {2}) = S T _ {1} + S T _ {2}
$$

只要 T $, T _ { 1 } , T _ { 2 } \in { \mathcal { L } } ( U , V )$ 且 $S , S _ { 1 } , S _ { 2 } \in { \mathcal { L } } ( V , W )$ 。

上述结果的常规证明留给读者。

线性映射的乘法不满足交换律。换言之，即使等式两边都有意义，$S T = T S$ 也未必成立。

3.10 例 设 $D \in \mathcal { L } \big ( \mathcal { P } ( \mathbf { R } ) , \mathcal { P } ( \mathbf { R } ) \big )$ 是例 3.4 中定义的微分映射，$T \in \mathcal { L } ( \mathcal { P } ( { \bf R } ) , \mathcal { P } ( { \bf R } ) )$ 是本节前面定义的乘以 $x ^ { 2 }$ 的映射。证明 $T D \neq D T .$

解 我们有

$$
\bigl ((T D) p \bigr) (x) = x ^ {2} p ^ {\prime} (x) \quad \text { but } \quad \bigl ((D T) p \bigr) (x) = x ^ {2} p ^ {\prime} (x) + 2 x p (x).
$$

换言之，先微分再乘以 $x ^ { 2 }$ 与先乘以 $x ^ { 2 }$ 再微分并不相同。

## 3.11 线性映射把 0 映到 0

设 T 是从 V 到 W 的线性映射。则 $T ( 0 ) = 0$

证明 由可加性，我们有

$$
T (0) = T (0 + 0) = T (0) + T (0).
$$

在上述等式两边加上 $T ( 0 )$ 的加法逆元，即可得出 $T ( 0 ) = 0$ ■

## 习题 3.A

1 设 $b , c \in \mathbf { R }$ 。定义 $T \colon \mathbf { R } ^ { 3 }  \mathbf { R } ^ { 2 }$ 为

$$
T (x, y, z) = (2 x - 4 y + 3 z + b, 6 x + c x y z).
$$

证明 T 是线性的当且仅当 $b = c = 0$

2 设 $b , c \in \mathbf { R }$ 。定义 $T \colon \mathcal { P } ( \mathbf { R } )  \mathbf { R } ^ { 2 }$ 为

$$
T p = \left(3 p (4) + 5 p ^ {\prime} (6) + b p (1) p (2), \int_ {- 1} ^ {2} x ^ {3} p (x) d x + c \sin p (0)\right).
$$

证明：$b = c = 0$ 当且仅当 T 是线性的。

3 设 $T \in \mathcal { L } ( \mathbf { F } ^ { n } , \mathbf { F } ^ { m } )$。证明存在标量 $A _ { j , k } \in \mathbf { F }$（$j = 1 , \dots ,$ m）和 $k = 1 , \ldots , n$，使得

$$
T \left(x _ {1}, \dots , x _ {n}\right) = \left(A _ {1, 1} x _ {1} + \dots + A _ {1, n} x _ {n}, \dots , A _ {m, 1} x _ {1} + \dots + A _ {m, n} x _ {n}\right)
$$

对每个 $( x _ { 1 } , \ldots , x _ { n } ) \in \mathbf { F } ^ { n }$ 成立。

[上面的习题表明，T 具有例 3.4 最后一项所承诺的形式。]

4 设 $T \in { \mathcal { L } } ( V , W )$，且 $\nu _ { 1 } , \ldots , \nu _ { m }$ 是 V 中的向量列表，使得 $T \nu _ { 1 } , \ldots , T \nu _ { m }$ 是 W 中的线性无关列表。证明 $\nu _ { 1 } , \ldots , \nu _ { m }$ 线性无关。

5 证明 3.7 中的断言。

6 证明 3.9 中的断言。

证明从一维向量空间到自身的每个线性映射都是乘以某个标量。更确切地说，证明：若 dim $V = 1$ 且 $T \in { \mathcal { L } } ( V , V )$，则存在 $\lambda \in \mathbf { F }$，使得对所有 $\nu \in V .$ 有 $T \nu = \lambda \nu$。

给出一个函数 $\varphi : \mathbf { R } ^ { 2 }  \mathbf { R }$ 的例子，使得

$$
\varphi (a v) = a \varphi (v)
$$

对所有 $a \in \mathbf { R }$ 和所有 $ { \boldsymbol \nu } \in { \mathbf { R } } ^ { 2 }$ 成立，但 $\varphi$ 不是线性的。

[上面的习题和下一个习题表明，仅齐次性或仅可加性都不足以推出一个函数是线性映射。]

给出一个函数 $\varphi : \mathbf { C }  \mathbf { C }$ 的例子，使得

$$
\varphi (w + z) = \varphi (w) + \varphi (z)
$$

对所有 $w , z \in \mathbf { C }$ 成立，但 ' 不是线性的。（这里 C 被视为复向量空间。）

[还存在一个函数 $\varphi : \mathbf { R }  \mathbf { R }$，使得 ' 满足上述可加性条件，但 ' 不是线性的。然而，证明这样的函数存在需要用到相当高深的工具。]

假设 U 是 V 的子空间，且 $U \neq V .$。假设 $S \in { \mathcal { L } } ( U , W )$ 且 $S \ne 0$（这意味着对某个 $u \in U )$ 有 $S u \ne 0$）。定义 $T \colon V \to W$ 为

$$
T v = \left\{ \begin{array}{l l} S v & \text { if } v \in U, \\ 0 & \text { if } v \in V \text { and } v \notin U. \end{array} \right.
$$

证明 T 不是 V 上的线性映射。

假设 V 是有限维的。证明 V 的任意子空间上的每个线性映射都可以延拓为 V 上的线性映射。换言之，证明：若 U 是 V 的子空间且 $S \in { \mathcal { L } } ( U , W )$，则存在 $T \in { \mathcal { L } } ( V , W )$，使得对所有 $u \in U .$ 有 $T u = S u$。

假设 V 是有限维的，dim $V > 0$，并假设 W 是无限维的。证明 ${ \mathcal { L } } ( V , W )$ 是无限维的。

13 假设 $\nu _ { 1 } , \ldots , \nu _ { m }$ 是 V 中一个线性相关的向量列表。还假设 $W \neq \{ 0 \}$。证明存在 $w _ { 1 } , \dots , w _ { m } \in W$，使得没有 $T \in { \mathcal { L } } ( V , W )$ 对每个 $k = 1 , \ldots , m$ 满足 $T \nu _ { k } = w _ { k }$。

14 假设 V 是有限维的，dim $V \geq 2$。证明存在 S；$T \in { \mathcal { L } } ( V , V )$，使得 $S T \ne T S$。

## 3.B 零空间与值域

## 零空间与单射性

在本节中，我们将学习与每个线性映射密切相关的两个子空间。我们从被映射到 0 的向量集合开始。

## 3.12 定义 零空间，null T

对于 $T \in { \mathcal { L } } ( V , W )$，T 的零空间记作 null T，是 V 中由那些被 T 映射到 0 的向量组成的子集：

$$
\operatorname{null} T = \{v \in V: T v = 0 \}.
$$

## 3.13 例 零空间

如果 T 是从 V 到 W 的零映射，换句话说，如果对每个 $\nu \in V ,$ 都有 $T \nu = 0$，那么 null $T = V .$

- 假设 $\varphi \in \mathcal L ( \mathbf C ^ { 3 } , \mathbf F )$ 由 $\varphi ( z _ { 1 } , z _ { 2 } , z _ { 3 } ) = z _ { 1 } + 2 z _ { 2 } + 3 z _ { 3 }$ 定义。那么 null $\varphi = \{ ( z _ { 1 } , z _ { 2 } , z _ { 3 } ) \in \mathbf { C } ^ { 3 } : z _ { 1 } + 2 z _ { 2 } + 3 z _ { 3 } = 0 \}$。null T 的一个基是 $( - 2 , 1 , 0 ) , ( - 3 , 0 , 1 )$

- 假设 $D \in \mathcal { L } \big ( \mathcal { P } ( \mathbf { R } ) , \mathcal { P } ( \mathbf { R } ) \big )$ 是由 $\begin{array} { r } { D p = p ^ { \prime } . } \end{array}$ 定义的微分映射。导数等于零函数的函数只有常数函数。因此 D 的零空间等于常数函数集合。

- 假设 $T \in \mathcal { L } ( \mathcal { P } ( \mathbf { R } ) , \mathcal { P } ( \mathbf { R } ) )$ 是由 $( T p ) ( x ) = x ^ { 2 } p ( x )$ 定义的乘以 $x ^ { 2 }$ 的映射。使得对所有 $x \in \mathbf { R }$ 都有 $x ^ { 2 } p ( x ) = 0$ 的多项式 $p$ 只有 0 多项式。因此 null $T = \{ 0 \}$

- 假设 $T \in \mathcal { L } ( \mathbf { F } ^ { \infty } , \mathbf { F } ^ { \infty } )$ 是由下式定义的后移映射

$$
T (x _ {1}, x _ {2}, x _ {3}, \ldots) = (x _ {2}, x _ {3}, \ldots).
$$

显然，$T ( x _ { 1 } , x _ { 2 } , x _ { 3 } , . . . )$ 等于 0 当且仅当 $x _ { 2 } , x _ { 3 } , \ldots .$ 全为 0。因此在这种情况下，我们有 null $T = \{ ( a , 0 , 0 , \ldots ) : a \in \mathbf { F } \}$

下一个结果表明，每个线性映射的零空间都是其定义域的子空间。特别地，0 属于每个线性映射的零空间。

一些数学家使用术语核而不是零空间。「null」一词意为零。因此，术语「零空间」应当让你联想到它与 0 的联系。

## 3.14 零空间是子空间

假设 $T \in { \mathcal { L } } ( V , W )$。则 null T 是 V 的子空间。

证明 因为 T 是线性映射，我们知道 $T ( 0 ) = 0 ( \mathrm { b y } 3 . 1 1 )$。因此 $0 \in$ null T。

假设 u；$\nu \in$ null T。则

$$
T (u + v) = T u + T v = 0 + 0 = 0.
$$

因此 $u + \nu \in$ null T。于是 null T 对加法封闭。

假设 u 2 null T 且 $\lambda \in \mathbf { F }$。则

$$
T (\lambda u) = \lambda T u = \lambda 0 = 0.
$$

因此 $\lambda u \in$ null T。于是 null T 对标量乘法封闭。

```txt
再看一下例 3.13 中计算出的零空间，注意它们全都是子空间。
```

我们已经证明了 null T 包含 0 且对加法和标量乘法封闭。因此 null T 是 V 的子空间（由 1.34）。■

正如我们很快将看到的，对于线性映射，下一个定义与零空间密切相关。

## 3.15 定义 单射的

函数 $T \colon V \to W$ 称为单射的，如果 $T u = T \nu$ 蕴含 $u = \nu .$

许多数学家使用术语一一对应，其含义与单射的相同。

上述定义可以换一种说法：若 $u \ne \nu$ 蕴含 $T u \ne T \nu$ ，则 $T$ 是单射的。换言之，若 T 将不同的输入映射到不同的输出，则 T 是单射的。

下一个结果表明，我们可以通过检查 0 是否是唯一被映射到 0 的向量来判断一个线性映射是否为单射。作为该结果的一个简单应用，我们看到，在 3.13 中计算过零空间的那些线性映射中，只有乘以 $x ^ { 2 }$ 是单射的（例外情形是零映射在 $V = \{ 0 \} )$ 的特殊情形下是单射的

## 3.16 单射性等价于零空间等于 f0g

设 $T \in { \mathcal { L } } ( V , W )$ 。则 $T$ 是单射的当且仅当 null $T = \{ 0 \}$

证明 首先假设 T 是单射的。我们要证明 null $T = \{ 0 \}$ 。由 3.11 我们已经知道 $\{ 0 \} \subset$ null T。为证明另一方向的包含关系，假设 $\nu \in$ null T。则

$$
T (v) = 0 = T (0).
$$

因为 T 是单射的，上式蕴含 $\nu = 0$ 。因此我们可以断定 null $T = \{ 0 \}$ ，正如所愿。

为证明另一方向的蕴含关系，现在假设 null $T = \{ 0 \}$ 我们要证明 T 是单射的。为此，假设 $u , \nu \in \ V$ 且 $T u = T \nu$ 。则

$$
0 = T u - T v = T (u - v).
$$

因此 $u - \nu$ 属于 null T，而 null T 等于 f0g。故 $u - \nu = 0$ ，这蕴含 $u = \nu$ 。因此 T 是单射的，正如所愿。■

## 值域与满射性

现在我们给函数的所有输出构成的集合起一个名字。

## 3.17 定义 值域

对于从 V 到 W 的函数 T，T 的值域是 $W$ 的子集，由那些对某个 $\nu \in V$ 具有 $T \nu$ 形式的向量组成

$$
\text { range } T = \{T v: v \in V \}.
$$

## 3.18 例 值域

- 如果 T 是从 V 到 W 的零映射，换句话说，如果对每个 $\nu \in V ,$ 都有 $T \nu = 0$，那么 range $T = \{ 0 \}$

- 假设 $T \in \mathcal { L } ( \mathbf { R } ^ { 2 } , \mathbf { R } ^ { 3 } )$ 由 $T ( x , y ) = ( 2 x , 5 y , x + y )$ 定义，那么 range $T = \{ ( 2 x , 5 y , x + y ) : x , y \in \mathbf { R } \}$。range T 的一个基是 $( 2 , 0 , 1 ) , ( 0 , 5 , 1 )$

- 假设 $D \in \mathcal { L } \big ( \mathcal { P } ( \mathbf { R } ) , \mathcal { P } ( \mathbf { R } ) \big )$ 是由 $\begin{array} { r } { D p \ = \ p ^ { \prime } . } \end{array}$ 定义的微分映射——因为对每个多项式 $q \ \in \ \mathcal { P } ( \mathbf { R } )$，都存在多项式 $p \in \mathcal { P } ( \mathbf { R } )$ 使得 $p ^ { \prime } = q$，所以 $D$ 的值域是 ${ \mathcal { P } } ( \mathbf { R } )$

```txt
有些数学家使用「像」这个词，它与值域含义相同。
```

下一个结果表明，每个线性映射的值域都是它所映射到的向量空间的子空间。

## 3.19 值域是子空间

如果 $T \in { \mathcal { L } } ( V , W )$，那么 range T 是 $W .$ 的子空间

证明 假设 $T \in { \mathcal { L } } ( V , W )$。那么 $T ( 0 ) = 0 ( \mathrm { b y } 3 . 1 1 )$，这意味着 $0 \in$ range T。

如果 $w _ { 1 } , w _ { 2 } \in \mathrm { r a n g e } T ;$，那么存在 $\nu _ { 1 } , \nu _ { 2 } \in V$ 使得 $T \nu _ { 1 } = w _ { 1 }$ 且 $T \nu _ { 2 } = w _ { 2 }$。因此

$$
T (v _ {1} + v _ {2}) = T v _ {1} + T v _ {2} = w _ {1} + w _ {2}.
$$

所以 $w _ { 1 } + w _ { 2 } \in \mathrm { r a n g e } T .$。因此 range T 对加法封闭。

如果 $w \in$ range T 且 $\lambda \in \mathbf { F }$，那么存在 $\nu \in V$ 使得 $T \nu = w .$。因此

$$
T (\lambda v) = \lambda T v = \lambda w.
$$

因此 $\lambda w \in$ 属于 range T。于是 range $T$ 对标量乘法封闭。

我们已经证明了 range $T$ 包含 0 且对加法和标量乘法封闭。因此 range $T$ 是 W 的子空间（由 1.34）。■

3.20 定义 满射的

函数 $T \colon V \to W$ 称为满射的，如果它的值域等于 W。

为了说明上述定义，注意在 3.18 中计算的值域中，只有微分映射是满射的（除了在特殊情形 $W = \{ 0 \}$ 下零映射是满射的）。

```txt
许多数学家使用术语 onto，其含义与 surjective 相同。
```

线性映射是否为满射的取决于我们把它视为映入哪个向量空间。

3.21 例 由 $D p = p ^ { \prime }$ 定义的微分映射 $D \in \mathcal { L } \big ( \mathcal { P } _ { 5 } ( \mathbf { R } ) , \mathcal { P } _ { 5 } ( \mathbf { R } ) \big )$ 不是满射的，因为多项式 $x ^ { 5 }$ 不在 D 的值域中。然而，由 $S p \ = \ p ^ { \prime }$ 定义的微分映射 $S \in \mathcal { L } ( \mathcal { P } _ { 5 } ( \mathbf { R } ) , \mathcal { P } _ { 4 } ( \mathbf { R } ) )$ 是满射的，因为它的值域等于 ${ \mathcal { P } } _ { 4 } ( \mathbf { R } )$，而后者现在是 S 映入的向量空间。

## 线性映射基本定理

下一个结果如此重要，以至于它有一个引人注目的名称。

## 3.22 线性映射基本定理

假设 V 是有限维的且 $T \in { \mathcal { L } } ( V , W )$。那么 range $T$ 是有限维的，并且

$$
\dim V = \dim \text {   null   } T + \dim \text {   range   } T.
$$

证明 设 $u _ { 1 } , \ldots , u _ { m }$ 是 null $T$ 的一组基；因此 dim null $T = m$。线性无关列表 $u _ { 1 } , \ldots , u _ { m }$ 可以扩充为 $V$ 的一组基

$$
u _ {1}, \dots , u _ {m}, v _ {1}, \dots , v _ {n}
$$

（由 2.33）。因此 dim $V = m + n$。为完成证明，我们只需证明 range $T$ 是有限维的且 dim range $T = n$。我们将通过证明 $T \nu _ { 1 } , \ldots , T \nu _ { n }$ 是 range $T .$ 的一组基来做到这一点。

设 $\nu \in V .$。因为 $u _ { 1 } , \ldots , u _ { m } , \nu _ { 1 } , \ldots , \nu _ { n }$ 张成 $V ,$，我们可以写成

$$
v = a _ {1} u _ {1} + \dots + a _ {m} u _ {m} + b _ {1} v _ {1} + \dots + b _ {n} v _ {n},
$$

其中 $a \mathrm { { : } } \mathrm { { s } }$ 和 $b ^ { \prime } s$ 都在 F 中。将 $T$ 作用于该等式两边，得到

$$
T v = b _ {1} T v _ {1} + \dots + b _ {n} T v _ {n},
$$

其中形如 $T u _ { j }$ 的项消失了，因为每个 $u _ { j }$ 都在 null $T .$ 中。最后一个等式表明 $T \nu _ { 1 } , \ldots , T \nu _ { n }$ 张成 range $T .$。特别地，range $T$ 是有限维的。

为证明 $T \nu _ { 1 } , \ldots , T \nu _ { n }$ 线性无关，假设 $c _ { 1 } , \ldots , c _ { n } \in \mathbf { F }$ 且

$$
c _ {1} T v _ {1} + \dots + c _ {n} T v _ {n} = 0.
$$

那么

$$
T (c _ {1} v _ {1} + \dots + c _ {n} v _ {n}) = 0.
$$

因此

$$
c _ {1} v _ {1} + \dots + c _ {n} v _ {n} \in \text { null } T.
$$

因为 $u _ { 1 } , \ldots , u _ { m }$ 张成 null $T ,$，我们可以写成

$$
c _ {1} v _ {1} + \dots + c _ {n} v _ {n} = d _ {1} u _ {1} + \dots + d _ {m} u _ {m},
$$

其中 $d \mathrm { ^ { \bullet } s }$ 在 F 中。这个等式意味着所有 $c \mathbf { \ ' } _ { \mathbf { S } }$（以及 $d \mathrm { \hat { s } ) }$ 都是 0（因为 $u _ { 1 } , \ldots , u _ { m } , \nu _ { 1 } , \ldots , \nu _ { n }$ 线性无关）。因此 $T \nu _ { 1 } , \ldots , T \nu _ { n }$ 线性无关，从而如所愿是 range $T ,$ 的一组基。■

现在我们可以证明，从有限维向量空间到「更小」向量空间的线性映射不可能是单射的，其中「更小」是用维数来衡量的。

## 3.23 到更小维数空间的映射不是单射的

假设 V 和 W 是有限维向量空间，且 dim V > dim W。那么从 V 到 W 的线性映射都不是单射的。

证明 令 $T \in { \mathcal { L } } ( V , W )$。则

$$
\begin{array}{l} \dim \text { null } T = \dim V - \dim \text { range } T \\ \qquad \qquad \geq \dim V - \dim W \\ \qquad > 0, \end{array}
$$

其中上面的等式来自线性映射基本定理（3.22）。上面的不等式表明 dim null $T > 0$。这意味着 null T 包含 0 以外的向量。因此 T 不是单射的（由 3.16）。

下一个结果表明，从有限维向量空间到「更大」向量空间的线性映射不可能是满射的，其中「更大」是用维数来衡量的。

## 3.24 到更大维数空间的映射不是满射的

假设 V 和 W 是有限维向量空间，且 dim V < dim W。那么从 V 到 W 的线性映射都不是满射的。

## 证明 令 $T \in { \mathcal { L } } ( V , W )$。则

$$
\begin{array}{r l} \dim \text { range } T & = \dim V - \dim \text { null } T \\ & \leq \dim V \\ & <   \dim W, \end{array}
$$

上述等式来自线性映射基本定理（3.22）。上述不等式表明 dim range $T <$ dim W。这意味着 range T 不可能等于 W。因此 T 不是满射的。■

正如我们接下来将看到的，3.23 和 3.24 在线性方程组理论中有重要推论。这里的想法是用线性映射来表述关于线性方程组的问题。

3.25 例 用线性映射重新表述齐次线性方程组是否有非零解的问题。

## 解

固定正整数 m 和 n，令 $A _ { j , k } \in \textbf { F }$ 对 $\ j ^ { \mathrm { ~ ~ } } = \ 1 , \ldots , m$ 和 $k = 1 , \ldots , n$。考虑齐次线性方程组

在此语境下，齐次意味着下面每个方程右侧的常数项为 0。

$$
\sum_ {k = 1} ^ {n} A _ {1, k} x _ {k} = 0
$$

$$
\sum_ {k = 1} ^ {n} A _ {m, k} x _ {k} = 0.
$$

显然 $x _ { 1 } = \cdots = x _ { n } = 0$ 是上述方程组的一个解；这里的问题是是否存在其他解。

定义 $T \colon \mathbf { F } ^ { n }  \mathbf { F } ^ { m }$ 为

$$
T (x _ {1}, \dots , x _ {n}) = (\sum_ {k = 1} ^ {n} A _ {1, k} x _ {k}, \dots , \sum_ {k = 1} ^ {n} A _ {m, k} x _ {k}).
$$

方程 $T ( x _ { 1 } , \dots , x _ { n } ) = 0$（这里的 0 是 $\mathbf { F } ^ { m }$ 中的加法单位元，即长度为 m 且所有元素均为 $\mathrm { 0 ^ { \circ } s ) }$ 的列表）与上述齐次线性方程组相同。

因此，我们想知道 null T 是否严格大于 $\{ 0 \}$。换言之，我们可以把关于非零解的问题重新表述如下（由 3.16）：什么条件能保证 T 不是单射的？

## 3.26 齐次线性方程组

变量个数多于方程个数的齐次线性方程组有非零解。

证明 使用上例中的记号与结果。于是 $T$ 是从 $\mathbf { F } ^ { n }$ 到 $\mathbf { F } ^ { m }$ 的线性映射，并且我们有一个含 n 个变量、m 个线性方程的齐次线性方程组 $x _ { 1 } , \ldots , x _ { n }$。由 3.23 可知，若 $n > m$，则 T 不是单射的。■

上述结果的一个例子：含五个变量、四个线性方程的齐次线性方程组有非零解。

3.27 例 考虑如下问题：是否存在某些常数项的取值，使得某个非齐次线性方程组无解。用线性映射的语言重新表述这个问题。

解 固定正整数 m 和 $n _ { \mathrm { : } }$，并对 $j = 1 , \dots , m$ 和 $k = 1 , \ldots , n$ 令 $A _ { j , k } \in \mathbf { F }$。对 $c _ { 1 } , \ldots , c _ { m } \in \mathbf { F }$，考虑线性方程组

$$
\sum_ {k = 1} ^ {n} A _ {1, k} x _ {k} = c _ {1}
$$

3.28

$$
\sum_ {k = 1} ^ {n} A _ {m, k} x _ {k} = c _ {m}.
$$

这里的问题是：是否存在 $c _ { 1 } , \ldots , c _ { m } \in \mathbf { F }$ 的某种取值，使得上述方程组无解。

定义 $T \colon \mathbf { F } ^ { n }  \mathbf { F } ^ { m }$ 为

$$
T (x _ {1}, \dots , x _ {n}) = (\sum_ {k = 1} ^ {n} A _ {1, k} x _ {k}, \dots , \sum_ {k = 1} ^ {n} A _ {m, k} x _ {k}).
$$

方程 $T ( x _ { 1 } , \ldots , x _ { n } ) = ( c _ { 1 } , \ldots , c _ { m } )$ 与方程组 3.28 相同。因此我们想知道是否 range $T \neq \mathbf { F } ^ { m }$。于是，我们可以把关于对某个 $c _ { 1 } , \ldots , c _ { m } \in \mathbf { F }$ 的选择无解的问题重新表述如下：什么条件能保证 $T$ 不是满射的？

## 3.29 非齐次线性方程组

方程个数多于未知数的非齐次线性方程组，对常数项的某些选择无解。

我们关于未知数多于方程的齐次方程组以及方程个数多于未知数的非齐次方程组的结果（3.26 和 3.29），通常用高斯消元法证明。这里采用的抽象方法能给出更简洁的证明。

证明 使用上例中的记号与结果。于是 $T$ 是从 $\mathbf { F } ^ { n }$ 到 $\mathbf { F } ^ { m }$ 的线性映射，并且我们有一个含 m 个方程、n 个未知数 $x _ { 1 } , \ldots , x _ { n }$ 的方程组。由 3.24 可知，若 $n < m$，则 $T$ 不是满射的 ■

上述结果的例子：一个含五个线性

含有四个变量的方程组对常数项的某些选择无解。

1 给出一个线性映射 T 的例子，使得 dim null $T \ = \ 3$ 且 dim range $T = 2$

2 设 V 是向量空间，且 S; $T \in { \mathcal { L } } ( V , V )$ 满足

$$
\text { range } S \subset \text { null } T.
$$

证明 $( S T ) ^ { 2 } = 0$

3 设 $\nu _ { 1 } , \ldots , \nu _ { m }$ 是 V 中的向量列表。按如下方式定义 $T \in \mathcal { L } ( \mathbf { F } ^ { m } , V )$：

$$
T (z _ {1}, \dots , z _ {m}) = z _ {1} v _ {1} + \dots + z _ {m} v _ {m}.
$$

(a) T 的什么性质对应于 $\nu _ { 1 } , \ldots , \nu _ { m }$ 张成 V？

(b) T 的什么性质对应于 $\nu _ { 1 } , \ldots , \nu _ { m }$ 线性无关？

4 证明

$$
\{T \in \mathcal {L} (\mathbf {R} ^ {5}, \mathbf {R} ^ {4}): \dim \text { null } T > 2 \}
$$

不是 $\mathcal { L } ( \mathbf { R } ^ { 5 } , \mathbf { R } ^ { 4 } )$ 的子空间。

5 给出一个线性映射 $T : \mathbf { R } ^ { 4 } \to \mathbf { R } ^ { 4 }$ 的例子，使得

$$
\text { range } T = \text { null } T.
$$

6 证明不存在线性映射 $T : \mathbb { R } ^ { 5 } \to \mathbb { R } ^ { 5 }$，使得

$$
\text { range } T = \text { null } T.
$$

7 设 V 与 W 是有限维的，且 $2 \leq \dim V \leq \dim W .$。证明 $\{ T \ \in \ { \mathcal { L } } ( V , W ) \ : \ T$ 不是单射的，g 不是 ${ \mathcal { L } } ( V , W )$ 的子空间。

8 设 V 与 W 是有限维的，且 dim $V \geq \dim W \geq 2$。证明 $\{ T \in { \mathcal { L } } ( V , W ) : T$ 不是满射的，g 不是 ${ \mathcal { L } } ( V , W )$ 的子空间。

9 设 $T \in { \mathcal { L } } ( V , W )$ 是单射的，且 $\nu _ { 1 } , \ldots , \nu _ { n }$ 在 V 中线性无关。证明 $T \nu _ { 1 } , \ldots , T \nu _ { n }$ 在 W 中线性无关。

10 设 $\nu _ { 1 } , \ldots , \nu _ { n }$ 张成 V，且 $T \in { \mathcal { L } } ( V , W )$。证明列表 $T \nu _ { 1 } , \ldots , T \nu _ { n }$ 张成 range T。

11 设 $S _ { 1 } , \ldots , S _ { n }$ 是单射的线性映射，使得 $S _ { 1 } S _ { 2 } \cdots S _ { n }$ 有意义。证明 $S _ { 1 } S _ { 2 } \cdots S _ { n }$ 是单射的。

12 设 V 是有限维的，且 $T \in { \mathcal { L } } ( V , W )$ 。证明存在 V 的一个子空间 U，使得 $U \cap \mathrm { n u l l } T = \{ 0 \}$ 且值域 $T = \{ T u : u \in U \}$

13 设 T 是从 $\mathbf { F } ^ { 4 }$ 到 $\mathbf { F } ^ { 2 }$ 的线性映射，使得

$$
\operatorname{null} T = \left\{\left(x _ {1}, x _ {2}, x _ {3}, x _ {4}\right) \in \mathbf {F} ^ {4}: x _ {1} = 5 x _ {2} \text {   and   } x _ {3} = 7 x _ {4} \right\}.
$$

证明 T 是满射的。

14 设 U 是 $\mathbf { R } ^ { 8 }$ 的一个 3 维子空间，且 T 是从 $\mathbf { R } ^ { 8 }$ 到 $\mathbf { R } ^ { 5 }$ 的线性映射，使得零空间 $T = U .$ 证明 $T$ 是满射的。

15 证明不存在从 $\mathbf { F } ^ { 5 }$ 到 $\mathbf { F } ^ { 2 }$ 的线性映射，使其零空间等于

$$
\{(x _ {1}, x _ {2}, x _ {3}, x _ {4}, x _ {5}) \in \mathbf {F} ^ {5}: x _ {1} = 3 x _ {2} \text {   and   } x _ {3} = x _ {4} = x _ {5} \}.
$$

16 设 V 上存在一个线性映射，其零空间和值域都是有限维的。证明 V 是有限维的。

17 设 V 和 W 都是有限维的。证明存在从 V 到 W 的单射线性映射当且仅当 dim $V \leq \dim W .$

18 设 V 和 W 都是有限维的。证明存在从 V 到 W 的满射线性映射当且仅当 dim $V \geq \dim W .$

19 设 V 和 W 是有限维的，且 U 是 V 的一个子空间。证明存在 $T \in { \mathcal { L } } ( V , W )$ 使得零空间 $T = U$ 当且仅当 dim $U \geq \dim V - \dim W .$

20 设 W 是有限维的且 $T \in { \mathcal { L } } ( V , W )$。证明：T 是单射的当且仅当存在 $S \in { \mathcal { L } } ( W , V )$ 使得 $S T$ 是 V 上的恒等映射。

21 设 V 是有限维的且 $T \in { \mathcal { L } } ( V , W )$。证明：$T$ 是满射的当且仅当存在 $S \in { \mathcal { L } } ( W , V )$ 使得 $T S$ 是 W 上的恒等映射。

设 U 和 V 是有限维向量空间，且 $S \in { \mathcal { L } } ( V , W )$ 和 $T \in { \mathcal { L } } ( U , V )$。证明

$$
\dim \text {   null   } S T \leq \dim \text {   null   } S + \dim \text {   null   } T.
$$

设 U 和 V 是有限维向量空间，且 $S \in { \mathcal { L } } ( V , W )$ 和 $T \in { \mathcal { L } } ( U , V )$。证明

$$
\dim \text { range } S T \leq \min \{\dim \text { range } S, \dim \text { range } T \}.
$$

设 W 是有限维的且 $T _ { 1 } , T _ { 2 } \in \mathcal { L } ( V , W )$。证明：null $T _ { 1 } ~ \subset$ null $T _ { 2 }$ 当且仅当存在 $S \in { \mathcal { L } } ( W , W )$ 使得 $T _ { 2 } = S T _ { 1 }$

设 V 是有限维的且 $T _ { 1 } , T _ { 2 } \in \mathcal { L } ( V , W )$。证明：range $T _ { 1 } \subset$ range $T _ { 2 }$ 当且仅当存在 $S \in { \mathcal { L } } ( V , V )$ 使得 $T _ { 1 } = T _ { 2 } S$

设 $D \in \mathcal { L } ( \mathcal { P } ( \mathbf { R } ) , \mathcal { P } ( \mathbf { R } ) )$ 满足：对每个非常数多项式 $p \in { \mathcal { P } } ( \mathbf { R } )$，deg $D p = ( \deg p ) - 1$。证明 D 是满射的。

[上面使用记号 D 是为了提醒你那个将多项式 p 映为 $p ! .$ 的微分映射。即使不知道多项式导数的公式（只知道它使次数降低 1），你也可以利用上面的习题证明：对每个多项式 $q \in \mathcal { P } ( { \bf R } )$，都存在多项式 $p \in { \mathcal { P } } ( \mathbf { R } )$ 使得 $p ^ { \prime } = q . ]$

假设 $p \in { \mathcal { P } } ( \mathbf { R } )$。证明存在多项式 $q \in { \mathcal { P } } ( \mathbf { R } )$ 使得 $5 q ^ { \prime \prime } + 3 q ^ { \prime } = p$

[这个习题可以不用线性代数完成，但用线性代数来做更有趣。]

假设 $T \in { \mathcal { L } } ( V , W )$，且 $w _ { 1 } , \ldots , w _ { m }$ 是 range T 的一组基。证明存在 $\varphi _ { 1 } , \ldots , \varphi _ { m } \in { \mathcal { L } } ( V , \mathbf { F } )$ 使得

$$
T v = \varphi_ {1} (v) w _ {1} + \dots + \varphi_ {m} (v) w _ {m}
$$

对每个 $\nu \in V .$

假设 $\varphi \in \mathcal { L } ( V , \mathbf { F } )$。假设 $u \in V$ 不在 null ' 中。证明

$$
V = \operatorname{null} \varphi \oplus \{a u: a \in \mathbf {F} \}.
$$

假设 $\varphi _ { 1 }$ 和 $\varphi _ { 2 }$ 是从 V 到 F 的线性映射，且它们有相同的零空间。证明存在常数 $c \in \mathbf { F }$ 使得 $\varphi _ { 1 } = c \varphi _ { 2 }$

31 给出两个从 $\mathbf { R } ^ { 5 }$ 到 $\mathbf { R } ^ { 2 }$ 的线性映射 $T _ { 1 }$ 和 $T _ { 2 }$ 的例子，它们有相同的零空间，但 $T _ { 1 }$ 不是 $T _ { 2 }$ 的标量倍。

## 3.C 矩阵

## 用矩阵表示线性映射

我们知道，如果 $\nu _ { 1 } , \ldots , \nu _ { n }$ 是 V 的一组基且 $T \colon V \to W$ 是线性的，那么 $T \nu _ { 1 } , \ldots , T \nu _ { n }$ 的值决定了 T 在 V 中任意向量上的值（见 3.5）。正如我们很快将看到的，矩阵是一种有效记录 $T \nu _ { j } \mathrm { ' s }$ 相对于 W 的一组基的值的方法。

3.30 定义 矩阵，$A _ { j , k }$

设 m 和 n 表示正整数。一个 m 行 n 列的矩阵 A 是一个由 F 中元素组成的矩形阵列，具有 m 行和 n 列：

$$
A = \left( \begin{array}{c c c} A _ {1, 1} & \ldots & A _ {1, n} \\ \vdots & & \vdots \\ A _ {m, 1} & \ldots & A _ {m, n} \end{array} \right).
$$

记号 $A _ { j , k }$ 表示 A 的第 $j$ 行、第 $k$ 列的元素。换言之，第一个指标指行号，第二个指标指列号。

因此，$A _ { 2 , 3 }$ 指的是矩阵 A 的第二行、第三列的元素。

3.31 例 如果 $A = { \left( \begin{array} { l l l } { 8 } & { 4 } & { 5 - 3 i } \\ { 1 } & { 9 } & { 7 } \end{array} \right) }$ ，那么 $A _ { 2 , 3 } = 7 .$

现在我们来到本节的关键定义。

## 3.32 定义 线性映射的矩阵，${ \mathcal { M } } ( T )$

假设 $T \in { \mathcal { L } } ( V , W )$ 且 $\nu _ { 1 } , \ldots , \nu _ { n }$ 是 V 的一组基，$w _ { 1 } , \ldots , w _ { m }$ 是 W 的一组基。T 关于这些基的矩阵是 $m { \mathrm { - b y } } - n$ 矩阵 ${ \mathcal { M } } ( T )$，其元素 $A _ { j , k }$ 由下式定义

$$
T v _ {k} = A _ {1, k} w _ {1} + \dots + A _ {m, k} w _ {m}.
$$

如果从上下文中不能明确看出基，则使用记号 $\mathcal { M } \big ( T , ( \nu _ { 1 } , \dots , \nu _ { n } ) , ( w _ { 1 } , \dots , w _ { m } ) \big )$。

线性映射 $T \in { \mathcal { L } } ( V , W )$ 的矩阵 ${ \mathcal { M } } ( T )$ 依赖于 V 的基 $\nu _ { 1 } , \ldots , \nu _ { n }$ 和 W 的基 $w _ { 1 } , \ldots , w _ { m }$，也依赖于 T。然而，基通常可以从上下文中明确看出，因此常常不包含在记号中。

为了记住 ${ \mathcal { M } } ( T )$ 是如何由 $T ,$ 构造的，你可以在矩阵的上方写出定义域的基向量 $\nu _ { 1 } , \ldots , \nu _ { n }$，并在左侧写出 $T$ 所映射到的向量空间的基向量 $w _ { 1 } , \ldots , w _ { m }$，如下所示：

$$
\mathcal {M} (T) = \begin{array}{c} w _ {1} \\ \vdots \\ w _ {m} \end{array} \left( \begin{array}{c c c c c} v _ {1} & \ldots & v _ {k} & \ldots & v _ {n} \\ & & A _ {1, k} & & \\ & & \vdots & & \\ & & A _ {m, k} & & \end{array} \right).
$$

在上面的矩阵中只显示了第 $k ^ { \mathrm { { t h } } }$ 列。因此，上面矩阵中每个显示元素的第二个下标是 $k$。上面的图示应该提醒你，$T \nu _ { k }$ 可以通过将第 $k ^ { \mathrm { { t h } } }$ 列中的每个元素乘以左列中对应的 $w _ { j }$，然后将所得向量相加，从而由 ${ \mathcal { M } } ( T )$ 计算得到。

${ \mathbf { } } M ( T )$ 的第 $k ^ { t h }$ 列由将 $T \nu _ { k }$ 写成 $( w _ { 1 } , \ldots , w _ { m } ) .$ 的线性组合所需的标量组成

$$
T v _ {k} = \sum_ {j = 1} ^ {m} A _ {j, k} w _ {j}.
$$

若 $\mathbf { F } ^ { n }$ 到 $\mathbf { F } ^ { m }$ 的线性映射为 T，则除非另有说明，假定所涉及的基都是标准基（其中第 $k ^ { \mathrm { { t h } } }$ 个基向量在第 $k ^ { \mathrm { { t h } } }$ 个位置为 1，其余位置均为 0）。若把 $\mathbf { F } ^ { m }$ 的元素看作由 m 个数组成的列，则可以把 ${ \mathcal { M } } ( T )$ 的第 $k ^ { \mathrm { { t h } } }$ 列看作 $T$ 作用于第 $k ^ { \mathrm { { t h } } }$ 个标准基向量。

若 T 把 n 维向量空间映射到 m 维向量空间，则 .T/ 是一个 m 行 n 列的矩阵。

3.33 例 设 $T \in \mathcal { L } ( \mathbf { F } ^ { 2 } , \mathbf { F } ^ { 3 } )$ 由

$$
T (x, y) = (x + 3 y, 2 x + 5 y, 7 x + 9 y).
$$

定义。求 T 关于 $\mathbf { F } ^ { 2 }$ 和 $\mathbf { F } ^ { 3 }$ 的标准基的矩阵。

解 因为 $T ( 1 , 0 ) = ( 1 , 2 , 7 )$ 且 $T ( 0 , 1 ) = ( 3 , 5 , 9 )$，所以 $T$ 关于标准基的矩阵是下面的 3 行 2 列矩阵：

$$
\mathcal {M} (T) = \left( \begin{array}{c c} 1 & 3 \\ 2 & 5 \\ 7 & 9 \end{array} \right).
$$

处理 ${ \mathcal { P } } _ { m } ( \mathbf { F } )$ 时，除非上下文另有说明，使用标准基 1; $x , x ^ { 2 } , \ldots , x ^ { m }$。

3.34 例 设 $D \in \mathcal { L } \big ( \mathcal { P } _ { 3 } ( \mathbf { R } ) , \mathcal { P } _ { 2 } ( \mathbf { R } ) \big )$ 是由 $D p = p !$ 定义的微分映射。求 D 关于 ${ \mathcal { P } } _ { 3 } ( \mathbf { R } )$ 和 ${ \mathcal { P } } _ { 2 } ( \mathbf { R } )$ 的标准基的矩阵。

解 因为 $( x ^ { n } ) ^ { \prime } \ = \ n x ^ { n - 1 }$，所以 T 关于标准基的矩阵是下面的 3 乘 4 矩阵：

$$
\mathcal {M} (D) = \left( \begin{array}{c c c c} 0 & 1 & 0 & 0 \\ 0 & 0 & 2 & 0 \\ 0 & 0 & 0 & 3 \end{array} \right).
$$

## 矩阵的加法与标量乘法

在本节的其余部分，假设 V 和 W 都是有限维的，并且已经为这两个向量空间各选定了一组基。因此，对于从 V 到 W 的每个线性映射，我们都可以谈论它的矩阵（当然是关于所选定的基）。两个线性映射之和的矩阵是否等于这两个映射的矩阵之和？

目前这个问题没有意义，因为虽然我们已经定义了两个线性映射之和，但还没有定义两个矩阵之和。幸运的是，两个矩阵之和的显然定义具有正确的性质。具体地说，我们作如下定义。

## 3.35 定义 矩阵加法

两个大小相同的矩阵之和是通过将矩阵中对应位置的元素相加而得到的矩阵：

$$
\begin{array}{c} \left( \begin{array}{c c c} A _ {1, 1} & \ldots & A _ {1, n} \\ \vdots & & \vdots \\ A _ {m, 1} & \ldots & A _ {m, n} \end{array} \right) + \left( \begin{array}{c c c} C _ {1, 1} & \ldots & C _ {1, n} \\ \vdots & & \vdots \\ C _ {m, 1} & \ldots & C _ {m, n} \end{array} \right) \\ = \left( \begin{array}{c c c} A _ {1, 1} + C _ {1, 1} & \ldots & A _ {1, n} + C _ {1, n} \\ \vdots & & \vdots \\ A _ {m, 1} + C _ {m, 1} & \ldots & A _ {m, n} + C _ {m, n} \end{array} \right). \end{array}
$$

换句话说，$( A + C ) _ { j , k } = A _ { j , k } + C _ { j , k }$

在下面的结果中，假设三个线性映射 $S + T , S$ 和 T 都使用同一组基。

## 3.36 线性映射之和的矩阵

假设 S；$T \in { \mathcal { L } } ( V , W )$。则 $\mathcal { M } ( S + T ) = \mathcal { M } ( S ) + \mathcal { M } ( T )$

上述结果的验证留给读者。

仍然假设我们心中已有某组基，那么标量乘以线性映射的矩阵是否等于该标量乘以该线性映射的矩阵？这个问题同样没有意义，因为我们还没有定义矩阵的标量乘法。幸运的是，显然的定义再次具有正确的性质。

## 3.37 定义 矩阵的标量乘法

标量与矩阵的乘积是将矩阵中的每个元素都乘以该标量所得到的矩阵：

$$
\lambda \left( \begin{array}{c c c} A _ {1, 1} & \ldots & A _ {1, n} \\ \vdots & & \vdots \\ A _ {m, 1} & \ldots & A _ {m, n} \end{array} \right) = \left( \begin{array}{c c c} \lambda A _ {1, 1} & \ldots & \lambda A _ {1, n} \\ \vdots & & \vdots \\ \lambda A _ {m, 1} & \ldots & \lambda A _ {m, n} \end{array} \right).
$$

换言之，$( \lambda A ) _ { j , k } = \lambda A _ { j , k }$

在下面的结果中，假设两个线性映射 -T 和 T 都使用同一组基。

3.38 标量乘以线性映射的矩阵

假设 $\lambda \in \mathbf { F }$ 且 $T \in { \mathcal { L } } ( V , W )$。则 $\mathcal { M } ( \lambda T ) = \lambda \mathcal { M } ( T )$。

上述结果的验证同样留给读者。

因为现在已经为矩阵定义了加法和标量乘法，所以接下来出现一个向量空间就不足为奇了。我们只需要一点记号，以便给这个新的向量空间命名。

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
3.39 记号 $\mathbf{F}^{m,n}$
</div>

对于正整数 m 和 n，元素在 F 中的所有 m 行 n 列矩阵构成的集合记作 ${ \bf F } ^ { m , n }$

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
3.40 $\dim \mathbf{F}^{m,n} = mn$
</div>

设 m 和 n 是正整数。按照上面定义的加法和标量乘法，${ \bf F } ^ { m , n }$ 是一个维数为 mn 的向量空间。

证明 验证 ${ \bf { F } } ^ { m , n }$ 是向量空间的工作留给读者。注意 ${ \bf F } ^ { m , n }$ 的加法单位元是所有元素都等于 0 的 m 行 n 列矩阵。

读者还应验证：除一个元素为 1 外其余元素全为 0 的 m 行 n 列矩阵构成的列表是 ${ \bf F } ^ { m , n }$ 的一组基。这样的矩阵有 mn 个，因此 ${ \bf F } ^ { m , n }$ 的维数等于 mn。 厂

## 矩阵乘法

如前所述，设 $\nu _ { 1 } , \ldots , \nu _ { n }$ 是 V 的一组基，$w _ { 1 } , \ldots , w _ { m }$ 是 W 的一组基。还设我们有另一个向量空间 U，并且 $\boldsymbol { u } _ { 1 } , \ldots , \boldsymbol { u } _ { p }$ 是 U 的一组基。

考虑线性映射 $T \colon U \to V$ 和 $S \colon V  W .$。复合 $S T$ 是从 U 到 W 的线性映射。$\mathcal M ( S T )$ 是否等于 $\mathcal { M } ( S ) \mathcal { M } ( T ) \ ?$？这个问题目前还没有意义，因为我们尚未定义两个矩阵的乘积。我们将选择一种矩阵乘法的定义，使得这个问题有一个肯定的回答。让我们看看如何做到这一点。

假设 $\mathcal { M } ( S ) = A$ 和 $\mathcal { M } ( T ) = C$。对于 $1 \leq k \leq p$，我们有

$$
\begin{array}{l} (S T) u _ {k} = S \big (\sum_ {r = 1} ^ {n} C _ {r, k} v _ {r} \big) \\ \qquad = \sum_ {r = 1} ^ {n} C _ {r, k} S v _ {r} \\ \qquad = \sum_ {r = 1} ^ {n} C _ {r, k} \sum_ {j = 1} ^ {m} A _ {j, r} w _ {j} \\ \qquad = \sum_ {j = 1} ^ {m} \big (\sum_ {r = 1} ^ {n} A _ {j, r} C _ {r, k} \big) w _ {j}. \end{array}
$$

因此，$\mathcal M ( S T )$ 是一个 $m { \mathrm { - } } \mathrm { b y } - p$ 矩阵，其第 $j$ 行、第 $k$ 列的元素等于

$$
\sum_ {r = 1} ^ {n} A _ {j, r} C _ {r, k}.
$$

现在我们看到了如何定义矩阵乘法，使得所需的等式 $\mathcal { M } ( S T ) = \mathcal { M } ( S ) \mathcal { M } ( T )$ 成立。

## 3.41 定义 矩阵乘法

假设 A 是一个 m 行 n 列的矩阵，$C$ 是一个 n 行 p 列的矩阵。那么 $A C$ 定义为 m 行 p 列的矩阵，其第 $j$ 行、第 $k .$ 列的元素由以下等式给出：

$$
(A C) _ {j, k} = \sum_ {r = 1} ^ {n} A _ {j, r} C _ {r, k}.
$$

换句话说，$A C$ 的第 $j$ 行、第 $k .$ 列的元素，是通过取 A 的第 $j$ 行和 $C$ 的第 $k$ 列，将对应元素相乘，然后求和得到的。

注意，我们只当第一个矩阵的列数等于第二个矩阵的行数时才定义两个矩阵的乘积。

你可能在先前的课程中已经学过矩阵乘法的这个定义，尽管你可能没有见过它的动机。

3.42 例 这里我们将一个 3 乘 2 矩阵与一个 2 乘 4 矩阵相乘，得到一个 3 乘 4 矩阵：

$$
\left( \begin{array}{c c} 1 & 2 \\ 3 & 4 \\ 5 & 6 \end{array} \right) \left( \begin{array}{c c c c} 6 & 5 & 4 & 3 \\ 2 & 1 & 0 & - 1 \end{array} \right) = \left( \begin{array}{c c c c} 1 0 & 7 & 4 & 1 \\ 2 6 & 1 9 & 1 2 & 5 \\ 4 2 & 3 1 & 2 0 & 9 \end{array} \right).
$$

矩阵乘法不满足交换律。换句话说，即使两个乘积都有定义，AC 也不一定等于 CA（见习题 12）。矩阵乘法满足分配律和结合律（见习题 13 和 14）。

在下面的结果中，假设在考虑 $T \in { \mathcal { L } } ( U , V )$ 和 $S \in { \mathcal { L } } ( V , W )$ 时使用 V 的同一个基，在考虑 $S \in { \mathcal { L } } ( V , W )$ 和 $S T \in { \mathcal { L } } ( U , W )$ 时使用 W 的同一个基，在考虑 $T \in { \mathcal { L } } ( U , V )$ 和 $S T \in { \mathcal { L } } ( U , W )$ 时使用 $U$ 的同一个基。

3.43 线性映射乘积的矩阵

若 $T \in { \mathcal { L } } ( U , V )$ 且 $S \in { \mathcal { L } } ( V , W )$ ，则 $\mathcal { M } ( S T ) = \mathcal { M } ( S ) \mathcal { M } ( T )$

上述结果的证明就是矩阵乘法定义之前作为动机所做的计算。

在接下来的记号中，注意按惯例第一个指标表示行，第二个指标表示列，并用一个垂直居中的点作为占位符。

3.44 记号 $A _ { j , \cdot } , A _ { \cdot , k }$

设 A 是 m 行 n 列的矩阵。

- 若 $1 \leq j \leq m$ ，则 $A _ { j , }$ 表示由 A 的第 j 行组成的 1 行 n 列矩阵。

- 若 $1 \leq k \leq n$ ，则 $A _ { \cdot , k }$ 表示由 A 的第 k 列组成的 m 行 1 列矩阵。

3.45 例 若 $A = { \left( \begin{array} { l l l } { 8 } & { 4 } & { 5 } \\ { 1 } & { 9 } & { 7 } \end{array} \right) }$ ，则 $A _ { 2 }$ 是 A 的第 2 行，而 $A _ { \cdot , 2 }$ 是 A 的第 2 列。换言之，

$$
A _ {2, \cdot} = \left( \begin{array}{c c c} 1 & 9 & 7 \end{array} \right) \quad \text { and } \quad A _ {\cdot , 2} = \binom{4}{9}.
$$

一个 1 行 n 列矩阵与一个 n 行 1 列矩阵的乘积是一个 1 行 1 列矩阵。不过，我们常常将一个 1 行 1 列矩阵与其元素等同起来。

3.46 例 ${ \left( \begin{array} { l l } { 3 } & { 4 } \end{array} \right) } { \left( \begin{array} { l } { 6 } \\ { 2 } \end{array} \right) } = { \left( \begin{array} { l } { 2 6 } \end{array} \right) }$ ，因为 $3 \cdot 6 + 4 \cdot 2 = 2 6 .$

不过，我们可以将 26 与 26 等同起来，写作 ${ \left( \begin{array} { l l } { 3 } & { 4 } \end{array} \right) } { \left( \begin{array} { l } { 6 } \\ { 2 } \end{array} \right) } = 2 6 .$

我们的下一个结果给出了思考矩阵乘法的另一种方式：AC 的第 $j$ 行、第 k 列的元素等于（A 的第 j 行）乘以（C 的第 k 列）。

## 3.47 矩阵乘积的元素等于行乘以列

设 A 是 m 行 n 列的矩阵，C 是 n 行 p 列的矩阵。则

$$
(A C) _ {j, k} = A _ {j,.} C _ {., k}
$$

其中 $1 \leq j \leq m$ 且 $1 \leq k \leq p$

上述结果的证明可直接由定义得出。

3.48 例 上述结果与例 3.46 说明了为什么例 3.42 中乘积的第 2 行第 1 列的元素等于 26。

下一个结果给出了理解矩阵乘法的又一种方式。它表明 AC 的第 k 列等于 A 乘以 C 的第 k 列。

## 3.49 矩阵乘积的列等于矩阵乘以列

设 A 是 m 行 n 列的矩阵，C 是 n 行 p 列的矩阵。则

$$
(A C) _ {., k} = A C _ {., k}
$$

对 $1 \leq k \leq p$

同样，上述结果的证明可直接由定义得出，留给读者。

3.50 例 由上述结果与等式

$$
\left( \begin{array}{c c} 1 & 2 \\ 3 & 4 \\ 5 & 6 \end{array} \right) \binom{5}{1} = \left( \begin{array}{c} 7 \\ 1 9 \\ 3 1 \end{array} \right),
$$

我们看出为什么例 3.42 中矩阵乘积的第 2 列是上述等式的右端。

我们再给出一种理解 m 行 n 列矩阵与 n 行 1 列矩阵乘积的方式。下面的例子说明了这一方法。

3.51 例 在上面的例子中，3 行 2 列矩阵与 2 行 1 列矩阵的乘积是 3 行 2 列矩阵各列的线性组合，其中乘各列的标量来自该 2 行 1 列矩阵。具体地，(7\ (1\ (2\

$$
\left( \begin{array}{c} 7 \\ 1 9 \\ 3 1 \end{array} \right) = 5 \left( \begin{array}{c} 1 \\ 3 \\ 5 \end{array} \right) + 1 \left( \begin{array}{c} 2 \\ 4 \\ 6 \end{array} \right).
$$

下一个结果推广了上面的例子。同样，其证明可由定义容易地得出，留给读者。

## 3.52 列的线性组合

设 A 是一个 m×n 矩阵，且 $c = \left( \begin{array} { c } { { \strut c _ { 1 } } } \\ { { \strut \vdots } } \\ { { \strut c _ { n } } } \end{array} \right)$ 是一个 n×1 矩阵。

则

$$
A c = c _ {1} A _ {\cdot , 1} + \dots + c _ {n} A _ {\cdot , n}.
$$

换句话说，Ac 是 A 的列的一个线性组合，其中乘在各列上的标量来自 c。

关于矩阵乘法的另外两种理解方式由习题 10 和 11 给出。

## 习题 3.C

1 设 V 和 W 是有限维的，且 $T \in { \mathcal { L } } ( V , W )$ 。证明：对于 V 和 W 的每一组基的选择，T 的矩阵至少有 dim range T 个非零元素。

2 设 $D \in \mathcal { L } ( \mathcal { P } _ { 3 } ( \mathbf { R } ) , \mathcal { P } _ { 2 } ( \mathbf { R } ) )$ 是由 $\begin{array} { r } { D p \ = \ p ^ { \prime } . } \end{array}$ 定义的微分映射。求 ${ \mathcal { P } } _ { 3 } ( \mathbf { R } )$ 的一组基和 ${ \mathcal { P } } _ { 2 } ( \mathbf { R } )$ 的一组基，使得 D 关于这些基的矩阵为

$$
\left( \begin{array}{c c c c} 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 \end{array} \right).
$$

[将上面的习题与例 3.34 进行比较。下一道习题推广了上面的习题。]

3 设 V 和 W 是有限维的，且 $T \in { \mathcal { L } } ( V , W )$ 。证明：存在 V 的一组基和 W 的一组基，使得关于这些基，$\mathcal M ( T )$ 的所有元素都为 0，除了第 $j$ 行第 j 列的元素等于 1，其中 $1 \leq j \leq$ dim range $T .$。

4 设 $\nu _ { 1 } , \ldots , \nu _ { m }$ 是 V 的基，且 W 是有限维的。设 $T \in { \mathcal { L } } ( V , W )$。证明存在 W 的基 $w _ { 1 } , \ldots , w _ { n }$，使得 ${ \mathcal { M } } ( T )$ 的第一列（关于基 $\nu _ { 1 } , \ldots , \nu _ { m }$ 和 $w _ { 1 } , \ldots , w _ { n } )$）中除第一行第一列可能为 1 外，其余元素均为 0。

[在本习题中，与习题 3 不同，给定的是 V 的基，而不是可以自行选择 V 的基。]

5 设 $w _ { 1 } , \ldots , w _ { n }$ 是 W 的基，且 V 是有限维的。设 $T \in { \mathcal { L } } ( V , W )$。证明存在 V 的基 $\nu _ { 1 } , \ldots , \nu _ { m }$，使得 ${ \mathcal { M } } ( T )$ 的第一行（关于基 $\nu _ { 1 } , \ldots , \nu _ { m }$ 和 $w _ { 1 } , \ldots , w _ { n } )$）中除第一行第一列可能为 1 外，其余元素均为 0。

[在本习题中，与习题 3 不同，给定的是 W 的基，而不是可以自行选择 W 的基。]

6 设 V 和 W 是有限维的，且 $T \in { \mathcal { L } } ( V , W )$。证明 dim range $T = 1$ 当且仅当存在 V 的基和 $W$ 的基，使得关于这些基，${ \mathcal { M } } ( T )$ 的所有元素都等于 1。

7 验证 3.36。

8 验证 3.38。

9 证明 3.52。

10 设 A 是 m 行 n 列矩阵，C 是 n 行 p 列矩阵。证明

$$
(A C) _ {j, \cdot} = A _ {j, \cdot} C
$$

对 $1 ~ \leq ~ j ~ \leq ~ m$ 成立。换言之，证明 $A C$ 的第 j 行等于（$j \ \mathrm { o f } \ A )$ 的第 j 行乘以 C）。

11 设 $a = { \left( \begin{array} { l l l } { a _ { 1 } } & { \cdots } & { a _ { n } } \end{array} \right) }$ 是一个 1 乘 n 矩阵，C 是一个 n 乘 p 矩阵。证明

$$
a C = a _ {1} C _ {1, \cdot} + \dots + a _ {n} C _ {n, \cdot}.
$$

换言之，证明 $a C$ 是 C 的各行的线性组合，其中乘各行的标量来自 a。

给出一个 2 乘 2 矩阵的例子，说明矩阵乘法不满足交换律。换言之，找出 2 乘 2 矩阵 A 和 C，使得 $A C \neq C A$

13 证明分配律对矩阵加法和矩阵乘法成立。换言之，设 $A , B , C , D , E$，且 F 是大小使得 $A ( B + C )$ 和 $( D + E ) F$ 有意义的矩阵。证明 $A B + A C$ 和 $D F + E F$ 都有意义，并且 $A ( B + C ) = A B + A C { \mathrm { ~ a n d ~ } } ( D + E ) F = D F + E F$

14 证明矩阵乘法满足结合律。换言之，设 A、B 和 C 是大小使得 $( A B ) C$ 有意义的矩阵。证明 $A ( B C )$ 有意义，并且 $( A B ) C = A ( B C )$

15 设 A 是一个 n 乘 n 矩阵，且 $1 \leq j , k \leq n$。证明 $A ^ { 3 }$（其定义为 $A A A )$）的第 $j$ 行第 k 列的元素是

$$
\sum_ {p = 1} ^ {n} \sum_ {r = 1} ^ {n} A _ {j, p} A _ {p, r} A _ {r, k}.
$$

## 3.D 可逆性与同构向量空间

## 可逆线性映射

本节首先在线性映射的背景下定义可逆与逆的概念。

## 3.53 定义 可逆、逆

- 线性映射 $T \in { \mathcal { L } } ( V , W )$ 称为可逆的，如果存在线性映射 $S \in { \mathcal { L } } ( W , V )$ 使得 ST 等于 V 上的恒等映射且 TS 等于 W 上的恒等映射。

- 满足 $S T = I$ 和 $T S \ = \ I$ 的线性映射 $S \in { \mathcal { L } } ( W , V )$ 称为 T 的逆（注意第一个 I 是 V 上的恒等映射，第二个 I 是 W 上的恒等映射）。

## 3.54 逆是唯一的

可逆线性映射有唯一的逆。

证明 假设 $T \in { \mathcal { L } } ( V , W )$ 可逆，且 $S _ { 1 }$ 和 $S _ { 2 }$ 都是 T 的逆。则

$$
S _ {1} = S _ {1} I = S _ {1} (T S _ {2}) = (S _ {1} T) S _ {2} = I S _ {2} = S _ {2}.
$$

因此 $S _ { 1 } = S _ { 2 }$

既然我们知道逆是唯一的，我们就可以给它一个记号。

## 3.55 记号 $T ^ { - 1 }$

如果 T 可逆，则其逆记为 $T ^ { - 1 }$。换言之，如果 $T \in { \mathcal { L } } ( V , W )$ 可逆，则 $T ^ { - 1 }$ 是 $\mathcal { L } ( W , V )$ 中满足 $T ^ { - 1 } T = I$ 和 $T T ^ { - 1 } = I .$ 的唯一元素。

下面的结果刻画了可逆线性映射。

## 3.56 可逆性等价于单射性和满射性

一个线性映射可逆当且仅当它是单射的且是满射的。

证明 假设 $T \in { \mathcal { L } } ( V , W )$。我们需要证明 $T$ 可逆当且仅当它是单射的且是满射的。

首先假设 T 可逆。为证明 $T$ 是单射的，假设 u；$\nu \in V$ 且 $T u = T \nu$。则

$$
u = T ^ {- 1} (T u) = T ^ {- 1} (T v) = v,
$$

因此 $u = \nu .$。故 T 是单射的。

我们仍然假设 T 是可逆的。现在我们要证明 $T$ 是满射的。为此，设 $w \in W .$ 。那么 $w = T ( T ^ { - 1 } w )$ ，这表明 w 在 $T .$ 的值域中。因此值域 $T = W$ 。于是 $T$ 是满射的，完成了这个方向的证明。

现在假设 $T$ 既是单射的又是满射的。我们要证明 $T$ 是可逆的。对每个 $w \in W ,$ ，定义 Sw 为 V 中满足 $T ( S w ) = w$ 的唯一元素（这样的元素的存在性与唯一性分别由 T 的满射性与单射性得出）。显然 $T \circ S$ 等于 $W .$ 上的恒等映射。

为了证明 $S \circ T$ 等于 $V ,$ 上的恒等映射，设 $\nu \in V .$ 。那么

$$
T \big ((S \circ T) v \big) = (T \circ S) (T v) = I (T v) = T v.
$$

这个等式意味着 $( S \circ T ) \nu = \nu$ （因为 T 是单射的）。因此 $S \circ T$ 等于 V 上的恒等映射。

为了完成证明，我们需要证明 S 是线性的。为此，假设 $w _ { 1 } , w _ { 2 } \in W .$ 。那么

$$
T (S w _ {1} + S w _ {2}) = T (S w _ {1}) + T (S w _ {2}) = w _ {1} + w _ {2}.
$$

因此 $S w _ { 1 } + S w _ { 2 }$ 是 V 中被 T 映到 $w _ { 1 } + w _ { 2 }$ 的唯一元素。根据 S 的定义，这意味着 $S ( w _ { 1 } + w _ { 2 } ) = S w _ { 1 } + S w _ { 2 }$ 。于是 $S$ 满足线性所需的加法性质。

齐次性的证明是类似的。具体地说，如果 $w \in W$ 且 $\lambda \in \mathbf { F }$ ，那么

$$
T (\lambda S w) = \lambda T (S w) = \lambda w.
$$

因此 $\lambda S w$ 是 V 中被 T 映到 $\lambda w .$ 的唯一元素。根据 $S$ 的定义，这意味着 $S ( \lambda w ) = \lambda S w$ 。于是 S 是线性的，正如所要求的那样。 ■

## 3.57 例 不可逆的线性映射

- 从 ${ \mathcal { P } } ( \mathbf { R } )$ 到 ${ \mathcal { P } } ( \mathbf { R } )$ 的乘以 $x ^ { 2 }$ 线性映射（见 3.4）不是可逆的，因为它不是满射的（1 不在值域中）。

从 $\mathbf { F } ^ { \infty }$ 到 $\mathbf { F } ^ { \infty }$ 的后移线性映射（见 3.4）不是可逆的，因为它不是单射的（$[ ( 1 , 0 , 0 , 0 , \dots )$ 在零空间中）。

## 同构的向量空间

下一个定义刻画了两个向量空间本质相同、只是向量空间中元素的名称不同的想法。

3.58 定义 同构，同构的

- 同构是可逆线性映射。

如果从一个向量空间到另一个向量空间存在同构，则称这两个向量空间是同构的。

把同构 $T \colon V \to W$ 看作将 $\nu \in V$ 重新标记为 $T \nu \in W .$。这一观点解释了为什么两个同构的向量空间具有相同的向量空间性质。术语「同构」和「可逆线性映射」含义

```txt
希腊词 isos 意为相等；希腊词 morph 意为形状。因此 isomorphic 字面意思就是形状相等。
```

相同。当你想强调两个空间本质相同时，使用「同构」。

## 3.59 维数表明向量空间是否同构

F 上的两个有限维向量空间同构，当且仅当它们具有相同的维数。

证明 首先假设 V 和 W 是同构的有限维向量空间。于是存在从 V 到 W 上的同构 T。因为 T 是可逆的，我们有 null $T = \{ 0 \}$ 和 range $T = W .$。因此 dim null $T = 0$ 且 dim range $T = \dim W .$。公式

$$
\dim V = \dim \text { null } T + \dim \text { range } T
$$

（线性映射基本定理，即 3.22）于是成为等式 dim $V = \dim W ,$，从而完成了一个方向的证明。

为证明另一个方向，假设 V 和 W 是维数相同的有限维向量空间。设 $\nu _ { 1 } , \ldots , \nu _ { n }$ 是 V 的一组基，$w _ { 1 } , \ldots , w _ { n }$ 是 W 的一组基。令 $T \in { \mathcal { L } } ( V , W )$ 由下式定义：

$$
T (c _ {1} v _ {1} + \dots + c _ {n} v _ {n}) = c _ {1} w _ {1} + \dots + c _ {n} w _ {n}.
$$

则 T 是良定义的线性映射，因为 $\nu _ { 1 } , \ldots , \nu _ { n }$ 是 V 的一组基（见 3.5）。此外，T 是满射的，因为 $w _ { 1 } , \ldots , w _ { n }$ 张成 W。进一步，null $T = \{ 0 \}$，因为 $w _ { 1 } , \ldots , w _ { n }$ 线性无关；因此 T 是单射的。由于 T 既是单射的又是满射的，它是同构（见 3.56）。因此 V 和 W 同构，正如所愿。

上述结果意味着每个有限维向量空间 V 都同构于 $\mathbf { F } ^ { n }$，其中 $n = \dim V .$

如果 $\nu _ { 1 } , \ldots , \nu _ { n }$ 是 V 的一组基，$w _ { 1 } , \ldots , w _ { m }$ 是 W 的一组基，那么对每个 $T \in { \mathcal { L } } ( V , W )$，我们有一个矩阵 $\boldsymbol { \mathcal { M } } ( T ) \in \mathbf { F } ^ { m , n }$。换言之，一旦为 V 和 W 固定了基，就成为一个从 ${ \mathcal { L } } ( V , W )$ 到 $\operatorname { t o } \mathbf { F } ^ { m , n }$ 的函数。注意 3.36 和 3.38 表明这是一个线性映射。这个线性映射实际上是可逆的，正如我们现在所证明的。

因为每个有限维向量空间都同构于某个 $\mathbf { F } ^ { n }$，为什么不直接研究 $\mathbf { F } ^ { n }$，而要研究更一般的向量空间呢？回答这个问题时要注意，对 $\mathbf { F } ^ { n }$ 的研究很快就会引出其他向量空间。例如，我们会遇到线性映射的零空间和值域。尽管这些向量空间中的每一个都同构于某个 $\mathbf { F } ^ { n }$，但以这种方式看待它们往往会增加复杂性，却不会带来新的洞见。

## 3.60 ${ \mathcal { L } } ( V , W )$ 与 $\mathbf { F } ^ { m , n }$ 同构

设 $\nu _ { 1 } , \ldots , \nu _ { n }$ 是 V 的一组基，$w _ { 1 } , \ldots , w _ { m }$ 是 W 的一组基。那么 是 ${ \mathcal { L } } ( V , W )$ 与 ${ \bf F } ^ { m , n }$ 之间的同构

证明 我们已经注意到 是线性的。我们需要证明 是单射的且是满射的。两者都很容易。我们从单射性开始。如果 $T \in { \mathcal { L } } ( V , W )$ 且 $\mathcal { M } ( T ) = 0$，那么对 $k = 1 , \ldots , n$ 有 $T \nu _ { k } = 0$。因为 $\nu _ { 1 } , \ldots , \nu _ { n }$ 是 V 的一组基，这意味着 $T = 0$。因此 是单射的（由 3.16）。

为证明 是满射的，设 $A \in \mathbf { F } ^ { m , n }$。令 T 是从 V 到 $W$ 的线性映射，使得

$$
T v _ {k} = \sum_ {j = 1} ^ {m} A _ {j, k} w _ {j}
$$

对 $k = 1 , \ldots , n$ 成立（见 3.5）。显然 ${ \mathcal { M } } ( T )$ 等于 A，因此 的值域等于 ${ \bf F } ^ { m , n }$，正如所愿。■

现在我们可以确定从一个有限维向量空间到另一个有限维向量空间的线性映射所构成的向量空间的维数。

3.61 dim ${ \mathcal { L } } ( V , W ) = ( \dim V ) ( \dim W )$

假设 V 和 W 是有限维的。那么 ${ \mathcal { L } } ( V , W )$ 是有限维的，并且

$$
\dim \mathcal {L} (V, W) = (\dim V) (\dim W).
$$

证明 这由 3.60、3.59 和 3.40 推出。

## 将线性映射视为矩阵乘法

之前我们定义了线性映射的矩阵。现在我们定义向量的矩阵。

## 3.62 定义 向量的矩阵，$\mathcal { M } ( \nu )$

假设 $\nu ~ \in ~ V$ 且 $\nu _ { 1 } , \ldots , \nu _ { n }$ 是 V 的一个基。v 关于这个基的矩阵是 n 行 1 列的矩阵

$$
\mathcal {M} (v) = \left( \begin{array}{c} c _ {1} \\ \vdots \\ c _ {n} \end{array} \right),
$$

其中 $c _ { 1 } , \ldots , c _ { n }$ 是满足

$$
v = c _ {1} v _ {1} + \dots + c _ {n} v _ {n}.
$$

的标量。向量 $\nu \in V$ 的矩阵 $\mathcal { M } ( \nu )$ 既依赖于 V 的基 $\nu _ { 1 } , \ldots , \nu _ { n }$，也依赖于 v。不过，基通常可以从上下文中明确看出，因此记号中不包含它。

## 3.63 例 向量的矩阵

$2 - 7 x + 5 x ^ { 3 }$ 关于 ${ \mathcal { P } } _ { 3 } ( \mathbf { R } )$ 的标准基的矩阵为

$$
\left( \begin{array}{c} 2 \\ - 7 \\ 0 \\ 5 \end{array} \right).
$$

向量 $x \in \mathbf { F } ^ { n }$ 关于标准基的矩阵，是通过把 x 的坐标写成 n 行 1 列矩阵的元素而得到的。换言之，若 $x = ( x _ { 1 } , \ldots , x _ { n } ) \in \mathbf { F } ^ { n }$，则

$$
\mathcal {M} (x) = \left( \begin{array}{c} x _ {1} \\ \vdots \\ x _ {n} \end{array} \right).
$$

有时我们希望把 V 的元素重新标记为 $n { \mathrm { - } } \mathbf { b } \mathbf { y } { \mathrm { - } } \mathbf { l }$ 矩阵。一旦选定基 $\nu _ { 1 } , \ldots , \nu _ { n }$，将 $\nu \in V$ 映为 $\mathcal { M } ( \nu )$ 的函数 $\mathcal { M }$ 就是 V 到 $\mathbf { F } ^ { n , 1 }$ 上的同构，它实现了这种重新标记。

回忆一下，如果 A 是 m 行 n 列的矩阵，那么 $A . _ { , k }$ 表示 A 的第 $k ^ { \mathrm { { t h } } }$ 列，视作 m 行 1 列的矩阵。在下一个结果中，$\mathcal { M } ( \nu _ { k } )$ 是关于 $W .$ 的基 $w _ { 1 } , \ldots , w _ { m }$ 计算的。

$$
3. 6 4 \quad \mathcal {M} (T) _ {., k} = \mathcal {M} (v _ {k}).
$$

设 $T \in { \mathcal { L } } ( V , W )$，$\nu _ { 1 } , \ldots , \nu _ { n }$ 是 V 的基，$w _ { 1 } , \ldots , w _ { m }$ 是 W 的基。令 $1 \leq k \leq n$。那么 ${ \mathcal { M } } ( T )$ 的第 $k ^ { \mathrm { { t h } } }$ 列（记作 $\mathcal { M } ( T ) . _ { \cdot } _ { k }$）等于 $\mathcal { M } ( \nu _ { k } )$。

证明 所要求的结果直接由 ${ \mathcal { M } } ( T )$ 和 $\mathcal { M } ( \nu _ { k } )$ 的定义得出。■

下一个结果表明线性映射的矩阵、向量的矩阵以及矩阵乘法这几个概念是如何结合在一起的。

## 3.65 线性映射的作用如同矩阵乘法

设 $T \in { \mathcal { L } } ( V , W )$ 且 $\nu \in V .$。设 $\nu _ { 1 } , \ldots , \nu _ { n }$ 是 V 的基，$w _ { 1 } , \ldots , w _ { m }$ 是 W 的基。那么

$$
\mathcal {M} (T v) = \mathcal {M} (T) \mathcal {M} (v).
$$

证明 假设 $\nu = c _ { 1 } \nu _ { 1 } + \cdot \cdot \cdot + c _ { n } \nu _ { n }$，其中 $c _ { 1 } , \dotsc , c _ { n } \in \mathbf { F }$。因此

## 3.66

$$
T v = c _ {1} T v _ {1} + \dots + c _ {n} T v _ {n}.
$$

因此

$$
\begin{array}{r l} \mathcal {M} (T v) & = c _ {1} \mathcal {M} (T v _ {1}) + \dots + c _ {n} \mathcal {M} (T v _ {n}) \\ & = c _ {1} \mathcal {M} (T) _ {\cdot , 1} + \dots + c _ {n} \mathcal {M} (T) _ {\cdot , n} \\ & = \mathcal {M} (T) \mathcal {M} (v), \end{array}
$$

其中第一个等式由 3.66 和 $\mathcal { M }$ 的线性性得出，第二个等式来自 3.64，最后一个等式来自 3.52。

每个 m 行 n 列矩阵 A 都诱导一个从 $\mathbf { F } ^ { n , 1 } \mathrm { t o } \mathbf { F } ^ { m , 1 }$ 出发的线性映射，即把 $x \in \mathbf { F } ^ { n , 1 }$ 映为 $A x \in \mathbf { F } ^ { m , 1 }$ 的矩阵乘法函数。上述结果可用于将每个线性映射（从一个有限维向量空间到另一个有限维向量空间）在通过 $\mathcal { M }$ 给出的同构进行适当重新标记后，视为一个矩阵乘法映射。具体地说，如果 $T \in { \mathcal { L } } ( V , W )$，并且我们将 $\nu \in V$ 与 $\mathcal { M } (  { \boldsymbol \nu } ) \in  { \mathbf { F } } ^ { n , 1 }$ 等同起来，那么上述结果说明我们可以将 $T \nu$ 与 $\mathcal { M } ( T ) \mathcal { M } ( \nu )$ 等同起来

由于上述结果使我们能够（通过同构）把每个线性映射看作在 $\mathbf { F } ^ { n , 1 }$ 上乘以某个矩阵 A，请记住，具体的矩阵 A 不仅依赖于线性映射，还依赖于基的选择。后面章节中许多最重要结果的主题之一，就是选择使矩阵 A 尽可能简单的基。

在本书中，我们关注的是线性映射而不是矩阵。然而，有时把线性映射看作矩阵（或把矩阵看作线性映射）会带来重要的洞见，我们会发现这些洞见很有用。

## 算子

从向量空间到自身的线性映射如此重要，以至于它们有一个特殊的名称和特殊的记号。

3.67 定义 算子，${ \mathcal { L } } ( V )$

- 从向量空间到自身的线性映射称为算子。

- 记号 ${ \mathcal { L } } ( V )$ 表示 V 上所有算子的集合。换言之，$\mathcal { L } ( V ) = \mathcal { L } ( V , V )$

线性代数中最深刻、最重要的部分，以及本书其余的大部分内容，都涉及算子。

线性映射如果既是单射的又是满射的，则称为可逆的。对于算子，你可能会想，仅单射性或仅满射性是否就足以推出可逆性。在

无限维向量空间上，这两个条件中的任何一个单独都不能推出可逆性，如下一个例子所示，该例子使用了例 3.4 中的两个熟悉的算子。

## 3.68 例 单射性和满射性都不能推出可逆性

- ${ \mathcal { P } } ( \mathbf { R } )$ 上的乘以 $x ^ { 2 }$ 算子 是单射的但不是满射的。

- $\mathbf { F } ^ { \infty }$ 上的后移算子 是满射的但不是单射的。

鉴于上面的例子，下一个结果非常引人注目——它表明，对于有限维向量空间上的算子，单射性或满射性单独成立就能推出另一个条件。通常，检验有限维向量空间上的算子是否为单射更容易，然后我们就自动得到满射性。

3.69 有限维中单射性等价于满射性 设 V 是有限维的，且 $T \in { \mathcal { L } } ( V )$ 则下列条件等价：

(a) T 可逆；

(b) T 是单射的；

(c) T 是满射的。

证明 显然 (a) 推出 (b)。

现在假设 (b) 成立，即 T 是单射的。于是 null $T = \{ 0 \}$（由 3.16）。由线性映射基本定理（3.22），我们有

$$
\begin{array}{c} \dim \text { range } T = \dim V - \dim \text { null } T \\ = \dim V. \end{array}
$$

因此 range T 等于 V。于是 T 是满射的。所以 (b) 推出 (c)。

现在假设 (c) 成立，即 T 是满射的。于是 range $T = V .$ 由线性映射基本定理（3.22），我们有

$$
\begin{array}{r l} \dim \text { null } T & = \dim V - \dim \text { range } T \\ & = 0. \end{array}
$$

于是 null T 等于 f0g。因此 T 是单射的（由 3.16），所以 T 可逆（我们已经知道 T 是满射的）。因此 (c) 推出 (a)，证明完成。 ■

下一个例子说明了前面结果的力量。虽然不用线性代数也有可能证明下面例子中的结果，但使用线性代数的证明更简洁、更容易。

3.70 例 证明对每个多项式 $q \in \mathcal { P } ( { \bf R } )$ ，存在多项式 $p \in \mathcal { P } ( \mathbf { R } )$ 使得 $\left( ( x ^ { 2 } + 5 x + 7 ) p \right) ^ { \prime \prime } = q$

解 例 3.68 表明，3.69 的奇妙之处并不适用于无限维向量空间 ${ \mathcal { P } } ( \mathbf { R } )$。然而，每个非零多项式 q 都有某个次数 m。通过将注意力限制在 ${ \mathcal { P } } _ { m } ( \mathbf { R } )$ 上，我们可以在一个有限维向量空间中工作。

假设 $q \in \mathcal { P } _ { m } ( \mathbf { R } )$。定义 $T \colon \mathscr { P } _ { m } ( \mathbf { R } )  \mathscr { P } _ { m } ( \mathbf { R } )$ 为

$$
T p = \big ((x ^ {2} + 5 x + 7) p \big) ^ {\prime \prime}.
$$

将一个非零多项式乘以 $( x ^ { 2 } + 5 x + 7 )$ 会使次数增加 2，然后求两次导数会使次数减少 2。因此 T 确实是 $\mathcal { P } _ { m } ( \mathbf { R } )$ 上的一个算子。

所有二阶导数等于 0 的多项式都具有 $a x + b$ 的形式，其中 $a , b \in \mathbf { R }$。因此 null $T = \left\{ 0 \right\}$。所以 T 是单射的。

现在 3.69 蕴含 T 是满射的。因此存在一个多项式 $p \in \mathcal { P } _ { m } ( \mathbf { R } )$ 使得 $\left( ( x ^ { 2 } + 5 x + 7 ) p \right) ^ { \prime \prime } = q$，正如所要求的那样。

6.A 节中的习题 30 给出了 $3 . 6 9$ 的一个类似但更为壮观的应用。该习题中的结果如果不使用线性代数，是相当难以证明的。

## 习题 3.D

1 假设 $T \in { \mathcal { L } } ( U , V )$ 和 $S \in { \mathcal { L } } ( V , W )$ 都是可逆线性映射。证明 $S T \in { \mathcal { L } } ( U , W )$ 是可逆的，并且 $( S T ) ^ { - 1 } = T ^ { - 1 } S ^ { - 1 }$

2 假设 V 是有限维的且 dim $V > 1$。证明 V 上不可逆算子的集合不是 ${ \mathcal { L } } ( V )$ 的子空间。

3 设 V 是有限维的，U 是 V 的子空间，且 $S \in { \mathcal { L } } ( U , V )$。证明：存在可逆算子 $T \in { \mathcal { L } } ( V )$，使得对每个 $u \in U$ 都有 $T u = S u$，当且仅当 S 是单射的。

4 设 W 是有限维的，且 $T _ { 1 } , T _ { 2 } \in \mathcal { L } ( V , W )$。证明：null $T _ { 1 } ~ =$ = null $T _ { 2 }$ 当且仅当存在可逆算子 $S \in { \mathcal { L } } ( W )$，使得 $T _ { 1 } = S T _ { 2 }$。

5 设 V 是有限维的，且 $T _ { 1 } , T _ { 2 } \in \mathcal { L } ( V , W )$。证明：range $T _ { 1 } = \mathrm { r a n g e } T _ { 2 }$ 当且仅当存在可逆算子 $S \in { \mathcal { L } } ( V )$，使得 $T _ { 1 } = T _ { 2 } S$。

6 设 V 和 W 是有限维的，且 $T _ { 1 } , T _ { 2 } \in \mathcal { L } ( V , W )$。证明：存在可逆算子 $R \in { \mathcal { L } } ( V )$ 和 $S \in { \mathcal { L } } ( W )$，使得 $T _ { 1 } = S T _ { 2 } R$，当且仅当 dim null $T _ { 1 } = \mathrm { d i m n u l l } T _ { 2 }$。

7 设 V 和 W 是有限维的。令 $\nu \in V .$。令

$$
E = \{T \in \mathcal {L} (V, W): T v = 0 \}.
$$

(a) 证明 E 是 ${ \mathcal { L } } ( V , W )$ 的子空间。

(b) 设 $\nu \neq 0$。dim E 是多少？

设 V 是有限维的，且 $T \colon V \to W$ 是从 V 到 W 的满射线性映射。证明：存在 V 的子空间 $U$，使得 $T | _ { U }$ 是从 U 到 W 的同构。（这里 $T | _ { U }$ 表示限制在 U 上的函数 T。换言之，$T | _ { U }$ 是以 U 为定义域的函数，其中对每个 $u \in U . )$，$T | _ { U }$ 由 $T | _ { U } ( u ) = T u$ 定义。）

9 设 V 是有限维的，且 S; $T \in { \mathcal { L } } ( V )$。证明 $S T$ 可逆当且仅当 S 和 T 都可逆。

10 设 V 是有限维的，且 $S , T \in { \mathcal { L } } ( V )$。证明 $S T = I$ 当且仅当 $T S = I .$

11 设 V 是有限维的，S; T; $U \in { \mathcal { L } } ( V )$ 且 $S T U = I .$。证明 T 可逆且 $T ^ { - 1 } = U S$

12 证明：若去掉 V 是有限维的这一假设，上一习题中的结论可能不成立

13 设 V 是有限维向量空间，且 $R , S , T \in { \mathcal { L } } ( V )$ 满足 RST 是满射的。证明 S 是单射的。

14 设 $\nu _ { 1 } , \ldots , \nu _ { n }$ 是 V 的一组基。证明由

$$
T v = \mathcal {M} (v)
$$

定义的映射 $T \colon V \to \mathbf { F } ^ { n , 1 }$ 是 V 到 $\mathbf { F } ^ { n , 1 }$ 的同构；这里 $\mathcal { M } ( \nu )$ 是 $\nu \in V$ 关于基 $\nu _ { 1 } , \ldots , \nu _ { n }$ 的矩阵

15 证明从 $\mathbf { F } ^ { n , 1 } \mathbf { \Omega } _ { \mathrm { t o } } \mathbf { F } ^ { m , 1 }$ 出发的每个线性映射都由矩阵乘法给出。换言之，证明：若 $T \in \bar { \mathcal { L } } ( \mathbf { F } ^ { n , 1 } , \bar { \mathbf { F } } ^ { m , 1 } )$，则存在一个 $m { \mathrm { - b y } } { \cdot } n$ 矩阵 A，使得对每个 $x \in \mathbf { F } ^ { n , 1 }$ 都有 $T x = A x$

16 设 V 是有限维的，且 $T \in { \mathcal { L } } ( V )$。证明 T 是恒等算子的标量倍当且仅当对每个 $S \in { \mathcal { L } } ( V )$ 都有 $S T = T S$

17 设 V 是有限维的，且 ${ \mathcal { L } } ( V )$ 是 $S T \in { \mathcal { E } }$ 的子空间，使得对所有 $T S \ \in \mathcal { E }$ 和所有 $S ~ \in { \mathcal { L } } ( V )$ 都有 $T \in \mathcal { E }$。证明 ${ \mathcal { E } } = \{ 0 \} \mathrm { o r } { \mathcal { E } } = { \mathcal { L } } ( V )$

18 证明 V 与 $ { \mathcal { L } } (  { \mathbf { F } } , V )$ 是同构的向量空间。

19 设 $T \in \mathcal { L } \big ( \mathcal { P } ( { \bf R } ) \big )$ 使得 T 是单射的，且对每个非零多项式 $T p \leq \deg p$ 都有 deg $p \in \mathcal { P } ( \mathbf { R } )$。

(a) 证明 T 是满射的。

(b) 证明对每个非零 $T p = \deg p$ 都有 deg $p \in \mathcal { P } ( \mathbf { R } )$。

设 n 是正整数，且对 $A _ { i , j } \in \mathbf { F }$ 有 $i , j = 1 , \ldots , n$。证明下列命题等价（注意下面两部分中方程个数都等于变量个数）：

(a) 平凡解 $x _ { 1 } = \cdots = x _ { n } = 0$ 是下列齐次方程组的唯一解：

$$
\sum_ {k = 1} ^ {n} A _ {1, k} x _ {k} = 0
$$

$$
\sum_ {k = 1} ^ {n} A _ {n, k} x _ {k} = 0.
$$

(b) 对每个 $c _ { 1 } , \ldots , c _ { n } \in \mathbf { F }$，方程组都有解

$$
\sum_ {k = 1} ^ {n} A _ {1, k} x _ {k} = c _ {1}
$$

$$
\sum_ {k = 1} ^ {n} A _ {n, k} x _ {k} = c _ {n}.
$$

## 3.E 向量空间的积与商

## 向量空间的积

与处理多个向量空间时通常的做法一样，所使用的所有向量空间都应定义在同一个域上。

## 3.71 定义 向量空间的积

假设 $V _ { 1 } , \ldots , V _ { m }$ 是 $\mathbf { F }$ 上的向量空间

- $V _ { 1 } \times \cdots \times V _ { m }$ 上的乘积定义为

$$
V _ {1} \times \dots \times V _ {m} = \left\{\left(v _ {1}, \dots , v _ {m}\right): v _ {1} \in V _ {1}, \dots , v _ {m} \in V _ {m} \right\}.
$$

- $V _ { 1 } \times \cdots \times V _ { m }$ 上的加法定义为

$$
(u _ {1}, \dots , u _ {m}) + (v _ {1}, \dots , v _ {m}) = (u _ {1} + v _ {1}, \dots , u _ {m} + v _ {m}).
$$

- $V _ { 1 } \times \cdots \times V _ { m }$ 上的标量乘法定义为

$$
\lambda (v _ {1}, \dots , v _ {m}) = (\lambda v _ {1}, \dots , \lambda v _ {m}).
$$

3.72 例 $\mathcal { P } _ { 2 } ( { \bf R } ) \times { \bf R } ^ { 3 }$ 的元素是长度为 2 的列表，其中列表的第一项是 ${ \mathcal { P } } _ { 2 } ( \mathbf { R } )$ 的元素，列表的第二项是 $\mathbf { R } ^ { 3 }$ 的元素

例如，$\big ( 5 - 6 x + 4 x ^ { 2 } , ( 3 , 8 , 7 ) \big ) \in \mathcal { P } _ { 2 } ( \mathbf { R } ) \times \mathbf { R } ^ { 3 } .$

下一个结果应理解为：向量空间的乘积是一个向量空间，其加法和标量乘法按上述定义。

## 3.73 向量空间的乘积是向量空间

假设 $V _ { 1 } , \ldots , V _ { m }$ 是 F 上的向量空间。那么 $V _ { 1 } \times \cdots \times V _ { m }$ 是 F 上的向量空间。

上述结果的证明留给读者。注意，$V _ { 1 } \times \cdots \times V _ { m }$ 的加法单位元是 $( 0 , \ldots , 0 )$，其中 $j ^ { \mathrm { t h } }$ 位置上的 0 是 $V _ { j }$ 的加法单位元。$( \nu _ { 1 } , \ldots , \nu _ { m } ) \in V _ { 1 } \times \ldots \times V _ { m }$ 的加法逆元是 $( - \nu _ { 1 } , \ldots , - \nu _ { m } )$

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
3.74 例 $R^{2} \times R^{3}$ 是否等于 $R^{5}$？$R^{2} \times R^{3}$ 是否与 $R^{5}$ 同构？
解 $R^{2} \times R^{3}$ 的元素是列表 $((x_{1}, x_{2}), (x_{3}, x_{4}, x_{5}))$，其中 $x_{1}, x_{2}, x_{3}, x_{4}, x_{5} \in R$。
$R^{5}$ 的元素是列表 $(x_{1}, x_{2}, x_{3}, x_{4}, x_{5})$，其中 $x_{1}, x_{2}, x_{3}, x_{4}, x_{5} \in R$。
尽管它们看起来几乎相同，但它们不是同一种对象。$R^{2} \times R^{3}$ 的元素是长度为 2 的列表（其中第一项本身是长度为 2 的列表，第二项是长度为 3 的列表），而 $R^{5}$ 的元素是长度为 5 的列表。因此 $R^{2} \times R^{3}$ 不等于 $R^{5}$。
将向量 $((x_{1}, x_{2}), (x_{3}, x_{4}, x_{5})) \in R^{2} \times R^{3}$ 映为 $(x_{1}, x_{2}, x_{3}, x_{4}, x_{5}) \in R^{5}$ 的线性映射显然是 $R^{2} \times R^{3}$ 到 $R^{5}$ 上的同构。因此这两个向量空间是同构的。
在这种情况下，这个同构如此自然，以至于我们应当把它看作重新标记。有些人甚至会非正式地说 $R^{2} \times R^{3}$ 等于 $R^{5}$，这在技术上并不正确，但抓住了通过重新标记进行等同的精神。
下一个例子说明了 3.76 证明的思想。
3.75 例 求 $\mathcal{P}_{2}(\mathbf{R}) \times \mathbf{R}^{2}$ 的一个基。
解 考虑 $\mathcal{P}_{2}(\mathbf{R}) \times \mathbf{R}^{2}$ 的元素的这个长度为 5 的列表：
$(1, (0, 0)), (x, (0, 0)), (x^{2}, (0, 0)), (0, (1, 0)), (0, (0, 1))$。
上面的列表线性无关，并且张成 $P_{2}(\mathbf{R}) \times \mathbf{R}^{2}$。因此它是 $\mathcal{P}_{2}(\mathbf{R}) \times \mathbf{R}^{2}$ 的一个基。
3.76 积空间的维数是维数之和
假设 $V_{1}, \ldots, V_{m}$ 是有限维向量空间。则 $V_{1} \times \cdots \times V_{m}$ 是有限维的，并且
$\dim(V_{1} \times \cdots \times V_{m}) = \dim V_{1} + \cdots + \dim V_{m}$。
证明 选取每个 $V_{j}$ 的一个基。对于每个 $V_{j}$ 的每个基向量，考虑 $V_{1} \times \cdots \times V_{m}$ 中在第 $j^{th}$ 个位置等于该基向量而在其他位置等于 0 的元素。所有这样的向量构成的列表线性无关并且张成 $V_{1} \times \cdots \times V_{m}$。因此它是 $V_{1} \times \cdots \times V_{m}$ 的一个基。这个基的长度是 dim $V_{1} + \cdots + dim V_{m}$，正如所愿。
</div>

## 积与直和

在下一个结果中，由 $U _ { 1 } + \cdots + U _ { m }$ 的定义可知映射 是满射的。因此，下面结果中的最后一个词可以从「单射的」改为「可逆的」。

## 3.77 积与直和

假设 $U _ { 1 } , \dots , U _ { m }$ 是 V 的子空间。定义线性映射 $\Gamma : U _ { 1 } \times \cdots \times U _ { m } \to U _ { 1 } + \cdots + U _ { m }$ 为

$$
\Gamma (u _ {1}, \dots , u _ {m}) = u _ {1} + \dots + u _ {m}.
$$

那么 $U _ { 1 } + \cdots + U _ { m }$ 是直和当且仅当 是单射的。

证明 线性映射 是单射的，当且仅当把 0 写成和 $u _ { 1 } + \cdots + u _ { m }$ 的唯一方式（其中每个 $u _ { j }$ 属于 $U _ { j }$）是令每个 $u _ { j }$ 都等于 0。因此，由 1.44 可知， 是单射的当且仅当 $U _ { 1 } + \cdots + U _ { m }$ 是直和，正如所愿。

## 3.78 和是直和当且仅当维数相加

假设 V 是有限维的，且 $U _ { 1 } , \dots , U _ { m }$ 是 V 的子空间。那么 $U _ { 1 } + \cdots + U _ { m }$ 是直和当且仅当

$$
\dim (U _ {1} + \dots + U _ {m}) = \dim U _ {1} + \dots + \dim U _ {m}.
$$

证明 3.77 中的映射 是满射的。因此，由线性映射基本定理（3.22）， 是单射的当且仅当

$$
\dim (U _ {1} + \dots + U _ {m}) = \dim (U _ {1} \times \dots \times U _ {m}).
$$

结合 3.77 和 3.76 现在表明，$U _ { 1 } + \cdots + U _ { m }$ 是直和当且仅当

$$
\dim (U _ {1} + \dots + U _ {m}) = \dim U _ {1} + \dots + \dim U _ {m},
$$

正如所愿。

在特殊情形 $m = 2$ 下，将 1.45 与 2.43 结合起来，可以得到另一个证明：$U _ { 1 } + U _ { 2 }$ 是直和当且仅当 dim $( U _ { 1 } + U _ { 2 } ) = \dim U _ { 1 } + \dim U _ { 2 }$。

## 向量空间的商

我们通过定义向量与子空间的和来开始讨论商空间。

## 3.79 定义 $\nu + U$

设 $\nu \in V$，且 U 是 V 的子空间。则 v C U 是 V 的子集，定义为

$$
v + U = \{v + u: u \in U \}.
$$

## 3.80 例 设

$$
U = \{(x, 2 x) \in \mathbf {R} ^ {2}: x \in \mathbf {R} \}.
$$

则 U 是 ${ \bf R } ^ { 2 }$ 中过原点、斜率为 2 的直线。因此

$$
(1 7, 2 0) + U
$$

是 ${ \bf R } ^ { 2 }$ 中包含点 .17; 20/ 且斜率为 2 的直线。

![](/images/09ca1bcf154396de532719bf3f87318ec53b4b2444089f303845c788ec204d99.jpg)

## 3.81 定义 仿射子集、平行

V 的仿射子集是 V 中形如 v C U 的子集，其中 $\nu \in V$，U 是 V 的子空间。

- 对于 $\nu \in V$ 和 V 的子空间 U，称仿射子集 v C U 平行于 U。

## 3.82 例 平行的仿射子集

- 在上面的例 3.80 中，${ \bf R } ^ { 2 }$ 中所有斜率为 2 的直线都平行于 U。

若 $U = \{ ( x , y , 0 ) \in \mathbf { R } ^ { 3 } : x , y \in \mathbf { R } \}$，则 $\mathbf { R } ^ { 3 }$ 中平行于 U 的仿射子集就是 ${ \mathbf { R } } ^ { 3 }$ 中按通常意义平行于 xy 平面 U 的平面。

重要：按照 3.81 中给出的平行定义，$\mathbf { R } ^ { 3 }$ 中没有直线被视为平行于平面 $U .$ 的仿射子集。

## 3.83 定义 商空间、$V / U$

设 U 是 V 的子空间。那么商空间 $V / U$ 是与 U 平行的 V 的所有仿射子集构成的集合。换言之，

$$
V / U = \{v + U: v \in V \}.
$$

## 3.84 例 商空间

若 $U = \{ ( x , 2 x ) \in \mathbf { R } ^ { 2 } : x \in \mathbf { R } \}$，则 ${ \bf R } ^ { 2 } / U$ 是 ${ \bf R } ^ { 2 }$ 中所有斜率为 2 的直线构成的集合。

- 若 U 是 $\mathbf { R } ^ { 3 }$ 中包含原点的一条直线，则 ${ \bf R } ^ { 3 } / U$ 是 $\mathbf { R } ^ { 3 }$ 中所有与 U 平行的直线构成的集合。

- 若 U 是 ${ \mathbf { R } } ^ { 3 }$ 中包含原点的一个平面，则 ${ \bf R } ^ { 3 } / U$ 是 ${ \mathbf { R } } ^ { 3 }$ 中所有与 U 平行的平面构成的集合。

我们的下一个目标是把 $V / U$ 构造成一个向量空间。为此，我们需要下面的结果。

## 3.85 与 U 平行的两个仿射子集要么相等，要么不相交

设 U 是 V 的子空间，且 v; $w \in V .$ 则下列条件等价：

(a) $\nu - w \in U$；

(b) $\nu + U = w + U ;$

(c) $( \nu + U ) \cap ( w + U ) \neq \emptyset .$

证明 首先假设 (a) 成立，于是 $\nu - w \in U .$。若 $u \in U ,$，则

$$
v + u = w + ((v - w) + u) \in w + U.
$$

因此 $\nu + U \subset w + U .$。类似地，$w + U \subset \nu + U .$。于是 $\nu + U = w + U ,$，这就完成了 (a) 蕴含 (b) 的证明。

显然 (b) 蕴含 (c)。

现在假设 (c) 成立，于是 $( \nu + U ) \cap ( w + U ) \not = \emptyset$。因此存在 $u _ { 1 } , u _ { 2 } \in U$ 使得

$$
v + u _ {1} = w + u _ {2}.
$$

于是 $\nu - w = u _ { 2 } - u _ { 1 }$。因此 $\nu - w \in U ,$，这表明 (c) 蕴含 (a)，从而完成了证明。■

现在我们可以定义 $V / U .$ 上的加法和标量乘法。

## 3.86 定义 $V / U$ 上的加法和标量乘法

假设 U 是 V 的子空间。那么在 $V / U$ 上定义加法和标量乘法如下：

$$
\begin{array}{c} (v + U) + (w + U) = (v + w) + U \\ \lambda (v + U) = (\lambda v) + U \end{array}
$$

其中 $\nu , w \in V$ 且 $\lambda \in \mathbf { F }$ 。

作为下一个结果证明的一部分，我们将说明上述定义是有意义的。

## 3.87 商空间是向量空间

假设 U 是 V 的子空间。那么 $V / U ,$ 连同上面定义的加法和标量乘法运算，是一个向量空间。

证明 上面在 $V / U$ 上定义加法和标量乘法时潜在的问题是，与 U 平行的仿射子集的表示并不唯一。具体地说，假设 v；$w \in V .$ 还假设 $\hat { \nu } , \hat { w } \in V$ 满足 $\nu + U = \hat { \nu } + U$ 和 $w + U = \hat { w } + U .$ 为了说明上面给出的 $V / U$ 上的加法定义是有意义的，我们必须证明 $\begin{array} { r } { ( \nu + w ) + U = ( \hat { \nu } + \hat { w } ) + U . } \end{array}$

由 3.85，我们有

$$
v - \hat {v} \in U \quad \text { and } \quad w - \hat {w} \in U.
$$

因为 U 是 V 的子空间，从而对加法封闭，这意味着 $( \nu - \hat { \nu } ) + ( w - \hat { w } ) \in U$ 。因此 $( \nu + w ) - ( \hat { \nu } + \hat { w } ) \in U .$ 。再次使用 3.85，我们看到

$$
(v + w) + U = (\hat {v} + \hat {w}) + U,
$$

正如所愿。因此 $V / U$ 上的加法定义是有意义的。

类似地，假设 $\lambda \in \mathbf { F }$。因为 U 是 V 的子空间，因而对标量乘法封闭，我们有 $\lambda ( \nu - { \hat { \nu } } ) \in U .$。于是 $\lambda \nu - \lambda { \hat { \nu } } \in U .$。因此 3.85 蕴含 $( \lambda \nu ) + U = ( \lambda \widehat { \nu } ) + U$。所以 $V / U$ 上标量乘法的定义是有意义的。

既然加法和标量乘法已经在 $V / U ,$ 上定义，验证这些运算使 $V / U$ 成为向量空间是直接的，留给读者完成。注意 $V / U { \mathrm { ~ i s ~ } } 0 + U$ 的加法单位元（等于 U），以及 $\nu + U \mathrm { \ i s \ ( - } \nu \big ) + U .$ 的加法逆元 厂

下一个概念将为我们提供一种计算 $V / U$ 的维数的简便方法。

## 3.88 定义 商映射，

假设 U 是 V 的子空间。商映射 是由

$$
\pi (v) = v + U
$$

对 $\nu \in V .$ 定义的线性映射 $\pi \colon V \to V / U$。

读者应验证 确实是线性映射。尽管 既依赖于 $U$ 也依赖于 V，但这些空间未出现在记号中，因为它们应从上下文中清楚看出。

## 3.89 商空间的维数

假设 V 是有限维的，U 是 V 的子空间。则

$$
\dim V / U = \dim V - \dim U.
$$

证明 设 是从 V 到 $V / U .$ 的商映射。由 3.85，我们看到 null $\pi = U .$。显然 range $\pi = V / U$。因此线性映射基本定理（3.22）告诉我们

$$
\dim V = \dim U + \dim V / U,
$$

这就给出了所需结果。

V 上的每个线性映射 $T$ 都诱导 $V / ( \mathrm { n u l l } T )$ 上的线性映射 $\tilde { T }$，我们现在来定义它。

## 3.90 定义 $\tilde { T }$

假设 $T \in { \mathcal { L } } ( V , W )$。定义 $\tilde { T } \colon V / ( \mathrm { n u l l } T ) \to W$ 为

$$
\tilde {T} (v + \mathrm{null} T) = T v.
$$

为说明 $\tilde { T }$ 的定义是合理的，假设 u；$\nu \in V$ 满足 $u +$ null $T = \nu +$ null T。由 3.85，我们有 $u - \nu \in$ null T。因此 $T ( u - \nu ) = 0$。于是 $T u = T \nu$。所以 $\tilde { T }$ 的定义确实是合理的。

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
3.91 $\tilde{T}$ 的零空间与值域
假设 $T \in \mathcal{L}(V, W)$。则
(a) $\tilde{T}$ 是从 $V / (\text{null } T)$ 到 $W$ 的线性映射；
(b) $\tilde{T}$ 是单射的；
(c) 值域 $\tilde{T} = \text{range } T$；
(d) $V / (\text{null } T)$ 与值域 $T$ 同构。
</div>

证明

(a) $\tilde { T }$ 是线性的这一常规验证留给读者。

(b) 假设 $\nu \in V$ 且 $\tilde { T } ( \nu + \mathrm { n u l l } T ) = 0$。则 $T \nu = 0 .$。因此 $\nu \in$ null T。于是 3.85 蕴含 v C null $T = 0 +$ null T。这意味着 null $\tilde { T } = 0 $，从而 $\tilde { T }$ 是单射的，正如所愿。

(c) $\tilde { T }$ 的定义表明值域 ${ \tilde { T } } = \mathrm { r a n g e } T .$

(d) (b) 和 (c) 蕴含：若把 $\tilde { T }$ 视为映射到值域 T，则 $\tilde { T }$ 是从 V=.null T/ 到值域 $T .$ 的同构 ■

## 习题 3.E

1 假设 T 是从 V 到 W 的函数。T 的图像是 $V \times W$ 的子集，定义为

T 的图像 $T = \{ ( \nu , T \nu ) \in V \times W : \nu \in V \} .$

证明 T 是线性映射当且仅当 T 的图像是 $V \times W .$ 的子空间

[形式上，从 V 到 W 的函数 T 是 $V \times W$ 的一个子集，使得对每个 $\nu \in V ,$，存在恰好一个元素 $( \nu , w ) \in T $。换言之，形式上函数就是上面所称的图像。我们通常不以这种形式化的方式思考函数。然而，如果我们确实采取形式化的观点，那么上面的习题可以重新表述如下：证明从 V 到 W 的函数 T 是线性映射当且仅当 T 是 $V \times W . ]$ 的子空间。

2 设 $V _ { 1 } , \ldots , V _ { m }$ 是向量空间，使得 $V _ { 1 } \times \cdots \times V _ { m }$ 是有限维的。证明对每个 $j = 1 , \dots , m$，$V _ { j }$ 是有限维的。

3 给出一个向量空间 V 及其子空间 $U _ { 1 } , U _ { 2 }$ 的例子，使得 $U _ { 1 } \times U _ { 2 }$ 与 $U _ { 1 } + U _ { 2 }$ 同构，但 $U _ { 1 } + U _ { 2 }$ 不是直和。提示：向量空间 V 必须是无限维的。

4 设 $V _ { 1 } , \ldots , V _ { m }$ 是向量空间。证明 $\mathcal { L } ( V _ { 1 } \times \cdots \times V _ { m } , W )$ 与 $\mathcal { L } ( V _ { 1 } , W ) \times \cdots \times \mathcal { L } ( V _ { m } , W )$ 是同构的向量空间。

5 设 $W _ { 1 } , \ldots , W _ { m }$ 是向量空间。证明 $\mathcal { L } ( V , W _ { 1 } \times \cdots \times W _ { m } )$ 与 $\mathcal { L } ( V , W _ { 1 } ) \times \cdots \times \mathcal { L } ( V , W _ { m } )$ 是同构的向量空间。

6 对正整数 n，定义 $V ^ { n }$ 为

$$
V ^ {n} = \underbrace {V \times \cdots \times V} _ {n \text { times }}.
$$

证明 $V ^ { n }$ 与 ${ \mathcal { L } } ( \mathbf { F } ^ { n } , V )$ 是同构的向量空间。

7 设 v、x 是 V 中的向量，且 $U , W$ 是 V 的子空间，使得 $\nu + U = x + W .$。证明 $U = W .$。

8 证明：V 的非空子集 A 是 V 的仿射子集，当且仅当对所有 $\nu , w \in A$ 和所有 $\lambda \in \mathbf { F }$，都有 $\lambda \nu + ( 1 - \lambda ) w \in A$。

9 设 $A _ { 1 }$ 和 $A _ { 2 }$ 是 V 的仿射子集。证明交集 $A _ { 1 } \cap A _ { 2 }$ 要么是 V 的仿射子集，要么是空集。

10 证明：V 的任意一族仿射子集的交集要么是 V 的仿射子集，要么是空集。

11 设 $\nu _ { 1 } , \dots , \nu _ { m } \in V .$。令

$$
A = \{\lambda_ {1} v _ {1} + \dots + \lambda_ {m} v _ {m}: \lambda_ {1}, \dots , \lambda_ {m} \in \mathbf {F} \text {   and   } \lambda_ {1} + \dots + \lambda_ {m} = 1 \}.
$$

(a) 证明 A 是 V 的仿射子集。

(b) 证明 V 的每个包含 $\nu _ { 1 } , \ldots , \nu _ { m }$ 的仿射子集也包含 A。

(c) 证明对某个 $\nu \in V$ 和 V 的某个满足 dim $U \leq m - 1$ 的子空间 U，有 $A = \nu + U$。

12 设 U 是 V 的子空间，使得 $V / U$ 是有限维的。证明 V 同构于 $U \times ( V / U )$。

设 U 是 V 的子空间，$\nu _ { 1 } + U , \ldots , \nu _ { m } + U$ 是 $V / U$ 的基，$u _ { 1 } , \ldots , u _ { n }$ 是 U 的基。证明 $\nu _ { 1 } , \ldots , \nu _ { m } , u _ { 1 } , \ldots , u _ { n }$ 是 V 的基。

14 设 $U = \{ ( x _ { 1 } , x _ { 2 } , \ldots ) \in \mathbf { F } ^ { \infty } : x _ { j } \neq 0$ 仅对有限多个 j 成立。

(a) 证明 U 是 $\mathbf { F } ^ { \infty }$ 的子空间。

(b) 证明 $\mathbf { F } ^ { \infty } / U$ 是无限维的。

15 设 $\varphi \in \mathcal { L } ( V , \mathbf { F } )$ 且 $\varphi \neq 0$。证明 dim $V / ( \mathrm { n u l l } \varphi ) = 1$

16 设 U 是 V 的子空间，使得 dim $V / U = 1$。证明存在 $\varphi \in \mathcal { L } ( V , \mathbf { F } )$，使得 null $\varphi = U .$

17 设 U 是 V 的子空间，使得 $V / U$ 是有限维的。证明存在 V 的子空间 W，使得 dim $W = \dim V / U$ 且 $V = U \oplus W .$

18 设 $T \in { \mathcal { L } } ( V , W )$ 且 U 是 V 的子空间。令 表示从 V 到 $V / U .$ 的商映射。证明存在 $S \in { \mathcal { L } } ( V / U , W )$，使得 $T = S \circ \pi$ 当且仅当 $U \subset { \mathrm { n u l l } } T .$

19 找出一个与 3.78 类似、适用于有限集的正确命题，其中并集类似于子空间的和，不交并类似于直和。

20 设 U 是 V 的子空间。定义 W $\mathcal { L } ( V / U , W ) \to \mathcal { L } ( V , W )$ 为

$$
\Gamma (S) = S \circ \pi .
$$

(a) 证明 是线性映射。

(b) 证明 是单射的。

(c) 证明对每个 $u \in U \}$，range $\Gamma = \{ T \in \mathcal { L } ( V , W ) : T u = 0$

## 3.F 对偶

## 对偶空间与对偶映射

到标量域 F 的线性映射在线性代数中扮演着特殊的角色，因此它们有一个特殊的名称：

## 3.92 定义 线性泛函

V 上的线性泛函是从 V 到 F 的线性映射。换言之，线性泛函是 $\mathcal { L } ( V , \mathbf { F } )$ 中的元素。

## 3.93 例 线性泛函

- 定义 $\varphi : \mathbf { R } ^ { 3 }  \mathbf { R }$ 为 $\varphi ( x , y , z ) = 4 x - 5 y + 2 z$。则 $\varphi$ 是 ${ \mathbf { R } } ^ { 3 }$ 上的线性泛函。

- 固定 $( c _ { 1 } , \ldots , c _ { n } ) \in \mathbf { F } ^ { n }$。定义 $\varphi : \mathbf { F } ^ { n }  \mathbf { F }$ 为

$$
\varphi (x _ {1}, \dots , x _ {n}) = c _ {1} x _ {1} + \dots + c _ {n} x _ {n}.
$$

则 $\varphi$ 是 $\mathbf { F } ^ { n }$ 上的线性泛函。

- 定义 $\varphi : { \mathcal { P } } ( \mathbf { R } ) \to \mathbf { R }$ 为 $\varphi ( p ) = 3 p ^ { \prime \prime } ( 5 ) + 7 p ( 4 )$。则 $\varphi$ 是 .R/. 上的线性泛函。

定义 $\varphi \colon { \mathcal { P } } ( \mathbf { R } )  \mathbf { R }$ 为 $\begin{array} { r } { \varphi ( p ) = \int _ { 0 } ^ { 1 } p ( x ) d x } \end{array}$。则 $\varphi$ 是 $\mathcal { P } ( \mathbf { R } )$ 上的线性泛函。

向量空间 $\mathcal { L } ( V , \mathbf { F } )$ 也有一个特殊的名称和特殊的记号：

## 3.94 定义 对偶空间，$V ^ { \prime }$

V 的对偶空间，记作 V<sup>0</sup>，是 V 上所有线性泛函构成的向量空间。换言之，$V ^ { \prime } = \mathcal { L } ( V , \mathbf { F } )$

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
3.95  $\dim V' = \dim V$
</div>

假设 V 是有限维的。则 $V ^ { \prime }$ 也是有限维的，且 dim $V ^ { \prime } = \dim V .$

证明 该结果由 3.61 推出。

在下面的定义中，3.5 蕴含每个 $\varphi _ { j }$ 都是良定义的。

## 3.96 定义 对偶基

若 $\nu _ { 1 } , \ldots , \nu _ { n }$ 是 $V ,$ 的基，则 $\nu _ { 1 } , \ldots , \nu _ { n }$ 的对偶基是 $V ^ { \prime } ,$ 中元素构成的列表 $\varphi _ { 1 } , \ldots , \varphi _ { n }$，其中每个 $\varphi _ { j }$ 是 V 上的线性泛函，满足

$$
\varphi_ {j} (v _ {k}) = \left\{ \begin{array}{l l} 1 & \text {if} k = j, \\ 0 & \text {if} k \neq j. \end{array} \right.
$$

3.97 例 $\mathbf { F } ^ { n } ?$ 的标准基 $e _ { 1 } , \ldots , e _ { n }$ 的对偶基是什么？

解 对 $1 \leq j \leq n$，定义 $\varphi _ { j }$ 为 $\mathbf { F } ^ { n }$ 上的线性泛函，它选取 $\mathbf { F } ^ { n }$ 中向量的第 $j ^ { \mathrm { t h } }$ 个坐标。换言之，

$$
\varphi_ {j} (x _ {1}, \ldots , x _ {n}) = x _ {j}
$$

对 $( x _ { 1 } , \ldots , x _ { n } ) \in \mathbf { F } ^ { n }$。显然

$$
\varphi_ {j} (e _ {k}) = \left\{ \begin{array}{l l} 1 & \text { if } k = j, \\ 0 & \text { if } k \neq j. \end{array} \right.
$$

因此 $\varphi _ { 1 } , \ldots , \varphi _ { n }$ 是 $\mathbf { F } ^ { n }$ 的标准基 $e _ { 1 } , \ldots , e _ { n }$ 的对偶基。

下一个结果表明对偶基确实是一个基。因此「对偶基」这一术语是合理的。

## 3.98 对偶基是对偶空间的一个基

假设 V 是有限维的。那么 V 的一个基的对偶基是 $V ^ { \prime } .$ 的一个基。

证明 假设 $\nu _ { 1 } , \ldots , \nu _ { n }$ 是 V 的一个基。令 $\varphi _ { 1 } , \ldots , \varphi _ { n }$ 表示对偶基。

为证明 $\varphi _ { 1 } , \ldots , \varphi _ { n }$ 是 $V ^ { \prime } ,$ 中元素的一个线性无关列表，假设 $a _ { 1 } , \ldots , a _ { n } \in F$ 满足

$$
a _ {1} \varphi_ {1} + \dots + a _ {n} \varphi_ {n} = 0.
$$

现在 $( a _ { 1 } \varphi _ { 1 } + \cdots + a _ { n } \varphi _ { n } ) ( \nu _ { j } ) = a _ { j }$ 对于 $j ~ = ~ 1 , \dots , n$ 。因此，上面的等式表明 $a _ { 1 } = \cdots = a _ { n } = 0$ 。所以 $\varphi _ { 1 } , \ldots , \varphi _ { n }$ 是线性无关的。

现在 2.39 和 3.95 蕴含 $\varphi _ { 1 } , \ldots , \varphi _ { n }$ 是 $V ^ { \prime } .$ 的一个基。

在下面的定义中，注意如果 $T$ 是从 $V$ 到 $W$ 的线性映射，那么 $T ^ { \prime }$ 是从 $W ^ { \prime }$ 到 $V ^ { \prime }$ 的线性映射。

## 3.99 定义 对偶映射，$T ^ { \prime }$

如果 $T \in { \mathcal { L } } ( V , W )$ ，那么 $T$ 的对偶映射是由 $T ^ { \prime } ( \varphi ) = \varphi \circ T$ 定义的线性映射 $T ^ { \prime } \in \mathcal { L } ( W ^ { \prime } , V ^ { \prime } )$ ，其中 $\varphi \in W ^ { \prime } .$ 。

如果 $T \in { \mathcal { L } } ( V , W )$ 且 $\varphi \in \ W ^ { \prime } ,$ ，那么上面定义的 $T ^ { \prime } ( \varphi )$ 是线性映射 $\varphi$ 和 $T .$ 的复合。因此 $T ^ { \prime } ( \varphi )$ 确实是从 $V$ 到 $\mathbf { F } ;$ 的线性映射；换言之，$T ^ { \prime } ( \varphi ) \in V ^ { \prime } .$ 。

验证 $T ^ { \prime }$ 是从 $W ^ { \prime }$ 到 $V ^ { \prime }$ 的线性映射是容易的：

- 如果 $\varphi , \psi \in W ^ { \prime } ,$ ，那么

$$
T ^ {\prime} (\varphi + \psi) = (\varphi + \psi) \circ T = \varphi \circ T + \psi \circ T = T ^ {\prime} (\varphi) + T ^ {\prime} (\psi).
$$

- 如果 $\lambda \in \mathbf { F }$ 且 $\varphi \in W ^ { \prime } ;$ ，那么

$$
T ^ {\prime} (\lambda \varphi) = (\lambda \varphi) \circ T = \lambda (\varphi \circ T) = \lambda T ^ {\prime} (\varphi).
$$

在下一个例子中，撇号记号用于两个互不相关的含义：$D ^ { \prime }$ 表示线性映射 $D$ 的对偶，而 $p ^ { \prime }$ 表示多项式 $p$ 的导数。

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
3.100 例 定义 $D: \mathcal{P}(\mathbf{R}) \to \mathcal{P}(\mathbf{R})$ 为 $Dp = p'$。
</div>

假设 $\varphi$ 是 ${ \mathcal { P } } ( \mathbf { R } )$ 上由 $\varphi ( p ) = p ( 3 )$ 定义的线性泛函。那么 $D ^ { \prime } ( \varphi )$ 是 $\mathcal { P } ( \mathbf { R } )$ 上由下式给出的线性泛函

$$
\big (D ^ {\prime} (\varphi) \big) (p) = (\varphi \circ D) (p) = \varphi (D p) = \varphi (p ^ {\prime}) = p ^ {\prime} (3).
$$

换言之，$D ^ { \prime } ( \varphi )$ 是 ${ \mathcal { P } } ( \mathbf { R } )$ 上将 $p$ 映为 $p ^ { \prime } ( 3 )$ 的线性泛函

- 假设 $\varphi$ 是 $\mathcal { P } ( \mathbf { R } )$ 上由 $\begin{array} { r } { \varphi ( \boldsymbol { p } ) = \int _ { 0 } ^ { 1 } \boldsymbol { p } } \end{array}$ 定义的线性泛函。那么 $D ^ { \prime } ( \varphi )$ 是 $\mathcal { P } ( \mathbf { R } )$ 上由下式给出的线性泛函

$$
\big (D ^ {\prime} (\varphi) \big) (p) = (\varphi \circ D) (p) = \varphi (D p) = \varphi (p ^ {\prime}) = \int_ {0} ^ {1} p ^ {\prime} = p (1) - p (0).
$$

换言之，$D ^ { \prime } ( \varphi )$ 是 ${ \mathcal { P } } ( \mathbf { R } )$ 上将 $p$ 映为 $p ( 1 ) - p ( 0 )$ 的线性泛函

下面结果中的前两个要点表明，将 $T$ 映为 $T ^ { \prime }$ 的函数是从 ${ \mathcal { L } } ( V , W )$ 到 $\mathcal { L } ( W ^ { \prime } , V ^ { \prime } )$ 的线性映射

在下面的第三个要点中，注意从左边的 $S T$ 到右边的 $T ^ { \prime } S ^ { \prime }$ 的顺序颠倒（这里我们假设 U 是 F 上的向量空间）。

3.101 对偶映射的代数性质

- 对所有 S，$( S + T ) ^ { \prime } = S ^ { \prime } + T ^ { \prime }$；$T \in { \mathcal { L } } ( V , W )$

- 对所有 $\lambda \in \mathbf { F }$ 和所有 $T \in { \mathcal { L } } ( V , W )$，$( \lambda T ) ^ { \prime } = \lambda T ^ { \prime }$

- 对所有 $T \in { \mathcal { L } } ( U , V )$ 和所有 $S \in { \mathcal { L } } ( V , W )$，$( S T ) ^ { \prime } = T ^ { \prime } S ^ { \prime }$

证明 上面前两个要点的证明留给读者。

为证明第三个要点，假设 $\varphi \in W ^ { \prime } .$。那么

$$
(S T) ^ {\prime} (\varphi) = \varphi \circ (S T) = (\varphi \circ S) \circ T = T ^ {\prime} (\varphi \circ S) = T ^ {\prime} \bigl (S ^ {\prime} (\varphi) \bigr) = (T ^ {\prime} S ^ {\prime}) (\varphi),
$$

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
有些书使用记号 $V^{*}$ 和 $T^{*}$ 表示对偶，而不是 $V'$ 和 $T'$。然而，这里我们保留记号 $T^{*}$ 表示伴随，它将在第 7 章研究内积空间上的线性映射时引入。
</div>

其中上面第一、第三和第四个等号成立是因为对偶映射的定义，第二个等号成立是因为函数的复合满足结合律，最后一个等号由复合的定义得出。

上面第一项与最后一项对所有 $\varphi \in W ^ { \prime }$ 相等，这意味着 $( S T ) ^ { \prime } = T ^ { \prime } S ^ { \prime } .$ ■

## 线性映射的对偶的零空间与值域

本小节的目标是用 range T 和 null T 来描述 null $T ^ { \prime }$ 和 range $T ^ { \prime }$。为此，我们需要下面的定义。

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
3.102 定义 零化子，$U^{0}$
</div>

对于 $U \subset V ,$，$U ,$ 的零化子记作 $U ^ { 0 }$，定义为

$$
U ^ {0} = \{\varphi \in V ^ {\prime}: \varphi (u) = 0 \text {   for   all   } u \in U \}.
$$

3.103 例 设 U 是 ${ \mathcal { P } } ( \mathbf { R } )$ 中由 $x ^ { 2 }$ 的所有多项式倍组成的子空间。若 $\varphi$ 是 ${ \mathcal { P } } ( \mathbf { R } )$ 上由 $\varphi ( p ) = p ^ { \prime } ( 0 )$ 定义的线性泛函，则 $\varphi \in U ^ { 0 }$

对于 $U \subset V ,$，零化子 $U ^ { 0 }$ 是对偶空间 $V ^ { \prime } .$ 的子集。因此 $U ^ { 0 }$ 依赖于包含 $U ,$ 的向量空间，所以像 $U _ { V } ^ { 0 }$ 这样的记号会更精确。然而，包含它的向量空间总能从上下文中明确看出，因此我们将使用更简单的记号 $U ^ { 0 }$

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
3.104 例 设 $e_1, e_2, e_3, e_4, e_5$ 表示 $\mathbf{R}^5$ 的标准基，并设 $\varphi_1, \varphi_2, \varphi_3, \varphi_4, \varphi_5$ 表示 $(\mathbf{R}^5)'$ 的对偶基。假设

$U = \text{span}(e_1, e_2) = \{(x_1, x_2, 0, 0, 0) \in \mathbf{R}^5 : x_1, x_2 \in \mathbf{R}\}$。

证明 $U^0 = \text{span}(\varphi_3, \varphi_4, \varphi_5)$。

解 回忆（见 3.97），$\varphi_j$ 是 $\mathbf{R}^5$ 上选取第 $j^{\text{th}}$ 个坐标的线性泛函：$\varphi_j(x_1, x_2, x_3, x_4, x_5) = x_j$。

首先假设 $\varphi \in \text{span}(\varphi_3, \varphi_4, \varphi_5)$。那么存在 $c_3, c_4, c_5 \in \mathbf{R}$ 使得 $\varphi = c_3\varphi_3 + c_4\varphi_4 + c_5\varphi_5$。如果 $(x_1, x_2, 0, 0, 0) \in U$，那么

$\varphi(x_1, x_2, 0, 0, 0) = (c_3\varphi_3 + c_4\varphi_4 + c_5\varphi_5)(x_1, x_2, 0, 0, 0) = 0$。

因此 $\varphi \in U^0$。换言之，我们已经证明了 $\text{span}(\varphi_3, \varphi_4, \varphi_5) \subset U^0$。

为了证明另一方向的包含关系，假设 $\varphi \in U^0$。由于对偶基是 $(\mathbf{R}^5)'$ 的一组基，存在 $c_1, c_2, c_3, c_4, c_5 \in \mathbf{R}$ 使得 $\varphi = c_1\varphi_1 + c_2\varphi_2 + c_3\varphi_3 + c_4\varphi_4 + c_5\varphi_5$。因为 $e_1 \in U$ 且 $\varphi \in U^0$，我们有

$0 = \varphi(e_1) = (c_1\varphi_1 + c_2\varphi_2 + c_3\varphi_3 + c_4\varphi_4 + c_5\varphi_5)(e_1) = c_1$。

类似地，$e_2 \in U$，因此 $c_2 = 0$。于是 $\varphi = c_3\varphi_3 + c_4\varphi_4 + c_5\varphi_5$。因此 $\varphi \in \text{span}(\varphi_3, \varphi_4, \varphi_5)$，这表明 $U^0 \subset \text{span}(\varphi_3, \varphi_4, \varphi_5)$。
</div>

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
3.105 零化子是一个子空间
设 $U \subset V$。则 $U^{0}$ 是 $V'$ 的子空间。
证明 显然 $0 \in U^{0}$（这里 0 是 V 上的零线性泛函），因为零线性泛函作用在 U 中的每个向量上都得 0。
设 $\varphi, \psi \in U^{0}$。于是对每个 $u \in U$，有 $\varphi, \psi \in V'$ 且 $\varphi(u) = \psi(u) = 0$。若 $u \in U$，则 $(\varphi + \psi)(u) = \varphi(u) + \psi(u) = 0 + 0 = 0$。因此 $\varphi + \psi \in U^{0}$。
类似地，$U^{0}$ 对标量乘法封闭。于是由 1.34 可知 $U^{0}$ 是 $V'$ 的子空间。
</div>

下一个结果表明 dim $U ^ { 0 }$ 等于 dim V 与 dim U 之差。例如，这表明若 U 是 $\mathbf { R } ^ { 5 }$ 的 2 维子空间，则 $U ^ { 0 }$ 是 $( \mathbf { R } ^ { 5 } ) ^ { \prime }$ <sup>0</sup> 的 3 维子空间，如例 3.104 所示。

下一个结果可以仿照例 3.104 的模式来证明：选取 $U ,$ 的一个基 $u _ { 1 } , \ldots , u _ { m }$，将其扩充为 $V ,$ 的一个基 $u _ { 1 } , \ldots , u _ { m } , \ldots , u _ { n }$，令 $\varphi _ { 1 } , \ldots , \varphi _ { m } , \ldots , \varphi _ { n }$ 为 $V ^ { \prime } ,$ 的对偶基，然后证明 $\varphi _ { m + 1 } , \ldots , \varphi _ { n }$ 是 $U ^ { 0 }$ 的一个基，由此即得所需结果。

你应当构造出上面段落所概述的证明，尽管这里给出的是一个更简洁的证明。

## 3.106 零化子的维数

设 $V$ 是有限维的，且 U 是 V 的子空间。则

$$
\dim U + \dim U ^ {0} = \dim V.
$$

证明 设 $i \in \mathcal { L } ( U , V )$ 为由 $i ( u ) = u$（对 $u \in U .$）定义的包含映射。于是 $i ^ { \prime }$ 是从 $V ^ { \prime }$ 到 $U ^ { \prime } .$ 的线性映射。将线性映射基本定理（3.22）应用于 $i ^ { \prime }$ 可得

$$
\dim \text { range } i ^ {\prime} + \dim \text { null } i ^ {\prime} = \dim V ^ {\prime}.
$$

然而，null $i ^ { \prime } = U ^ { 0 }$（从定义即可看出），且 dim $V ^ { \prime } = \dim V ( { \bf b y } 3 . 9 5 ) $，因此我们可以将上述等式改写为

$$
\dim \text { range } i ^ {\prime} + \dim U ^ {0} = \dim V.
$$

若 $\varphi \in U ^ { \prime } ,$，则 $\varphi$ 可以延拓为 $V$ 上的线性泛函（例如，见 3.A 节习题 11）。$i ^ { \prime }$ 的定义表明 $i ^ { \prime } ( \psi ) = \varphi$。因此 $\varphi \in \mathrm { r a n g e } i \prime ,$，这意味着 range $i ^ { \prime } = U ^ { \prime } .$。于是 dim range $i ^ { \prime } = \dim U ^ { \prime } = \dim U .$，上述已展示的等式即成为所需结果。

下面结果中 (a) 部分的证明不使用 V 和 W 是有限维的这一假设。

3.107 $T ^ { \prime }$ 的零空间

设 V 和 W 是有限维的，且 $T \in { \mathcal { L } } ( V , W )$。则

(a) null $T ^ { \prime } = ( \mathrm { r a n g e } T ) ^ { 0 }$；

(b) dim null $T ^ { \prime } = \dim \mathrm { n u l l } T + \dim W - \dim V .$

证明

(a) 首先设 $\varphi \in \mathrm { { n u l l } } T ^ { \prime } .$。于是 $0 = T ^ { \prime } ( \varphi ) = \varphi \circ T .$。因此

$$
0 = (\varphi \circ T) (v) = \varphi (T v) \quad \text {   for   every   } v \in V.
$$

因此 $\varphi \in ( \mathrm { r a n g e } T ) ^ { 0 }$ 。这意味着 null $T ^ { \prime } \subset ( \mathrm { r a n g e } T ) ^ { 0 }$

为了证明反方向的包含关系，现在假设 $\varphi \in ( { \mathrm { r a n g e } } T ) ^ { 0 }$ 。于是对每个向量 $\nu \in V .$ 都有 $\varphi ( T \nu ) = 0$ 。因此 $0 = \varphi \circ T = T ^ { \prime } ( \varphi )$ 。换言之，$\varphi \in \mathrm { { n u l l } } T ^ { \prime } ;$ ，这表明 .range $T ) ^ { 0 } \subset$ null $T ^ { \prime } ,$ ，从而完成了 (a) 的证明。

(b) 我们有

$$
\begin{array}{r l} \dim \text { null } T ^ {\prime} & = \dim (\text { range } T) ^ {0} \\ & = \dim W - \dim \text { range } T \\ & = \dim W - (\dim V - \dim \text { null } T) \\ & = \dim \text { null } T + \dim W - \dim V, \end{array}
$$

其中第一个等式来自 (a)，第二个等式来自 3.106，第三个等式来自线性映射基本定理 (3.22)。

下一个结果可能很有用，因为有时验证 $T ^ { \prime }$ 是单射的比直接证明 $T$ 是满射的更容易。

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
3.108 T 是满射的等价于 $T'$ 是单射的
</div>

假设 V 和 W 是有限维的且 $T \in { \mathcal { L } } ( V , W )$ 。那么 $T$ 是满射的当且仅当 $T ^ { \prime }$ 是单射的。

证明 映射 $T \in { \mathcal { L } } ( V , W )$ 是满射的当且仅当 range $T \ = \ W ,$ ，而这当且仅当 .range $T ) { } ^ { \bar { 0 } } = \{ 0 \}$ ，而这当且仅当 null $T ^ { \prime } = \{ 0 \} [ \mathrm { b y } 3 . 1 0 7 ( \mathrm { a } ) ]$ ，而这当且仅当 $T ^ { \prime }$ 是单射的。

3.109 $T ^ { \prime }$ 的值域

设 $V$ 和 $W$ 是有限维的，且 $T \in { \mathcal { L } } ( V , W )$。则

(a) dim range T<sup>0</sup> = dim range $T$

(b) range $T ^ { \prime } = ( \mathrm { n u l l } T ) ^ { 0 }$

证明

(a) 我们有

$$
\begin{array}{r l} \dim \text {range} T ^ {\prime} & = \dim W ^ {\prime} - \dim \text {null} T ^ {\prime} \\ & = \dim W - \dim (\text {range} T) ^ {0} \\ & = \dim \text {range} T, \end{array}
$$

其中第一个等式来自线性映射基本定理（3.22），第二个等式来自 3.95 和 3.107(a)，第三个等式来自 3.106。

(b) 首先设 $\varphi \in$ range $T ^ { \prime } .$。于是存在 $\psi ~ \in ~ W ^ { \prime }$ 使得 $\varphi = T ^ { \prime } ( \psi )$。若 $\nu \in$ null T，则

$$
\varphi (v) = \bigl (T ^ {\prime} (\psi) \bigr) v = (\psi \circ T) (v) = \psi (T v) = \psi (0) = 0.
$$

因此 $\varphi \in ( \mathrm { n u l l } T ) ^ { 0 }$。这意味着 range $T ^ { \prime } \subset ( \mathrm { n u l l } T ) ^ { 0 }$。

我们将通过证明 range $T ^ { \prime }$ 与 null $T ) ^ { 0 }$ 具有相同的维数来完成证明。为此，注意

$$
\begin{array}{r l} \dim \text { range } T ^ {\prime} & = \dim \text { range } T \\ & = \dim V - \dim \text { null } T \\ & = \dim (\text { null } T) ^ {0}, \end{array}
$$

其中第一个等式来自 (a)，第二个等式来自线性映射基本定理（3.22），第三个等式来自 3.106。■

下一个结果应与 3.108 相比较。

## 3.110 T 是单射等价于 $T ^ { \prime }$ 是满射

设 V 和 $W$ 是有限维的，且 $T \in { \mathcal { L } } ( V , W )$。则 $T$ 是单射的当且仅当 $T ^ { \prime }$ 是满射的。

证明 映射 $T \ \in \ { \mathcal { L } } ( V , W )$ 是单射的当且仅当 null $T ~ = ~ \{ 0 \}$ 这当且仅当 .null $T ) ^ { 0 } = V ^ { \prime } ,$ ，这当且仅当 range $T ^ { \prime } = V ^ { \prime } \ [ \mathrm { b y } \ 3 . 1 0 9 ( \mathrm { b } ) ]$ ，这当且仅当 $T ^ { \prime }$ 是满射的。

## 线性映射的对偶的矩阵

我们现在定义矩阵的转置。

## 3.111 定义 转置，$A ^ { \mathfrak { t } }$

矩阵 A 的转置，记作 $A ^ { \mathfrak { t } }$ ，是把 A 的行与列互换后得到的矩阵。更具体地说，如果 A 是一个 m 行 n 列矩阵，那么 $A ^ { \mathfrak { t } }$ 是 n 行 m 列矩阵，其元素由如下等式给出

$$
(A ^ {\mathsf {t}}) _ {k, j} = A _ {j, k}.
$$

3.112 例 $\mathrm { I f } \ A = \left( \begin{array} { c c } { { 5 } } & { { - 7 } } \\ { { 3 } } & { { 8 } } \\ { { - 4 } } & { { 2 } } \end{array} \right) $ ，则 ${ \cal A } ^ { \mathrm { t } } = \left( \begin{array} { c c c } { { 5 } } & { { 3 } } & { { - 4 } } \\ { { - 7 } } & { { 8 } } & { { 2 } } \end{array} \right)$

注意这里 A 是一个 3 行 2 列矩阵，而 $A ^ { \mathfrak { t } }$ 是一个 2 行 3 列矩阵。

转置具有很好的代数性质：对所有 $m { \mathrm { - b y } } { \cdot } n$ 矩阵 $A , C$ 和所有 $\lambda \in \mathbf { F }$ ，有 $( A + C ) ^ { \mathfrak { t } } = A ^ { \mathfrak { t } } + C ^ { \mathfrak { t } }$ 和 $( \lambda A ) ^ { \mathrm { t } } = \lambda A ^ { \mathrm { t } }$ （见习题 33）。

下一个结果表明，两个矩阵乘积的转置等于它们转置按相反顺序的乘积。

## 3.113 矩阵乘积的转置

如果 A 是 m×n 矩阵，C 是 n×p 矩阵，那么

$$
(A C) ^ {\mathrm{t}} = C ^ {\mathrm{t}} A ^ {\mathrm{t}}.
$$

证明 假设 $1 \leq k \leq p$ 且 $1 \leq j \leq m$ 。那么

$$
\begin{array}{l} \big ((A C) ^ {\mathrm{t}} \big) _ {k, j} = (A C) _ {j, k} \\ \qquad = \sum_ {r = 1} ^ {n} A _ {j, r} C _ {r, k} \\ \qquad = \sum_ {r = 1} ^ {n} (C ^ {\mathrm{t}}) _ {k, r} (A ^ {\mathrm{t}}) _ {r, j} \\ \qquad = (C ^ {\mathrm{t}} A ^ {\mathrm{t}}) _ {k, j}. \end{array}
$$

因此 $( A C ) ^ { \mathfrak { t } } = C ^ { \mathfrak { t } } A ^ { \mathfrak { t } }$ ，正如所求。

下一个结果的背景是假设我们有 $V ,$ 的基 $\nu _ { 1 } , \ldots , \nu _ { n }$ 以及 $V ^ { \prime } .$ 的对偶基 $\varphi _ { 1 } , \ldots , \varphi _ { n }$ 。我们还有 $W ,$ 的基 $w _ { 1 } , \ldots , w _ { m }$ 以及 $W ^ { \prime } .$ 的对偶基 $\psi _ { 1 } , \ldots , \psi _ { m }$ 。因此 ${ \mathcal { M } } ( T )$ 是相对于刚才提到的 $V$ 和 $W _ { \colon }$ 的基来计算的，而 $\mathcal { M } ( T ^ { \prime } )$ 是相对于刚才提到的 $W ^ { \prime }$ 和 $V ^ { \prime } .$ 的对偶基来计算的。

## 3.114 $T ^ { \prime }$ 的矩阵是 $T$ 的矩阵的转置

假设 $T \in { \mathcal { L } } ( V , W )$ 。那么 $\begin{array} { r } { \mathcal { M } ( T ^ { \prime } ) = \left( \mathcal { M } ( T ) \right) ^ { \mathrm { t } } } \end{array}$

证明 设 $A \ = \ { \mathcal { M } } ( T )$ 且 $C ~ = ~ \mathcal { M } ( T ^ { \prime } )$ 。假设 $1 ~ \leq ~ j ~ \leq ~ m$ 且 $1 \leq k \leq n$

由 $\mathcal { M } ( T ^ { \prime } )$ 的定义，我们有

$$
T ^ {\prime} (\psi_ {j}) = \sum_ {r = 1} ^ {n} C _ {r, j} \varphi_ {r}.
$$

上面等式左边等于$\psi _ { j } \circ T .$。因此，把上面等式两边同时作用于$\nu _ { k }$，得到

$$
\begin{array}{c} (\psi_ {j} \circ T) (v _ {k}) = \sum_ {r = 1} ^ {n} C _ {r, j} \varphi_ {r} (v _ {k}) \\ = C _ {k, j}. \end{array}
$$

我们还有

$$
\begin{array}{l} (\psi_ {j} \circ T) (v _ {k}) = \psi_ {j} (T v _ {k}) \\ \qquad = \psi_ {j} \Bigl (\sum_ {r = 1} ^ {m} A _ {r, k} w _ {r} \Bigr) \\ \qquad = \sum_ {r = 1} ^ {m} A _ {r, k} \psi_ {j} (w _ {r}) \\ \qquad = A _ {j, k}. \end{array}
$$

比较最后两组等式的最后一行，我们有$C _ { k , j } = A _ { j , k }$。因此$C = A ^ { \mathrm { t } }$。换句话说，$\mathcal { M } ( T ^ { \prime } ) = \left( \mathcal { M } ( T ) \right) ^ { \mathrm { t } }$，正如所要证明的。

## 矩阵的秩

我们先定义与每个矩阵相关联的两个非负整数。

## 3.115 定义 行秩，列秩

设 A 是一个元素属于 F 的 m×n 矩阵。

- A 的行秩是 A 在$\mathbf { F } ^ { 1 , n }$中的各行张成空间的维数。

A 的列秩是 A 在$\mathbf { F } ^ { m , 1 }$中的各列张成空间的维数。

3.116 例 设$A = { \left( \begin{array} { l l l l } { 4 } & { 7 } & { 1 } & { 8 } \\ { 3 } & { 5 } & { 2 } & { 9 } \end{array} \right) }$。求 A 的行秩与 A 的列秩。

A 的行秩是

$$
\operatorname{span} \left(\left( \begin{array}{c c c c} 4 & 7 & 1 & 8 \end{array} \right), \left( \begin{array}{c c c c} 3 & 5 & 2 & 9 \end{array} \right)\right)
$$

在 $\mathbf { F } ^ { 1 , 4 }$ 中。上面在 $\mathbf { F } ^ { 1 , 4 }$ 中列出的两个向量中，没有一个向量是另一个的标量倍。因此，这个长度为 2 的列表的张成空间的维数为 2。换言之，A 的行秩为 2。

A 的列秩是

$$
\operatorname{span} \left(\binom{4}{3}, \binom{7}{5}, \binom{1}{2}, \binom{8}{9}\right)
$$

在 $\mathbf { F } ^ { 2 , 1 }$ 中的维数。上面在 $\mathbf { F } ^ { 2 , 1 }$ 中列出的前两个向量中，没有一个向量是另一个的标量倍。因此，这个长度为 4 的列表的张成空间的维数至少为 2。这个向量列表在 $\mathbf { F } ^ { 2 , 1 }$ 中的张成空间的维数不可能大于 2，因为 dim $\mathbf { F } ^ { 2 , 1 } = 2$。因此，这个列表的张成空间的维数为 2。换言之，A 的列秩为 2。

注意，下一个结果的陈述中并未出现基。尽管下一个结果中的 ${ \mathcal { M } } ( T )$ 依赖于 V 和 W 的基的选择，但下一个结果表明，${ \mathcal { M } } ( T )$ 的列秩对所有这样的选择都相同（因为 range $T$ 不依赖于基的选择）。

## 3.117 值域 T 的维数等于 ${ \mathcal { M } } ( T )$ 的列秩

假设 V 和 W 是有限维的，且 $T ~ \in ~ { \mathcal { L } } ( V , W )$。那么 dim range T 等于 ${ \mathcal { M } } ( T )$ 的列秩

证明 设 $\nu _ { 1 } , \ldots , \nu _ { n }$ 是 V 的一组基，$w _ { 1 } , \ldots , w _ { m }$ 是 W 的一组基。将 $w \in$ 张成 $( T \nu _ { 1 } , \ldots , T \nu _ { n } )$ 映射到 $\mathcal M ( \boldsymbol w )$ 的函数容易看出是从张成 $( T \nu _ { 1 } , \ldots , T \nu _ { n } )$ 到张成 $\left( \mathcal { M } ( T \nu _ { 1 } ) , \ldots , \mathcal { M } ( T \nu _ { n } ) \right)$ 的同构。因此 dim span $( T \nu _ { 1 } , \dots , T \nu _ { n } ) = \dim \operatorname { s p a n } \bigl ( \mathcal { M } ( T \nu _ { 1 } ) , \dots , \mathcal { M } ( T \nu _ { n } ) \bigr )$，其中最后一个维数等于 ${ \mathcal { M } } ( T )$ 的列秩。

容易看出 range $T = \operatorname { s p a n } ( T \nu _ { 1 } , \ldots , T \nu _ { n } )$。于是我们有 dim range $T = \mathrm { d i m } \operatorname { s p a n } ( T \nu _ { 1 } , \dots , T \nu _ { n } ) =$ 等于 ${ \mathcal { M } } ( T )$ 的列秩，正如所愿。■

在例 3.116 中，行秩与列秩恰好相等。下一个结果表明这种情况总是成立。

## 3.118 行秩等于列秩

设 $A \in \mathbf { F } ^ { m , n }$。则 A 的行秩等于 A 的列秩。

证明 通过 $T x = A x$ 定义 $T \colon \mathbf { F } ^ { n , 1 } \to \mathbf { F } ^ { m , 1 }$。于是 $\mathcal { M } ( T ) = A$，其中 ${ \mathcal { M } } ( T )$ 是相对于 $\mathbf { F } ^ { n , 1 }$ 和 $\mathbf { F } ^ { m , 1 }$ 的标准基计算的。现在

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
$A =$ 的列秩 $\mathcal{M}(T)$ 的列秩 $= \dim \operatorname {range} T$ $= \dim \operatorname {range} T^{\prime}$ $= \operatorname {column}\operatorname {rank}\operatorname {of}\mathcal{M}(T^{\prime})$ $= \operatorname {column}\operatorname {rank}\operatorname {of}A^{\mathrm{t}}$ $= \operatorname {row}\operatorname {rank}\operatorname {of}A,$
</div>

其中上面的第二个等式来自 3.117，第三个等式来自 3.109(a)，第四个等式来自 3.117（其中 $\mathcal { M } ( T ^ { \prime } )$ 是相对于标准基的对偶基计算的），第五个等式来自 3.114，最后一个等式由定义容易推出。

最后一个结果使我们能够不再使用「行秩」和「列秩」这两个术语，而只使用更简单的术语「秩」。

## 3.119 定义 秩

矩阵 $A \in \mathbf { F } ^ { m , n }$ 的秩是 A 的列秩。

1 解释为什么每个线性泛函要么是满射的，要么是零映射。

2 给出 $\mathbf { R } ^ { [ 0 , 1 ] }$ 上三个不同的线性泛函的例子。

3 设 V 是有限维的，且 $\nu \in V$，其中 $\nu \neq 0$。证明存在 $\varphi \in V ^ { \prime }$ 使得 $\varphi ( \nu ) = 1$。

4 设 V 是有限维的，U 是 V 的子空间，使得 $U \neq V .$。证明存在 $\varphi \in V ^ { \prime }$，使得对每个 $u \in U$ 都有 $\varphi ( u ) = 0$，但 $\varphi \neq 0$。

5 设 $V _ { 1 } , \ldots , V _ { m }$ 是向量空间。证明 $( V _ { 1 } \times \cdots \times V _ { m } ) ^ { \prime }$ 和 $V _ { 1 } ^ { \prime } \times \cdots \times V _ { m } ^ { \prime }$ 是同构的向量空间。

6 设 V 是有限维的，且 $\nu _ { 1 } , \ldots , \nu _ { m } \in V .$。按下述方式定义一个线性映射 $\Gamma \colon V ^ { \prime } \to \mathbf { F } ^ { m }$：

$$
\Gamma (\varphi) = \bigl (\varphi (v _ {1}), \dots , \varphi (v _ {m}) \bigr).
$$

(a) 证明 $\nu _ { 1 } , \ldots , \nu _ { m }$ 张成 V 当且仅当该映射是单射的。

(b) 证明 $\nu _ { 1 } , \ldots , \nu _ { m }$ 线性无关当且仅当该映射是满射的。

7 设 m 是正整数。证明基 $1 , x , \ldots , x ^ { m }$ 在 $\mathcal { P } _ { m } ( \mathbf { R } )$ 中的对偶基是 $\varphi _ { 0 } , \varphi _ { 1 } , \ldots , \varphi _ { m }$，其中 $\begin{array} { r } { \varphi _ { j } ( p ) = \frac { p ^ { ( j ) } ( 0 ) } { j ! } } \end{array}$。这里 $p ^ { ( j ) }$ 表示 $p$ 的 $j ^ { \mathrm { t h } }$ 阶导数，并约定 $p$ 的 $0 ^ { \mathrm { t h } }$ 阶导数为 $p$。

8 设 m 是正整数。

(a) 证明 1; $x - 5 , \ldots , ( x - 5 ) ^ { m }$ 是 ${ \mathcal { P } } _ { m } ( \mathbf { R } )$ 的一组基。

(b) 第 $( \mathrm { a } ) ?$ 部分中的基的对偶基是什么？

9 设 $\nu _ { 1 } , \ldots , \nu _ { n }$ 是 V 的一组基，$\varphi _ { 1 } , \ldots , \varphi _ { n }$ 是 $V ^ { \prime } .$ 的相应的对偶基。设 $\in V ^ { \prime } .$。证明

$$
\psi = \psi (v _ {1}) \varphi_ {1} + \dots + \psi (v _ {n}) \varphi_ {n}.
$$

10 证明 3.101 中的前两个要点。

11 设 A 是一个 m 行 n 列矩阵，且 $A \neq 0$。证明：A 的秩为 1 当且仅当存在 $( c _ { 1 } , \ldots , c _ { m } ) \in \mathbf { F } ^ { m }$ 和 $( d _ { 1 } , \ldots , d _ { n } ) \in \mathbf { F } ^ { n }$，使得对每个 $j = 1 , \dots , m$ 和每个 $k = 1 , \ldots , n$ 都有 $A _ { j , k } = c _ { j } d _ { k }$。

12 证明 V 上恒等映射的对偶映射是 V<sup>0</sup> 上的恒等映射。

13 定义 $T : \mathbf { R } ^ { 3 }  \mathbf { R } ^ { 2 } \mathrm { b y } T ( x , y , z ) = ( 4 x + 5 y + 6 z , 7 x + 8 y + 9 z )$。设 $\varphi _ { 1 } , \varphi _ { 2 }$ 表示 ${ \bf R } ^ { 2 }$ 的标准基的对偶基，$\psi _ { 1 } , \psi _ { 2 } , \psi _ { 3 }$ 表示 $\mathbf { R } ^ { 3 }$ 的标准基的对偶基。

(a) 描述线性泛函 $T ^ { \prime } ( \varphi _ { 1 } )$ 和 $T ^ { \prime } ( \varphi _ { 2 } )$。

(b) 将 $T ^ { \prime } ( \varphi _ { 1 } )$ 和 $T ^ { \prime } ( \varphi _ { 2 } )$ 写成 $\psi _ { 1 } , \psi _ { 2 } , \psi _ { 3 }$ 的线性组合。

14 通过 $( T p ) ( x ) = x ^ { 2 } p ( x ) + p ^ { \prime \prime } ( x )$（对 $x \in \mathbf { R }$）定义 $T \colon { \mathcal { P } } ( \mathbf { R } )  { \mathcal { P } } ( \mathbf { R } )$。

(a) 设 $\varphi \in { \mathcal { P } } ( \mathbf { R } ) ^ { \prime }$ 由 $\varphi ( p ) = p ^ { \prime } ( 4 )$ 定义。描述 ${ \mathcal { P } } ( \mathbf { R } )$ 上的线性泛函 $T ^ { \prime } ( \varphi )$。

(b) 设 $\varphi \in { \mathcal { P } } ( \mathbf { R } ) ^ { \prime }$ 由 $\begin{array} { r } { \varphi ( p ) = \int _ { 0 } ^ { 1 } p ( x ) d x } \end{array}$ 定义。计算 $\big ( T ^ { \prime } ( \varphi ) \big ) ( x ^ { 3 } )$。

15 设 W 是有限维的且 $T \in { \mathcal { L } } ( V , W )$。证明 $T ^ { \prime } = 0$ 当且仅当 $T = 0$

16 设 V 和 W 是有限维的。证明将 $T \in { \mathcal { L } } ( V , W )$ 映为 $T ^ { \prime } \in \mathcal { L } ( W ^ { \prime } , V ^ { \prime } )$ 的映射是 ${ \mathcal { L } } ( V , W )$ 到 $\mathcal { L } ( W ^ { \prime } , V ^ { \prime } )$ 上的同构

17 设 $U \subset V .$。解释为什么 $U ^ { 0 } = \{ \varphi \in V ^ { \prime } : U \subset \mathrm { n u l l } \varphi \}$

18 设 V 是有限维的且 $U \subset V .$。证明 $U = \{ 0 \}$ 当且仅当 $U ^ { 0 } = V ^ { \prime } .$

19 设 V 是有限维的且 U 是 V 的子空间。证明 $U = V$ 当且仅当 $U ^ { 0 } = \{ 0 \}$

20 设 U 和 W 是 V 的子集且 $U \subset W .$。证明 $W ^ { 0 } \subset U ^ { 0 }$

21 设 V 是有限维的且 U 和 W 是 V 的子空间，满足 $W ^ { 0 } \subset U ^ { 0 }$。证明 $U \subset W .$

22 设 U、W 是 V 的子空间。证明 $( U + W ) ^ { 0 } = U ^ { 0 } \cap W ^ { 0 }$

23 设 V 是有限维的且 U 和 W 是 V 的子空间。证明 $( U \cap W ) ^ { 0 } = U ^ { 0 } + W ^ { 0 }$

24 利用 3.106 陈述之前的讨论中概述的想法证明 3.106。

25 设 V 是有限维的且 U 是 V 的子空间。证明

$$
U = \{v \in V: \varphi (v) = 0 \text {   for   every   } \varphi \in U ^ {0} \}.
$$

26 设 V 是有限维的且 是 $V ^ { \prime } .$ 的子空间。证明

$$
\Gamma = \{v \in V: \varphi (v) = 0 \text {   for   every   } \varphi \in \Gamma \} ^ {0}.
$$

27 设 $T \in \mathcal { L } ( \mathcal { P } _ { 5 } ( \mathbf { R } ) , \mathcal { P } _ { 5 } ( \mathbf { R } ) )$ 且 null $T ^ { \prime } = \operatorname { s p a n } ( \varphi )$，其中 $\varphi$ 是 ${ \mathcal { P } } _ { 5 } ( \mathbf { R } )$ 上由 $\varphi ( p ) = p ( 8 )$ 定义的线性泛函。证明 range $T = \{ p \in { \mathcal { P } } _ { 5 } ( \mathbf { R } ) : p ( 8 ) = 0 \}$

28 设 V 和 W 是有限维的，$T \in { \mathcal { L } } ( V , W )$，且存在 $\varphi \in W ^ { \prime }$ 使得 null $T ^ { \prime } = \operatorname { s p a n } ( \varphi )$。证明 range $T = { \mathrm { n u l l } } \varphi$

29 设 V 和 W 是有限维的，$T \in { \mathcal { L } } ( V , W )$，且存在 $\varphi \in V ^ { \prime }$ 使得 range $T ^ { \prime } = \operatorname { s p a n } ( \varphi )$。证明 null $T = { \mathrm { n u l l } } \varphi$

30 设 V 是有限维的，且 $\varphi _ { 1 } , \ldots , \varphi _ { m }$ 是 $V ^ { \prime } .$ 中的线性无关列表。证明

$$
\dim \bigl ((\text { null } \varphi_ {1}) \cap \dots \cap (\text { null } \varphi_ {m}) \bigr) = (\dim V) - m.
$$

31 设 V 是有限维的，且 $\varphi _ { 1 } , \ldots , \varphi _ { n }$ 是 $V ^ { \prime } .$ 的基。证明存在 V 的一个基，其对偶基为 $\varphi _ { 1 } , \ldots , \varphi _ { n }$

32 设 $T \in { \mathcal { L } } ( V )$，且 $u _ { 1 } , \ldots , u _ { n }$ 和 $\nu _ { 1 } , \ldots , \nu _ { n }$ 是 V 的基。证明以下命题等价：

(a) T 是可逆的。

(b) ${ \mathcal { M } } ( T )$ 的各列在 $\mathbf { F } ^ { n , 1 }$ 中线性无关。

(c) ${ \mathcal { M } } ( T )$ 的列张成 $\mathbf { F } ^ { n , 1 }$

(d) ${ \mathcal { M } } ( T )$ 的行在 $\mathbf { F } ^ { 1 , n }$ 中线性无关

(e) ${ \mathcal { M } } ( T )$ 的行张成 $\mathbf { F } ^ { 1 , n }$

这里 .T/ 表示 $\mathcal { M } \big ( T , ( u _ { 1 } , \dots , u _ { n } ) , ( \nu _ { 1 } , \dots , u _ { n } ) \big )$

设 m 和 n 为正整数。证明把 A 映到 $A ^ { \mathfrak { t } }$ 的函数是从 ${ \bf F } ^ { m , n }$ 到 $\mathbf { F } ^ { n , m }$ 的线性映射。进一步证明这个线性映射是可逆的。

34 V 的二重对偶空间，记为 $V ^ { \prime \prime } ,$，定义为 $V ^ { \prime } .$ 的对偶空间。换句话说，$V ^ { \prime \prime } = ( V ^ { \prime } ) _ { } ^ { \prime }$。定义 $\Lambda \colon V  V ^ { \prime \prime }$ 为

$$
(\Lambda v) (\varphi) = \varphi (v)
$$

其中 $\nu \in V$ 且 $\varphi \in V ^ { \prime } .$

(a) 证明 ƒ 是从 V 到 $V ^ { \prime \prime } .$ 的线性映射。

(b) 证明若 $T \in { \mathcal { L } } ( V )$，则 $T ^ { \prime \prime } \circ \Lambda = \Lambda \circ T ;$，其中 $T ^ { \prime \prime } = ( T ^ { \prime } ) ^ { \prime } .$

(c) 证明若 V 是有限维的，则 ƒ 是从 V 到 $V ^ { \prime \prime } .$ 上的同构。

[设 V 是有限维的。则 V 与 $V ^ { \prime }$ 同构，但找出从 V 到 $V ^ { \prime }$ 上的同构通常需要选取 V 的一个基。相比之下，从 V 到 $V ^ { \prime \prime }$ 上的同构 ƒ 不需要选取基，因此被认为是更自然的。]

证明 $\big ( \mathcal { P } ( \mathbf { R } ) \big ) ^ { \prime }$ 与 $\mathbf { R } ^ { \infty }$ 同构。

设 \(U\) 是 \(V\) 的子空间。令 $i \colon U \to V$ 为由 $i ( u ) = u$ 定义的内射映射。于是 $i ^ { \prime } \in \mathcal { L } ( V ^ { \prime } , U ^ { \prime } )$

(a) 证明零空间 $i ^ { \prime } = U ^ { 0 }$

(b) 证明若 \(V\) 是有限维的，则值域 $i ^ { \prime } = U ^ { \prime } .$

(c) 证明若 \(V\) 是有限维的，则 $\widetilde { i ^ { \prime } }$ 是从 $V ^ { \prime } / U ^ { 0 }$ 到 $U ^ { \prime } .$ 上的同构。

[(c) 中的同构是自然的，因为它不依赖于任一向量空间中基的选取。]

设 \(U\) 是 \(V\) 的子空间。令 $\pi \colon V \to V / U$ 为通常的商映射。于是 $\pi ^ { \prime } \in \mathcal { L } \big ( ( V / U ) ^ { \prime } , V ^ { \prime } \big )$

(a) 证明 $\pi ^ { \prime }$ 是单射的。

(b) 证明值域 $\pi ^ { \prime } = U ^ { 0 }$

(c) 推出 $\pi ^ { \prime }$ 是从 $( V / U ) ^ { \prime }$ 到 $U ^ { 0 }$ 上的同构。

[(c) 中的同构是自然的，因为它不依赖于任一向量空间中基的选取。事实上，这里没有假设这些向量空间中的任何一个是有限维的。]

![](/images/1fcb9e7b66cb9098bee4c574d8a74d5e2b6e18bd804757828a053e122e90d62f.jpg)

![](/images/b6e67c01ffe3cefb9678d4bcbc48287d76d522884f3db4451467b8ca37b1974c.jpg)  
波斯数学家、诗人奥马尔·海亚姆（1048–1131）的雕像，他写于 1070 年的代数著作包含了对三次多项式的首次认真研究。