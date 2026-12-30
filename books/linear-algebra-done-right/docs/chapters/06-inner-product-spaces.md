# 第 6 章 内积空间

在定义向量空间时，我们推广了 R<sup>2</sup> 和 R<sup>3</sup> 的线性结构（加法与标量乘法）。我们忽略了其他一些重要特征，例如长度和角度的概念。这些思想蕴含在我们现在要研究的概念——内积——之中。

我们的基本假设如下：

6.1 记号 F, V

F 表示 R 或 C。

- V 表示 F 上的向量空间。

## 本章学习目标

柯西-施瓦茨不等式

格拉姆-施密特过程

内积空间上的线性泛函

计算到子空间的最小距离

## 6.A 内积与范数

## 内积

![](/images/9dcdf24c2544bba741009f17364e5d933122943bb016a070b460e8fa49d81e84.jpg)  
这个向量 x 的长度是 ${ \sqrt { { x _ { 1 } } ^ { 2 } + { x _ { 2 } } ^ { 2 } } } .$

为了引出内积的概念，把 ${ \bf R } ^ { 2 }$ 和 ${ \mathbf { R } } ^ { 3 }$ 中的向量想象成起点在原点的箭头。${ \bf R } ^ { 2 }$ 或 $\mathbf { R } ^ { 3 }$ 中向量 x 的长度称为 x 的范数，记作 $\| x \|$。因此对于 $x = ( x _ { 1 } , x _ { 2 } ) \in \mathbf { R } ^ { 2 }$，我们有 $\| x \| = { \sqrt { { x _ { 1 } } ^ { 2 } + { x _ { 2 } } ^ { 2 } } }$

类似地，如果 $x = ( x _ { 1 } , x _ { 2 } , x _ { 3 } ) \in \mathbf { R } ^ { 3 }$，那么 $\| x \| = { \sqrt { x _ { 1 } { } ^ { 2 } + x _ { 2 } { } ^ { 2 } + x _ { 3 } { } ^ { 2 } } } .$

尽管我们无法在更高维中作图，但推广到 $\mathbf { R } ^ { n }$ 是显然的：我们定义 $x = ( x _ { 1 } , \ldots , x _ { n } ) \in \mathbf { R } ^ { n }$ 的范数为

$$
\| x \| = \sqrt {x _ {1} ^ {2} + \cdots + x _ {n} ^ {2}}.
$$

范数在 $\mathbf { R } ^ { n }$ 上不是线性的。为了在讨论中引入线性，我们引入点积。

## 6.2 定义 点积

对于 $x , y \in \mathbf { R } ^ { n }$ ，x 与 y 的点积记作 $x \cdot y$ ，定义为

$$
x \cdot y = x _ {1} y _ {1} + \dots + x _ {n} y _ {n},
$$

其中 $x = ( x _ { 1 } , \ldots , x _ { n } ) { \mathrm { a n d ~ } } y = ( y _ { 1 } , \ldots , y _ { n } )$ 。

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
如果把向量看作点而不是箭头，那么 $\|x\|$ 应解释为从原点到点 x 的距离。
</div>

注意，$\mathbf { R } ^ { n }$ 中两个向量的点积是一个数，而不是向量。显然，对所有 $x \in \mathbf { R } ^ { n }$ 都有 $x \cdot x = \| x \| ^ { 2 }$ 。$\mathbf { R } ^ { n }$ 上的点积具有以下性质：

对所有 $x \in \mathbf { R } ^ { n }$ ，$x \cdot x \geq 0$

$x \cdot x = 0$ 当且仅当 $x = 0$ ；

- 对固定的 $y \in \mathbf { R } ^ { n }$ ，从 $\mathbf { R } ^ { n }$ 到 R 的映射将 $x \in \mathbf { R } ^ { n }$ 映为 $x \cdot y$ ，该映射是线性的；

对所有 $x , y \in \mathbf { R } ^ { n }$ ，$x \cdot y = y \cdot x$

内积是点积的推广。此时你可能会猜测，内积是通过抽象上一段所讨论的点积性质来定义的。对于实向量空间，这个猜测是正确的。然而，为了使所下的定义对实向量空间和复向量空间都有用，我们需要在给出定义之前先考察复情形。

回忆一下，如果 $\lambda = a + b i$ ，其中 $a , b \in \mathbf { R }$ ，那么

- - 的绝对值，记作 $| \lambda |$ ，定义为 $| \lambda | = \sqrt { a ^ { 2 } + b ^ { 2 } }$ ；

- - 的复共轭，记作 $\bar { \lambda }$ ，定义为 $\bar { \lambda } = a - b i$

$| \lambda | ^ { 2 } = \lambda \bar { \lambda }$

关于绝对值与复共轭的定义及基本性质，见第 4 章。

对于 $z = ( z _ { 1 } , \dots , z _ { n } ) \in \mathbf { C } ^ { n }$ ，我们定义 z 的范数为

$$
\| z \| = \sqrt {| z _ {1} | ^ {2} + \cdots + | z _ {n} | ^ {2}}.
$$

之所以需要取绝对值，是因为我们希望 $\| z \|$ 是一个非负数。注意

$$
\left\| z \right\| ^ {2} = z _ {1} \overline {{z _ {1}}} + \dots + z _ {n} \overline {{z _ {n}}}.
$$

我们希望把 $\| z \| ^ { 2 }$ 看作 z 与自身的内积，正如我们在 $\mathbf { R } ^ { n }$ 中所做的那样。因此，上面的等式表明 $w = ( w _ { 1 } , \dots , w _ { n } ) \in \mathbf { C } ^ { n }$ 与 z 的内积应当等于

$$
w _ {1} \overline {{z _ {1}}} + \dots + w _ {n} \overline {{z _ {n}}}.
$$

如果交换 w 与 z 的角色，上面的表达式就会被替换为它的复共轭。换言之，我们应当期望 w 与 z 的内积等于 z 与 w 的内积的复共轭。有了这一动机，我们现在就可以在 V 上定义内积了，其中 V 可以是实向量空间，也可以是复向量空间。

关于下一个定义中所用记号的两点说明：

- 如果 - 是复数，那么记号 $\lambda \geq 0$ 表示 - 是实数且非负。

- 我们使用常见记号 $\langle u , \nu \rangle$，其中尖括号表示内积。有些人改用圆括号，但这样 $( u , \nu )$ 就会产生歧义，因为它既可以表示有序对，也可以表示内积。

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
6.3 定义 内积
V 上的内积是一个函数，它将 V 中元素组成的每个有序对 $(u, v)$ 映为一个数 $\langle u, v \rangle \in F$，并具有以下性质：
正性
 $\langle v, v \rangle \geq 0$ 对所有 $v \in V$；
确定性
 $\langle v, v \rangle = 0$ 当且仅当 v = 0；
第一个位置的可加性
 $\langle u + v, w \rangle = \langle u, w \rangle + \langle v, w \rangle$ 对所有 $u, v, w \in V$；
第一个位置的齐性
 $\langle \lambda u, v \rangle = \lambda \langle u, v \rangle$ 对所有 $\lambda \in F$ 和所有 $u, v \in V$；
共轭对称性
 $\langle u, v \rangle = \overline{\langle v, u \rangle}$ 对所有 $u, v \in V$。
</div>

```txt
尽管大多数数学家按上述方式定义内积，但许多物理学家使用的定义要求第二个位置具有齐性，而不是第一个位置。
```

每个实数都等于它的复共轭。因此，如果我们处理的是实向量空间，那么在上述最后一个条件中就可以省去复共轭，只需陈述 $\langle u , \nu \rangle = \langle \nu , u \rangle$ 对所有 $\nu , w \in V .$。

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
6.4 例 内积
(a) $F^{n}$ 上的欧几里得内积定义为
 $\langle(w_{1},\ldots,w_{n}),(z_{1},\ldots,z_{n})\rangle=w_{1}\overline{z_{1}}+\cdots+w_{n}\overline{z_{n}}.$ 
(b) 若 $c_{1},\ldots,c_{n}$ 是正数，则可在 $F^{n}$ 上定义内积
 $\langle(w_{1},\ldots,w_{n}),(z_{1},\ldots,z_{n})\rangle=c_{1}w_{1}\overline{z_{1}}+\cdots+c_{n}w_{n}\overline{z_{n}}.$ 
(c) 可在区间 $[-1,1]$ 上的连续实值函数构成的向量空间上定义内积
 $\langle f,g\rangle=\int_{-1}^{1}f(x)g(x)dx.$ 
(d) 可在 $\mathcal{P}(\mathbf{R})$ 上定义内积
 $\langle p,q\rangle=\int_{0}^{\infty}p(x)q(x)e^{-x}dx.$
</div>

## 6.5 定义 内积空间

内积空间是一个向量空间 V 连同 V 上的一个内积。

内积空间最重要的例子是 F<sup>n</sup> 连同上一例的 (a) 部分给出的欧几里得内积。当 $\mathbf { F } ^ { n }$ 被称为内积空间时，除非另有明确说明，否则你应假定内积是欧几里得内积。

为了不必反复重复 V 是内积空间这一假设，在本章余下部分我们作如下假设：

## 6.6 记号 V

在本章余下部分，V 表示 F 上的内积空间。

注意这里语言上的轻微滥用。内积空间是一个向量空间以及该向量空间上的一个内积。当我们说向量空间 V 是内积空间时，我们同时也默认 V 上的某个内积就在附近，或者从上下文中显而易见（或者如果该向量空间是 F<sup>n</sup>，则就是欧几里得内积）。

6.7 内积的基本性质

(a) 对每个固定的 $u \in V ,$，将 v 映为 $\langle \nu , u \rangle$ 的函数是从 V 到 F 的线性映射。

(b) 对每个 u ∈ V，⟨0, u⟩ = 0。

(c) 对每个 u ∈ V，⟨u, 0⟩ = 0。

(d) $\langle u , \nu + w \rangle = \langle u , \nu \rangle + \langle u , w \rangle { \mathrm { ~ f o r ~ a l l ~ } } u , \nu , w \in V .$

(e) 对所有 $\lambda \in \mathbf { F }$ 和 u，$\langle u , \lambda \nu \rangle = { \bar { \lambda } } \langle u , \nu \rangle$，$\nu \in V .$

证明

(a) 部分 (a) 由内积定义中第一个位置的可加性条件和第一个位置的齐性条件推出。

(b) 部分 (b) 由部分 (a) 以及每个线性映射将 0 映为 0 这一结果推出。

(c) 部分 (c) 由部分 (a) 以及内积定义中的共轭对称性质推出。

(d) 假设 u, v, $w \in V .$。则

$$
\begin{array}{r l} \langle u, v + w \rangle & = \overline {{\langle v + w , u \rangle}} \\ & = \overline {{\langle v , u \rangle + \langle w , u \rangle}} \\ & = \overline {{\langle v , u \rangle}} + \overline {{\langle w , u \rangle}} \\ & = \langle u, v \rangle + \langle u, w \rangle . \end{array}
$$

(e) 假设 $\lambda \in \mathbf { F }$ 且 $u , \nu \in V .$。则

$$
\begin{array}{r l} \langle u, \lambda v \rangle & = \overline {{\langle \lambda v , u \rangle}} \\ & = \overline {{\lambda \langle v , u \rangle}} \\ & = \overline {{\lambda \langle v , u \rangle}} \\ & = \overline {{\lambda \langle u , v \rangle}}, \end{array}
$$

正如所愿。

## 范数

我们定义内积的动机最初来自 ${ \bf R } ^ { 2 }$ 和 $\mathbf { R } ^ { 3 }$ 上向量的范数。现在我们看到，每个内积都确定一个范数。

6.8 定义 范数，$\| \nu \|$

对于 $\nu \in V ,$，v 的范数记作 $\| \nu \|$，定义为

$$
\| v \| = \sqrt {\langle v , v \rangle}.
$$

## 6.9 例 范数

(a) 如果 $( z _ { 1 } , \ldots , z _ { n } ) \in \mathbf { F } ^ { n }$（带有欧几里得内积），那么

$$
\| (z _ {1}, \ldots , z _ {n}) \| = \sqrt {| z _ {1} | ^ {2} + \cdots + | z _ {n} | ^ {2}}.
$$

(b) 在 $[ - 1 , 1 ]$ 上的连续实值函数构成的向量空间中［内积由 6.4 的 (c) 部分给出］，我们有

