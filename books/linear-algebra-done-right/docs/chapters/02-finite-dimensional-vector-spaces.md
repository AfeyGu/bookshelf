# Finite-Dimensional Vector Spaces

Let’s review our standing assumptions:

## 2.1 Notation F, V

F denotes R or C.

\- V denotes a vector space over F.

In the last chapter we learned about vector spaces. Linear algebra focuses not on arbitrary vector spaces, but on finite-dimensional vector spaces, which we introduce in this chapter.

## LEARNING OBJECTIVES FOR THIS CHAPTER

span

linear independence

bases

dimension

## 2.A Span and Linear Independence

We have been writing lists of numbers surrounded by parentheses, and we will continue to do so for elements of $\mathbf { F } ^ { n }$ ; for example, $( 2 , - 7 , 8 ) \in \mathbf { F } ^ { 3 }$ . However, now we need to consider lists of vectors (which may be elements of $\mathbf { F } ^ { n }$ or of other vector spaces). To avoid confusion, we will usually write lists of vectors without surrounding parentheses. For example, .4; 1; 6/; .9; 5; 7/ is a list of length 2 of vectors in $\mathbf { R } ^ { 3 }$

## 2.2 Notation list of vectors

We will usually write lists of vectors without surrounding parentheses.

## Linear Combinations and Span

Adding up scalar multiples of vectors in a list gives what is called a linear combination of the list. Here is the formal definition:

## 2.3 Definition linear combination

A linear combination of a list $\nu _ { 1 } , \ldots , \nu _ { m }$ of vectors in V is a vector of the form

$$
a _ {1} v _ {1} + \dots + a _ {m} v _ {m},
$$

where $a _ { 1 } , \dotsc , a _ { m } \in \mathbf { F }$ .

## 2.4 Example In $\mathbf { F } ^ { 3 }$ ,

.17; 4; 2/ is a linear combination of .2; 1; 3/; .1; 2; 4/ because

$$
(1 7, - 4, 2) = 6 (2, 1, - 3) + 5 (1, - 2, 4).
$$

\- .17; 4; 5/ is not a linear combination of .2; 1; 3/; .1; 2; 4/ because there do not exist numbers $a _ { 1 } , a _ { 2 } \in \mathbf { F }$ such that

$$
(1 7, - 4, 5) = a _ {1} (2, 1, - 3) + a _ {2} (1, - 2, 4).
$$

In other words, the system of equations

$$
1 7 = 2 a _ {1} + a _ {2}
$$

$$
- 4 = a _ {1} - 2 a _ {2}
$$

$$
5 = - 3 a _ {1} + 4 a _ {2}
$$

has no solutions (as you should verify).

## 2.5 Definition span

The set of all linear combinations of a list of vectors $\nu _ { 1 } , \ldots , \nu _ { m }$ in V is called the span of $\nu _ { 1 } , \ldots , \nu _ { m }$ , denoted span $\left( \nu _ { 1 } , \ldots , \nu _ { m } \right)$ . In other words,

$$
\operatorname{span} \left(v _ {1}, \dots , v _ {m}\right) = \left\{a _ {1} v _ {1} + \dots + a _ {m} v _ {m}: a _ {1}, \dots , a _ {m} \in \mathbf {F} \right\}.
$$

The span of the empty list . / is defined to be f0g.

2.6 Example The previous example shows that in $\mathbf { F } ^ { 3 }$ ,

$( 1 7 , - 4 , 2 ) \in \mathrm { s p a n } \big ( ( 2 , 1 , - 3 ) , ( 1 , - 2 , 4 ) \big )$

$( 1 7 , - 4 , 5 ) \not \in \mathrm { s p a n } \big ( ( 2 , 1 , - 3 ) , ( 1 , - 2 , 4 ) \big )$

Some mathematicians use the term linear span, which means the same as span.

## 2.7 Span is the smallest containing subspace

The span of a list of vectors in V is the smallest subspace of V containing all the vectors in the list.

Proof Suppose $\nu _ { 1 } , \ldots , \nu _ { m }$ is a list of vectors in V.

First we show that span $\left( \nu _ { 1 } , \ldots , \nu _ { m } \right)$ is a subspace of V. The additive identity is in span $\left( \nu _ { 1 } , \ldots , \nu _ { m } \right)$ , because

$$
0 = 0 v _ {1} + \dots + 0 v _ {m}.
$$

Also, span $\left( \nu _ { 1 } , \ldots , \nu _ { m } \right)$ is closed under addition, because

$$
(a _ {1} v _ {1} + \dots + a _ {m} v _ {m}) + (c _ {1} v _ {1} + \dots + c _ {m} v _ {m}) = (a _ {1} + c _ {1}) v _ {1} + \dots + (a _ {m} + c _ {m}) v _ {m}.
$$

Furthermore, span $( \nu _ { 1 } , \dots , \nu _ { m } )$ is closed under scalar multiplication, because

$$
\lambda (a _ {1} v _ {1} + \dots + a _ {m} v _ {m}) = \lambda a _ {1} v _ {1} + \dots + \lambda a _ {m} v _ {m}.
$$

Thus span $\left( \nu _ { 1 } , \ldots , \nu _ { m } \right)$ is a subspace of $V \ ( \mathrm { b y } \ 1 . 3 4 )$

Each $\nu _ { j }$ is a linear combination of $\nu _ { 1 } , \ldots , \nu _ { m }$ (to show this, set $a _ { j } = 1$ and let the other $\boldsymbol { a } ^ { \prime } \boldsymbol { \mathrm { s } }$ in 2.3 equal 0). Thus $\operatorname { s p a n } ( \nu _ { 1 } , \dots , \nu _ { m } )$ contains each $\nu _ { j }$ Conversely, because subspaces are closed under scalar multiplication and addition, every subspace of V containing each $\nu _ { j }$ contains span $\left( \nu _ { 1 } , \ldots , \nu _ { m } \right)$ Thus span $\left( \nu _ { 1 } , \ldots , \nu _ { m } \right)$ is the smallest subspace of V containing all the vectors $\nu _ { 1 } , \ldots , \nu _ { m }$

## 2.8 Definition spans

If $\operatorname { s p a n } ( \nu _ { 1 } , \dots , \nu _ { m } )$ equals V, we say that $\nu _ { 1 } , \ldots , \nu _ { m }$ spans V.

2.9 Example Suppose n is a positive integer. Show that

$$
(1, 0, \dots , 0), (0, 1, 0, \dots , 0), \dots , (0, \dots , 0, 1)
$$

spans $\mathbf { F } ^ { n }$ . Here the $j ^ { \mathrm { t h } }$ vector in the list above is the n-tuple with 1 in the $j ^ { \mathrm { t h } }$ slot and 0 in all other slots.

Solution Suppose $( x _ { 1 } , \ldots , x _ { n } ) \in \mathbf { F } ^ { n }$ . Then

$$
(x _ {1}, \dots , x _ {n}) = x _ {1} (1, 0, \dots , 0) + x _ {2} (0, 1, 0, \dots , 0) + \dots + x _ {n} (0, \dots , 0, 1).
$$

Thus $( x _ { 1 } , \ldots , x _ { n } ) \in \operatorname { s p a n } \bigl ( ( 1 , 0 , \ldots , 0 ) , ( 0 , 1 , 0 , \ldots , 0 ) , \ldots , ( 0 , \ldots , 0 , 1 ) \bigr )$ , as desired.

Now we can make one of the key definitions in linear algebra.

## 2.10 Definition finite-dimensional vector space

A vector space is called finite-dimensional if some list of vectors in it spans the space.

