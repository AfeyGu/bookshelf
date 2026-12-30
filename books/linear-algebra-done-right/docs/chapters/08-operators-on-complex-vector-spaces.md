# 第 8 章 复向量空间上的算子

在本章中，我们将更深入地研究算子的结构，主要关注复向量空间。内积对此材料没有帮助，因此我们回到有限维向量空间的一般情形。为避免一些平凡情形，我们假设 $V \neq \{ 0 \}$。因此本章的假设如下：

## 8.1 记号 F、V

F 表示 R 或 C。

- V 表示 F 上的有限维非零向量空间。

## 本章学习目标

广义特征向量与广义特征空间

特征多项式与凯莱-哈密顿定理

算子的分解

极小多项式

若尔当形

## 8.A 广义特征向量与幂零算子

## 算子幂的零空间

我们以研究算子幂的零空间开始本章。

## 8.2 递增零空间序列

假设 $T \in { \mathcal { L } } ( V )$。则

$$
\{0 \} = \text { null } T ^ {0} \subset \text { null } T ^ {1} \subset \dots \subset \text { null } T ^ {k} \subset \text { null } T ^ {k + 1} \subset \dots .
$$

证明 假设 k 是非负整数且 $\nu \in { \mathrm { n u l l } } T ^ { k }$。则 $T ^ { k } \nu = 0$，从而 $T ^ { k + 1 } \nu = T ( T ^ { k } \nu ) = T ( 0 ) = 0 $。因此 $\nu \in \mathrm { \ n u l l ~ } T ^ { k + 1 }$。于是零空间 $T ^ { k } \subset \mathrm { { n u l l } } T ^ { k + 1 }$，如所愿。

下一个结果表明，如果这个子空间序列中两个相邻项相等，那么序列中所有后面的项都相等。

## 8.3 零空间序列中的相等

假设 $T ~ \in ~ { \mathcal { L } } ( V )$ 假设 m 是非负整数，使得 null $T ^ { m } = \mathrm { n u l l } \ T ^ { m + 1 }$ 。那么

$$
\operatorname{null} T ^ {m} = \operatorname{null} T ^ {m + 1} = \operatorname{null} T ^ {m + 2} = \operatorname{null} T ^ {m + 3} = \dots .
$$

证明 设 k 是正整数。我们要证明

$$
\mathrm{null} T ^ {m + k} = \mathrm{null} T ^ {m + k + 1}.
$$

由 8.2 我们已经知道 null $T ^ { m + k } \subset \mathrm { n u l l } \ T ^ { m + k + 1 }$

为了证明另一方向的包含关系，假设 $\nu \in \mathrm { n u l l } T ^ { m + k + 1 }$ 那么

$$
T ^ {m + 1} (T ^ {k} v) = T ^ {m + k + 1} v = 0.
$$

因此

$$
T ^ {k} v \in \mathrm{null} T ^ {m + 1} = \mathrm{null} T ^ {m}.
$$

于是 $T ^ { m + k } \nu = T ^ { m } ( T ^ { k } \nu ) = 0$ ，这意味着 $\nu \in \mathrm { \ n u l l ~ } T ^ { m + k }$ 。这蕴含 null $T ^ { m + k + 1 } \subset \mathrm { n u l l } \ T ^ { m + k }$ ，完成证明。■

上述命题提出了一个问题：是否存在非负整数 m 使得 null $T ^ { m } = \mathrm { n u l l } T ^ { m + 1 }$ 。下面的命题表明，至少当 m 等于 T 所作用的向量空间的维数时，这个等式成立。

## 8.4 零空间停止增长

假设 $T \in { \mathcal { L } } ( V )$ 。令 $n = \dim V .$ 那么

$$
\mathrm{null} T ^ {n} = \mathrm{null} T ^ {n + 1} = \mathrm{null} T ^ {n + 2} = \dots .
$$

证明 我们只需证明 null $T ^ { n } = \mathrm { n u l l } T ^ { n + 1 } ( \mathrm { b y } 8 . 3 )$ 。假设这不成立。那么由 8.2 和 8.3，我们有

$$
\{0 \} = \text { null } T ^ {0} \subsetneq \text { null } T ^ {1} \subsetneq \dots \subsetneq \text { null } T ^ {n} \subsetneq \text { null } T ^ {n + 1},
$$

其中符号 $\subsetneq$ 表示“包含于但不等于”。在上面链中的每一个严格包含处，维数至少增加 1。因此 dim null $T ^ { n + 1 } \geq n + 1$ ，矛盾，因为 V 的子空间不可能有大于 n 的维数。

遗憾的是，对于每个 $T \in { \mathcal { L } } ( V )$ 并不总有 $V = { \mathrm { n u l l } } T$ ⊕ range T。然而，下面的结果是一个有用的替代。

8.5 V 是 null T<sup>dim</sup> <sup>V</sup> 与 range T<sup>dim</sup> <sup>V</sup> 的直和

设 $T \in { \mathcal { L } } ( V )$ 。令 n dim V。则

$$
V = \text { null } T ^ {n} \oplus \text { range } T ^ {n}.
$$

证明 首先我们证明

8.6

$$
(\text { null } T ^ {n}) \cap (\text { range } T ^ {n}) = \{0 \}.
$$

设 $\nu \in ( \mathrm { n u l l } T ^ { n } ) \cap ( \mathrm { r a n g e } T ^ { n } )$ 。则 $T ^ { n } \nu = 0$ ，并且存在 $u \in V$ 使得 $\nu = T ^ { n } u . { \mathrm { A p p l y i n g ~ } } T ^ { n }$ 到上面最后一个等式的两边，表明 $T ^ { n } \nu = T ^ { 2 n } u$ 。因此 $T ^ { 2 n } u = 0$ ，这蕴含着 $T ^ { n } u = 0 ( \mathrm { b y } 8 . 4 )$ 。于是 $\nu = T ^ { n } u = 0$ ，完成了 8.6 的证明。

现在 8.6 蕴含着 null $T ^ { n } + { \mathrm { r a n g e } } T ^ { n }$ 是直和（由 1.45）。又有

$$
\dim (\text { null } T ^ {n} \oplus \text { range } T ^ {n}) = \dim \text { null } T ^ {n} + \dim \text { range } T ^ {n} = \dim V,
$$

其中上面的第一个等式来自 3.78，第二个等式来自线性映射基本定理（3.22）。上面的等式蕴含 null $T ^ { n }$ ⊕ range $T ^ { n } = V ,$，正如所愿。■

8.7 例 设 $T \in \mathcal { L } ( \mathbf { F } ^ { 3 } )$ 由下式定义

$$
T (z _ {1}, z _ {2}, z _ {3}) = (4 z _ {2}, 0, 5 z _ {3}).
$$

对于这个算子，null T C range T 不是子空间的直和，因为 null $T = \{ ( z _ { 1 } , 0 , 0 ) : z _ { 1 } \in \mathbf { F } \}$ 且 range $T = \{ ( z _ { 1 } , 0 , z _ { 3 } ) : z _ { 1 } , z _ { 3 } \in \mathbf { F } \}$ 因此 null T \ range $T \neq \{ 0 \}$，从而 null T C range T 不是直和。另注意 null T C range $T \neq \mathbf { F } ^ { 3 }$

然而，我们有 ${ \cal T } ^ { 3 } ( z _ { 1 } , z _ { 2 } , z _ { 3 } ) \ = \ ( 0 , 0 , 1 2 5 z _ { 3 } )$。于是我们看到 null $T ^ { 3 } = \{ ( z _ { 1 } , z _ { 2 } , 0 ) : z _ { 1 } , z _ { 2 } \in \mathbf { F } \}$ 且 range $T ^ { 3 } = \{ ( 0 , 0 , z _ { 3 } ) : z _ { 3 } \in \mathbf { F } \}$ 因此 $\mathbf { F } ^ { 3 } = { \mathrm { n u l l } } T ^ { 3 } \oplus { \mathrm { r a n g e } } T ^ { 3 }$

## 广义特征向量

遗憾的是，有些算子没有足够多的特征向量来给出良好的描述。因此在本小节中我们引入广义特征向量的概念，它将在我们描述算子结构时起主要作用。

为了理解为什么我们需要的不只是特征向量，让我们考察通过将算子的定义域分解为不变子空间来描述算子的问题。固定 $T \in { \mathcal { L } } ( V )$。我们试图通过找到一个「好的」直和分解来描述 $T$

$$
V = U _ {1} \oplus \dots \oplus U _ {m},
$$

其中每个 $U _ { j }$ 都是 V 在 T 下不变的一个子空间。最简单的非零不变子空间是 1 维的。上述分解中每个 $U _ { j }$ 都是 V 在 T 下不变的 1 维子空间，这种分解是可能的，当且仅当 V 有一个由 $T$ 的特征向量组成的基（见 5.41）。这成立当且仅当 V 有特征空间分解

## 8.8

$$
V = E (\lambda_ {1}, T) \oplus \dots \oplus E (\lambda_ {m}, T),
$$

其中 $\lambda _ { 1 } , \ldots , \lambda _ { m }$ 是 T 的互不相同的特征值（见 5.41）。

上一章的谱定理表明，如果 V 是内积空间，那么当 $\mathbf { F } = \mathbf { C }$ 时，对每个正规算子，以及当 ${ \textbf { F } } = { \textbf { R } }$ 时，对每个自伴算子，形如 8.8 的分解都成立，因为这些类型的算子有足够多的特征向量来构成 $V$ 的基（见 7.24 和 7.29）。

遗憾的是，对于更一般的算子，形如 8.8 的分解可能不成立，即使在复向量空间上也是如此。5.43 中的算子就是一个例子，它没有足够多的特征向量使 8.8 成立。我们现在引入的广义特征向量和广义特征空间将弥补这一情形。

## 8.9 定义 广义特征向量

假设 $T \in { \mathcal { L } } ( V )$ 且 $\lambda$ 是 T 的一个特征值。向量 $\nu \in V$ 称为 $T$ 对应于 $\lambda$ 的广义特征向量，如果 $\nu \neq 0$ 且

$$
(T - \lambda I) ^ {j} v = 0
$$

对某个正整数 $j$ 成立。

尽管在广义特征向量的定义中，方程

$$
(T - \lambda I) ^ {j} v = 0
$$

里的 $j$ 允许是任意整数，但我们很快就会证明，每个广义特征向量都满足该方程且 $j = \dim V .$

注意，我们不定义广义特征值这一概念，因为这不会带来任何新内容。原因在于：若对某个正整数 j，$( T - \lambda I ) ^ { j }$ 不是单射的，则 $T - \lambda I$ 不是单射的，因此 - 是 T 的特征值。

## 8.10 定义 广义特征空间，$G ( \lambda , T )$

设 $T \in { \mathcal { L } } ( V )$ 且 $\lambda \in \mathbf { F }$ 。$T$ 对应于 $\lambda$ 的广义特征空间，记作 $G ( \lambda , T )$ ，定义为 $T$ 对应于 $\lambda$ 的所有广义特征向量连同 0 向量所构成的集合。

