## Linear Maps

So far our attention has focused on vector spaces. No one gets excited about vector spaces. The interesting part of linear algebra is the subject to which we now turn—linear maps.

In this chapter we will frequently need another vector space, which we will call W, in addition to V. Thus our standing assumptions are now as follows:

3.1 Notation F, V, W

F denotes R or C.

\- V and W denote vector spaces over F.

## LEARNING OBJECTIVES FOR THIS CHAPTER

Fundamental Theorem of Linear Maps

the matrix of a linear map with respect to given bases

isomorphic vector spaces

product spaces

quotient spaces

the dual space of a vector space and the dual of a linear map

## 3.A The Vector Space ofLinear Maps

## Definition and Examples of Linear Maps

Now we are ready for one of the key definitions in linear algebra.

## 3.2 Definition linear map

A linear map from V to W is a function $T \colon V \to W$ with the following properties:

additivity

$$
T (u + v) = T u + T v \text {   for   all   } u, v \in V;
$$

homogeneity

$$
T (\lambda v) = \lambda (T v) \text {   for   all   } \lambda \in \mathbf {F} \text {   and   all   } v \in V.
$$

Some mathematicians use the term linear transformation, which means the same as linear map.

Note that for linear maps we often use the notation Tv as well as the more standard functional notation $T ( \nu )$

## 3.3 Notation ${ \mathcal { L } } ( V , W )$

The set of all linear maps from V to W is denoted ${ \mathcal { L } } ( V , W )$

Let’s look at some examples of linear maps. Make sure you verify that each of the functions defined below is indeed a linear map:

## 3.4 Example linear maps

## zero

In addition to its other uses, we let the symbol 0 denote the function that takes each element of some vector space to the additive identity of another vector space. To be specific, $0 \in \mathcal { L } ( V , W )$ is defined by

$$
0 v = 0.
$$

The 0 on the left side of the equation above is a function from V to W, whereas the 0 on the right side is the additive identity in W. As usual, the context should allow you to distinguish between the many uses of the symbol 0.

## identity

The identity map, denoted I, is the function on some vector space that takes each element to itself. To be specific, $I \in { \mathcal { L } } ( V , V )$ is defined by

$$
I v = v.
$$

## differentiation

Define $D \in \mathcal { L } \big ( \mathcal { P } ( \mathbf { R } ) , \mathcal { P } ( \mathbf { R } ) \big )$ by

$$
D p = p ^ {\prime}.
$$

The assertion that this function is a linear map is another way of stating a basic result about differentiation: $( f + g ) ^ { \prime } = f ^ { \prime } + g ^ { \prime }$ and $( \lambda f ) ^ { \prime } = \lambda f ^ { \prime }$ whenever $f , g$ are differentiable and - is a constant.

## integration

Define $T \in \mathcal { L } ( \mathcal { P } ( { \bf R } ) , { \bf R } )$ by

$$
T p = \int_ {0} ^ {1} p (x) d x.
$$

The assertion that this function is linear is another way of stating a basic result about integration: the integral of the sum of two functions equals the sum of the integrals, and the integral of a constant times a function equals the constant times the integral of the function.

## multiplication by $x ^ { 2 }$

Define $T \in \mathcal { L } \big ( \mathcal { P } ( \mathbf { R } ) , \mathcal { P } ( \mathbf { R } ) \big )$ by

$$
(T p) (x) = x ^ {2} p (x)
$$

for $x \in \mathbf { R }$

## backward shift

Recall that $\mathbf { F } ^ { \infty }$ denotes the vector space of all sequences of elements of F. Define $T \in \mathcal { L } ( \mathbf { F } ^ { \infty } , \mathbf { F } ^ { \infty } )$ by

$$
T (x _ {1}, x _ {2}, x _ {3}, \ldots) = (x _ {2}, x _ {3}, \ldots).
$$

from ${ \mathbf { R } } ^ { 3 }$ to ${ \bf R } ^ { 2 }$

Define $T \in \mathcal { L } ( \mathbf { R } ^ { 3 } , \mathbf { R } ^ { 2 } )$ by

$$
T (x, y, z) = (2 x - y + 3 z, 7 x + 5 y - 6 z).
$$

## from $\mathbf { F } ^ { n }$ to $\mathbf { F } ^ { m }$

Generalizing the previous example, let m and n be positive integers, let $A _ { j , k } \in \mathbf { F }$ for $j = 1 , \dots ,$ m and $k = 1 , \ldots , n$ , and define $T \in \mathcal { L } ( \mathbf { F } ^ { n } , \mathbf { F } ^ { m } )$ by

$$
T \left(x _ {1}, \dots , x _ {n}\right) = \left(A _ {1, 1} x _ {1} + \dots + A _ {1, n} x _ {n}, \dots , A _ {m, 1} x _ {1} + \dots + A _ {m, n} x _ {n}\right)
$$

Actually every linear map from $\mathbf { F } ^ { n }$ to $\mathbf { F } ^ { m }$ is of this form.

The existence part of the next result means that we can find a linear map that takes on whatever values we wish on the vectors in a basis. The uniqueness part of the next result means that a linear map is completely determined by its values on a basis.

## 3.5 Linear maps and basis of domain

Suppose $\nu _ { 1 } , \ldots , \nu _ { n }$ is a basis of V and $w _ { 1 } , \ldots , w _ { n } \in W$ Then there exists a unique linear map $T \colon V \to W$ such that

$$
T v _ {j} = w _ {j}
$$

for each $j = 1 , \dotsc , n$

Proof First we show the existence of a linear map T with the desired property. Define $T \colon V \to W$ by

$$
T (c _ {1} v _ {1} + \dots + c _ {n} v _ {n}) = c _ {1} w _ {1} + \dots + c _ {n} w _ {n},
$$

where $c _ { 1 } , \ldots , c _ { n }$ are arbitrary elements of F. The list $\nu _ { 1 } , \ldots , \nu _ { n }$ is a basis of V, and thus the equation above does indeed define a function $T$ from V to W (because each element of V can be uniquely written in the form $c _ { 1 } \nu _ { 1 } + \cdots + c _ { n } \nu _ { n } )$

For each j , taking $c _ { j } = 1$ and the other $c \mathrm { { : } }$ equal to 0 in the equation above shows that $T \nu _ { j } = w _ { j }$

If $u , \nu \in V$ with $u = a _ { 1 } \nu _ { 1 } + \cdots + a _ { n } \nu _ { n }$ and $\nu = c _ { 1 } \nu _ { 1 } + \cdots + c _ { n } \nu _ { n }$ , then

$$
\begin{array}{r l} & T (u + v) = T \big ((a _ {1} + c _ {1}) v _ {1} + \dots + (a _ {n} + c _ {n}) v _ {n} \big) \\ & \qquad = (a _ {1} + c _ {1}) w _ {1} + \dots + (a _ {n} + c _ {n}) w _ {n} \\ & \qquad = (a _ {1} w _ {1} + \dots + a _ {n} w _ {n}) + (c _ {1} w _ {1} + \dots + c _ {n} w _ {n}) \\ & \qquad = T u + T v. \end{array}
$$

Similarly, if $\lambda \in \mathbf { F }$ and $\nu = c _ { 1 } \nu _ { 1 } + \cdots + c _ { n } \nu _ { n }$ , then

$$
\begin{array}{r l} T (\lambda v) & = T (\lambda c _ {1} v _ {1} + \dots + \lambda c _ {n} v _ {n}) \\ & = \lambda c _ {1} w _ {1} + \dots + \lambda c _ {n} w _ {n} \\ & = \lambda (c _ {1} w _ {1} + \dots + c _ {n} w _ {n}) \\ & = \lambda T v. \end{array}
$$

Thus T is a linear map from V to W.

To prove uniqueness, now suppose that $T \in { \mathcal { L } } ( V , W )$ and that $T \nu _ { j } = w _ { j }$ for $j = 1 , \dotsc , n$ . Let $c _ { 1 } , \dotsc , c _ { n } \in \mathbf { F }$ . The homogeneity of $T$ implies that $T ( c _ { j } \nu _ { j } ) = c _ { j } w _ { j }$ for $j = 1 , \dotsc , n$ . The additivity of T now implies that

$$
T (c _ {1} v _ {1} + \dots + c _ {n} v _ {n}) = c _ {1} w _ {1} + \dots + c _ {n} w _ {n}.
$$

Thus $T$ is uniquely determined on span $( \nu _ { 1 } , \ldots , \nu _ { n } )$ by the equation above. Because $\nu _ { 1 } , \ldots , \nu _ { n }$ is a basis of $V ,$ this implies that T is uniquely determined on V.

## Algebraic Operations on ${ \mathcal { L } } ( V , W )$

We begin by defining addition and scalar multiplication on ${ \mathcal { L } } ( V , W )$

## 3.6 Definition addition and scalar multiplication on ${ \mathcal { L } } ( V , W )$

Suppose S; $T \in { \mathcal { L } } ( V , W )$ and $\lambda \in \mathbf { F }$ . The sum $S + T$ and the product $\lambda T$ are the linear maps from V to W defined by

$$
(S + T) (v) = S v + T v \quad \text { and } \quad (\lambda T) (v) = \lambda (T v)
$$

for all $\nu \in V .$

You should verify that $S + T$ and $\lambda T$ as defined above are indeed linear maps. In other words, if S; $T \in { \mathcal { L } } ( V , W )$ and $\lambda \in \textbf { F }$ , then $S + T \in { \mathcal { L } } ( V , W )$ and $\lambda T \in { \mathcal { L } } ( V , W )$

Because we took the trouble to define addition and scalar multiplication on ${ \mathcal { L } } ( V , W )$ , the next result should not be a surprise.

Although linear maps are pervasive throughout mathematics, they are not as ubiquitous as imagined by some confused students who seem to think that cos is a linear mapfrom R to R when they write that cos 2x equals 2 cos x and that cos.x C y/ equals cos $x + \cos y .$

## 3.7 .V; W/ is a vector space

With the operations of addition and scalar multiplication as defined above, ${ \mathcal { L } } ( V , W )$ is a vector space.

The routine proof of the result above is left to the reader. Note that the additive identity of ${ \mathcal { L } } ( V , W )$ is the zero linear map defined earlier in this section.

Usually it makes no sense to multiply together two elements of a vector space, but for some pairs of linear maps a useful product exists. We will need a third vector space, so for the rest of this section suppose $U$ is a vector space over F.

## 3.8 Definition Product ofLinear Maps

If $T \in { \mathcal { L } } ( U , V )$ and $S \in { \mathcal { L } } ( V , W )$ then the product $S T \in { \mathcal { L } } ( U , W )$ is defined by

$$
(S T) (u) = S (T u)
$$

for $u \in U .$

In other words, $S T$ is just the usual composition $S \circ T$ of two functions, but when both functions are linear, most mathematicians write $S T$ instead of $S \circ T .$ You should verify that $S T$ is indeed a linear map from $U$ to $W$ whenever $T \in { \mathcal { L } } ( U , V )$ and $S \in { \mathcal { L } } ( V , W )$

Note that $S T$ is defined only when $T$ maps into the domain of S.

## 3.9 Algebraic properties of products of linear maps

associativity

$$
(T _ {1} T _ {2}) T _ {3} = T _ {1} (T _ {2} T _ {3})
$$

whenever $T _ { 1 } , T _ { 2 }$ , and $T _ { 3 }$ are linear maps such that the products make sense (meaning that $T _ { 3 }$ maps into the domain of $T _ { 2 }$ , and $T _ { 2 }$ maps into the domain of $T _ { 1 } )$

identity

$$
T I = I T = T
$$

whenever $T \in { \mathcal { L } } ( V , W )$ (the first I is the identity map on $V ,$ and the second I is the identity map on $W )$

distributive properties

$$
(S _ {1} + S _ {2}) T = S _ {1} T + S _ {2} T \quad \text { and } \quad S (T _ {1} + T _ {2}) = S T _ {1} + S T _ {2}
$$

whenever T $, T _ { 1 } , T _ { 2 } \in { \mathcal { L } } ( U , V )$ and $S , S _ { 1 } , S _ { 2 } \in { \mathcal { L } } ( V , W )$ .

The routine proof of the result above is left to the reader.

Multiplication of linear maps is not commutative. In other words, it is not necessarily true that $S T = T S$ , even if both sides of the equation make sense.

3.10 Example Suppose $D \in \mathcal { L } \big ( \mathcal { P } ( \mathbf { R } ) , \mathcal { P } ( \mathbf { R } ) \big )$ is the differentiation map defined in Example 3.4 and $T \in \mathcal { L } ( \mathcal { P } ( { \bf R } ) , \mathcal { P } ( { \bf R } ) )$ is the multiplication by $x ^ { 2 }$ -map defined earlier in this section. Show that $T D \neq D T .$

Solution We have

$$
\bigl ((T D) p \bigr) (x) = x ^ {2} p ^ {\prime} (x) \quad \text { but } \quad \bigl ((D T) p \bigr) (x) = x ^ {2} p ^ {\prime} (x) + 2 x p (x).
$$

In other words, differentiating and then multiplying by $x ^ { 2 }$ is not the same as multiplying by $x ^ { 2 }$ and then differentiating.

## 3.11 Linear maps take 0 to 0

Suppose T is a linear map from V to W. Then $T ( 0 ) = 0$

Proof By additivity, we have

$$
T (0) = T (0 + 0) = T (0) + T (0).
$$

Add the additive inverse of $T ( 0 )$ to each side of the equation above to conclude that $T ( 0 ) = 0$ ■

## EXERCISES 3.A

1 Suppose $b , c \in \mathbf { R }$ . Define $T \colon \mathbf { R } ^ { 3 }  \mathbf { R } ^ { 2 }$ by

$$
T (x, y, z) = (2 x - 4 y + 3 z + b, 6 x + c x y z).
$$

Show that T is linear if and only if $b = c = 0$

2 Suppose $b , c \in \mathbf { R }$ . Define $T \colon \mathcal { P } ( \mathbf { R } )  \mathbf { R } ^ { 2 }$ by

$$
T p = \left(3 p (4) + 5 p ^ {\prime} (6) + b p (1) p (2), \int_ {- 1} ^ {2} x ^ {3} p (x) d x + c \sin p (0)\right).
$$

Show that T is linear if and only if $b = c = 0$

3 Suppose $T \in \mathcal { L } ( \mathbf { F } ^ { n } , \mathbf { F } ^ { m } )$ . Show that there exist scalars $A _ { j , k } \in \mathbf { F }$ for $j = 1 , \dots ,$ m and $k = 1 , \ldots , n$ such that

$$
T \left(x _ {1}, \dots , x _ {n}\right) = \left(A _ {1, 1} x _ {1} + \dots + A _ {1, n} x _ {n}, \dots , A _ {m, 1} x _ {1} + \dots + A _ {m, n} x _ {n}\right)
$$

for every $( x _ { 1 } , \ldots , x _ { n } ) \in \mathbf { F } ^ { n }$

[The exercise above shows that T has theform promised in the last item ofExample 3.4.]

4 Suppose $T \in { \mathcal { L } } ( V , W )$ and $\nu _ { 1 } , \ldots , \nu _ { m }$ is a list of vectors in V such that $T \nu _ { 1 } , \ldots , T \nu _ { m }$ is a linearly independent list in W. Prove that $\nu _ { 1 } , \ldots , \nu _ { m }$ is linearly independent.

5 Prove the assertion in 3.7.

6 Prove the assertions in 3.9.

Show that every linear map from a 1-dimensional vector space to itself is multiplication by some scalar. More precisely, prove that if dim $V = 1$ and $T \in { \mathcal { L } } ( V , V )$ , then there exists $\lambda \in \mathbf { F }$ such that $T \nu = \lambda \nu$ for all $\nu \in V .$

Give an example of a function $\varphi : \mathbf { R } ^ { 2 }  \mathbf { R }$ such that

$$
\varphi (a v) = a \varphi (v)
$$

for all $a \in \mathbf { R }$ and all $ { \boldsymbol \nu } \in { \mathbf { R } } ^ { 2 }$ but $\varphi$ is not linear.

[The exercise above and the next exercise show that neither homogeneity nor additivity alone is enough to imply that afunction is a linear map.]

Give an example of a function $\varphi : \mathbf { C }  \mathbf { C }$ such that

$$
\varphi (w + z) = \varphi (w) + \varphi (z)
$$

for all $w , z \in \mathbf { C }$ but ' is not linear. (Here C is thought of as a complex vector space.)

[There also exists afunction $\varphi : \mathbf { R }  \mathbf { R }$ such that ' satisfies the additivity condition above but ' is not linear. However, showing the existence ofsuch afunction involves considerably more advanced tools.]

Suppose U is a subspace of V with $U \neq V .$ Suppose $S \in { \mathcal { L } } ( U , W )$ and $S \ne 0$ (which means that $S u \ne 0$ for some $u \in U )$ . Define $T \colon V \to W$ by