Recall that by definition every list hasfinite length.

Example 2.9 above shows that $\mathbf { F } ^ { n }$ is a finite-dimensional vector space for every positive integer n.

The definition of a polynomial is no doubt already familiar to you.

## 2.11 Definition polynomial, ${ \mathcal { P } } ( \mathbf { F } )$

A function $p \colon \mathbf { F }  \mathbf { F }$ is called a polynomial with coefficients in F if there exist $a _ { 0 } , \ldots , a _ { m } \in \mathbf { F }$ such that

$$
p (z) = a _ {0} + a _ {1} z + a _ {2} z ^ {2} + \dots + a _ {m} z ^ {m}
$$

for all $z \in \mathbf { F }$

\- ${ \mathcal { P } } ( \mathbf { F } )$ is the set of all polynomials with coefficients in F.

With the usual operations of addition and scalar multiplication, ${ \mathcal { P } } ( \mathbf { F } )$ is a vector space over F, as you should verify. In other words, ${ \mathcal { P } } ( \mathbf { F } )$ is a subspace of $\mathbf { F ^ { F } }$ , the vector space of functions from F to F.

If a polynomial (thought of as a function from F to F) is represented by two sets of coefficients, then subtracting one representation of the polynomial from the other produces a polynomial that is identically zero as a function on F and hence has all zero coefficients (if you are unfamiliar with this fact, just believe it for now; we will prove it later—see 4.7). Conclusion: the coefficients of a polynomial are uniquely determined by the polynomial. Thus the next definition uniquely defines the degree of a polynomial.

## 2.12 Definition degree of a polynomial, deg p

\- A polynomial $p \in { \mathcal { P } } ( \mathbf { F } )$ is said to have degree m if there exist scalars $a _ { 0 } , a _ { 1 } , \dotsc , a _ { m } \in \mathbf { F }$ with $a _ { m } \neq 0$ such that

$$
p (z) = a _ {0} + a _ {1} z + \dots + a _ {m} z ^ {m}
$$

for all $z \in \mathbf { F }$ . If p has degree m, we write deg $p = m$

\- The polynomial that is identically 0 is said to have degree $- \infty$

In the next definition, we use the convention that $- \infty < m$ , which means that the polynomial 0 is in ${ \mathcal { P } } _ { m } ( \mathbf { F } )$

## 2.13 Definition ${ \mathcal { P } } _ { m } ( \mathbf { F } )$

For m a nonnegative integer, ${ \mathcal { P } } _ { m } ( \mathbf { F } )$ denotes the set of all polynomials with coefficients in F and degree at most m.

To verify the next example, note that $\mathcal { P } _ { m } ( \mathbf { F } ) = \operatorname { s p a n } ( 1 , z , \ldots , z ^ { m } )$ ; here we are slightly abusing notation by letting $z ^ { k }$ denote a function.

2.14 Example ${ \mathcal { P } } _ { m } ( \mathbf { F } )$ is a finite-dimensional vector space for each nonnegative integer m.

## 2.15 Definition infinite-dimensional vector space

A vector space is called infinite-dimensional if it is not finite-dimensional.

## 2.16 Example Show that ${ \mathcal { P } } ( \mathbf { F } )$ is infinite-dimensional.

Solution Consider any list of elements of ${ \mathcal { P } } ( \mathbf { F } )$ . Let m denote the highest degree of the polynomials in this list. Then every polynomial in the span of this list has degree at most m. Thus $z ^ { m + 1 }$ is not in the span of our list. Hence no list spans ${ \mathcal { P } } ( \mathbf { F } )$ . Thus ${ \mathcal { P } } ( \mathbf { F } )$ is infinite-dimensional.

## Linear Independence

Suppose $\nu _ { 1 } , \dots , \nu _ { m } \in V$ and $\nu \in \operatorname { s p a n } ( \nu _ { 1 } , \ldots , \nu _ { m } )$ . By the definition of span, there exist $a _ { 1 } , \ldots , a _ { m } \in \mathbf { F }$ such that

$$
v = a _ {1} v _ {1} + \dots + a _ {m} v _ {m}.
$$

Consider the question of whether the choice of scalars in the equation above is unique. Suppose $c _ { 1 } , \ldots , c _ { m }$ is another set of scalars such that

$$
v = c _ {1} v _ {1} + \dots + c _ {m} v _ {m}.
$$

Subtracting the last two equations, we have

$$
0 = (a _ {1} - c _ {1}) v _ {1} + \dots + (a _ {m} - c _ {m}) v _ {m}.
$$

Thus we have written 0 as a linear combination of $\left( \nu _ { 1 } , \ldots , \nu _ { m } \right)$ . If the only way to do this is the obvious way (using 0 for all scalars), then each $a _ { j } - c _ { j }$ equals 0, which means that each $a _ { j }$ equals $c _ { j }$ (and thus the choice of scalars was indeed unique). This situation is so important that we give it a special name—linear independence—which we now define.

## 2.17 Definition linearly independent

\- A list $\nu _ { 1 } , \ldots , \nu _ { m }$ of vectors in V is called linearly independent if the only choice of $a _ { 1 } , \ldots , a _ { m } \in \mathbf { F }$ that makes $a _ { 1 } \nu _ { 1 } + \cdots + a _ { m } \nu _ { m }$ equal 0 is $a _ { 1 } = \cdots = a _ { m } = 0$

\- The empty list . / is also declared to be linearly independent.

The reasoning above shows that $\nu _ { 1 } , \ldots , \nu _ { m }$ is linearly independent if and only if each vector in span $( \nu _ { 1 } , \ldots , \nu _ { m } )$ has only one representation as a linear combination of $\nu _ { 1 } , \ldots , \nu _ { m }$

## 2.18 Example linearly independent lists

(a) A list v of one vector $\nu \in V$ is linearly independent if and only if $\nu \neq 0$

(b) A list of two vectors in V is linearly independent if and only if neither vector is a scalar multiple of the other.

(c) .1; 0; 0; 0/; .0; 1; 0; 0/; .0; 0; 1; 0/ is linearly independent in $\mathbf { F } ^ { 4 }$

(d) The list 1; $z , \ldots , z ^ { m }$ is linearly independent in ${ \mathcal { P } } ( \mathbf { F } )$ for each nonnegative integer m.

If some vectors are removed from a linearly independent list, the remaining list is also linearly independent, as you should verify.

## 2.19 Definition linearly dependent

\- A list of vectors in V is called linearly dependent if it is not linearly independent.

\- In other words, a list $\nu _ { 1 } , \ldots , \nu _ { m }$ of vectors in V is linearly dependent if there exist $a _ { 1 } , \dotsc , a _ { m } \in \mathbf { F }$ not all 0, such that $a _ { 1 } \nu _ { 1 } + \cdots + a _ { m } \nu _ { m } = 0 \nonumber$

## 2.20 Example linearly dependent lists

\- .2; 3; 1/; .1; <sub></sub>1; 2/; .7; 3; 8/ is linearly dependent in $\mathbf { F } ^ { 3 }$ because

$$
2 (2, 3, 1) + 3 (1, - 1, 2) + (- 1) (7, 3, 8) = (0, 0, 0).
$$

\- The list .2; 3; 1/; .1; 1; 2/; .7; 3; c/ is linearly dependent in $\mathbf { F } ^ { 3 }$ if and only if $c = 8$ , as you should verify.

If some vector in a list of vectors in V is a linear combination of the other vectors, then the list is linearly dependent. (Proof: After writing one vector in the list as equal to a linear combination of the other vectors, move that vector to the other side of the equation, where it will be multiplied by 1.)

