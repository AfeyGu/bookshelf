## Operators on Real Vector Spaces

In the last chapter we learned about the structure of an operator on a finitedimensional complex vector space. In this chapter, we will use our results about operators on complex vector spaces to learn about operators on real vector spaces.

Our assumptions for this chapter are as follows:

9.1 Notation F, V

\- F denotes R or C.

\- V denotes a finite-dimensional nonzero vector space over F.

## LEARNING OBJECTIVES FOR THIS CHAPTER

complexification of a real vector space

complexification of an operator on a real vector space

operators on finite-dimensional real vector spaces have an eigenvalue or a 2-dimensional invariant subspace

characteristic polynomial and the Cayley–Hamilton Theorem

description of normal operators on a real inner product space

description of isometries on a real inner product space

## 9.A Complexification

## Complexification of a Vector Space

As we will soon see, a real vector space V can be embedded, in a natural way, in a complex vector space called the complexification of V. Each operator on V can be extended to an operator on the complexification of V. Our results about operators on complex vector spaces can then be translated to information about operators on real vector spaces.

We begin by defining the complexification of a real vector space.

## 9.2 Definition complexification of V, V

Suppose V is a real vector space.

\- The complexification of V, denoted V , equals $V \times V .$ An element of V is an ordered pair .u; v/, where u; $\nu \in V ,$ but we will write this as $u + i \nu$

\- Addition on V is defined by

$$
(u _ {1} + i v _ {1}) + (u _ {2} + i v _ {2}) = (u _ {1} + u _ {2}) + i (v _ {1} + v _ {2})
$$

for $u _ { 1 } , \nu _ { 1 } , u _ { 2 } , \nu _ { 2 } \in V .$

\- Complex scalar multiplication on V is defined by

$$
(a + b i) (u + i v) = (a u - b v) + i (a v + b u)
$$

for a; $b \in \mathbf { R }$ and u; $\nu \in V .$

Motivation for the definition above of complex scalar multiplication comes from usual algebraic properties and the identity $i ^ { 2 } = - 1$ . If you remember the motivation, then you do not need to memorize the definition above.

We think of V as a subset of $V _ { \mathbf { C } }$ by identifying $u ~ \in ~ V$ with $u + i 0$ The construction of $V _ { \mathbf { C } }$ from V can then be thought of as generalizing the construction of $\mathbf { C } ^ { n }$ from $\mathbf { R } ^ { n }$

9.3 V is a complex vector space.

Suppose V is a real vector space. Then with the definitions of addition and scalar multiplication as above, V is a complex vector space.

The proof of the result above is left as an exercise for the reader. Note that the additive identity of $V _ { \mathbf { C } }$ is $0 + i 0$ , which we write as just 0.

Probably everything that you think should work concerning complexification does work, usually with a straightforward verification, as illustrated by the next result.

9.4 Basis of V is basis of $V _ { \mathbf { C } }$

Suppose V is a real vector space.

(a) If $\nu _ { 1 } , \ldots , \nu _ { n }$ is a basis of $V$ (as a real vector space), then $\nu _ { 1 } , \ldots , \nu _ { n }$ is a basis of $V _ { \mathbf { C } }$ (as a complex vector space).

(b) The dimension of $V _ { \mathbf { C } }$ (as a complex vector space) equals the dimension of V (as a real vector space).

Proof To prove (a), suppose $\nu _ { 1 } , \ldots , \nu _ { n }$ is a basis of the real vector space $V .$ Then span $( \nu _ { 1 } , \ldots , \nu _ { n } )$ in the complex vector space $V _ { \mathbf { C } }$ contains all the vectors $\nu _ { 1 } , \ldots , \nu _ { n } , i \nu _ { 1 } , \ldots , i \nu _ { n }$ . Thus $\nu _ { 1 } , \ldots , \nu _ { n }$ spans the complex vector space $V _ { \mathbf { C } }$

To show that $\nu _ { 1 } , \ldots , \nu _ { n }$ is linearly independent in the complex vector space $V _ { \mathbf { C } }$ , suppose $\lambda _ { 1 } , \ldots , \lambda _ { n } \in \mathbf { C }$ and

$$
\lambda_ {1} v _ {1} + \dots + \lambda_ {n} v _ {n} = 0.
$$

Then the equation above and our definitions imply that

$$
(\operatorname{Re} \lambda_ {1}) v _ {1} + \dots + (\operatorname{Re} \lambda_ {n}) v _ {n} = 0 \quad \text { and } \quad (\operatorname{Im} \lambda_ {1}) v _ {1} + \dots + (\operatorname{Im} \lambda_ {n}) v _ {n} = 0.
$$

Because $\nu _ { 1 } , \ldots , \nu _ { n }$ is linearly independent in V, the equations above imply $\mathrm { R e } \lambda _ { 1 } = \dots = \mathrm { R e } \lambda _ { n } = 0$ and Im $\lambda _ { 1 } = \cdots = \operatorname { I m } _ { n } = 0$ . Thus we have $\lambda _ { 1 } \ = \ \cdots \ = \ \lambda _ { n } \ = \ 0 .$ Hence $\nu _ { 1 } , \ldots , \nu _ { n }$ is linearly independent in $V _ { \mathbf { C } }$ completing the proof of (a).

Clearly (b) follows immediately from (a).

## Complexification of an Operator

Now we can define the complexification of an operator.

## 9.5 Definition complexification of T, T<sub>C</sub>

Suppose V is a real vector space and $T \in { \mathcal { L } } ( V )$ . The complexification of $T ,$ denoted $T _ { \mathbf { C } }$ , is the operator $T _ { \mathbf { C } } \in \mathcal { L } ( V _ { \mathbf { C } } )$ defined by

$$
T _ {\mathbf {C}} (u + i v) = T u + i T v
$$

for $u , \nu \in V .$

You should verify that if V is a real vector space and $T \in { \mathcal { L } } ( V )$ , then $T _ { \mathbf { C } }$ is indeed in $\mathcal { L } ( V _ { \mathbf { C } } )$ . The key point here is that our definition of complex scalar multiplication can be used to show that $T _ { \mathbf { C } } \big ( \lambda ( u + i \nu ) \big ) = \lambda T _ { \mathbf { C } } ( u + i \nu )$ for all $u , \nu \in V$ and all complex numbers $\lambda$

The next example gives a good way to think about the complexification of a typical operator.