$$
\| f \| = \sqrt {\int_ {- 1} ^ {1} (f (x)) ^ {2} d x}.
$$

## 6.10 范数的基本性质

假设 $\nu \in V .$

(a) $\| \nu \| = 0$ 当且仅当 v = 0。

(b) 对所有 $\lambda \in \mathbf { F }$，有 $\| \lambda \nu \| = | \lambda | \| \nu \|$

证明

(a) 所要求的结果成立，因为 $\langle \nu , \nu \rangle = 0$ 当且仅当 $\nu = 0$

(b) 假设 $\lambda \in \mathbf { F }$。那么

$$
\begin{array}{r l} & {\| \lambda v \| ^ {2} = \langle \lambda v, \lambda v \rangle} \\ & {\qquad = \lambda \langle v, \lambda v \rangle} \\ & {\qquad = \lambda \bar {\lambda} \langle v, v \rangle} \\ & {\qquad = | \lambda | ^ {2} \| v \| ^ {2}.} \end{array}
$$

现在取平方根即得所要求的等式。

上面关于 (b) 部分的证明说明了一个一般原则：用范数的平方来处理通常比直接处理范数更容易。

现在我们来看一个关键的定义。

## 6.11 定义 正交

两个向量 $u , \nu \in V$ 称为正交的，如果 $\langle u , \nu \rangle = 0 .$

在上述定义中，向量的次序无关紧要，因为 $\langle u , \nu \rangle = 0$ 当且仅当 $\langle \nu , u \rangle = 0$。有时我们不直接说 u 和 v 正交，而是说 u 正交于 v。

习题 13 要求你证明：如果 u、v 是 $\mathbf { R } ^ { 2 }$ 中的非零向量，那么

$$
\langle u, v \rangle = \| u \| \| v \| \cos \theta ,
$$

其中 θ 是 u 与 v 之间的夹角（把 u 和 v 看作起点在原点的箭头）。因此，${ \bf R } ^ { 2 }$ 中的两个向量（关于通常的欧几里得内积）正交，当且仅当它们之间夹角的余弦为 0，而这又当且仅当这两个向量在通常的平面几何意义下垂直。因此，你可以把「正交」这个词看作「垂直」的一个花哨说法。

我们从正交性的一个简单结果开始研究。

6.12 正交性与 0

(a) 0 与 V 中的每个向量都正交。

(b) 0 是 V 中唯一与自身正交的向量。

证明

(a) 6.7 的 (b) 部分指出，对每个 $u \in V .$ 都有 $\langle 0 , u \rangle = 0$。

(b) 如果 $\nu \in V$ 且 $\langle \nu , \nu \rangle = 0$，那么 $\nu = 0$（由内积的定义）。

```txt
「正交」一词来自希腊语 orthogonios，意为直角。
```

对于 $V = \mathbf { R } ^ { 2 }$ 这一特殊情形，下面的定理已有超过 2500 年的历史。当然，下面的证明并非最初的证明。

## 6.13 勾股定理

假设 u 和 v 是 V 中的正交向量。那么

$$
\left\| u + v \right\| ^ {2} = \left\| u \right\| ^ {2} + \left\| v \right\| ^ {2}.
$$

证明 我们有

$$
\begin{array}{r l} & {\| u + v \| ^ {2} = \langle u + v, u + v \rangle} \\ & {\qquad = \langle u, u \rangle + \langle u, v \rangle + \langle v, u \rangle + \langle v, v \rangle} \\ & {\qquad = \| u \| ^ {2} + \| v \| ^ {2},} \end{array}
$$

正如所要求的那样。

上面给出的勾股定理的证明表明，结论成立当且仅当 $i f \ \left. u , \nu \right. + \ \left. \nu , u \right.$ ，它等于 $2 \operatorname { R e } \langle u , \nu \rangle$ ，为 0。因此，勾股定理的逆定理在实内积空间中成立。

假设 u；$\nu \in V ,$ ，其中 $\nu \neq 0$ 。我们希望把 u 写成 v 的标量倍加上一个与 v 正交的向量 w，如下一幅图所示。

![](/images/31d6d66aad13bf3bccb4dc7e9e79e8090118eed63cc86703ad5891f0393b368c.jpg)  
一个正交分解。

为了发现如何把 u 写成 v 的标量倍加上一个与 v 正交的向量，令 $c \in \mathbf { F }$ 表示一个标量。那么

$$
u = c v + (u - c v).
$$

因此我们需要选择 c，使得 v 与 $( u - c \nu )$ 正交。换句话说，我们希望

$$
0 = \langle u - c v, v \rangle = \langle u, v \rangle - c \| v \| ^ {2}.
$$

上面的方程表明，我们应该选择 c 为 $\langle u , \nu \rangle / \| \nu \| ^ { 2 }$ 。作出这个 c 的选择后，我们可以写出

$$
u = \frac {\langle u , v \rangle}{\| v \| ^ {2}} v + \left(u - \frac {\langle u , v \rangle}{\| v \| ^ {2}} v\right).
$$

正如你应该验证的那样，上面的方程把 u 写成 v 的标量倍加上一个与 v 正交的向量。换句话说，我们已经证明了下面的结果。

## 6.14 正交分解

设 u; $\nu \in V ,$ 且 $\nu \neq 0$。令 $c = \frac { \langle u , \nu \rangle } { \| \nu \| ^ { 2 } }$ 和 $w = u - { \frac { \langle u , \nu \rangle } { \| \nu \| ^ { 2 } } } \nu$。则

$$
\langle w, v \rangle = 0 \quad \text { and } \quad u = c v + w.
$$

正交分解 6.14 将用于柯西-施瓦茨不等式的证明，该不等式是我们的下一个结果，也是数学中最重要的不等式之一。

法国数学家 Augustin-Louis Cauchy（1789–1857）于 1821 年证明了 6.17(a)。德国数学家 Hermann Schwarz（1843–1921）于 1886 年证明了 6.17(b)。

## 6.15 柯西-施瓦茨不等式

设 u; $\nu \in V .$。则

$$
| \langle u, v \rangle | \leq \| u \| \| v \|.
$$

该不等式取等号当且仅当 u; v 之一是另一个的标量倍。

证明 若 $\nu = 0$，则所证不等式两边都等于 0。因此我们可以假设 $\nu \neq 0$。考虑由 6.14 给出的正交分解

$$
u = \frac {\langle u , v \rangle}{\| v \| ^ {2}} v + w
$$

其中 w 与 v 正交。由勾股定理，

## 6.16

$$
\begin{array}{r l} & {\| u \| ^ {2} = \left\| \frac {\langle u , v \rangle}{\| v \| ^ {2}} v \right\| ^ {2} + \| w \| ^ {2}} \\ & {\qquad = \frac {| \langle u , v \rangle | ^ {2}}{\| v \| ^ {2}} + \| w \| ^ {2}} \\ & {\qquad \geq \frac {| \langle u , v \rangle | ^ {2}}{\| v \| ^ {2}}.} \end{array}
$$

将该不等式两边乘以 $\| \nu \| ^ { 2 }$，然后取平方根，即得所证不等式。

观察上面段落中的证明，注意柯西-施瓦茨不等式取等号当且仅当 6.16 取等号。显然这发生当且仅当 $w = 0$ 。但 $w = 0$ 当且仅当 u 是 v 的倍数（见 6.14）。因此柯西-施瓦茨不等式取等号当且仅当 u 是 v 的标量倍数或 v 是 u 的标量倍数（或两者兼有；这样措辞是为了涵盖 u 或 v 等于 0 的情形）。■

## 6.17 例 柯西-施瓦茨不等式的例子

(a) 若 $x _ { 1 } , \dotsc , x _ { n } , y _ { 1 } , \dotsc , y _ { n } \in \mathbf { R }$ ，则

$$
\left| x _ {1} y _ {1} + \dots + x _ {n} y _ {n} \right| ^ {2} \leq \left(x _ {1} ^ {2} + \dots + x _ {n} ^ {2}\right) \left(y _ {1} ^ {2} + \dots + y _ {n} ^ {2}\right).
$$

(b) 若 $f , g$ 是 $[ - 1 , 1 ]$ 上的连续实值函数，则

$$
\left| \int_ {- 1} ^ {1} f (x) g (x) d x \right| ^ {2} \leq \left(\int_ {- 1} ^ {1} (f (x)) ^ {2} d x\right) \left(\int_ {- 1} ^ {1} (g (x)) ^ {2} d x\right).
$$

下一个结果称为三角不等式，其几何解释是三角形每条边的长度小于另外两条边的长度之和。

注意三角不等式意味着两点之间的最短路径是线段。

![](/images/31327ea64c31bd8b892659cf8a8907eb314691bccd39c03c45d874aad2e34146.jpg)

## 6.18 三角不等式

设 u; $\nu \in V .$ 则

$$
\| u + v \| \leq \| u \| + \| v \|.
$$

该不等式取等号当且仅当 u; v 之一是另一个的非负倍数。

证明 我们有

6.19

6.20

$$
\begin{array}{r l} \| u + v \| ^ {2} & = \langle u + v, u + v \rangle \\ & = \langle u, u \rangle + \langle v, v \rangle + \langle u, v \rangle + \langle v, u \rangle \\ & = \langle u, u \rangle + \langle v, v \rangle + \langle u, v \rangle + \overline {{\langle u , v \rangle}} \\ & = \| u \| ^ {2} + \| v \| ^ {2} + 2 \operatorname{Re} \langle u, v \rangle \\ & \leq \| u \| ^ {2} + \| v \| ^ {2} + 2 | \langle u, v \rangle | \\ & \leq \| u \| ^ {2} + \| v \| ^ {2} + 2 \| u \| \| v \| \\ & = (\| u \| + \| v \|) ^ {2}, \end{array}
$$

其中 6.20 由柯西-施瓦茨不等式（6.15）推出。对上述不等式两边开平方即得所需不等式。

上述证明表明，三角不等式取等号当且仅当 6.19 和 6.20 中取等号。因此，三角不等式取等号当且仅当

## 6.21

$$
\langle u, v \rangle = \| u \| \| v \|.
$$

若 u、v 中一个是另一个的非负倍数，则 6.21 成立，这一点读者应当验证。反之，假设 6.21 成立。那么柯西-施瓦茨不等式（6.15）取等号的条件蕴含 u、v 中一个是另一个的标量倍数。显然 6.21 迫使该标量为非负，正如所愿。■

下一个结果称为平行四边形等式，这源于它的几何解释：在每个平行四边形中，两条对角线长度的平方和等于四条边长度的平方和。

![](/images/a615bf4b247a00fa982da2bc8c16b7be32756cc51fcfb39a08270a472b84eace.jpg)  
平行四边形等式。

## 6.22 平行四边形等式

假设 u、$\nu \in V .$ 则

$$
\left\| u + v \right\| ^ {2} + \left\| u - v \right\| ^ {2} = 2 (\left\| u \right\| ^ {2} + \left\| v \right\| ^ {2}).
$$

证明 我们有

$$
\begin{array}{r l} & {\| u + v \| ^ {2} + \| u - v \| ^ {2} = \langle u + v, u + v \rangle + \langle u - v, u - v \rangle} \\ & {\qquad = \| u \| ^ {2} + \| v \| ^ {2} + \langle u, v \rangle + \langle v, u \rangle} \\ & {\qquad + \| u \| ^ {2} + \| v \| ^ {2} - \langle u, v \rangle - \langle v, u \rangle} \\ & {\qquad = 2 (\| u \| ^ {2} + \| v \| ^ {2}),} \end{array}
$$

正如所愿。

法学教授 Richard Friedman 于 2010 年在美国最高法院陈述案件：

Friedman 先生：我认为那个问题与这里的问题完全正交，因为联邦正在承认——

Roberts 首席大法官：抱歉。完全什么？

Friedman 先生：正交。直角。不相关。无关紧要。

Roberts 首席大法官：哦。

Scalia 大法官：那个形容词是什么？我喜欢那个。

Friedman 先生：正交。

Roberts 首席大法官：正交。

Friedman 先生：对，对。

Scalia 大法官：正交，哦。（笑声。）

Kennedy 大法官：我就知道这个案子会给我们带来麻烦。（笑声。）