因为 $T$ 的每个特征向量都是 $T$ 的广义特征向量（在广义特征向量的定义中取 $j ~ = ~ 1$ ），所以每个特征空间都包含在相应的广义特征空间中。换言之，若 $T \in { \mathcal { L } } ( V )$ 且 $\lambda \in \mathbf { F }$ ，则

$$
E (\lambda , T) \subset G (\lambda , T).
$$

下一个结果表明，若 $T \in { \mathcal { L } } ( V )$ 且 $\lambda \in \mathbf { F }$ ，则 $G ( \lambda , T )$ 是 $V$ 的子空间（因为 $V$ 上每个线性映射的零空间都是 V 的子空间）。

## 8.11 广义特征空间的描述

设 $T \in { \mathcal { L } } ( V )$ 且 $\lambda \in \mathbf { F }$ 。则 $G ( \lambda , T ) = \mathrm { n u l l } ( T - \lambda I ) ^ { \dim V }$ 。

证明 设 $\nu \in \mathrm { n u l l } ( T - \lambda I ) ^ { \dim V }$ 。由定义可得 $\nu \in G ( \lambda , T )$ 因此 $G ( \lambda , { \bar { T } } ) \supset \mathrm { n u l l } ( T - \lambda I ) ^ { \dim V }$

反之，设 $\nu \in G ( \lambda , T )$ 。于是存在正整数 j 使得

$$
v \in \operatorname{null} (T - \lambda I) ^ {j}.
$$

由 8.2 和 8.4（用 $T - \lambda I$ 替换 $T )$），我们得到 $\nu \in \mathrm { n u l l } ( T - \lambda I ) ^ { \dim V }$ 因此 $G ( \lambda , T ) \subset \mathrm { \mathrm { n u l l } } ( T - \lambda I ) ^ { \dim V }$，完成证明。

8.12 例 定义 $T \in \mathcal { L } ( \mathbf { C } ^ { 3 } )$ 为

$$
T (z _ {1}, z _ {2}, z _ {3}) = (4 z _ {2}, 0, 5 z _ {3}).
$$

(a) 求 $T ,$ 的所有特征值、相应的特征空间以及相应的广义特征空间。

(b) 证明 ${ \bf C } ^ { 3 }$ 是 $T .$ 的不同特征值所对应的广义特征空间的直和。

解

(a) 直接使用特征值的定义可知，$T$ 的特征值是 0 和 5。相应的特征空间容易看出是 $E ( 0 , T ) = \left\{ ( z _ { 1 } , 0 , 0 ) : z _ { 1 } \in \mathbf { C } \right\}$ 和 $E ( 5 , T ) = \left\{ ( 0 , 0 , z _ { 3 } ) : z _ { 3 } \in \mathbf { C } \right\}$。注意这个算子 T 没有足够多的特征向量来张成其定义域 ${ \bf C } ^ { 3 }$。

对所有 $z _ { 1 } , z _ { 2 } , z _ { 3 } \in \mathbf { C }$，我们有 $T ^ { 3 } ( z _ { 1 } , z _ { 2 } , z _ { 3 } ) = ( 0 , 0 , 1 2 5 z _ { 3 } )$。因此 8.11 蕴含 $G ( 0 , T ) = \left\{ ( z _ { 1 } , z _ { 2 } , 0 ) : z _ { 1 } , z _ { 2 } \in \mathbf { C } \right\}$。

我们有 $( T - 5 I ) ^ { 3 } ( z _ { 1 } , z _ { 2 } , z _ { 3 } ) = ( - 1 2 5 z _ { 1 } + 3 0 0 z _ { 2 } , - 1 2 5 z _ { 2 } , 0 )$。因此 8.11 蕴含 $G ( 5 , T ) = \left\{ ( 0 , 0 , z _ { 3 } ) : z _ { 3 } \in \mathbf { C } \right\}$。

(b) (a) 中的结果表明 $\mathbf { C } ^ { 3 } = G ( 0 , T ) \oplus G ( 5 , T )$。

本章的一个主要目标是证明上例 (b) 部分的结果对有限维复向量空间上的算子一般成立；我们将在 8.21 中做到这一点。

我们之前已经看到（5.10），对应于不同特征值的特征向量是线性无关的。现在我们证明关于广义特征向量的类似结果。

## 8.13 线性无关的广义特征向量

设 $T \in { \mathcal { L } } ( V )$ 。假设 $\lambda _ { 1 } , \ldots , \lambda _ { m }$ 是 T 的不同特征值，且 $\nu _ { 1 } , \ldots , \nu _ { m }$ 是对应的广义特征向量。则 $\nu _ { 1 } , \ldots , \nu _ { m }$ 是线性无关的。

证明 假设 $a _ { 1 } , \ldots , a _ { m }$ 是复数，使得

## 8.14

$$
0 = a _ {1} v _ {1} + \dots + a _ {m} v _ {m}.
$$

令 k 为使得 $( T - \lambda _ { 1 } I ) ^ { k } \nu _ { 1 } \neq 0$ 的最大非负整数。令

$$
w = (T - \lambda_ {1} I) ^ {k} v _ {1}.
$$

因此

$$
(T - \lambda_ {1} I) w = (T - \lambda_ {1} I) ^ {k + 1} w = 0,
$$

从而 $T w = \lambda _ { 1 } w$ 。因此对每个 $\lambda \in \mathbf { F }$ 都有 $( T - \lambda I ) w = ( \lambda _ { 1 } - \lambda ) w$ ，从而

## 8.15

$$
(T - \lambda I) ^ {n} w = (\lambda_ {1} - \lambda) ^ {n} w
$$

对每个 $\lambda \in \mathbf { F }$ 成立，其中 $n = \dim V .$

将算子

$$
(T - \lambda_ {1} I) ^ {k} (T - \lambda_ {2} I) ^ {n} \dots (T - \lambda_ {m} I) ^ {n}
$$

作用于 8.14 的两边，得到

$$
\begin{array}{r l} & 0 = a _ {1} (T - \lambda_ {1} I) ^ {k} (T - \lambda_ {2} I) ^ {n} \dots (T - \lambda_ {m} I) ^ {n} v _ {1} \\ & \quad = a _ {1} (T - \lambda_ {2} I) ^ {n} \dots (T - \lambda_ {m} I) ^ {n} w \\ & \quad = a _ {1} (\lambda_ {1} - \lambda_ {2}) ^ {n} \dots (\lambda_ {1} - \lambda_ {m}) ^ {n} w, \end{array}
$$

其中我们用 8.11 得到上面的第一个等式，用 8.15 得到上面的最后一个等式。

上面的等式蕴含 $a _ { 1 } = 0$。类似地，对每个 $j$ 有 $a _ { j } = 0$，这蕴含 $\nu _ { 1 } , \ldots , \nu _ { m }$ 线性无关。

## 幂零算子

## 8.16 定义 幂零

如果一个算子的某次幂等于 0，则称该算子是幂零的。

## 8.17 例 幂零算子

(a) 由

$$
N (z _ {1}, z _ {2}, z _ {3}, z _ {4}) = (z _ {3}, z _ {4}, 0, 0)
$$

定义的算子 $N \in \mathcal { L } ( \mathbf { F } ^ { 4 } )$ 是幂零的，因为 $N ^ { 2 } = 0 .$

(b) $\mathcal { P } _ { m } ( \mathbf { R } )$ 上的微分算子是幂零的，因为次数至多为 m 的每个多项式的 $( m + 1 ) ^ { \mathrm { s t } }$ 阶导数都等于 0。注意，在这个维数为 m C 1 的空间上，我们需要把该幂零算子提升到 $m + 1$ 次幂才能得到 0 算子。

```txt
拉丁词 nil 意为无或零；拉丁词 potent 意为力量。因此 nilpotent 字面意思是零力量。
```

下一个结果表明，我们永远不需要使用高于空间维数的幂。

## 8.18 幂零算子的定义域维数次幂为 0

假设 $N \in { \mathcal { L } } ( V )$ 是幂零的。则 $N ^ { \dim V } = 0$

证明 因为 N 是幂零的，$G ( 0 , N ) ~ = ~ V .$。因此 8.11 蕴含 null $N ^ { \dim V } = V ,$，正如所愿。

给定 V 上的算子 T，我们希望找到 V 的一个基，使得 T 关于这个基的矩阵尽可能简单，即矩阵中含有许多 $0 ^ { \circ } \mathrm { s }$

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
如果 $V$ 是复向量空间，那么下一个结果的证明可以很容易地从习题 7、5.27 和 5.32 推出。但这里给出的证明使用了比证明 5.27 所需的更简单的想法，并且对实向量空间和复向量空间都适用。
</div>

下一个结果表明，如果 N 是幂零的，那么我们可以选择 V 的一个基，使得 N 关于这个基的矩阵有超过一半的元素等于 0。在本章后面我们会做得更好。

## 8.19 幂零算子的矩阵

假设 N 是 V 上的幂零算子。那么存在 V 的一个基，使得 N 关于这个基的矩阵具有形式

$$
\left( \begin{array}{c c c} 0 & & * \\ & \ddots & \\ 0 & & 0 \end{array} \right);
$$

这里对角线上及对角线以下的所有元素都是 $0 \mathrm { { ^ , } s }$

证明 首先选择 null N 的一个基。然后将其扩充为 null $N ^ { 2 }$ 的一个基。再扩充为 null $N ^ { 3 }$ 的一个基。按这种方式继续下去，最终得到 V 的一个基（因为 8.18 表明 null $N ^ { \dim V } = V )$

现在让我们考虑 N 关于这个基的矩阵。第一列，以及开头可能还有若干列，全由 $0 ^ { \circ } \mathrm { s }$ 组成，因为对应的基向量属于 null N。接下来的一组列来自 null $N ^ { 2 }$ 中的基向量。将 N 作用于任何这样的向量，我们得到 null N 中的一个向量；换言之，我们得到一个向量，它是前面那些基向量的线性组合。因此这些列中的所有非零元素都位于对角线上方。再接下来的一组列来自 null $N ^ { 3 }$ 中的基向量。将 N 作用于任何这样的向量，我们得到 null $N ^ { 2 }$ 中的一个向量；换言之，我们得到一个向量，它是前面那些基向量的线性组合。因此这些列中的所有非零元素再次都位于对角线上方。按此方式继续即可完成证明。■

## 习题 8.A

1 定义 $T \in \mathcal { L } ( \mathbf { C } ^ { 2 } )$ 为

$$
T (w, z) = (z, 0).
$$

求 T 的所有广义特征向量。

2 定义 $T \in \mathcal { L } ( \mathbf { C } ^ { 2 } )$ 为

$$
T (w, z) = (- z, w).
$$

求 $T .$ 的相异特征值所对应的广义特征空间。

3 假设 $T \in { \mathcal { L } } ( V )$ 可逆。证明对每个满足 $\lambda \neq 0$ 的 $\lambda \in \mathbf { F }$，有 $G ( \lambda , T ) = G ( \textstyle { \frac { 1 } { \lambda } } , T ^ { - 1 } )$。

4 假设 $T \in { \mathcal { L } } ( V )$ 且 α；$\boldsymbol { \beta } \in \mathbf { F }$ 满足 $\alpha \neq \beta$。证明

$$
G (\alpha , T) \cap G (\beta , T) = \{0 \}.
$$