9.6 Example Suppose A is an $n { \mathrm { - } } \mathbf { b } \mathbf { y } { \mathrm { - } } n$ matrix of real numbers. Define $T \in \mathcal { L } ( \mathbf { R } ^ { n } )$ by $T x = A x$ , where elements of $\mathbf { R } ^ { n }$ are thought of as n-by-1 column vectors. Identifying the complexification of $\mathbf { R } ^ { n }$ with $\mathbf { C } ^ { n }$ , we then have $T _ { \bf C } z = A z$ for each $z \in \mathbf { C } ^ { n }$ , where again elements of $\mathbf { C } ^ { n }$ are thought of as n-by-1 column vectors.

In other words, if T is the operator of matrix multiplication by A on $\mathbf { R } ^ { n }$ then the complexification $T _ { \mathbf { C } }$ is also matrix multiplication by A but now acting on the larger domain $\mathbf { C } ^ { n }$

The next result makes sense because 9.4 tells us that a basis of a real vector space is also a basis of its complexification. The proof of the next result follows immediately from the definitions.

## 9.7 Matrix of $T _ { \mathbf { C } }$ equals matrix of $T$

Suppose V is a real vector space with basis $\nu _ { 1 } , \ldots , \nu _ { n }$ and $T \in { \mathcal { L } } ( V )$ Then $\mathcal { M } ( T ) = \mathcal { M } ( T _ { \mathbf { C } } )$ , where both matrices are with respect to the basis $\nu _ { 1 } , \ldots , \nu _ { n }$

The result above and Example 9.6 provide complete insight into complexification, because once a basis is chosen, every operator essentially looks like Example 9.6. Complexification of an operator could have been defined using matrices, but the approach taken here is more natural because it does not depend on the choice of a basis.

We know that every operator on a nonzero finite-dimensional complex vector space has an eigenvalue (see 5.21) and thus has a 1-dimensional invariant subspace. We have seen an example [5.8(a)] of an operator on a nonzero finite-dimensional real vector space with no eigenvalues and thus no 1-dimensional invariant subspaces. However, we now show that an invariant subspace of dimension 1 or 2 always exists. Notice how complexification leads to a simple proof of this result.

## 9.8 Every operator has an invariant subspace of dimension 1 or 2

Every operator on a nonzero finite-dimensional vector space has an invariant subspace of dimension 1 or 2.

Proof Every operator on a nonzero finite-dimensional complex vector space has an eigenvalue (5.21) and thus has a 1-dimensional invariant subspace.

Hence assume V is a real vector space and $T \in { \mathcal { L } } ( V )$ . The complexification $T _ { \mathbf { C } }$ has an eigenvalue $a + b i ~ ( \mathrm { b y } ~ 5 . 2 1 )$ , where $a , b \in \mathbf { R }$ . Thus there exist $u , \nu \in V ,$ not both 0, such that $T _ { \mathbf { C } } ( u + i \nu ) = ( a + b i ) ( u + i \nu )$ . Using the definition of $T _ { \mathbf { C } }$ , the last equation can be rewritten as

$$
T u + i T v = (a u - b v) + (a v + b u) i.
$$

Thus

$$
T u = a u - b v \quad \text { and } \quad T v = a v + b u.
$$

Let $U$ equal the span in V of the list u; v. Then U is a subspace of $V$ with dimension 1 or 2. The equations above show that U is invariant under $T ,$ completing the proof. ■

## The Minimal Polynomial of the Complexification

Suppose $V$ is a real vector space and $T \in { \mathcal { L } } ( V )$ . Repeated application of the definition of $T _ { \mathbf { C } }$ shows that

## 9.9

$$
(T _ {\mathbf {C}}) ^ {n} (u + i v) = T ^ {n} u + i T ^ {n} v
$$

for every positive integer n and all $u , \nu \in V .$

Notice that the next result implies that the minimal polynomial of $T _ { \mathbf { C } }$ has real coefficients.

## 9.10 Minimal polynomial of $T _ { \mathbf { C } }$ equals minimal polynomial of $T$

Suppose V is a real vector space and $T \in { \mathcal { L } } ( V )$ . Then the minimal polynomial of $T _ { \mathbf { C } }$ equals the minimal polynomial of $T .$

Proof Let $p \in { \mathcal { P } } ( \mathbf { R } )$ denote the minimal polynomial of T. From 9.9 it is easy to see that $p ( T _ { \mathbf { C } } ) = \bigl ( p ( T ) \bigr ) _ { \mathbf { C } }$ , and thus $p ( T _ { \mathbf { C } } ) = 0$

Suppose $q \in \mathcal { P } ( \mathbf { C } )$ - is a monic polynomial such that $q ( T _ { \mathbf { C } } ) = 0$ . Then ${ \big ( } q ( T _ { \mathbf { C } } ) { \big ) } ( u ) = 0$ for every $u \in V .$ Letting r denote the polynomial whose $j ^ { \mathrm { t h } }$ - coefficient is the real part of the $j ^ { \mathrm { t h } }$ coefficient of $q$ , we see that $r$ is a monic polynomial and $r ( T ) = 0$ . Thus deg $q = \deg r \geq \deg p$

The conclusions of the two previous paragraphs imply that $p$ is the minimal polynomial of $T _ { \mathbf { C } }$ , as desired.

## Eigenvalues of the Complexification

Now we turn to questions about the eigenvalues of the complexification of an operator. Again, everything that we expect to work indeed works easily.

We begin with a result showing that the real eigenvalues of $T _ { \mathbf { C } }$ are precisely the eigenvalues of $T .$ We give two different proofs of this result. The first proof is more elementary, but the second proof is shorter and gives some useful insight.

## 9.11 Real eigenvalues of $T _ { \mathbf { C } }$

Suppose $V$ is a real vector space, $T \in { \mathcal { L } } ( V )$ , and $\lambda \in \mathbf { R }$ . Then $\lambda$ is an eigenvalue of $T _ { \mathbf { C } }$ if and only if - is an eigenvalue of $T .$

Proof 1 First suppose $\lambda$ is an eigenvalue of T. Then there exists $\nu \in V$ with $\nu \neq 0$ such that $T \nu = \lambda \nu$ . Thus $T _ { \mathbf { C } } \nu = \lambda \nu$ , which shows that - is an eigenvalue of $T _ { \mathbf { C } }$ , completing one direction of the proof.

To prove the other direction, suppose now that - is an eigenvalue of $T _ { \mathbf { C } }$ . Then there exist $u , \nu \in V$ with $u + i \nu \neq 0$ such that

$$
T _ {\mathbf {C}} (u + i v) = \lambda (u + i v).
$$