1 证明将 ${ \big ( } ( x _ { 1 } , x _ { 2 } ) , ( y _ { 1 } , y _ { 2 } ) { \big ) } \in \mathbf { R } ^ { 2 } \times \mathbf { R } ^ { 2 }$ 映到 $\vert x _ { 1 } y _ { 1 } \vert + \vert x _ { 2 } y _ { 2 } \vert$ 的函数不是 ${ \bf R } ^ { 2 }$ 上的内积

2 证明将 ${ \big ( } ( x _ { 1 } , x _ { 2 } , x _ { 3 } ) , ( y _ { 1 } , y _ { 2 } , y _ { 3 } ) { \big ) } \in \mathbf { R } ^ { 3 } \times \mathbf { R } ^ { 3 }$ 映到 $x _ { 1 } y _ { 1 } + x _ { 3 } y _ { 3 }$ 的函数不是 $\mathbf { R } ^ { 3 }$ 上的内积

3 设 $\mathbf { F } = \mathbf { R }$ 且 $V \neq \{ 0 \}$。将内积定义（6.3）中的正性条件（即对任意 $\nu \in V )$ 有 $\langle \nu , \nu \rangle \geq 0$）替换为条件：存在某个 $\nu \in V .$ 使得 $\langle \nu , \nu \rangle > 0$。证明定义中的这一改动不会改变从 $V \times V$ 到 R 的函数中哪些是 V 上的内积。

4 设 V 是实内积空间。

(a) 证明对每个 u 有 $\langle u + \nu , u - \nu \rangle = \| u \| ^ { 2 } - \| \nu \| ^ { 2 }$；$\nu \in V .$

(b) 证明若 $u , \nu \in V$ 具有相同的范数，则 $u + \nu$ 与 $u - \nu .$ 正交。

(c) 利用 (b) 证明菱形的对角线互相垂直。

5 设 $T \in { \mathcal { L } } ( V )$ 满足对每个 $\nu \in V .$ 有 $\| T \nu \| \leq \| \nu \|$。证明 $T - { \sqrt { 2 } } I$ 可逆。

6 设 $u , \nu \in V .$。证明 $\langle u , \nu \rangle = 0$ 当且仅当

$$
\| u \| \leq \| u + a v \|
$$

对所有 $a \in \mathbf { F }$ 成立。

7 设 $u , \nu \in V .$。证明对所有 $a , b \in \mathbf { R }$ 有 $\| a u + b \nu \| = \| b u + a \nu \|$ 当且仅当 $\operatorname { i f } \left\| u \right\| = \left\| \nu \right\|$。

8 设 $u , \nu \in V$ 且 $\| u \| = \| \nu \| = 1$ 且 $\langle u , \nu \rangle = 1$。证明 $u = \nu ,$。

9 设 u；$\nu \in V$ 且 $\| u \| \leq 1$ 且 $\| \nu \| \leq 1$。证明

$$
\sqrt {1 - \| u \| ^ {2}} \sqrt {1 - \| v \| ^ {2}} \leq 1 - | \langle u, v \rangle |.
$$

10 求向量 u；$ { \boldsymbol \nu } \in { \mathbf { R } ^ { 2 } }$，使得 u 是 .1; 3/ 的标量倍，v 与 .1; 3/ 正交，且 $( 1 , 2 ) = u + \nu .$。

11 证明

$$
1 6 \leq (a + b + c + d) \left(\frac {1}{a} + \frac {1}{b} + \frac {1}{c} + \frac {1}{d}\right)
$$

对所有正数 $a , b , c , d$

12 证明

$$
(x _ {1} + \dots + x _ {n}) ^ {2} \leq n (x _ {1} ^ {2} + \dots + x _ {n} ^ {2})
$$

对所有正整数 n 和所有实数 $x _ { 1 } , \ldots , x _ { n }$

设 u; v 是 $\mathbf { R } ^ { 2 }$ 中的非零向量。证明

$$
\langle u, v \rangle = \| u \| \| v \| \cos \theta ,
$$

其中 $\theta$ 是 u 与 v 之间的夹角（把 u 和 v 看作起点在原点的箭头）。

提示：画出由 u、v 和 $u - \nu ;$ 构成的三角形，然后使用余弦定理。

${ \bf R } ^ { 2 }$ 或 ${ \mathbf { R } } ^ { 3 }$ 中两个向量（看作起点在原点的箭头）之间的夹角可以用几何方式定义。然而，在 $\mathbf { R } ^ { n }$ 中对于 $n > 3$，几何并不那么清晰。因此，两个非零向量 x; $y \in \mathbf { R } ^ { n }$ 之间的夹角定义为

$$
\arccos \frac {\langle x , y \rangle}{\| x \| \| y \|},
$$

其中该定义的动机来自上一道习题。解释为什么需要柯西-施瓦茨不等式来表明这个定义是有意义的。

## 15 证明

$$
\left(\sum_ {j = 1} ^ {n} a _ {j} b _ {j}\right) ^ {2} \leq \left(\sum_ {j = 1} ^ {n} j a _ {j} ^ {2}\right) \left(\sum_ {j = 1} ^ {n} \frac {b _ {j} {} ^ {2}}{j}\right)
$$

对所有实数 $a _ { 1 } , \ldots , a _ { n }$ 和 $b _ { 1 } , \ldots , b _ { n }$

设 u; $\nu \in V$ 满足

$$
\| u \| = 3, \quad \| u + v \| = 4, \quad \| u - v \| = 6.
$$

$\| \nu \|$ 等于什么数？

证明或证伪：在 $\mathbf { R } ^ { 2 }$ 上存在一个内积，使得其相伴的范数由下式给出

$$
\| (x, y) \| = \max \{x, y \}
$$

对所有 $( x , y ) \in \mathbf { R } ^ { 2 }$

假设 $p > 0$。证明：存在 ${ \bf R } ^ { 2 }$ 上的一个内积，使得其相伴范数由

$$
\| (x, y) \| = (x ^ {p} + y ^ {p}) ^ {1 / p}
$$

对所有 $( x , y ) \in \mathbf { R } ^ { 2 }$ 给出，当且仅当 $p = 2$

假设 V 是实内积空间。证明

$$
\langle u, v \rangle = \frac {\| u + v \| ^ {2} - \| u - v \| ^ {2}}{4}
$$

对所有 $u , \nu \in V .$

假设 V 是复内积空间。证明

$$
\langle u, v \rangle = \frac {\| u + v \| ^ {2} - \| u - v \| ^ {2} + \| u + i v \| ^ {2} i - \| u - i v \| ^ {2} i}{4}
$$

对所有 $u , \nu \in V .$

向量空间 U 上的范数是一个函数 $\parallel \parallel : U \to [ 0 , \infty )$，使得 $\| u \| = 0$ 当且仅当 $u \ = \ 0 , \ \| \alpha u \| \ = \ | \alpha | \| u \|$ 对所有 $\boldsymbol { \alpha } \in \mathbb { F }$ 和所有 $u \in U .$ 成立，并且 $\| u + \nu \| \leq \| u \| + \| \nu \|$ 对所有 $u , \nu \in U .$ 成立。证明满足平行四边形等式的范数来自一个内积（换言之，证明：如果 k k 是 U 上满足平行四边形等式的范数，那么存在 U 上的内积 h ; i，使得 $\| u \| = \langle u , u \rangle ^ { 1 / 2 }$ 对所有 $u \in U )$ 成立）。

证明平均值的平方小于或等于平方的平均值。更确切地说，证明：如果 $a _ { 1 } , \dotsc , a _ { n } \in \mathbf { R }$，那么 $a _ { 1 } , \ldots , a _ { n }$ 的平均值的平方小于或等于 ${ a _ { 1 } } ^ { 2 } , \dots , { a _ { n } } ^ { 2 }$ 的平均值。

23 假设 $V _ { 1 } , \ldots , V _ { m }$ 是内积空间。证明方程

$$
\langle (u _ {1}, \dots , u _ {m}), (v _ {1}, \dots , v _ {m}) \rangle = \langle u _ {1}, v _ {1} \rangle + \dots + \langle u _ {m}, v _ {m} \rangle
$$

在 $V _ { 1 } \times \cdots \times V _ { m }$ 上定义了一个内积

[在上面右边的表达式中，$\left. u _ { 1 } , \nu _ { 1 } \right.$ 表示 $V _ { 1 } , \ldots , \left. u _ { m } , \nu _ { m } \right.$ 上的内积，表示 $V _ { m }$ 上的内积。每个空间 $V _ { 1 } , \ldots , V _ { m }$ 可能有不同的内积，尽管这里使用了相同的记号。]

设 $S \in { \mathcal { L } } ( V )$ 是 V 上的一个单射算子。按下式定义 $\langle \cdot , \cdot \rangle _ { 1 }$：

$$
\langle u, v \rangle_ {1} = \langle S u, S v \rangle
$$

其中 $u , \nu \in V .$ 。证明 $\langle \cdot , \cdot \rangle _ { 1 }$ 是 V 上的一个内积。

设 $S \in { \mathcal { L } } ( V )$ 不是单射的。按上面习题中的方式定义 $\langle \cdot , \cdot \rangle _ { 1 }$ 。解释为什么 $\langle \cdot , \cdot \rangle _ { 1 }$ 不是 V 上的内积。

设 $f , g$ 是从 R 到 $\mathbf { R } ^ { n }$ 的可微函数。

(a) 证明

$$
\langle f (t), g (t) \rangle^ {\prime} = \langle f ^ {\prime} (t), g (t) \rangle + \langle f (t), g ^ {\prime} (t) \rangle .
$$

(b) 设 $c > 0$ 且对每个 $t \in \textbf { R }$ 都有 $\| f ( t ) \| = c$ 。证明对每个 $t \in \mathbf { R }$ 都有 $\langle f ^ { \prime } ( t ) , f ( t ) \rangle = 0$ 。

(c) 用位于 $\mathbf { R } ^ { n }$ 中以原点为球心的球面上的曲线的切向量，对 (b) 中的结果作出几何解释。

[对于上面的习题，函数 $f \colon \mathbf { R }  \mathbf { R } ^ { n }$ 称为可微的，如果存在从 R 到 R 的可微函数 $f _ { 1 } , \ldots , f _ { n }$，使得对每个 $t \in \mathbf { R }$ 都有 $f ( t ) = \left( f _ { 1 } ( t ) , \ldots , f _ { n } ( t ) \right)$。此外，对每个 $t \in \mathbf { R }$，导数 $f ^ { \prime } ( t ) \in \mathbf { R } ^ { n }$ 由 $f ^ { \prime } ( t ) = { \big ( } f _ { 1 } ^ { \prime } ( t ) , \ldots , f _ { n } ^ { \prime } ( t ) { \big ) } .$ 定义。]

设 u、v、$w \in V .$。证明

$$
\| w - \frac {1}{2} (u + v) \| ^ {2} = \frac {\| w - u \| ^ {2} + \| w - v \| ^ {2}}{2} - \frac {\| u - v \| ^ {2}}{4}.
$$

设 C 是 V 的子集，具有如下性质：$u , \nu \in C$ 蕴含 ${ \frac { 1 } { 2 } } ( u + \nu ) \in C$。令 $w \in V .$。证明 C 中至多有一个点最接近 w。换言之，证明至多存在一个 $u \in C$ 使得

$$
\| w - u \| \leq \| w - v \| \quad \text { for   all } v \in C.
$$

提示：利用上一题。

对 u、$\nu \in V ,$，定义 $d ( u , \nu ) = \lVert u - \nu \rVert$

(a) 证明 d 是 V 上的度量。

(b) 证明如果 V 是有限维的，那么 d 是 V 上的完备度量（即每个柯西序列都收敛）。

(c) 证明 V 的每个有限维子空间都是 V 的闭子集（关于度量 d）。

固定正整数 n。$\mathbf { R } ^ { n }$ 上二次可微函数 $p$ 的拉普拉斯算子 $\Delta p$ 是 $\mathbf { R } ^ { n }$ 上由下式定义的函数：

$$
\Delta p = \frac {\partial^ {2} p}{\partial x _ {1} ^ {2}} + \dots + \frac {\partial^ {2} p}{\partial x _ {n} ^ {2}}.
$$

函数 $p$ 称为调和的，如果 $\Delta p = 0$