5 假设 $T \in { \mathcal { L } } ( V )$，m 是正整数，且 $\nu \in V$ 满足 $T ^ { \bar { m } - 1 } \nu \neq 0$ 但 $T ^ { m } \nu = 0$。证明

$$
v, T v, T ^ {2} v, \ldots , T ^ {m - 1} v
$$

是线性无关的。

6 假设 $T \in \mathcal { L } ( \mathbf { C } ^ { 3 } )$ 由 $T ( z _ { 1 } , z _ { 2 } , z _ { 3 } ) = ( z _ { 2 } , z _ { 3 } , 0 )$ 定义。证明 T 没有平方根。更确切地说，证明不存在 $S \in \mathcal { L } ( \mathbf { C } ^ { 3 } )$ 使得 $S ^ { 2 } = T .$

7 假设 $N \in { \mathcal { L } } ( V )$ 是幂零的。证明 0 是 N 的唯一特征值。

8 证明或给出反例：V 上幂零算子的集合是 ${ \mathcal { L } } ( V )$ 的子空间。

9 假设 S；$T \in { \mathcal { L } } ( V )$ 且 ST 是幂零的。证明 TS 是幂零的。

10 假设 $T \in { \mathcal { L } } ( V )$ 不是幂零的。令 $n = \dim V .$ 证明 $V = { \mathrm { n u l l } } T ^ { n - 1 } \oplus { \mathrm { r a n g e } } T ^ { n - 1 }$

11 证明或给出反例：如果 V 是复向量空间且 dim $V = n$ 且 $T \in { \mathcal { L } } ( V )$ ，那么 $T ^ { n }$ 是可对角化的。

12 假设 $N \in { \mathcal { L } } ( V )$ 且存在 V 的一个基，使得 N 关于该基具有对角线上只有 $0 ^ { \circ } \mathrm { s }$ 的上三角矩阵。证明 N 是幂零的。

13 假设 V 是内积空间且 $N \in { \mathcal { L } } ( V )$ 是正规且幂零的。证明 $N = 0$

14 假设 V 是内积空间且 $N \in { \mathcal { L } } ( V )$ 是幂零的。证明存在 V 的一个标准正交基，使得 N 关于该基具有上三角矩阵。

$[ H F = \mathbf { C }$ ，那么上述结果可由 Schur 定理（6.38）推出，而无需假设 N 是幂零的。因此，上述习题只需在 $\mathbf { F } = \mathbf { R } . ]$ 时证明。

假设 $N \in { \mathcal { L } } ( V )$ 满足 null $N ^ { \dim V - 1 } \neq$ null $N ^ { \dim V }$。证明 N 是幂零的，并且

$$
\dim \operatorname{null} N ^ {j} = j
$$

对每个满足 $0 \leq j \leq \dim V .$ 的整数 j 成立。

假设 $T \in { \mathcal { L } } ( V )$。证明

$$
V = \text { range } T ^ {0} \supset \text { range } T ^ {1} \supset \dots \supset \text { range } T ^ {k} \supset \text { range } T ^ {k + 1} \supset \dots .
$$

假设 $T \in { \mathcal { L } } ( V )$ 且 m 是一个非负整数，使得

$$
\text { range } T ^ {m} = \text { range } T ^ {m + 1}.
$$

证明 range $T ^ { k } = { \mathrm { r a n g e } } T ^ { m }$ 对所有 $k > m$ 成立。

假设 $T \in { \mathcal { L } } ( V )$。令 $n = \dim V .$ 证明

$$
\operatorname{range} T ^ {n} = \operatorname{range} T ^ {n + 1} = \operatorname{range} T ^ {n + 2} = \dots .
$$

19 假设 $T \in { \mathcal { L } } ( V )$ 且 m 是一个非负整数。证明

$$
\text { null } T ^ {m} = \text { null } T ^ {m + 1} \quad \text { if   and   only   if } \quad \text { range } T ^ {m} = \text { range } T ^ {m + 1}.
$$

20 假设 $T \in \mathcal { L } ( \mathbf { C } ^ { 5 } )$ 满足 range $T ^ { 4 } \neq { \mathrm { r a n g e } } T ^ { 5 }$。证明 T 是幂零的。

21 求一个向量空间 W 以及 $T \in { \mathcal { L } } ( W )$，使得 null $T ^ { k } \subsetneq \mathrm { { n u l l } } T ^ { k + 1 }$ 且 range $T ^ { k } \supsetneq$ range $T ^ { k + 1 }$ 对每个正整数 k 成立。

## 8.B 算子的分解

## 复向量空间上算子的描述

前面我们已经看到，即使在有限维复向量空间上，算子的定义域也可能不能分解为特征空间。在本节中我们将看到，有限维复向量空间上的每个算子都有足够多的广义特征向量来给出一个分解。

我们之前观察到，如果 $T \in { \mathcal { L } } ( V )$，那么 null T 和 range T 在 T 下不变［见 5.3 的 (c) 和 (d) 部分］。现在我们证明 T 的每个多项式的零空间和值域也在 T 下不变。

## 8.20 $p ( T )$ 的零空间和值域在 $T$ 下不变

假设 $T \in { \mathcal { L } } ( V )$ 且 $p \in { \mathcal { P } } ( \mathbf { F } )$。那么 null $p ( T )$ 和 range $p ( T )$ 在 T 下不变。

证明 假设 $\nu \in$ null $p ( T )$。那么 $p ( T ) \nu = 0$。因此