Every list of vectors in V containing the 0 vector is linearly dependent. (This is a special case of the previous bullet point.)

The lemma below will often be useful. It states that given a linearly dependent list of vectors, one of the vectors is in the span of the previous ones and furthermore we can throw out that vector without changing the span of the original list.

## 2.21 Linear Dependence Lemma

Suppose $\nu _ { 1 } , \ldots , \nu _ { m }$ is a linearly dependent list in V. Then there exists $j \in \{ 1 , 2 , \dots , m \}$ such that the following hold:

(a) $\nu _ { j } \in \operatorname { s p a n } ( \nu _ { 1 } , \dots , \nu _ { j - 1 } )$ ;

(b) if the $j ^ { \mathrm { t h } }$ term is removed from $\nu _ { 1 } , \ldots , \nu _ { m }$ , the span of the remaining list equals span $\left( \nu _ { 1 } , \ldots , \nu _ { m } \right)$

Proof Because the list $\nu _ { 1 } , \ldots , \nu _ { m }$ is linearly dependent, there exist numbers $a _ { 1 } , \dotsc , a _ { m } \in \mathbf { F }$ , not all 0, such that

$$
a _ {1} v _ {1} + \dots + a _ {m} v _ {m} = 0.
$$

Let j be the largest element of $\{ 1 , \ldots , m \}$ such that $a _ { j } \neq 0$ . Then

## 2.22

$$
v _ {j} = - \frac {a _ {1}}{a _ {j}} v _ {1} - \dots - \frac {a _ {j - 1}}{a _ {j}} v _ {j - 1},
$$

proving (a).

To prove (b), suppose $u \in \mathfrak { s p a n } ( \nu _ { 1 } , \ldots , \nu _ { m } )$ . Then there exist numbers $c _ { 1 } , \ldots , c _ { m } \in \mathbf { F }$ such that

$$
u = c _ {1} v _ {1} + \dots + c _ {m} v _ {m}.
$$

In the equation above, we can replace $\nu _ { j }$ with the right side of 2.22, which shows that u is in the span of the list obtained by removing the $j ^ { \mathrm { t h } }$ term from $\nu _ { 1 } , \ldots , \nu _ { m }$ . Thus (b) holds. ■

Choosing $j = 1$ in the Linear Dependence Lemma above means that $\nu _ { 1 } = 0$ , because if $j = 1$ then condition (a) above is interpreted to mean that $\nu _ { 1 } \in \mathrm { s p a n ( \Sigma ) }$ ; recall that $\operatorname { s p a n } ( ~ ) = \{ 0 \}$ . Note also that the proof of part (b) above needs to be modified in an obvious way if $\nu _ { 1 } = 0$ and $j = 1$

In general, the proofs in the rest of the book will not call attention to special cases that must be considered involving empty lists, lists of length 1, the subspace $\{ 0 \}$ , or other trivial cases for which the result is clearly true but needs a slightly different proof. Be sure to check these special cases yourself.

Now we come to a key result. It says that no linearly independent list in V is longer than a spanning list in V.

## 2.23 Length of linearly independent list  length of spanning list

In a finite-dimensional vector space, the length of every linearly independent list of vectors is less than or equal to the length of every spanning list of vectors.

Proof Suppose $u _ { 1 } , \ldots , u _ { m }$ is linearly independent in V. Suppose also that $w _ { 1 } , \ldots , w _ { n }$ spans V. We need to prove that $m \leq n$ . We do so through the multi-step process described below; note that in each step we add one of the $u ^ { \prime } \mathrm { s }$ and remove one of the $w \mathbf { \bar { s } }$

## Step 1

Let B be the list $w _ { 1 } , \ldots , w _ { n }$ , which spans V. Thus adjoining any vector in V to this list produces a linearly dependent list (because the newly adjoined vector can be written as a linear combination of the other vectors). In particular, the list

$$
u _ {1}, w _ {1}, \ldots , w _ {n}
$$

is linearly dependent. Thus by the Linear Dependence Lemma (2.21), we can remove one of the $w \mathbf { \bar { s } }$ so that the new list B (of length n) consisting of $u _ { 1 }$ and the remaining $w \mathbf { \bar { s } }$ spans V.

## Step j

The list B (of length n) from step $j - 1$ spans V. Thus adjoining any vector to this list produces a linearly dependent list. In particular, the list of length $( n + 1 )$ obtained by adjoining $u _ { j }$ to B, placing it just after $u _ { 1 } , \dotsc , u _ { j - 1 }$ , is linearly dependent. By the Linear Dependence Lemma (2.21), one of the vectors in this list is in the span of the previous ones, and because $\boldsymbol { u } _ { 1 } , \ldots , \boldsymbol { u } _ { j }$ is linearly independent, this vector is one of the $w ^ { \prime } \mathbf { s } .$ , not one of the $u ^ { \prime } \mathrm { s }$ . We can remove that w from B so that the new list B (of length n) consisting of $\boldsymbol { u } _ { 1 } , \ldots , \boldsymbol { u } _ { j }$ and the remaining $w \mathbf { \bar { s } }$ spans V.

After step m, we have added all the $u ^ { \prime } \mathrm { s }$ and the process stops. At each step as we add a u to $B$ , the Linear Dependence Lemma implies that there is some w to remove. Thus there are at least as many $w \mathbf { \bar { s } }$ as $u ^ { \prime } \mathrm { s }$ ■

The next two examples show how the result above can be used to show, without any computations, that certain lists are not linearly independent and that certain lists do not span a given vector space.

2.24 Example Show that the list .1; 2; 3/; .4; 5; 8/; .9; 6; 7/; . 3; 2; 8/ is not linearly independent in $\mathbf { R } ^ { 3 }$

Solution The list .1; 0; 0/; .0; 1; 0/; .0; 0; 1/ spans $\mathbf { R } ^ { 3 }$ . Thus no list of length larger than 3 is linearly independent in ${ \mathbf { R } } ^ { 3 }$

2.25 Example Show that the list .1; 2; 3; 5/; .4; 5; 8; 3/; .9; 6; 7; 1/ does not span ${ \mathbf { R } } ^ { 4 }$

Solution The list $( 1 , 0 , 0 , 0 ) , ( 0 , 1 , 0 , 0 ) , ( 0 , 0 , 1 , 0 ) , ( 0 , 0 , 0 , 1 )$ is linearly independent in ${ \mathbf { R } } ^ { 4 }$ . Thus no list of length less than 4 spans ${ \mathbf { R } } ^ { 4 }$

Our intuition suggests that every subspace of a finite-dimensional vector space should also be finite-dimensional. We now prove that this intuition is correct.

## 2.26 Finite-dimensional subspaces

Every subspace of a finite-dimensional vector space is finite-dimensional.

Proof Suppose V is finite-dimensional and U is a subspace of V. We need to prove that U is finite-dimensional. We do this through the following multi-step construction.

## Step 1

If $U = \{ 0 \}$ , then U is finite-dimensional and we are done. If $U \neq \{ 0 \}$ then choose a nonzero vector $\nu _ { 1 } \in U .$

## Step j

If $U = \operatorname { s p a n } ( \nu _ { 1 } , \dots , \nu _ { j - 1 } )$ , then U is finite-dimensional and we are done. If $U \neq \operatorname { s p a n } ( \nu _ { 1 } , \dots , \nu _ { j - 1 } )$ , then choose a vector $\nu _ { j } \in U$ such that

$$
v _ {j} \notin \operatorname{span} (v _ {1}, \dots , v _ {j - 1}).
$$