$\mathbf { R } ^ { n }$ 上的多项式是形如 ${ x _ { 1 } } ^ { m _ { 1 } } \cdots { x _ { n } } ^ { m _ { n } }$ 的函数的线性组合，其中 $m _ { 1 } , \ldots , m _ { n }$ 是非负整数。

假设 $q$ 是 $\mathbf { R } ^ { n }$ 上的多项式。证明存在 $\mathbf { R } ^ { n }$ 上的调和多项式 $p$，使得对每个满足 $\| x \| = 1$ 的 $x \in \mathbf { R } ^ { n }$，都有 $p ( x ) = q ( x )$

[本题所需的关于调和函数的唯一事实是：若 $p$ 是 $\mathbf { R } ^ { n }$ 上的调和函数，且对所有满足 $\| x \| = 1$ 的 $x \in \mathbf { R } ^ { n }$ 都有 $p ( x ) = 0$，则 $p = 0 . ]$

提示：一个合理的猜测是，所求的调和多项式 $p$ 具有 $q + ( 1 - \| x \| ^ { 2 } ) r$ 的形式，其中 r 是某个多项式。通过在适当的向量空间上定义算子 T

$$
T r = \Delta \big ((1 - \| x \| ^ {2}) r \big)
$$

并随后证明 $T$ 是单射的、从而是满射的，来证明存在 $\mathbf { R } ^ { n }$ 上的多项式 r 使得 $q + ( 1 - \| x \| ^ { 2 } ) r$ 是调和的。

利用内积证明阿波罗尼斯恒等式：在边长分别为 a、b 和 $c _ { i }$ 的三角形中，设 d 为从长度为 $c$ 的边的中点到对顶点的线段长度。则

$$
a ^ {2} + b ^ {2} = \frac {1}{2} c ^ {2} + 2 d ^ {2}.
$$

![](/images/9bc78f27adeff40b19d08f2cae65f579e51643762eaedccbe08e33e7fcec6798.jpg)

## 6.B 标准正交基

## 6.23 定义 标准正交

一个向量列表称为标准正交的，如果列表中的每个向量的范数都是 1，且与列表中所有其他向量都正交。

- 换言之，V 中的向量列表 $e _ { 1 } , \ldots , e _ { m }$ 是标准正交的，如果