$$
\bigl ((p (T)) (T v) = T \bigl (p (T) v \bigr) = T (0) = 0.
$$

于是 $T \nu \in$ null $p ( T )$。因此 null $p ( T )$ 在 T 下不变，正如所愿。

假设 $\nu \in \mathrm { r a n g e } p ( T )$。那么存在 $u \in V$ 使得 $\nu = p ( T ) u$。因此

$$
T v = T (p (T) u) = p (T) (T u).
$$

于是 $T \nu \in { \mathrm { r a n g e } } p ( T )$。因此 range $p ( T )$ 在 T 下不变，正如所愿。

下面的主要结果表明，复向量空间上的每个算子都可以看作由若干部分复合而成，其中每一部分都是一个幂零算子加上恒等算子的标量倍。事实上，我们在讨论广义特征空间 $G ( \lambda , T )$ 时已经完成了困难的工作，因此此时证明是容易的。

## 8.21 复向量空间上算子的描述

假设 $V$ 是复向量空间，且 $T \in { \mathcal { L } } ( V )$ 。设 $\lambda _ { 1 } , \ldots , \lambda _ { m }$ 是 T 的互不相同的特征值。那么

(a) $V = G ( \lambda _ { 1 } , T ) \oplus \cdots \oplus G ( \lambda _ { m } , T ) { \mathrm { ; } }$ ；

(b) 每个 $G ( \lambda _ { j } , T )$ 在 $T$ 下不变；

(c) 每个 $( T - \lambda _ { j } I ) | _ { G ( \lambda _ { j } , T ) }$ 是幂零的。

证明 令 $n = \dim V .$ 。回忆对每个 j 有 $G ( \lambda _ { j } , T ) = \mathrm { n u l l } ( T - \lambda _ { j } I ) ^ { n }$ （由 8.11）。由 8.20 [取 $p ( z ) = ( z - \lambda _ { j } ) ^ { n } ]$ ，我们得到 (b)。显然 (c) 由定义可得。

我们将对 n 用归纳法证明 (a)。首先注意，若 $n = 1$ ，则所需结论成立。因此我们可以假设 $n > 1$ ，且所需结论对所有维数更小的向量空间成立。

因为 V 是复向量空间，T 有特征值（见 5.21）；因此 $m \geq 1$ 。将 8.5 应用于 $T - \lambda _ { 1 } I$ 表明

## 8.22

$$
V = G (\lambda_ {1}, T) \oplus U,
$$

其中 $U = { \mathrm { r a n g e } } ( T - \lambda _ { 1 } I ) ^ { n }$ 。利用 8.20 [取 $p ( z ) = ( z - \lambda _ { 1 } ) ^ { n } ]$ ，我们看到 U 在 T 下不变。因为 $G ( \lambda _ { 1 } , T ) \neq \{ 0 \}$ ，我们有 dim $U < n$ 因此我们可以将归纳假设应用于 $T | _ { U }$

$T | _ { U }$ 的广义特征向量都不对应于特征值 $\lambda _ { 1 }$ ，因为 T 对应于 $\lambda _ { 1 }$ 的所有广义特征向量都在 $G ( \lambda _ { 1 } , T )$ 中。因此 $T | _ { U }$ 的每个特征值都在 $\{ \lambda _ { 2 } , \dots , \lambda _ { m } \}$ 中

根据我们的归纳假设，$U = G ( \lambda _ { 2 } , T | _ { U } ) \oplus \cdots \oplus G ( \lambda _ { m } , T | _ { U } )$ 若我们能证明对于 $k = 2 , \ldots , m$ 有 $G ( \lambda _ { k } , T | _ { U } ) = G ( \lambda _ { k } , T )$，则将此信息与 8.22 结合即可完成证明。

于是固定 $k \in \{ 2 , \ldots , m \}$。包含关系 $G ( \lambda _ { k } , T | _ { U } ) \subset G ( \lambda _ { k } , T )$ 是显然的。

为证明另一个方向的包含关系，假设 $\nu \in G ( \lambda _ { k } , T )$。由 8.22，我们可以写成 $\nu = \nu _ { 1 } + u$，其中 $\nu _ { 1 } \in G ( \lambda _ { 1 } , T )$ 且 $u \in U .$。我们的归纳假设蕴含

$$
u = v _ {2} + \dots + v _ {m},
$$

其中每个 $\nu _ { j }$ 都在 $G ( \lambda _ { j } , T | _ { U } )$ 中，而它是 $G ( \lambda _ { j } , T )$ 的子集。因此

$$
v = v _ {1} + v _ {2} + \dots + v _ {m},
$$

由于对应于不同特征值的广义特征向量线性无关（见 8.13），上面的等式蕴含每个 $\nu _ { j }$ 都等于 0，除非可能当 $j = k$ 时。特别地，$\nu _ { 1 } = 0$，从而 $\nu = u \in U .$。因为 $\nu \in U ,$，我们可以断定 $\nu \in G ( \lambda _ { k } , T | _ { U } )$，完成证明。■

正如我们所知，复向量空间上的算子可能没有足够的特征向量来构成定义域的基。下一个结果表明，在复向量空间上有足够的广义特征向量来做到这一点。

## 8.23 广义特征向量基

假设 V 是复向量空间且 $T \in { \mathcal { L } } ( V )$。则存在由 T 的广义特征向量组成的 V 的基。

证明 在 8.21 中为每个 $G ( \lambda _ { j } , T )$ 选取一组基。将所有这些基合并在一起，构成 V 的一组由 T 的广义特征向量组成的基。■

## 特征值的重数

如果 V 是复向量空间且 $T \in { \mathcal { L } } ( V )$，那么 8.21 给出的 V 的分解可以是一个强有力的工具。此分解中所涉及子空间的维数足够重要，值得给它一个名称。

## 8.24 定义 重数

- 假设 $T ~ \in ~ { \mathcal { L } } ( V )$ 特征值 - 的重数定义为 $T$ 的相应广义特征空间 $G ( \lambda , T )$ 的维数

- 换言之，$T$ 的特征值 - 的重数等于 dim null $( T - \lambda I ) ^ { \dim V }$

上面第二个要点由 8.11 保证。

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
8.25 例 假设 $T \in \mathcal{L}(\mathbf{C}^3)$ 由下式定义
$T(z_1, z_2, z_3) = (6z_1 + 3z_2 + 4z_3, 6z_2 + 2z_3, 7z_3).$
$T$ 的矩阵（关于标准基）为
$\left( \begin{array}{ccc} 6 &amp; 3 &amp; 4 \\ 0 &amp; 6 &amp; 2 \\ 0 &amp; 0 &amp; 7 \end{array} \right).$
由 5.32 可知，$T$ 的特征值为 6 和 7。你可以验证 $T$ 的广义特征空间如下：
$G(6, T) = \text{span}\big((1, 0, 0), (0, 1, 0)\big)$ 和 $G(7, T) = \text{span}\big((10, 2, 1)\big).$
因此特征值 6 的重数为 2，特征值 7 的重数为 1。
直和 $\mathbf{C}^3 = G(6, T) \oplus G(7, T)$ 就是 8.21 所承诺的分解。由 $T$ 的广义特征向量组成的 $\mathbf{C}^3$ 的一组基（如 8.23 所承诺）为
$(1, 0, 0), (0, 1, 0), (10, 2, 1).$
</div>

在例 8.25 中，T 的特征值的重数之和等于 3，即 T 的定义域的维数。下一个结果表明，在复向量空间上这总是成立的。

## 8.26 重数之和等于 dim V

假设 V 是复向量空间且 $T \in { \mathcal { L } } ( V )$。那么 T 的所有特征值的重数之和等于 dim V。

证明 所需结果由 8.21 以及直和的维数的显然公式（见 3.78 或 2.C 节习题 16）推出。■

有些书使用代数重数和几何重数这两个术语。如果你遇到这种术语，要知道代数重数与这里定义的重数相同，而几何重数是对应特征空间的维数。换句话说，如果 $T \in { \mathcal { L } } ( V )$ 且 - 是 T 的特征值，那么

$\lambda = \dim { \mathrm { n u l l } } ( T - \lambda I ) ^ { \dim V } = \dim G ( \lambda , T ) .$ 的代数重数

$\lambda = \dim \mathrm { n u l l } ( T - \lambda I ) = \dim E ( \lambda , T )$ 的几何重数

注意，如上所定义的，代数重数也具有几何意义，即某个零空间的维数。这里给出的重数定义比涉及行列式的传统定义更简洁；10.25 表明这些定义是等价的。

## 分块对角矩阵

为了以矩阵形式解释我们的结果，我们作如下定义，它推广了对角矩阵的概念。

通常，把矩阵看作由较小的矩阵组成，能更好地理解它。

如果下面定义中的每个矩阵 $A _ { j }$ 都是 1 乘 1 矩阵，那么实际上我们得到的就是对角矩阵。

## 8.27 定义 分块对角矩阵

分块对角矩阵是形如

$$
\left( \begin{array}{c c c} A _ {1} & & 0 \\ & \ddots & \\ 0 & & A _ {m} \end{array} \right),
$$

的方阵，其中 $A _ { 1 } , \ldots , A _ { m }$ 是沿对角线排列的方阵，而矩阵的所有其他元素都等于 0。

8.28 例 5 乘 5 矩阵

$$
A = \left( \begin{array}{c c c c c} (4) & 0 & 0 & 0 & 0 \\ 0 & (2 & - 3) & 0 & 0 \\ 0 & 0 & 2 & 0 & 0 \\ 0 & 0 & 0 & (1 & 7) \\ 0 & 0 & 0 & 0 & 1 \end{array} \right)
$$

是分块对角矩阵，其中

$$
A = \left( \begin{array}{c c c} A _ {1} & & 0 \\ & A _ {2} \\ 0 & & A _ {3} \end{array} \right),
$$

这里

$$
A _ {1} = (4), \quad A _ {2} = \left( \begin{array}{c c} 2 & - 3 \\ 0 & 2 \end{array} \right), \quad A _ {3} = \left( \begin{array}{c c} 1 & 7 \\ 0 & 1 \end{array} \right).
$$

上面 5 乘 5 矩阵中的内部矩阵被分块标出，以表明我们可以把它看作一个分块对角矩阵。

注意，在下一个结果中，$T$ 的矩阵中得到的零比使其成为上三角矩阵所需的零要多得多。

## 8.29 具有上三角块的分块对角矩阵

假设 $V$ 是复向量空间且 $T \in { \mathcal { L } } ( V )$。设 $\lambda _ { 1 } , \ldots , \lambda _ { m }$ 是 $T ,$ 的互不相同的特征值，其重数分别为 $d _ { 1 } , \ldots , d _ { m }$。那么存在 $V$ 的一个基，使得 $T$ 关于该基具有如下形式的分块对角矩阵

$$
\left( \begin{array}{c c c} A _ {1} & & 0 \\ & \ddots & \\ 0 & & A _ {m} \end{array} \right),
$$

其中每个 $A _ { j }$ 都是形如下的 $d _ { j } { \cdot }  { - }  { \mathbf { b } }  { \mathbf { y } } { - } d _ { j }$ 上三角矩阵

$$
A _ {j} = \left( \begin{array}{c c c} \lambda_ {j} & & * \\ & \ddots & \\ 0 & & \lambda_ {j} \end{array} \right).
$$

证明 每个 $( T - \lambda _ { j } I ) | _ { G ( \lambda _ { j } , T ) }$ 都是幂零的 [见 8.21(c)]。对每个 $j$，选取 $G ( \lambda _ { j } , T )$ 的一个基，这是一个维数为 $d _ { j }$ 的向量空间，使得 $( T - \lambda _ { j } I ) | _ { G ( \lambda _ { j } , T ) }$ 关于这个基的矩阵如 8.19 所示。于是 $T | _ { G ( \lambda _ { j } , T ) }$ 的矩阵，即等于 $( T - \lambda _ { j } I ) | _ { G ( \lambda _ { j } , T ) } + \lambda _ { j } I | _ { G ( \lambda _ { j } , T ) }$，关于这个基将呈现为上面针对 $A _ { j }$ 所示的那种期望形式。

把各个 $G ( \lambda _ { j } , T ) ^ { \prime }$ 的基放在一起，就得到 V 的一个基 [由 8.21(a)]。T 关于这个基的矩阵具有期望的形式。■

8.28 中的 5 乘 5 矩阵具有 8.29 所承诺的形式，其中每个分块本身都是上三角矩阵，且沿该分块的对角线为常数。如果 T 是 5 维向量空间上的算子，其矩阵如 8.28 所示，那么 T 的特征值为 4；2；1（由 5.32 可得），重数分别为 1、2、2。

8.30 例 设 $T \in \mathcal { L } ( \mathbf { C } ^ { 3 } )$ 由下式定义

$$
T (z _ {1}, z _ {2}, z _ {3}) = (6 z _ {1} + 3 z _ {2} + 4 z _ {3}, 6 z _ {2} + 2 z _ {3}, 7 z _ {3}).
$$

T 的矩阵（关于标准基）为

$$
\left( \begin{array}{c c c} 6 & 3 & 4 \\ 0 & 6 & 2 \\ 0 & 0 & 7 \end{array} \right),
$$

它是一个上三角矩阵，但不具有 8.29 所承诺的形式。

正如我们在例 8.25 中所看到的，T 的特征值是 6 和 7，相应的广义特征空间是

$$
G (6, T) = \operatorname{span} \bigl ((1, 0, 0), (0, 1, 0) \bigr) \quad \text { and } \quad G (7, T) = \operatorname{span} \bigl ((1 0, 2, 1) \bigr).
$$

我们还看到，由 T 的广义特征向量组成的 ${ \bf C } ^ { 3 }$ 的一个基是 .1; 0; 0/; .0; 1; 0/; .10; 2; 1/：

T 关于这个基的矩阵是

$$
\left( \begin{array}{c c} \left( \begin{array}{c c} 6 & 3 \\ 0 & 6 \end{array} \right) & 0 \\ 0 & 0 \end{array} \right),
$$

它是一个具有 8.29 所承诺的分块对角形式的矩阵。

当我们在 8.D 节讨论若尔当形时，我们将看到，我们可以找到一个基，使得算子 T 关于该基的矩阵具有比 8.29 所承诺的更多的 $0 ^ { \circ } \mathrm { s }$。然而，8.29 及其等价的伴随结果 8.21 已经相当强大。例如，在下一小节中，我们将利用 8.21 证明复向量空间上的每个可逆算子都有平方根。

## 平方根

回忆一下，算子 $T \in { \mathcal { L } } ( V )$ 的平方根是一个算子 $R \in { \mathcal { L } } ( V )$，使得 $R ^ { 2 } = T$（见 7.33）。每个复数都有平方根，但复向量空间上的算子不一定都有平方根。例如，8.A 节习题 6 中 ${ \bf C } ^ { 3 }$ 上的算子没有平方根。该算子的不可逆性并非偶然，我们很快就会看到这一点。我们首先证明恒等算子加上任意幂零算子都有平方根。

8.31 恒等算子加幂零算子有平方根

假设 $N \in { \mathcal { L } } ( V )$ 是幂零的。那么 $I + N$ 有平方根。

证明 考虑函数 $\sqrt { 1 + x }$ 的泰勒级数

$$
\sqrt {1 + x} = 1 + a _ {1} x + a _ {2} x ^ {2} + \dots .
$$

因为 $a _ { 1 } \ = \ 1 / 2 ,$，所以上面的公式表明，当 x 很小时，$1 + x / 2$ 是 $a$ 对 $\sqrt { 1 + x }$ 的良好估计。

我们不会去求系数的显式公式，也不必担心这个无穷级数是否收敛，因为我们只是用这个等式作为启发。

因为 N 是幂零的，所以对某个正整数 m 有 $N ^ { m } = 0$。在 8.32 中，假设我们把 x 换成 N，把 1 换成 I。那么右边的无穷和就变成了有限和（因为对所有 $j \geq m )$ 都有 $N ^ { j } = 0$）。换句话说，我们猜测 $I + N$ 有一个如下形式的平方根

$$
I + a _ {1} N + a _ {2} N ^ {2} + \dots + a _ {m - 1} N ^ {m - 1}.
$$

作出这个猜测后，我们可以尝试选取 $a _ { 1 } , a _ { 2 } , \dots , a _ { m - 1 }$，使得上述算子的平方等于 $I + N .$。现在

$$
\begin{array}{r l} & {(I + a _ {1} N + a _ {2} N ^ {2} + a _ {3} N ^ {3} + \dots + a _ {m - 1} N ^ {m - 1}) ^ {2}} \\ & {\qquad = I + 2 a _ {1} N + (2 a _ {2} + a _ {1} ^ {2}) N ^ {2} + (2 a _ {3} + 2 a _ {1} a _ {2}) N ^ {3} + \dots} \\ & {\qquad + (2 a _ {m - 1} + \text { terms   involving } a _ {1}, \ldots , a _ {m - 2}) N ^ {m - 1}.} \end{array}
$$