The equation above implies that $T u = \lambda u$ and $T \nu = \lambda \nu$ . Because $u \ne 0$ or $\nu \neq 0$ , this implies that - is an eigenvalue of T, completing the proof.

Proof 2 The (real) eigenvalues of $T$ are the (real) zeros of the minimal polynomial of $T ( \mathrm { b y } 8 . 4 9 )$ . The real eigenvalues of $T _ { \mathbf { C } }$ are the real zeros of the minimal polynomial of $T _ { \mathbf { C } }$ (again by 8.49). These two minimal polynomials are the same (by 9.10). Thus the eigenvalues of $T$ are precisely the real eigenvalues of $T _ { \mathbf { C } }$ , as desired.

Our next result shows that $T _ { \mathbf { C } }$ behaves symmetrically with respect to an eigenvalue - and its complex conjugate $\bar { \lambda }$ .

9.12 $T _ { \mathbf { C } } - \lambda I$ and T -I<sup>N</sup>

Suppose $V$ is a real vector space, $T \in { \mathcal { L } } ( V ) , \lambda \in \mathbf { C } .$ j is a nonnegative integer, and $u , \nu \in V .$ . Then

$$
(T _ {\mathbf {C}} - \lambda I) ^ {j} (u + i v) = 0 \quad \text { if   and   only   if } \quad (T _ {\mathbf {C}} - \bar {\lambda} I) ^ {j} (u - i v) = 0.
$$

Proof We will prove this result by induction on $j$ . To get started, note that if $j = 0$ then (because an operator raised to the power 0 equals the identity operator) the result claims that $u + i \nu = 0$ if and only if $u - i \nu = 0$ , which is clearly true.

Thus assume by induction that $j \geq 1$ and the desired result holds for $j - 1$ Suppose $( T _ { \bf C } - \lambda I ) ^ { j } ( u + i \nu ) = 0$ . Then

## 9.13

$$
(T _ {\mathbf {C}} - \lambda I) ^ {j - 1} \big ((T _ {\mathbf {C}} - \lambda I) (u + i v) \big) = 0.
$$

Writing $\lambda = a + b i$ , where $a , b \in \mathbf { R }$ , we have

## 9.14

$$
(T _ {\mathbf {C}} - \lambda I) (u + i v) = (T u - a u + b v) + i (T v - a v - b u)
$$

and

## 9.15

$$
(T _ {\mathbf {C}} - \bar {\lambda} I) (u - i v) = (T u - a u + b v) - i (T v - a v - b u).
$$

Our induction hypothesis, 9.13, and 9.14 imply that

$$
(T _ {\mathbf {C}} - \bar {\lambda} I) ^ {j - 1} \big ((T u - a u + b v) - i (T v - a v - b u) \big) = 0.
$$

Now the equation above and 9.15 imply that $( T _ { \bf C } - { \bar { \lambda } } I ) ^ { j } ( u - i \nu ) = 0 .$ completing the proof in one direction.

The other direction is proved by replacing - with $\bar { \lambda } .$ , replacing v with v, and then using the first direction. ■

An important consequence of the result above is the next result, which states that if a number is an eigenvalue of $T _ { \mathbf { C } }$ , then its complex conjugate is also an eigenvalue of $T _ { \mathbf { C } }$

9.16 Nonreal eigenvalues of $T _ { \mathbf { C } }$ come in pairs

Suppose $V$ is a real vector space, $T \in { \mathcal { L } } ( V )$ , and $\lambda \in \mathbf { C }$ Then $\lambda$ is an eigenvalue of $T _ { \mathbf { C } }$ if and only if $\bar { \lambda }$ is an eigenvalue of $T _ { \mathbf { C } }$

Proof Take $j = 1 \sin 9 . 1 2 .$

By definition, the eigenvalues of an operator on a real vector space are real numbers. Thus when mathematicians sometimes informally mention the complex eigenvalues of an operator on a real vector space, what they have in mind is the eigenvalues of the complexification of the operator.

Recall that the multiplicity of an eigenvalue is defined to be the dimension of the generalized eigenspace corresponding to that eigenvalue (see 8.24). The next result states that the multiplicity of an eigenvalue of a complexification equals the multiplicity of its complex conjugate.

## 9.17 Multiplicity of - equals multiplicity of $\bar { \lambda }$

Suppose $V$ is a real vector space, $T \in { \mathcal { L } } ( V )$ , and $\lambda \in \mathbf { C }$ is an eigenvalue of $T _ { \mathbf { C } }$ Then the multiplicity of - as an eigenvalue of $T _ { \mathbf { C } }$ equals the multiplicity of $\bar { \lambda }$ as an eigenvalue of $T _ { \mathbf { C } }$

Proof Suppose $u _ { 1 } + i \nu _ { 1 } , \ldots , u _ { m } + i \nu _ { m }$ is a basis of the generalized eigenspace $G ( \lambda , T _ { \bf C } )$ , where $u _ { 1 } , \ldots , u _ { m } , \nu _ { 1 } , \ldots , \nu _ { m } \in V .$ Then using 9.12, routine arguments show that $u _ { 1 } - i \nu _ { 1 } , \ldots , u _ { m } - i \nu _ { m }$ is a basis of the generalized eigenspace $G ( \bar { \lambda } , T _ { \bf C } )$ . Thus both - and $\bar { \lambda }$ have multiplicity m as eigenvalues of $T _ { \mathbf { C } }$

9.18 Example Suppose $T \in \mathcal { L } ( \mathbf { R } ^ { 3 } )$ is defined by

$$
T (x _ {1}, x _ {2}, x _ {3}) = (2 x _ {1}, x _ {2} - x _ {3}, x _ {2} + x _ {3}).
$$

The matrix of $T$ with respect to the standard basis of $\mathbf { R } ^ { 3 }$ is $\left( \begin{array} { c c c } { { 2 } } & { { 0 } } & { { 0 } } \\ { { 0 } } & { { 1 } } & { { - 1 } } \\ { { 0 } } & { { 1 } } & { { 1 } } \end{array} \right)$

As you can verify, 2 is an eigenvalue of T with multiplicity 1 and $T$ has no other eigenvalues.

If we identify the complexification of $\mathbf { R } ^ { 3 }$ with ${ \bf C } ^ { 3 }$ , then the matrix of $T _ { \mathbf { C } }$ with respect to the standard basis of ${ \bf C } ^ { 3 }$ is the matrix above. As you can verify, the eigenvalues of $T _ { \mathbf { C } }$ are $2 , 1 + i$ , and $1 - i$ , each with multiplicity 1. Thus the nonreal eigenvalues of $T _ { \mathbf { C } }$ come as a pair, with each the complex conjugate of the other and with the same multiplicity, as expected by 9.17.