$$
\langle e _ {j}, e _ {k} \rangle = \left\{ \begin{array}{l l} 1 & \text {if j = k ,} \\ 0 & \text {if j\neq k .} \end{array} \right.
$$

## 6.24 例 标准正交列表

(a) $\mathbf { F } ^ { n }$ 中的标准基是标准正交列表。

(b) ${ \bigl ( } { \frac { 1 } { \sqrt { 3 } } } , { \frac { 1 } { \sqrt { 3 } } } , { \frac { 1 } { \sqrt { 3 } } } { \bigr ) } , { \bigl ( } { - } { \frac { 1 } { \sqrt { 2 } } } , { \frac { 1 } { \sqrt { 2 } } } , 0 { \bigr ) }$ 是 $\mathbf { F } ^ { 3 }$ 中的标准正交列表。

(c) $\begin{array} { r l r } {  { \big ( \frac { 1 } { \sqrt { 3 } } , \frac { 1 } { \sqrt { 3 } } , \frac { 1 } { \sqrt { 3 } } \big ) , \big ( - \frac { 1 } { \sqrt { 2 } } , \frac { 1 } { \sqrt { 2 } } , 0 \big ) , \big ( \frac { 1 } { \sqrt { 6 } } , \frac { 1 } { \sqrt { 6 } } , - \frac { 2 } { \sqrt { 6 } } \big ) } } \end{array}$ 是 $\mathbf { F } ^ { 3 }$ 中的标准正交列表。

标准正交列表特别容易处理，如下一个结果所示。

6.25 标准正交线性组合的范数

如果 $e _ { 1 } , \ldots , e _ { m }$ 是 V 中的标准正交向量列表，那么

$$
\left\| a _ {1} e _ {1} + \dots + a _ {m} e _ {m} \right\| ^ {2} = | a _ {1} | ^ {2} + \dots + | a _ {m} | ^ {2}
$$

对所有 $a _ { 1 } , \dotsc , a _ { m } \in \mathbf { F }$ 成立。

证明 因为每个 $e _ { j }$ 的范数都是 1，所以反复应用勾股定理（6.13）即可得到该结论。■

上述结果有以下重要推论。

## 6.26 标准正交列表是线性无关的

每个标准正交向量列表都是线性无关的。

证明 假设 $e _ { 1 } , \ldots , e _ { m }$ 是 V 中的标准正交向量列表，且 $a _ { 1 } , \dotsc , a _ { m } \in \mathbf { F }$ 满足

$$
a _ {1} e _ {1} + \dots + a _ {m} e _ {m} = 0.
$$

于是 $| a _ { 1 } | ^ { 2 } + \cdots + | a _ { m } | ^ { 2 } = 0 ( { \mathrm { b y ~ } } 6 . 2 5 )$，这意味着所有 $\boldsymbol { a } _ { j } ^ { \prime } \mathbf { \dot { s } }$ 都为 0。因此 $e _ { 1 } , \ldots , e _ { m }$ 线性无关。■

## 6.27 定义 标准正交基

V 的标准正交基是 V 中向量的一个标准正交列表，同时也是 V 的基。

例如，标准基是 $\mathbf { F } ^ { n }$ 的一个标准正交基。

## 6.28 长度恰当的标准正交列表是标准正交基

V 中任何长度为 dim V 的标准正交向量列表都是 V 的标准正交基。

证明 由 6.26，任何这样的列表必定线性无关；由于它的长度恰当，它是基——见 2.39。■

6.29 例 证明

$$
\left(\frac {1}{2}, \frac {1}{2}, \frac {1}{2}, \frac {1}{2}\right), \left(\frac {1}{2}, \frac {1}{2}, - \frac {1}{2}, - \frac {1}{2}\right), \left(\frac {1}{2}, - \frac {1}{2}, - \frac {1}{2}, \frac {1}{2}\right), \left(- \frac {1}{2}, \frac {1}{2}, - \frac {1}{2}, \frac {1}{2}\right)
$$

是 $\mathbf { F } ^ { 4 }$ 的一个标准正交基。

解 我们有

$$
\left\| \left(\frac {1}{2}, \frac {1}{2}, \frac {1}{2}, \frac {1}{2}\right) \right\| = \sqrt {\left(\frac {1}{2}\right) ^ {2} + \left(\frac {1}{2}\right) ^ {2} + \left(\frac {1}{2}\right) ^ {2} + \left(\frac {1}{2}\right) ^ {2}} = 1.
$$

类似地，上面列表中其他三个向量的范数也为 1。

我们有

$$
\left\langle \left(\frac {1}{2}, \frac {1}{2}, \frac {1}{2}, \frac {1}{2}\right), \left(\frac {1}{2}, \frac {1}{2}, - \frac {1}{2}, - \frac {1}{2}\right) \right\rangle = \frac {1}{2} \cdot \frac {1}{2} + \frac {1}{2} \cdot \frac {1}{2} + \frac {1}{2} \cdot (- \frac {1}{2}) + \frac {1}{2} \cdot (- \frac {1}{2}) = 0.
$$

类似地，上述列表中任意两个不同向量的内积也等于 0。

因此上述列表是标准正交的。因为我们在四维向量空间 $\mathbf { F } ^ { 4 }$ 中有一个长度为四的标准正交列表，所以该列表是 $\mathbf { F } ^ { 4 }$ 的标准正交基（由 6.28）。

一般地，给定 V 的一个基 $e _ { 1 } , \ldots , e _ { n }$ 和一个向量 $\nu \in V ,$，我们知道存在标量 $a _ { 1 } , \dotsc , a _ { n } \in \mathbf { F }$ 的某种选取使得

$$
v = a _ {1} e _ {1} + \dots + a _ {n} e _ {n}.
$$

标准正交基的重要性主要源于下一个结果。

对于 V 的任意基，计算满足上述方程的数值 $a _ { 1 } , \ldots , a _ { n }$ 可能很困难。然而，下一个结果表明，对于标准正交基这很容易——只需取 $a _ { j } = \langle \nu , e _ { j } \rangle$

## 6.30 将向量写成标准正交基的线性组合

假设 $e _ { 1 } , \ldots , e _ { n }$ 是 V 的标准正交基且 $\nu \in V .$，则

$$
v = \langle v, e _ {1} \rangle e _ {1} + \dots + \langle v, e _ {n} \rangle e _ {n}
$$

且

$$
\| v \| ^ {2} = | \langle v, e _ {1} \rangle | ^ {2} + \dots + | \langle v, e _ {n} \rangle | ^ {2}.
$$

证明 因为 $e _ { 1 } , \ldots , e _ { n }$ 是 $V ,$ 的基，所以存在标量 $a _ { 1 } , \ldots , a _ { n }$ 使得

$$
v = a _ {1} e _ {1} + \dots + a _ {n} e _ {n}.
$$

因为 $e _ { 1 } , \ldots , e _ { n }$ 是标准正交的，所以用 $e _ { j }$ 与该等式两边作内积得到 $\langle \nu , e _ { j } \rangle = a _ { j }$。因此 6.30 中的第一个等式成立。

6.30 中的第二个等式由第一个等式和 6.25 立即推出。■

既然我们理解了标准正交基的用处，那么如何找到它们呢？例如，${ \mathcal { P } } _ { m } ( \mathbf { R } )$（其内积由 [ 1; 1] 上的积分给出 [见 6.4(c)]）是否有标准正交基？下一个结果将引出这些问题的答案。

```txt
丹麦数学家 Jørgen Gram（1850–1916）和德国数学家 Erhard Schmidt（1876–1959）推广了这一构造标准正交列表的算法。
```

下一个证明中使用的算法称为格拉姆-施密特过程。它给出了一种方法，将一个线性无关的列表转化为一个标准正交列表，且其张成与原列表的张成相同。

## 6.31 格拉姆-施密特过程

设 $\nu _ { 1 } , \ldots , \nu _ { m }$ 是 $V .$ 中的线性无关向量列表。令 $e _ { 1 } = \nu _ { 1 } / \| \nu _ { 1 } \|$。对 $j = 2 , \ldots , m$，通过下式归纳地定义 $e _ { j }$：

$$
e _ {j} = \frac {v _ {j} - \langle v _ {j} , e _ {1} \rangle e _ {1} - \cdots - \langle v _ {j} , e _ {j - 1} \rangle e _ {j - 1}}{\| v _ {j} - \langle v _ {j} , e _ {1} \rangle e _ {1} - \cdots - \langle v _ {j} , e _ {j - 1} \rangle e _ {j - 1} \|}.
$$

则 $e _ { 1 } , \ldots , e _ { m }$ 是 V 中的标准正交向量列表，使得

$$
\operatorname{span} (v _ {1}, \dots , v _ {j}) = \operatorname{span} (e _ {1}, \dots , e _ {j})
$$

对 $j = 1 , \ldots , m .$

证明 我们将对 j 用归纳法来证明所需结论成立。为了从 $j = 1$ 开始，注意 span $( \nu _ { 1 } ) = \operatorname { s p a n } ( e _ { 1 } )$，因为 $\nu _ { 1 }$ 是 $e _ { 1 }$ 的正倍数。

假设 $1 < j < m$ 并且我们已经验证了

## 6.32

$$
\operatorname{span} (v _ {1}, \dots , v _ {j - 1}) = \operatorname{span} (e _ {1}, \dots , e _ {j - 1}).
$$

注意 $\nu _ { j } \notin \operatorname { s p a n } ( \nu _ { 1 } , \dots , \nu _ { j - 1 } )$（因为 $\nu _ { 1 } , \ldots , \nu _ { m }$ 是线性无关的）。因此 $\nu _ { j } \notin \operatorname { s p a n } ( e _ { 1 } , . . . , e _ { j - 1 } )$。所以我们在 6.31 给出的 $e _ { j }$ 的定义中没有除以 0。把一个向量除以它的范数会得到一个新的范数为 1 的向量；因此 $\| e _ { j } \| = 1$

令 $1 \le k < j$。则

$$
\begin{array}{r l} & {\langle e _ {j}, e _ {k} \rangle = \left\langle \frac {v _ {j} - \langle v _ {j} , e _ {1} \rangle e _ {1} - \cdots - \langle v _ {j} , e _ {j - 1} \rangle e _ {j - 1}}{\| v _ {j} - \langle v _ {j} , e _ {1} \rangle e _ {1} - \cdots - \langle v _ {j} , e _ {j - 1} \rangle e _ {j - 1} \|}, e _ {k} \right\rangle} \\ & {\qquad = \frac {\langle v _ {j} , e _ {k} \rangle - \langle v _ {j} , e _ {k} \rangle}{\| v _ {j} - \langle v _ {j} , e _ {1} \rangle e _ {1} - \cdots - \langle v _ {j} , e _ {j - 1} \rangle e _ {j - 1} \|}} \\ & {\qquad = 0.} \end{array}
$$

因此 $e _ { 1 } , \ldots , e _ { j }$ 是一个标准正交列表。

由 6.31 给出的 $e _ { j }$ 的定义，我们看出 $\nu _ { j } \in \operatorname { s p a n } ( e _ { 1 } , . . . , e _ { j } )$ 把这个信息与 6.32 结合起来就表明

$$
\operatorname{span} \left(v _ {1}, \dots , v _ {j}\right) \subset \operatorname{span} \left(e _ {1}, \dots , e _ {j}\right).
$$

上面两个列表都是线性无关的（$\nu \mathbf { \bar { s } }$ 由假设，$e \mathrm { { : } } \mathrm { { s } }$ 由标准正交性和 6.26）。因此上面两个子空间的维数都是 $j$，从而它们相等，完成了证明。

6.33 例 求 ${ \mathcal { P } } _ { 2 } ( \mathbf { R } )$ 的一个标准正交基，其中内积由 $\begin{array} { r } { \langle p , q \rangle = \int _ { - 1 } ^ { 1 } p ( x ) q ( x ) d x } \end{array}$ 给出

解 我们将对基 $1 , x , x ^ { 2 }$ 应用格拉姆-施密特过程（6.31）

首先，在这个内积下我们有

$$
\| 1 \| ^ {2} = \int_ {- 1} ^ {1} 1 ^ {2} d x = 2.
$$

因此 $\| 1 \| = { \sqrt { 2 } }$，从而 $e _ { 1 } = { \sqrt { \frac { 1 } { 2 } } } ,$

现在 $e _ { 2 }$ 的表达式中的分子是

$$
x - \langle x, e _ {1} \rangle e _ {1} = x - \left(\int_ {- 1} ^ {1} x \sqrt {\frac {1}{2}} d x\right) \sqrt {\frac {1}{2}} = x.
$$

我们有

$$
\| x \| ^ {2} = \int_ {- 1} ^ {1} x ^ {2} d x = \frac {2}{3}.
$$

因此 $\left\| x \right\| = { \sqrt { \frac { 2 } { 3 } } }$，从而 $e _ { 2 } = { \sqrt { \frac { 3 } { 2 } } } x$

现在 $e _ { 3 }$ 的表达式中的分子是

$$
\begin{array}{l} x ^ {2} - \langle x ^ {2}, e _ {1} \rangle e _ {1} - \langle x ^ {2}, e _ {2} \rangle e _ {2} \\ = x ^ {2} - \left(\int_ {- 1} ^ {1} x ^ {2} \sqrt {\frac {1}{2}} d x\right) \sqrt {\frac {1}{2}} - \left(\int_ {- 1} ^ {1} x ^ {2} \sqrt {\frac {3}{2}} x d x\right) \sqrt {\frac {3}{2}} x \\ = x ^ {2} - \frac {1}{3}. \end{array}
$$

我们有

$$
\| x ^ {2} - \frac {1}{3} \| ^ {2} = \int_ {- 1} ^ {1} \left(x ^ {4} - \frac {2}{3} x ^ {2} + \frac {1}{9}\right) d x = \frac {8}{4 5}.
$$

因此 $\textstyle \| x ^ { 2 } - { \frac { 1 } { 3 } } \| = { \sqrt { \frac { 8 } { 4 5 } } }$，从而 $e _ { 3 } = { \sqrt { \frac { 4 5 } { 8 } } } ( x ^ { 2 } - { \textstyle { \frac { 1 } { 3 } } } )$

因此

$$
\sqrt {\frac {1}{2}}, \sqrt {\frac {3}{2}} x, \sqrt {\frac {4 5}{8}} \left(x ^ {2} - \frac {1}{3}\right)
$$

是 ${ \mathcal { P } } _ { 2 } ( \mathbf { R } )$ 中长度为 3 的标准正交列表。因此，由 6.28，这个标准正交列表是 $\mathcal { P } _ { 2 } ( \mathbf { R } )$ 的标准正交基。

现在我们可以回答关于标准正交基存在性的问题了。

## 6.34 标准正交基的存在性

每个有限维内积空间都有标准正交基。

证明 假设 V 是有限维的。选取 V 的一个基。对它应用格拉姆-施密特过程（6.31），得到一个长度为 dim V 的标准正交列表。由 6.28，这个标准正交列表是 V 的标准正交基。

有时我们不仅需要知道标准正交基存在，还需要知道每个标准正交列表都可以扩充为标准正交基。在下一个推论中，格拉姆-施密特过程表明这样的扩充总是可能的。

## 6.35 标准正交列表扩充为标准正交基

假设 V 是有限维的。那么 V 中每个标准正交向量列表都可以扩充为 V 的标准正交基。

证明 假设 $e _ { 1 } , \ldots , e _ { m }$ 是 V 中的标准正交向量列表。那么 $e _ { 1 } , \ldots , e _ { m }$ 是线性无关的（由 6.26）。因此，这个列表可以扩充为 V 的一个基 $e _ { 1 } , \ldots , e _ { m } , \nu _ { 1 } , \ldots , \nu _ { n }$（见 2.33）。现在对 $e _ { 1 } , \ldots , e _ { m } , \nu _ { 1 } , \ldots , \nu _ { n }$ 应用格拉姆-施密特过程（6.31），得到一个标准正交列表

## 6.36

$$
e _ {1}, \ldots , e _ {m}, f _ {1}, \ldots , f _ {n};
$$

这里格拉姆-施密特过程给出的公式使前 m 个向量保持不变，因为它们已经是标准正交的。由 6.28，上面的列表是 V 的一个标准正交基。

回忆一下，如果一个矩阵对角线以下的所有元素都等于 0，则称该矩阵为上三角的。换句话说，上三角矩阵看起来像这样：

$$
\left( \begin{array}{c c c} * & & * \\ & \ddots & \\ 0 & & * \end{array} \right),
$$

其中上面矩阵中的 0 表示对角线以下的所有元素都等于 0，星号用来表示对角线上及对角线以上的元素。

在上一章中我们证明了，如果 V 是有限维复向量空间，那么对于 V 上的每个算子，都存在一个基，使得该算子关于这个基的矩阵是上三角的（见 5.27）。既然我们现在处理的是内积空间，我们想知道是否存在一个标准正交基，使得算子关于这个基的矩阵是上三角的。

下一个结果表明，存在一个基使得 T 关于它的矩阵是上三角的，就蕴含存在一个具有此性质的标准正交基。这个结果在实向量空间和复向量空间上都成立（尽管在实向量空间上，假设只对某些算子成立）。

## 6.37 关于标准正交基的上三角矩阵

假设 $T \in { \mathcal { L } } ( V )$。如果 T 关于 V 的某个基有上三角矩阵，那么 T 关于 V 的某个标准正交基有上三角矩阵。

证明 假设 T 关于 V 的某个基 $\nu _ { 1 } , \ldots , \nu _ { n }$ 有上三角矩阵。于是对每个 $j =$ $1 , \ldots , n$，span $( \nu _ { 1 } , \ldots , \nu _ { j } )$ 在 T 下不变（见 5.26）。

对 $\nu _ { 1 } , \ldots , \nu _ { n }$ 应用格拉姆-施密特过程，得到 V 的标准正交基 $e _ { 1 } , \ldots , e _ { n }$。因为对每个 j 有

$$
\operatorname{span} (e _ {1}, \dots , e _ {j}) = \operatorname{span} (v _ {1}, \dots , v _ {j})
$$

（见 6.31），我们断定对每个 $j = 1 , \dotsc , n$，span $( e _ { 1 } , \dots , e _ { j } )$ 在 T 下不变。因此，由 5.26，T 关于标准正交基 $e _ { 1 } , \ldots , e _ { n }$ 有上三角矩阵。■

德国数学家 Issai Schur（1875–1941）于 1909 年发表了下一个结果的第一个证明。

下一个结果是上述结果的一个重要应用。

## 6.38 舒尔定理

假设 V 是有限维复向量空间且 $T \in { \mathcal { L } } ( V )$。那么 T 关于 V 的某个标准正交基有上三角矩阵。

证明 回忆 T 关于 V 的某个基有上三角矩阵（见 5.27）。现在应用 6.37。■

## 内积空间上的线性泛函

因为到标量域 F 的线性映射起着特殊作用，我们在 3.F 节中为它们定义了一个专门的名称。如果你跳过了 3.F 节，下面重复该定义。

## 6.39 定义 线性泛函

V 上的线性泛函是从 V 到 F 的线性映射。换言之，线性泛函是对偶空间 $\mathcal { L } ( V , \mathbf { F } )$ 中的元素。

6.40 例 由

$$
\varphi (z _ {1}, z _ {2}, z _ {3}) = 2 z _ {1} - 5 z _ {2} + z _ {3}
$$

定义的函数 $\varphi : \mathbf { F } ^ { 3 }  \mathbf { F }$ 是 $\mathbf { F } ^ { 3 }$ 上的线性泛函。我们可以把该线性泛函写成如下形式：

$$
\varphi (z) = \langle z, u \rangle
$$

对每个 $z \in \mathbf { F } ^ { 3 }$ 成立，其中 $u = ( 2 , - 5 , 1 )$

6.41 例 由

$$
\varphi (p) = \int_ {- 1} ^ {1} p (t) (\cos (\pi t)) d t
$$

定义的函数 $\varphi \colon { \mathcal { P } } _ { 2 } ( \mathbf { R } )  \mathbf { R }$ 是 $\mathcal { P } _ { 2 } ( \mathbf { R } )$ 上的线性泛函（这里 $\mathcal { P } _ { 2 } ( \mathbf { R } )$ 上的内积是先作乘法再在 [ 1; 1] 上积分；见 6.33）。并不显然存在 $u \in \mathscr { P } _ { 2 } ( \mathbf { R } )$ 使得

$$
\varphi (p) = \langle p, u \rangle
$$

对每个 $p \in \mathcal { P } _ { 2 } ( \mathbf { R } )$ 成立［我们不能取 $u ( t ) = \cos ( \pi t )$，因为该函数不是 $\mathcal { P } _ { 2 } ( \mathbf { R } ) ]$ 的元素］。

若 $u \in V ,$，则把 v 映到 $\langle \nu , u \rangle$ 的映射是 $V .$ 上的线性泛函。下一个结果表明 V 上的每个线性泛函都具有这种形式。上面的例 6.41 说明了下一个结果的力量，因为对于该例中的线性泛函，并没有明显的 u 的候选者。

下一个结果以匈牙利数学家 Frigyes Riesz（1880–1956）的名字命名，他在二十世纪初证明的几个结果与下面的结果非常相似。

## 6.42 Riesz 表示定理

假设 $\varphi$ 是 V 上的线性泛函，且 V 是有限维的。则存在唯一的向量 $u \in V$，使得

$$
\varphi (v) = \langle v, u \rangle
$$

对每个 $\nu \in V .$ 成立。

证明 首先我们证明存在向量 $u \in V$，使得对每个 $\varphi ( \nu ) = \langle \nu , u \rangle$ 都有 $\nu \in V .$。设 $e _ { 1 } , \ldots , e _ { n }$ 是 V 的标准正交基。则

$$
\begin{array}{r l} \varphi (v) & = \varphi (\langle v, e _ {1} \rangle e _ {1} + \dots + \langle v, e _ {n} \rangle e _ {n}) \\ & = \langle v, e _ {1} \rangle \varphi (e _ {1}) + \dots + \langle v, e _ {n} \rangle \varphi (e _ {n}) \\ & = \langle v, \overline {{\varphi (e _ {1})}} e _ {1} + \dots + \overline {{\varphi (e _ {n})}} e _ {n} \rangle \end{array}
$$

对每个 $\nu \in V ,$ 成立，其中第一个等号来自 6.30。因此令