我们希望上述等式右边等于$I + N .$。因此选择$a _ { 1 }$使得$2 a _ { 1 } = 1$（从而$a _ { 1 } = 1 / 2 )$）。接下来，选择$a _ { 2 }$使得$2 { a _ { 2 } } + { a _ { 1 } } ^ { 2 } = 0$（从而$a _ { 2 } = - 1 / 8 )$）。然后选择$a _ { 3 }$使得上述等式右边$N ^ { 3 }$的系数等于 0（从而$a _ { 3 } = 1 / 1 6 )$）。按这种方式继续对$j = 4 , \dots , m - 1$进行，每一步解出$a _ { j }$，使得上述等式右边$N ^ { j }$的系数等于 0。实际上我们并不关心$\boldsymbol { a } _ { j } ^ { \prime } \mathbf { \dot { s } }$的显式公式。我们只需要知道，对$\boldsymbol { a } _ { j } ^ { \prime } \mathbf { \dot { s } }$的某种选择给出了$I + N .$的一个平方根。■

上一个引理在实向量空间和复向量空间上都成立。然而，下一个结果只在复向量空间上成立。例如，在 1 维实向量空间 R 上乘以 1 的算子没有平方根。

## 8.33 在 C 上，可逆算子有平方根

假设$V$是复向量空间且$T \in { \mathcal { L } } ( V )$是可逆的。那么$T$有平方根。

证明 设$\lambda _ { 1 } , \ldots , \lambda _ { m }$是 T 的互不相同的特征值。对每个$j$，存在幂零算子$N _ { j } \in \mathcal { L } \big ( G ( \lambda _ { j } , T ) \big )$使得$T | _ { G ( \lambda _ { j } , T ) } = \lambda _ { j } I + N _ { j }$［见$8 . 2 1 ( \mathrm { c } ) ]$］。因为$T$ - 是可逆的，所以$\lambda _ { j } \mathrm { ' s \ e q u a l s \ 0 , }$中没有一个是零，因此我们可以写出

$$
T | _ {G (\lambda_ {j}, T)} = \lambda_ {j} \left(I + \frac {N _ {j}}{\lambda_ {j}}\right)
$$

对每个 $j$ 。显然 $N _ { j } / \lambda _ { j }$ 是幂零的，因此 $I + N _ { j } / \lambda _ { j }$ 有平方根（由 8.31）。将复数 $\lambda _ { j }$ 的一个平方根与 $I + N _ { j } / \lambda _ { j }$ 的一个平方根相乘，我们得到 $T | _ { G ( \lambda _ { j } , T ) }$ 的一个平方根 $R _ { j }$

一个典型的向量 $\nu \in V$ 可以唯一地写成如下形式

$$
v = u _ {1} + \dots + u _ {m},
$$

其中每个 $u _ { j }$ 都在 $G ( \lambda _ { j } , T )$ 中（见 8.21）。利用这个分解，定义算子 $R \in { \mathcal { L } } ( V )$ 为

$$
R v = R _ {1} u _ {1} + \dots + R _ {m} u _ {m}.
$$

你应该验证这个算子 R 是 $T ,$ 的一个平方根，从而完成证明。■

通过模仿本节中的技巧，你应该能够证明：如果 V 是复向量空间且 $T \in { \mathcal { L } } ( V )$ 可逆，那么对于每个正整数 $k$ ，$T$ 都有一个 $k ^ { \mathrm { { t h } } }$ 次根。

## 习题 8.B

1 设 V 是复向量空间，$N \in { \mathcal { L } } ( V )$ ，且 0 是 N 的唯一特征值。证明 N 是幂零的。

2 给出有限维实向量空间上的一个算子 $T$ 的例子，使得 0 是 $T$ 的唯一特征值，但 $T$ 不是幂零的。

3 设 $T \in { \mathcal { L } } ( V )$ 。设 $S \in { \mathcal { L } } ( V )$ 可逆。证明 T 与 $S ^ { - 1 } T S$ 具有相同的特征值，且重数相同。

4 设 V 是 n 维复向量空间，T 是 V 上的算子，使得 null $T ^ { n - 2 } \neq { \mathrm { n u l l } } T ^ { n - 1 }$ 。证明 T 至多有两个不同的特征值。

5 设 V 是复向量空间，且 $T \in { \mathcal { L } } ( V )$。证明：V 有一个由 T 的特征向量组成的基，当且仅当 T 的每个广义特征向量都是 T 的特征向量。

$[ F o r { \bf F } = { \bf C }$，上面的习题为 5.41 中的列表增加了一个等价条件。]

6 定义 $N \in \mathcal { L } ( \mathbf { F } ^ { 5 } )$ 为

$$
N (x _ {1}, x _ {2}, x _ {3}, x _ {4}, x _ {5}) = (2 x _ {2}, 3 x _ {3}, - x _ {4}, 4 x _ {5}, 0).
$$

求 $I + N .$ 的一个平方根。

7 设 V 是复向量空间。证明 V 上的每个可逆算子都有立方根。

8 设 $T \in { \mathcal { L } } ( V )$，且 3 和 8 是 T 的特征值。令 $n = \dim V .$。证明 $V = ( { \mathrm { n u l l } } T ^ { n - 2 } )$ ⊕ .range $T ^ { n - 2 } )$

9 设 A 和 B 是如下形式的块对角矩阵

$$
A = \left( \begin{array}{c c c} A _ {1} & & 0 \\ & \ddots & \\ 0 & & A _ {m} \end{array} \right), \quad B = \left( \begin{array}{c c c} B _ {1} & & 0 \\ & \ddots & \\ 0 & & B _ {m} \end{array} \right),
$$

其中 $A _ { j }$ 与 $B _ { j }$ 的大小相同，对 $j = 1 , \dots , m$。证明 $A B$ 是如下形式的块对角矩阵

$$
A B = \left( \begin{array}{c c c} A _ {1} B _ {1} & & 0 \\ & \ddots & \\ 0 & & A _ {m} B _ {m} \end{array} \right).
$$

设 F = C 且 $T \in { \mathcal { L } } ( V )$。证明存在 D；$N \in { \mathcal { L } } ( V )$，使得 $T = D + N $，算子 D 可对角化，N 是幂零的，且 $D N = N D$

11 假设 $T \in { \mathcal { L } } ( V )$ 且 $\lambda \in \mathbf { F }$。证明：对于 V 的每一个使 T 具有上三角矩阵的基，$T$ 的矩阵对角线上 - 出现的次数等于 - 作为 T 的特征值的重数。

## 8.C 特征多项式与极小多项式

## 凯莱-哈密顿定理

下一个定义将每个 $V \operatorname { i f } \mathbf { F } = \mathbf { C }$ 上的算子与一个多项式联系起来。对于 F R，相应的定义将在下一章给出。

## 8.34 定义 特征多项式

假设 V 是复向量空间且 $T \in { \mathcal { L } } ( V )$。设 $\lambda _ { 1 } , \ldots , \lambda _ { m }$ 表示 T 的互不相同的特征值，其重数分别为 $d _ { 1 } , \ldots , d _ { m }$。多项式

$$
(z - \lambda_ {1}) ^ {d _ {1}} \dots (z - \lambda_ {m}) ^ {d _ {m}}
$$

称为 T 的特征多项式。

8.35 例 假设 $T \in \mathcal { L } ( \mathbf { C } ^ { 3 } )$ 按例 8.25 中的方式定义。由于 T 的特征值为 6（重数为 2）和 7（重数为 1），我们看到 T 的特征多项式为 $( z - 6 ) ^ { 2 } ( z - 7 )$

## 8.36 特征多项式的次数与零点

假设 V 是复向量空间且 $T \in { \mathcal { L } } ( V )$。则

(a) T 的特征多项式的次数为 dim V；

(b) T 的特征多项式的零点就是 T 的特征值。

证明 显然，(a) 部分由 8.26 推出，(b) 部分由特征多项式的定义推出。■

大多数教材使用行列式来定义特征多项式（由 10.25，这两种定义是等价的）。这里采用的方法要简单得多，由此可以得到 Cayley–Hamilton 定理的如下简便证明。在下一章中，我们将看到这一结果在实向量空间上也成立（见 9.24）。

## 8.37 Cayley–Hamilton 定理

设 V 是复向量空间，且 $T \in { \mathcal { L } } ( V )$。令 q 表示 T 的特征多项式。则 $q ( T ) = 0$

```txt
英国数学家 Arthur Cayley（1821–1895）在 1842 年完成本科学位之前就发表了三篇数学论文。爱尔兰数学家 William Rowan Hamilton（1805–1865）在 1827 年、年仅 22 岁且仍是本科生时就被聘为教授！
```

证明 设 $\lambda _ { 1 } , \ldots , \lambda _ { m }$ 是算子 $T ,$ 的互不相同的特征值，并设 $d _ { 1 } , \ldots , d _ { m }$ 是相应的广义特征空间 $G ( \lambda _ { 1 } , T ) , \dots , G ( \lambda _ { m } , T )$ 的维数。对每个 $\begin{array} { r l r } { j } & { { } \in } & { \{ 1 , \ldots , m \} } \end{array}$，我们知道 $( T - \lambda _ { j } I ) | _ { G ( \lambda _ { j } , T ) }$ 是幂零的。因此我们有 $( T - \lambda _ { j } I ) ^ { d _ { j } } | _ { G ( \lambda _ { j } , T ) } = 0$（由 8.18）。

V 中的每个向量都是 $G ( \lambda _ { 1 } , T ) , \dots , G ( \lambda _ { m } , T )$ 中向量之和（由 8.21）。因此，为证明 $q ( T ) = 0$，我们只需证明对每个 $j$ 都有 $q ( T ) | _ { G ( \lambda _ { j } , T ) } = 0$。

于是固定 $j \in \{ 1 , \dotsc , m \}$。我们有

$$
q (T) = (T - \lambda_ {1} I) ^ {d _ {1}} \dots (T - \lambda_ {m} I) ^ {d _ {m}}.
$$

上述等式右侧的算子全都可交换，因此我们可以把因子 $( T - \lambda _ { j } I ) ^ { d _ { j } }$ 移到右侧表达式的最后一项。由于 $( T - \lambda _ { j } I ) ^ { d _ { j } } | _ { G ( \lambda _ { j } , T ) } = 0$ ，我们得出 $q ( T ) | _ { G ( \lambda _ { j } , T ) } = 0$ ，正如所愿。■

## 极小多项式

在本小节中，我们引入与每个算子相关的另一个重要多项式。我们从下面的定义开始。

## 8.38 定义 首一多项式

首一多项式是最高次项系数等于 1 的多项式。

8.39 例 多项式 $2 + 9 z ^ { 2 } + z ^ { 7 }$ 是次数为 7 的首一多项式。

## 8.40 极小多项式

假设 $T \in { \mathcal { L } } ( V )$ 则存在唯一的次数最小的首一多项式 $p$ 使得 $p ( T ) = 0$

证明 令 $n = \dim V .$ 则列表