We have seen an example [5.8(a)] of an operator on ${ \bf R } ^ { 2 }$ with no eigenvalues. The next result shows that no such example exists on $\mathbf { R } ^ { 3 }$ .

## 9.19 Operator on odd-dimensional vector space has eigenvalue

Every operator on an odd-dimensional real vector space has an eigenvalue.

Proof Suppose V is a real vector space with odd dimension and $T \in { \mathcal { L } } ( V )$ Because the nonreal eigenvalues of $T _ { \mathbf { C } }$ come in pairs with equal multiplicity (by 9.17), the sum of the multiplicities of all the nonreal eigenvalues of $T _ { \mathbf { C } }$ is an even number.

Because the sum of the multiplicities of all the eigenvalues of $T _ { \mathbf { C } }$ equals the (complex) dimension of $V _ { \mathbf { C } }$ (by Theorem 8.26), the conclusion of the paragraph above implies that $T _ { \mathbf { C } }$ has a real eigenvalue. Every real eigenvalue of $T _ { \mathbf { C } }$ is also an eigenvalue of $T$ (by 9.11), giving the desired result.

## Characteristic Polynomial of the Complexification

In the previous chapter we defined the characteristic polynomial of an operator on a finite-dimensional complex vector space (see 8.34). The next result is a key step toward defining the characteristic polynomial for operators on finite-dimensional real vector spaces.

## 9.20 Characteristic polynomial of $T _ { \mathbf { C } }$

Suppose $V$ is a real vector space and $T \in { \mathcal { L } } ( V )$ . Then the coefficients of the characteristic polynomial of $T _ { \mathbf { C } }$ are all real.

Proof Suppose $\lambda$ is a nonreal eigenvalue of $T _ { \mathbf { C } }$ with multiplicity $m$ . Then $\bar { \lambda }$ is also an eigenvalue of $T _ { \mathbf { C } }$ with multiplicity m (by 9.17). Thus the characteristic polynomial of $T _ { \mathbf { C } }$ includes factors of $( z - \lambda ) ^ { m }$ and $( z - \bar { \lambda } ) ^ { m }$ . Multiplying together these two factors, we have

$$
(z - \lambda) ^ {m} (z - \bar {\lambda}) ^ {m} = \left(z ^ {2} - 2 (\operatorname{Re} \lambda) z + | \lambda | ^ {2}\right) ^ {m}.
$$

The polynomial above on the right has real coefficients.

The characteristic polynomial of $T _ { \mathbf { C } }$ is the product of terms of the form above and terms of the form $( z - t ) ^ { d }$ , where t is a real eigenvalue of $T _ { \mathbf { C } }$ with multiplicity $d$ . Thus the coefficients of the characteristic polynomial of $T _ { \mathbf { C } }$ are all real. ■

Now we can define the characteristic polynomial of an operator on a finite-dimensional real vector space to be the characteristic polynomial of its complexification.

## 9.21 Definition Characteristic polynomial

Suppose V is a real vector space and $T \in { \mathcal { L } } ( V )$ . Then the characteristic polynomial of $T$ is defined to be the characteristic polynomial of $T _ { \mathbf { C } }$

9.22 Example Suppose $T \in \mathcal { L } ( \mathbf { R } ^ { 3 } )$ is defined by

$$
T (x _ {1}, x _ {2}, x _ {3}) = (2 x _ {1}, x _ {2} - x _ {3}, x _ {2} + x _ {3}).
$$

As we noted in 9.18, the eigenvalues of $T _ { \mathbf { C } }$ are $2 , 1 + i ,$ , and $1 - i$ , each with multiplicity 1. Thus the characteristic polynomial of the complexification $T _ { \mathbf { C } }$ is $( z - 2 ) { \bigl ( } z - ( 1 + i ) { \bigr ) } { \bigl ( } z - ( 1 - i ) { \bigr ) }$ , which equals $z ^ { 3 } - 4 z ^ { 2 } + 6 z - 4$ . Hence - -the characteristic polynomial of $T$ is also $z ^ { 3 } - 4 z ^ { 2 } + 6 z - 4$

In the next result, the eigenvalues of T are all real (because T is an operator on a real vector space).

9.23 Degree and zeros of characteristic polynomial

Suppose V is a real vector space and $T \in { \mathcal { L } } ( V )$ . Then

(a) the coefficients of the characteristic polynomial of T are all real;

(b) the characteristic polynomial of T has degree dim V;

(c) the eigenvalues of T are precisely the real zeros of the characteristic polynomial of T.

Proof Part (a) holds because of 9.20.

Part (b) follows from 8.36(a).

Part (c) holds because the real zeros of the characteristic polynomial of T are the real eigenvalues of T [by 8.36(a)], which are the eigenvalues of T (by 9.11). ■

In the previous chapter, we proved the Cayley–Hamilton Theorem (8.37) for complex vector spaces. Now we can also prove it for real vector spaces.

## 9.24 Cayley–Hamilton Theorem

Suppose $T \in { \mathcal { L } } ( V )$ . Let q denote the characteristic polynomial of T. Then $q ( T ) = 0 .$

Proof We have already proved this result when V is a complex vector space. Thus assume that V is a real vector space.

The complex case of the Cayley–Hamilton Theorem (8.37) implies that $q ( T _ { \mathbf { C } } ) = 0$ . Thus we also have $q ( T ) = 0 ;$ , as desired.

9.25 Example Suppose $T \in \mathcal { L } ( \mathbf { R } ^ { 3 } )$ is defined by

$$
T (x _ {1}, x _ {2}, x _ {3}) = (2 x _ {1}, x _ {2} - x _ {3}, x _ {2} + x _ {3}).
$$

As we saw in 9.22, the characteristic polynomial of T is $z ^ { 3 } - 4 z ^ { 2 } + 6 z - 4 .$ Thus the Cayley–Hamilton Theorem implies that $T ^ { 3 } - 4 T ^ { 2 } + 6 T - 4 I = 0 .$ which can also be verified by direct calculation.

We can now prove another result that we previously knew only in the complex case.

9.26 Characteristic polynomial is a multiple of minimal polynomial Suppose $T \in { \mathcal { L } } ( V )$ . Then

(a) the degree of the minimal polynomial of T is at most dim V;