6.43

$$
u = \overline {{\varphi (e _ {1})}} e _ {1} + \dots + \overline {{\varphi (e _ {n})}} e _ {n},
$$

则对每个 $\varphi ( \nu ) = \langle \nu , u \rangle$ 都有 $\nu \in V ,$，正如所要求的那样。

现在我们证明只有一个向量 $u ~ \in ~ V$ 具有所要求的性质。假设 $u _ { 1 } , u _ { 2 } \in V$ 满足

$$
\varphi (v) = \langle v, u _ {1} \rangle = \langle v, u _ {2} \rangle
$$

对每个 $\nu \in V .$ 成立。则

$$
0 = \langle v, u _ {1} \rangle - \langle v, u _ {2} \rangle = \langle v, u _ {1} - u _ {2} \rangle
$$

对每个 $\nu \in V .$ 成立。取 $\nu = u _ { 1 } - u _ { 2 }$ 可得 $u _ { 1 } - u _ { 2 } = 0$。换言之，$u _ { 1 } = u _ { 2 }$，这就完成了该结论唯一性部分的证明。■

6.44 例 求 $u \in \mathscr { P } _ { 2 } ( \mathbf { R } )$，使得

$$
\int_ {- 1} ^ {1} p (t) (\cos (\pi t)) d t = \int_ {- 1} ^ {1} p (t) u (t) d t
$$

对每个 $p \in \mathcal { P } _ { 2 } ( \mathbf { R } )$

解 令 $\begin{array} { r } { \varphi ( p ) = \int _ { - 1 } ^ { 1 } p ( t ) \big ( \cos ( \pi t ) \big ) \ d t } \end{array}$ dt。应用上面 R 中的公式 6.43 的证明，并使用例 6.33 中的标准正交基，我们有

$$
\begin{array}{l} u (x) = \Big (\int_ {- 1} ^ {1} \sqrt {\frac {1}{2}} \big (\cos (\pi t) \big)   d t \Big) \sqrt {\frac {1}{2}} + \Big (\int_ {- 1} ^ {1} \sqrt {\frac {3}{2}} t \big (\cos (\pi t) \big)   d t \Big) \sqrt {\frac {3}{2}} x \\ \qquad + \Big (\int_ {- 1} ^ {1} \sqrt {\frac {4 5}{8}} \big (t ^ {2} - \frac {1}{3} \big) \big (\cos (\pi t) \big)   d t \Big) \sqrt {\frac {4 5}{8}} \big (x ^ {2} - \frac {1}{3} \big). \end{array}
$$

一点微积分计算表明

$$
u (x) = - \frac {4 5}{2 \pi^ {2}} \bigl (x ^ {2} - \frac {1}{3} \bigr).
$$

假设 V 是有限维的，且 $\varphi$ 是 V 上的线性泛函。那么 6.43 给出了满足对所有 $\nu \in V .$ 都有 $\varphi ( \nu ) = \langle \nu , u \rangle$ 的向量 u 的公式。具体地，我们有

$$
u = \overline {{\varphi (e _ {1})}} e _ {1} + \dots + \overline {{\varphi (e _ {n})}} e _ {n}.
$$

上述方程的右侧似乎既依赖于标准正交基 $e _ { 1 } , \ldots , e _ { n }$，也依赖于 $\varphi$。然而，6.42 告诉我们 u 由 $\varphi$ 唯一确定。因此，无论选择 $V$ 的哪个标准正交基 $e _ { 1 } , \ldots , e _ { n }$，上述方程的右侧都是相同的。

## 习题 6.B

1 (a) 假设 $\theta \in \textbf { R }$。证明 $( \cos \theta , \sin \theta ) , ( - \sin \theta , \cos \theta )$ 和 .cos θ; sin $\theta ) , ( \sin \theta , - \cos \theta )$ 是 ${ \bf R } ^ { 2 }$ 的标准正交基

(b) 证明 ${ \bf R } ^ { 2 }$ 的每个标准正交基都具有 (a) 中两种可能性之一所给出的形式。

2 设 $e _ { 1 } , \ldots , e _ { m }$ 是 V 中的标准正交向量列表。令 $\nu \in V .$ 证明

$$
\left\| v \right\| ^ {2} = | \langle v, e _ {1} \rangle | ^ {2} + \dots + | \langle v, e _ {m} \rangle | ^ {2}
$$

当且仅当 $\nu \in \operatorname { s p a n } ( e _ { 1 } , \ldots , e _ { m } )$

3 设 $T \in \mathcal { L } ( { \bf R } ^ { 3 } )$ 关于基 $( 1 , 0 , 0 ) , ( 1 , 1 , 1 ) , ( 1 , 1 , 2 )$ 具有上三角矩阵。求 ${ \mathbf { R } } ^ { 3 }$ 的一个标准正交基（使用 $\mathbf { R } ^ { 3 } )$ 上的通常内积，关于该内积 $T$ 具有上三角矩阵。

4 设 n 是正整数。证明

$$
\frac {1}{\sqrt {2 \pi}}, \frac {\cos x}{\sqrt {\pi}}, \frac {\cos 2 x}{\sqrt {\pi}}, \dots , \frac {\cos n x}{\sqrt {\pi}}, \frac {\sin x}{\sqrt {\pi}}, \frac {\sin 2 x}{\sqrt {\pi}}, \dots , \frac {\sin n x}{\sqrt {\pi}}
$$

是 $C \left[ - \pi , \pi \right]$ 中的标准正交向量列表，其中 $C \left[ - \pi , \pi \right]$ 是 $[ - \pi , \pi ]$ 上的连续实值函数构成的向量空间，其内积为

$$
\langle f, g \rangle = \int_ {- \pi} ^ {\pi} f (x) g (x) d x.
$$

[上面的标准正交列表常用于对潮汐等周期现象建模。]

在 ${ \mathcal { P } } _ { 2 } ( \mathbf { R } )$ 上，考虑由下式给出的内积

$$
\langle p, q \rangle = \int_ {0} ^ {1} p (x) q (x) d x.
$$

对基 1；$x , x ^ { 2 }$ 应用格拉姆-施密特过程，以生成 $\mathcal { P } _ { 2 } ( \mathbf { R } )$ 的标准正交基

求 ${ \mathcal { P } } _ { 2 } ( \mathbf { R } )$ 的一组标准正交基（内积如习题 5 所定义），使得微分算子（在 ${ \mathcal { P } } _ { 2 } ( \mathbf { R } )$ 上把 p 映到 $p ^ { \prime } )$ 的算子）关于这组基有上三角矩阵。

求一个多项式 $q \in \mathcal { P } _ { 2 } ( { \bf R } )$，使得

$$
p \left(\frac {1}{2}\right) = \int_ {0} ^ {1} p (x) q (x) d x
$$

对每个 $p \in \mathcal { P } _ { 2 } ( \mathbf { R } )$ 成立。

8 求一个多项式 $q \in \mathcal { P } _ { 2 } ( { \bf R } )$，使得

$$
\int_ {0} ^ {1} p (x) (\cos \pi x) d x = \int_ {0} ^ {1} p (x) q (x) d x
$$

对每个 $p \in \mathcal { P } _ { 2 } ( \mathbf { R } )$ 成立。

9 如果把格拉姆–施密特过程应用于一个不是线性无关的向量列表，会发生什么？

设 V 是实内积空间，且 $\nu _ { 1 } , \ldots , \nu _ { m }$ 是 V 中一个线性无关的向量列表。证明 V 中恰好存在 $2 ^ { m }$ 个标准正交列表 $e _ { 1 } , \ldots , e _ { m }$，使得

$$
\operatorname{span} (v _ {1}, \dots , v _ {j}) = \operatorname{span} (e _ {1}, \dots , e _ {j})
$$

对所有 $j \in \{ 1 , \dotsc , m \}$ 成立。

设 $\langle \cdot , \cdot \rangle _ { 1 }$ 和 $\langle \cdot , \cdot \rangle _ { 2 }$ 是 V 上的内积，使得 $\left. \nu , w \right. _ { 1 } = 0$ 当且仅当 $\langle \nu , w \rangle _ { 2 } = 0$。证明存在正数 c，使得 $\langle \nu , w \rangle _ { 1 } = c \langle \nu , w \rangle _ { 2 }$ 对每个 $\nu , w \in V .$ 成立。

设 $\langle \cdot , \cdot \rangle _ { 1 } , \langle \cdot , \cdot \rangle _ { 2 }$ 是 V 上的内积，其对应的范数分别为 $\| \cdot \| _ { 1 }$ 和 $\| \cdot \| _ { 2 }$。证明存在正数 c，使得

$$
\| v \| _ {1} \leq c \| v \| _ {2}
$$

对每个 $\nu \in V .$ 成立。

设 $\nu _ { 1 } , \ldots , \nu _ { m }$ 是 V 中的线性无关列表。证明存在 $w \in V$，使得对所有 $j \in \{ 1 , \dotsc , m \}$ 都有 $\langle w , \nu _ { j } \rangle > 0$。

设 $e _ { 1 } , \ldots , e _ { n }$ 是 V 的标准正交基，且 $\nu _ { 1 } , \ldots , \nu _ { n }$ 是 V 中的向量，使得对每个 j 都有

$$
\left\| e _ {j} - v _ {j} \right\| <   \frac {1}{\sqrt {n}}
$$

证明 $\nu _ { 1 } , \ldots , \nu _ { n }$ 是 $V .$ 的基。

设 $C _ { \mathbf { R } } ( [ - 1 , 1 ] )$ 是区间 $[ - 1 , 1 ]$ 上连续实值函数构成的向量空间，其内积由

$$
\langle f, g \rangle = \int_ {- 1} ^ {1} f (x) g (x) d x
$$

给出，其中 $f , g \in C _ { \mathbf { R } } ( [ - 1 , 1 ] )$。设 $\varphi$ 是 $C _ { \mathbf { R } } ( [ - 1 , 1 ] )$ 上的线性泛函，定义为 $\varphi ( f ) = f ( 0 )$。证明不存在 $g \in C _ { \mathbf { R } } ( [ - 1 , 1 ] )$ 使得

$$
\varphi (f) = \langle f, g \rangle
$$

对每个 $f \in C _ { \mathbf { R } } ( [ - 1 , 1 ] )$ 成立。