$$
I, T, T ^ {2}, \ldots , T ^ {n ^ {2}}
$$

在 ${ \mathcal { L } } ( V )$ 中不是线性无关的，因为向量空间 ${ \mathcal { L } } ( V )$ 的维数为 $n ^ { 2 }$ （见 3.61），而我们有一个长度为 $n ^ { 2 } + 1$ 的列表。令 m 为使列表

## 8.41

$$
I, T, T ^ {2}, \ldots , T ^ {m}
$$

线性相关的最小正整数。线性相关引理（2.21）表明上述列表中的某个算子是前面那些算子的线性组合。由于 m 被选为使上述列表线性相关的最小正整数，我们得出 $T ^ { m }$ 是 $I , T , T ^ { 2 } , \ldots , T ^ { m - 1 }$ 的线性组合。因此存在标量 $a _ { 0 } , a _ { 1 } , a _ { 2 } , \dotsc , a _ { m - 1 } \in \mathbf { F }$ 使得

## 8.42

$$
a _ {0} I + a _ {1} T + a _ {2} T ^ {2} + \dots + a _ {m - 1} T ^ {m - 1} + T ^ {m} = 0.
$$

定义首一多项式 $p \in { \mathcal { P } } ( \mathbf { F } )$ 为

$$
p (z) = a _ {0} + a _ {1} z + a _ {2} z ^ {2} + \dots + a _ {m - 1} z ^ {m - 1} + z ^ {m}.
$$

那么 8.42 蕴含 $p ( T ) = 0$

为证明该结果的唯一性部分，注意 m 的选取蕴含：任何次数小于 m 的首一多项式 $q \in { \mathcal { P } } ( \mathbf { F } )$ 都不能满足 $q ( T ) = 0$ 。假设 $q \in { \mathcal { P } } ( \mathbf { F } )$ 是次数为 m 的首一多项式且 $q ( T ) = 0$ 。那么 $( p - q ) ( T ) = 0$ 且 deg. $( p - q ) < m$ 。m 的选取现在蕴含 $q = p$ ，从而完成证明。■

最后一个结果证明了以下定义的合理性。

## 8.43 定义 极小多项式

假设 $T \in { \mathcal { L } } ( V )$ 那么 T 的极小多项式是满足 $p ( T ) = 0 .$ 的次数最小的唯一首一多项式 p。

最后一个结果的证明表明，V 上每个算子的极小多项式的次数至多为 $( \dim V ) ^ { 2 }$ 。Cayley–Hamilton 定理（8.37）告诉我们，如果 V 是复向量空间，那么 V 上每个算子的极小多项式的次数至多为 dim V。这一显著的改进在实向量空间上也成立，我们将在下一章看到。

假设给定了一个算子 $T \in { \mathcal { L } } ( V )$ 的矩阵（关于某个基）。你可以按如下方式编程让计算机求 $T$ 的极小多项式：考虑线性方程组

## 8.44

$$
a _ {0} \mathcal {M} (I) + a _ {1} \mathcal {M} (T) + \dots + a _ {m - 1} \mathcal {M} (T) ^ {m - 1} = - \mathcal {M} (T) ^ {m}
$$

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
将其视为一个含有 $(\dim V)^{2}$ 个线性方程、涉及 m 个变量 $a_{0}, a_{1}, \ldots, a_{m-1}$ 的方程组。
</div>

对 $m = 1 , 2 , \ldots$ 的相继取值进行此过程，直到该方程组有解 $a _ { 0 } , a _ { 1 } , a _ { 2 } , \dots , a _ { m - 1 }$。此时标量 $a _ { 0 } , a _ { 1 } , a _ { 2 } , \dots , a _ { m - 1 } , 1$ 将是

T 的极小多项式的系数。所有这些都可以用诸如高斯消元法这样熟悉且（对计算机而言）快速的过程来计算。

8.45 例 设 $T$ 是 $\mathbf { C } ^ { 5 }$ 上的算子，其（关于标准基的）矩阵为

$$
\left( \begin{array}{c c c c c} 0 & 0 & 0 & 0 & - 3 \\ 1 & 0 & 0 & 0 & 6 \\ 0 & 1 & 0 & 0 & 0 \\ 0 & 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 1 & 0 \end{array} \right).
$$

求 $T .$ 的极小多项式。

解 由于该矩阵中有大量的 $0 ^ { \circ } \mathrm { s }$，此处不需要高斯消元法。只需计算 ${ \mathcal { M } } ( T )$ 的幂，然后你会注意到，在 $m = 5$ 之前，8.44 显然无解。进行计算，你就会看到 $T$ 的极小多项式等于 $z ^ { 5 } - 6 z + 3$

下一个结果完全刻画了作用于算子后得到 0 算子的那些多项式。

8.46 $q ( T ) = 0$ 蕴含 $q$ 是极小多项式的倍式

设 $T \in { \mathcal { L } } ( V )$ 且 $q \in { \mathcal { P } } ( \mathbf { F } )$。则 $q ( T ) = 0$ 当且仅当 $q$ 是 T 的极小多项式的多项式倍式。

证明 设 $p$ 表示 $T .$ 的极小多项式

首先我们证明容易的方向。假设 $q$ 是 $p$ 的多项式倍。于是存在多项式 $s \in \mathcal { P } ( \mathbf { F } )$ 使得 $q = p s$。我们有

$$
q (T) = p (T) s (T) = 0   s (T) = 0,
$$

正如所愿。

为了证明另一个方向，现在假设 $q ( T ) = 0$。由多项式除法算法（4.8），存在多项式 s、$r \in \mathcal { P } ( \mathbf { F } )$ 使得

## 8.47

$$
q = p s + r
$$

且 deg $r \mathrm { ~ < ~ }$ deg p。我们有

$$
0 = q (T) = p (T) s (T) + r (T) = r (T).
$$

上述等式蕴含 $r = 0$（否则，用 r 的最高次项系数去除 r 将产生一个首一多项式，将其作用于 $T$ 得到 0；这个多项式的次数将小于极小多项式的次数，这将导致矛盾）。因此 8.47 变为等式 $q = p s$。于是 $q$ 是 $p _ { : }$ 的多项式倍，正如所愿。■

下一个结果仅对复向量空间陈述，因为当 $\mathbf { F } = \mathbf { R }$ 时我们尚未定义特征多项式。然而，该结果对实向量空间也成立，我们将在下一章看到这一点。

## 8.48 特征多项式是极小多项式的倍式

假设 $\mathbf { F } = \mathbf { C }$ 且 $T \in { \mathcal { L } } ( V )$。则 $T$ 的特征多项式是 $T .$ 的极小多项式的多项式倍。

证明 所需结果立即由凯莱-哈密顿定理（8.37）和 8.46 推出。■

我们知道（至少在 $\textbf { F } = \textbf { C } )$ 时）$T$ 的特征多项式的零点是 T 的特征值（见 8.36）。现在我们证明极小多项式具有相同的零点（尽管这些零点的重数可能不同）。

## 8.49 特征值是最小多项式的零点

设 $T ~ \in ~ { \mathcal { L } } ( V )$ 则 $T$ 的最小多项式的零点恰好是 T 的特征值。

证明 设

$$
p (z) = a _ {0} + a _ {1} z + a _ {2} z ^ {2} + \dots + a _ {m - 1} z ^ {m - 1} + z ^ {m}
$$

是 $T .$ 的最小多项式。

首先假设 $\lambda \in \mathbf { F }$ 是 $p$ 的一个零点。那么 p 可以写成如下形式

$$
p (z) = (z - \lambda) q (z),
$$

其中 $q$ 是系数在 F 中的首一多项式（见 4.11）。因为 $p ( T ) = 0$ ，我们对所有 $\nu \in V .$ 有

$$
0 = (T - \lambda I) (q (T) v)
$$

由于 $q$ 的次数小于最小多项式 $p$ 的次数，至少存在一个向量 $\nu \in V$ 使得 $q ( T ) \nu \neq 0$ 因此上述等式蕴含 - 是 $T ,$ 的特征值，正如所愿。

为证明另一方向，现在假设 $\lambda \in \mathbf { F }$ 是 $T .$ 的特征值。于是存在 $\nu \in V$ 满足 $\nu \neq 0$ 使得 $T \nu = \lambda \nu .$ 。对此等式两边反复应用 $T$ 表明，对每个非负整数 $j$ 都有 $T ^ { j } \nu = \lambda ^ { j } \nu$ 。因此

$$
\begin{array}{r l} 0 = p (T) v & = (a _ {0} I + a _ {1} T + a _ {2} T ^ {2} + \dots + a _ {m - 1} T ^ {m - 1} + T ^ {m}) v \\ & = (a _ {0} + a _ {1} \lambda + a _ {2} \lambda^ {2} + \dots + a _ {m - 1} \lambda^ {m - 1} + \lambda^ {m}) v \\ & = p (\lambda) v. \end{array}
$$

因为 $\nu \neq 0$ ，上述等式蕴含 $p ( \lambda ) = 0$ ，正如所愿。

接下来的三个例子展示了我们的结果如何有助于求最小多项式，以及如何理解为什么某些算子的特征值无法精确计算。

8.50 例 求例 8.30 中算子 $T \in \mathcal { L } ( \mathbf { C } ^ { 3 } )$ 的极小多项式。

解 在例 8.30 中我们注意到 $T$ 的特征值是 $^ 6$ 和 $7 .$。因此由 8.49，$T$ 的极小多项式是 $( z - 6 ) ( z - 7 )$ 的多项式倍。

在例 8.35 中，我们看到 $T$ 的特征多项式是 $( z - 6 ) ^ { 2 } ( z - 7 )$。因此由 8.48 及上一段，$T$ 的极小多项式是 $( z - 6 ) ( z - 7 ) \mathrm { o r } ( z - 6 ) ^ { 2 } ( z - 7 )$ 之一。简单计算表明

$$
(T - 6 I) (T - 7 I) \neq 0.
$$

因此 $T { \mathrm { ~ i s ~ } } ( z - 6 ) ^ { 2 } ( z - 7 )$ 的极小多项式

8.51 例 求由 $T ( z _ { 1 } , z _ { 2 } , z _ { 3 } ) = ( 6 z _ { 1 } , 6 z _ { 2 } , 7 z _ { 3 } )$ 定义的算子 $T \in \mathcal { L } ( \mathbf { C } ^ { 3 } )$ 的极小多项式。

解 容易看出，对于这个算子 $T ,$，$T$ 的特征值是 6 和 7，且 T 的特征多项式是 $( z - 6 ) ^ { 2 } ( z - 7 )$。

因此如上一例，$T$ 的极小多项式是 $( z - 6 ) ( z - 7 )$ 或 $( z - 6 ) ^ { 2 } ( z - 7 )$。简单计算表明 $( T - 6 I ) ( T - 7 I ) = 0 .$。因此 $T$ 的极小多项式是 $( z - 6 ) ( z - 7 )$。

8.52 例 例 8.45 中算子的特征值是什么？

解 由 8.49 及例 8.45 的解，我们看到 $T$ 的特征值等于方程

$$
z ^ {5} - 6 z + 3 = 0.
$$