After each step, as long as the process continues, we have constructed a list of vectors such that no vector in this list is in the span of the previous vectors. Thus after each step we have constructed a linearly independent list, by the Linear Dependence Lemma (2.21). This linearly independent list cannot be longer than any spanning list of V (by 2.23). Thus the process eventually terminates, which means that U is finite-dimensional. ■

1 Suppose v1; v2; v3; v4 spans V. Prove that the list

$$
v _ {1} - v _ {2}, v _ {2} - v _ {3}, v _ {3} - v _ {4}, v _ {4}
$$

also spans V.

2 Verify the assertions in Example 2.18.

3 Find a number t such that

$$
(3, 1, 4), (2, - 3, 5), (5, 9, t)
$$

is not linearly independent in $\mathbf { R } ^ { 3 }$

4 Verify the assertion in the second bullet point in Example 2.20.

5 (a) Show that if we think of C as a vector space over R, then the list $( 1 + i , 1 - i )$ is linearly independent.

(b) Show that if we think of C as a vector space over C, then the list $( 1 + i , 1 - i )$ is linearly dependent.

Suppose $\nu _ { 1 } , \nu _ { 2 } , \nu _ { 3 } , \nu _ { 4 }$ is linearly independent in V. Prove that the list

$$
\nu_ {1} - \nu_ {2}, \nu_ {2} - \nu_ {3}, \nu_ {3} - \nu_ {4}, \nu_ {4}
$$

is also linearly independent.

Prove or give a counterexample: If $\nu _ { 1 } , \nu _ { 2 } , \ldots , \nu _ { m }$ is a linearly independent list of vectors in V, then

$$
5 v _ {1} - 4 v _ {2}, v _ {2}, v _ {3}, \dots , v _ {m}
$$

is linearly independent.

Prove or give a counterexample: If $\nu _ { 1 } , \nu _ { 2 } , \ldots , \nu _ { m }$ is a linearly independent list of vectors in V and $\lambda \in \mathbf { F }$ with $\lambda \neq 0$ , then $\lambda \nu _ { 1 } , \lambda \nu _ { 2 } , \ldots , \lambda \nu _ { m }$ is linearly independent.

Prove or give a counterexample: If $\nu _ { 1 } , \ldots , \nu _ { m }$ and $w _ { 1 } , \ldots , w _ { m }$ are linearly independent lists of vectors in V, then $\nu _ { 1 } + w _ { 1 } , \ldots , \nu _ { m } + w _ { m }$ is linearly independent.

Suppose $\nu _ { 1 } , \ldots , \nu _ { m }$ is linearly independent in V and $w \in V .$ . Prove that if $\nu _ { 1 } + w , \ldots , \nu _ { m } + w$ is linearly dependent, then $w \in \operatorname { s p a n } ( \nu _ { 1 } , \ldots , \nu _ { m } )$

Suppose $\nu _ { 1 } , \ldots , \nu _ { m }$ is linearly independent in V and $w \in V .$ Show that $\nu _ { 1 } , \ldots , \nu _ { m }$ ; w is linearly independent if and only if

$$
w \notin \operatorname{span} (v _ {1}, \dots , v _ {m}).
$$

12 Explain why there does not exist a list of six polynomials that is linearly independent in $\mathcal { P } _ { 4 } ( \mathbf { F } )$

13 Explain why no list of four polynomials spans $\mathcal { P } _ { 4 } ( \mathbf { F } )$

14 Prove that V is infinite-dimensional if and only if there is a sequence $\nu _ { 1 } , \nu _ { 2 } , \ldots$ : of vectors in V such that $\nu _ { 1 } , \ldots , \nu _ { m }$ is linearly independent for every positive integer m.

15 Prove that $\mathbf { F } ^ { \infty }$ is infinite-dimensional.

16 Prove that the real vector space of all continuous real-valued functions on the interval Œ0; 1 is infinite-dimensional.

17 Suppose $p _ { 0 } , p _ { 1 } , \ldots , p _ { m }$ are polynomials in ${ \mathcal { P } } _ { m } ( \mathbf { F } )$ such that $p _ { j } ( 2 ) = 0$ for each j . Prove that $p _ { 0 } , p _ { 1 } , \ldots , p _ { m }$ is not linearly independent in ${ \mathcal { P } } _ { m } ( \mathbf { F } )$

## 2.B Bases

In the last section, we discussed linearly independent lists and spanning lists. Now we bring these concepts together.

## 2.27 Definition basis

A basis of V is a list of vectors in V that is linearly independent and spans V.

## 2.28 Example bases

(a) The list $( 1 , 0 , \ldots , 0 ) , ( 0 , 1 , 0 , \ldots , 0 ) , \ldots , ( 0 , \ldots , 0 , 1 )$ is a basis of $\mathbf { F } ^ { n }$ , called the standard basis of $\mathbf { F } ^ { n }$

(b) The list .1; 2/; .3; 5/ is a basis of $\mathbf { F } ^ { 2 }$

(c) The list .1; 2; 4/; .7; 5; 6/ is linearly independent in $\mathbf { F } ^ { 3 }$ but is not a basis of $\mathbf { F } ^ { 3 }$ because it does not span $\mathbf { F } ^ { 3 }$

(d) The list .1; 2/; .3; 5/; .4; 13/ spans $\mathbf { F } ^ { 2 }$ but is not a basis of $\mathbf { F } ^ { 2 }$ because it is not linearly independent.

(e) The list .1; 1; 0/; .0; 0; 1/ is a basis of $\{ ( x , x , y ) \in \mathbf { F } ^ { 3 } \colon x , y \in \mathbf { F } \}$

(f) The list $( 1 , - 1 , 0 ) , ( 1 , 0 , - 1 )$ is a basis of

$$
\{(x, y, z) \in \mathbf {F} ^ {3}: x + y + z = 0 \}.
$$

(g) The list 1; $z , \ldots , z ^ { m }$ is a basis of ${ \mathcal { P } } _ { m } ( \mathbf { F } )$

In addition to the standard basis, $\mathbf { F } ^ { n }$ has many other bases. For example, .7; 5/; . 4; 9/ and .1; 2/; .3; 5/ are both bases of $\mathbf { F } ^ { 2 }$

The next result helps explain why bases are useful. Recall that “uniquely” means “in only one way”.

## 2.29 Criterion for basis

A list $\nu _ { 1 } , \ldots , \nu _ { n }$ of vectors in V is a basis of V if and only if every $\nu \in V$ can be written uniquely in the form

2.30

$$
v = a _ {1} v _ {1} + \dots + a _ {n} v _ {n},
$$

where $a _ { 1 } , \ldots , a _ { n } \in \mathbf { F }$

Proof First suppose that $\nu _ { 1 } , \ldots , \nu _ { n }$ is a basis of V. Let $\nu \in V .$ Because $\nu _ { 1 } , \ldots , \nu _ { n }$ spans V, there exist $a _ { 1 } , \dotsc , a _ { n } \in \textbf { F }$ such that 2.30 holds. To

This proof is essentially a repetition of the ideas that led us to the definition oflinear independence.

show that the representation in 2.30 is unique, suppose $c _ { 1 } , \ldots , c _ { n }$ are scalars such that we also have

$$
v = c _ {1} v _ {1} + \dots + c _ {n} v _ {n}.
$$

Subtracting the last equation from 2.30, we get

$$
0 = (a _ {1} - c _ {1}) v _ {1} + \dots + (a _ {n} - c _ {n}) v _ {n}.
$$