[上面的习题表明，Riesz Representation Theorem $_ { ( 6 . 4 2 ) }$ 在不附加关于 V 和 ' 的额外假设时，对无限维向量空间不成立。]

假设 $\mathbf { F } = \mathbf { C } , V$ 是有限维的，$T \in { \mathcal { L } } ( V )$，$T$ 的所有特征值的绝对值都小于 1，且 $\epsilon > 0$。证明存在正整数 m，使得对每个 $\nu \in V .$ 都有 $\| T ^ { m } \nu \| \leq \epsilon \| \nu \|$

17 对 $u \in V ,$，令 ˆu 表示 V 上由下式定义的线性泛函

$$
(\Phi u) (v) = \langle v, u \rangle
$$

其中 $\nu \in V .$

(a) 证明：若 F 为 R，则 ˆ 是从 V 到 $V ^ { \prime } .$ 的线性映射（回忆 3.F 节中 $V ^ { \prime } = \mathcal { L } ( V , \mathbf { F } )$，且 $V ^ { \prime }$ 称为 V 的对偶空间。）

(b) 证明：若 F = C 且 $V \neq \{ 0 \}$，则 ˆ 不是线性映射。

(c) 证明 ˆ 是单射的。

(d) 假设 $\mathbf { F } = \mathbf { R }$ 且 V 是有限维的。利用 (a) 和 (c) 以及维数计数论证（但不使用 6.42）证明 ˆ 是从 V 到 $V ^ { \prime } .$ 的同构。

[(d) 部分给出了当 $\mathbf { F } = \mathbf { R }$ 时 Riesz 表示定理（6.42）的另一种证明。(d) 部分还给出了从有限维实内积空间到其对偶空间的一个自然同构（即不依赖于基的选择的同构）。]

## 6.C 正交补与极小化问题

## 正交补

## 6.45 定义 正交补，$U ^ { \perp }$

若 U 是 V 的子集，则 U 的正交补，记作 $U ^ { \perp }$，是 V 中与 U 中每个向量都正交的所有向量构成的集合：

$$
U ^ {\perp} = \{v \in V: \langle v, u \rangle = 0 \text {   for   every   } u \in U \}.
$$

例如，如果 U 是 $\mathbf { R } ^ { 3 }$ 中的一条直线，那么 $U ^ { \perp }$ 是包含原点且垂直于 U 的平面。如果 U 是 ${ \mathbf { R } } ^ { 3 }$ 中的一个平面，那么 $U ^ { \perp }$ 是包含原点且垂直于 U 的直线。

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
6.46 正交补的基本性质
(a) 如果 U 是 V 的子集，那么 $U^{\perp}$ 是 V 的子空间。
(b) $\{0\}^{\perp}=V.$
(c) $V^{\perp}=\{0\}.$
(d) 如果 U 是 V 的子集，那么 $U\cap U^{\perp}\subset\{0\}.$
(e) 如果 U 和 W 是 V 的子集且 $U\subset W$，那么 $W^{\perp}\subset U^{\perp}$。
</div>

证明

(a) 假设 U 是 V 的子集。那么对每个 $u \in U$ 都有 $\langle 0 , u \rangle = 0$；因此 $0 \in U ^ { \perp }$

假设 v，$w \in U ^ { \perp }$。如果 $u \in U ,$，那么

$$
\langle v + w, u \rangle = \langle v, u \rangle + \langle w, u \rangle = 0 + 0 = 0.
$$

因此 $\nu + w \in U ^ { \perp }$。换言之，$U ^ { \perp }$ 对加法封闭。

类似地，假设 $\lambda \in \mathbf { F }$ 且 $\nu \in U ^ { \perp }$。如果 $u \in U ,$，那么

$$
\langle \lambda v, u \rangle = \lambda \langle v, u \rangle = \lambda \cdot 0 = 0.
$$

因此 $\lambda \nu \in U ^ { \perp }$。换言之，$U ^ { \perp }$ 对标量乘法封闭。因此 $U ^ { \perp }$ 是 V 的子空间。

(b) 假设 $\nu \in V .$。那么 $\left. \nu , 0 \right. = 0$，这意味着 $\nu \in \{ 0 \} ^ { \perp }$。因此 $\{ 0 \} ^ { \perp } = V .$

(c) 假设 $\nu \in V ^ { \perp }$。那么 $\langle \nu , \nu \rangle = 0$，这意味着 $\nu = 0$。因此 $V ^ { \perp } = \{ 0 \}$

(d) 假设 U 是 V 的子集且 $\nu \in U \cap U ^ { \perp }$。那么 $\langle \nu , \nu \rangle = 0$，这意味着 $\nu = 0$。因此 $U \cap U ^ { \bot } \subset \{ 0 \}$

(e) 假设 U 和 W 是 V 的子集且 $U \subset W .$。假设 $\nu \in W ^ { \perp }$。那么对每个 $u \in W ,$ 都有 $\langle \nu , u \rangle = 0$，这意味着对每个 $u \in U .$ 都有 $\langle \nu , u \rangle = 0$。因此 $\nu \in U ^ { \perp }$。于是 $W ^ { \perp } \subset U ^ { \perp }$ 厂

回忆一下，如果 U、W 是 V 的子空间，那么 V 是 U 与 W 的直和（记作 $V = U \oplus W )$），如果 V 的每个元素都能以唯一的方式写成一个 U 中的向量加上一个 W 中的向量（见 1.40）。

下一个结果表明，V 的每个有限维子空间都会引出 V 的一个自然的直和分解。

## 6.47 子空间与其正交补的直和

假设 U 是 V 的有限维子空间。那么

$$
V = U \oplus U ^ {\perp}.
$$

证明 首先我们将证明

6.48

$$
V = U + U ^ {\perp}.
$$

为此，假设 $\nu \in V .$。设 $e _ { 1 } , \ldots , e _ { m }$ 是 U 的一个标准正交基。显然

$$
v = \underbrace {\langle v , e _ {1} \rangle e _ {1} + \cdots + \langle v , e _ {m} \rangle e _ {m}} _ {u} + \underbrace {v - \langle v , e _ {1} \rangle e _ {1} - \cdots - \langle v , e _ {m} \rangle e _ {m}} _ {w}.
$$

令 u 和 w 如上式所定义。显然 $u \in U .$。因为 $e _ { 1 } , \ldots , e _ { m }$ 是标准正交列表，所以对每个 $j = 1 , \dots$；m 我们有

$$
\begin{array}{c} \langle w, e _ {j} \rangle = \langle v, e _ {j} \rangle - \langle v, e _ {j} \rangle \\ = 0. \end{array}
$$

因此，w 与 span $( e _ { 1 } , \ldots , e _ { m } )$ 中的每个向量都正交。换言之，$w \in U ^ { \perp }$。于是我们已写出 $\nu = u + w .$，其中 $u \in U$ 且 $w \in U ^ { \perp }$，从而完成了 6.48 的证明。

由 6.46(d)，我们知道 $U \cap U ^ { \bot } = \{ 0 \}$。结合 6.48，这意味着 $V = U \oplus U ^ { \perp }$（见 1.45）。

现在我们可以看到如何由 dim U 计算 dim $U ^ { \perp }$。

## 6.50 正交补的维数

假设 V 是有限维的，且 U 是 V 的子空间。那么

$$
\dim U ^ {\perp} = \dim V - \dim U.
$$

证明 dim $U ^ { \perp }$ 的公式立即由 6.47 和 3.78 得出。

下一个结果是 6.47 的一个重要推论。

## 6.51 正交补的正交补

假设 U 是 V 的有限维子空间。那么

$$
U = (U ^ {\perp}) ^ {\perp}.
$$

证明 首先我们将证明

## 6.52

$$
U \subset (U ^ {\perp}) ^ {\perp}.
$$

为此，假设 $u \in U .$。那么对每个 $\nu \in U ^ { \perp }$，有 $\langle u , \nu \rangle = 0$（由 $U ^ { \perp } )$ 的定义）。因为 u 与 $U ^ { \perp }$ 中的每个向量都正交，所以有 $u \in ( U ^ { \perp } ) ^ { \perp }$，从而完成了 6.52 的证明。

为了证明另一个方向的包含关系，假设 $\nu \in ( U ^ { \perp } ) ^ { \perp }$ 。由 6.47，我们可以写成 $\nu = u + w .$ ，其中 $u \in U$ 且 w $\in \ U ^ { \perp }$ 。我们有 $\nu - u = w \in U ^ { \perp }$ 。因为 $\nu \in ( U ^ { \perp } ) ^ { \perp }$ 且 $u \in ( U ^ { \perp } ) ^ { \perp }$ （由 6.52），我们有 $\nu - u \in ( U ^ { \perp } ) ^ { \perp }$ 。因此 $\nu - u \in U ^ { \perp } \cap ( U ^ { \perp } ) ^ { \perp }$ ，这意味着 $\nu - u$ 与自身正交，这意味着 $\nu - u = 0$ ，这意味着 $\nu = u$ ，这意味着 $\nu \in U$ 。因此 $( U ^ { \bot } ) ^ { \bot } \subset U ,$ ，连同 6.52 一起完成了证明。

我们现在对 V 的每个有限维子空间定义一个算子 ${ \mathcal { P } } _ { U }$ 。

## 6.53 定义 正交投影，$P _ { U }$

假设 U 是 V 的有限维子空间。V 到 U 上的正交投影是如下定义的算子 $P U \in { \mathcal { L } } ( V )$ ：对于 $\nu \in V ,$ ，写成 $\nu = u + w$ ，其中 $u \in U$ 且 $w \in U ^ { \perp }$ 。则 $P _ { U } \nu = u$

由 6.47 给出的直和分解 $V = U \oplus U ^ { \perp }$ 表明，每个 $\nu \in V$ 都可以唯一地写成 $\nu = u + w$ 的形式，其中 $u \in U$ 且 $w \in U ^ { \perp }$ 。因此 $P _ { U } \nu$ 是良定义的。

6.54 例 假设 $x \in V$ 其中 $x \neq 0$ 且 $U = \operatorname { s p a n } ( x )$ 。证明

$$
P _ {U} v = \frac {\langle v , x \rangle}{\| x \| ^ {2}} x
$$

对每个 $\nu \in V .$

解 假设 $\nu \in V .$ 则

$$
v = \frac {\langle v , x \rangle}{\| x \| ^ {2}} x + \Big (v - \frac {\langle v , x \rangle}{\| x \| ^ {2}} x \Big),
$$

其中右侧第一项在 span.x/ 中（因而在 U 中），右侧第二项与 x 正交（因而在 $U ^ { \perp } )$ 中）。因此 $P _ { U } \nu$ 等于右侧第一项，正如所愿。

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
6.55 正交投影的性质 $P_{U}$

假设 U 是 V 的有限维子空间，且 $v \in V$。则

(a) $P_{U} \in \mathcal{L}(V)$；

(b) 对每个 $u \in U$，$P_{U}u = u$；

(c) 对每个 $w \in U^{\perp}$，$P_{U}w = 0$；

(d) 值域 $P_{U} = U$；

(e) 零空间 $P_{U} = U^{\perp}$；

(f) $v - P_{U}v \in U^{\perp}$；

(g) $P_{U}^{2} = P_{U}$；

(h) $\|P_{U}v\| \leq \|v\|$；

(i) 对 U 的每个标准正交基 $e_{1}, \ldots, e_{m}$，

$P_{U}v = \langle v, e_{1} \rangle e_{1} + \cdots + \langle v, e_{m} \rangle e_{m}$。
</div>

证明

(a) 为证明 $P _ { U }$ 是 V 上的线性映射，假设 $\nu _ { 1 } , \nu _ { 2 } \in V .$。写

$$
v _ {1} = u _ {1} + w _ {1} \quad \text { and } \quad v _ {2} = u _ {2} + w _ {2}
$$

其中 $u _ { 1 } , u _ { 2 } \in U$ 且 $w _ { 1 } , w _ { 2 } \in U ^ { \perp }$。于是 $P _ { U } \nu _ { 1 } = u _ { 1 }$ 且 $P _ { U } \nu _ { 2 } = u _ { 2 }$。现在

$$
v _ {1} + v _ {2} = (u _ {1} + u _ {2}) + (w _ {1} + w _ {2}),
$$

其中 $u _ { 1 } + u _ { 2 } \in U$ 且 $w _ { 1 } + w _ { 2 } \in U ^ { \perp }$。因此

$$
P _ {U} (v _ {1} + v _ {2}) = u _ {1} + u _ {2} = P _ {U} v _ {1} + P _ {U} v _ {2}.
$$

类似地，假设 $\lambda \in \mathbf { F }$。等式 $\nu = u + w$（其中 $u \in U$ 且 $w \in U ^ { \perp }$）蕴含 $\lambda \nu = \lambda u + \lambda w$（其中 $\lambda u \in U$ 且 $\lambda w \in U ^ { \perp }$）。因此 $P _ { U } ( \lambda \nu ) = \lambda u = \lambda P _ { U } \nu .$

因此，$P _ { U }$ 是从 V 到 V 的线性映射。

(b) 假设 $u \in U .$。我们可以写成 $u = u + 0$，其中 $u \in U$ 且 $0 \in U ^ { \perp }$。因此 $P _ { U } u = u$

(c) 假设 $w \in U ^ { \perp }$。我们可以写成 $w = 0 + w$，其中 $0 \in U$ 且 $w \in U ^ { \perp }$。因此 $P _ { U } w = 0 .$

(d) $P _ { U }$ 的定义蕴含 range $P _ { U } \subset U .$。由 (b) 可得 $U \subset { \mathrm { r a n g e } } P { U } .$。因此 range $P _ { U } = U .$

(e) 由 (c) 可得 $U ^ { \perp } \subset \mathrm { n u l l } \ : P _ { U } .$。为证明另一方向的包含关系，注意若 v 属于 null $P _ { U }$，则由 $6 . 4 7$ 给出的分解必为 $\nu = 0 + \nu ,$，其中 $0 \in U$ 且 $\nu \in U ^ { \perp }$。因此 null $P _ { U } \subset U ^ { \perp }$

(f) 若 $\nu = u + w$，其中 $u \in U$ 且 $w \in U ^ { \perp }$，则

$$
v - P _ {U} v = v - u = w \in U ^ {\perp}.
$$