(b) the characteristic polynomial of T is a polynomial multiple of the minimal polynomial of T.

Proof Part (a) follows immediately from the Cayley–Hamilton Theorem. Part (b) follows from the Cayley–Hamilton Theorem and 8.46.

## EXERCISES 9.A

1 Prove 9.3.

2 Verify that if V is a real vector space and $T \in { \mathcal { L } } ( V )$ , then $T _ { \mathbf { C } } \in \mathcal { L } ( V _ { \mathbf { C } } )$

3 Suppose V is a real vector space and $\nu _ { 1 } , \ldots , \nu _ { m } \ \in \ V .$ Prove that $\nu _ { 1 } , \ldots , \nu _ { m }$ is linearly independent in V if and only if $\nu _ { 1 } , \ldots , \nu _ { m }$ is linearly independent in V.

4 Suppose V is a real vector space and $\nu _ { 1 } , \ldots , \nu _ { m } \ \in \ V .$ Prove that $\nu _ { 1 } , \ldots , \nu _ { m }$ spans $V _ { \mathbf { C } }$ if and only if $\nu _ { 1 } , \ldots , \nu _ { m }$ spans V.

5 Suppose that V is a real vector space and S; $T \in { \mathcal { L } } ( V )$ . Show that $( S + T ) \mathbf { c } = S \mathbf { c } + T \mathbf { c }$ and that $( \lambda T ) _ { \mathbf { C } } = \lambda T _ { \mathbf { C } }$ for every $\lambda \in \mathbf { R }$

6 Suppose V is a real vector space and $T \in { \mathcal { L } } ( V )$ . Prove that $T _ { \mathbf { C } }$ is invertible if and only if T is invertible.

7 Suppose V is a real vector space and $N \in { \mathcal { L } } ( V )$ . Prove that $N _ { \mathbf { C } }$ is nilpotent if and only if N is nilpotent.

8 Suppose $T \in \mathcal { L } ( \mathbf { R } ^ { 3 } )$ and 5; 7 are eigenvalues of T. Prove that $T _ { \mathbf { C } }$ has no nonreal eigenvalues.

9 Prove there does not exist an operator $T \in \mathcal { L } ( \mathbf { R } ^ { 7 } )$ such that $T ^ { 2 } + T + I$ is nilpotent.

10 Give an example of an operator $T \in { \mathcal { L } } ( \mathbf { C } ^ { 7 } )$ such that $T ^ { 2 } + T + I$ is nilpotent.

11 Suppose V is a real vector space and $T \in { \mathcal { L } } ( V )$ . Suppose there exist $b , c \in \mathbf { R }$ such that $T ^ { 2 } + b T + c I = 0$ . Prove that T has an eigenvalue if and only if $b ^ { 2 } \geq 4 c$

12 Suppose V is a real vector space and $T \in { \mathcal { L } } ( V )$ . Suppose there exist $b , c \in \mathbf { R }$ such that $b ^ { 2 } < 4 c$ and $T ^ { 2 } + b T + c I$ is nilpotent. Prove that T has no eigenvalues.

13 Suppose V is a real vector space, $T \in { \mathcal { L } } ( V )$ , and $b , c \in \mathbf { R }$ are such that $b ^ { 2 } < 4 c$ . Prove that null $( T ^ { 2 } + b T + c I ) ^ { j }$ has even dimension for every positive integer j .

14 Suppose V is a real vector space with dim $V = 8$ . Suppose $T \in { \mathcal { L } } ( V )$ is such that $T ^ { 2 } + T + I$ is nilpotent. Prove that $( T ^ { 2 } + T + I ) ^ { 4 } = 0 .$

15 Suppose V is a real vector space and $T \in { \mathcal { L } } ( V )$ has no eigenvalues. Prove that every subspace of V invariant under T has even dimension.

16 Suppose V is a real vector space. Prove that there exists $T \in { \mathcal { L } } ( V )$ such that $T ^ { 2 } = - I$ if and only if V has even dimension.

17 Suppose V is a real vector space and $T \in { \mathcal { L } } ( V )$ satisfies $T ^ { 2 } = - I .$ Define complex scalar multiplication on V as follows: if $a , b \in \mathbf { R }$ , then

$$
(a + b i) v = a v + b T v.
$$

(a) Show that the complex scalar multiplication on V defined above and the addition on V makes V into a complex vector space.

(b) Show that the dimension of V as a complex vector space is half the dimension of V as a real vector space.

Suppose V is a real vector space and $T \in { \mathcal { L } } ( V )$ . Prove that the following are equivalent:

(a) All the eigenvalues of $T _ { \mathbf { C } }$ are real.

(b) There exists a basis of V with respect to which T has an uppertriangular matrix.

(c) There exists a basis of V consisting of generalized eigenvectors of T.

Suppose V is a real vector space with dim $V = n$ and $T \in { \mathcal { L } } ( V )$ is such that null $T ^ { n - 2 } \neq$ null $T ^ { n - 1 }$ . Prove that T has at most two distinct eigenvalues and that $T _ { \mathbf { C } }$ has no nonreal eigenvalues.

## 9.B Operators on Real Inner Product Spaces

We now switch our focus to the context of inner product spaces. We will give a complete description of normal operators on real inner product spaces; a key step in the proof of this result (9.34) requires the result from the previous section that an operator on a finite-dimensional real vector space has an invariant subspace of dimension 1 or 2 (9.8).

After describing the normal operators on real inner product spaces, we will use that result to give a complete description of isometries on such spaces.

## Normal Operators on Real Inner Product Spaces

The Complex Spectral Theorem (7.24) gives a complete description of normal operators on complex inner product spaces. In this subsection we will give a complete description of normal operators on real inner product spaces.

We begin with a description of the operators on 2-dimensional real inner product spaces that are normal but not self-adjoint.

## 9.27 Normal but not self-adjoint operators

Suppose V is a 2-dimensional real inner product space and $T \in { \mathcal { L } } ( V )$ Then the following are equivalent:

(a) T is normal but not self-adjoint.

(b) The matrix of T with respect to every orthonormal basis of V has the form

$$
\left( \begin{array}{c c} a & - b \\ b & a \end{array} \right),
$$

with $b \neq 0 .$

(c) The matrix of T with respect to some orthonormal basis of V has the form

$$
\left( \begin{array}{c c} a & - b \\ b & a \end{array} \right),
$$

with b > 0.

Proof First suppose (a) holds, so that T is normal but not self-adjoint. Let $e _ { 1 } , e _ { 2 }$ be an orthonormal basis of V. Suppose