遗憾的是，这个方程的解无法用有理数、有理数的根以及通常的算术规则计算出来（证明这一点将远远超出线性代数的范围）。因此，我们无法以任何熟悉的形式找到 $T$ 的任何特征值的精确表达式，尽管数值方法可以给出 T 的特征值的良好近似。我们在此不讨论的数值方法表明，这个特定算子的特征值近似为

$$
- 1. 6 7, \quad 0. 5 1, \quad 1. 4 0, \quad - 0. 1 2 + 1. 5 9 i, \quad - 0. 1 2 - 1. 5 9 i.
$$

非实特征值成对出现，其中每一个都是另一个的复共轭，这与实系数多项式的预期相符（见 4.15）。

## 习题 8.C

1 设 $T \in { \mathcal { L } } ( \mathbf { C } ^ { 4 } )$ 满足 $T$ 的特征值为 3、5、8。证明 $( T - 3 I ) ^ { 2 } ( T - 5 I ) ^ { 2 } ( T - 8 I ) ^ { 2 } = 0 .$

2 设 V 是复向量空间。设 $T \in { \mathcal { L } } ( V )$ 满足 5 和 6 是 T 的特征值，且 $T$ 没有其他特征值。证明 $( T - 5 I ) ^ { n - 1 } ( T - 6 I ) ^ { n - 1 } = 0 .$，其中 $n = \dim V .$

3 给出 $\mathbf { C } ^ { 4 }$ 上的一个算子的例子，使其特征多项式等于 $( z - 7 ) ^ { 2 } ( z - 8 ) ^ { 2 }$

4 给出 $\mathbf { C } ^ { 4 }$ 上的一个算子的例子，使其特征多项式等于 $( z \mathrm { ~ - ~ } 1 ) ( z - 5 ) ^ { 3 }$ 且极小多项式等于 $( z - 1 ) ( z - 5 ) ^ { 2 }$

5 给出 $\mathbf { C } ^ { 4 }$ 上的一个算子的例子，使其特征多项式和极小多项式都等于 $z ( z - 1 ) ^ { 2 } ( z - 3 )$

6 给出 $\mathbf { C } ^ { 4 }$ 上一个算子的例子，使其特征多项式等于 $z ( z - 1 ) ^ { 2 } ( z - 3 )$，且其极小多项式等于 $z ( z - 1 ) ( z - 3 )$

7 设 V 是复向量空间。设 $T \in { \mathcal { L } } ( V )$ 满足 $P ^ { 2 } = P$。证明 P 的特征多项式为 $z ^ { m } ( z - 1 ) ^ { n }$，其中 m 为 dim null P，n 为 dim range $P$。

8 设 $T \in { \mathcal { L } } ( V )$。证明 T 可逆当且仅当 $T$ 的极小多项式中的常数项非零。

9 设 $T \in { \mathcal { L } } ( V )$ 的极小多项式为 $4 + 5 z - 6 z ^ { 2 } - 7 z ^ { 3 } + 2 z ^ { 4 } + z ^ { 5 }$。求 $\dot { T } ^ { - 1 }$ 的极小多项式。

10 设 V 是复向量空间，且 $T ~ \in ~ { \mathcal { L } } ( V )$ 可逆。令 $p$ 表示 $T$ 的特征多项式，令 $q$ 表示 $T ^ { - 1 }$ 的特征多项式。证明

$$
q (z) = \frac {1}{p (0)} z ^ {\dim V} p \left(\frac {1}{z}\right)
$$

对所有非零 $z \in \mathbf { C }$ 成立。

11 设 $T \in { \mathcal { L } } ( V )$ 可逆。证明存在多项式 $p \in { \mathcal { P } } ( \mathbf { F } )$ 使得 $T ^ { - 1 } = p ( T )$。

12 设 V 是复向量空间，且 $T \in { \mathcal { L } } ( V )$。证明 V 有一组由 $T$ 的特征向量构成的基，当且仅当 T 的极小多项式没有重根。

[对于复向量空间，上述习题为 5.41 给出的列表增添了另一个等价条件。]

13 设 V 是内积空间，且 $T \in { \mathcal { L } } ( V )$ 是正规的。证明 $T$ 的极小多项式没有重根。

14 设 V 是复内积空间，且 $S ~ \in ~ { \mathcal { L } } ( V )$ 是等距同构。证明 S 的特征多项式中的常数项的绝对值为 1。

设 $T \in { \mathcal { L } } ( V )$ 和 $\nu \in V .$

(a) 证明存在唯一一个次数最小的首一多项式 $p$，使得 $p ( T ) \nu = 0$

(b) 证明 p 整除 $T .$ 的极小多项式

设 V 是内积空间，且 $T \in { \mathcal { L } } ( V )$。设

$$
a _ {0} + a _ {1} z + a _ {2} z ^ {2} + \dots + a _ {m - 1} z ^ {m - 1} + z ^ {m}
$$

是 T 的极小多项式。证明

$$
\overline {{a _ {0}}} + \overline {{a _ {1}}} z + \overline {{a _ {2}}} z ^ {2} + \dots + \overline {{a _ {m - 1}}} z ^ {m - 1} + z ^ {m}
$$

是 $T ^ { * }$ 的极小多项式

设 $\mathbf { F } = \mathbf { C }$ 和 $T \in { \mathcal { L } } ( V )$。设 $T$ 的极小多项式的次数为 dim V。证明 $T$ 的特征多项式等于 T 的极小多项式。

设 $a _ { 0 } , \dotsc , a _ { n - 1 } \in \mathbf { C }$。求 $\mathbf { C } ^ { n }$ 上的算子的极小多项式和特征多项式，该算子（关于标准基）的矩阵为

$$
\left( \begin{array}{c c c c c} 0 & & & & - a _ {0} \\ 1 & 0 & & & - a _ {1} \\ & 1 & \ddots & & - a _ {2} \\ & & \ddots & & \vdots \\ & & & 0 & - a _ {n - 2} \\ & & & 1 & - a _ {n - 1} \end{array} \right).
$$

[上面的习题表明，每个首一多项式都是某个算子的特征多项式。]

假设 $V$ 是复向量空间，且 $T \in { \mathcal { L } } ( V )$。假设关于 V 的某个基，$T$ 的矩阵是上三角的，且该矩阵的对角线上为 $\lambda _ { 1 } , \ldots , \lambda _ { n }$。证明 $T$ 的特征多项式是 $( z - \lambda _ { 1 } ) \cdots ( z - \lambda _ { n } )$

假设 V 是复向量空间，且 $V _ { 1 } , \ldots , V _ { m }$ 是 V 的非零子空间，使得 $V = V _ { 1 } \oplus \cdots \oplus V _ { m }$。假设 $T \in { \mathcal { L } } ( V )$，且每个 $V _ { j }$ 在 T 下不变。对每个 $j$，令 $p _ { j }$ 表示 $T | _ { V _ { j } }$ 的特征多项式。证明 $T$ 的特征多项式等于 $p _ { 1 } \cdots p _ { m }$

## 8.D 若尔当形

我们知道，如果 V 是复向量空间，那么对每个 $T \in { \mathcal { L } } ( V )$，都存在 V 的一个基，使得 $T$ 关于该基具有一个良好的上三角矩阵（见 8.29）。在本节中我们将看到，我们可以做得更好——存在 V 的一个基，使得 $T$ 的矩阵除对角线上以及紧邻对角线上方的那条线之外，其余位置全为 $0 \mathrm { { ^ \circ } s }$。

我们首先来看两个幂零算子的例子。

8.53 例 令 $N \in \mathcal { L } ( \mathbf { F } ^ { 4 } )$ 为由 $N ( z _ { 1 } , z _ { 2 } , z _ { 3 } , z _ { 4 } ) = ( 0 , z _ { 1 } , z _ { 2 } , z _ { 3 } ) .$ 定义的幂零算子。

如果 $\boldsymbol { \nu } = ( 1 , 0 , 0 , 0 )$，那么 $N ^ { 3 } \nu , N ^ { 2 } \nu , N \nu , \nu$ 是 $\mathbf { F } ^ { 4 }$ 的一个基。N 关于这个基的矩阵是

$$
\left( \begin{array}{c c c c} 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 0 & 0 & 0 \end{array} \right)
$$

下一个幂零算子的例子比上面的例子具有更复杂的行为。

8.54 例 设 $N \in \mathcal { L } ( \mathbf { F } ^ { 6 } )$ 是由

$$
N (z _ {1}, z _ {2}, z _ {3}, z _ {4}, z _ {5}, z _ {6}) = (0, z _ {1}, z _ {2}, 0, z _ {4}, 0).
$$

定义的幂零算子。与上一个例子中幂零算子的良好行为不同，对于这个幂零算子，不存在向量 $\nu \in \mathbf { \Gamma } \mathbf { F } ^ { 6 }$ 使得 $N ^ { 5 } \nu , N ^ { 4 } \nu , N ^ { 3 } \nu , N ^ { 2 } \nu , N \nu , \nu$ 是 $\mathbf { F } ^ { 6 }$ 的基。然而，如果我们取 $\nu _ { 1 } = ( 1 , 0 , 0 , 0 , 0 , 0 ) , \nu _ { 2 } = ( 0 , 0 , 0 , 1 , 0 , 0 )$ 和 $\nu _ { 3 } = ( 0 , 0 , 0 , 0 , 0 , 1 )$，那么 $N ^ { 2 } \nu _ { 1 } , N \nu _ { 1 } , \nu _ { 1 } , N \nu _ { 2 } , \nu _ { 2 } , \nu _ { 3 }$ 是 $\mathbf { F } ^ { 6 }$ 的基。N 关于这个基的矩阵是

$$
\left( \begin{array}{c c c c} \left( \begin{array}{c c c} 0 & 1 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0 \end{array} \right) & \left( \begin{array}{c c} 0 & 1 \\ 0 & 0 \end{array} \right) & \left( \begin{array}{c c} 0 \\ 0 \end{array} \right) \\ 0 & 0 & 0 \end{array} \right).
$$

这里内部矩阵被分块标出，以表明我们可以把上面的 6 乘 6 矩阵看作一个分块对角矩阵，它由一个对角线上方为 $1 \mathrm { { } ^ { \bullet } s }$、其余位置为 $0 ^ { \circ } \mathrm { s }$ 的 3 乘 3 块，一个对角线上方为 1、其余位置为 $0 ^ { \circ } \mathrm { s }$ 的 2 乘 2 块，以及一个包含 0 的 1 乘 1 块组成。

我们的下一个结果表明，每个幂零算子 $N \in { \mathcal { L } } ( V )$ 的行为都与前一个例子类似。具体地说，存在一个有限向量集合 $\nu _ { 1 } , \ldots , \nu _ { n } \in V$，使得 V 有一个基，由形如 $N ^ { k } \nu _ { j }$ 的向量组成，其中 j 从 1 变化到 n，k 按相反顺序从 0 变化到满足 $N ^ { m _ { j } } \nu _ { j } \neq 0$ 的最大非负整数 $m _ { j }$。关于下一个结果的矩阵解释，见 8.60 证明的第一部分。

## 8.55 对应于幂零算子的基