(g) $\operatorname { I f } \nu = u + w$，其中 $u \in U$ 且 $w \in U ^ { \perp }$，则

$$
(P _ {U} ^ {2}) v = P _ {U} (P _ {U} v) = P _ {U} u = u = P _ {U} v.
$$

(h) 若 $\nu = u + w$，其中 $u \in U$ 且 $w \in U ^ { \perp }$，则

$$
\| P _ {U} v \| ^ {2} = \| u \| ^ {2} \leq \| u \| ^ {2} + \| w \| ^ {2} = \| v \| ^ {2},
$$

其中最后一个等式来自勾股定理。

(i) $P _ { U } \nu$ 的公式由 6.47 的证明中的等式 6.49 得出。

## 极小化问题

这个极小化问题的解具有非凡的简洁性，这使得内积空间在纯数学之外有了许多重要的应用。

经常出现如下问题：给定 V 的子空间 U 和一点 $\nu \in V ,$，求一点 $u \in U$，使得 $\| \nu - u \|$ 尽可能小。下一个命题表明，这个极小化问题可通过取 $u = P _ { U } \nu .$ 来解决。

## 6.56 极小化到子空间的距离

设 U 是 $V , \nu \in V ,$ 的有限维子空间，且 $u \in U .$。则

$$
\left\| v - P _ {U} v \right\| \leq \left\| v - u \right\|.
$$

此外，上述不等式取等号当且仅当 $u = P _ { U } \nu .$。

证明 我们有

6.57

$$
\begin{array}{r l} & {\| v - P _ {U} v \| ^ {2} \leq \| v - P _ {U} v \| ^ {2} + \| P _ {U} v - u \| ^ {2}} \\ & {\qquad = \| (v - P _ {U} v) + (P _ {U} v - u) \| ^ {2}} \\ & {\qquad = \| v - u \| ^ {2},} \end{array}
$$

其中上面第一行成立是因为 $0 \leq \| P _ { U } \nu - u \| ^ { 2 }$，上面第二行来自勾股定理［它之所以适用，是因为由 6.55(f) 有 $\nu - P _ { U } \nu \in U ^ { \perp }$，且 $P _ { U ^ { \nu } } - u \in U ]$］，而上面第三行由简单代数运算成立。开平方即得所需不等式。

上述不等式取等号当且仅当 6.57 取等号，这当且仅当 $\| P _ { U } \nu - u \| = 0$，而这又当且仅当 $u = P _ { U } \nu _ { \ l }$。

![](/images/2145559af56b3096c2e9e47b46f017f5572c97e5890d348b6d411432054ed011.jpg)  
$P _ { U } \nu$ 是 U 中距离 v 最近的点。

最后一个结果常与公式 6.55(i) 结合使用，以计算极小化问题的显式解。

6.58 例 求一个实系数且次数至多为 5 的多项式 u，使其在区间 $[ - \pi , \pi ]$ 上尽可能好地逼近 sin x，其意义是

$$
\int_ {- \pi} ^ {\pi} | \sin x - u (x) | ^ {2} d x
$$

尽可能小。将此结果与泰勒级数近似进行比较。

解 设 $C _ { \mathbf { R } } [ - \pi , \pi ]$ 表示 $[ - \pi , \pi ]$ 上连续实值函数构成的实内积空间，其内积为

$$
\langle f, g \rangle = \int_ {- \pi} ^ {\pi} f (x) g (x) d x.\tag{6.59}
$$

设 $\nu \in C _ { \mathbf { R } } [ - \pi , \pi ]$ 为由 $\nu ( x ) = \sin x$ 定义的函数。令 U 表示 $C _ { \mathbf { R } } [ - \pi , \pi ]$ 中由实系数且次数至多为 5 的多项式构成的子空间。我们的问题现在可以重新表述如下：

求 $u \in U$ 使得 $\lVert \nu - u \rVert$ 尽可能小。

为了计算这个近似问题的解，首先对 $U ,$ 的基 $1 , x , x ^ { 2 } , x ^ { 3 } , x ^ { 4 } , x ^ { 5 }$ 应用格拉姆–施密特过程（使用

这里有一台能进行积分计算的计算机会有帮助。

由 6.59 给出的内积），产生 U 的一组标准正交基 $e _ { 1 } , e _ { 2 } , e _ { 3 } , e _ { 4 } , e _ { 5 } , e _ { 6 }$。然后，再次使用由 6.59 给出的内积，利用 6.55(i)（其中 $m = 6 )$）计算 $P _ { U } \nu$。进行这一计算表明，$P _ { U } \nu$ 是由下式定义的函数 u：

$$
u (x) = 0. 9 8 7 8 6 2 x - 0. 1 5 5 2 7 1 x ^ {3} + 0. 0 0 5 6 4 3 1 2 x ^ {5},\tag{6.60}
$$

其中精确答案中出现的 $\pi ^ { \prime } s$ 已被替换为良好的十进制近似值。

由 6.56，上述多项式 u 是在 $[ - \pi , \pi ]$ 上使用次数至多为 5 的多项式对 sin x 的最佳逼近（这里「最佳逼近」是指在最小化 $\begin{array} { r } { \int _ { - \pi } ^ { \pi } | \sin x - u ( x ) | ^ { 2 } d x ) } \end{array}$ 的意义下）。为了看出这个逼近有多好，下一幅图展示了 sin x 与由 6.60 给出的我们的逼近 $u ( x )$ 在区间 $[ - \pi , \pi ]$ 上的图像

![](/images/75b0be09ddc21b6a815a15f171999e0e8a1bfee8b7db05d6eb5e116fa4681b27.jpg)  
在 [ ; ] 上 sin x（蓝色）及其由 6.60 给出的逼近 u.x/（红色）的图像。

我们的逼近 6.60 如此精确，以至于两条图像几乎完全相同——我们的眼睛可能只看到一条图像！这里蓝色图像几乎恰好覆盖在红色图像之上。如果你在电子设备上查看此内容，请尝试放大上面的图片，尤其是在 3 或 −3 附近，以看到两条图像之间的微小间隙。

另一个著名的用 5 次多项式逼近 sin x 的方法由泰勒多项式给出

## 6.61

$$
x - \frac {x ^ {3}}{3 !} + \frac {x ^ {5}}{5 !}.
$$

为了看出这个逼近有多好，下一幅图展示了 sin x 与泰勒多项式 6.61 在区间 $[ - \pi , \pi ]$ 上的图像

![](/images/16352a2e2d7021d00d11ed3746d910f6eceeec96bcd36b284d7c17b9b3309142.jpg)  
在 $[ - \pi , \pi ]$ 上 sin x（蓝色）与泰勒多项式 6.61（红色）的图像。

对于接近 0 的 x，泰勒多项式是 sin x 的一个极佳近似。但上图表明，对于 $| x | > 2$，泰勒多项式并不那么精确，尤其是与 6.60 相比。例如，取 $x = 3$，我们的近似 6.60 对 sin 3 的估计误差约为 0.001，而泰勒级数 6.61 对 sin 3 的估计误差约为 0.4。因此，在 $x = 3$ 处，泰勒级数的误差是 6.60 所给误差的数百倍。线性代数帮助我们发现了 sin x 的一个近似，它改进了我们在微积分中学到的内容！

## 习题 6.C

1 设 $\nu _ { 1 } , \dots , \nu _ { m } \in V .$。证明

$$
\left. \left\{v _ {1}, \dots , v _ {m} \right\} ^ {\perp} = \left(\operatorname{span} \left(v _ {1}, \dots , v _ {m}\right)\right) ^ {\perp}. \right.
$$

2 设 U 是 V 的有限维子空间。证明 $U ^ { \perp } = \{ 0 \}$ 当且仅当 $U = V .$

[习题 $\cal { I } 4 ( a )$ 表明，若没有 U 是有限维的这一假设，上述结果不成立。]

3 设 U 是 V 的子空间，其基为 $u _ { 1 } , \ldots , u _ { m }$，且

$$
u _ {1}, \dots , u _ {m}, w _ {1}, \dots , w _ {n}
$$

是 V 的基。证明：若对上述 V 的基应用格拉姆-施密特过程，得到列表 $e _ { 1 } , \ldots , e _ { m } , f _ { 1 } , \ldots , f _ { n }$，则 $e _ { 1 } , \ldots , e _ { m }$ 是 U 的标准正交基，且 $f _ { 1 } , \ldots , f _ { n }$ 是 $U ^ { \perp }$ 的标准正交基。

4 设 U 是由

$$
U = \operatorname{span} \bigl ((1, 2, 3, - 4), (- 5, 4, 3, 2) \bigr).
$$

定义的 ${ \mathbf { R } } ^ { 4 }$ 的子空间。求 U 的一个标准正交基以及 $U ^ { \perp }$ 的一个标准正交基。

5 设 V 是有限维的，U 是 V 的子空间。证明 $P _ { U ^ { \perp } } = I - P _ { U } ,$，其中 I 是 V 上的恒等算子。

6 设 U 和 W 是 V 的有限维子空间。证明：$P _ { U } P _ { W } = 0$ 当且仅当对所有 $u \in U$ 和所有 $w \in W .$ 都有 $\langle u , w \rangle = 0$。

7 设 V 是有限维的，$P \in { \mathcal { L } } ( V )$ 满足 $P ^ { 2 } = P$，且零空间 P 中的每个向量都与值域 P 中的每个向量正交。证明存在 V 的子空间 U 使得 $P = P _ { U }$。

8 设 V 是有限维的，$P \in { \mathcal { L } } ( V )$ 满足 $P ^ { 2 } = P$，且对每个 $\nu \in V .$ 都有

$$
\| P v \| \leq \| v \|
$$

证明存在 V 的子空间 U 使得 $P = P _ { U }$。

9 设 $T \in { \mathcal { L } } ( V )$，U 是 V 的有限维子空间。证明：U 在 T 下不变当且仅当 $P _ { U } T P _ { U } = T P _ { U }$。

设 V 是有限维的，$T ~ \in ~ { \mathcal { L } } ( V )$，U 是 V 的子空间。证明：$U$ 和 $U ^ { \perp }$ 都在 T 下不变当且仅当 $P _ { U } T = T P _ { U }$。

11 在 ${ \mathbf { R } } ^ { 4 }$ 中，令

$$
U = \operatorname{span} \bigl ((1, 1, 0, 0), (1, 1, 1, 2) \bigr).
$$

求 $u \in U$ 使得 $\| u - ( 1 , 2 , 3 , 4 ) \|$ 尽可能小。

求 $p \in \mathcal { P } _ { 3 } ( \mathbf { R } )$ 使得 $p ( 0 ) = 0 , p ^ { \prime } ( 0 ) = 0$，且

$$
\int_ {0} ^ {1} | 2 + 3 x - p (x) | ^ {2} d x
$$

尽可能小。

求 $p \in \mathcal { P } _ { 5 } ( \mathbf { R } )$ 使得

$$
\int_ {- \pi} ^ {\pi} | \sin x - p (x) | ^ {2} d x
$$

尽可能小。

[多项式 6.60 是本题答案的一个极好近似，但这里要求你求出精确解，其中涉及 的幂。一台能进行符号积分的计算机将会很有用。]

设 $C _ { \mathbf { R } } ( [ - 1 , 1 ] )$ 是区间 [−1, 1] 上连续实值函数构成的向量空间，其内积由下式给出

$$
\langle f, g \rangle = \int_ {- 1} ^ {1} f (x) g (x) d x
$$

其中 $f , g \in C _ { \mathbf { R } } ( [ - 1 , 1 ] )$ 。设 U 是由下式定义的 $C _ { \mathbf { R } } ( [ - 1 , 1 ] )$ 的子空间

$$
U = \{f \in C _ {\mathbf {R}} ([ - 1, 1 ]): f (0) = 0 \}.
$$

(a) 证明 $U ^ { \perp } = \{ 0 \}$

(b) 证明在没有有限维假设的情况下，6.47 和 6.51 不成立。

![](/images/7c77ed70b37e80bfafb6051c3e3ca62a8b56d65ad4c502a508a4a5e928fb0508.jpg)

![](/images/da38ff7cdf5ec425d4d02f7edb5221fa944f9599e7bd70a6dbb4cd2169564528.jpg)  
艾萨克·牛顿（1642–1727），由英国诗人兼艺术家威廉·布莱克在这幅 1795 年的画作中所想象的形象。