9.28

$$
\mathcal {M} \big (T, (e _ {1}, e _ {2}) \big) = \left( \begin{array}{c c} a & c \\ b & d \end{array} \right).
$$

Then $\| T e _ { 1 } \| ^ { 2 } = a ^ { 2 } + b ^ { 2 }$ and $\| T ^ { * } e _ { 1 } \| ^ { 2 } = a ^ { 2 } + c ^ { 2 }$ . Because $T$ is normal, $\| T e _ { 1 } \| = \| T ^ { * } e _ { 1 } \|$ (see 7.20); thus these equations imply that $b ^ { 2 } = c ^ { 2 }$ . Thus $c = b \ \mathrm { o r } \ c = - b$ . But $c \neq b$ , because otherwise $T$ would be self-adjoint, as can be seen from the matrix in 9.28. Hence $c = - b$ , so

## 9.29

$$
\mathcal {M} \big (T, (e _ {1}, e _ {2}) \big) = \left( \begin{array}{c c} a & - b \\ b & d \end{array} \right).
$$

The matrix of $T ^ { * }$ is the transpose of the matrix above. Use matrix multiplication to compute the matrices of $T T ^ { * }$ and $T ^ { * } T$ (do it now). Because $T$ is normal, these two matrices are equal. Equating the entries in the upper-right corner of the two matrices you computed, you will discover that $b d = a b$ Now $b \neq 0 ,$ , because otherwise $T$ would be self-adjoint, as can be seen from the matrix in 9.29. Thus $d = a$ , completing the proof that (a) implies (b).

Now suppose (b) holds. We want to prove that (c) holds. Choose an orthonormal basis $e _ { 1 } , e _ { 2 }$ of V. We know that the matrix of T with respect to this basis has the form given by (b), with $b \neq 0$ . If $b > 0 ;$ , then (c) holds and we have proved that (b) implies (c). If $b < 0 .$ , then, as you should verify, the matrix of T with respect to the orthonormal basis $e _ { 1 } , - e _ { 2 }$ equals $\textstyle { \left( \begin{array} { l } { a } \\ { - b } \end{array} \right) }$ where $- b > 0 ;$ thus in this case we also see that (b) implies (c).

Now suppose (c) holds, so that the matrix of T with respect to some orthonormal basis has the form given in (c) with $b > 0$ . Clearly the matrix of $T$ is not equal to its transpose (because $b \neq 0 )$ . Hence T is not self-adjoint. Now use matrix multiplication to verify that the matrices of $T T ^ { * }$ and $T ^ { * } T$ are equal. We conclude that $T T ^ { * } = T ^ { * } T$ . Hence $T$ is normal. Thus (c) implies (a), completing the proof. ■

The next result tells us that a normal operator restricted to an invariant subspace is normal. This will allow us to use induction on dim $V$ when we prove our description of normal operators (9.34).

## 9.30 Normal operators and invariant subspaces

Suppose V is an inner product space, $T \in { \mathcal { L } } ( V )$ is normal, and $U$ is a subspace of V that is invariant under T. Then

(a) $U ^ { \perp }$ is invariant under $T$

(b) U is invariant under $T ^ { * }$ ;

(c) $( T | \boldsymbol { v } ) ^ { * } = ( T ^ { * } ) | \boldsymbol { U }$ ;

(d) $T | _ { U } \in { \mathcal { L } } ( U )$ and $T | _ { U ^ { \perp } } \in \mathcal { L } ( U ^ { \perp } )$ are normal operators.

Proof First we will prove (a). Let $e _ { 1 } , \ldots , e _ { m }$ be an orthonormal basis of $U .$ Extend to an orthonormal basis $e _ { 1 } , \ldots , e _ { m } , f _ { 1 } , \ldots , f _ { n }$ of $V$ (this is possible by 6.35). Because $U$ is invariant under $T ,$ each $T e _ { j }$ is a linear combination of $e _ { 1 } , \ldots , e _ { m }$ . Thus the matrix of $T$ with respect to the basis $e _ { 1 } , \ldots , e _ { m } , f _ { 1 } , \ldots , f _ { n }$ is of the form

$$
\begin{array}{l} e _ {1} \quad \ldots \quad e _ {m} \quad f _ {1} \quad \ldots \quad f _ {n} \end{array}
$$

$$
\mathcal {M} (T) = \begin{array}{c} e _ {1} \\ \vdots \\ e _ {m} \\ f _ {1} \\ \vdots \\ f _ {n} \end{array} \left( \begin{array}{c c c c c} & & & & \\ & A & & B \\ & & & \\ & 0 & & C \end{array} \right);
$$

here A denotes an $m { \mathrm { - } } \mathbf { b } \mathbf { y } { \mathrm { - } } m$ matrix, 0 denotes the $n { \mathrm { - } } \mathbf { b y } { \mathrm { - } } m$ matrix of all $0 ^ { \circ } \mathrm { s }$ $B$ denotes an $m { \mathrm { - b y } } { \mathrm { - } } n$ matrix, C denotes an $n { \mathrm { - } } \mathbf { b } \mathbf { y } { \mathrm { - } } n$ matrix, and for convenience the basis has been listed along the top and left sides of the matrix.

For each $j \in \{ 1 , \dots , m \} , \| T e _ { j } \| ^ { 2 }$ equals the sum of the squares of the absolute values of the entries in the $j ^ { \mathrm { t h } }$ column of A (see 6.25). Hence

9.31

$$
\sum_ {j = 1} ^ {m} \| T e _ {j} \| ^ {2} =
$$

$$
A
$$

For each $j ~ \in ~ \{ 1 , \dots , m \} , ~ \| T ^ { * } e _ { j } \| ^ { 2 }$ equals the sum of the squares of the absolute values of the entries in the $j ^ { \mathrm { t h } }$ rows of A and B. Hence

$\sum _ { j = 1 } ^ { m } \| T ^ { * } e _ { j } \| ^ { 2 } =$ the sum of the squares of the absolute 9.32 values of the entries of A and $B$ .

Because $T$ is normal, $\| T e _ { j } \| = \| T ^ { * } e _ { j } \|$ for each $j$ (see 7.20); thus

$$
\sum_ {j = 1} ^ {m} \| T e _ {j} \| ^ {2} = \sum_ {j = 1} ^ {m} \| T ^ {*} e _ {j} \| ^ {2}.
$$

This equation, along with 9.31 and 9.32, implies that the sum of the squares of the absolute values of the entries of B equals 0. In other words, $B$ is the matrix of all $0 \mathrm { { ^ , } s }$ . Thus