假设 $N \in { \mathcal { L } } ( V )$ 是幂零的。那么存在向量 $\nu _ { 1 } , \ldots , \nu _ { n } \in V$ 和非负整数 $m _ { 1 } , \ldots , m _ { n }$，使得

(a)

$N ^ { m _ { 1 } } \nu _ { 1 } , \dots , N \nu _ { 1 } , \nu _ { 1 } , \dots , N ^ { m _ { n } } \nu _ { n } , \dots , N \nu _ { n } , \nu _ { n }$ 是 V 的一个基；

$$
N ^ {m _ {1} + 1} v _ {1} = \dots = N ^ {m _ {n} + 1} v _ {n} = 0.\tag{b}
$$

证明 我们将对 dim V 进行归纳来证明这个结果。首先注意，如果 dim $V = 1$，则所要求的结果显然成立（在这种情况下，唯一的幂零算子是 0 算子，因此取 $\nu _ { 1 }$ 为任意非零向量，并取 $m _ { 1 } = 0 )$）。现在假设 dim $V > 1$，并且所要求的结果对所有维数更小的向量空间成立。

因为 N 是幂零的，所以 N 不是单射的。因此 N 不是满射的（由 3.69），从而 range N 是 V 的一个维数小于 V 的子空间。于是我们可以把归纳假设应用于限制算子 $N | _ { \mathrm { r a n g e } N } \in \mathcal { L } ( \mathrm { r a n g e } N )$ 。［我们可以忽略 range $N = \{ 0 \}$ 的平凡情形，因为在这种情形下 N 是 0 算子，我们可以选取 $\nu _ { 1 } , \ldots , \nu _ { n }$ 为 V 的任意一组基，并取 $m _ { 1 } = \cdots = m _ { n } = 0$ 得到所需结果。］

将归纳假设应用于 $N | _ { \mathrm { r a n g e } N }$ ，存在向量 $\nu _ { 1 } , \ldots , \nu _ { n } \in \mathrm { r a n g e } N$ 和非负整数 $m _ { 1 } , \ldots , m _ { n }$ ，使得

$$
N ^ {m _ {1}} v _ {1}, \ldots , N v _ {1}, v _ {1}, \ldots , N ^ {m _ {n}} v _ {n}, \ldots , N v _ {n}, v _ {n}\tag{8.56}
$$

是 range N 的一组基，并且

$$
N ^ {m _ {1} + 1} v _ {1} = \dots = N ^ {m _ {n} + 1} v _ {n} = 0.
$$

因为每个 $\nu _ { j }$ 都在 range N 中，所以对每个 j 存在 $u _ { j } ~ \in ~ V$ 使得 $\nu _ { j } = N u _ { j }$ 。于是对每个 j 和每个非负整数 k 都有 $N ^ { k + 1 } u _ { j } = N ^ { k } \nu _ { j }$ 。我们现在断言

$$
N ^ {m _ {1} + 1} u _ {1}, \dots , N u _ {1}, u _ {1}, \dots , N ^ {m _ {n} + 1} u _ {n}, \dots , N u _ {n}, u _ {n}\tag{8.57}
$$

是 V 中一个线性无关的向量列表。为验证这一断言，假设 8.57 的某个线性组合等于 0。对该线性组合作用 N，我们得到 8.56 的一个等于 0 的线性组合。然而，列表 8.56 是线性无关的，因此我们原来对 8.57 的线性组合中除向量

$$
N ^ {m _ {1} + 1} u _ {1}, \dots , N ^ {m _ {n} + 1} u _ {n},
$$

它们等于向量

$$
N ^ {m _ {1}} v _ {1}, \ldots , N ^ {m _ {n}} v _ {n}.
$$

再次利用列表 8.56 的线性无关性，我们得出这些系数也等于 0，从而完成了对列表 8.57 线性无关的证明。

现在将 8.57 扩充为 V 的一个基

$$
8. 5 8 N ^ {m _ {1} + 1} u _ {1}, \dots , N u _ {1}, u _ {1}, \dots , N ^ {m _ {n} + 1} u _ {n}, \dots , N u _ {n}, u _ {n}, w _ {1}, \dots , w _ {p}
$$

（根据 2.33 这是可能的）。每个 $N w _ { j }$ 都在 N 的值域中，因而在 8.56 的张成中。列表 8.56 中的每个向量都等于 N 作用于列表 8.57 中某个向量的结果。因此存在 8.57 的张成中的 $x _ { j }$，使得 $N w _ { j } = N x _ { j }$。现在令

$$
u _ {n + j} = w _ {j} - x _ {j}.
$$

则 $N u _ { n + j } = 0$。此外，

$$
N ^ {m _ {1} + 1} u _ {1}, \dots , N u _ {1}, u _ {1}, \dots , N ^ {m _ {n} + 1} u _ {n}, \dots , N u _ {n}, u _ {n}, u _ {n + 1}, \dots , u _ {n + p}
$$

张成 V，因为它的张成包含每个 $x _ { j }$ 和每个 $u _ { n + j }$，因而包含每个 $w _ { j }$（并且因为 8.58 张成 $V )$）。

因此，上述张成列表是 V 的一个基，因为它与基 8.58 长度相同（这里我们使用了 2.42）。这个基具有所需的形式，从而完成了证明。

```txt
法国数学家 Camille Jordan（1838–1922）于 1870 年首次发表了 8.60 的证明。
```

在下一个定义中，每个 $A _ { j }$ 的对角线填有 $T ,$ 的某个特征值 $\lambda _ { j }$，$A _ { j }$ 的对角线正上方的那条线填有 $1 \mathrm { { } } \mathrm { { } } \mathrm { { s } }$，而所有

$A _ { j }$ 中的其他元素为 0（要理解为什么每个 $\lambda _ { j }$ 都是 $T ,$ 的特征值，参见 5.32）。$\lambda _ { j } \mathrm { ' s }$ 不必互不相同。此外，$A _ { j }$ 可以是一个 1 行 1 列的矩阵 $( \lambda _ { j } )$，只包含 $T .$ 的一个特征值。

## 8.59 定义 若尔当基

设 $T \in { \mathcal { L } } ( V )$。V 的一个基称为 T 的若尔当基，如果 T 关于这个基有分块对角矩阵

$$
\left( \begin{array}{c c c} A _ {1} & & 0 \\ & \ddots & \\ 0 & & A _ {p} \end{array} \right),
$$

其中每个 $A _ { j }$ 都是如下形式的上三角矩阵：

$$
A _ {j} = \left( \begin{array}{c c c c} \lambda_ {j} & 1 & & 0 \\ & \ddots & \ddots & \\ & & \ddots & 1 \\ 0 & & & \lambda_ {j} \end{array} \right).
$$

## 8.60 若尔当形

设 $V$ 是复向量空间。若 $T \in { \mathcal { L } } ( V )$，则 V 有一个基是 T 的若尔当基。

证明 首先考虑一个幂零算子 $N ~ \in ~ { \mathcal { L } } ( V )$ 以及由 8.55 给出的向量 $\nu _ { 1 } , \dots , \nu _ { n } \in V$。对每个 $j$，注意 N 把列表 $N ^ { m _ { j } } \nu _ { j } , \ldots , N \nu _ { j } , \nu _ { j }$ 中的第一个向量映到 0，并且 N 把这个列表中除第一个向量之外的每个向量映到前一个向量。换句话说，8.55 给出了 V 的一个基，使得 $N$ 关于这个基有分块对角矩阵，其中对角线上的每个矩阵都具有如下形式：

$$
\left( \begin{array}{c c c c} 0 & 1 & & 0 \\ & \ddots & \ddots \\ & & \ddots & 1 \\ 0 & & & 0 \end{array} \right).
$$

因此，对幂零算子来说，所要的结果成立。

现在假设 $T \in { \mathcal { L } } ( V )$ 。设 $\lambda _ { 1 } , \ldots , \lambda _ { m }$ 为 $T .$ 的互异特征值。我们有广义特征空间分解

$$
V = G (\lambda_ {1}, T) \oplus \dots \oplus G (\lambda_ {m}, T),
$$

其中每个 $( T - \lambda _ { j } I ) | _ { G ( \lambda _ { j } , T ) }$ 都是幂零的（见 8.21）。因此每个 $G ( \lambda _ { j } , T )$ 的某个基是 $( T - \lambda _ { j } I ) | _ { G ( \lambda _ { m } , T ) }$ 的若尔当基（见上一段）。把这些基放在一起，就得到 V 的一个基，它是 $T .$ 的若尔当基 ■

## 习题 8.D

1 求例 8.53 中算子 N 的特征多项式与极小多项式。

2 求例 8.54 中算子 N 的特征多项式与极小多项式。

3 假设 $N \in { \mathcal { L } } ( V )$ 是幂零的。证明 N 的极小多项式是 $z ^ { m + 1 }$ ，其中 m 是 N 关于任意若尔当基的矩阵中紧挨对角线之上的线上出现的 $1 \mathrm { { } } \mathrm { { } } \mathrm { { s } }$ 的最长连续串的长度。

4 假设 $T \in { \mathcal { L } } ( V )$ 且 $\nu _ { 1 } , \ldots , \nu _ { n }$ 是 V 的一个基，它是 T 的若尔当基。描述 $T$ 关于把 $\nu \mathbf { \bar { s } }$ 的顺序颠倒后得到的基 $\nu _ { n } , \ldots , \nu _ { 1 }$ 的矩阵。

5 假设 $T \in { \mathcal { L } } ( V )$ 且 $\nu _ { 1 } , \ldots , \nu _ { n }$ 是 V 的一个基，它是 T 的若尔当基。描述 $T ^ { 2 }$ 关于这个基的矩阵。

假设 $N \in { \mathcal { L } } ( V )$ 是幂零的，且 $\nu _ { 1 } , \ldots , \nu _ { n }$ 和 $m _ { 1 } , \ldots , m _ { n }$ 如 8.55 中所述。证明 $N ^ { m _ { 1 } } \nu _ { 1 } , \ldots , N ^ { m _ { n } } \nu _ { n }$ 是 null N 的一组基。[上面的习题意味着 n（等于 dim null N）只依赖于 N，而不依赖于为 N 所选取的具体若尔当基。]

7 假设 $p , q \in { \mathcal { P } } ( \mathbf { C } )$ 是具有相同根的首一多项式，且 $q$ 是 $p$ 的多项式倍式。证明存在 $T \in { \mathcal { L } } ( C ^ { \deg q } )$，使得 $T$ 的特征多项式为 $q$，且 $T$ 的极小多项式为 $p$。

8 假设 V 是复向量空间且 $T \in { \mathcal { L } } ( V )$。证明：不存在将 V 分解为两个在 T 下不变的真子空间的直和分解，当且仅当 $T$ 的极小多项式具有形式 $( z - \lambda ) ^ { \dim V }$，其中 $\lambda \in \mathbf { C }$

![](/images/a9b188097bee4b863002e5c53b2a5c84654ceba7cbff9a5900b37a614e579b94.jpg)

![](/images/b572d657aafae238eaf3bb1ea1685ead0c7d14f0a6b04573734465701f5804ad.jpg)

第

欧几里得讲解几何（出自《雅典学院》，拉斐尔约 1510 年绘）。