This implies that each $a _ { j } - c _ { j }$ equals 0 (because $\nu _ { 1 } , \ldots , \nu _ { n }$ is linearly independent). Hence $a _ { 1 } = c _ { 1 } , \ldots , a _ { n } = c _ { n }$ . We have the desired uniqueness, completing the proof in one direction.

For the other direction, suppose every $\nu \in V$ can be written uniquely in the form given by 2.30. Clearly this implies that $\nu _ { 1 } , \ldots , \nu _ { n }$ spans V. To show that $\nu _ { 1 } , \ldots , \nu _ { n }$ is linearly independent, suppose $a _ { 1 } , \dotsc , a _ { n } \in \mathbf { F }$ are such that

$$
0 = a _ {1} v _ {1} + \dots + a _ {n} v _ {n}.
$$

The uniqueness of the representation 2.30 (taking $\nu = 0 )$ now implies that $a _ { 1 } = \cdots = a _ { n } = 0$ . Thus $\nu _ { 1 } , \ldots , \nu _ { n }$ is linearly independent and hence is a basis of V. ■

A spanning list in a vector space may not be a basis because it is not linearly independent. Our next result says that given any spanning list, some (possibly none) of the vectors in it can be discarded so that the remaining list is linearly independent and still spans the vector space.

As an example in the vector space $\mathbf { F } ^ { 2 }$ , if the procedure in the proof below is applied to the list .1; 2/; .3; 6/; .4; 7/; .5; 9/, then the second and fourth vectors will be removed. This leaves .1; 2/; .4; 7/, which is a basis of $\mathbf { F } ^ { 2 }$

## 2.31 Spanning list contains a basis

Every spanning list in a vector space can be reduced to a basis of the vector space.

Proof Suppose $\nu _ { 1 } , \ldots , \nu _ { n }$ spans V. We want to remove some of the vectors from $\nu _ { 1 } , \ldots , \nu _ { n }$ so that the remaining vectors form a basis of V. We do this through the multi-step process described below.

Start with B equal to the list $\nu _ { 1 } , \ldots , \nu _ { n }$

Step 1

If $\nu _ { 1 } = 0$ , delete $\nu _ { 1 }$ from B. If $\nu _ { 1 } \neq 0$ , leave B unchanged.

Step j

If $\nu _ { j }$ is in span $\left( \nu _ { 1 } , \ldots , \nu _ { j - 1 } \right)$ , delete $\nu _ { j }$ from B. If $\nu _ { j }$ is not in span $\left( \nu _ { 1 } , \ldots , \nu _ { j - 1 } \right)$ , leave B unchanged.

Stop the process after step n, getting a list B. This list B spans V because our original list spanned V and we have discarded only vectors that were already in the span of the previous vectors. The process ensures that no vector in B is in the span of the previous ones. Thus B is linearly independent, by the Linear Dependence Lemma (2.21). Hence B is a basis of V. ■

Our next result, an easy corollary of the previous result, tells us that every finite-dimensional vector space has a basis.

## 2.32 Basis of finite-dimensional vector space

Every finite-dimensional vector space has a basis.

Proof By definition, a finite-dimensional vector space has a spanning list. The previous result tells us that each spanning list can be reduced to a basis.

Our next result is in some sense a dual of 2.31, which said that every spanning list can be reduced to a basis. Now we show that given any linearly independent list, we can adjoin some additional vectors (this includes the possibility of adjoining no additional vectors) so that the extended list is still linearly independent but also spans the space.

## 2.33 Linearly independent list extends to a basis

Every linearly independent list of vectors in a finite-dimensional vector space can be extended to a basis of the vector space.

Proof Suppose $u _ { 1 } , \ldots , u _ { m }$ is linearly independent in a finite-dimensional vector space V. Let $w _ { 1 } , \ldots , w _ { n }$ be a basis of V. Thus the list

$$
u _ {1}, \ldots , u _ {m}, w _ {1}, \ldots , w _ {n}
$$

spans V. Applying the procedure of the proof of 2.31 to reduce this list to a basis of V produces a basis consisting of the vectors $u _ { 1 } , \ldots , u _ { m }$ (none of the $u ^ { \prime } \mathrm { s }$ get deleted in this procedure because $u _ { 1 } , \ldots , u _ { m }$ is linearly independent) and some of the $w ^ { \prime } \mathbf { s }$ ■

As an example in $\mathbf { F } ^ { 3 }$ , suppose we start with the linearly independent list $( 2 , 3 , 4 ) , ( 9 , 6 , 8 )$ . If we take $w _ { 1 } , w _ { 2 } , w _ { 3 }$ in the proof above to be the standard basis of $\mathbf { F } ^ { 3 }$ , then the procedure in the proof above produces the list $( 2 , 3 , 4 ) , ( 9 , 6 , 8 ) , ( 0 , 1 , 0 )$ , which is a basis of $\mathbf { F } ^ { 3 }$

```txt
Using the same basic ideas but considerably more advanced tools, the next result can be proved without the hypothesis that V is finite-dimensional.
```

As an application of the result above, we now show that every subspace of a finite-dimensional vector space can be paired with another subspace to form a direct sum of the whole space.

## 2.34 Every subspace of V is part of a direct sum equal to V

Suppose V is finite-dimensional and U is a subspace of V. Then there is a subspace W of V such that $V = U \oplus W .$

Proof Because V is finite-dimensional, so is U (see 2.26). Thus there is a basis $u _ { 1 } , \ldots , u _ { m }$ of $U$ (see 2.32). Of course $u _ { 1 } , \ldots , u _ { m }$ is a linearly independent list of vectors in V. Hence this list can be extended to a basis $u _ { 1 } , \ldots , u _ { m } , w _ { 1 } , \ldots , w _ { n }$ of V (see 2.33). Let $W = \operatorname { s p a n } ( w _ { 1 } , . . . , w _ { n } )$

To prove that $V = U \oplus W ,$ by 1.45 we need only show that

$$
V = U + W \quad \text { and } \quad U \cap W = \{0 \}.
$$

To prove the first equation above, suppose $\nu \in V .$ Then, because the list $u _ { 1 } , \ldots , u _ { m } , w _ { 1 } , \ldots , w _ { n }$ spans V, there exist $a _ { 1 } , \hdots , a _ { m } , b _ { 1 } , \hdots , b _ { n } \in \mathbf { F }$ such that

$$
v = \underbrace {a _ {1} u _ {1} + \cdots + a _ {m} u _ {m}} _ {u} + \underbrace {b _ {1} w _ {1} + \cdots + b _ {n} w _ {n}} _ {w}.
$$

In other words, we have $\nu = u + w _ { \mathrm { { } } }$ , where $u \in U$ and $w \in W$ are defined as above. Thus $\nu \in U + W ,$ completing the proof that $V = U + W .$

To show that $U \cap W = \{ 0 \}$ , suppose $\nu \in U \cap W .$ . Then there exist scalars $a _ { 1 } , \hdots , a _ { m } , b _ { 1 } , \hdots , b _ { n } \in \mathbf { F }$ such that

$$
v = a _ {1} u _ {1} + \dots + a _ {m} u _ {m} = b _ {1} w _ {1} + \dots + b _ {n} w _ {n}.
$$

Thus

$$
a _ {1} u _ {1} + \dots + a _ {m} u _ {m} - b _ {1} w _ {1} - \dots - b _ {n} w _ {n} = 0.
$$

Because $u _ { 1 } , \ldots , u _ { m } , w _ { 1 } , \ldots , w _ { n }$ is linearly independent, this implies that $a _ { 1 } = \cdots = a _ { m } = b _ { 1 } = \cdots = b _ { n } = 0$ . Thus $\nu = 0$ , completing the proof that $U \cap W = \{ 0 \}$ ■