$$
\mathcal {M} (T) = \begin{array}{c} e _ {1} \\ \vdots \\ e _ {m} \\ f _ {1} \\ \vdots \\ f _ {n} \end{array} \left( \begin{array}{c c c c c c} & e _ {1} & \ldots & e _ {m} & f _ {1} & \ldots & f _ {n} \\ & A & & & 0 \\ & & & & \\ & 0 & & C \end{array} \right).\tag{9.33}
$$

This representation shows that $T f _ { k }$ is in the span of $f _ { 1 } , \ldots , f _ { n }$ for each $k$ . Because $f _ { 1 } , \ldots , f _ { n }$ is a basis of $U ^ { \perp }$ , this implies that $T \nu \in U ^ { \perp }$ whenever $\nu \in U ^ { \perp }$ . In other words, $U ^ { \perp }$ is invariant under $T ,$ completing the proof of (a).

To prove (b), note that $\mathcal { M } ( T ^ { * } )$ , which is the conjugate transpose of ${ \mathcal { M } } ( T )$ has a block of $0 ^ { \circ } \mathrm { s }$ in the lower left corner (because ${ \mathcal { M } } ( T )$ , as given above, has a block of $0 \mathrm { { ^ , } s }$ in the upper right corner). In other words, each $T ^ { * } e _ { j }$ can be written as a linear combination of $e _ { 1 } , \ldots , e _ { m }$ . Thus $U$ is invariant under $T ^ { * }$ completing the proof of (b).

To prove (c), let $S = T | _ { U } \in { \mathcal { L } } ( U )$ . Fix $\nu \in U .$ . Then

$$
\begin{array}{c} \langle S u, v \rangle = \langle T u, v \rangle \\ = \langle u, T ^ {*} v \rangle \end{array}
$$

for all $u \in U .$ Because $T ^ { * } \nu \in U$ [by (b)], the equation above shows that $S ^ { * } \nu = T ^ { * } \nu$ . In other words, $( T | \boldsymbol { v } ) ^ { * } = ( T ^ { * } ) | \boldsymbol { v } ,$ , completing the proof of (c).

To prove (d), note that $T$ commutes with $T ^ { * }$ (because $T$ is normal) and that $( T | \boldsymbol { v } ) ^ { * } = ( T ^ { * } ) | \boldsymbol { U }$ [by (c)]. Thus $T | _ { U }$ commutes with its adjoint and hence is normal. Interchanging the roles of $U$ and $U ^ { \perp }$ , which is justified by (a), shows that $T | _ { U ^ { \perp } }$ is also normal, completing the proof of (d). ■

Note that if an operator T has a block diagonal matrix with respect to some basis, then the entry in each 1-by-1 block on the diagonal ofthis matrix is an eigenvalue of T.

Our next result shows that normal operators on real inner product spaces come close to having diagonal matrices. Specifically, we get block diagonal matrices, with each block having size at most 2-by-2.

We cannot expect to do better than the next result, because on a real inner product space there exist normal operators that do not have a diagonal matrix with respect to any basis. For example, the operator $T \in \mathcal { L } ( \mathbf { R } ^ { 2 } )$ defined by $T ( x , y ) = ( - y , x )$ is normal (as you should verify) but has no eigenvalues; thus this particular $T$ does not have even an upper-triangular matrix with respect to any basis of ${ \bf R } ^ { 2 }$

## 9.34 Characterization of normal operators when $\mathbf { F } = \mathbf { R }$

Suppose V is a real inner product space and $T \in { \mathcal { L } } ( V )$ . Then the following are equivalent:

(a) T is normal.

(b) There is an orthonormal basis of V with respect to which $T$ has a block diagonal matrix such that each block is a 1-by-1 matrix or a 2-by-2 matrix of the form

$$
\left( \begin{array}{c c} a & - b \\ b & a \end{array} \right),
$$

$$
\mathrm{with} b > 0.
$$

Proof First suppose (b) holds. With respect to the basis given by (b), the matrix of T commutes with the matrix of $T ^ { * }$ (which is the transpose of the matrix of T), as you should verify (use Exercise 9 in Section 8.B for the product of two block diagonal matrices). Thus $T$ commutes with $T ^ { * }$ , which means that $T$ is normal, completing the proof that (b) implies (a).

Now suppose (a) holds, so $T$ is normal. We will prove that (b) holds by induction on dim V. To get started, note that our desired result holds if dim V 1 (trivially) or if dim $V = 2 \ [ \mathrm { i f } \ T$ is self-adjoint, use the Real Spectral Theorem (7.29); if T is not self-adjoint, use 9.27].

Now assume that dim $V > 2$ and that the desired result holds on vector spaces of smaller dimension. Let U be a subspace of $V$ of dimension 1 that is invariant under T if such a subspace exists (in other words, if $T$ has an eigenvector, let U be the span of this eigenvector). If no such subspace exists, let U be a subspace of V of dimension 2 that is invariant under $T$ (an invariant subspace of dimension 1 or 2 always exists by 9.8).

If dim $U \ = \ 1$ , choose a vector in U with norm 1; this vector will be an orthonormal basis of $U ,$ and of course the matrix of $T | _ { U } \in { \mathcal { L } } ( U )$ is a 1-by-1 matrix. If dim $U = 2$ , then $T | _ { U } \in { \mathcal { L } } ( U )$ is normal (by 9.30) but not self-adjoint (otherwise $T | _ { U }$ , and hence T, would have an eigenvector by 7.27). Thus we can choose an orthonormal basis of U with respect to which the matrix of $T | _ { U } \in { \mathcal { L } } ( U )$ has the required form (see 9.27).

Now $U ^ { \perp }$ is invariant under $T$ and $T | _ { U ^ { \perp } }$ is a normal operator on $U ^ { \perp }$ (by 9.30). Thus by our induction hypothesis, there is an orthonormal basis of $U ^ { \perp }$ with respect to which the matrix of $T | _ { U }$ ? has the desired form. Adjoining this basis to the basis of $U$ gives an orthonormal basis of V with respect to which the matrix of $T$ has the desired form. Thus (b) holds. ■

## Isometries on Real Inner Product Spaces

As we will see, the next example is a key building block for isometries on real inner product spaces. Also, note that the next example shows that an isometry on ${ \bf R } ^ { 2 }$ may have no eigenvalues.