$$
T v = \left\{ \begin{array}{l l} S v & \text { if } v \in U, \\ 0 & \text { if } v \in V \text { and } v \notin U. \end{array} \right.
$$

Prove that T is not a linear map on V.

Suppose V is finite-dimensional. Prove that every linear map on a subspace of V can be extended to a linear map on V. In other words, show that if U is a subspace of V and $S \in { \mathcal { L } } ( U , W )$ , then there exists $T \in { \mathcal { L } } ( V , W )$ such that $T u = S u$ for all $u \in U .$

Suppose V is finite-dimensional with dim $V > 0$ , and suppose W is infinite-dimensional. Prove that ${ \mathcal { L } } ( V , W )$ is infinite-dimensional.

13 Suppose $\nu _ { 1 } , \ldots , \nu _ { m }$ is a linearly dependent list of vectors in V. Suppose also that $W \neq \{ 0 \}$ . Prove that there exist $w _ { 1 } , \dots , w _ { m } \in W$ such that no $T \in { \mathcal { L } } ( V , W )$ satisfies $T \nu _ { k } = w _ { k }$ for each $k = 1 , \ldots , m$

14 Suppose V is finite-dimensional with dim $V \geq 2$ . Prove that there exist S; $T \in { \mathcal { L } } ( V , V )$ such that $S T \ne T S$

## 3.B Null Spaces and Ranges

## Null Space and Injectivity

In this section we will learn about two subspaces that are intimately connected with each linear map. We begin with the set of vectors that get mapped to 0.

## 3.12 Definition null space, null T

For $T \in { \mathcal { L } } ( V , W )$ , the null space of T, denoted null T, is the subset of V consisting of those vectors that T maps to 0:

$$
\operatorname{null} T = \{v \in V: T v = 0 \}.
$$

## 3.13 Example null space

If T is the zero map from V to W, in other words if $T \nu = 0$ for every $\nu \in V ,$ then null $T = V .$

\- Suppose $\varphi \in \mathcal L ( \mathbf C ^ { 3 } , \mathbf F )$ is defined by $\varphi ( z _ { 1 } , z _ { 2 } , z _ { 3 } ) = z _ { 1 } + 2 z _ { 2 } + 3 z _ { 3 }$ Then null $\varphi = \{ ( z _ { 1 } , z _ { 2 } , z _ { 3 } ) \in \mathbf { C } ^ { 3 } : z _ { 1 } + 2 z _ { 2 } + 3 z _ { 3 } = 0 \}$ . A basis of null ' is $( - 2 , 1 , 0 ) , ( - 3 , 0 , 1 )$

\- Suppose $D \in \mathcal { L } \big ( \mathcal { P } ( \mathbf { R } ) , \mathcal { P } ( \mathbf { R } ) \big )$ is the differentiation map defined by $\begin{array} { r } { D p = p ^ { \prime } . } \end{array}$ - The only functions whose derivative equals the zero function are the constant functions. Thus the null space of D equals the set of constant functions.

\- Suppose $T \in \mathcal { L } ( \mathcal { P } ( \mathbf { R } ) , \mathcal { P } ( \mathbf { R } ) )$ is the multiplication by $x ^ { 2 }$ map defined by $( T p ) ( x ) = x ^ { 2 } p ( x )$ . The only polynomial $p$ such that $x ^ { 2 } p ( x ) = 0$ for all $x \in \mathbf { R }$ is the 0 polynomial. Thus null $T = \{ 0 \}$

\- Suppose $T \in \mathcal { L } ( \mathbf { F } ^ { \infty } , \mathbf { F } ^ { \infty } )$ is the backward shift defined by

$$
T (x _ {1}, x _ {2}, x _ {3}, \ldots) = (x _ {2}, x _ {3}, \ldots).
$$

Clearly $T ( x _ { 1 } , x _ { 2 } , x _ { 3 } , . . . )$ equals 0 if and only if $x _ { 2 } , x _ { 3 } , \ldots .$ : are all 0. Thus in this case we have null $T = \{ ( a , 0 , 0 , \ldots ) : a \in \mathbf { F } \}$

The next result shows that the null space of each linear map is a subspace of the domain. In particular, 0 is in the null space of every linear map.

Some mathematicians use the term kernel instead of null space. The word “null” means zero. Thus the term “null space”should remind you ofthe connection to 0.

## 3.14 The null space is a subspace

Suppose $T \in { \mathcal { L } } ( V , W )$ . Then null T is a subspace of V.

Proof Because T is a linear map, we know that $T ( 0 ) = 0 ( \mathrm { b y } 3 . 1 1 )$ . Thus $0 \in$ null T.

Suppose u; $\nu \in$ null T. Then

$$
T (u + v) = T u + T v = 0 + 0 = 0.
$$

Hence $u + \nu \in$ null T. Thus null T is closed under addition.

Suppose u 2 null T and $\lambda \in \mathbf { F }$ . Then

$$
T (\lambda u) = \lambda T u = \lambda 0 = 0.
$$

Hence $\lambda u \in$ null T. Thus null T is closed under scalar multiplication.

```txt
Take another look at the null spaces that were computed in Example 3.13 and note that all of them are subspaces.
```

We have shown that null T contains 0 and is closed under addition and scalar multiplication. Thus null T is a subspace of V (by 1.34). ■

As we will soon see, for a linear map the next definition is closely connected to the null space.

## 3.15 Definition injective

A function $T \colon V \to W$ is called injective if $T u = T \nu$ implies $u = \nu .$

Many mathematicians use the term one-to-one, which means the same as injective.

The definition above could be rephrased to say that $T$ is injective if $u \ne \nu$ implies that $T u \ne T \nu$ . In other words, T is injective if it maps distinct inputs to distinct outputs.

The next result says that we can check whether a linear map is injective by checking whether 0 is the only vector that gets mapped to 0. As a simple application of this result, we see that of the linear maps whose null spaces we computed in 3.13, only multiplication by $x ^ { 2 }$ is injective (except that the zero map is injective in the special case $V = \{ 0 \} )$

## 3.16 Injectivity is equivalent to null space equals f0g

Let $T \in { \mathcal { L } } ( V , W )$ . Then $T$ is injective if and only if null $T = \{ 0 \}$

Proof First suppose T is injective. We want to prove that null $T = \{ 0 \}$ . We already know that $\{ 0 \} \subset$ null T (by 3.11). To prove the inclusion in the other direction, suppose $\nu \in$ null T. Then

$$
T (v) = 0 = T (0).
$$

Because T is injective, the equation above implies that $\nu = 0$ . Thus we can conclude that null $T = \{ 0 \}$ , as desired.

To prove the implication in the other direction, now suppose null $T = \{ 0 \}$ We want to prove that T is injective. To do this, suppose $u , \nu \in \ V$ and $T u = T \nu$ . Then

$$
0 = T u - T v = T (u - v).
$$

Thus $u - \nu$ is in null T, which equals f0g. Hence $u - \nu = 0$ , which implies that $u = \nu$ . Hence T is injective, as desired. ■

## Range and Surjectivity

Now we give a name to the set of outputs of a function.

## 3.17 Definition range

For T a function from V to W, the range of T is the subset of $W$ consisting of those vectors that are of the form $T \nu$ for some $\nu \in V$

$$
\text { range } T = \{T v: v \in V \}.
$$

## 3.18 Example range

\- If T is the zero map from V to W, in other words if $T \nu = 0$ for every $\nu \in V ,$ then range $T = \{ 0 \}$

\- Suppose $T \in \mathcal { L } ( \mathbf { R } ^ { 2 } , \mathbf { R } ^ { 3 } )$ is defined by $T ( x , y ) = ( 2 x , 5 y , x + y )$ then range $T = \{ ( 2 x , 5 y , x + y ) : x , y \in \mathbf { R } \}$ . A basis of range T is $( 2 , 0 , 1 ) , ( 0 , 5 , 1 )$

\- Suppose $D \in \mathcal { L } \big ( \mathcal { P } ( \mathbf { R } ) , \mathcal { P } ( \mathbf { R } ) \big )$ is the differentiation map defined by $\begin{array} { r } { D p \ = \ p ^ { \prime } . } \end{array}$ - Because for every polynomial $q \ \in \ \mathcal { P } ( \mathbf { R } )$ there exists a polynomial $p \in \mathcal { P } ( \mathbf { R } )$ such that $p ^ { \prime } = q$ , the range of $D$ is ${ \mathcal { P } } ( \mathbf { R } )$

```txt
Some mathematicians use the word image, which means the same as range.
```

The next result shows that the range of each linear map is a subspace of the vector space into which it is being mapped.

## 3.19 The range is a subspace

If $T \in { \mathcal { L } } ( V , W )$ , then range T is a subspace of $W .$

Proof Suppose $T \in { \mathcal { L } } ( V , W )$ . Then $T ( 0 ) = 0 ( \mathrm { b y } 3 . 1 1 )$ , which implies that $0 \in$ range T.

If $w _ { 1 } , w _ { 2 } \in \mathrm { r a n g e } T ;$ then there exist $\nu _ { 1 } , \nu _ { 2 } \in V$ such that $T \nu _ { 1 } = w _ { 1 }$ and $T \nu _ { 2 } = w _ { 2 }$ . Thus

$$
T (v _ {1} + v _ {2}) = T v _ {1} + T v _ {2} = w _ {1} + w _ {2}.
$$

Hence $w _ { 1 } + w _ { 2 } \in \mathrm { r a n g e } T .$ Thus range T is closed under addition.

If $w \in$ range T and $\lambda \in \mathbf { F }$ , then there exists $\nu \in V$ such that $T \nu = w .$ Thus

$$
T (\lambda v) = \lambda T v = \lambda w.
$$

Hence $\lambda w \in$ range T. Thus range $T$ is closed under scalar multiplication.

We have shown that range $T$ contains 0 and is closed under addition and scalar multiplication. Thus range $T$ is a subspace of W (by 1.34). ■

3.20 Definition surjective

A function $T \colon V \to W$ is called surjective if its range equals W.

To illustrate the definition above, note that of the ranges we computed in 3.18, only the differentiation map is surjective (except that the zero map is surjective in the special case $W = \{ 0 \}$

```txt
Many mathematicians use the term onto, which means the same as surjective.
```

Whether a linear map is surjective depends on what we are thinking of as the vector space into which it maps.

3.21 Example The differentiation map $D \in \mathcal { L } \big ( \mathcal { P } _ { 5 } ( \mathbf { R } ) , \mathcal { P } _ { 5 } ( \mathbf { R } ) \big )$ defined by $D p = p ^ { \prime }$ -is not surjective, because the polynomial $x ^ { 5 }$ is not in the range of D. However, the differentiation map $S \in \mathcal { L } ( \mathcal { P } _ { 5 } ( \mathbf { R } ) , \mathcal { P } _ { 4 } ( \mathbf { R } ) )$ defined by $S p \ = \ p ^ { \prime }$ -is surjective, because its range equals ${ \mathcal { P } } _ { 4 } ( \mathbf { R } )$ , which is now the vector space into which S maps.

## Fundamental Theorem of Linear Maps

The next result is so important that it gets a dramatic name.

## 3.22 Fundamental Theorem of Linear Maps

Suppose V is finite-dimensional and $T \in { \mathcal { L } } ( V , W )$ Then range $T$ is finite-dimensional and

$$
\dim V = \dim \text {   null   } T + \dim \text {   range   } T.
$$

Proof Let $u _ { 1 } , \ldots , u _ { m }$ be a basis of null $T$ ; thus dim null $T = m$ . The linearly independent list $u _ { 1 } , \ldots , u _ { m }$ can be extended to a basis

$$
u _ {1}, \dots , u _ {m}, v _ {1}, \dots , v _ {n}
$$

of $V$ (by 2.33). Thus dim $V = m + n$ . To complete the proof, we need only show that range $T$ is finite-dimensional and dim range $T = n$ . We will do this by proving that $T \nu _ { 1 } , \ldots , T \nu _ { n }$ is a basis of range $T .$

Let $\nu \in V .$ . Because $u _ { 1 } , \ldots , u _ { m } , \nu _ { 1 } , \ldots , \nu _ { n }$ spans $V ,$ we can write

$$
v = a _ {1} u _ {1} + \dots + a _ {m} u _ {m} + b _ {1} v _ {1} + \dots + b _ {n} v _ {n},
$$

where the $a \mathrm { { : } } \mathrm { { s } }$ and $b ^ { \prime } s$ are in F. Applying $T$ to both sides of this equation, we get

$$
T v = b _ {1} T v _ {1} + \dots + b _ {n} T v _ {n},
$$

where the terms of the form $T u _ { j }$ disappeared because each $u _ { j }$ is in null $T .$ The last equation implies that $T \nu _ { 1 } , \ldots , T \nu _ { n }$ spans range $T .$ In particular, range $T$ is finite-dimensional.

To show $T \nu _ { 1 } , \ldots , T \nu _ { n }$ is linearly independent, suppose $c _ { 1 } , \ldots , c _ { n } \in \mathbf { F }$ and

$$
c _ {1} T v _ {1} + \dots + c _ {n} T v _ {n} = 0.
$$

Then

$$
T (c _ {1} v _ {1} + \dots + c _ {n} v _ {n}) = 0.
$$

Hence

$$
c _ {1} v _ {1} + \dots + c _ {n} v _ {n} \in \text { null } T.
$$

Because $u _ { 1 } , \ldots , u _ { m }$ spans null $T ,$ we can write

$$
c _ {1} v _ {1} + \dots + c _ {n} v _ {n} = d _ {1} u _ {1} + \dots + d _ {m} u _ {m},
$$

where the $d \mathrm { ^ { \bullet } s }$ are in F. This equation implies that all the $c \mathbf { \ ' } _ { \mathbf { S } }$ (and $d \mathrm { \hat { s } ) }$ are 0 (because $u _ { 1 } , \ldots , u _ { m } , \nu _ { 1 } , \ldots , \nu _ { n }$ is linearly independent). Thus $T \nu _ { 1 } , \ldots , T \nu _ { n }$ is linearly independent and hence is a basis of range $T ,$ as desired. ■

Now we can show that no linear map from a finite-dimensional vector space to a “smaller” vector space can be injective, where “smaller” is measured by dimension.

## 3.23 A map to a smaller dimensional space is not injective

Suppose V and W are finite-dimensional vector spaces such that dim V > dim W. Then no linear map from V to W is injective.

Proof Let $T \in { \mathcal { L } } ( V , W )$ . Then

$$
\begin{array}{l} \dim \text { null } T = \dim V - \dim \text { range } T \\ \qquad \qquad \geq \dim V - \dim W \\ \qquad > 0, \end{array}
$$

where the equality above comes from the Fundamental Theorem of Linear Maps (3.22). The inequality above states that dim null $T > 0$ . This means that null T contains vectors other than 0. Thus T is not injective (by 3.16).

The next result shows that no linear map from a finite-dimensional vector space to a “bigger” vector space can be surjective, where “bigger” is measured by dimension.

## 3.24 A map to a larger dimensional space is not surjective

Suppose V and W are finite-dimensional vector spaces such that dim V < dim W. Then no linear map from V to W is surjective.

## Proof Let $T \in { \mathcal { L } } ( V , W )$ . Then

$$
\begin{array}{r l} \dim \text { range } T & = \dim V - \dim \text { null } T \\ & \leq \dim V \\ & <   \dim W, \end{array}
$$

where the equality above comes from the Fundamental Theorem of Linear Maps (3.22). The inequality above states that dim range $T <$ dim W. This means that range T cannot equal W. Thus T is not surjective. ■

As we will now see, 3.23 and 3.24 have important consequences in the theory of linear equations. The idea here is to express questions about systems of linear equations in terms of linear maps.

3.25 Example Rephrase in terms of a linear map the question of whether a homogeneous system of linear equations has a nonzero solution.

## Solution

Fix positive integers m and n, and let $A _ { j , k } \in \textbf { F }$ for $\ j ^ { \mathrm { ~ ~ } } = \ 1 , \ldots , m$ and $k = 1 , \ldots , n$ . Consider the homogeneous system of linear equations

Homogeneous, in this context, means that the constant term on the right side of each equation below is 0.

$$
\sum_ {k = 1} ^ {n} A _ {1, k} x _ {k} = 0
$$

$$
\sum_ {k = 1} ^ {n} A _ {m, k} x _ {k} = 0.
$$

Obviously $x _ { 1 } = \cdots = x _ { n } = 0$ is a solution of the system of equations above; the question here is whether any other solutions exist.

Define $T \colon \mathbf { F } ^ { n }  \mathbf { F } ^ { m }$ by

$$
T (x _ {1}, \dots , x _ {n}) = (\sum_ {k = 1} ^ {n} A _ {1, k} x _ {k}, \dots , \sum_ {k = 1} ^ {n} A _ {m, k} x _ {k}).
$$

The equation $T ( x _ { 1 } , \dots , x _ { n } ) = 0$ (the 0 here is the additive identity in $\mathbf { F } ^ { m }$ namely, the list of length m of all $\mathrm { 0 ^ { \circ } s ) }$ is the same as the homogeneous system of linear equations above.

Thus we want to know if null T is strictly bigger than $\{ 0 \}$ . In other words, we can rephrase our question about nonzero solutions as follows (by 3.16): What condition ensures that T is not injective?

## 3.26 Homogeneous system of linear equations

A homogeneous system of linear equations with more variables than equations has nonzero solutions.

Proof Use the notation and result from the example above. Thus $T$ is a linear map from $\mathbf { F } ^ { n }$ to $\mathbf { F } ^ { m }$ , and we have a homogeneous system of m linear equations with n variables $x _ { 1 } , \ldots , x _ { n }$ . From 3.23 we see that T is not injective if $n > m$ ■

Example of the result above: a homogeneous system of four linear equations with five variables has nonzero solutions.

3.27 Example Consider the question of whether an inhomogeneous system of linear equations has no solutions for some choice of the constant terms. Rephrase this question in terms of a linear map.

Solution Fix positive integers m and $n _ { \mathrm { : } }$ , and let $A _ { j , k } \in \mathbf { F }$ for $j = 1 , \dots , m$ and $k = 1 , \ldots , n$ . For $c _ { 1 } , \ldots , c _ { m } \in \mathbf { F }$ , consider the system of linear equations

$$
\sum_ {k = 1} ^ {n} A _ {1, k} x _ {k} = c _ {1}
$$

3.28

$$
\sum_ {k = 1} ^ {n} A _ {m, k} x _ {k} = c _ {m}.
$$

The question here is whether there is some choice of $c _ { 1 } , \ldots , c _ { m } \in \mathbf { F }$ such that no solution exists to the system above.

Define $T \colon \mathbf { F } ^ { n }  \mathbf { F } ^ { m }$ by

$$
T (x _ {1}, \dots , x _ {n}) = (\sum_ {k = 1} ^ {n} A _ {1, k} x _ {k}, \dots , \sum_ {k = 1} ^ {n} A _ {m, k} x _ {k}).
$$

The equation $T ( x _ { 1 } , \ldots , x _ { n } ) = ( c _ { 1 } , \ldots , c _ { m } )$ is the same as the system of equations 3.28. Thus we want to know if range $T \neq \mathbf { F } ^ { m }$ . Hence we can rephrase our question about not having a solution for some choice of $c _ { 1 } , \ldots , c _ { m } \in \mathbf { F }$ as follows: What condition ensures that $T$ is not surjective?

## 3.29 Inhomogeneous system of linear equations

An inhomogeneous system of linear equations with more equations than variables has no solution for some choice of the constant terms.

Our results about homogeneous systems with more variables than equations and inhomogeneous systems with more equations than variables (3.26 and 3.29) are often proved using Gaussian elimination. The abstract approach taken here leads to cleaner proofs.

Proof Use the notation and result from the example above. Thus $T$ is a linear map from $\mathbf { F } ^ { n }$ to $\mathbf { F } ^ { m }$ , and we have a system of m equations with n variables $x _ { 1 } , \ldots , x _ { n }$ . From 3.24 we see that $T$ is not surjective if $n < m$ ■

Example of the result above: an inhomogeneous system of five linear

equations with four variables has no solution for some choice of the constant terms.

1 Give an example of a linear map T such that dim null $T \ = \ 3$ and dim range $T = 2$

2 Suppose V is a vector space and S; $T \in { \mathcal { L } } ( V , V )$ are such that

$$
\text { range } S \subset \text { null } T.
$$

Prove that $( S T ) ^ { 2 } = 0$

3 Suppose $\nu _ { 1 } , \ldots , \nu _ { m }$ is a list of vectors in V. Define $T \in \mathcal { L } ( \mathbf { F } ^ { m } , V )$ by

$$
T (z _ {1}, \dots , z _ {m}) = z _ {1} v _ {1} + \dots + z _ {m} v _ {m}.
$$

(a) What property of T corresponds to $\nu _ { 1 } , \ldots , \nu _ { m }$ spanning V?

(b) What property of T corresponds to $\nu _ { 1 } , \ldots , \nu _ { m }$ being linearly independent?

4 Show that

$$
\{T \in \mathcal {L} (\mathbf {R} ^ {5}, \mathbf {R} ^ {4}): \dim \text { null } T > 2 \}
$$

is not a subspace of $\mathcal { L } ( \mathbf { R } ^ { 5 } , \mathbf { R } ^ { 4 } )$

5 Give an example of a linear map $T : \mathbf { R } ^ { 4 } \to \mathbf { R } ^ { 4 }$ such that

$$
\text { range } T = \text { null } T.
$$

6 Prove that there does not exist a linear map $T : \mathbb { R } ^ { 5 } \to \mathbb { R } ^ { 5 }$ such that

$$
\text { range } T = \text { null } T.
$$

7 Suppose V and W are finite-dimensional with $2 \leq \dim V \leq \dim W .$ Show that $\{ T \ \in \ { \mathcal { L } } ( V , W ) \ : \ T$ is not injectiveg is not a subspace of ${ \mathcal { L } } ( V , W )$

8 Suppose V and W are finite-dimensional with dim $V \geq \dim W \geq 2$ Show that $\{ T \in { \mathcal { L } } ( V , W ) : T$ is not surjectiveg is not a subspace of ${ \mathcal { L } } ( V , W )$

9 Suppose $T \in { \mathcal { L } } ( V , W )$ is injective and $\nu _ { 1 } , \ldots , \nu _ { n }$ is linearly independent in V. Prove that $T \nu _ { 1 } , \ldots , T \nu _ { n }$ is linearly independent in W.

10 Suppose $\nu _ { 1 } , \ldots , \nu _ { n }$ spans V and $T \in { \mathcal { L } } ( V , W )$ . Prove that the list $T \nu _ { 1 } , \ldots , T \nu _ { n }$ spans range T.

11 Suppose $S _ { 1 } , \ldots , S _ { n }$ are injective linear maps such that $S _ { 1 } S _ { 2 } \cdots S _ { n }$ makes sense. Prove that $S _ { 1 } S _ { 2 } \cdots S _ { n }$ is injective.

12 Suppose that V is finite-dimensional and that $T \in { \mathcal { L } } ( V , W )$ . Prove that there exists a subspace U of V such that $U \cap \mathrm { n u l l } T = \{ 0 \}$ and range $T = \{ T u : u \in U \}$

13 Suppose T is a linear map from $\mathbf { F } ^ { 4 }$ to $\mathbf { F } ^ { 2 }$ such that

$$
\operatorname{null} T = \left\{\left(x _ {1}, x _ {2}, x _ {3}, x _ {4}\right) \in \mathbf {F} ^ {4}: x _ {1} = 5 x _ {2} \text {   and   } x _ {3} = 7 x _ {4} \right\}.
$$

Prove that T is surjective.

14 Suppose U is a 3-dimensional subspace of $\mathbf { R } ^ { 8 }$ and that T is a linear map from $\mathbf { R } ^ { 8 }$ to $\mathbf { R } ^ { 5 }$ such that null $T = U .$ Prove that $T$ is surjective.

15 Prove that there does not exist a linear map from $\mathbf { F } ^ { 5 }$ to $\mathbf { F } ^ { 2 }$ whose null space equals

$$
\{(x _ {1}, x _ {2}, x _ {3}, x _ {4}, x _ {5}) \in \mathbf {F} ^ {5}: x _ {1} = 3 x _ {2} \text {   and   } x _ {3} = x _ {4} = x _ {5} \}.
$$

16 Suppose there exists a linear map on V whose null space and range are both finite-dimensional. Prove that V is finite-dimensional.

17 Suppose V and W are both finite-dimensional. Prove that there exists an injective linear map from V to W if and only if dim $V \leq \dim W .$

18 Suppose V and W are both finite-dimensional. Prove that there exists a surjective linear map from V onto W if and only if dim $V \geq \dim W .$

19 Suppose V and W are finite-dimensional and that U is a subspace of V. Prove that there exists $T \in { \mathcal { L } } ( V , W )$ such that null $T = U$ if and only if dim $U \geq \dim V - \dim W .$

20 Suppose W is finite-dimensional and $T \in { \mathcal { L } } ( V , W )$ . Prove that T is injective if and only if there exists $S \in { \mathcal { L } } ( W , V )$ such that $S T$ is the identity map on V.

21 Suppose V is finite-dimensional and $T \in { \mathcal { L } } ( V , W )$ . Prove that $T$ is surjective if and only if there exists $S \in { \mathcal { L } } ( W , V )$ such that $T S$ is the identity map on W.

Suppose U and V are finite-dimensional vector spaces and $S \in { \mathcal { L } } ( V , W )$ and $T \in { \mathcal { L } } ( U , V )$ . Prove that

$$
\dim \text {   null   } S T \leq \dim \text {   null   } S + \dim \text {   null   } T.
$$

Suppose U and V are finite-dimensional vector spaces and $S \in { \mathcal { L } } ( V , W )$ and $T \in { \mathcal { L } } ( U , V )$ . Prove that

$$
\dim \text { range } S T \leq \min \{\dim \text { range } S, \dim \text { range } T \}.
$$

Suppose W is finite-dimensional and $T _ { 1 } , T _ { 2 } \in \mathcal { L } ( V , W )$ . Prove that null $T _ { 1 } ~ \subset$ null $T _ { 2 }$ if and only if there exists $S \in { \mathcal { L } } ( W , W )$ such that $T _ { 2 } = S T _ { 1 }$

Suppose V is finite-dimensional and $T _ { 1 } , T _ { 2 } \in \mathcal { L } ( V , W )$ . Prove that range $T _ { 1 } \subset$ range $T _ { 2 }$ if and only if there exists $S \in { \mathcal { L } } ( V , V )$ such that $T _ { 1 } = T _ { 2 } S$

Suppose $D \in \mathcal { L } ( \mathcal { P } ( \mathbf { R } ) , \mathcal { P } ( \mathbf { R } ) )$ is such that deg $D p = ( \deg p ) - 1$ for -every nonconstant polynomial $p \in { \mathcal { P } } ( \mathbf { R } )$ . Prove that D is surjective.

[The notation D is used above to remind you ofthe differentiation map that sends a polynomial p to $p ! .$ Without knowing the formula for the derivative ofa polynomial (except that it reduces the degree by 1), you can use the exercise above to show thatfor every polynomial $q \in \mathcal { P } ( { \bf R } )$ there exists a polynomial $p \in { \mathcal { P } } ( \mathbf { R } )$ such that $p ^ { \prime } = q . ]$

Suppose $p \in { \mathcal { P } } ( \mathbf { R } )$ . Prove that there exists a polynomial $q \in { \mathcal { P } } ( \mathbf { R } )$ such that $5 q ^ { \prime \prime } + 3 q ^ { \prime } = p$

[This exercise can be done without linear algebra, but it’s morefun to do it using linear algebra.]

Suppose $T \in { \mathcal { L } } ( V , W )$ , and $w _ { 1 } , \ldots , w _ { m }$ is a basis of range T. Prove that there exist $\varphi _ { 1 } , \ldots , \varphi _ { m } \in { \mathcal { L } } ( V , \mathbf { F } )$ such that

$$
T v = \varphi_ {1} (v) w _ {1} + \dots + \varphi_ {m} (v) w _ {m}
$$

for every $\nu \in V .$

Suppose $\varphi \in \mathcal { L } ( V , \mathbf { F } )$ . Suppose $u \in V$ is not in null '. Prove that

$$
V = \operatorname{null} \varphi \oplus \{a u: a \in \mathbf {F} \}.
$$

Suppose $\varphi _ { 1 }$ and $\varphi _ { 2 }$ are linear maps from V to F that have the same null space. Show that there exists a constant $c \in \mathbf { F }$ such that $\varphi _ { 1 } = c \varphi _ { 2 }$

31 Give an example of two linear maps $T _ { 1 }$ and $T _ { 2 }$ from $\mathbf { R } ^ { 5 }$ to $\mathbf { R } ^ { 2 }$ that have the same null space but are such that $T _ { 1 }$ is not a scalar multiple of $T _ { 2 }$ .

## 3.C Matrices

## Representing a Linear Map by a Matrix

We know that if $\nu _ { 1 } , \ldots , \nu _ { n }$ is a basis of V and $T \colon V \to W$ is linear, then the values of $T \nu _ { 1 } , \ldots , T \nu _ { n }$ determine the values of T on arbitrary vectors in V (see 3.5). As we will soon see, matrices are used as an efficient method of recording the values of the $T \nu _ { j } \mathrm { ' s }$ in terms of a basis of W.

3.30 Definition matrix, $A _ { j , k }$

Let m and n denote positive integers. An m-by-n matrix A is a rectangular array of elements of F with m rows and n columns:

$$
A = \left( \begin{array}{c c c} A _ {1, 1} & \ldots & A _ {1, n} \\ \vdots & & \vdots \\ A _ {m, 1} & \ldots & A _ {m, n} \end{array} \right).
$$

The notation $A _ { j , k }$ denotes the entry in row $j$ , column $k$ of A. In other words, the first index refers to the row number and the second index refers to the column number.

Thus $A _ { 2 , 3 }$ refers to the entry in the second row, third column of a matrix A.

3.31 Example If $A = { \left( \begin{array} { l l l } { 8 } & { 4 } & { 5 - 3 i } \\ { 1 } & { 9 } & { 7 } \end{array} \right) }$ , then $A _ { 2 , 3 } = 7 .$

Now we come to the key definition in this section.

## 3.32 Definition matrix of a linear map, ${ \mathcal { M } } ( T )$

Suppose $T \in { \mathcal { L } } ( V , W )$ and $\nu _ { 1 } , \ldots , \nu _ { n }$ is a basis of V and $w _ { 1 } , \ldots , w _ { m }$ is a basis of W. The matrix of T with respect to these bases is the $m { \mathrm { - b y } } - n$ matrix ${ \mathcal { M } } ( T )$ whose entries $A _ { j , k }$ are defined by

$$
T v _ {k} = A _ {1, k} w _ {1} + \dots + A _ {m, k} w _ {m}.
$$

If the bases are not clear from the context, then the notation $\mathcal { M } \big ( T , ( \nu _ { 1 } , \dots , \nu _ { n } ) , ( w _ { 1 } , \dots , w _ { m } ) \big )$ is used.

The matrix ${ \mathcal { M } } ( T )$ of a linear map $T \in { \mathcal { L } } ( V , W )$ depends on the basis $\nu _ { 1 } , \ldots , \nu _ { n }$ of V and the basis $w _ { 1 } , \ldots , w _ { m }$ of W, as well as on T. However, the bases should be clear from the context, and thus they are often not included in the notation.

To remember how ${ \mathcal { M } } ( T )$ is constructed from $T ,$ you might write across the top of the matrix the basis vectors $\nu _ { 1 } , \ldots , \nu _ { n }$ for the domain and along the left the basis vectors $w _ { 1 } , \ldots , w _ { m }$ for the vector space into which $T$ maps, as follows:

$$
\mathcal {M} (T) = \begin{array}{c} w _ {1} \\ \vdots \\ w _ {m} \end{array} \left( \begin{array}{c c c c c} v _ {1} & \ldots & v _ {k} & \ldots & v _ {n} \\ & & A _ {1, k} & & \\ & & \vdots & & \\ & & A _ {m, k} & & \end{array} \right).
$$

In the matrix above only the $k ^ { \mathrm { { t h } } }$ column is shown. Thus the second index of each displayed entry of the matrix above is $k$ . The picture above should remind you that $T \nu _ { k }$ can be computed from ${ \mathcal { M } } ( T )$ by multiplying each entry in the $k ^ { \mathrm { { t h } } }$ column by the corresponding $w _ { j }$ from the left column, and then adding up the resulting vectors.

The $k ^ { t h }$ column of ${ \mathbf { } } M ( T )$ consists ofthe scalars needed to write $T \nu _ { k }$ as a linear combination of $( w _ { 1 } , \ldots , w _ { m } ) .$

$$
T v _ {k} = \sum_ {j = 1} ^ {m} A _ {j, k} w _ {j}.
$$

If T is a linear map from $\mathbf { F } ^ { n }$ to $\mathbf { F } ^ { m }$ then unless stated otherwise, assume the bases in question are the standard ones (where the $k ^ { \mathrm { { t h } } }$ basis vector is 1 in the $k ^ { \mathrm { { t h } } }$ slot and 0 in all the other slots). If you think of elements of $\mathbf { F } ^ { m }$ as columns of m numbers, then you can think of the $k ^ { \mathrm { { t h } } }$ column of ${ \mathcal { M } } ( T )$ as $T$ applied to the $k ^ { \mathrm { { t h } } }$ standard basis vector.

If T maps an n-dimensional vector space to an m-dimensional vector space, then .T/ is an m-by-n matrix.

3.33 Example Suppose $T \in \mathcal { L } ( \mathbf { F } ^ { 2 } , \mathbf { F } ^ { 3 } )$ is defined by

$$
T (x, y) = (x + 3 y, 2 x + 5 y, 7 x + 9 y).
$$

Find the matrix of T with respect to the standard bases of $\mathbf { F } ^ { 2 }$ and $\mathbf { F } ^ { 3 }$ .

Solution Because $T ( 1 , 0 ) = ( 1 , 2 , 7 )$ and $T ( 0 , 1 ) = ( 3 , 5 , 9 )$ , the matrix of $T$ with respect to the standard bases is the 3-by-2 matrix below:

$$
\mathcal {M} (T) = \left( \begin{array}{c c} 1 & 3 \\ 2 & 5 \\ 7 & 9 \end{array} \right).
$$

When working with ${ \mathcal { P } } _ { m } ( \mathbf { F } )$ , use the standard basis 1; $x , x ^ { 2 } , \ldots , x ^ { m }$ unless the context indicates otherwise.

3.34 Example Suppose $D \in \mathcal { L } \big ( \mathcal { P } _ { 3 } ( \mathbf { R } ) , \mathcal { P } _ { 2 } ( \mathbf { R } ) \big )$ is the differentiation map defined by $D p = p !$ - Find the matrix of D with respect to the standard bases of ${ \mathcal { P } } _ { 3 } ( \mathbf { R } )$ and ${ \mathcal { P } } _ { 2 } ( \mathbf { R } )$

Solution Because $( x ^ { n } ) ^ { \prime } \ = \ n x ^ { n - 1 }$ , the matrix of T with respect to the standard bases is the 3-by-4 matrix below:

$$
\mathcal {M} (D) = \left( \begin{array}{c c c c} 0 & 1 & 0 & 0 \\ 0 & 0 & 2 & 0 \\ 0 & 0 & 0 & 3 \end{array} \right).
$$

## Addition and Scalar Multiplication of Matrices

For the rest of this section, assume that V and W are finite-dimensional and that a basis has been chosen for each of these vector spaces. Thus for each linear map from V to W, we can talk about its matrix (with respect to the chosen bases, of course). Is the matrix of the sum of two linear maps equal to the sum of the matrices of the two maps?

Right now this question does not make sense, because although we have defined the sum of two linear maps, we have not defined the sum of two matrices. Fortunately, the obvious definition of the sum of two matrices has the right properties. Specifically, we make the following definition.

## 3.35 Definition matrix addition

The sum oftwo matrices ofthe same size is the matrix obtained by adding corresponding entries in the matrices:

$$
\begin{array}{c} \left( \begin{array}{c c c} A _ {1, 1} & \ldots & A _ {1, n} \\ \vdots & & \vdots \\ A _ {m, 1} & \ldots & A _ {m, n} \end{array} \right) + \left( \begin{array}{c c c} C _ {1, 1} & \ldots & C _ {1, n} \\ \vdots & & \vdots \\ C _ {m, 1} & \ldots & C _ {m, n} \end{array} \right) \\ = \left( \begin{array}{c c c} A _ {1, 1} + C _ {1, 1} & \ldots & A _ {1, n} + C _ {1, n} \\ \vdots & & \vdots \\ A _ {m, 1} + C _ {m, 1} & \ldots & A _ {m, n} + C _ {m, n} \end{array} \right). \end{array}
$$

In other words, $( A + C ) _ { j , k } = A _ { j , k } + C _ { j , k }$

In the following result, the assumption is that the same bases are used for all three linear maps $S + T , S$ , and T.

## 3.36 The matrix of the sum of linear maps

Suppose S; $T \in { \mathcal { L } } ( V , W )$ . Then $\mathcal { M } ( S + T ) = \mathcal { M } ( S ) + \mathcal { M } ( T )$

The verification of the result above is left to the reader.

Still assuming that we have some bases in mind, is the matrix of a scalar times a linear map equal to the scalar times the matrix of the linear map? Again the question does not make sense, because we have not defined scalar multiplication on matrices. Fortunately, the obvious definition again has the right properties.

## 3.37 Definition scalar multiplication of a matrix

The product of a scalar and a matrix is the matrix obtained by multiplying each entry in the matrix by the scalar:

$$
\lambda \left( \begin{array}{c c c} A _ {1, 1} & \ldots & A _ {1, n} \\ \vdots & & \vdots \\ A _ {m, 1} & \ldots & A _ {m, n} \end{array} \right) = \left( \begin{array}{c c c} \lambda A _ {1, 1} & \ldots & \lambda A _ {1, n} \\ \vdots & & \vdots \\ \lambda A _ {m, 1} & \ldots & \lambda A _ {m, n} \end{array} \right).
$$

In other words, $( \lambda A ) _ { j , k } = \lambda A _ { j , k }$

In the following result, the assumption is that the same bases are used for both linear maps -T and T.

3.38 The matrix of a scalar times a linear map

Suppose $\lambda \in \mathbf { F }$ and $T \in { \mathcal { L } } ( V , W )$ . Then $\mathcal { M } ( \lambda T ) = \lambda \mathcal { M } ( T )$ .

The verification of the result above is also left to the reader.

Because addition and scalar multiplication have now been defined for matrices, you should not be surprised that a vector space is about to appear. We need only a bit of notation so that this new vector space has a name.

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
3.39 Notation $\mathbf{F}^{m,n}$
</div>

For m and n positive integers, the set of all m-by-n matrices with entries in F is denoted by ${ \bf F } ^ { m , n }$

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
3.40 $\dim \mathbf{F}^{m,n} = mn$
</div>

Suppose m and n are positive integers. With addition and scalar multiplication defined as above, ${ \bf F } ^ { m , n }$ is a vector space with dimension mn.

Proof The verification that ${ \bf { F } } ^ { m , n }$ is a vector space is left to the reader. Note that the additive identity of ${ \bf F } ^ { m , n }$ is the m-by-n matrix whose entries all equal 0.

The reader should also verify that the list of m-by-n matrices that have 0 in all entries except for a 1 in one entry is a basis of ${ \bf F } ^ { m , n }$ . There are mn such matrices, so the dimension of ${ \bf F } ^ { m , n }$ equals mn. 厂

## Matrix Multiplication

Suppose, as previously, that $\nu _ { 1 } , \ldots , \nu _ { n }$ is a basis of V and $w _ { 1 } , \ldots , w _ { m }$ is a basis of W. Suppose also that we have another vector space U and that $\boldsymbol { u } _ { 1 } , \ldots , \boldsymbol { u } _ { p }$ is a basis of U.

Consider linear maps $T \colon U \to V$ and $S \colon V  W .$ The composition $S T$ is a linear map from U to W. Does $\mathcal M ( S T )$ equal $\mathcal { M } ( S ) \mathcal { M } ( T ) \ ?$ This question does not yet make sense, because we have not defined the product of two matrices. We will choose a definition of matrix multiplication that forces this question to have a positive answer. Let’s see how to do this.

Suppose $\mathcal { M } ( S ) = A$ and $\mathcal { M } ( T ) = C$ . For $1 \leq k \leq p$ , we have

$$
\begin{array}{l} (S T) u _ {k} = S \big (\sum_ {r = 1} ^ {n} C _ {r, k} v _ {r} \big) \\ \qquad = \sum_ {r = 1} ^ {n} C _ {r, k} S v _ {r} \\ \qquad = \sum_ {r = 1} ^ {n} C _ {r, k} \sum_ {j = 1} ^ {m} A _ {j, r} w _ {j} \\ \qquad = \sum_ {j = 1} ^ {m} \big (\sum_ {r = 1} ^ {n} A _ {j, r} C _ {r, k} \big) w _ {j}. \end{array}
$$

Thus $\mathcal M ( S T )$ is the $m { \mathrm { - } } \mathrm { b y } - p$ matrix whose entry in row $j$ , column $k$ , equals

$$
\sum_ {r = 1} ^ {n} A _ {j, r} C _ {r, k}.
$$

Now we see how to define matrix multiplication so that the desired equation $\mathcal { M } ( S T ) = \mathcal { M } ( S ) \mathcal { M } ( T )$ holds.

## 3.41 Definition matrix multiplication

Suppose A is an m-by-n matrix and $C$ is an n-by-p matrix. Then $A C$ is defined to be the m-by-p matrix whose entry in row $j$ , column $k .$ , is given by the following equation:

$$
(A C) _ {j, k} = \sum_ {r = 1} ^ {n} A _ {j, r} C _ {r, k}.
$$

In other words, the entry in row $j$ , column $k .$ , of $A C$ is computed by taking row $j$ of A and column $k$ of $C$ , multiplying together corresponding entries, and then summing.

Note that we define the product of two matrices only when the number of columns of the first matrix equals the number of rows of the second matrix.

You may have learned this definition ofmatrix multiplication in an earlier course, although you may not have seen the motivationfor it.

3.42 Example Here we multiply together a 3-by-2 matrix and a 2-by-4 matrix, obtaining a 3-by-4 matrix:

$$
\left( \begin{array}{c c} 1 & 2 \\ 3 & 4 \\ 5 & 6 \end{array} \right) \left( \begin{array}{c c c c} 6 & 5 & 4 & 3 \\ 2 & 1 & 0 & - 1 \end{array} \right) = \left( \begin{array}{c c c c} 1 0 & 7 & 4 & 1 \\ 2 6 & 1 9 & 1 2 & 5 \\ 4 2 & 3 1 & 2 0 & 9 \end{array} \right).
$$

Matrix multiplication is not commutative. In other words, AC is not necessarily equal to CA even if both products are defined (see Exercise 12). Matrix multiplication is distributive and associative (see Exercises 13 and 14).

In the following result, the assumption is that the same basis of V is used in considering $T \in { \mathcal { L } } ( U , V )$ and $S \in { \mathcal { L } } ( V , W )$ , the same basis of W is used in considering $S \in { \mathcal { L } } ( V , W )$ and $S T \in { \mathcal { L } } ( U , W )$ , and the same basis of $U$ is used in considering $T \in { \mathcal { L } } ( U , V )$ and $S T \in { \mathcal { L } } ( U , W )$

3.43 The matrix of the product of linear maps

If $T \in { \mathcal { L } } ( U , V )$ and $S \in { \mathcal { L } } ( V , W )$ , then $\mathcal { M } ( S T ) = \mathcal { M } ( S ) \mathcal { M } ( T )$

The proof of the result above is the calculation that was done as motivation before the definition of matrix multiplication.

In the next piece of notation, note that as usual the first index refers to a row and the second index refers to a column, with a vertically centered dot used as a placeholder.

3.44 Notation $A _ { j , \cdot } , A _ { \cdot , k }$

Suppose A is an m-by-n matrix.

\- If $1 \leq j \leq m$ , then $A _ { j , }$ denotes the 1-by-n matrix consisting of row j of A.

\- If $1 \leq k \leq n$ , then $A _ { \cdot , k }$ denotes the m-by-1 matrix consisting of column k of A.

3.45 Example If $A = { \left( \begin{array} { l l l } { 8 } & { 4 } & { 5 } \\ { 1 } & { 9 } & { 7 } \end{array} \right) }$ , then $A _ { 2 }$ <sub>;</sub> is row 2 of A and $A _ { \cdot , 2 }$ is column 2 of A. In other words,

$$
A _ {2, \cdot} = \left( \begin{array}{c c c} 1 & 9 & 7 \end{array} \right) \quad \text { and } \quad A _ {\cdot , 2} = \binom{4}{9}.
$$

The product of a 1-by-n matrix and an n-by-1 matrix is a 1-by-1 matrix. However, we will frequently identify a 1-by-1 matrix with its entry.

3.46 Example ${ \left( \begin{array} { l l } { 3 } & { 4 } \end{array} \right) } { \left( \begin{array} { l } { 6 } \\ { 2 } \end{array} \right) } = { \left( \begin{array} { l } { 2 6 } \end{array} \right) }$ because $3 \cdot 6 + 4 \cdot 2 = 2 6 .$

However, we can identify  26 with 26, writing ${ \left( \begin{array} { l l } { 3 } & { 4 } \end{array} \right) } { \left( \begin{array} { l } { 6 } \\ { 2 } \end{array} \right) } = 2 6 .$

Our next result gives another way to think of matrix multiplication: the entry in row $j$ , column k, of AC equals (row j of A) times (column k of C ).

## 3.47 Entry of matrix product equals row times column

Suppose A is an m-by-n matrix and C is an n-by-p matrix. Then

$$
(A C) _ {j, k} = A _ {j,.} C _ {., k}
$$

for $1 \leq j \leq m$ and $1 \leq k \leq p$

The proof of the result above follows immediately from the definitions.

3.48 Example The result above and Example 3.46 show why the entry in row 2, column 1, of the product in Example 3.42 equals 26.

The next result gives yet another way to think of matrix multiplication. It states that column k of AC equals A times column k of C .

## 3.49 Column of matrix product equals matrix times column

Suppose A is an m-by-n matrix and C is an n-by-p matrix. Then

$$
(A C) _ {., k} = A C _ {., k}
$$

for $1 \leq k \leq p$

Again, the proof of the result above follows immediately from the definitions and is left to the reader.

3.50 Example From the result above and the equation

$$
\left( \begin{array}{c c} 1 & 2 \\ 3 & 4 \\ 5 & 6 \end{array} \right) \binom{5}{1} = \left( \begin{array}{c} 7 \\ 1 9 \\ 3 1 \end{array} \right),
$$

we see why column 2 in the matrix product in Example 3.42 is the right side of the equation above.

We give one more way of thinking about the product of an m-by-n matrix and an n-by-1 matrix. The following example illustrates this approach.

3.51 Example In the example above, the product of a 3-by-2 matrix and a 2-by-1 matrix is a linear combination of the columns of the 3-by-2 matrix, with the scalars that multiply the columns coming from the 2-by-1 matrix. Specifically, (7\ (1\ (2\

$$
\left( \begin{array}{c} 7 \\ 1 9 \\ 3 1 \end{array} \right) = 5 \left( \begin{array}{c} 1 \\ 3 \\ 5 \end{array} \right) + 1 \left( \begin{array}{c} 2 \\ 4 \\ 6 \end{array} \right).
$$

The next result generalizes the example above. Again, the proof follows easily from the definitions and is left to the reader.

## 3.52 Linear combination of columns

Suppose A is an m-by-n matrix and $c = \left( \begin{array} { c } { { \strut c _ { 1 } } } \\ { { \strut \vdots } } \\ { { \strut c _ { n } } } \end{array} \right)$ is an n-by-1 matrix.

Then

$$
A c = c _ {1} A _ {\cdot , 1} + \dots + c _ {n} A _ {\cdot , n}.
$$

In other words, Ac is a linear combination of the columns of A, with the scalars that multiply the columns coming from c.

Two more ways to think about matrix multiplication are given by Exercises 10 and 11.

## EXERCISES 3.C

1 Suppose V and W are finite-dimensional and $T \in { \mathcal { L } } ( V , W )$ . Show that with respect to each choice of bases of V and W, the matrix of T has at least dim range T nonzero entries.

2 Suppose $D \in \mathcal { L } ( \mathcal { P } _ { 3 } ( \mathbf { R } ) , \mathcal { P } _ { 2 } ( \mathbf { R } ) )$ is the differentiation map defined by $\begin{array} { r } { D p \ = \ p ^ { \prime } . } \end{array}$ -Find a basis of ${ \mathcal { P } } _ { 3 } ( \mathbf { R } )$ and a basis of ${ \mathcal { P } } _ { 2 } ( \mathbf { R } )$ such that the matrix of D with respect to these bases is

$$
\left( \begin{array}{c c c c} 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 \end{array} \right).
$$

[Compare the exercise above to Example 3.34. The next exercise generalizes the exercise above.]

3 Suppose V and W are finite-dimensional and $T \in { \mathcal { L } } ( V , W )$ . Prove that there exist a basis of V and a basis of W such that with respect to these bases, all entries of $\mathcal M ( T )$ are 0 except that the entries in row $j$ column j , equal 1 for $1 \leq j \leq$ dim range $T .$

4 Suppose $\nu _ { 1 } , \ldots , \nu _ { m }$ is a basis of V and W is finite-dimensional. Suppose $T \in { \mathcal { L } } ( V , W )$ . Prove that there exists a basis $w _ { 1 } , \ldots , w _ { n }$ of W such that all the entries in the first column of ${ \mathcal { M } } ( T )$ (with respect to the bases $\nu _ { 1 } , \ldots , \nu _ { m }$ and $w _ { 1 } , \ldots , w _ { n } )$ are 0 except for possibly a 1 in the first row, first column.

[In this exercise, unlike Exercise 3, you are given the basis ofV instead ofbeing able to choose a basis ofV.]

5 Suppose $w _ { 1 } , \ldots , w _ { n }$ is a basis of W and V is finite-dimensional. Suppose $T \in { \mathcal { L } } ( V , W )$ . Prove that there exists a basis $\nu _ { 1 } , \ldots , \nu _ { m }$ of V such that all the entries in the first row of ${ \mathcal { M } } ( T )$ (with respect to the bases $\nu _ { 1 } , \ldots , \nu _ { m }$ and $w _ { 1 } , \ldots , w _ { n } )$ are 0 except for possibly a 1 in the first row, first column.

[In this exercise, unlike Exercise 3, you are given the basis ofW instead ofbeing able to choose a basis ofW.]

6 Suppose V and W are finite-dimensional and $T \in { \mathcal { L } } ( V , W )$ . Prove that dim range $T = 1$ if and only if there exist a basis of V and a basis of $W$ such that with respect to these bases, all entries of ${ \mathcal { M } } ( T )$ equal 1.

7 Verify 3.36.

8 Verify 3.38.

9 Prove 3.52.

10 Suppose A is an m-by-n matrix and C is an n-by-p matrix. Prove that

$$
(A C) _ {j, \cdot} = A _ {j, \cdot} C
$$

for $1 ~ \leq ~ j ~ \leq ~ m$ . In other words, show that row j of $A C$ equals (row $j \ \mathrm { o f } \ A )$ times C .

11 Suppose $a = { \left( \begin{array} { l l l } { a _ { 1 } } & { \cdots } & { a _ { n } } \end{array} \right) }$ is a 1-by-n matrix and C is an n-by-p -matrix. Prove that

$$
a C = a _ {1} C _ {1, \cdot} + \dots + a _ {n} C _ {n, \cdot}.
$$

In other words, show that $a C$ is a linear combination of the rows of C , with the scalars that multiply the rows coming from a.

Give an example with 2-by-2 matrices to show that matrix multiplication is not commutative. In other words, find 2-by-2 matrices A and C such that $A C \neq C A$

13 Prove that the distributive property holds for matrix addition and matrix multiplication. In other words, suppose $A , B , C , D , E$ , and F are matrices whose sizes are such that $A ( B + C )$ and $( D + E ) F$ make sense. Prove that $A B + A C$ and $D F + E F$ both make sense and that $A ( B + C ) = A B + A C { \mathrm { ~ a n d ~ } } ( D + E ) F = D F + E F$

14 Prove that matrix multiplication is associative. In other words, suppose A, B, and C are matrices whose sizes are such that $( A B ) C$ makes sense. Prove that $A ( B C )$ makes sense and that $( A B ) C = A ( B C )$

15 Suppose A is an n-by-n matrix and $1 \leq j , k \leq n$ . Show that the entry in row $j$ , column k, of $A ^ { 3 }$ (which is defined to mean $A A A )$ is

$$
\sum_ {p = 1} ^ {n} \sum_ {r = 1} ^ {n} A _ {j, p} A _ {p, r} A _ {r, k}.
$$

## 3.D Invertibility and Isomorphic Vector Spaces

## Invertible Linear Maps

We begin this section by defining the notions of invertible and inverse in the context of linear maps.

## 3.53 Definition invertible, inverse

\- A linear map $T \in { \mathcal { L } } ( V , W )$ is called invertible if there exists a linear map $S \in { \mathcal { L } } ( W , V )$ such that ST equals the identity map on V and TS equals the identity map on W.

\- A linear map $S \in { \mathcal { L } } ( W , V )$ satisfying $S T = I$ and $T S \ = \ I$ is called an inverse of T (note that the first I is the identity map on V and the second I is the identity map on W).

## 3.54 Inverse is unique

An invertible linear map has a unique inverse.

Proof Suppose $T \in { \mathcal { L } } ( V , W )$ is invertible and $S _ { 1 }$ and $S _ { 2 }$ are inverses of T. Then

$$
S _ {1} = S _ {1} I = S _ {1} (T S _ {2}) = (S _ {1} T) S _ {2} = I S _ {2} = S _ {2}.
$$

Thus $S _ { 1 } = S _ { 2 }$

Now that we know that the inverse is unique, we can give it a notation.

## 3.55 Notation $T ^ { - 1 }$

If T is invertible, then its inverse is denoted by $T ^ { - 1 }$ . In other words, if $T \in { \mathcal { L } } ( V , W )$ is invertible, then $T ^ { - 1 }$ is the unique element of $\mathcal { L } ( W , V )$ such that $T ^ { - 1 } T = I$ and $T T ^ { - 1 } = I .$

The following result characterizes the invertible linear maps.

## 3.56 Invertibility is equivalent to injectivity and surjectivity

A linear map is invertible if and only if it is injective and surjective.

Proof Suppose $T \in { \mathcal { L } } ( V , W )$ . We need to show that $T$ is invertible if and only if it is injective and surjective.

First suppose T is invertible. To show that $T$ is injective, suppose u; $\nu \in V$ and $T u = T \nu$ . Then

$$
u = T ^ {- 1} (T u) = T ^ {- 1} (T v) = v,
$$

so $u = \nu .$ . Hence T is injective.

We are still assuming that T is invertible. Now we want to prove that $T$ is surjective. To do this, let $w \in W .$ . Then $w = T ( T ^ { - 1 } w )$ , which shows that w is in the range of $T .$ Thus range $T = W$ . Hence $T$ is surjective, completing this direction of the proof.

Now suppose $T$ is injective and surjective. We want to prove that $T$ is invertible. For each $w \in W ,$ define Sw to be the unique element of V such that $T ( S w ) = w$ (the existence and uniqueness of such an element follow from the surjectivity and injectivity of T ). Clearly $T \circ S$ equals the identity map on $W .$

To prove that $S \circ T$ equals the identity map on $V ,$ let $\nu \in V .$ Then

$$
T \big ((S \circ T) v \big) = (T \circ S) (T v) = I (T v) = T v.
$$

This equation implies that $( S \circ T ) \nu = \nu$ (because T is injective). Thus $S \circ T$ equals the identity map on V.

To complete the proof, we need to show that S is linear. To do this, suppose $w _ { 1 } , w _ { 2 } \in W .$ Then

$$
T (S w _ {1} + S w _ {2}) = T (S w _ {1}) + T (S w _ {2}) = w _ {1} + w _ {2}.
$$

Thus $S w _ { 1 } + S w _ { 2 }$ is the unique element of V that T maps to $w _ { 1 } + w _ { 2 }$ . By the definition of S, this implies that $S ( w _ { 1 } + w _ { 2 } ) = S w _ { 1 } + S w _ { 2 }$ . Hence $S$ satisfies the additive property required for linearity.

The proof of homogeneity is similar. Specifically, if $w \in W$ and $\lambda \in \mathbf { F }$ then

$$
T (\lambda S w) = \lambda T (S w) = \lambda w.
$$

Thus $\lambda S w$ is the unique element of V that T maps to $\lambda w .$ . By the definition of $S$ , this implies that $S ( \lambda w ) = \lambda S w$ . Hence S is linear, as desired. ■

## 3.57 Example linear maps that are not invertible

\- The multiplication by $x ^ { 2 }$ linear map from ${ \mathcal { P } } ( \mathbf { R } )$ to ${ \mathcal { P } } ( \mathbf { R } )$ (see 3.4) is not invertible because it is not surjective (1 is not in the range).

The backward shift linear map from $\mathbf { F } ^ { \infty }$ to $\mathbf { F } ^ { \infty }$ (see 3.4) is not invertible because it is not injective $[ ( 1 , 0 , 0 , 0 , \dots )$ is in the null space].

## Isomorphic Vector Spaces

The next definition captures the idea of two vector spaces that are essentially the same, except for the names of the elements of the vector spaces.

3.58 Definition isomorphism, isomorphic

\- An isomorphism is an invertible linear map.

Two vector spaces are called isomorphic if there is an isomorphism from one vector space onto the other one.

Think of an isomorphism $T \colon V \to W$ as relabeling $\nu \in V$ as $T \nu \in W .$ This viewpoint explains why two isomorphic vector spaces have the same vector space properties. The terms “isomorphism” and “invertible linear map” mean

```txt
The Greek word isos means equal; the Greek word morph means shape. Thus isomorphic literally means equal shape.
```

the same thing. Use “isomorphism" when you want to emphasize that the two spaces are essentially the same.

## 3.59 Dimension shows whether vector spaces are isomorphic

Two finite-dimensional vector spaces over F are isomorphic if and only if they have the same dimension.

Proof First suppose V and W are isomorphic finite-dimensional vector spaces. Thus there exists an isomorphism T from V onto W. Because T is invertible, we have null $T = \{ 0 \}$ and range $T = W .$ Thus dim null $T = 0$ and dim range $T = \dim W .$ The formula

$$
\dim V = \dim \text { null } T + \dim \text { range } T
$$

(the Fundamental Theorem of Linear Maps, which is 3.22) thus becomes the equation dim $V = \dim W ,$ , completing the proof in one direction.

To prove the other direction, suppose V and W are finite-dimensional vector spaces with the same dimension. Let $\nu _ { 1 } , \ldots , \nu _ { n }$ be a basis of V and $w _ { 1 } , \ldots , w _ { n }$ be a basis of W. Let $T \in { \mathcal { L } } ( V , W )$ be defined by

$$
T (c _ {1} v _ {1} + \dots + c _ {n} v _ {n}) = c _ {1} w _ {1} + \dots + c _ {n} w _ {n}.
$$

Then T is a well-defined linear map because $\nu _ { 1 } , \ldots , \nu _ { n }$ is a basis of V (see 3.5). Also, T is surjective because $w _ { 1 } , \ldots , w _ { n }$ spans W. Furthermore, null $T = \{ 0 \}$ because $w _ { 1 } , \ldots , w _ { n }$ is linearly independent; thus T is injective. Because T is injective and surjective, it is an isomorphism (see 3.56). Hence V and W are isomorphic, as desired.

The previous result implies that each finite-dimensional vector space V is isomorphic to $\mathbf { F } ^ { n }$ , where $n = \dim V .$

If $\nu _ { 1 } , \ldots , \nu _ { n }$ is a basis of V and $w _ { 1 } , \ldots , w _ { m }$ is a basis of W, then for each $T \in { \mathcal { L } } ( V , W )$ , we have a matrix $\boldsymbol { \mathcal { M } } ( T ) \in \mathbf { F } ^ { m , n }$ . In other words, once bases have been fixed for V and W, becomes a function from ${ \mathcal { L } } ( V , W )$ $\operatorname { t o } \mathbf { F } ^ { m , n }$ . Notice that 3.36 and 3.38 show that is a linear map. This linear map is actually invertible, as we now show.

Because every finite-dimensional vector space is isomorphic to some $\mathbf { F } ^ { n }$ , why notjust study $\mathbf { F } ^ { n }$ instead of more general vector spaces? To answer this question, note that an investigation of $\mathbf { F } ^ { n }$ would soon lead to other vector spaces. For example, we would encounter the null space and range oflinear maps. Although each ofthese vector spaces is isomorphic to some $\mathbf { F } ^ { n }$ , thinking of them that way often adds complexity but no new insight.

## 3.60 ${ \mathcal { L } } ( V , W )$ and $\mathbf { F } ^ { m , n }$ are isomorphic

Suppose $\nu _ { 1 } , \ldots , \nu _ { n }$ is a basis of V and $w _ { 1 } , \ldots , w _ { m }$ is a basis of W. Then is an isomorphism between ${ \mathcal { L } } ( V , W )$ and ${ \bf F } ^ { m , n }$

Proof We already noted that is linear. We need to prove that is injective and surjective. Both are easy. We begin with injectivity. If $T \in { \mathcal { L } } ( V , W )$ and $\mathcal { M } ( T ) = 0$ , then $T \nu _ { k } = 0$ for $k = 1 , \ldots , n$ . Because $\nu _ { 1 } , \ldots , \nu _ { n }$ is a basis of V, this implies $T = 0$ . Thus is injective (by 3.16).

To prove that is surjective, suppose $A \in \mathbf { F } ^ { m , n }$ . Let T be the linear map from V to $W$ such that

$$
T v _ {k} = \sum_ {j = 1} ^ {m} A _ {j, k} w _ {j}
$$

for $k = 1 , \ldots , n$ (see 3.5). Obviously ${ \mathcal { M } } ( T )$ equals A, and thus the range of equals ${ \bf F } ^ { m , n }$ , as desired. ■

Now we can determine the dimension of the vector space of linear maps from one finite-dimensional vector space to another.

3.61 dim ${ \mathcal { L } } ( V , W ) = ( \dim V ) ( \dim W )$

Suppose V and W are finite-dimensional. Then ${ \mathcal { L } } ( V , W )$ is finitedimensional and

$$
\dim \mathcal {L} (V, W) = (\dim V) (\dim W).
$$

Proof This follows from 3.60, 3.59, and 3.40.

## Linear Maps Thought of as Matrix Multiplication

Previously we defined the matrix of a linear map. Now we define the matrix of a vector.

## 3.62 Definition matrix of a vector, $\mathcal { M } ( \nu )$

Suppose $\nu ~ \in ~ V$ and $\nu _ { 1 } , \ldots , \nu _ { n }$ is a basis of V. The matrix of v with respect to this basis is the n-by-1 matrix

$$
\mathcal {M} (v) = \left( \begin{array}{c} c _ {1} \\ \vdots \\ c _ {n} \end{array} \right),
$$

where $c _ { 1 } , \ldots , c _ { n }$ are the scalars such that

$$
v = c _ {1} v _ {1} + \dots + c _ {n} v _ {n}.
$$

The matrix $\mathcal { M } ( \nu )$ of a vector $\nu \in V$ depends on the basis $\nu _ { 1 } , \ldots , \nu _ { n }$ of V, as well as on v. However, the basis should be clear from the context and thus it is not included in the notation.

## 3.63 Example matrix ofa vector

The matrix of $2 - 7 x + 5 x ^ { 3 }$ with respect to the standard basis of ${ \mathcal { P } } _ { 3 } ( \mathbf { R } )$ is

$$
\left( \begin{array}{c} 2 \\ - 7 \\ 0 \\ 5 \end{array} \right).
$$

The matrix of a vector $x \in \mathbf { F } ^ { n }$ with respect to the standard basis is obtained by writing the coordinates of x as the entries in an n-by-1 matrix. In other words, if $x = ( x _ { 1 } , \ldots , x _ { n } ) \in \mathbf { F } ^ { n }$ , then

$$
\mathcal {M} (x) = \left( \begin{array}{c} x _ {1} \\ \vdots \\ x _ {n} \end{array} \right).
$$

Occasionally we want to think of elements of V as relabeled to be $n { \mathrm { - } } \mathbf { b } \mathbf { y } { \mathrm { - } } \mathbf { l }$ matrices. Once a basis $\nu _ { 1 } , \ldots , \nu _ { n }$ is chosen, the function $\mathcal { M }$ that takes $\nu \in V$ to $\mathcal { M } ( \nu )$ is an isomorphism of V onto $\mathbf { F } ^ { n , 1 }$ that implements this relabeling.

Recall that if A is an m-by-n matrix, then $A . _ { , k }$ denotes the $k ^ { \mathrm { { t h } } }$ column of A, thought of as an m-by-1 matrix. In the next result, $\mathcal { M } ( \nu _ { k } )$ is computed with respect to the basis $w _ { 1 } , \ldots , w _ { m }$ of $W .$

$$
3. 6 4 \quad \mathcal {M} (T) _ {., k} = \mathcal {M} (v _ {k}).
$$

Suppose $T \in { \mathcal { L } } ( V , W )$ and $\nu _ { 1 } , \ldots , \nu _ { n }$ is a basis of V and $w _ { 1 } , \ldots , w _ { m }$ is a basis of W. Let $1 \leq k \leq n$ Then the $k ^ { \mathrm { { t h } } }$ column of ${ \mathcal { M } } ( T )$ , which is denoted by $\mathcal { M } ( T ) . _ { \cdot } _ { k }$ , equals $\mathcal { M } ( \nu _ { k } )$

Proof The desired result follows immediately from the definitions of ${ \mathcal { M } } ( T )$ and $\mathcal { M } ( \nu _ { k } )$ ■

The next result shows how the notions of the matrix of a linear map, the matrix of a vector, and matrix multiplication fit together.

## 3.65 Linear maps act like matrix multiplication

Suppose $T \in { \mathcal { L } } ( V , W )$ and $\nu \in V .$ Suppose $\nu _ { 1 } , \ldots , \nu _ { n }$ is a basis of V and $w _ { 1 } , \ldots , w _ { m }$ is a basis of W. Then

$$
\mathcal {M} (T v) = \mathcal {M} (T) \mathcal {M} (v).
$$

Proof Suppose $\nu = c _ { 1 } \nu _ { 1 } + \cdot \cdot \cdot + c _ { n } \nu _ { n }$ , where $c _ { 1 } , \dotsc , c _ { n } \in \mathbf { F }$ . Thus

## 3.66

$$
T v = c _ {1} T v _ {1} + \dots + c _ {n} T v _ {n}.
$$

Hence

$$
\begin{array}{r l} \mathcal {M} (T v) & = c _ {1} \mathcal {M} (T v _ {1}) + \dots + c _ {n} \mathcal {M} (T v _ {n}) \\ & = c _ {1} \mathcal {M} (T) _ {\cdot , 1} + \dots + c _ {n} \mathcal {M} (T) _ {\cdot , n} \\ & = \mathcal {M} (T) \mathcal {M} (v), \end{array}
$$

where the first equality follows from 3.66 and the linearity of $\mathcal { M }$ , the second equality comes from 3.64, and the last equality comes from 3.52.

Each m-by-n matrix A induces a linear map from $\mathbf { F } ^ { n , 1 } \mathrm { t o } \mathbf { F } ^ { m , 1 }$ , namely the matrix multiplication function that takes $x \in \mathbf { F } ^ { n , 1 }$ to $A x \in \mathbf { F } ^ { m , 1 }$ . The result above can be used to think of every linear map (from one finite-dimensional vector space to another finite-dimensional vector space) as a matrix multiplication map after suitable relabeling via the isomorphisms given by $\mathcal { M }$ Specifically, if $T \in { \mathcal { L } } ( V , W )$ and we identify $\nu \in V$ with $\mathcal { M } (  { \boldsymbol \nu } ) \in  { \mathbf { F } } ^ { n , 1 }$ , then the result above says that we can identify $T \nu$ with $\mathcal { M } ( T ) \mathcal { M } ( \nu )$

Because the result above allows us to think (via isomorphisms) of each linear map as multiplication on $\mathbf { F } ^ { n , 1 }$ by some matrix A, keep in mind that the specific matrix A depends not only on the linear map but also on the choice of bases. One of the themes of many of the most important results in later chapters will be the choice of a basis that makes the matrix A as simple as possible.

In this book, we concentrate on linear maps rather than on matrices. However, sometimes thinking of linear maps as matrices (or thinking of matrices as linear maps) gives important insights that we will find useful.

## Operators

Linear maps from a vector space to itself are so important that they get a special name and special notation.

3.67 Definition operator, ${ \mathcal { L } } ( V )$

\- A linear map from a vector space to itself is called an operator.

\- The notation ${ \mathcal { L } } ( V )$ denotes the set of all operators on V. In other words, $\mathcal { L } ( V ) = \mathcal { L } ( V , V )$

The deepest and most important parts oflinear algebra, as well as most of the rest of this book, deal with operators.

A linear map is invertible if it is injective and surjective. For an operator, you might wonder whether injectivity alone, or surjectivity alone, is enough to imply invertibility. On

infinite-dimensional vector spaces, neither condition alone implies invertibility, as illustrated by the next example, which uses two familiar operators from Example 3.4.

## 3.68 Example neither injectivity nor surjectivity implies invertibility

\- The multiplication by $x ^ { 2 }$ operator on ${ \mathcal { P } } ( \mathbf { R } )$ is injective but not surjective.

\- The backward shift operator on $\mathbf { F } ^ { \infty }$ is surjective but not injective.

In view of the example above, the next result is remarkable—it states that for operators on a finite-dimensional vector space, either injectivity or surjectivity alone implies the other condition. Often it is easier to check that an operator on a finite-dimensional vector space is injective, and then we get surjectivity for free.

3.69 Injectivity is equivalent to surjectivity in finite dimensions Suppose V is finite-dimensional and $T \in { \mathcal { L } } ( V )$ Then the following are equivalent:

(a) T is invertible;

(b) T is injective;

(c) T is surjective.

Proof Clearly (a) implies (b).

Now suppose (b) holds, so that T is injective. Thus null $T = \{ 0 \}$ (by 3.16). From the Fundamental Theorem of Linear Maps (3.22) we have

$$
\begin{array}{c} \dim \text { range } T = \dim V - \dim \text { null } T \\ = \dim V. \end{array}
$$

Thus range T equals V. Thus T is surjective. Hence (b) implies (c).

Now suppose (c) holds, so that T is surjective. Thus range $T = V .$ From the Fundamental Theorem of Linear Maps (3.22) we have

$$
\begin{array}{r l} \dim \text { null } T & = \dim V - \dim \text { range } T \\ & = 0. \end{array}
$$

Thus null T equals f0g. Thus T is injective (by 3.16), and so T is invertible (we already knew that T was surjective). Hence (c) implies (a), completing the proof. ■

The next example illustrates the power of the previous result. Although it is possible to prove the result in the example below without using linear algebra, the proof using linear algebra is cleaner and easier.

3.70 Example Show that for each polynomial $q \in \mathcal { P } ( { \bf R } )$ , there exists a polynomial $p \in \mathcal { P } ( \mathbf { R } )$ with $\left( ( x ^ { 2 } + 5 x + 7 ) p \right) ^ { \prime \prime } = q$

Solution Example 3.68 shows that the magic of 3.69 does not apply to the infinite-dimensional vector space ${ \mathcal { P } } ( \mathbf { R } )$ . However, each nonzero polynomial q has some degree m. By restricting attention to ${ \mathcal { P } } _ { m } ( \mathbf { R } )$ , we can work with a finite-dimensional vector space.

Suppose $q \in \mathcal { P } _ { m } ( \mathbf { R } )$ . Define $T \colon \mathscr { P } _ { m } ( \mathbf { R } )  \mathscr { P } _ { m } ( \mathbf { R } )$ by

$$
T p = \big ((x ^ {2} + 5 x + 7) p \big) ^ {\prime \prime}.
$$

Multiplying a nonzero polynomial by $( x ^ { 2 } + 5 x + 7 )$ increases the degree by 2, and then differentiating twice reduces the degree by 2. Thus T is indeed an operator on $\mathcal { P } _ { m } ( \mathbf { R } )$

Every polynomial whose second derivative equals 0 is of the form $a x + b$ where $a , b \in \mathbf { R }$ . Thus null $T = \left\{ 0 \right\}$ . Hence T is injective.

Now 3.69 implies that T is surjective. Thus there exists a polynomial $p \in \mathcal { P } _ { m } ( \mathbf { R } )$ such that $\left( ( x ^ { 2 } + 5 x + 7 ) p \right) ^ { \prime \prime } = q$ , as desired.

Exercise 30 in Section 6.A gives a similar but more spectacular application of $3 . 6 9$ . The result in that exercise is quite difficult to prove without using linear algebra.

## EXERCISES 3.D

1 Suppose $T \in { \mathcal { L } } ( U , V )$ and $S \in { \mathcal { L } } ( V , W )$ are both invertible linear maps. Prove that $S T \in { \mathcal { L } } ( U , W )$ is invertible and that $( S T ) ^ { - 1 } = T ^ { - 1 } S ^ { - 1 }$

2 Suppose V is finite-dimensional and dim $V > 1$ . Prove that the set of noninvertible operators on V is not a subspace of ${ \mathcal { L } } ( V )$

3 Suppose V is finite-dimensional, U is a subspace of V, and $S \in { \mathcal { L } } ( U , V )$ Prove there exists an invertible operator $T \in { \mathcal { L } } ( V )$ such that $T u = S u$ for every $u \in U$ if and only if S is injective.

4 Suppose W is finite-dimensional and $T _ { 1 } , T _ { 2 } \in \mathcal { L } ( V , W )$ . Prove that null $T _ { 1 } ~ =$ null $T _ { 2 }$ if and only if there exists an invertible operator $S \in { \mathcal { L } } ( W )$ such that $T _ { 1 } = S T _ { 2 }$

5 Suppose V is finite-dimensional and $T _ { 1 } , T _ { 2 } \in \mathcal { L } ( V , W )$ . Prove that range $T _ { 1 } = \mathrm { r a n g e } T _ { 2 }$ if and only if there exists an invertible operator $S \in { \mathcal { L } } ( V )$ such that $T _ { 1 } = T _ { 2 } S$

6 Suppose V and W are finite-dimensional and $T _ { 1 } , T _ { 2 } \in \mathcal { L } ( V , W )$ . Prove that there exist invertible operators $R \in { \mathcal { L } } ( V )$ and $S \in { \mathcal { L } } ( W )$ such that $T _ { 1 } = S T _ { 2 } R$ if and only if dim null $T _ { 1 } = \mathrm { d i m n u l l } T _ { 2 }$

7 Suppose V and W are finite-dimensional. Let $\nu \in V .$ . Let

$$
E = \{T \in \mathcal {L} (V, W): T v = 0 \}.
$$

(a) Show that E is a subspace of ${ \mathcal { L } } ( V , W )$

(b) Suppose $\nu \neq 0$ . What is dim E?

Suppose V is finite-dimensional and $T \colon V \to W$ is a surjective linear map of V onto W. Prove that there is a subspace $U$ of V such that $T | _ { U }$ is an isomorphism of U onto W. (Here $T | _ { U }$ means the function T restricted to U. In other words, $T | _ { U }$ is the function whose domain is U, with $T | _ { U }$ defined by $T | _ { U } ( u ) = T u$ for every $u \in U . )$

9 Suppose V is finite-dimensional and S; $T \in { \mathcal { L } } ( V )$ . Prove that $S T$ is invertible if and only if both S and T are invertible.

10 Suppose V is finite-dimensional and $S , T \in { \mathcal { L } } ( V )$ . Prove that $S T = I$ if and only if $T S = I .$

11 Suppose V is finite-dimensional and S; T; $U \in { \mathcal { L } } ( V )$ and $S T U = I .$ Show that T is invertible and that $T ^ { - 1 } = U S$

12 Show that the result in the previous exercise can fail without the hypothesis that V is finite-dimensional

13 Suppose V is a finite-dimensional vector space and $R , S , T \in { \mathcal { L } } ( V )$ are such that RST is surjective. Prove that S is injective.

14 Suppose $\nu _ { 1 } , \ldots , \nu _ { n }$ is a basis of V. Prove that the map $T \colon V \to \mathbf { F } ^ { n , 1 }$ defined by

$$
T v = \mathcal {M} (v)
$$

is an isomorphism of V onto $\mathbf { F } ^ { n , 1 }$ ; here $\mathcal { M } ( \nu )$ is the matrix of $\nu \in V$ with respect to the basis $\nu _ { 1 } , \ldots , \nu _ { n }$

15 Prove that every linear map from $\mathbf { F } ^ { n , 1 } \mathbf { \Omega } _ { \mathrm { t o } } \mathbf { F } ^ { m , 1 }$ is given by a matrix multiplication. In other words, prove that if $T \in \bar { \mathcal { L } } ( \mathbf { F } ^ { n , 1 } , \bar { \mathbf { F } } ^ { m , 1 } )$ , then there exists an $m { \mathrm { - b y } } { \cdot } n$ matrix A such that $T x = A x$ for every $x \in \mathbf { F } ^ { n , 1 }$

16 Suppose V is finite-dimensional and $T \in { \mathcal { L } } ( V )$ . Prove that T is a scalar multiple of the identity if and only if $S T = T S$ for every $S \in { \mathcal { L } } ( V )$

17 Suppose V is finite-dimensional and is a subspace of ${ \mathcal { L } } ( V )$ such that $S T \in { \mathcal { E } }$ and $T S \ \in \mathcal { E }$ for all $S ~ \in { \mathcal { L } } ( V )$ and all $T \in \mathcal { E }$ . Prove that ${ \mathcal { E } } = \{ 0 \} \mathrm { o r } { \mathcal { E } } = { \mathcal { L } } ( V )$

18 Show that V and $ { \mathcal { L } } (  { \mathbf { F } } , V )$ are isomorphic vector spaces.

19 Suppose $T \in \mathcal { L } \big ( \mathcal { P } ( { \bf R } ) \big )$ is such that T is injective and deg $T p \leq \deg p$ - for every nonzero polynomial $p \in \mathcal { P } ( \mathbf { R } )$

(a) Prove that T is surjective.

(b) Prove that deg $T p = \deg p$ for every nonzero $p \in \mathcal { P } ( \mathbf { R } )$

Suppose n is a positive integer and $A _ { i , j } \in \mathbf { F }$ for $i , j = 1 , \ldots , n$ . Prove that the following are equivalent (note that in both parts below, the number of equations equals the number of variables):

(a) The trivial solution $x _ { 1 } = \cdots = x _ { n } = 0$ is the only solution to the homogeneous system of equations

$$
\sum_ {k = 1} ^ {n} A _ {1, k} x _ {k} = 0
$$

$$
\sum_ {k = 1} ^ {n} A _ {n, k} x _ {k} = 0.
$$

(b) For every $c _ { 1 } , \ldots , c _ { n } \in \mathbf { F }$ , there exists a solution to the system of equations

$$
\sum_ {k = 1} ^ {n} A _ {1, k} x _ {k} = c _ {1}
$$

$$
\sum_ {k = 1} ^ {n} A _ {n, k} x _ {k} = c _ {n}.
$$

## 3.E Products and Quotients ofVector Spaces

## Products of Vector Spaces

As usual when dealing with more than one vector space, all the vector spaces in use should be over the same field.

## 3.71 Definition product of vector spaces

Suppose $V _ { 1 } , \ldots , V _ { m }$ are vector spaces over $\mathbf { F }$

<sub>-</sub> The product $V _ { 1 } \times \cdots \times V _ { m }$ is defined by

$$
V _ {1} \times \dots \times V _ {m} = \left\{\left(v _ {1}, \dots , v _ {m}\right): v _ {1} \in V _ {1}, \dots , v _ {m} \in V _ {m} \right\}.
$$

\- Addition on $V _ { 1 } \times \cdots \times V _ { m }$ is defined by

$$
(u _ {1}, \dots , u _ {m}) + (v _ {1}, \dots , v _ {m}) = (u _ {1} + v _ {1}, \dots , u _ {m} + v _ {m}).
$$

\- Scalar multiplication on $V _ { 1 } \times \cdots \times V _ { m }$ is defined by

$$
\lambda (v _ {1}, \dots , v _ {m}) = (\lambda v _ {1}, \dots , \lambda v _ {m}).
$$

3.72 Example Elements of $\mathcal { P } _ { 2 } ( { \bf R } ) \times { \bf R } ^ { 3 }$ are lists of length 2, with the first item in the list an element of ${ \mathcal { P } } _ { 2 } ( \mathbf { R } )$ and the second item in the list an element of $\mathbf { R } ^ { 3 }$

For example, $\big ( 5 - 6 x + 4 x ^ { 2 } , ( 3 , 8 , 7 ) \big ) \in \mathcal { P } _ { 2 } ( \mathbf { R } ) \times \mathbf { R } ^ { 3 } .$

The next result should be interpreted to mean that the product of vector spaces is a vector space with the operations of addition and scalar multiplication as defined above.

## 3.73 Product of vector spaces is a vector space

Suppose $V _ { 1 } , \ldots , V _ { m }$ are vector spaces over F. Then $V _ { 1 } \times \cdots \times V _ { m }$ is a vector space over F.

The proof of the result above is left to the reader. Note that the additive identity of $V _ { 1 } \times \cdots \times V _ { m }$ is $( 0 , \ldots , 0 )$ , where the 0 in the $j ^ { \mathrm { t h } }$ slot is the additive identity of $V _ { j }$ . The additive inverse of $( \nu _ { 1 } , \ldots , \nu _ { m } ) \in V _ { 1 } \times \ldots \times V _ { m }$ is $( - \nu _ { 1 } , \ldots , - \nu _ { m } )$

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
3.74 Example Is  $R^{2} \times R^{3}$  equal to  $R^{5}$ ? Is  $R^{2} \times R^{3}$  isomorphic to  $R^{5}$ ?
Solution Elements of  $R^{2} \times R^{3}$  are lists  $((x_{1}, x_{2}), (x_{3}, x_{4}, x_{5}))$ , where  $x_{1}, x_{2}, x_{3}, x_{4}, x_{5} \in R$ .
Elements of  $R^{5}$  are lists  $(x_{1}, x_{2}, x_{3}, x_{4}, x_{5})$ , where  $x_{1}, x_{2}, x_{3}, x_{4}, x_{5} \in R$ .
Although these look almost the same, they are not the same kind of object. Elements of  $R^{2} \times R^{3}$  are lists of length 2 (with the first item itself a list of length 2 and the second item a list of length 3), and elements of  $R^{5}$  are lists of length 5. Thus  $R^{2} \times R^{3}$  does not equal  $R^{5}$ .
The linear map that takes a vector  $((x_{1}, x_{2}), (x_{3}, x_{4}, x_{5})) \in R^{2} \times R^{3}$  to  $(x_{1}, x_{2}, x_{3}, x_{4}, x_{5}) \in R^{5}$  is clearly an isomorphism of  $R^{2} \times R^{3}$  onto  $R^{5}$ . Thus these two vector spaces are isomorphic.
In this case, the isomorphism is so natural that we should think of it as a relabeling. Some people would even informally say that  $R^{2} \times R^{3}$  equals  $R^{5}$ , which is not technically correct but which captures the spirit of identification via relabeling.
The next example illustrates the idea of the proof of 3.76.
3.75 Example Find a basis of  $\mathcal{P}_{2}(\mathbf{R}) \times \mathbf{R}^{2}$ .
Solution Consider this list of length 5 of elements of  $\mathcal{P}_{2}(\mathbf{R}) \times \mathbf{R}^{2}$ :
 $(1, (0, 0)), (x, (0, 0)), (x^{2}, (0, 0)), (0, (1, 0)), (0, (0, 1))$ .
The list above is linearly independent and it spans  $P_{2}(\mathbf{R}) \times \mathbf{R}^{2}$ . Thus it is a basis of  $\mathcal{P}_{2}(\mathbf{R}) \times \mathbf{R}^{2}$ .
3.76 Dimension of a product is the sum of dimensions
Suppose  $V_{1}, \ldots, V_{m}$  are finite-dimensional vector spaces. Then  $V_{1} \times \cdots \times V_{m}$  is finite-dimensional and
 $\dim(V_{1} \times \cdots \times V_{m}) = \dim V_{1} + \cdots + \dim V_{m}$ .
Proof Choose a basis of each  $V_{j}$ . For each basis vector of each  $V_{j}$ , consider the element of  $V_{1} \times \cdots \times V_{m}$  that equals the basis vector in the  $j^{th}$  slot and 0 in the other slots. The list of all such vectors is linearly independent and spans  $V_{1} \times \cdots \times V_{m}$ . Thus it is a basis of  $V_{1} \times \cdots \times V_{m}$ . The length of this basis is dim  $V_{1} + \cdots + dim V_{m}$ , as desired.
</div>

## Products and Direct Sums

In the next result, the map  is surjective by the definition of $U _ { 1 } + \cdots + U _ { m }$ Thus the last word in the result below could be changed from “injective” to “invertible”.

## 3.77 Products and direct sums

Suppose that $U _ { 1 } , \dots , U _ { m }$ are subspaces of V. Define a linear map $\Gamma : U _ { 1 } \times \cdots \times U _ { m } \to U _ { 1 } + \cdots + U _ { m }$ by

$$
\Gamma (u _ {1}, \dots , u _ {m}) = u _ {1} + \dots + u _ {m}.
$$

Then $U _ { 1 } + \cdots + U _ { m }$ is a direct sum if and only if  is injective.

Proof The linear map  is injective if and only if the only way to write 0 as a sum $u _ { 1 } + \cdots + u _ { m }$ , where each $u _ { j }$ is in $U _ { j }$ , is by taking each $u _ { j }$ equal to 0. Thus 1.44 shows that  is injective if and only if $U _ { 1 } + \cdots + U _ { m }$ is a direct sum, as desired.

## 3.78 A sum is a direct sum if and only if dimensions add up

Suppose V is finite-dimensional and $U _ { 1 } , \dots , U _ { m }$ are subspaces of V. Then $U _ { 1 } + \cdots + U _ { m }$ is a direct sum if and only if

$$
\dim (U _ {1} + \dots + U _ {m}) = \dim U _ {1} + \dots + \dim U _ {m}.
$$

Proof The map  in 3.77 is surjective. Thus by the Fundamental Theorem of Linear Maps (3.22),  is injective if and only if

$$
\dim (U _ {1} + \dots + U _ {m}) = \dim (U _ {1} \times \dots \times U _ {m}).
$$

Combining 3.77 and 3.76 now shows that $U _ { 1 } + \cdots + U _ { m }$ is a direct sum if and only if

$$
\dim (U _ {1} + \dots + U _ {m}) = \dim U _ {1} + \dots + \dim U _ {m},
$$

as desired.

In the special case $m = 2$ , an alternative proof that $U _ { 1 } + U _ { 2 }$ is a direct sum if and only if dim $( U _ { 1 } + U _ { 2 } ) = \dim U _ { 1 } + \dim U _ { 2 }$ can be obtained by combining 1.45 and 2.43.

## Quotients of Vector Spaces

We begin our approach to quotient spaces by defining the sum of a vector and a subspace.

## 3.79 Definition $\nu + U$

Suppose $\nu \in V$ and U is a subspace of V. Then v C U is the subset of V defined by

$$
v + U = \{v + u: u \in U \}.
$$

## 3.80 Example Suppose

$$
U = \{(x, 2 x) \in \mathbf {R} ^ {2}: x \in \mathbf {R} \}.
$$

Then U is the line in ${ \bf R } ^ { 2 }$ through the origin with slope 2. Thus

$$
(1 7, 2 0) + U
$$

is the line in ${ \bf R } ^ { 2 }$ that contains the point .17; 20/ and has slope 2.

![](/images/09ca1bcf154396de532719bf3f87318ec53b4b2444089f303845c788ec204d99.jpg)

## 3.81 Definition affine subset, parallel

An affine subset of V is a subset of V of the form v C U for some $\nu \in V$ and some subspace U of V.

\- For $\nu \in V$ and U a subspace of V, the affine subset v C U is said to be parallel to U.

## 3.82 Example parallel affine subsets

\- In Example 3.80 above, all the lines in ${ \bf R } ^ { 2 }$ with slope 2 are parallel to U.

If $U = \{ ( x , y , 0 ) \in \mathbf { R } ^ { 3 } : x , y \in \mathbf { R } \}$ , then the affine subsets of $\mathbf { R } ^ { 3 }$ parallel to U are the planes in ${ \mathbf { R } } ^ { 3 }$ that are parallel to the xy-plane U in the usual sense.

Important: With the definition ofparallel given in 3.81, no line in $\mathbf { R } ^ { 3 }$ is considered to be an affine subset that is parallel to the plane $U .$

## 3.83 Definition quotient space, $V / U$

Suppose U is a subspace of V. Then the quotient space $V / U$ is the set of all affine subsets of V parallel to U. In other words,

$$
V / U = \{v + U: v \in V \}.
$$

## 3.84 Example quotient spaces

If $U = \{ ( x , 2 x ) \in \mathbf { R } ^ { 2 } : x \in \mathbf { R } \}$ , then ${ \bf R } ^ { 2 } / U$ is the set of all lines in ${ \bf R } ^ { 2 }$ that have slope 2.

\- If U is a line in $\mathbf { R } ^ { 3 }$ containing the origin, then ${ \bf R } ^ { 3 } / U$ is the set of al lines in $\mathbf { R } ^ { 3 }$ parallel to U.

\- If U is a plane in ${ \mathbf { R } } ^ { 3 }$ containing the origin, then ${ \bf R } ^ { 3 } / U$ is the set of all planes in ${ \mathbf { R } } ^ { 3 }$ parallel to U.

Our next goal is to make $V / U$ into a vector space. To do this, we wil need the following result.

## 3.85 Two affine subsets parallel to U are equal or disjoint

Suppose U is a subspace of V and v; $w \in V .$ Then the following are equivalent:

(a) $\nu - w \in U$ ;

(b) $\nu + U = w + U ;$

(c) $( \nu + U ) \cap ( w + U ) \neq \emptyset .$

Proof First suppose (a) holds, so $\nu - w \in U .$ If $u \in U ,$ , then

$$
v + u = w + ((v - w) + u) \in w + U.
$$

Thus $\nu + U \subset w + U .$ . Similarly, $w + U \subset \nu + U .$ . Thus $\nu + U = w + U ,$ completing the proof that (a) implies (b).

Obviously (b) implies (c).

Now suppose (c) holds, so $( \nu + U ) \cap ( w + U ) \not = \emptyset$ . Thus there exist $u _ { 1 } , u _ { 2 } \in U$ such that

$$
v + u _ {1} = w + u _ {2}.
$$

Thus $\nu - w = u _ { 2 } - u _ { 1 }$ . Hence $\nu - w \in U ,$ showing that (c) implies (a) and completing the proof. ■

Now we can define addition and scalar multiplication on $V / U .$

## 3.86 Definition addition and scalar multiplication on $V / U$

Suppose U is a subspace of V. Then addition and scalar multiplication are defined on $V / U$ by

$$
\begin{array}{c} (v + U) + (w + U) = (v + w) + U \\ \lambda (v + U) = (\lambda v) + U \end{array}
$$

for $\nu , w \in V$ and $\lambda \in \mathbf { F }$ .

As part of the proof of the next result, we will show that the definitions above make sense.

## 3.87 Quotient space is a vector space

Suppose U is a subspace of V. Then $V / U ,$ with the operations of addition and scalar multiplication as defined above, is a vector space.

Proof The potential problem with the definitions above of addition and scalar multiplication on $V / U$ is that the representation of an affine subset parallel to U is not unique. Specifically, suppose v; $w \in V .$ Suppose also that $\hat { \nu } , \hat { w } \in V$ are such that $\nu + U = \hat { \nu } + U$ and $w + U = \hat { w } + U .$ To show that the definition of addition on $V / U$ given above makes sense, we must show that $\begin{array} { r } { ( \nu + w ) + U = ( \hat { \nu } + \hat { w } ) + U . } \end{array}$

By 3.85, we have

$$
v - \hat {v} \in U \quad \text { and } \quad w - \hat {w} \in U.
$$

Because U is a subspace of V and thus is closed under addition, this implies that $( \nu - \hat { \nu } ) + ( w - \hat { w } ) \in U$ . Thus $( \nu + w ) - ( \hat { \nu } + \hat { w } ) \in U .$ . Using 3.85 again, we see that

$$
(v + w) + U = (\hat {v} + \hat {w}) + U,
$$

as desired. Thus the definition of addition on $V / U$ makes sense.

Similarly, suppose $\lambda \in \mathbf { F }$ . Because U is a subspace of V and thus is closed under scalar multiplication, we have $\lambda ( \nu - { \hat { \nu } } ) \in U .$ Thus $\lambda \nu - \lambda { \hat { \nu } } \in U .$ Hence 3.85 implies that $( \lambda \nu ) + U = ( \lambda \widehat { \nu } ) + U$ . Thus the definition of scalar multiplication on $V / U$ makes sense.

Now that addition and scalar multiplication have been defined on $V / U ,$ , the verification that these operations make $V / U$ into a vector space is straightforward and is left to the reader. Note that the additive identity of $V / U { \mathrm { ~ i s ~ } } 0 + U$ (which equals U) and that the additive inverse of $\nu + U \mathrm { \ i s \ ( - } \nu \big ) + U .$ 厂

The next concept will give us an easy way to compute the dimension of $V / U$

## 3.88 Definition quotient map, 

Suppose U is a subspace of V. The quotient map  is the linear map $\pi \colon V \to V / U$ defined by

$$
\pi (v) = v + U
$$

for $\nu \in V .$

The reader should verify that  is indeed a linear map. Although  depends on $U$ as well as V, these spaces are left out of the notation because they should be clear from the context.

## 3.89 Dimension of a quotient space

Suppose V is finite-dimensional and U is a subspace of V. Then

$$
\dim V / U = \dim V - \dim U.
$$

Proof Let  be the quotient map from V to $V / U .$ . From 3.85, we see that null $\pi = U .$ . Clearly range $\pi = V / U$ . The Fundamental Theorem of Linear Maps (3.22) thus tells us that

$$
\dim V = \dim U + \dim V / U,
$$

which gives the desired result.

Each linear map $T$ on V induces a linear map $\tilde { T }$ on $V / ( \mathrm { n u l l } T )$ , which we now define.

## 3.90 Definition $\tilde { T }$

Suppose $T \in { \mathcal { L } } ( V , W )$ . Define $\tilde { T } \colon V / ( \mathrm { n u l l } T ) \to W$ by

$$
\tilde {T} (v + \mathrm{null} T) = T v.
$$

To show that the definition of $\tilde { T }$ makes sense, suppose u; $\nu \in V$ are such that $u +$ null $T = \nu +$ null T. By 3.85, we have $u - \nu \in$ null T. Thus $T ( u - \nu ) = 0$ . Hence $T u = T \nu$ . Thus the definition of $\tilde { T }$ indeed makes sense.

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
3.91 Null space and range of $\tilde{T}$  
Suppose $T \in \mathcal{L}(V, W)$. Then  
(a) $\tilde{T}$ is a linear map from $V / (\text{null } T)$ to $W$;  
(b) $\tilde{T}$ is injective;  
(c) range $\tilde{T} = \text{range } T$;  
(d) $V / (\text{null } T)$ is isomorphic to range $T$.
</div>

Proof

(a) The routine verification that $\tilde { T }$ is linear is left to the reader.

(b) Suppose $\nu \in V$ and $\tilde { T } ( \nu + \mathrm { n u l l } T ) = 0$ . Then $T \nu = 0 .$ . Thus $\nu \in$ null T. Hence 3.85 implies that v C null $T = 0 +$ null T. This implies that null $\tilde { T } = 0 $ , and hence $\tilde { T }$ is injective, as desired.

(c) The definition of $\tilde { T }$ shows that range ${ \tilde { T } } = \mathrm { r a n g e } T .$

(d) Parts (b) and (c) imply that if we think of $\tilde { T }$ as mapping into range T, then $\tilde { T }$ is an isomorphism from V=.null T/ onto range $T .$ ■

## EXERCISES 3.E

1 Suppose T is a function from V to W. The graph of T is the subset of $V \times W$ defined by

graph of $T = \{ ( \nu , T \nu ) \in V \times W : \nu \in V \} .$

Prove that T is a linear map if and only if the graph of T is a subspace of $V \times W .$

[Formally, afunction T from V to W is a subset T of $V \times W$ such that for each $\nu \in V ,$ there exists exactly one element $( \nu , w ) \in T $ . In other words, formally a function is what is called above its graph. We do not usually think offunctions in thisformal manner. However, ifwe do becomeformal, then the exercise above could be rephrased asfollows: Prove that afunction T from V to W is a linear map ifand only if T is a subspace of $V \times W . ]$

2 Suppose $V _ { 1 } , \ldots , V _ { m }$ are vector spaces such that $V _ { 1 } \times \cdots \times V _ { m }$ is finitedimensional. Prove that $V _ { j }$ is finite-dimensional for each $j = 1 , \dots , m$

3 Give an example of a vector space V and subspaces $U _ { 1 } , U _ { 2 }$ of V such that $U _ { 1 } \times U _ { 2 }$ is isomorphic to $U _ { 1 } + U _ { 2 }$ but $U _ { 1 } + U _ { 2 }$ is not a direct sum. Hint: The vector space V must be infinite-dimensional.

4 Suppose $V _ { 1 } , \ldots , V _ { m }$ are vector spaces. Prove that $\mathcal { L } ( V _ { 1 } \times \cdots \times V _ { m } , W )$ and $\mathcal { L } ( V _ { 1 } , W ) \times \cdots \times \mathcal { L } ( V _ { m } , W )$ are isomorphic vector spaces.

5 Suppose $W _ { 1 } , \ldots , W _ { m }$ are vector spaces. Prove that $\mathcal { L } ( V , W _ { 1 } \times \cdots \times W _ { m } )$ and $\mathcal { L } ( V , W _ { 1 } ) \times \cdots \times \mathcal { L } ( V , W _ { m } )$ are isomorphic vector spaces.

6 For n a positive integer, define $V ^ { n }$ by

$$
V ^ {n} = \underbrace {V \times \cdots \times V} _ {n \text { times }}.
$$

Prove that $V ^ { n }$ and ${ \mathcal { L } } ( \mathbf { F } ^ { n } , V )$ are isomorphic vector spaces.

7 Suppose v; x are vectors in V and $U , W$ are subspaces of V such that $\nu + U = x + W .$ Prove that $U = W .$

8 Prove that a nonempty subset A of V is an affine subset of V if and only if $\lambda \nu + ( 1 - \lambda ) w \in A$ for all $\nu , w \in A$ and all $\lambda \in \mathbf { F }$

9 Suppose $A _ { 1 }$ and $A _ { 2 }$ are affine subsets of V. Prove that the intersection $A _ { 1 } \cap A _ { 2 }$ is either an affine subset of V or the empty set.

10 Prove that the intersection of every collection of affine subsets of V is either an affine subset of V or the empty set.

11 Suppose $\nu _ { 1 } , \dots , \nu _ { m } \in V .$ . Let

$$
A = \{\lambda_ {1} v _ {1} + \dots + \lambda_ {m} v _ {m}: \lambda_ {1}, \dots , \lambda_ {m} \in \mathbf {F} \text {   and   } \lambda_ {1} + \dots + \lambda_ {m} = 1 \}.
$$

(a) Prove that A is an affine subset of V.

(b) Prove that every affine subset of V that contains $\nu _ { 1 } , \ldots , \nu _ { m }$ also contains A.

(c) Prove that $A = \nu + U$ for some $\nu \in V$ and some subspace U of V with dim $U \leq m - 1$

12 Suppose U is a subspace of V such that $V / U$ is finite-dimensional. Prove that V is isomorphic to $U \times ( V / U )$

Suppose U is a subspace of V and $\nu _ { 1 } + U , \ldots , \nu _ { m } + U$ is a basis of $V / U$ and $u _ { 1 } , \ldots , u _ { n }$ is a basis of U. Prove that $\nu _ { 1 } , \ldots , \nu _ { m } , u _ { 1 } , \ldots , u _ { n }$ is a basis of V.

14 Suppose $U = \{ ( x _ { 1 } , x _ { 2 } , \ldots ) \in \mathbf { F } ^ { \infty } : x _ { j } \neq 0$ for only finitely many j g.

(a) Show that U is a subspace of $\mathbf { F } ^ { \infty }$ .

(b) Prove that $\mathbf { F } ^ { \infty } / U$ is infinite-dimensional.

15 Suppose $\varphi \in \mathcal { L } ( V , \mathbf { F } )$ and $\varphi \neq 0$ . Prove that dim $V / ( \mathrm { n u l l } \varphi ) = 1$

16 Suppose U is a subspace of V such that dim $V / U = 1$ . Prove that there exists $\varphi \in \mathcal { L } ( V , \mathbf { F } )$ such that null $\varphi = U .$

17 Suppose U is a subspace of V such that $V / U$ is finite-dimensional. Prove that there exists a subspace W of V such that dim $W = \dim V / U$ and $V = U \oplus W .$

18 Suppose $T \in { \mathcal { L } } ( V , W )$ and U is a subspace of V. Let  denote the quotient map from V onto $V / U .$ Prove that there exists $S \in { \mathcal { L } } ( V / U , W )$ such that $T = S \circ \pi$ if and only if $U \subset { \mathrm { n u l l } } T .$

19 Find a correct statement analogous to 3.78 that is applicable to finite sets, with unions analogous to sums of subspaces and disjoint unions analogous to direct sums.

20 Suppose U is a subspace of V. Define  W $\mathcal { L } ( V / U , W ) \to \mathcal { L } ( V , W )$ by

$$
\Gamma (S) = S \circ \pi .
$$

(a) Show that  is a linear map.

(b) Show that  is injective.

(c) Show that range $\Gamma = \{ T \in \mathcal { L } ( V , W ) : T u = 0$ for every $u \in U \}$

## 3.F Duality

## The Dual Space and the Dual Map

Linear maps into the scalar field F play a special role in linear algebra, and thus they get a special name:

## 3.92 Definition linearfunctional

A linearfunctional on V is a linear map from V to F. In other words, a linear functional is an element of $\mathcal { L } ( V , \mathbf { F } )$

## 3.93 Example linearfunctionals

\- Define $\varphi : \mathbf { R } ^ { 3 }  \mathbf { R }$ by $\varphi ( x , y , z ) = 4 x - 5 y + 2 z$ . Then $\varphi$ is a linear functional on ${ \mathbf { R } } ^ { 3 }$

\- Fix $( c _ { 1 } , \ldots , c _ { n } ) \in \mathbf { F } ^ { n }$ . Define $\varphi : \mathbf { F } ^ { n }  \mathbf { F }$ by

$$
\varphi (x _ {1}, \dots , x _ {n}) = c _ {1} x _ {1} + \dots + c _ {n} x _ {n}.
$$

Then $\varphi$ is a linear functional on $\mathbf { F } ^ { n }$

\- Define $\varphi : { \mathcal { P } } ( \mathbf { R } ) \to \mathbf { R }$ by $\varphi ( p ) = 3 p ^ { \prime \prime } ( 5 ) + 7 p ( 4 )$ . Then $\varphi$ is a linear functional on .R/.

Define $\varphi \colon { \mathcal { P } } ( \mathbf { R } )  \mathbf { R }$ by $\begin{array} { r } { \varphi ( p ) = \int _ { 0 } ^ { 1 } p ( x ) d x } \end{array}$ . Then $\varphi$ is a linear functional on $\mathcal { P } ( \mathbf { R } )$

The vector space $\mathcal { L } ( V , \mathbf { F } )$ also gets a special name and special notation:

## 3.94 Definition dual space, $V ^ { \prime }$

The dual space of V, denoted V<sup>0</sup>, is the vector space of all linear functionals on V. In other words, $V ^ { \prime } = \mathcal { L } ( V , \mathbf { F } )$

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
3.95  $\dim V' = \dim V$
</div>

Suppose V is finite-dimensional. Then $V ^ { \prime }$ is also finite-dimensional and dim $V ^ { \prime } = \dim V .$

Proof This result follows from 3.61.

In the following definition, 3.5 implies that each $\varphi _ { j }$ is well defined.

## 3.96 Definition dual basis

If $\nu _ { 1 } , \ldots , \nu _ { n }$ is a basis of $V ,$ then the dual basis of $\nu _ { 1 } , \ldots , \nu _ { n }$ is the list $\varphi _ { 1 } , \ldots , \varphi _ { n }$ of elements of $V ^ { \prime } ,$ where each $\varphi _ { j }$ is the linear functional on V such that

$$
\varphi_ {j} (v _ {k}) = \left\{ \begin{array}{l l} 1 & \text {if} k = j, \\ 0 & \text {if} k \neq j. \end{array} \right.
$$

3.97 Example What is the dual basis of the standard basis $e _ { 1 } , \ldots , e _ { n }$ of $\mathbf { F } ^ { n } ?$

Solution For $1 \leq j \leq n$ , define $\varphi _ { j }$ to be the linear functional on $\mathbf { F } ^ { n }$ that selects the $j ^ { \mathrm { t h } }$ coordinate of a vector in $\mathbf { F } ^ { n }$ . In other words,

$$
\varphi_ {j} (x _ {1}, \ldots , x _ {n}) = x _ {j}
$$

for $( x _ { 1 } , \ldots , x _ { n } ) \in \mathbf { F } ^ { n }$ . Clearly

$$
\varphi_ {j} (e _ {k}) = \left\{ \begin{array}{l l} 1 & \text { if } k = j, \\ 0 & \text { if } k \neq j. \end{array} \right.
$$

Thus $\varphi _ { 1 } , \ldots , \varphi _ { n }$ is the dual basis of the standard basis $e _ { 1 } , \ldots , e _ { n }$ of $\mathbf { F } ^ { n }$

The next result shows that the dual basis is indeed a basis. Thus the terminology “dual basis” is justified.

## 3.98 Dual basis is a basis of the dual space

Suppose V is finite-dimensional. Then the dual basis of a basis of V is a basis of $V ^ { \prime } .$

Proof Suppose $\nu _ { 1 } , \ldots , \nu _ { n }$ is a basis of V. Let $\varphi _ { 1 } , \ldots , \varphi _ { n }$ denote the dual basis.

To show that $\varphi _ { 1 } , \ldots , \varphi _ { n }$ is a linearly independent list of elements of $V ^ { \prime } ,$ suppose $a _ { 1 } , \ldots , a _ { n } \in F$ are such that

$$
a _ {1} \varphi_ {1} + \dots + a _ {n} \varphi_ {n} = 0.
$$

Now $( a _ { 1 } \varphi _ { 1 } + \cdots + a _ { n } \varphi _ { n } ) ( \nu _ { j } ) = a _ { j }$ for $j ~ = ~ 1 , \dots , n$ . The equation above thus shows that $a _ { 1 } = \cdots = a _ { n } = 0$ . Hence $\varphi _ { 1 } , \ldots , \varphi _ { n }$ is linearly independent.

Now 2.39 and 3.95 imply that $\varphi _ { 1 } , \ldots , \varphi _ { n }$ is a basis of $V ^ { \prime } .$

In the definition below, note that if $T$ is a linear map from $V$ to $W$ then $T ^ { \prime }$ is a linear map from $W ^ { \prime }$ to $V ^ { \prime }$

## 3.99 Definition dual map, $T ^ { \prime }$

If $T \in { \mathcal { L } } ( V , W )$ , then the dual map of $T$ is the linear map $T ^ { \prime } \in \mathcal { L } ( W ^ { \prime } , V ^ { \prime } )$ defined by $T ^ { \prime } ( \varphi ) = \varphi \circ T$ for $\varphi \in W ^ { \prime } .$

If $T \in { \mathcal { L } } ( V , W )$ and $\varphi \in \ W ^ { \prime } ,$ then $T ^ { \prime } ( \varphi )$ is defined above to be the composition of the linear maps $\varphi$ and $T .$ Thus $T ^ { \prime } ( \varphi )$ is indeed a linear map from $V$ to $\mathbf { F } ;$ ; in other words, $T ^ { \prime } ( \varphi ) \in V ^ { \prime } .$

The verification that $T ^ { \prime }$ is a linear map from $W ^ { \prime }$ to $V ^ { \prime }$ is easy:

\- If $\varphi , \psi \in W ^ { \prime } ,$ , then

$$
T ^ {\prime} (\varphi + \psi) = (\varphi + \psi) \circ T = \varphi \circ T + \psi \circ T = T ^ {\prime} (\varphi) + T ^ {\prime} (\psi).
$$

\- If $\lambda \in \mathbf { F }$ and $\varphi \in W ^ { \prime } ;$ , then

$$
T ^ {\prime} (\lambda \varphi) = (\lambda \varphi) \circ T = \lambda (\varphi \circ T) = \lambda T ^ {\prime} (\varphi).
$$

In the next example, the prime notation is used with two unrelated meanings: $D ^ { \prime }$ denotes the dual of a linear map $D$ , and $p ^ { \prime }$ denotes the derivative of a polynomial $p$ .

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
3.100 Example Define  $D: \mathcal{P}(\mathbf{R}) \to \mathcal{P}(\mathbf{R})$  by  $Dp = p'$ .
</div>

Suppose $\varphi$ is the linear functional on ${ \mathcal { P } } ( \mathbf { R } )$ defined by $\varphi ( p ) = p ( 3 )$ Then $D ^ { \prime } ( \varphi )$ is the linear functional on $\mathcal { P } ( \mathbf { R } )$ given by

$$
\big (D ^ {\prime} (\varphi) \big) (p) = (\varphi \circ D) (p) = \varphi (D p) = \varphi (p ^ {\prime}) = p ^ {\prime} (3).
$$

In other words, $D ^ { \prime } ( \varphi )$ is the linear functional on ${ \mathcal { P } } ( \mathbf { R } )$ that takes $p$ to $p ^ { \prime } ( 3 )$

\- Suppose $\varphi$ is the linear functional on $\mathcal { P } ( \mathbf { R } )$ defined by $\begin{array} { r } { \varphi ( \boldsymbol { p } ) = \int _ { 0 } ^ { 1 } \boldsymbol { p } } \end{array}$ Then $D ^ { \prime } ( \varphi )$ is the linear functional on $\mathcal { P } ( \mathbf { R } )$ given by

$$
\big (D ^ {\prime} (\varphi) \big) (p) = (\varphi \circ D) (p) = \varphi (D p) = \varphi (p ^ {\prime}) = \int_ {0} ^ {1} p ^ {\prime} = p (1) - p (0).
$$

In other words, $D ^ { \prime } ( \varphi )$ is the linear functional on ${ \mathcal { P } } ( \mathbf { R } )$ that takes $p$ to $p ( 1 ) - p ( 0 )$

The first two bullet points in the result below imply that the function that takes $T$ to $T ^ { \prime }$ is a linear map from ${ \mathcal { L } } ( V , W )$ to $\mathcal { L } ( W ^ { \prime } , V ^ { \prime } )$

In the third bullet point below, note the reversal of order from $S T$ on the left to $T ^ { \prime } S ^ { \prime }$ on the right (here we assume that U is a vector space over F).

3.101 Algebraic properties of dual maps

\- $( S + T ) ^ { \prime } = S ^ { \prime } + T ^ { \prime }$ for all S; $T \in { \mathcal { L } } ( V , W )$

\- $( \lambda T ) ^ { \prime } = \lambda T ^ { \prime }$ for all $\lambda \in \mathbf { F }$ and all $T \in { \mathcal { L } } ( V , W )$

\- $( S T ) ^ { \prime } = T ^ { \prime } S ^ { \prime }$ for all $T \in { \mathcal { L } } ( U , V )$ and all $S \in { \mathcal { L } } ( V , W )$

Proof The proofs of the first two bullet points above are left to the reader.

To prove the third bullet point, suppose $\varphi \in W ^ { \prime } .$ Then

$$
(S T) ^ {\prime} (\varphi) = \varphi \circ (S T) = (\varphi \circ S) \circ T = T ^ {\prime} (\varphi \circ S) = T ^ {\prime} \bigl (S ^ {\prime} (\varphi) \bigr) = (T ^ {\prime} S ^ {\prime}) (\varphi),
$$

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
Some books use the notation  $V^{*}$  and  $T^{*}$  for duality instead of  $V'$  and  $T'$ . However, here we reserve the notation  $T^{*}$  for the adjoint, which will be introduced when we study linear maps on inner product spaces in Chapter 7.
</div>

where the first, third, and fourth equalities above hold because of the definition of the dual map, the second equality holds because composition of functions is associative, and the last equality follows from the definition of composition.

The equality of the first and last terms above for all $\varphi \in W ^ { \prime }$ means that $( S T ) ^ { \prime } = T ^ { \prime } S ^ { \prime } .$ ■

## The Null Space and Range of the Dual of a Linear Map

Our goal in this subsection is to describe null $T ^ { \prime }$ and range $T ^ { \prime }$ in terms of range T and null T. To do this, we will need the following definition.

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
3.102 Definition annihilator,  $U^{0}$
</div>

For $U \subset V ,$ , the annihilator of $U ,$ denoted $U ^ { 0 }$ , is defined by

$$
U ^ {0} = \{\varphi \in V ^ {\prime}: \varphi (u) = 0 \text {   for   all   } u \in U \}.
$$

3.103 Example Suppose U is the subspace of ${ \mathcal { P } } ( \mathbf { R } )$ consisting of all polynomial multiples of $x ^ { 2 }$ . If $\varphi$ is the linear functional on ${ \mathcal { P } } ( \mathbf { R } )$ defined by $\varphi ( p ) = p ^ { \prime } ( 0 )$ , then $\varphi \in U ^ { 0 }$

For $U \subset V ,$ the annihilator $U ^ { 0 }$ is a subset of the dual space $V ^ { \prime } .$ Thus $U ^ { 0 }$ depends on the vector space containing $U ,$ so a notation such as $U _ { V } ^ { 0 }$ would be more precise. However, the containing vector space will always be clear from the context, so we will use the simpler notation $U ^ { 0 }$

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
3.104 Example Let $e_1, e_2, e_3, e_4, e_5$ denote the standard basis of $\mathbf{R}^5$, and let $\varphi_1, \varphi_2, \varphi_3, \varphi_4, \varphi_5$ denote the dual basis of $(\mathbf{R}^5)'$. Suppose

$U = \text{span}(e_1, e_2) = \{(x_1, x_2, 0, 0, 0) \in \mathbf{R}^5 : x_1, x_2 \in \mathbf{R}\}$.

Show that $U^0 = \text{span}(\varphi_3, \varphi_4, \varphi_5)$.

Solution Recall (see 3.97) that $\varphi_j$ is the linear functional on $\mathbf{R}^5$ that selects that $j^{\text{th}}$ coordinate: $\varphi_j(x_1, x_2, x_3, x_4, x_5) = x_j$.

First suppose $\varphi \in \text{span}(\varphi_3, \varphi_4, \varphi_5)$. Then there exist $c_3, c_4, c_5 \in \mathbf{R}$ such that $\varphi = c_3\varphi_3 + c_4\varphi_4 + c_5\varphi_5$. If $(x_1, x_2, 0, 0, 0) \in U$, then

$\varphi(x_1, x_2, 0, 0, 0) = (c_3\varphi_3 + c_4\varphi_4 + c_5\varphi_5)(x_1, x_2, 0, 0, 0) = 0$.

Thus $\varphi \in U^0$. In other words, we have shown that $\text{span}(\varphi_3, \varphi_4, \varphi_5) \subset U^0$.

To show the inclusion in the other direction, suppose $\varphi \in U^0$. Because the dual basis is a basis of $(\mathbf{R}^5)'$, there exist $c_1, c_2, c_3, c_4, c_5 \in \mathbf{R}$ such that $\varphi = c_1\varphi_1 + c_2\varphi_2 + c_3\varphi_3 + c_4\varphi_4 + c_5\varphi_5$. Because $e_1 \in U$ and $\varphi \in U^0$, we have

$0 = \varphi(e_1) = (c_1\varphi_1 + c_2\varphi_2 + c_3\varphi_3 + c_4\varphi_4 + c_5\varphi_5)(e_1) = c_1$.

Similarly, $e_2 \in U$ and thus $c_2 = 0$. Hence $\varphi = c_3\varphi_3 + c_4\varphi_4 + c_5\varphi_5$. Thus $\varphi \in \text{span}(\varphi_3, \varphi_4, \varphi_5)$, which shows that $U^0 \subset \text{span}(\varphi_3, \varphi_4, \varphi_5)$.
</div>

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
3.105 The annihilator is a subspace
Suppose  $U \subset V$ . Then  $U^{0}$  is a subspace of  $V'$ .
Proof Clearly  $0 \in U^{0}$  (here 0 is the zero linear functional on V), because the zero linear functional applied to every vector in U is 0.
Suppose  $\varphi, \psi \in U^{0}$ . Thus  $\varphi, \psi \in V'$  and  $\varphi(u) = \psi(u) = 0$  for every  $u \in U$ . If  $u \in U$ , then  $(\varphi + \psi)(u) = \varphi(u) + \psi(u) = 0 + 0 = 0$ . Thus  $\varphi + \psi \in U^{0}$ .
Similarly,  $U^{0}$  is closed under scalar multiplication. Thus 1.34 implies that  $U^{0}$  is a subspace of  $V'$ .
</div>

The next result shows that dim $U ^ { 0 }$ is the difference of dim V and dim U. For example, this shows that if U is a 2-dimensional subspace of $\mathbf { R } ^ { 5 }$ , then $U ^ { 0 }$ is a 3-dimensional subspace of $( \mathbf { R } ^ { 5 } ) ^ { \prime }$ <sup>0</sup>, as in Example 3.104.

The next result can be proved following the pattern of Example 3.104: choose a basis $u _ { 1 } , \ldots , u _ { m }$ of $U ,$ extend to a basis $u _ { 1 } , \ldots , u _ { m } , \ldots , u _ { n }$ of $V ,$ let $\varphi _ { 1 } , \ldots , \varphi _ { m } , \ldots , \varphi _ { n }$ be the dual basis of $V ^ { \prime } ,$ and then show $\varphi _ { m + 1 } , \ldots , \varphi _ { n }$ is a basis of $U ^ { 0 }$ , which implies the desired result.

You should construct the proof outlined in the paragraph above, even though a slicker proof is presented here.

## 3.106 Dimension of the annihilator

Suppose $V$ is finite-dimensional and U is a subspace of V. Then

$$
\dim U + \dim U ^ {0} = \dim V.
$$

Proof Let $i \in \mathcal { L } ( U , V )$ be the inclusion map defined by $i ( u ) = u$ for $u \in U .$ Thus $i ^ { \prime }$ is a linear map from $V ^ { \prime }$ to $U ^ { \prime } .$ The Fundamental Theorem of Linear Maps (3.22) applied to $i ^ { \prime }$ shows that

$$
\dim \text { range } i ^ {\prime} + \dim \text { null } i ^ {\prime} = \dim V ^ {\prime}.
$$

However, null $i ^ { \prime } = U ^ { 0 }$ (as can be seen by thinking about the definitions) and dim $V ^ { \prime } = \dim V ( { \bf b y } 3 . 9 5 ) $ , so we can rewrite the equation above as

$$
\dim \text { range } i ^ {\prime} + \dim U ^ {0} = \dim V.
$$

If $\varphi \in U ^ { \prime } ,$ then $\varphi$ can be extended to a linear functional on $V$ (see, for example, Exercise 11 in Section 3.A). The definition of $i ^ { \prime }$ shows that $i ^ { \prime } ( \psi ) = \varphi$ . Thus $\varphi \in \mathrm { r a n g e } i \prime ,$ which implies that range $i ^ { \prime } = U ^ { \prime } .$ . Hence dim range $i ^ { \prime } = \dim U ^ { \prime } = \dim U .$ , and the displayed equation above becomes the desired result.

The proof of part (a) of the result below does not use the hypothesis that V and W are finite-dimensional.

3.107 The null space of $T ^ { \prime }$

Suppose V and W are finite-dimensional and $T \in { \mathcal { L } } ( V , W )$ . Then

(a) null $T ^ { \prime } = ( \mathrm { r a n g e } T ) ^ { 0 }$ ;

(b) dim null $T ^ { \prime } = \dim \mathrm { n u l l } T + \dim W - \dim V .$

Proof

(a) First suppose $\varphi \in \mathrm { { n u l l } } T ^ { \prime } .$ Thus $0 = T ^ { \prime } ( \varphi ) = \varphi \circ T .$ . Hence

$$
0 = (\varphi \circ T) (v) = \varphi (T v) \quad \text {   for   every   } v \in V.
$$

Thus $\varphi \in ( \mathrm { r a n g e } T ) ^ { 0 }$ . This implies that null $T ^ { \prime } \subset ( \mathrm { r a n g e } T ) ^ { 0 }$

To prove the inclusion in the opposite direction, now suppose that $\varphi \in ( { \mathrm { r a n g e } } T ) ^ { 0 }$ . Thus $\varphi ( T \nu ) = 0$ for every vector $\nu \in V .$ Hence $0 = \varphi \circ T = T ^ { \prime } ( \varphi )$ . In other words, $\varphi \in \mathrm { { n u l l } } T ^ { \prime } ;$ , which shows that .range $T ) ^ { 0 } \subset$ null $T ^ { \prime } ,$ , completing the proof of (a).

(b) We have

$$
\begin{array}{r l} \dim \text { null } T ^ {\prime} & = \dim (\text { range } T) ^ {0} \\ & = \dim W - \dim \text { range } T \\ & = \dim W - (\dim V - \dim \text { null } T) \\ & = \dim \text { null } T + \dim W - \dim V, \end{array}
$$

where the first equality comes from (a), the second equality comes from 3.106, and the third equality comes from the Fundamental Theorem of Linear Maps (3.22).

The next result can be useful because sometimes it is easier to verify tha $T ^ { \prime }$ is injective than to show directly that $T$ is surjective.

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
3.108 T surjective is equivalent to  $T'$  injective
</div>

Suppose V and W are finite-dimensional and $T \in { \mathcal { L } } ( V , W )$ . Then $T$ is surjective if and only if $T ^ { \prime }$ is injective.

Proof The map $T \in { \mathcal { L } } ( V , W )$ is surjective if and only if range $T \ = \ W ,$ which happens if and only if .range $T ) { } ^ { \bar { 0 } } = \{ 0 \}$ , which happens if and only if null $T ^ { \prime } = \{ 0 \} [ \mathrm { b y } 3 . 1 0 7 ( \mathrm { a } ) ]$ , which happens if and only if $T ^ { \prime }$ is injective.

3.109 The range of $T ^ { \prime }$

Suppose $V$ and $W$ are finite-dimensional and $T \in { \mathcal { L } } ( V , W )$ . Then

(a) dim range T<sup>0</sup> <sub>D</sub> dim range $T$

(b) range $T ^ { \prime } = ( \mathrm { n u l l } T ) ^ { 0 }$

Proof

(a) We have

$$
\begin{array}{r l} \dim \text {range} T ^ {\prime} & = \dim W ^ {\prime} - \dim \text {null} T ^ {\prime} \\ & = \dim W - \dim (\text {range} T) ^ {0} \\ & = \dim \text {range} T, \end{array}
$$

where the first equality comes from the Fundamental Theorem of Linear Maps (3.22), the second equality comes from 3.95 and 3.107(a), and the third equality comes from 3.106.

(b) First suppose $\varphi \in$ range $T ^ { \prime } .$ Thus there exists $\psi ~ \in ~ W ^ { \prime }$ such that $\varphi = T ^ { \prime } ( \psi )$ . If $\nu \in$ null T, then

$$
\varphi (v) = \bigl (T ^ {\prime} (\psi) \bigr) v = (\psi \circ T) (v) = \psi (T v) = \psi (0) = 0.
$$

Hence $\varphi \in ( \mathrm { n u l l } T ) ^ { 0 }$ . This implies that range $T ^ { \prime } \subset ( \mathrm { n u l l } T ) ^ { 0 }$

We will complete the proof by showing that range $T ^ { \prime }$ and .null $T ) ^ { 0 }$ have the same dimension. To do this, note that

$$
\begin{array}{r l} \dim \text { range } T ^ {\prime} & = \dim \text { range } T \\ & = \dim V - \dim \text { null } T \\ & = \dim (\text { null } T) ^ {0}, \end{array}
$$

where the first equality comes from (a), the second equality comes from the Fundamental Theorem of Linear Maps (3.22), and the third equality comes from 3.106. ■

The next result should be compared to 3.108.

## 3.110 T injective is equivalent to $T ^ { \prime }$ surjective

Suppose V and $W$ are finite-dimensional and $T \in { \mathcal { L } } ( V , W )$ . Then $T$ is injective if and only if $T ^ { \prime }$ is surjective.

Proof The map $T \ \in \ { \mathcal { L } } ( V , W )$ is injective if and only if null $T ~ = ~ \{ 0 \}$ which happens if and only if .null $T ) ^ { 0 } = V ^ { \prime } ,$ , which happens if and only if range $T ^ { \prime } = V ^ { \prime } \ [ \mathrm { b y } \ 3 . 1 0 9 ( \mathrm { b } ) ]$ , which happens if and only if $T ^ { \prime }$ is surjective.

## The Matrix of the Dual of a Linear Map

We now define the transpose of a matrix.

## 3.111 Definition transpose, $A ^ { \mathfrak { t } }$

The transpose of a matrix A, denoted $A ^ { \mathfrak { t } }$ , is the matrix obtained from A by interchanging the rows and columns. More specifically, if A is an m-by-n matrix, then $A ^ { \mathfrak { t } }$ is the n-by-m matrix whose entries are given by the equation

$$
(A ^ {\mathsf {t}}) _ {k, j} = A _ {j, k}.
$$

3.112 Example $\mathrm { I f } \ A = \left( \begin{array} { c c } { { 5 } } & { { - 7 } } \\ { { 3 } } & { { 8 } } \\ { { - 4 } } & { { 2 } } \end{array} \right) $ , then ${ \cal A } ^ { \mathrm { t } } = \left( \begin{array} { c c c } { { 5 } } & { { 3 } } & { { - 4 } } \\ { { - 7 } } & { { 8 } } & { { 2 } } \end{array} \right)$

Note that here A is a 3-by-2 matrix and $A ^ { \mathfrak { t } }$ is a 2-by-3 matrix.

The transpose has nice algebraic properties: $( A + C ) ^ { \mathfrak { t } } = A ^ { \mathfrak { t } } + C ^ { \mathfrak { t } }$ and $( \lambda A ) ^ { \mathrm { t } } = \lambda A ^ { \mathrm { t } }$ for all $m { \mathrm { - b y } } { \cdot } n$ matrices $A , C$ and all $\lambda \in \mathbf { F }$ (see Exercise 33).

The next result shows that the transpose of the product of two matrices is the product of the transposes in the opposite order.

## 3.113 The transpose of the product of matrices

If A is an m-by-n matrix and C is an n-by-p matrix, then

$$
(A C) ^ {\mathrm{t}} = C ^ {\mathrm{t}} A ^ {\mathrm{t}}.
$$

Proof Suppose $1 \leq k \leq p$ and $1 \leq j \leq m$ . Then

$$
\begin{array}{l} \big ((A C) ^ {\mathrm{t}} \big) _ {k, j} = (A C) _ {j, k} \\ \qquad = \sum_ {r = 1} ^ {n} A _ {j, r} C _ {r, k} \\ \qquad = \sum_ {r = 1} ^ {n} (C ^ {\mathrm{t}}) _ {k, r} (A ^ {\mathrm{t}}) _ {r, j} \\ \qquad = (C ^ {\mathrm{t}} A ^ {\mathrm{t}}) _ {k, j}. \end{array}
$$

Thus $( A C ) ^ { \mathfrak { t } } = C ^ { \mathfrak { t } } A ^ { \mathfrak { t } }$ , as desired.

The setting for the next result is the assumption that we have a basis $\nu _ { 1 } , \ldots , \nu _ { n }$ of $V ,$ along with its dual basis $\varphi _ { 1 } , \ldots , \varphi _ { n }$ of $V ^ { \prime } .$ We also have a basis $w _ { 1 } , \ldots , w _ { m }$ of $W ,$ along with its dual basis $\psi _ { 1 } , \ldots , \psi _ { m }$ of $W ^ { \prime } .$ Thus ${ \mathcal { M } } ( T )$ is computed with respect to the bases just mentioned of $V$ and $W _ { \colon }$ and $\mathcal { M } ( T ^ { \prime } )$ is computed with respect to the dual bases just mentioned of $W ^ { \prime }$ and $V ^ { \prime } .$

## 3.114 The matrix of $T ^ { \prime }$ is the transpose of the matrix of $T$

Suppose $T \in { \mathcal { L } } ( V , W )$ . Then $\begin{array} { r } { \mathcal { M } ( T ^ { \prime } ) = \left( \mathcal { M } ( T ) \right) ^ { \mathrm { t } } } \end{array}$

Proof Let $A \ = \ { \mathcal { M } } ( T )$ and $C ~ = ~ \mathcal { M } ( T ^ { \prime } )$ . Suppose $1 ~ \leq ~ j ~ \leq ~ m$ and $1 \leq k \leq n$

From the definition of $\mathcal { M } ( T ^ { \prime } )$ we have

$$
T ^ {\prime} (\psi_ {j}) = \sum_ {r = 1} ^ {n} C _ {r, j} \varphi_ {r}.
$$

The left side of the equation above equals $\psi _ { j } \circ T .$ . Thus applying both sides of the equation above to $\nu _ { k }$ gives

$$
\begin{array}{c} (\psi_ {j} \circ T) (v _ {k}) = \sum_ {r = 1} ^ {n} C _ {r, j} \varphi_ {r} (v _ {k}) \\ = C _ {k, j}. \end{array}
$$

We also have

$$
\begin{array}{l} (\psi_ {j} \circ T) (v _ {k}) = \psi_ {j} (T v _ {k}) \\ \qquad = \psi_ {j} \Bigl (\sum_ {r = 1} ^ {m} A _ {r, k} w _ {r} \Bigr) \\ \qquad = \sum_ {r = 1} ^ {m} A _ {r, k} \psi_ {j} (w _ {r}) \\ \qquad = A _ {j, k}. \end{array}
$$

Comparing the last line of the last two sets of equations, we have $C _ { k , j } = A _ { j , k }$ Thus $C = A ^ { \mathrm { t } }$ . In other words, $\mathcal { M } ( T ^ { \prime } ) = \left( \mathcal { M } ( T ) \right) ^ { \mathrm { t } }$ , as desired.

## The Rank of a Matrix

We begin by defining two nonnegative integers that are associated with each matrix.

## 3.115 Definition row rank, column rank

Suppose A is an m-by-n matrix with entries in F.

\- The row rank of A is the dimension of the span of the rows of A in $\mathbf { F } ^ { 1 , n }$

The column rank of A is the dimension of the span of the columns of A in $\mathbf { F } ^ { m , 1 }$

3.116 Example Suppose $A = { \left( \begin{array} { l l l l } { 4 } & { 7 } & { 1 } & { 8 } \\ { 3 } & { 5 } & { 2 } & { 9 } \end{array} \right) }$ . Find the row rank of A and the column rank of A.

The row rank of A is the dimension of

$$
\operatorname{span} \left(\left( \begin{array}{c c c c} 4 & 7 & 1 & 8 \end{array} \right), \left( \begin{array}{c c c c} 3 & 5 & 2 & 9 \end{array} \right)\right)
$$

in $\mathbf { F } ^ { 1 , 4 }$ . Neither of the two vectors listed above in $\mathbf { F } ^ { 1 , 4 }$ is a scalar multiple of the other. Thus the span of this list of length 2 has dimension 2. In other words, the row rank of A is 2.

The column rank of A is the dimension of

$$
\operatorname{span} \left(\binom{4}{3}, \binom{7}{5}, \binom{1}{2}, \binom{8}{9}\right)
$$

in $\mathbf { F } ^ { 2 , 1 }$ . Neither of the first two vectors listed above in $\mathbf { F } ^ { 2 , 1 }$ is a scalar multiple of the other. Thus the span of this list of length 4 has dimension at least 2. The span of this list of vectors in $\mathbf { F } ^ { 2 , 1 }$ cannot have dimension larger than 2 because dim $\mathbf { F } ^ { 2 , 1 } = 2$ . Thus the span of this list has dimension 2. In other words, the column rank of A is 2.

Notice that no bases are in sight in the statement of the next result. Although ${ \mathcal { M } } ( T )$ in the next result depends on a choice of bases of V and W, the next result shows that the column rank of ${ \mathcal { M } } ( T )$ is the same for all such choices (because range $T$ does not depend on a choice of basis).

## 3.117 Dimension of range T equals column rank of ${ \mathcal { M } } ( T )$

Suppose V and W are finite-dimensional and $T ~ \in ~ { \mathcal { L } } ( V , W )$ Then dim range T equals the column rank of ${ \mathcal { M } } ( T )$

Proof Suppose $\nu _ { 1 } , \ldots , \nu _ { n }$ is a basis of V and $w _ { 1 } , \ldots , w _ { m }$ is a basis of W. The function that takes $w \in$ span $( T \nu _ { 1 } , \ldots , T \nu _ { n } )$ to $\mathcal M ( \boldsymbol w )$ is easily seen to be an isomorphism from span $( T \nu _ { 1 } , \ldots , T \nu _ { n } )$ onto span $\left( \mathcal { M } ( T \nu _ { 1 } ) , \ldots , \mathcal { M } ( T \nu _ { n } ) \right)$ Thus dim span $( T \nu _ { 1 } , \dots , T \nu _ { n } ) = \dim \operatorname { s p a n } \bigl ( \mathcal { M } ( T \nu _ { 1 } ) , \dots , \mathcal { M } ( T \nu _ { n } ) \bigr )$ , where -the last dimension equals the column rank of ${ \mathcal { M } } ( T )$

It is easy to see that range $T = \operatorname { s p a n } ( T \nu _ { 1 } , \ldots , T \nu _ { n } )$ . Thus we have dim range $T = \mathrm { d i m } \operatorname { s p a n } ( T \nu _ { 1 } , \dots , T \nu _ { n } ) =$ the column rank of ${ \mathcal { M } } ( T )$ , as desired. ■

In Example 3.116, the row rank and column rank turned out to equal each other. The next result shows that this always happens.

## 3.118 Row rank equals column rank

Suppose $A \in \mathbf { F } ^ { m , n }$ . Then the row rank of A equals the column rank of A.

Proof Define $T \colon \mathbf { F } ^ { n , 1 } \to \mathbf { F } ^ { m , 1 }$ by $T x = A x$ . Thus $\mathcal { M } ( T ) = A$ , where ${ \mathcal { M } } ( T )$ is computed with respect to the standard bases of $\mathbf { F } ^ { n , 1 }$ and $\mathbf { F } ^ { m , 1 }$ . Now

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
column rank of $A =$ column rank of $\mathcal{M}(T)$ $= \dim \operatorname {range} T$ $= \dim \operatorname {range} T^{\prime}$ $= \operatorname {column}\operatorname {rank}\operatorname {of}\mathcal{M}(T^{\prime})$ $= \operatorname {column}\operatorname {rank}\operatorname {of}A^{\mathrm{t}}$ $= \operatorname {row}\operatorname {rank}\operatorname {of}A,$
</div>

where the second equality above comes from 3.117, the third equality comes from 3.109(a), the fourth equality comes from 3.117 (where $\mathcal { M } ( T ^ { \prime } )$ is computed with respect to the dual bases of the standard bases), the fifth equality comes from 3.114, and the last equality follows easily from the definitions.

The last result allows us to dispense with the terms “row rank” and “column rank” and just use the simpler term “rank”.

## 3.119 Definition rank

The rank of a matrix $A \in \mathbf { F } ^ { m , n }$ is the column rank of A.

1 Explain why every linear functional is either surjective or the zero map.

2 Give three distinct examples of linear functionals on $\mathbf { R } ^ { [ 0 , 1 ] }$

3 Suppose V is finite-dimensional and $\nu \in V$ with $\nu \neq 0$ . Prove that there exists $\varphi \in V ^ { \prime }$ such that $\varphi ( \nu ) = 1$

4 Suppose V is finite-dimensional and U is a subspace of V such that $U \neq V .$ Prove that there exists $\varphi \in V ^ { \prime }$ such that $\varphi ( u ) = 0$ for every $u \in U$ but $\varphi \neq 0$

5 Suppose $V _ { 1 } , \ldots , V _ { m }$ are vector spaces. Prove that $( V _ { 1 } \times \cdots \times V _ { m } ) ^ { \prime }$ and $V _ { 1 } ^ { \prime } \times \cdots \times V _ { m } ^ { \prime }$ are isomorphic vector spaces.

6 Suppose V is finite-dimensional and $\nu _ { 1 } , \ldots , \nu _ { m } \in V .$ Define a linear map $\Gamma \colon V ^ { \prime } \to \mathbf { F } ^ { m }$ by

$$
\Gamma (\varphi) = \bigl (\varphi (v _ {1}), \dots , \varphi (v _ {m}) \bigr).
$$

(a) Prove that $\nu _ { 1 } , \ldots , \nu _ { m }$ spans V if and only if  is injective.

(b) Prove that $\nu _ { 1 } , \ldots , \nu _ { m }$ is linearly independent if and only if  is surjective.

7 Suppose m is a positive integer. Show that the dual basis of the basis $1 , x , \ldots , x ^ { m }$ of $\mathcal { P } _ { m } ( \mathbf { R } )$ is $\varphi _ { 0 } , \varphi _ { 1 } , \ldots , \varphi _ { m }$ , where $\begin{array} { r } { \varphi _ { j } ( p ) = \frac { p ^ { ( j ) } ( 0 ) } { j ! } } \end{array}$ . Here $p ^ { ( j ) }$ denotes the $j ^ { \mathrm { t h } }$ derivative of $p$ , with the understanding that the $0 ^ { \mathrm { t h } }$ derivative of $p$ is $p$ .

8 Suppose m is a positive integer.

(a) Show that 1; $x - 5 , \ldots , ( x - 5 ) ^ { m }$ is a basis of ${ \mathcal { P } } _ { m } ( \mathbf { R } )$ .

(b) What is the dual basis of the basis in part $( \mathrm { a } ) ?$

9 Suppose $\nu _ { 1 } , \ldots , \nu _ { n }$ is a basis of V and $\varphi _ { 1 } , \ldots , \varphi _ { n }$ is the corresponding dual basis of $V ^ { \prime } .$ Suppose $\in V ^ { \prime } .$ Prove that

$$
\psi = \psi (v _ {1}) \varphi_ {1} + \dots + \psi (v _ {n}) \varphi_ {n}.
$$

10 Prove the first two bullet points in 3.101.

11 Suppose A is an m-by-n matrix with $A \neq 0$ . Prove that the rank of A is 1 if and only if there exist $( c _ { 1 } , \ldots , c _ { m } ) \in \mathbf { F } ^ { m }$ and $( d _ { 1 } , \ldots , d _ { n } ) \in \mathbf { F } ^ { n }$ such that $A _ { j , k } = c _ { j } d _ { k }$ for every $j = 1 , \dots , m$ and every $k = 1 , \ldots , n$

12 Show that the dual map of the identity map on V is the identity map on V<sup>0</sup>.

13 Define $T : \mathbf { R } ^ { 3 }  \mathbf { R } ^ { 2 } \mathrm { b y } T ( x , y , z ) = ( 4 x + 5 y + 6 z , 7 x + 8 y + 9 z )$ Suppose $\varphi _ { 1 } , \varphi _ { 2 }$ denotes the dual basis of the standard basis of ${ \bf R } ^ { 2 }$ and $\psi _ { 1 } , \psi _ { 2 } , \psi _ { 3 }$ denotes the dual basis of the standard basis of $\mathbf { R } ^ { 3 }$

(a) Describe the linear functionals $T ^ { \prime } ( \varphi _ { 1 } )$ and $T ^ { \prime } ( \varphi _ { 2 } )$

(b) Write $T ^ { \prime } ( \varphi _ { 1 } )$ and $T ^ { \prime } ( \varphi _ { 2 } )$ as linear combinations of $\psi _ { 1 } , \psi _ { 2 } , \psi _ { 3 }$

14 Define $T \colon { \mathcal { P } } ( \mathbf { R } )  { \mathcal { P } } ( \mathbf { R } )$ by $( T p ) ( x ) = x ^ { 2 } p ( x ) + p ^ { \prime \prime } ( x )$ for $x \in \mathbf { R }$

(a) Suppose $\varphi \in { \mathcal { P } } ( \mathbf { R } ) ^ { \prime }$ is defined by $\varphi ( p ) = p ^ { \prime } ( 4 )$ . Describe the linear functional $T ^ { \prime } ( \varphi )$ on ${ \mathcal { P } } ( \mathbf { R } )$

(b) Suppose $\varphi \in { \mathcal { P } } ( \mathbf { R } ) ^ { \prime }$ is defined by $\begin{array} { r } { \varphi ( p ) = \int _ { 0 } ^ { 1 } p ( x ) d x } \end{array}$ . Evaluate $\big ( T ^ { \prime } ( \varphi ) \big ) ( x ^ { 3 } )$

15 Suppose W is finite-dimensional and $T \in { \mathcal { L } } ( V , W )$ . Prove that $T ^ { \prime } = 0$ if and only if $T = 0$

16 Suppose V and W are finite-dimensional. Prove that the map that takes $T \in { \mathcal { L } } ( V , W )$ to $T ^ { \prime } \in \mathcal { L } ( W ^ { \prime } , V ^ { \prime } )$ is an isomorphism of ${ \mathcal { L } } ( V , W )$ onto $\mathcal { L } ( W ^ { \prime } , V ^ { \prime } )$

17 Suppose $U \subset V .$ Explain why $U ^ { 0 } = \{ \varphi \in V ^ { \prime } : U \subset \mathrm { n u l l } \varphi \}$

18 Suppose V is finite-dimensional and $U \subset V .$ Show that $U = \{ 0 \}$ if and only if $U ^ { 0 } = V ^ { \prime } .$

19 Suppose V is finite-dimensional and U is a subspace of V. Show that $U = V$ if and only if $U ^ { 0 } = \{ 0 \}$

20 Suppose U and W are subsets of V with $U \subset W .$ Prove that $W ^ { 0 } \subset U ^ { 0 }$

21 Suppose V is finite-dimensional and U and W are subspaces of V with $W ^ { 0 } \subset U ^ { 0 }$ . Prove that $U \subset W .$

22 Suppose U; W are subspaces of V. Show that $( U + W ) ^ { 0 } = U ^ { 0 } \cap W ^ { 0 }$

23 Suppose V is finite-dimensional and U and W are subspaces of V. Prove that $( U \cap W ) ^ { 0 } = U ^ { 0 } + W ^ { 0 }$

24 Prove 3.106 using the ideas sketched in the discussion before the statement of 3.106.

25 Suppose V is finite-dimensional and U is a subspace of V. Show that

$$
U = \{v \in V: \varphi (v) = 0 \text {   for   every   } \varphi \in U ^ {0} \}.
$$

26 Suppose V is finite-dimensional and  is a subspace of $V ^ { \prime } .$ Show that

$$
\Gamma = \{v \in V: \varphi (v) = 0 \text {   for   every   } \varphi \in \Gamma \} ^ {0}.
$$

27 Suppose $T \in \mathcal { L } ( \mathcal { P } _ { 5 } ( \mathbf { R } ) , \mathcal { P } _ { 5 } ( \mathbf { R } ) )$ and null $T ^ { \prime } = \operatorname { s p a n } ( \varphi )$ , where $\varphi$ is -the linear functional on ${ \mathcal { P } } _ { 5 } ( \mathbf { R } )$ defined by $\varphi ( p ) = p ( 8 )$ . Prove that range $T = \{ p \in { \mathcal { P } } _ { 5 } ( \mathbf { R } ) : p ( 8 ) = 0 \}$

28 Suppose V and W are finite-dimensional, $T \in { \mathcal { L } } ( V , W )$ , and there exists $\varphi \in W ^ { \prime }$ such that null $T ^ { \prime } = \operatorname { s p a n } ( \varphi )$ . Prove that range $T = { \mathrm { n u l l } } \varphi$

29 Suppose V and W are finite-dimensional, $T \in { \mathcal { L } } ( V , W )$ , and there exists $\varphi \in V ^ { \prime }$ such that range $T ^ { \prime } = \operatorname { s p a n } ( \varphi )$ . Prove that null $T = { \mathrm { n u l l } } \varphi$

30 Suppose V is finite-dimensional and $\varphi _ { 1 } , \ldots , \varphi _ { m }$ is a linearly independent list in $V ^ { \prime } .$ Prove that

$$
\dim \bigl ((\text { null } \varphi_ {1}) \cap \dots \cap (\text { null } \varphi_ {m}) \bigr) = (\dim V) - m.
$$

31 Suppose V is finite-dimensional and $\varphi _ { 1 } , \ldots , \varphi _ { n }$ is a basis of $V ^ { \prime } .$ Show that there exists a basis of V whose dual basis is $\varphi _ { 1 } , \ldots , \varphi _ { n }$

32 Suppose $T \in { \mathcal { L } } ( V )$ , and $u _ { 1 } , \ldots , u _ { n }$ and $\nu _ { 1 } , \ldots , \nu _ { n }$ are bases of V. Prove that the following are equivalent:

(a) T is invertible.

(b) The columns of ${ \mathcal { M } } ( T )$ are linearly independent in $\mathbf { F } ^ { n , 1 }$

(c) The columns of ${ \mathcal { M } } ( T )$ span $\mathbf { F } ^ { n , 1 }$

(d) The rows of ${ \mathcal { M } } ( T )$ are linearly independent in $\mathbf { F } ^ { 1 , n }$

(e) The rows of ${ \mathcal { M } } ( T )$ span $\mathbf { F } ^ { 1 , n }$

Here .T/ means $\mathcal { M } \big ( T , ( u _ { 1 } , \dots , u _ { n } ) , ( \nu _ { 1 } , \dots , u _ { n } ) \big )$

Suppose m and n are positive integers. Prove that the function that takes A to $A ^ { \mathfrak { t } }$ is a linear map from ${ \bf F } ^ { m , n }$ to $\mathbf { F } ^ { n , m }$ . Furthermore, prove that this linear map is invertible.

34 The double dual space of V, denoted $V ^ { \prime \prime } ,$ is defined to be the dual space of $V ^ { \prime } .$ In other words, $V ^ { \prime \prime } = ( V ^ { \prime } ) _ { } ^ { \prime }$ . Define $\Lambda \colon V  V ^ { \prime \prime }$ by

$$
(\Lambda v) (\varphi) = \varphi (v)
$$

for $\nu \in V$ and $\varphi \in V ^ { \prime } .$

(a) Show that ƒ is a linear map from V to $V ^ { \prime \prime } .$

(b) Show that if $T \in { \mathcal { L } } ( V )$ , then $T ^ { \prime \prime } \circ \Lambda = \Lambda \circ T ;$ where $T ^ { \prime \prime } = ( T ^ { \prime } ) ^ { \prime } .$

(c) Show that if V is finite-dimensional, then ƒ is an isomorphism from V onto $V ^ { \prime \prime } .$

[Suppose V isfinite-dimensional. Then V and $V ^ { \prime }$ are isomorphic, but finding an isomorphismfrom V onto $V ^ { \prime }$ generally requires choosing a basis of V. In contrast, the isomorphism ƒ from V onto $V ^ { \prime \prime }$ does not require a choice ofbasis and thus is considered more natural.]

Show that $\big ( \mathcal { P } ( \mathbf { R } ) \big ) ^ { \prime }$ and $\mathbf { R } ^ { \infty }$ are isomorphic.

Suppose U is a subspace of V. Let $i \colon U \to V$ be the inclusion map defined by $i ( u ) = u$ . Thus $i ^ { \prime } \in \mathcal { L } ( V ^ { \prime } , U ^ { \prime } )$

(a) Show that null $i ^ { \prime } = U ^ { 0 }$

(b) Prove that if V is finite-dimensional, then range $i ^ { \prime } = U ^ { \prime } .$

(c) Prove that if V is finite-dimensional, then $\widetilde { i ^ { \prime } }$ is an isomorphism from $V ^ { \prime } / U ^ { 0 }$ onto $U ^ { \prime } .$

[The isomorphism in part (c) is natural in that it does not depend on a choice ofbasis in either vector space.]

Suppose U is a subspace of V. Let $\pi \colon V \to V / U$ be the usual quotient map. Thus $\pi ^ { \prime } \in \mathcal { L } \big ( ( V / U ) ^ { \prime } , V ^ { \prime } \big )$

(a) Show that $\pi ^ { \prime }$ is injective.

(b) Show that range $\pi ^ { \prime } = U ^ { 0 }$

(c) Conclude that $\pi ^ { \prime }$ is an isomorphism from $( V / U ) ^ { \prime }$ onto $U ^ { 0 }$

[The isomorphism in part (c) is natural in that it does not depend on a choice of basis in either vector space. In fact, there is no assumption here that any ofthese vector spaces arefinite-dimensional.]

![](/images/1fcb9e7b66cb9098bee4c574d8a74d5e2b6e18bd804757828a053e122e90d62f.jpg)

![](/images/b6e67c01ffe3cefb9678d4bcbc48287d76d522884f3db4451467b8ca37b1974c.jpg)  
Statue ofPersian mathematician and poet Omar Khayyám (1048–1131), whose algebra book written in 1070 contained thefirst serious study ofcubic polynomials.