1 Find all vector spaces that have exactly one basis.

2 Verify all the assertions in Example 2.28.

3 (a) Let U be the subspace of $\mathbf { R } ^ { 5 }$ defined by

$$
U = \left\{\left(x _ {1}, x _ {2}, x _ {3}, x _ {4}, x _ {5}\right) \in \mathbf {R} ^ {5}: x _ {1} = 3 x _ {2} \text {   and   } x _ {3} = 7 x _ {4} \right\}.
$$

Find a basis of U.

(b) Extend the basis in part (a) to a basis of $\mathbf { R } ^ { 5 }$

(c) Find a subspace W of $\mathbf { R } ^ { 5 }$ such that $\mathbf { R } ^ { 5 } = U \oplus W .$

4 (a) Let U be the subspace of $\mathbf { C } ^ { 5 }$ defined by

$$
U = \left\{\left(z _ {1}, z _ {2}, z _ {3}, z _ {4}, z _ {5}\right) \in \mathbf {C} ^ {5}: 6 z _ {1} = z _ {2} \text {   and   } z _ {3} + 2 z _ {4} + 3 z _ {5} = 0 \right\}.
$$

Find a basis of U.

(b) Extend the basis in part (a) to a basis of $\mathbf { C } ^ { 5 }$

(c) Find a subspace W of $\mathbf { C } ^ { 5 }$ such that $\mathbf { C } ^ { 5 } = U \oplus W .$

Prove or disprove: there exists a basis $p _ { 0 } , p _ { 1 } , p _ { 2 } , p _ { 3 }$ of ${ \mathcal { P } } _ { 3 } ( \mathbf { F } )$ such that none of the polynomials $p _ { 0 } , p _ { 1 } , p _ { 2 } , p _ { 3 }$ has degree 2.

6 Suppose $\nu _ { 1 } , \nu _ { 2 } , \nu _ { 3 } , \nu _ { 4 }$ is a basis of V. Prove that

$$
v _ {1} + v _ {2}, v _ {2} + v _ {3}, v _ {3} + v _ {4}, v _ {4}
$$

is also a basis of V.

7 Prove or give a counterexample: If $\nu _ { 1 } , \nu _ { 2 } , \nu _ { 3 } , \nu _ { 4 }$ is a basis of V and U is a subspace of V such that $\nu _ { 1 } , \nu _ { 2 } \in U$ and $\nu _ { 3 } \notin U$ and $\nu _ { 4 } \notin U ,$ , then $\nu _ { 1 } , \nu _ { 2 }$ is a basis of U.

8 Suppose U and W are subspaces of V such that $V = U \oplus W .$ Suppose also that $u _ { 1 } , \ldots , u _ { m }$ is a basis of U and $w _ { 1 } , \ldots , w _ { n }$ is a basis of W. Prove that

$$
u _ {1}, \ldots , u _ {m}, w _ {1}, \ldots , w _ {n}
$$

is a basis of V.

## 2.C Dimension

Although we have been discussing finite-dimensional vector spaces, we have not yet defined the dimension of such an object. How should dimension be defined? A reasonable definition should force the dimension of $\mathbf { F } ^ { n }$ to equal n. Notice that the standard basis

$$
(1, 0, \dots , 0), (0, 1, 0, \dots , 0), \dots , (0, \dots , 0, 1)
$$

of $\mathbf { F } ^ { n }$ has length n. Thus we are tempted to define the dimension as the length of a basis. However, a finite-dimensional vector space in general has many different bases, and our attempted definition makes sense only if all bases in a given vector space have the same length. Fortunately that turns out to be the case, as we now show.

## 2.35 Basis length does not depend on basis

Any two bases of a finite-dimensional vector space have the same length.

Proof Suppose V is finite-dimensional. Let $B _ { 1 }$ and $B _ { 2 }$ be two bases of $V .$ Then $B _ { 1 }$ is linearly independent in V and $B _ { 2 }$ spans V, so the length of $B _ { 1 }$ is at most the length of $B _ { 2 }$ (by 2.23). Interchanging the roles of $B _ { 1 }$ and $B _ { 2 }$ , we also see that the length of $B _ { 2 }$ is at most the length of $B _ { 1 }$ . Thus the length of $B _ { 1 }$ equals the length of $B _ { 2 }$ , as desired. ■

Now that we know that any two bases of a finite-dimensional vector space have the same length, we can formally define the dimension of such spaces.

## 2.36 Definition dimension, dim V

\- The dimension of a finite-dimensional vector space is the length of any basis of the vector space.

The dimension of V (if V is finite-dimensional) is denoted by dim V.

## 2.37 Example dimensions

\- dim $\mathbf { F } ^ { n } = n$ because the standard basis of $\mathbf { F } ^ { n }$ has length n.

\- dim $\mathscr { P } _ { m } ( { \bf F } ) = m + 1$ because the basis 1; $z , \ldots , z ^ { m }$ of ${ \mathcal { P } } _ { m } ( \mathbf { F } )$ has length $m + 1$

Every subspace of a finite-dimensional vector space is finite-dimensional (by 2.26) and so has a dimension. The next result gives the expected inequality about the dimension of a subspace.

## 2.38 Dimension of a subspace

If V is finite-dimensional and U is a subspace of V, then dim $U \leq \dim V .$

Proof Suppose V is finite-dimensional and U is a subspace of V. Think of a basis of U as a linearly independent list in V, and think of a basis of V as a spanning list in V. Now use 2.23 to conclude that dim $U \leq \dim V .$ ■

To check that a list of vectors in V is a basis of $V ,$ we must, according to the definition, show that the list in question satisfies two properties: it must be linearly independent and it must span V. The next two results show that if the list in question has the right length, then we need only check that it satisfies one of the two required properties. First we prove that every linearly independent list with the right length is a basis.

The real vector space $\mathbf { R } ^ { 2 }$ has dimension 2; the complex vector space C has dimension 1. As sets, $\mathbf { R } ^ { 2 }$ can be identified with C (and addition is the same on both spaces, as is scalar multiplication by real numbers). Thus when we talk about the dimension ofa vector space, the role played by the choice of F cannot be neglected.

## 2.39 Linearly independent list of the right length is a basis

Suppose V is finite-dimensional. Then every linearly independent list of vectors in V with length dim V is a basis of V.

Proof Suppose dim $V = n$ and $\nu _ { 1 } , \ldots , \nu _ { n }$ is linearly independent in V. The list $\nu _ { 1 } , \ldots , \nu _ { n }$ can be extended to a basis of V (by 2.33). However, every basis of V has length n, so in this case the extension is the trivial one, meaning that no elements are adjoined to $\nu _ { 1 } , \ldots , \nu _ { n }$ . In other words, $\nu _ { 1 } , \ldots , \nu _ { n }$ is a basis of $V ,$ as desired. ■

## 2.40 Example Show that the list .5; 7/; .4; 3/ is a basis of $\mathbf { F } ^ { 2 }$ .

Solution This list of two vectors in $\mathbf { F } ^ { 2 }$ is obviously linearly independent (because neither vector is a scalar multiple of the other). Note that $\mathbf { F } ^ { 2 }$ has dimension 2. Thus 2.39 implies that the linearly independent list .5; 7/; .4; 3/ of length 2 is a basis of $\mathbf { F } ^ { 2 }$ (we do not need to bother checking that it spans $\mathbf { F } ^ { 2 } )$ .