9.35 Example Let $\boldsymbol \theta \in \mathbf { R }$ . Then the operator on ${ \bf R } ^ { 2 }$ of counterclockwise rotation (centered at the origin) by an angle of $\theta$ is an isometry, as is geometrically obvious. The matrix of this operator with respect to the standard basis is

$$
\left( \begin{array}{c c} \cos \theta & - \sin \theta \\ \sin \theta & \cos \theta \end{array} \right).
$$

If  is not an integer multiple of $\pi$ , then no nonzero vector of ${ \bf R } ^ { 2 }$ gets mapped to a scalar multiple of itself, and hence the operator has no eigenvalues.

The next result shows that every isometry on a real inner product space is composed of pieces that are rotations on 2-dimensional subspaces, pieces that equal the identity operator, and pieces that equal multiplication by 1.

## 9.36 Description of isometries when F <sub>D</sub> R

Suppose V is a real inner product space and $S \in { \mathcal { L } } ( V )$ . Then the following are equivalent:

(a) S is an isometry.

(b) There is an orthonormal basis of V with respect to which S has a block diagonal matrix such that each block on the diagonal is a 1-by-1 matrix containing 1 or 1 or is a 2-by-2 matrix of the form

$$
\left( \begin{array}{c c} \cos \theta & - \sin \theta \\ \sin \theta & \cos \theta \end{array} \right),
$$

with  2 .0; /.

Proof First suppose (a) holds, so S is an isometry. Because S is normal, there is an orthonormal basis of V with respect to which S has a block diagonal matrix such that each block is a 1-by-1 matrix or a 2-by-2 matrix of the form

## 9.37

$$
\left( \begin{array}{c c} a & - b \\ b & a \end{array} \right),
$$

with $b > 0$ (by 9.34).

If - is an entry in a 1-by-1 matrix along the diagonal of the matrix of S (with respect to the basis mentioned above), then there is a basis vector $e _ { j }$ such that $S e _ { j } = \lambda e _ { j }$ . Because $S$ is an isometry, this implies that $| \lambda | = 1$ Thus $\lambda = 1 \mathrm { o r } \lambda = - 1$ , because these are the only real numbers with absolute value 1.

Now consider a 2-by-2 matrix of the form 9.37 along the diagonal of the matrix of $S$ . There are basis vectors $e _ { j } , e _ { j + 1 }$ such that

$$
S e _ {j} = a e _ {j} + b e _ {j + 1}.
$$

Thus

$$
1 = \| e _ {j} \| ^ {2} = \| S e _ {j} \| ^ {2} = a ^ {2} + b ^ {2}.
$$

The equation above, along with the condition $b > 0$ , implies that there exists a number $\theta \in ( 0 , \pi )$ such that $a = \cos \theta$ and $b = \sin \theta$ . Thus the matrix 9.37 has the required form, completing the proof in this direction.

Conversely, now suppose (b) holds, so there is an orthonormal basis of V with respect to which the matrix of S has the form required by the theorem. Thus there is a direct sum decomposition

$$
V = U _ {1} \oplus \dots \oplus U _ {m},
$$

where each $U _ { j }$ is a subspace of V of dimension 1 or 2. Furthermore, any two vectors belonging to distinct $U ^ { \star } \mathrm { s }$ are orthogonal, and each $S | _ { U _ { j } }$ is an isometry mapping $U _ { j }$ into $U _ { j \cdot } { \mathrm { I f } } \nu \in V ,$ we can write

$$
v = u _ {1} + \dots + u _ {m},
$$

where each $u _ { j }$ is in $U _ { j }$ . Applying $S$ to the equation above and then taking norms gives

$$
\begin{array}{r l} & {\| S v \| ^ {2} = \| S u _ {1} + \dots + S u _ {m} \| ^ {2}} \\ & {\qquad = \| S u _ {1} \| ^ {2} + \dots + \| S u _ {m} \| ^ {2}} \\ & {\qquad = \| u _ {1} \| ^ {2} + \dots + \| u _ {m} \| ^ {2}} \\ & {\qquad = \| v \| ^ {2}.} \end{array}
$$

Thus $S$ is an isometry, and hence (a) holds.

## EXERCISES 9.B

1 Suppose $S \in \mathcal { L } ( \mathbf { R } ^ { 3 } )$ is an isometry. Prove that there exists a nonzero vector $\boldsymbol { x } \in \mathbf { R } ^ { 3 }$ such that $S ^ { 2 } x = x$

2 Prove that every isometry on an odd-dimensional real inner product space has 1 or 1 as an eigenvalue.

3 Suppose V is a real inner product space. Show that

$$
\langle u + i v, x + i y \rangle = \langle u, x \rangle + \langle v, y \rangle + (\langle v, x \rangle - \langle u, y \rangle) i
$$

for $u , \nu , x , y \in V$ defines a complex inner product on $V _ { \mathbf { C } }$

4 Suppose V is a real inner product space and $T \in { \mathcal { L } } ( V )$ is self-adjoint. Show that $T _ { \mathbf { C } }$ is a self-adjoint operator on the inner product space $V _ { \mathbf { C } }$ defined by the previous exercise.

5 Use the previous exercise to give a proof of the Real Spectral Theorem (7.29) via complexification and the Complex Spectral Theorem (7.24).

6 Give an example of an operator T on an inner product space such that T has an invariant subspace whose orthogonal complement is not invariant under T.

[The exercise above shows that 9.30 canfail without the hypothesis that T is normal.]

7 Suppose $T \in { \mathcal { L } } ( V )$ and T has a block diagonal matrix

$$
\left( \begin{array}{c c c} A _ {1} & & 0 \\ & \ddots & \\ 0 & & A _ {m} \end{array} \right)
$$

with respect to some basis of V. For $j = 1 , \dots , m$ , let $T _ { j }$ be the operator on V whose matrix with respect to the same basis is a block diagonal matrix with blocks the same size as in the matrix above, with $A _ { j }$ in the $j ^ { \mathrm { t h } }$ block, and with all the other blocks on the diagonal equal to identity matrices (of the appropriate size). Prove that $T = T _ { 1 } \cdots T _ { m }$

Suppose D is the differentiation operator on the vector space $V$ in Exercise 21 in Section 7.A. Find an orthonormal basis of V such that the matrix of the normal operator D has the form promised by 9.34.

![](/images/d93c90e34c7198d6cd067d402ad8c42dd510a7ba7c040101b4cee395d548b589.jpg)

CHAPTER

10

British mathematician and pioneer computer scientist Ada Lovelace (1815–1852), as painted by Alfred Chalon in this 1840 portrait.