2.41 Example Show that 1; $( x - 5 ) ^ { 2 } , ( x - 5 ) ^ { 3 }$ is a basis of the subspace U of ${ \mathcal { P } } _ { 3 } ( \mathbf { R } )$ defined by

$$
U = \{p \in \mathcal {P} _ {3} (\mathbf {R}): p ^ {\prime} (5) = 0 \}.
$$

Solution Clearly each of the polynomials 1, $( x - 5 ) ^ { 2 }$ , and $( x - 5 ) ^ { 3 }$ is in U. Suppose a; $b , c \in \mathbf { R }$ and

$$
a + b (x - 5) ^ {2} + c (x - 5) ^ {3} = 0
$$

for every $x \in \mathbf { R }$ . Without explicitly expanding the left side of the equation above, we can see that the left side has a $c x ^ { 3 }$ term. Because the right side has no $x ^ { 3 }$ term, this implies that $c = 0$ . Because $c = 0$ , we see that the left side has a $b x ^ { 2 }$ term, which implies that $b = 0$ . Because $b = c = 0$ , we can also conclude that $a = 0$

Thus the equation above implies that $a = b = c = 0$ . Hence the list $1 , ( x - 5 ) ^ { 2 } , ( x - 5 ) ^ { 3 }$ is linearly independent in U.

Thus dim $U \ \geq \ 3$ . Because U is a subspace of ${ \mathcal { P } } _ { 3 } ( \mathbf { R } )$ , we know that dim $U \le \dim \mathcal { P } _ { 3 } ( \mathbf { R } ) = 4 ( \mathrm { b y } 2 . 3 8 )$ . However, dim U cannot equal 4, because otherwise when we extend a basis of U to a basis of ${ \mathcal { P } } _ { 3 } ( \mathbf { R } )$ we would get a list with length greater than 4. Hence dim $U = 3$ . Thus 2.39 implies that the linearly independent list 1; $( x - 5 ) ^ { 2 } , ( x - 5 ) ^ { 3 }$ is a basis of U.

Now we prove that a spanning list with the right length is a basis.

## 2.42 Spanning list of the right length is a basis

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
Suppose $V$ is finite-dimensional. Then every spanning list of vectors in $V$ with length $\dim V$ is a basis of $V$.
</div>

Proof Suppose dim $V = n$ and $\nu _ { 1 } , \ldots , \nu _ { n }$ spans V. The list $\nu _ { 1 } , \ldots , \nu _ { n }$ can be reduced to a basis of V (by 2.31). However, every basis of V has length n, so in this case the reduction is the trivial one, meaning that no elements are deleted from $\nu _ { 1 } , \ldots , \nu _ { n }$ . In other words, $\nu _ { 1 } , \ldots , \nu _ { n }$ is a basis of V, as desired. ■

The next result gives a formula for the dimension of the sum of two subspaces of a finite-dimensional vector space. This formula is analogous to a familiar counting formula: the number of elements in the union of two finite sets equals the number of elements in the first set, plus the number of elements in the second set, minus the number of elements in the intersection of the two sets.

## 2.43 Dimension of a sum

If $U _ { 1 }$ and $U _ { 2 }$ are subspaces of a finite-dimensional vector space, then

$$
\dim (U _ {1} + U _ {2}) = \dim U _ {1} + \dim U _ {2} - \dim (U _ {1} \cap U _ {2}).
$$

Proof Let $u _ { 1 } , \ldots , u _ { m }$ be a basis of $U _ { 1 } \cap U _ { 2 }$ ; thus dim $( U _ { 1 } \cap U _ { 2 } ) = m$ . Because $u _ { 1 } , \ldots , u _ { m }$ is a basis of $U _ { 1 } \cap U _ { 2 }$ , it is linearly independent in $U _ { 1 }$ Hence this list can be extended to a basis $u _ { 1 } , \ldots , u _ { m } , \nu _ { 1 } , \ldots , \nu _ { j }$ of $U _ { 1 }$ (by 2.33). Thus dim $U _ { 1 } ~ = ~ m + j$ . Also extend $u _ { 1 } , \ldots , u _ { m }$ to a basis $u _ { 1 } , \ldots , u _ { m } , w _ { 1 } , \ldots , w _ { k }$ of $U _ { 2 }$ ; thus dim $U _ { 2 } = m + k$

We will show that

$$
u _ {1}, \ldots , u _ {m}, v _ {1}, \ldots , v _ {j}, w _ {1}, \ldots , w _ {k}
$$

is a basis of $U _ { 1 } + U _ { 2 }$ . This will complete the proof, because then we will have

$$
\begin{array}{r l} \dim (U _ {1} + U _ {2}) & = m + j + k \\ & = (m + j) + (m + k) - m \\ & = \dim U _ {1} + \dim U _ {2} - \dim (U _ {1} \cap U _ {2}). \end{array}
$$

Clearly $\operatorname { s p a n } ( u _ { 1 } , \dots , u _ { m } , \nu _ { 1 } , \dots , \nu _ { j } , w _ { 1 } , \dots , w _ { k } )$ contains $U _ { 1 }$ and $U _ { 2 }$ and hence equals $U _ { 1 } + U _ { 2 }$ . So to show that this list is a basis of $U _ { 1 } + U _ { 2 }$ we need only show that it is linearly independent. To prove this, suppose

$$
a _ {1} u _ {1} + \dots + a _ {m} u _ {m} + b _ {1} v _ {1} + \dots + b _ {j} v _ {j} + c _ {1} w _ {1} + \dots + c _ {k} w _ {k} = 0,
$$

where all the $a ^ { \prime } \mathrm { s } , b ^ { \prime } \mathrm { s }$ , and $c \mathrm { { ' s } }$ are scalars. We need to prove that all the $\boldsymbol { a } ^ { \prime } \mathbf { s } ,$ , $b ^ { \prime } \mathbf { s }$ , and $c \mathrm { { ' s } }$ equal 0. The equation above can be rewritten as

$$
c _ {1} w _ {1} + \dots + c _ {k} w _ {k} = - a _ {1} u _ {1} - \dots - a _ {m} u _ {m} - b _ {1} v _ {1} - \dots - b _ {j} v _ {j},
$$

which shows that $c _ { 1 } w _ { 1 } + \cdots + c _ { k } w _ { k } \in U _ { 1 }$ . All the $w \mathbf { \bar { s } }$ are in $U _ { 2 }$ , so this implies that $c _ { 1 } w _ { 1 } + \cdots + c _ { k } w _ { k } \in U _ { 1 } \cap U _ { 2 }$ . Because $u _ { 1 } , \ldots , u _ { m }$ is a basis of $U _ { 1 } \cap U _ { 2 }$ , we can write

$$
c _ {1} w _ {1} + \dots + c _ {k} w _ {k} = d _ {1} u _ {1} + \dots + d _ {m} u _ {m}
$$

for some choice of scalars $d _ { 1 } , \ldots , d _ { m }$ . But $u _ { 1 } , \ldots , u _ { m } , w _ { 1 } , \ldots , w _ { k }$ is linearly independent, so the last equation implies that all the $c \mathrm { { ' s } }$ (and $d \mathbf { \hat { s } } )$ equal 0. Thus our original equation involving the $a ^ { \prime } \mathbf { s } , b ^ { \prime } \mathbf { s } .$ , and $c \mathrm { { ' s } }$ becomes

$$
a _ {1} u _ {1} + \dots + a _ {m} u _ {m} + b _ {1} v _ {1} + \dots + b _ {j} v _ {j} = 0.
$$

Because the list $u _ { 1 } , \ldots , u _ { m } , \nu _ { 1 } , \ldots , \nu _ { j }$ is linearly independent, this equation implies that all the $\boldsymbol { a } ^ { \prime } \boldsymbol { \mathrm { s } }$ and $b '$ s are 0. We now know that all the $a ^ { \prime } \mathrm { s } , b ^ { \prime } \mathrm { s }$ , and $_ { c } \mathrm { { ' } }$ s equal $0 ,$ as desired. ■

## EXERCISES 2.C

1 Suppose V is finite-dimensional and U is a subspace of V such that dim $U = \dim V .$ Prove that $U = V .$

2 Show that the subspaces of $\mathbf { R } ^ { 2 }$ are precisely f0g, ${ \bf R } ^ { 2 }$ , and all lines in ${ \bf R } ^ { 2 }$ through the origin.

3 Show that the subspaces of $\mathbf { R } ^ { 3 }$ are precisely f0g, ${ \mathbf { R } } ^ { 3 }$ , all lines in $\mathbf { R } ^ { 3 }$ through the origin, and all planes in $\mathbf { R } ^ { 3 }$ through the origin.

4 (a) Let $U = \{ p \in { \mathcal { P } } _ { 4 } ( \mathbf { F } ) : p ( 6 ) = 0 \}$ . Find a basis of U.

(b) Extend the basis in part (a) to a basis of $\mathcal { P } _ { 4 } ( \mathbf { F } )$

(c) Find a subspace W of $\mathcal { P } _ { 4 } ( \mathbf { F } )$ such that ${ \mathcal { P } } _ { 4 } ( \mathbf { F } ) = U \oplus W .$

5 (a) Let $U = \{ p \in { \mathcal { P } } _ { 4 } ( \mathbf { R } ) : p ^ { \prime \prime } ( 6 ) = 0 \}$ . Find a basis of U.

(b) Extend the basis in part (a) to a basis of ${ \mathcal { P } } _ { 4 } ( \mathbf { R } )$

(c) Find a subspace W of ${ \mathcal { P } } _ { 4 } ( \mathbf { R } )$ such that ${ \mathcal { P } } _ { 4 } ( \mathbf { R } ) = U \oplus W .$

6 (a) Let $U = \{ p \in \mathcal { P } _ { 4 } ( \mathbf { F } ) : p ( 2 ) = p ( 5 ) \}$ . Find a basis of U.

(b) Extend the basis in part (a) to a basis of $\mathcal { P } _ { 4 } ( \mathbf { F } )$

(c) Find a subspace W of $\mathcal { P } _ { 4 } ( \mathbf { F } )$ such that ${ \mathcal { P } } _ { 4 } ( \mathbf { F } ) = U \oplus W .$

7 (a) Let $U = \{ p \in { \mathcal { P } } _ { 4 } ( \mathbf { F } ) : p ( 2 ) = p ( 5 ) = p ( 6 ) \}$ . Find a basis of U.

(b) Extend the basis in part (a) to a basis of $\mathcal { P } _ { 4 } ( \mathbf { F } )$

(c) Find a subspace W of $\mathcal { P } _ { 4 } ( \mathbf { F } )$ such that ${ \mathcal { P } } _ { 4 } ( \mathbf { F } ) = U \oplus W .$

8 (a) Let $U = \{ p \in \mathcal { P } _ { 4 } ( \mathbf { R } ) : \textstyle \int _ { - 1 } ^ { 1 } p = 0 \}$ . Find a basis of U.

(b) Extend the basis in part (a) to a basis of ${ \mathcal { P } } _ { 4 } ( \mathbf { R } )$

(c) Find a subspace W of ${ \mathcal { P } } _ { 4 } ( \mathbf { R } )$ such that ${ \mathcal { P } } _ { 4 } ( \mathbf { R } ) = U \oplus W .$

9 Suppose $\nu _ { 1 } , \ldots , \nu _ { m }$ is linearly independent in V and $w \in V .$ . Prove that

dim span.v1 C w; : : : ; vm C w/  m <sub></sub> 1:

10 Suppose $p _ { 0 } , p _ { 1 } , \dotsc , p _ { m } \in { \mathcal { P } } ( \mathbf { F } )$ are such that each $p _ { j }$ has degree j . Prove that $p _ { 0 } , p _ { 1 } , \dotsc , p _ { m }$ is a basis of ${ \mathcal { P } } _ { m } ( \mathbf { F } )$

11 Suppose that U and W are subspaces of $\mathbf { R } ^ { 8 }$ such that dim $U \ = \ 3$ dim $W = 5$ , and $U + W = \mathbf { R } ^ { 8 }$ . Prove that $\mathbf { R } ^ { 8 } = U \oplus W .$

Suppose U and W are both five-dimensional subspaces of $\mathbf { R } ^ { 9 }$ . Prove that $U \cap W \neq \{ 0 \}$

Suppose U and W are both 4-dimensional subspaces of $\mathbf { C } ^ { 6 }$ . Prove that there exist two vectors in $U \cap W$ such that neither of these vectors is a scalar multiple of the other.

Suppose $U _ { 1 } , \dots , U _ { m }$ are finite-dimensional subspaces of V. Prove that $U _ { 1 } + \cdots + U _ { m }$ is finite-dimensional and

$$
\dim (U _ {1} + \dots + U _ {m}) \leq \dim U _ {1} + \dots + \dim U _ {m}.
$$

Suppose V is finite-dimensional, with dim $V = n \geq 1$ . Prove that there exist 1-dimensional subspaces $U _ { 1 } , \dots , U _ { n }$ of V such that

$$
V = U _ {1} \oplus \dots \oplus U _ {n}.
$$

Suppose $U _ { 1 } , \dots , U _ { m }$ are finite-dimensional subspaces of V such that $U _ { 1 } + \cdots + U _ { m }$ is a direct sum. Prove that $U _ { 1 } \oplus \cdots \oplus U _ { m }$ is finitedimensional and

$$
\dim U _ {1} \oplus \dots \oplus U _ {m} = \dim U _ {1} + \dots + \dim U _ {m}.
$$

[The exercise above deepens the analogy between direct sums of subspaces and disjoint unions ofsubsets. Specifically, compare this exercise to thefollowing obvious statement: ifa set is written as a disjoint union offinite subsets, then the number ofelements in the set equals the sum of the numbers ofelements in the disjoint subsets.]

17 You might guess, by analogy with the formula for the number of elements in the union of three subsets of a finite set, that if $U _ { 1 } , U _ { 2 } , U _ { 3 }$ are subspaces of a finite-dimensional vector space, then

$$
\begin{array}{l} \dim (U _ {1} + U _ {2} + U _ {3}) \\ \qquad = \dim U _ {1} + \dim U _ {2} + \dim U _ {3} \\ \qquad - \dim (U _ {1} \cap U _ {2}) - \dim (U _ {1} \cap U _ {3}) - \dim (U _ {2} \cap U _ {3}) \\ \qquad + \dim (U _ {1} \cap U _ {2} \cap U _ {3}). \end{array}
$$

Prove this or give a counterexample.

![](/images/a5d9b96980ea7ca97f7606a24945cf782c70ab64b1000f1fe841800f50329d21.jpg)

![](/images/eed98070e235f4d89188a23e520f882da6cd8f600c08d22d9c1c858f1bcd740d.jpg)  
German mathematician Carl Friedrich Gauss (1777–1855), who in 1809 published a methodfor solving systems oflinear equations. This method, now called Gaussian elimination, was also used in a Chinese book published over 1600 years earlier.
