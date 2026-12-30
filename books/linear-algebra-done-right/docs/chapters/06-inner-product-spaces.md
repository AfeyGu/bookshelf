## Inner Product Spaces

In making the definition of a vector space, we generalized the linear structure (addition and scalar multiplication) of R<sup>2</sup> and R<sup>3</sup>. We ignored other important features, such as the notions of length and angle. These ideas are embedded in the concept we now investigate, inner products.

Our standing assumptions are as follows:

6.1 Notation F, V

F denotes R or C.

\- V denotes a vector space over F.

## LEARNING OBJECTIVES FOR THIS CHAPTER

Cauchy–Schwarz Inequality

Gram–Schmidt Procedure

linear functionals on inner product spaces

calculating minimum distance to a subspace

## 6.A Inner Products and Norms

## Inner Products

![](/images/9dcdf24c2544bba741009f17364e5d933122943bb016a070b460e8fa49d81e84.jpg)  
The length ofthis vector x is ${ \sqrt { { x _ { 1 } } ^ { 2 } + { x _ { 2 } } ^ { 2 } } } .$

To motivate the concept of inner product, think of vectors in ${ \bf R } ^ { 2 }$ and ${ \mathbf { R } } ^ { 3 }$ as arrows with initial point at the origin. The length of a vector x in ${ \bf R } ^ { 2 }$ or $\mathbf { R } ^ { 3 }$ is called the norm of x, denoted $\| x \|$ Thus for $x = ( x _ { 1 } , x _ { 2 } ) \in \mathbf { R } ^ { 2 }$ , we have $\| x \| = { \sqrt { { x _ { 1 } } ^ { 2 } + { x _ { 2 } } ^ { 2 } } }$

p<sub>Similarly, if</sub> $x = ( x _ { 1 } , x _ { 2 } , x _ { 3 } ) \in \mathbf { R } ^ { 3 }$ then $\| x \| = { \sqrt { x _ { 1 } { } ^ { 2 } + x _ { 2 } { } ^ { 2 } + x _ { 3 } { } ^ { 2 } } } .$

p<sub>Even though we cannot draw pictures in higher dimensions, the gener-</sub> alization to $\mathbf { R } ^ { n }$ is obvious: we define the norm of $x = ( x _ { 1 } , \ldots , x _ { n } ) \in \mathbf { R } ^ { n }$ by

$$
\| x \| = \sqrt {x _ {1} ^ {2} + \cdots + x _ {n} ^ {2}}.
$$

The norm is not linear on $\mathbf { R } ^ { n }$ . To inject linearity into the discussion, we introduce the dot product.

## 6.2 Definition dot product

For $x , y \in \mathbf { R } ^ { n }$ , the dot product of x and y, denoted $x \cdot y$ , is defined by

$$
x \cdot y = x _ {1} y _ {1} + \dots + x _ {n} y _ {n},
$$

where $x = ( x _ { 1 } , \ldots , x _ { n } ) { \mathrm { a n d ~ } } y = ( y _ { 1 } , \ldots , y _ { n } )$ .

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
If we think of vectors as points instead of arrows, then  $\|x\|$  should be interpreted as the distance from the origin to the point x.
</div>

Note that the dot product of two vectors in $\mathbf { R } ^ { n }$ is a number, not a vector. Obviously $x \cdot x = \| x \| ^ { 2 }$ for all $x \in \mathbf { R } ^ { n }$ The dot product on $\mathbf { R } ^ { n }$ has the following properties:

$x \cdot x \geq 0$ for all $x \in \mathbf { R } ^ { n }$

$x \cdot x = 0$ if and only if $x = 0$ ;

\- for $y \in \mathbf { R } ^ { n }$ fixed, the map from $\mathbf { R } ^ { n }$ to R that sends $x \in \mathbf { R } ^ { n }$ to $x \cdot y$ is linear;

$x \cdot y = y \cdot x$ for all $x , y \in \mathbf { R } ^ { n }$

An inner product is a generalization of the dot product. At this point you may be tempted to guess that an inner product is defined by abstracting the properties of the dot product discussed in the last paragraph. For real vector spaces, that guess is correct. However, so that we can make a definition that will be useful for both real and complex vector spaces, we need to examine the complex case before making the definition.

Recall that if $\lambda = a + b i$ , where $a , b \in \mathbf { R }$ , then

\- the absolute value of -, denoted $| \lambda |$ , is defined by $| \lambda | = \sqrt { a ^ { 2 } + b ^ { 2 } }$ ;

\- the complex conjugate of -, denoted $\bar { \lambda }$ , is defined by $\bar { \lambda } = a - b i$

$| \lambda | ^ { 2 } = \lambda \bar { \lambda }$

See Chapter 4 for the definitions and the basic properties of the absolute value and complex conjugate.

For $z = ( z _ { 1 } , \dots , z _ { n } ) \in \mathbf { C } ^ { n }$ , we define the norm of z by

$$
\| z \| = \sqrt {| z _ {1} | ^ {2} + \cdots + | z _ {n} | ^ {2}}.
$$

The absolute values are needed because we want $\| z \|$ to be a nonnegative number. Note that

$$
\left\| z \right\| ^ {2} = z _ {1} \overline {{z _ {1}}} + \dots + z _ {n} \overline {{z _ {n}}}.
$$

We want to think of $\| z \| ^ { 2 }$ as the inner product of z with itself, as we did in $\mathbf { R } ^ { n }$ . The equation above thus suggests that the inner product of $w = ( w _ { 1 } , \dots , w _ { n } ) \in \mathbf { C } ^ { n }$ with z should equal

$$
w _ {1} \overline {{z _ {1}}} + \dots + w _ {n} \overline {{z _ {n}}}.
$$

If the roles of the w and z were interchanged, the expression above would be replaced with its complex conjugate. In other words, we should expect that the inner product of w with z equals the complex conjugate of the inner product of z with w. With that motivation, we are now ready to define an inner product on V, which may be a real or a complex vector space.

Two comments about the notation used in the next definition:

\- If - is a complex number, then the notation $\lambda \geq 0$ means that - is real and nonnegative.

\- We use the common notation $\langle u , \nu \rangle$ , with angle brackets denoting an inner product. Some people use parentheses instead, but then $( u , \nu )$ becomes ambiguous because it could denote either an ordered pair or an inner product.

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
6.3 Definition inner product
An inner product on V is a function that takes each ordered pair  $(u, v)$  of elements of V to a number  $\langle u, v \rangle \in F$  and has the following properties:
positivity
 $\langle v, v \rangle \geq 0$  for all  $v \in V$ ;
definiteness
 $\langle v, v \rangle = 0$  if and only if v = 0;
additivity in first slot
 $\langle u + v, w \rangle = \langle u, w \rangle + \langle v, w \rangle$  for all  $u, v, w \in V$ ;
homogeneity in first slot
 $\langle \lambda u, v \rangle = \lambda \langle u, v \rangle$  for all  $\lambda \in F$  and all  $u, v \in V$ ;
conjugate symmetry
 $\langle u, v \rangle = \overline{\langle v, u \rangle}$  for all  $u, v \in V$ .
</div>

```txt
Although most mathematicians define an inner product as above, many physicists use a definition that requires homogeneity in the second slot instead of the first slot.
```

Every real number equals its complex conjugate. Thus if we are dealing with a real vector space, then in the last condition above we can dispense with the complex conjugate and simply state that $\langle u , \nu \rangle = \langle \nu , u \rangle$ for all $\nu , w \in V .$

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
6.4 Example inner products
(a) The Euclidean inner product on  $F^{n}$  is defined by
 $\langle(w_{1},\ldots,w_{n}),(z_{1},\ldots,z_{n})\rangle=w_{1}\overline{z_{1}}+\cdots+w_{n}\overline{z_{n}}.$ 
(b) If  $c_{1},\ldots,c_{n}$  are positive numbers, then an inner product can be defined on  $F^{n}$  by
 $\langle(w_{1},\ldots,w_{n}),(z_{1},\ldots,z_{n})\rangle=c_{1}w_{1}\overline{z_{1}}+\cdots+c_{n}w_{n}\overline{z_{n}}.$ 
(c) An inner product can be defined on the vector space of continuous real-valued functions on the interval  $[-1,1]$  by
 $\langle f,g\rangle=\int_{-1}^{1}f(x)g(x)dx.$ 
(d) An inner product can be defined on  $\mathcal{P}(\mathbf{R})$  by
 $\langle p,q\rangle=\int_{0}^{\infty}p(x)q(x)e^{-x}dx.$
</div>

## 6.5 Definition inner product space

An inner product space is a vector space V along with an inner product on V.

The most important example of an inner product space is F<sup>n</sup> with the Euclidean inner product given by part (a) of the last example. When $\mathbf { F } ^ { n }$ is referred to as an inner product space, you should assume that the inner product is the Euclidean inner product unless explicitly told otherwise.

So that we do not have to keep repeating the hypothesis that V is an inner product space, for the rest of this chapter we make the following assumption:

## 6.6 Notation V

For the rest of this chapter, V denotes an inner product space over F.

Note the slight abuse of language here. An inner product space is a vector space along with an inner product on that vector space. When we say that a vector space V is an inner product space, we are also thinking that an inner product on V is lurking nearby or is obvious from the context (or is the Euclidean inner product if the vector space is F<sup>n</sup>).

6.7 Basic properties of an inner product

(a) For each fixed $u \in V ,$ , the function that takes v to $\langle \nu , u \rangle$ is a linear map from V to F.

(b) h0; ui <sub>D</sub> 0 for every u 2 V.

(c) hu; 0i <sub>D</sub> 0 for every u 2 V.

(d) $\langle u , \nu + w \rangle = \langle u , \nu \rangle + \langle u , w \rangle { \mathrm { ~ f o r ~ a l l ~ } } u , \nu , w \in V .$

(e) $\langle u , \lambda \nu \rangle = { \bar { \lambda } } \langle u , \nu \rangle$ for all $\lambda \in \mathbf { F }$ and u; $\nu \in V .$

Proof

(a) Part (a) follows from the conditions of additivity in the first slot and homogeneity in the first slot in the definition of an inner product.

(b) Part (b) follows from part (a) and the result that every linear map takes 0 to 0.

(c) Part (c) follows from part (a) and the conjugate symmetry property in the definition of an inner product.

(d) Suppose u; v; $w \in V .$ . Then

$$
\begin{array}{r l} \langle u, v + w \rangle & = \overline {{\langle v + w , u \rangle}} \\ & = \overline {{\langle v , u \rangle + \langle w , u \rangle}} \\ & = \overline {{\langle v , u \rangle}} + \overline {{\langle w , u \rangle}} \\ & = \langle u, v \rangle + \langle u, w \rangle . \end{array}
$$

(e) Suppose $\lambda \in \mathbf { F }$ and $u , \nu \in V .$ Then

$$
\begin{array}{r l} \langle u, \lambda v \rangle & = \overline {{\langle \lambda v , u \rangle}} \\ & = \overline {{\lambda \langle v , u \rangle}} \\ & = \overline {{\lambda \langle v , u \rangle}} \\ & = \overline {{\lambda \langle u , v \rangle}}, \end{array}
$$

as desired.

## Norms

Our motivation for defining inner products came initially from the norms of vectors on ${ \bf R } ^ { 2 }$ and $\mathbf { R } ^ { 3 }$ . Now we see that each inner product determines a norm.

6.8 Definition norm, $\| \nu \|$

For $\nu \in V ,$ , the norm of v, denoted $\| \nu \|$ , is defined by

$$
\| v \| = \sqrt {\langle v , v \rangle}.
$$

## 6.9 Example norms

(a) If $( z _ { 1 } , \ldots , z _ { n } ) \in \mathbf { F } ^ { n }$ (with the Euclidean inner product), then

$$
\| (z _ {1}, \ldots , z _ {n}) \| = \sqrt {| z _ {1} | ^ {2} + \cdots + | z _ {n} | ^ {2}}.
$$

(b) In the vector space of continuous real-valued functions on $[ - 1 , 1 ]$ [with inner product given as in part (c) of 6.4], we have

$$
\| f \| = \sqrt {\int_ {- 1} ^ {1} (f (x)) ^ {2} d x}.
$$

## 6.10 Basic properties of the norm

Suppose $\nu \in V .$

(a) $\| \nu \| = 0$ if and only if v <sub>D</sub> 0.

(b) $\| \lambda \nu \| = | \lambda | \| \nu \|$ for all $\lambda \in \mathbf { F }$

Proof

(a) The desired result holds because $\langle \nu , \nu \rangle = 0$ if and only if $\nu = 0$

(b) Suppose $\lambda \in \mathbf { F }$ . Then

$$
\begin{array}{r l} & {\| \lambda v \| ^ {2} = \langle \lambda v, \lambda v \rangle} \\ & {\qquad = \lambda \langle v, \lambda v \rangle} \\ & {\qquad = \lambda \bar {\lambda} \langle v, v \rangle} \\ & {\qquad = | \lambda | ^ {2} \| v \| ^ {2}.} \end{array}
$$

Taking square roots now gives the desired equality.

The proof above of part (b) illustrates a general principle: working with norms squared is usually easier than working directly with norms.

Now we come to a crucial definition.

## 6.11 Definition orthogonal

Two vectors $u , \nu \in V$ are called orthogonal if $\langle u , \nu \rangle = 0 .$

In the definition above, the order of the vectors does not matter, because $\langle u , \nu \rangle = 0$ if and only if $\langle \nu , u \rangle = 0$ . Instead of saying that u and v are orthogonal, sometimes we say that u is orthogonal to v.

Exercise 13 asks you to prove that if u; v are nonzero vectors in $\mathbf { R } ^ { 2 }$ , then

$$
\langle u, v \rangle = \| u \| \| v \| \cos \theta ,
$$

where  is the angle between u and v (thinking of u and v as arrows with initial point at the origin). Thus two vectors in ${ \bf R } ^ { 2 }$ are orthogonal (with respect to the usual Euclidean inner product) if and only if the cosine of the angle between them is 0, which happens if and only if the vectors are perpendicular in the usual sense of plane geometry. Thus you can think of the word orthogonal as a fancy word meaning perpendicular.

We begin our study of orthogonality with an easy result.

6.12 Orthogonality and 0

(a) 0 is orthogonal to every vector in V.

(b) 0 is the only vector in V that is orthogonal to itself.

Proof

(a) Part (b) of 6.7 states that $\langle 0 , u \rangle = 0$ for every $u \in V .$

(b) If $\nu \in V$ and $\langle \nu , \nu \rangle = 0$ , then $\nu = 0$ (by definition of inner product).

```txt
The word orthogonal comes from the Greek word orthogonios, which means right-angled.
```

For the special case $V = \mathbf { R } ^ { 2 }$ , the next theorem is over 2,500 years old. Of course, the proof below is not the original proof.

## 6.13 Pythagorean Theorem

Suppose u and v are orthogonal vectors in V. Then

$$
\left\| u + v \right\| ^ {2} = \left\| u \right\| ^ {2} + \left\| v \right\| ^ {2}.
$$

Proof We have

$$
\begin{array}{r l} & {\| u + v \| ^ {2} = \langle u + v, u + v \rangle} \\ & {\qquad = \langle u, u \rangle + \langle u, v \rangle + \langle v, u \rangle + \langle v, v \rangle} \\ & {\qquad = \| u \| ^ {2} + \| v \| ^ {2},} \end{array}
$$

as desired.

The proof given above of the Pythagorean Theorem shows that the conclusion holds if and only $i f \ \left. u , \nu \right. + \ \left. \nu , u \right.$ , which equals $2 \operatorname { R e } \langle u , \nu \rangle$ , is 0. Thus the converse ofthe Pythagorean Theorem holds in real inner product spaces.

Suppose u; $\nu \in V ,$ , with $\nu \neq 0$ . We would like to write u as a scalar multiple of v plus a vector w orthogonal to v, as suggested in the next picture.

![](/images/31d6d66aad13bf3bccb4dc7e9e79e8090118eed63cc86703ad5891f0393b368c.jpg)  
An orthogonal decomposition.

To discover how to write u as a scalar multiple of v plus a vector orthogonal to v, let $c \in \mathbf { F }$ denote a scalar. Then

$$
u = c v + (u - c v).
$$

Thus we need to choose c so that v is orthogonal to $( u - c \nu )$ . In other words, we want

$$
0 = \langle u - c v, v \rangle = \langle u, v \rangle - c \| v \| ^ {2}.
$$

The equation above shows that we should choose c to be $\langle u , \nu \rangle / \| \nu \| ^ { 2 }$ . Making this choice of c, we can write

$$
u = \frac {\langle u , v \rangle}{\| v \| ^ {2}} v + \left(u - \frac {\langle u , v \rangle}{\| v \| ^ {2}} v\right).
$$

As you should verify, the equation above writes u as a scalar multiple of v plus a vector orthogonal to v. In other words, we have proved the following result.

## 6.14 An orthogonal decomposition

Suppose u; $\nu \in V ,$ with $\nu \neq 0$ . Set $c = \frac { \langle u , \nu \rangle } { \| \nu \| ^ { 2 } }$ and $w = u - { \frac { \langle u , \nu \rangle } { \| \nu \| ^ { 2 } } } \nu$ Then

$$
\langle w, v \rangle = 0 \quad \text { and } \quad u = c v + w.
$$

The orthogonal decomposition 6.14 will be used in the proof of the Cauchy– Schwarz Inequality, which is our next result and is one of the most important inequalities in mathematics.

French mathematician Augustin-Louis Cauchy (1789–1857) proved 6.17(a) in 1821. German mathematician Hermann Schwarz (1843– 1921) proved 6.17(b) in 1886.

## 6.15 Cauchy–Schwarz Inequality

Suppose u; $\nu \in V .$ Then

$$
| \langle u, v \rangle | \leq \| u \| \| v \|.
$$

This inequality is an equality if and only if one of u; v is a scalar multiple of the other.

Proof If $\nu = 0$ , then both sides of the desired inequality equal 0. Thus we can assume that $\nu \neq 0$ . Consider the orthogonal decomposition

$$
u = \frac {\langle u , v \rangle}{\| v \| ^ {2}} v + w
$$

given by 6.14, where w is orthogonal to v. By the Pythagorean Theorem,

## 6.16

$$
\begin{array}{r l} & {\| u \| ^ {2} = \left\| \frac {\langle u , v \rangle}{\| v \| ^ {2}} v \right\| ^ {2} + \| w \| ^ {2}} \\ & {\qquad = \frac {| \langle u , v \rangle | ^ {2}}{\| v \| ^ {2}} + \| w \| ^ {2}} \\ & {\qquad \geq \frac {| \langle u , v \rangle | ^ {2}}{\| v \| ^ {2}}.} \end{array}
$$

Multiplying both sides of this inequality by $\| \nu \| ^ { 2 }$ and then taking square roots gives the desired inequality.

Looking at the proof in the paragraph above, note that the Cauchy–Schwarz Inequality is an equality if and only if 6.16 is an equality. Obviously this happens if and only if $w = 0$ . But $w = 0$ if and only if u is a multiple of v (see 6.14). Thus the Cauchy–Schwarz Inequality is an equality if and only if u is a scalar multiple of v or v is a scalar multiple of u (or both; the phrasing has been chosen to cover cases in which either u or v equals 0). ■

## 6.17 Example examples ofthe Cauchy–Schwarz Inequality

(a) If $x _ { 1 } , \dotsc , x _ { n } , y _ { 1 } , \dotsc , y _ { n } \in \mathbf { R }$ , then

$$
\left| x _ {1} y _ {1} + \dots + x _ {n} y _ {n} \right| ^ {2} \leq \left(x _ {1} ^ {2} + \dots + x _ {n} ^ {2}\right) \left(y _ {1} ^ {2} + \dots + y _ {n} ^ {2}\right).
$$

(b) If $f , g$ are continuous real-valued functions on $[ - 1 , 1 ]$ , then

$$
\left| \int_ {- 1} ^ {1} f (x) g (x) d x \right| ^ {2} \leq \left(\int_ {- 1} ^ {1} (f (x)) ^ {2} d x\right) \left(\int_ {- 1} ^ {1} (g (x)) ^ {2} d x\right).
$$

The next result, called the Triangle Inequality, has the geometric interpretation that the length of each side of a triangle is less than the sum of the lengths of the other two sides.

Note that the Triangle Inequality implies that the shortest path between two points is a line segment.

![](/images/31327ea64c31bd8b892659cf8a8907eb314691bccd39c03c45d874aad2e34146.jpg)

## 6.18 Triangle Inequality

Suppose u; $\nu \in V .$ Then

$$
\| u + v \| \leq \| u \| + \| v \|.
$$

This inequality is an equality if and only if one of u; v is a nonnegative multiple of the other.

Proof We have

6.19

6.20

$$
\begin{array}{r l} \| u + v \| ^ {2} & = \langle u + v, u + v \rangle \\ & = \langle u, u \rangle + \langle v, v \rangle + \langle u, v \rangle + \langle v, u \rangle \\ & = \langle u, u \rangle + \langle v, v \rangle + \langle u, v \rangle + \overline {{\langle u , v \rangle}} \\ & = \| u \| ^ {2} + \| v \| ^ {2} + 2 \operatorname{Re} \langle u, v \rangle \\ & \leq \| u \| ^ {2} + \| v \| ^ {2} + 2 | \langle u, v \rangle | \\ & \leq \| u \| ^ {2} + \| v \| ^ {2} + 2 \| u \| \| v \| \\ & = (\| u \| + \| v \|) ^ {2}, \end{array}
$$

where 6.20 follows from the Cauchy–Schwarz Inequality (6.15). Taking square roots of both sides of the inequality above gives the desired inequality.

The proof above shows that the Triangle Inequality is an equality if and only if we have equality in 6.19 and 6.20. Thus we have equality in the Triangle Inequality if and only if

## 6.21

$$
\langle u, v \rangle = \| u \| \| v \|.
$$

If one of u; v is a nonnegative multiple of the other, then 6.21 holds, as you should verify. Conversely, suppose 6.21 holds. Then the condition for equality in the Cauchy–Schwarz Inequality (6.15) implies that one of u; v is a scalar multiple of the other. Clearly 6.21 forces the scalar in question to be nonnegative, as desired. ■

The next result is called the parallelogram equality because of its geometric interpretation: in every parallelogram, the sum of the squares of the lengths of the diagonals equals the sum of the squares of the lengths of the four sides.

![](/images/a615bf4b247a00fa982da2bc8c16b7be32756cc51fcfb39a08270a472b84eace.jpg)  
The parallelogram equality.

## 6.22 Parallelogram Equality

Suppose u; $\nu \in V .$ Then

$$
\left\| u + v \right\| ^ {2} + \left\| u - v \right\| ^ {2} = 2 (\left\| u \right\| ^ {2} + \left\| v \right\| ^ {2}).
$$

Proof We have

$$
\begin{array}{r l} & {\| u + v \| ^ {2} + \| u - v \| ^ {2} = \langle u + v, u + v \rangle + \langle u - v, u - v \rangle} \\ & {\qquad = \| u \| ^ {2} + \| v \| ^ {2} + \langle u, v \rangle + \langle v, u \rangle} \\ & {\qquad + \| u \| ^ {2} + \| v \| ^ {2} - \langle u, v \rangle - \langle v, u \rangle} \\ & {\qquad = 2 (\| u \| ^ {2} + \| v \| ^ {2}),} \end{array}
$$

as desired.

Law professor Richard Friedman presenting a case before the U.S. Supreme Court in 2010:

Mr. Friedman: I think that issue is entirely orthogonal to the issue here because the Commonwealth is acknowledging—

ChiefJustice Roberts: I’m sorry. Entirely what?

Mr. Friedman: Orthogonal. Right angle. Unrelated. Irrelevant.

ChiefJustice Roberts: Oh.

Justice Scalia: What was that adjective? I liked that.

Mr. Friedman: Orthogonal.

ChiefJustice Roberts: Orthogonal.

Mr. Friedman: Right, right.

Justice Scalia: Orthogonal, ooh. (Laughter.)

Justice Kennedy: I knew this case presented us a problem. (Laughter.)

1 Show that the function that takes ${ \big ( } ( x _ { 1 } , x _ { 2 } ) , ( y _ { 1 } , y _ { 2 } ) { \big ) } \in \mathbf { R } ^ { 2 } \times \mathbf { R } ^ { 2 }$ to $\vert x _ { 1 } y _ { 1 } \vert + \vert x _ { 2 } y _ { 2 } \vert$ -is not an inner product on ${ \bf R } ^ { 2 }$

2 Show that the function that takes ${ \big ( } ( x _ { 1 } , x _ { 2 } , x _ { 3 } ) , ( y _ { 1 } , y _ { 2 } , y _ { 3 } ) { \big ) } \in \mathbf { R } ^ { 3 } \times \mathbf { R } ^ { 3 }$ to $x _ { 1 } y _ { 1 } + x _ { 3 } y _ { 3 }$ -is not an inner product on $\mathbf { R } ^ { 3 }$

3 Suppose $\mathbf { F } = \mathbf { R }$ and $V \neq \{ 0 \}$ . Replace the positivity condition (which states that $\langle \nu , \nu \rangle \geq 0$ for all $\nu \in V )$ in the definition of an inner product (6.3) with the condition that $\langle \nu , \nu \rangle > 0$ for some $\nu \in V .$ Show that this change in the definition does not change the set of functions from $V \times V$ to R that are inner products on V.

4 Suppose V is a real inner product space.

(a) Show that $\langle u + \nu , u - \nu \rangle = \| u \| ^ { 2 } - \| \nu \| ^ { 2 }$ for every u; $\nu \in V .$

(b) Show that if $u , \nu \in V$ have the same norm, then $u + \nu$ is orthogonal to $u - \nu .$

(c) Use part (b) to show that the diagonals of a rhombus are perpendicular to each other.

5 Suppose $T \in { \mathcal { L } } ( V )$ is such that $\| T \nu \| \leq \| \nu \|$ for every $\nu \in V .$ Prove that $T - { \sqrt { 2 } } I$ is invertible.

6 Suppose $u , \nu \in V .$ Prove that $\langle u , \nu \rangle = 0$ if and only if

$$
\| u \| \leq \| u + a v \|
$$

for all $a \in \mathbf { F }$

7 Suppose $u , \nu \in V .$ . Prove that $\| a u + b \nu \| = \| b u + a \nu \|$ for all $a , b \in \mathbf { R }$ if and only $\operatorname { i f } \left\| u \right\| = \left\| \nu \right\|$

8 Suppose $u , \nu \in V$ and $\| u \| = \| \nu \| = 1$ and $\langle u , \nu \rangle = 1$ . Prove that $u = \nu ,$

9 Suppose u; $\nu \in V$ and $\| u \| \leq 1$ and $\| \nu \| \leq 1$ . Prove that

$$
\sqrt {1 - \| u \| ^ {2}} \sqrt {1 - \| v \| ^ {2}} \leq 1 - | \langle u, v \rangle |.
$$

10 Find vectors u; $ { \boldsymbol \nu } \in { \mathbf { R } ^ { 2 } }$ such that u is a scalar multiple of .1; 3/, v is orthogonal to .1; 3/, and $( 1 , 2 ) = u + \nu .$

11 Prove that

$$
1 6 \leq (a + b + c + d) \left(\frac {1}{a} + \frac {1}{b} + \frac {1}{c} + \frac {1}{d}\right)
$$

for all positive numbers $a , b , c , d$

12 Prove that

$$
(x _ {1} + \dots + x _ {n}) ^ {2} \leq n (x _ {1} ^ {2} + \dots + x _ {n} ^ {2})
$$

for all positive integers n and all real numbers $x _ { 1 } , \ldots , x _ { n }$

Suppose u; v are nonzero vectors in $\mathbf { R } ^ { 2 }$ . Prove that

$$
\langle u, v \rangle = \| u \| \| v \| \cos \theta ,
$$

where $\theta$ is the angle between u and v (thinking of u and v as arrows with initial point at the origin).

Hint: Draw the triangle formed by u, v, and $u - \nu ;$ then use the law of cosines.

The angle between two vectors (thought of as arrows with initial point at the origin) in ${ \bf R } ^ { 2 }$ or ${ \mathbf { R } } ^ { 3 }$ can be defined geometrically. However, geometry is not as clear in $\mathbf { R } ^ { n }$ for $n > 3$ . Thus the angle between two nonzero vectors x; $y \in \mathbf { R } ^ { n }$ is defined to be

$$
\arccos \frac {\langle x , y \rangle}{\| x \| \| y \|},
$$

where the motivation for this definition comes from the previous exercise. Explain why the Cauchy–Schwarz Inequality is needed to show that this definition makes sense.

## 15 Prove that

$$
\left(\sum_ {j = 1} ^ {n} a _ {j} b _ {j}\right) ^ {2} \leq \left(\sum_ {j = 1} ^ {n} j a _ {j} ^ {2}\right) \left(\sum_ {j = 1} ^ {n} \frac {b _ {j} {} ^ {2}}{j}\right)
$$

for all real numbers $a _ { 1 } , \ldots , a _ { n }$ and $b _ { 1 } , \ldots , b _ { n }$

Suppose u; $\nu \in V$ are such that

$$
\| u \| = 3, \quad \| u + v \| = 4, \quad \| u - v \| = 6.
$$

What number does $\| \nu \|$ equal?

Prove or disprove: there is an inner product on $\mathbf { R } ^ { 2 }$ such that the associated norm is given by

$$
\| (x, y) \| = \max \{x, y \}
$$

for all $( x , y ) \in \mathbf { R } ^ { 2 }$

Suppose $p > 0$ . Prove that there is an inner product on ${ \bf R } ^ { 2 }$ such that the associated norm is given by

$$
\| (x, y) \| = (x ^ {p} + y ^ {p}) ^ {1 / p}
$$

for all $( x , y ) \in \mathbf { R } ^ { 2 }$ if and only if $p = 2$

Suppose V is a real inner product space. Prove that

$$
\langle u, v \rangle = \frac {\| u + v \| ^ {2} - \| u - v \| ^ {2}}{4}
$$

for all $u , \nu \in V .$

Suppose V is a complex inner product space. Prove that

$$
\langle u, v \rangle = \frac {\| u + v \| ^ {2} - \| u - v \| ^ {2} + \| u + i v \| ^ {2} i - \| u - i v \| ^ {2} i}{4}
$$

for all $u , \nu \in V .$

A norm on a vector space U is a function $\parallel \parallel : U \to [ 0 , \infty )$ such that $\| u \| = 0$ if and only if $u \ = \ 0 , \ \| \alpha u \| \ = \ | \alpha | \| u \|$ for all $\boldsymbol { \alpha } \in \mathbb { F }$ and all $u \in U .$ , and $\| u + \nu \| \leq \| u \| + \| \nu \|$ for all $u , \nu \in U .$ Prove that a norm satisfying the parallelogram equality comes from an inner product (in other words, show that if k k is a norm on U satisfying the parallelogram equality, then there is an inner product h ; i on U such that $\| u \| = \langle u , u \rangle ^ { 1 / 2 }$ for all $u \in U )$

Show that the square of an average is less than or equal to the average of the squares. More precisely, show that if $a _ { 1 } , \dotsc , a _ { n } \in \mathbf { R }$ , then the square of the average of $a _ { 1 } , \ldots , a _ { n }$ is less than or equal to the average of ${ a _ { 1 } } ^ { 2 } , \dots , { a _ { n } } ^ { 2 }$

23 Suppose $V _ { 1 } , \ldots , V _ { m }$ are inner product spaces. Show that the equation

$$
\langle (u _ {1}, \dots , u _ {m}), (v _ {1}, \dots , v _ {m}) \rangle = \langle u _ {1}, v _ {1} \rangle + \dots + \langle u _ {m}, v _ {m} \rangle
$$

defines an inner product on $V _ { 1 } \times \cdots \times V _ { m }$

[In the expression above on the right, $\left. u _ { 1 } , \nu _ { 1 } \right.$ denotes the inner product on $V _ { 1 } , \ldots , \left. u _ { m } , \nu _ { m } \right.$ denotes the innerproduct on $V _ { m }$ . Each ofthe spaces $V _ { 1 } , \ldots , V _ { m }$ may have a different inner product, even though the same notation is used here.]

Suppose $S \in { \mathcal { L } } ( V )$ is an injective operator on V. Define $\langle \cdot , \cdot \rangle _ { 1 }$ by

$$
\langle u, v \rangle_ {1} = \langle S u, S v \rangle
$$

for $u , \nu \in V .$ . Show that $\langle \cdot , \cdot \rangle _ { 1 }$ is an inner product on V.

Suppose $S \in { \mathcal { L } } ( V )$ is not injective. Define $\langle \cdot , \cdot \rangle _ { 1 }$ as in the exercise above. Explain why $\langle \cdot , \cdot \rangle _ { 1 }$ is not an inner product on V.

Suppose $f , g$ are differentiable functions from R to $\mathbf { R } ^ { n }$ .

(a) Show that

$$
\langle f (t), g (t) \rangle^ {\prime} = \langle f ^ {\prime} (t), g (t) \rangle + \langle f (t), g ^ {\prime} (t) \rangle .
$$

(b) Suppose $c > 0$ and $\| f ( t ) \| = c$ for every $t \in \textbf { R }$ . Show that $\langle f ^ { \prime } ( t ) , f ( t ) \rangle = 0$ for every $t \in \mathbf { R }$

(c) Interpret the result in part (b) geometrically in terms of the tangent vector to a curve lying on a sphere in $\mathbf { R } ^ { n }$ centered at the origin.

[For the exercise above, afunction $f \colon \mathbf { R }  \mathbf { R } ^ { n }$ is called differentiable if there exist differentiable functions $f _ { 1 } , \ldots , f _ { n }$ from R to R such that $f ( t ) = \left( f _ { 1 } ( t ) , \ldots , f _ { n } ( t ) \right)$ for each $t \in \mathbf { R }$ . Furthermore,for each $t \in \mathbf { R }$ -the derivative $f ^ { \prime } ( t ) \in \mathbf { R } ^ { n }$ is defined by $f ^ { \prime } ( t ) = { \big ( } f _ { 1 } ^ { \prime } ( t ) , \ldots , f _ { n } ^ { \prime } ( t ) { \big ) } .$ ]

Suppose u; v; $w \in V .$ Prove that

$$
\| w - \frac {1}{2} (u + v) \| ^ {2} = \frac {\| w - u \| ^ {2} + \| w - v \| ^ {2}}{2} - \frac {\| u - v \| ^ {2}}{4}.
$$

Suppose C is a subset of V with the property that $u , \nu \in C$ implies ${ \frac { 1 } { 2 } } ( u + \nu ) \in C$ . Let $w \in V .$ Show that there is at most one point in C that is closest to w. In other words, show that there is at most one $u \in C$ such that

$$
\| w - u \| \leq \| w - v \| \quad \text { for   all } v \in C.
$$

Hint: Use the previous exercise.

For u; $\nu \in V ,$ , define $d ( u , \nu ) = \lVert u - \nu \rVert$

(a) Show that d is a metric on V.

(b) Show that if V is finite-dimensional, then d is a complete metric on V (meaning that every Cauchy sequence converges).

(c) Show that every finite-dimensional subspace of V is a closed subset of V (with respect to the metric d).

Fix a positive integer n. The Laplacian $\Delta p$ of a twice differentiable function $p$ on $\mathbf { R } ^ { n }$ is the function on $\mathbf { R } ^ { n }$ defined by

$$
\Delta p = \frac {\partial^ {2} p}{\partial x _ {1} ^ {2}} + \dots + \frac {\partial^ {2} p}{\partial x _ {n} ^ {2}}.
$$

The function $p$ is called harmonic if $\Delta p = 0$

A polynomial on $\mathbf { R } ^ { n }$ is a linear combination of functions of the form ${ x _ { 1 } } ^ { m _ { 1 } } \cdots { x _ { n } } ^ { m _ { n } }$ , where $m _ { 1 } , \ldots , m _ { n }$ are nonnegative integers.

Suppose $q$ is a polynomial on $\mathbf { R } ^ { n }$ . Prove that there exists a harmonic polynomial $p$ on $\mathbf { R } ^ { n }$ such that $p ( x ) = q ( x )$ for every $x \in \mathbf { R } ^ { n }$ with $\| x \| = 1$

[The onlyfact about harmonicfunctions that you needfor this exercise is that if $p$ is a harmonicfunction on $\mathbf { R } ^ { n }$ and $p ( x ) = 0$ for all $x \in \mathbf { R } ^ { n }$ with $\| x \| = 1$ , then $p = 0 . ]$

Hint: A reasonable guess is that the desired harmonic polynomial $p$ is of the form $q + ( 1 - \| x \| ^ { 2 } ) r$ for some polynomial r. Prove that there is a polynomial r on $\mathbf { R } ^ { n }$ such that $q + ( 1 - \| x \| ^ { 2 } ) r$ is harmonic by defining an operator T on a suitable vector space by

$$
T r = \Delta \big ((1 - \| x \| ^ {2}) r \big)
$$

and then showing that $T$ is injective and hence surjective.

Use inner products to prove Apollonius’s Identity: In a triangle with sides of length a, b, and $c _ { i }$ , let d be the length of the line segment from the midpoint of the side of length $c$ to the opposite vertex. Then

$$
a ^ {2} + b ^ {2} = \frac {1}{2} c ^ {2} + 2 d ^ {2}.
$$

![](/images/9bc78f27adeff40b19d08f2cae65f579e51643762eaedccbe08e33e7fcec6798.jpg)

## 6.B Orthonormal Bases

## 6.23 Definition orthonormal

A list of vectors is called orthonormal if each vector in the list has norm 1 and is orthogonal to all the other vectors in the list.

\- In other words, a list $e _ { 1 } , \ldots , e _ { m }$ of vectors in V is orthonormal if

$$
\langle e _ {j}, e _ {k} \rangle = \left\{ \begin{array}{l l} 1 & \text {if j = k ,} \\ 0 & \text {if j\neq k .} \end{array} \right.
$$

## 6.24 Example orthonormal lists

(a) The standard basis in $\mathbf { F } ^ { n }$ is an orthonormal list.

(b) ${ \bigl ( } { \frac { 1 } { \sqrt { 3 } } } , { \frac { 1 } { \sqrt { 3 } } } , { \frac { 1 } { \sqrt { 3 } } } { \bigr ) } , { \bigl ( } { - } { \frac { 1 } { \sqrt { 2 } } } , { \frac { 1 } { \sqrt { 2 } } } , 0 { \bigr ) }$ is an orthonormal list in $\mathbf { F } ^ { 3 }$

(c) $\begin{array} { r l r } {  { \big ( \frac { 1 } { \sqrt { 3 } } , \frac { 1 } { \sqrt { 3 } } , \frac { 1 } { \sqrt { 3 } } \big ) , \big ( - \frac { 1 } { \sqrt { 2 } } , \frac { 1 } { \sqrt { 2 } } , 0 \big ) , \big ( \frac { 1 } { \sqrt { 6 } } , \frac { 1 } { \sqrt { 6 } } , - \frac { 2 } { \sqrt { 6 } } \big ) } } \end{array}$ is an orthonormal list in $\mathbf { F } ^ { 3 }$ .

Orthonormal lists are particularly easy to work with, as illustrated by the next result.

6.25 The norm of an orthonormal linear combination

If $e _ { 1 } , \ldots , e _ { m }$ is an orthonormal list of vectors in V, then

$$
\left\| a _ {1} e _ {1} + \dots + a _ {m} e _ {m} \right\| ^ {2} = | a _ {1} | ^ {2} + \dots + | a _ {m} | ^ {2}
$$

for all $a _ { 1 } , \dotsc , a _ { m } \in \mathbf { F }$ .

Proof Because each $e _ { j }$ has norm 1, this follows easily from repeated applications of the Pythagorean Theorem (6.13). ■

The result above has the following important corollary.

## 6.26 An orthonormal list is linearly independent

Every orthonormal list of vectors is linearly independent.

Proof Suppose $e _ { 1 } , \ldots , e _ { m }$ is an orthonormal list of vectors in V and $a _ { 1 } , \dotsc , a _ { m } \in \mathbf { F }$ are such that

$$
a _ {1} e _ {1} + \dots + a _ {m} e _ {m} = 0.
$$

Then $| a _ { 1 } | ^ { 2 } + \cdots + | a _ { m } | ^ { 2 } = 0 ( { \mathrm { b y ~ } } 6 . 2 5 )$ , which means that all the $\boldsymbol { a } _ { j } ^ { \prime } \mathbf { \dot { s } }$ are 0. Thus $e _ { 1 } , \ldots , e _ { m }$ is linearly independent. ■

## 6.27 Definition orthonormal basis

An orthonormal basis of V is an orthonormal list of vectors in V that is also a basis of V.

For example, the standard basis is an orthonormal basis of $\mathbf { F } ^ { n }$ .

## 6.28 An orthonormal list of the right length is an orthonormal basis

Every orthonormal list of vectors in V with length dim V is an orthonormal basis of V.

Proof By 6.26, any such list must be linearly independent; because it has the right length, it is a basis—see 2.39. ■

6.29 Example Show that

$$
\left(\frac {1}{2}, \frac {1}{2}, \frac {1}{2}, \frac {1}{2}\right), \left(\frac {1}{2}, \frac {1}{2}, - \frac {1}{2}, - \frac {1}{2}\right), \left(\frac {1}{2}, - \frac {1}{2}, - \frac {1}{2}, \frac {1}{2}\right), \left(- \frac {1}{2}, \frac {1}{2}, - \frac {1}{2}, \frac {1}{2}\right)
$$

is an orthonormal basis of $\mathbf { F } ^ { 4 }$ .

Solution We have

$$
\left\| \left(\frac {1}{2}, \frac {1}{2}, \frac {1}{2}, \frac {1}{2}\right) \right\| = \sqrt {\left(\frac {1}{2}\right) ^ {2} + \left(\frac {1}{2}\right) ^ {2} + \left(\frac {1}{2}\right) ^ {2} + \left(\frac {1}{2}\right) ^ {2}} = 1.
$$

Similarly, the other three vectors in the list above also have norm 1.

We have

$$
\left\langle \left(\frac {1}{2}, \frac {1}{2}, \frac {1}{2}, \frac {1}{2}\right), \left(\frac {1}{2}, \frac {1}{2}, - \frac {1}{2}, - \frac {1}{2}\right) \right\rangle = \frac {1}{2} \cdot \frac {1}{2} + \frac {1}{2} \cdot \frac {1}{2} + \frac {1}{2} \cdot (- \frac {1}{2}) + \frac {1}{2} \cdot (- \frac {1}{2}) = 0.
$$

Similarly, the inner product of any two distinct vectors in the list above also equals 0.

Thus the list above is orthonormal. Because we have an orthonormal list of length four in the four-dimensional vector space $\mathbf { F } ^ { 4 }$ , this list is an orthonormal basis of $\mathbf { F } ^ { 4 }$ (by 6.28).

In general, given a basis $e _ { 1 } , \ldots , e _ { n }$ of V and a vector $\nu \in V ,$ we know that there is some choice of scalars $a _ { 1 } , \dotsc , a _ { n } \in \mathbf { F }$ such that

$$
v = a _ {1} e _ {1} + \dots + a _ {n} e _ {n}.
$$

The importance of orthonormal bases stems mainly from the next result.

Computing the numbers $a _ { 1 } , \ldots , a _ { n }$ that satisfy the equation above can be difficult for an arbitrary basis of V. The next result shows, however, that this is easy for an orthonormal basis—just take $a _ { j } = \langle \nu , e _ { j } \rangle$

## 6.30 Writing a vector as linear combination of orthonormal basis

Suppose $e _ { 1 } , \ldots , e _ { n }$ is an orthonormal basis of V and $\nu \in V .$ Then

$$
v = \langle v, e _ {1} \rangle e _ {1} + \dots + \langle v, e _ {n} \rangle e _ {n}
$$

and

$$
\| v \| ^ {2} = | \langle v, e _ {1} \rangle | ^ {2} + \dots + | \langle v, e _ {n} \rangle | ^ {2}.
$$

Proof Because $e _ { 1 } , \ldots , e _ { n }$ is a basis of $V ,$ there exist scalars $a _ { 1 } , \ldots , a _ { n }$ such that

$$
v = a _ {1} e _ {1} + \dots + a _ {n} e _ {n}.
$$

Because $e _ { 1 } , \ldots , e _ { n }$ is orthonormal, taking the inner product of both sides of this equation with $e _ { j }$ gives $\langle \nu , e _ { j } \rangle = a _ { j }$ . Thus the first equation in 6.30 holds.

The second equation in 6.30 follows immediately from the first equation and 6.25. ■

Now that we understand the usefulness of orthonormal bases, how do we go about finding them? For example, does ${ \mathcal { P } } _ { m } ( \mathbf { R } )$ , with inner product given by integration on Œ 1; 1 [see 6.4(c)], have an orthonormal basis? The next result will lead to answers to these questions.

```txt
Danish mathematician Jørgen Gram (1850–1916) and German mathematician Erhard Schmidt (1876–1959) popularized this algorithm that constructs orthonormal lists.
```

The algorithm used in the next proof is called the Gram–Schmidt Procedure. It gives a method for turning a linearly independent list into an orthonormal list with the same span as the original list.

## 6.31 Gram–Schmidt Procedure

Suppose $\nu _ { 1 } , \ldots , \nu _ { m }$ is a linearly independent list of vectors in $V .$ Let $e _ { 1 } = \nu _ { 1 } / \| \nu _ { 1 } \|$ . For $j = 2 , \ldots , m$ , define $e _ { j }$ inductively by

$$
e _ {j} = \frac {v _ {j} - \langle v _ {j} , e _ {1} \rangle e _ {1} - \cdots - \langle v _ {j} , e _ {j - 1} \rangle e _ {j - 1}}{\| v _ {j} - \langle v _ {j} , e _ {1} \rangle e _ {1} - \cdots - \langle v _ {j} , e _ {j - 1} \rangle e _ {j - 1} \|}.
$$

Then $e _ { 1 } , \ldots , e _ { m }$ is an orthonormal list of vectors in V such that

$$
\operatorname{span} (v _ {1}, \dots , v _ {j}) = \operatorname{span} (e _ {1}, \dots , e _ {j})
$$

for $j = 1 , \ldots , m .$

Proof We will show by induction on j that the desired conclusion holds. To get started with $j = 1$ , note that span $( \nu _ { 1 } ) = \operatorname { s p a n } ( e _ { 1 } )$ because $\nu _ { 1 }$ is a positive multiple of $e _ { 1 }$ .

Suppose $1 < j < m$ and we have verified that

## 6.32

$$
\operatorname{span} (v _ {1}, \dots , v _ {j - 1}) = \operatorname{span} (e _ {1}, \dots , e _ {j - 1}).
$$

Note that $\nu _ { j } \notin \operatorname { s p a n } ( \nu _ { 1 } , \dots , \nu _ { j - 1 } )$ (because $\nu _ { 1 } , \ldots , \nu _ { m }$ is linearly independent). Thus $\nu _ { j } \notin \operatorname { s p a n } ( e _ { 1 } , . . . , e _ { j - 1 } )$ . Hence we are not dividing by 0 in the definition of $e _ { j }$ given in 6.31. Dividing a vector by its norm produces a new vector with norm 1; thus $\| e _ { j } \| = 1$

Let $1 \le k < j$ . Then

$$
\begin{array}{r l} & {\langle e _ {j}, e _ {k} \rangle = \left\langle \frac {v _ {j} - \langle v _ {j} , e _ {1} \rangle e _ {1} - \cdots - \langle v _ {j} , e _ {j - 1} \rangle e _ {j - 1}}{\| v _ {j} - \langle v _ {j} , e _ {1} \rangle e _ {1} - \cdots - \langle v _ {j} , e _ {j - 1} \rangle e _ {j - 1} \|}, e _ {k} \right\rangle} \\ & {\qquad = \frac {\langle v _ {j} , e _ {k} \rangle - \langle v _ {j} , e _ {k} \rangle}{\| v _ {j} - \langle v _ {j} , e _ {1} \rangle e _ {1} - \cdots - \langle v _ {j} , e _ {j - 1} \rangle e _ {j - 1} \|}} \\ & {\qquad = 0.} \end{array}
$$

Thus $e _ { 1 } , \ldots , e _ { j }$ is an orthonormal list.

From the definition of $e _ { j }$ given in 6.31, we see that $\nu _ { j } \in \operatorname { s p a n } ( e _ { 1 } , . . . , e _ { j } )$ Combining this information with 6.32 shows that

$$
\operatorname{span} \left(v _ {1}, \dots , v _ {j}\right) \subset \operatorname{span} \left(e _ {1}, \dots , e _ {j}\right).
$$

Both lists above are linearly independent (the $\nu \mathbf { \bar { s } }$ by hypothesis, the $e \mathrm { { : } } \mathrm { { s } }$ by orthonormality and 6.26). Thus both subspaces above have dimension $j$ , and hence they are equal, completing the proof.

6.33 Example Find an orthonormal basis of ${ \mathcal { P } } _ { 2 } ( \mathbf { R } )$ , where the inner product is given by $\begin{array} { r } { \langle p , q \rangle = \int _ { - 1 } ^ { 1 } p ( x ) q ( x ) d x } \end{array}$

Solution We will apply the Gram–Schmidt Procedure (6.31) to the basis $1 , x , x ^ { 2 }$

To get started, with this inner product we have

$$
\| 1 \| ^ {2} = \int_ {- 1} ^ {1} 1 ^ {2} d x = 2.
$$

Thus $\| 1 \| = { \sqrt { 2 } }$ , and hence $e _ { 1 } = { \sqrt { \frac { 1 } { 2 } } } ,$

Now the numerator in the expression for $e _ { 2 }$ is

$$
x - \langle x, e _ {1} \rangle e _ {1} = x - \left(\int_ {- 1} ^ {1} x \sqrt {\frac {1}{2}} d x\right) \sqrt {\frac {1}{2}} = x.
$$

We have

$$
\| x \| ^ {2} = \int_ {- 1} ^ {1} x ^ {2} d x = \frac {2}{3}.
$$

Thus $\left\| x \right\| = { \sqrt { \frac { 2 } { 3 } } }$ , and hence $e _ { 2 } = { \sqrt { \frac { 3 } { 2 } } } x$

Now the numerator in the expression for $e _ { 3 }$ is

$$
\begin{array}{l} x ^ {2} - \langle x ^ {2}, e _ {1} \rangle e _ {1} - \langle x ^ {2}, e _ {2} \rangle e _ {2} \\ = x ^ {2} - \left(\int_ {- 1} ^ {1} x ^ {2} \sqrt {\frac {1}{2}} d x\right) \sqrt {\frac {1}{2}} - \left(\int_ {- 1} ^ {1} x ^ {2} \sqrt {\frac {3}{2}} x d x\right) \sqrt {\frac {3}{2}} x \\ = x ^ {2} - \frac {1}{3}. \end{array}
$$

We have

$$
\| x ^ {2} - \frac {1}{3} \| ^ {2} = \int_ {- 1} ^ {1} \left(x ^ {4} - \frac {2}{3} x ^ {2} + \frac {1}{9}\right) d x = \frac {8}{4 5}.
$$

Thus $\textstyle \| x ^ { 2 } - { \frac { 1 } { 3 } } \| = { \sqrt { \frac { 8 } { 4 5 } } }$ , and hence $e _ { 3 } = { \sqrt { \frac { 4 5 } { 8 } } } ( x ^ { 2 } - { \textstyle { \frac { 1 } { 3 } } } )$

Thus

$$
\sqrt {\frac {1}{2}}, \sqrt {\frac {3}{2}} x, \sqrt {\frac {4 5}{8}} \left(x ^ {2} - \frac {1}{3}\right)
$$

is an orthonormal list of length 3 in ${ \mathcal { P } } _ { 2 } ( \mathbf { R } )$ . Hence this orthonormal list is an orthonormal basis of $\mathcal { P } _ { 2 } ( \mathbf { R } )$ by 6.28.

Now we can answer the question about the existence of orthonormal bases.

## 6.34 Existence of orthonormal basis

Every finite-dimensional inner product space has an orthonormal basis.

Proof Suppose V is finite-dimensional. Choose a basis of V. Apply the Gram–Schmidt Procedure (6.31) to it, producing an orthonormal list with length dim V. By 6.28, this orthonormal list is an orthonormal basis of V.

Sometimes we need to know not only that an orthonormal basis exists, but also that every orthonormal list can be extended to an orthonormal basis. In the next corollary, the Gram–Schmidt Procedure shows that such an extension is always possible.

## 6.35 Orthonormal list extends to orthonormal basis

Suppose V is finite-dimensional. Then every orthonormal list of vectors in V can be extended to an orthonormal basis of V.

Proof Suppose $e _ { 1 } , \ldots , e _ { m }$ is an orthonormal list of vectors in V. Then $e _ { 1 } , \ldots , e _ { m }$ is linearly independent (by 6.26). Hence this list can be extended to a basis $e _ { 1 } , \ldots , e _ { m } , \nu _ { 1 } , \ldots , \nu _ { n }$ of V (see 2.33). Now apply the Gram–Schmidt Procedure (6.31) to $e _ { 1 } , \ldots , e _ { m } , \nu _ { 1 } , \ldots , \nu _ { n }$ , producing an orthonormal list

## 6.36

$$
e _ {1}, \ldots , e _ {m}, f _ {1}, \ldots , f _ {n};
$$

here the formula given by the Gram–Schmidt Procedure leaves the first m vectors unchanged because they are already orthonormal. The list above is an orthonormal basis of V by 6.28.

Recall that a matrix is called upper triangular if all entries below the diagonal equal 0. In other words, an upper-triangular matrix looks like this:

$$
\left( \begin{array}{c c c} * & & * \\ & \ddots & \\ 0 & & * \end{array} \right),
$$

where the 0 in the matrix above indicates that all entries below the diagonal equal 0, and asterisks are used to denote entries on and above the diagonal.

In the last chapter we showed that if V is a finite-dimensional complex vector space, then for each operator on V there is a basis with respect to which the matrix of the operator is upper triangular (see 5.27). Now that we are dealing with inner product spaces, we would like to know whether there exists an orthonormal basis with respect to which we have an upper-triangular matrix.

The next result shows that the existence of a basis with respect to which T has an upper-triangular matrix implies the existence of an orthonormal basis with this property. This result is true on both real and complex vector spaces (although on a real vector space, the hypothesis holds only for some operators).

## 6.37 Upper-triangular matrix with respect to orthonormal basis

Suppose $T \in { \mathcal { L } } ( V )$ . If T has an upper-triangular matrix with respect to some basis of V, then T has an upper-triangular matrix with respect to some orthonormal basis of V.

Proof Suppose T has an upper-triangular matrix with respect to some basis $\nu _ { 1 } , \ldots , \nu _ { n }$ of V. Thus span $( \nu _ { 1 } , \ldots , \nu _ { j } )$ is invariant under T for each $j =$ $1 , \ldots , n$ (see 5.26).

Apply the Gram–Schmidt Procedure to $\nu _ { 1 } , \ldots , \nu _ { n }$ , producing an orthonormal basis $e _ { 1 } , \ldots , e _ { n }$ of V. Because

$$
\operatorname{span} (e _ {1}, \dots , e _ {j}) = \operatorname{span} (v _ {1}, \dots , v _ {j})
$$

for each j (see 6.31), we conclude that span $( e _ { 1 } , \dots , e _ { j } )$ is invariant under T for each $j = 1 , \dotsc , n$ . Thus, by 5.26, T has an upper-triangular matrix with respect to the orthonormal basis $e _ { 1 } , \ldots , e _ { n }$ ■

German mathematician Issai Schur (1875–1941) published the first proofofthe next result in 1909.

The next result is an important application of the result above.

## 6.38 Schur’s Theorem

Suppose V is a finite-dimensional complex vector space and $T \in { \mathcal { L } } ( V )$ Then T has an upper-triangular matrix with respect to some orthonormal basis of V.

Proof Recall that T has an upper-triangular matrix with respect to some basis of V (see 5.27). Now apply 6.37. ■

## Linear Functionals on Inner Product Spaces

Because linear maps into the scalar field F play a special role, we defined a special name for them in Section 3.F. That definition is repeated below in case you skipped Section 3.F.

## 6.39 Definition linearfunctional

A linearfunctional on V is a linear map from V to F. In other words, a linear functional is an element of $\mathcal { L } ( V , \mathbf { F } )$

6.40 Example The function $\varphi : \mathbf { F } ^ { 3 }  \mathbf { F }$ defined by

$$
\varphi (z _ {1}, z _ {2}, z _ {3}) = 2 z _ {1} - 5 z _ {2} + z _ {3}
$$

is a linear functional on $\mathbf { F } ^ { 3 }$ . We could write this linear functional in the form

$$
\varphi (z) = \langle z, u \rangle
$$

for every $z \in \mathbf { F } ^ { 3 }$ , where $u = ( 2 , - 5 , 1 )$

6.41 Example The function $\varphi \colon { \mathcal { P } } _ { 2 } ( \mathbf { R } )  \mathbf { R }$ defined by

$$
\varphi (p) = \int_ {- 1} ^ {1} p (t) (\cos (\pi t)) d t
$$

is a linear functional on $\mathcal { P } _ { 2 } ( \mathbf { R } )$ (here the inner product on $\mathcal { P } _ { 2 } ( \mathbf { R } )$ is multiplication followed by integration on Œ 1; 1; see 6.33). It is not obvious that there exists $u \in \mathscr { P } _ { 2 } ( \mathbf { R } )$ such that

$$
\varphi (p) = \langle p, u \rangle
$$

for every $p \in \mathcal { P } _ { 2 } ( \mathbf { R } )$ [we cannot take $u ( t ) = \cos ( \pi t )$ because that function is not an element of $\mathcal { P } _ { 2 } ( \mathbf { R } ) ]$

If $u \in V ,$ then the map that sends v to $\langle \nu , u \rangle$ is a linear functional on $V .$ The next result shows that every linear functional on V is of this form. Example 6.41 above illustrates the power of the next result because for the linear functional in that example, there is no obvious candidate for u.

The next result is named in honor of Hungarian mathematician Frigyes Riesz (1880–1956), who proved several results early in the twentieth century that look very much like the result below.

## 6.42 Riesz Representation Theorem

Suppose V is finite-dimensional and $\varphi$ is a linear functional on V. Then there is a unique vector $u \in V$ such that

$$
\varphi (v) = \langle v, u \rangle
$$

for every $\nu \in V .$

Proof First we show there exists a vector $u \in V$ such that $\varphi ( \nu ) = \langle \nu , u \rangle$ for every $\nu \in V .$ Let $e _ { 1 } , \ldots , e _ { n }$ be an orthonormal basis of V. Then

$$
\begin{array}{r l} \varphi (v) & = \varphi (\langle v, e _ {1} \rangle e _ {1} + \dots + \langle v, e _ {n} \rangle e _ {n}) \\ & = \langle v, e _ {1} \rangle \varphi (e _ {1}) + \dots + \langle v, e _ {n} \rangle \varphi (e _ {n}) \\ & = \langle v, \overline {{\varphi (e _ {1})}} e _ {1} + \dots + \overline {{\varphi (e _ {n})}} e _ {n} \rangle \end{array}
$$

for every $\nu \in V ,$ where the first equality comes from 6.30. Thus setting

6.43

$$
u = \overline {{\varphi (e _ {1})}} e _ {1} + \dots + \overline {{\varphi (e _ {n})}} e _ {n},
$$

we have $\varphi ( \nu ) = \langle \nu , u \rangle$ for every $\nu \in V ,$ , as desired.

Now we prove that only one vector $u ~ \in ~ V$ has the desired behavior. Suppose $u _ { 1 } , u _ { 2 } \in V$ are such that

$$
\varphi (v) = \langle v, u _ {1} \rangle = \langle v, u _ {2} \rangle
$$

for every $\nu \in V .$ Then

$$
0 = \langle v, u _ {1} \rangle - \langle v, u _ {2} \rangle = \langle v, u _ {1} - u _ {2} \rangle
$$

for every $\nu \in V .$ Taking $\nu = u _ { 1 } - u _ { 2 }$ shows that $u _ { 1 } - u _ { 2 } = 0$ . In other words, $u _ { 1 } = u _ { 2 }$ , completing the proof of the uniqueness part of the result. ■

6.44 Example Find $u \in \mathscr { P } _ { 2 } ( \mathbf { R } )$ such that

$$
\int_ {- 1} ^ {1} p (t) (\cos (\pi t)) d t = \int_ {- 1} ^ {1} p (t) u (t) d t
$$

for every $p \in \mathcal { P } _ { 2 } ( \mathbf { R } )$

Solution Let $\begin{array} { r } { \varphi ( p ) = \int _ { - 1 } ^ { 1 } p ( t ) \big ( \cos ( \pi t ) \big ) \ d t } \end{array}$ dt. Applying formula 6.43 from R - the proof above, and using the orthonormal basis from Example 6.33, we have

$$
\begin{array}{l} u (x) = \Big (\int_ {- 1} ^ {1} \sqrt {\frac {1}{2}} \big (\cos (\pi t) \big)   d t \Big) \sqrt {\frac {1}{2}} + \Big (\int_ {- 1} ^ {1} \sqrt {\frac {3}{2}} t \big (\cos (\pi t) \big)   d t \Big) \sqrt {\frac {3}{2}} x \\ \qquad + \Big (\int_ {- 1} ^ {1} \sqrt {\frac {4 5}{8}} \big (t ^ {2} - \frac {1}{3} \big) \big (\cos (\pi t) \big)   d t \Big) \sqrt {\frac {4 5}{8}} \big (x ^ {2} - \frac {1}{3} \big). \end{array}
$$

A bit of calculus shows that

$$
u (x) = - \frac {4 5}{2 \pi^ {2}} \bigl (x ^ {2} - \frac {1}{3} \bigr).
$$

Suppose V is finite-dimensional and $\varphi$ a linear functional on V. Then 6.43 gives a formula for the vector u that satisfies $\varphi ( \nu ) = \langle \nu , u \rangle$ for all $\nu \in V .$ Specifically, we have

$$
u = \overline {{\varphi (e _ {1})}} e _ {1} + \dots + \overline {{\varphi (e _ {n})}} e _ {n}.
$$

The right side of the equation above seems to depend on the orthonormal basis $e _ { 1 } , \ldots , e _ { n }$ as well as on $\varphi$ . However, 6.42 tells us that u is uniquely determined by $\varphi$ . Thus the right side of the equation above is the same regardless of which orthonormal basis $e _ { 1 } , \ldots , e _ { n }$ of $V$ is chosen.

## EXERCISES 6.B

1 (a) Suppose $\theta \in \textbf { R }$ . Show that $( \cos \theta , \sin \theta ) , ( - \sin \theta , \cos \theta )$ and .cos ; sin $\theta ) , ( \sin \theta , - \cos \theta )$ are orthonormal bases of ${ \bf R } ^ { 2 }$

(b) Show that each orthonormal basis of ${ \bf R } ^ { 2 }$ is of the form given by one of the two possibilities of part (a).

2 Suppose $e _ { 1 } , \ldots , e _ { m }$ is an orthonormal list of vectors in V. Let $\nu \in V .$ Prove that

$$
\left\| v \right\| ^ {2} = | \langle v, e _ {1} \rangle | ^ {2} + \dots + | \langle v, e _ {m} \rangle | ^ {2}
$$

if and only if $\nu \in \operatorname { s p a n } ( e _ { 1 } , \ldots , e _ { m } )$

3 Suppose $T \in \mathcal { L } ( { \bf R } ^ { 3 } )$ has an upper-triangular matrix with respect to the basis $( 1 , 0 , 0 ) , ( 1 , 1 , 1 ) , ( 1 , 1 , 2 )$ . Find an orthonormal basis of ${ \mathbf { R } } ^ { 3 }$ (use the usual inner product on $\mathbf { R } ^ { 3 } )$ with respect to which $T$ has an upper-triangular matrix.

4 Suppose n is a positive integer. Prove that

$$
\frac {1}{\sqrt {2 \pi}}, \frac {\cos x}{\sqrt {\pi}}, \frac {\cos 2 x}{\sqrt {\pi}}, \dots , \frac {\cos n x}{\sqrt {\pi}}, \frac {\sin x}{\sqrt {\pi}}, \frac {\sin 2 x}{\sqrt {\pi}}, \dots , \frac {\sin n x}{\sqrt {\pi}}
$$

is an orthonormal list of vectors in $C \left[ - \pi , \pi \right]$ , the vector space of continuous real-valued functions on $[ - \pi , \pi ]$ with inner product

$$
\langle f, g \rangle = \int_ {- \pi} ^ {\pi} f (x) g (x) d x.
$$

[The orthonormal list above is often usedfor modeling periodic phenomena such as tides.]

On ${ \mathcal { P } } _ { 2 } ( \mathbf { R } )$ , consider the inner product given by

$$
\langle p, q \rangle = \int_ {0} ^ {1} p (x) q (x) d x.
$$

Apply the Gram–Schmidt Procedure to the basis 1; $x , x ^ { 2 }$ to produce an orthonormal basis of $\mathcal { P } _ { 2 } ( \mathbf { R } )$

Find an orthonormal basis of ${ \mathcal { P } } _ { 2 } ( \mathbf { R } )$ (with inner product as in Exercise 5) such that the differentiation operator (the operator that takes p to $p ^ { \prime } )$ on ${ \mathcal { P } } _ { 2 } ( \mathbf { R } )$ has an upper-triangular matrix with respect to this basis.

Find a polynomial $q \in \mathcal { P } _ { 2 } ( { \bf R } )$ such that

$$
p \left(\frac {1}{2}\right) = \int_ {0} ^ {1} p (x) q (x) d x
$$

for every $p \in \mathcal { P } _ { 2 } ( \mathbf { R } )$

8 Find a polynomial $q \in \mathcal { P } _ { 2 } ( { \bf R } )$ such that

$$
\int_ {0} ^ {1} p (x) (\cos \pi x) d x = \int_ {0} ^ {1} p (x) q (x) d x
$$

for every $p \in \mathcal { P } _ { 2 } ( \mathbf { R } )$

9 What happens if the Gram–Schmidt Procedure is applied to a list of vectors that is not linearly independent?

Suppose V is a real inner product space and $\nu _ { 1 } , \ldots , \nu _ { m }$ is a linearly independent list of vectors in V. Prove that there exist exactly $2 ^ { m }$ orthonormal lists $e _ { 1 } , \ldots , e _ { m }$ of vectors in V such that

$$
\operatorname{span} (v _ {1}, \dots , v _ {j}) = \operatorname{span} (e _ {1}, \dots , e _ {j})
$$

for all $j \in \{ 1 , \dotsc , m \}$

Suppose $\langle \cdot , \cdot \rangle _ { 1 }$ and $\langle \cdot , \cdot \rangle _ { 2 }$ are inner products on V such that $\left. \nu , w \right. _ { 1 } = 0$ if and only if $\langle \nu , w \rangle _ { 2 } = 0$ . Prove that there is a positive number c such that $\langle \nu , w \rangle _ { 1 } = c \langle \nu , w \rangle _ { 2 }$ for every $\nu , w \in V .$

Suppose V is finite-dimensional and $\langle \cdot , \cdot \rangle _ { 1 } , \langle \cdot , \cdot \rangle _ { 2 }$ are inner products on V with corresponding norms $\| \cdot \| _ { 1 }$ and $\| \cdot \| _ { 2 }$ . Prove that there exists a positive number c such that

$$
\| v \| _ {1} \leq c \| v \| _ {2}
$$

for every $\nu \in V .$

Suppose $\nu _ { 1 } , \ldots , \nu _ { m }$ is a linearly independent list in V. Show that there exists $w \in V$ such that $\langle w , \nu _ { j } \rangle > 0$ for all $j \in \{ 1 , \dotsc , m \}$

Suppose $e _ { 1 } , \ldots , e _ { n }$ is an orthonormal basis of V and $\nu _ { 1 } , \ldots , \nu _ { n }$ are vectors in V such that

$$
\left\| e _ {j} - v _ {j} \right\| <   \frac {1}{\sqrt {n}}
$$

for each j . Prove that $\nu _ { 1 } , \ldots , \nu _ { n }$ is a basis of $V .$

Suppose $C _ { \mathbf { R } } ( [ - 1 , 1 ] )$ is the vector space of continuous real-valued functions on the interval $[ - 1 , 1 ]$ with inner product given by

$$
\langle f, g \rangle = \int_ {- 1} ^ {1} f (x) g (x) d x
$$

for $f , g \in C _ { \mathbf { R } } ( [ - 1 , 1 ] )$ . Let $\varphi$ be the linear functional on $C _ { \mathbf { R } } ( [ - 1 , 1 ] )$ defined by $\varphi ( f ) = f ( 0 )$ . Show that there does not exist $g \in C _ { \mathbf { R } } ( [ - 1 , 1 ] )$ such that

$$
\varphi (f) = \langle f, g \rangle
$$

for every $f \in C _ { \mathbf { R } } ( [ - 1 , 1 ] )$

[The exercise above shows that the Riesz Representation Theorem $_ { ( 6 . 4 2 ) }$ does not hold on infinite-dimensional vector spaces without additional hypotheses on V and '.]

Suppose $\mathbf { F } = \mathbf { C } , V$ is finite-dimensional, $T \in { \mathcal { L } } ( V )$ , all the eigenvalues of $T$ have absolute value less than 1, and $\epsilon > 0$ . Prove that there exists a positive integer m such that $\| T ^ { m } \nu \| \leq \epsilon \| \nu \|$ for every $\nu \in V .$

17 For $u \in V ,$ let ˆu denote the linear functional on V defined by

$$
(\Phi u) (v) = \langle v, u \rangle
$$

for $\nu \in V .$

(a) Show that if F R, then ˆ is a linear map from V to $V ^ { \prime } .$ (Recall from Section 3.F that $V ^ { \prime } = \mathcal { L } ( V , \mathbf { F } )$ and that $V ^ { \prime }$ is called the dual space of V.)

(b) Show that if F <sub>D</sub> C and $V \neq \{ 0 \}$ , then ˆ is not a linear map.

(c) Show that ˆ is injective.

(d) Suppose $\mathbf { F } = \mathbf { R }$ and V is finite-dimensional. Use parts (a) and (c) and a dimension-counting argument (but without using 6.42) to show that ˆ is an isomorphism from V onto $V ^ { \prime } .$

[Part (d) gives an alternative proofofthe Riesz Representation Theorem (6.42) when $\mathbf { F } = \mathbf { R }$ . Part (d) also gives a natural isomorphism (meaning that it does not depend on a choice ofbasis)from afinite-dimensional real inner product space onto its dual space.]

## 6.C Orthogonal Complements and Minimization Problems

## Orthogonal Complements

## 6.45 Definition orthogonal complement, $U ^ { \perp }$

If U is a subset of V, then the orthogonal complement of U, denoted $U ^ { \perp }$ is the set of all vectors in V that are orthogonal to every vector in U:

$$
U ^ {\perp} = \{v \in V: \langle v, u \rangle = 0 \text {   for   every   } u \in U \}.
$$

For example, if U is a line in $\mathbf { R } ^ { 3 }$ , then $U ^ { \perp }$ is the plane containing the origin that is perpendicular to U. If U is a plane in ${ \mathbf { R } } ^ { 3 }$ , then $U ^ { \perp }$ is the line containing the origin that is perpendicular to U.

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
6.46 Basic properties of orthogonal complement
(a) If U is a subset of V, then  $U^{\perp}$  is a subspace of V.
(b)  $\{0\}^{\perp}=V.$ 
(c)  $V^{\perp}=\{0\}.$ 
(d) If U is a subset of V, then  $U\cap U^{\perp}\subset\{0\}.$ 
(e) If U and W are subsets of V and  $U\subset W$ , then  $W^{\perp}\subset U^{\perp}$ .
</div>

Proof

(a) Suppose U is a subset of V. Then $\langle 0 , u \rangle = 0$ for every $u \in U$ ; thus $0 \in U ^ { \perp }$

Suppose v; $w \in U ^ { \perp }$ . If $u \in U ,$ then

$$
\langle v + w, u \rangle = \langle v, u \rangle + \langle w, u \rangle = 0 + 0 = 0.
$$

Thus $\nu + w \in U ^ { \perp }$ . In other words, $U ^ { \perp }$ is closed under addition.

Similarly, suppose $\lambda \in \mathbf { F }$ and $\nu \in U ^ { \perp }$ . If $u \in U ,$ , then

$$
\langle \lambda v, u \rangle = \lambda \langle v, u \rangle = \lambda \cdot 0 = 0.
$$

Thus $\lambda \nu \in U ^ { \perp }$ . In other words, $U ^ { \perp }$ is closed under scalar multiplication. Thus $U ^ { \perp }$ is a subspace of V.

(b) Suppose $\nu \in V .$ Then $\left. \nu , 0 \right. = 0$ , which implies that $\nu \in \{ 0 \} ^ { \perp }$ . Thus $\{ 0 \} ^ { \perp } = V .$

(c) Suppose $\nu \in V ^ { \perp }$ . Then $\langle \nu , \nu \rangle = 0$ , which implies that $\nu = 0$ . Thus $V ^ { \perp } = \{ 0 \}$

(d) Suppose U is a subset of V and $\nu \in U \cap U ^ { \perp }$ . Then $\langle \nu , \nu \rangle = 0$ , which implies that $\nu = 0$ . Thus $U \cap U ^ { \bot } \subset \{ 0 \}$

(e) Suppose U and W are subsets of V and $U \subset W .$ Suppose $\nu \in W ^ { \perp }$ Then $\langle \nu , u \rangle = 0$ for every $u \in W ,$ , which implies that $\langle \nu , u \rangle = 0$ for every $u \in U .$ Hence $\nu \in U ^ { \perp }$ . Thus $W ^ { \perp } \subset U ^ { \perp }$ 厂

Recall that if U; W are subspaces of V, then V is the direct sum of U and W (written $V = U \oplus W )$ if each element of V can be written in exactly one way as a vector in U plus a vector in W (see 1.40).

The next result shows that every finite-dimensional subspace of V leads to a natural direct sum decomposition of V.

## 6.47 Direct sum of a subspace and its orthogonal complement

Suppose U is a finite-dimensional subspace of V. Then

$$
V = U \oplus U ^ {\perp}.
$$

Proof First we will show that

6.48

$$
V = U + U ^ {\perp}.
$$

To do this, suppose $\nu \in V .$ Let $e _ { 1 } , \ldots , e _ { m }$ be an orthonormal basis of U. Obviously

$$
v = \underbrace {\langle v , e _ {1} \rangle e _ {1} + \cdots + \langle v , e _ {m} \rangle e _ {m}} _ {u} + \underbrace {v - \langle v , e _ {1} \rangle e _ {1} - \cdots - \langle v , e _ {m} \rangle e _ {m}} _ {w}.
$$

Let u and w be defined as in the equation above. Clearly $u \in U .$ . Because $e _ { 1 } , \ldots , e _ { m }$ is an orthonormal list, for each $j = 1 , \dots$ ; m we have

$$
\begin{array}{c} \langle w, e _ {j} \rangle = \langle v, e _ {j} \rangle - \langle v, e _ {j} \rangle \\ = 0. \end{array}
$$

Thus w is orthogonal to every vector in span $( e _ { 1 } , \ldots , e _ { m } )$ . In other words, $w \in U ^ { \perp }$ . Thus we have written $\nu = u + w .$ , where $u \in U$ and $w \in U ^ { \perp }$ completing the proof of 6.48.

From 6.46(d), we know that $U \cap U ^ { \bot } = \{ 0 \}$ . Along with 6.48, this implies that $V = U \oplus U ^ { \perp }$ (see 1.45).

Now we can see how to compute dim $U ^ { \perp }$ from dim U.

## 6.50 Dimension of the orthogonal complement

Suppose V is finite-dimensional and U is a subspace of V. Then

$$
\dim U ^ {\perp} = \dim V - \dim U.
$$

Proof The formula for dim $U ^ { \perp }$ follows immediately from 6.47 and 3.78.

The next result is an important consequence of 6.47.

## 6.51 The orthogonal complement of the orthogonal complement

Suppose U is a finite-dimensional subspace of V. Then

$$
U = (U ^ {\perp}) ^ {\perp}.
$$

Proof First we will show that

## 6.52

$$
U \subset (U ^ {\perp}) ^ {\perp}.
$$

To do this, suppose $u \in U .$ Then $\langle u , \nu \rangle = 0$ for every $\nu \in U ^ { \perp }$ (by the definition of $U ^ { \perp } )$ . Because u is orthogonal to every vector in $U ^ { \perp }$ , we have $u \in ( U ^ { \perp } ) ^ { \perp }$ , completing the proof of 6.52.

To prove the inclusion in the other direction, suppose $\nu \in ( U ^ { \perp } ) ^ { \perp }$ . By 6.47, we can write $\nu = u + w .$ , where $u \in U$ and w $\in \ U ^ { \perp }$ . We have $\nu - u = w \in U ^ { \perp }$ . Because $\nu \in ( U ^ { \perp } ) ^ { \perp }$ and $u \in ( U ^ { \perp } ) ^ { \perp }$ (from 6.52), we have $\nu - u \in ( U ^ { \perp } ) ^ { \perp }$ . Thus $\nu - u \in U ^ { \perp } \cap ( U ^ { \perp } ) ^ { \perp }$ , which implies that $\nu - u$ is orthogonal to itself, which implies that $\nu - u = 0$ , which implies that $\nu = u$ , which implies that $\nu \in U$ . Thus $( U ^ { \bot } ) ^ { \bot } \subset U ,$ , which along with 6.52 completes the proof.

We now define an operator ${ \mathcal { P } } _ { U }$ for each finite-dimensional subspace of V.

## 6.53 Definition orthogonalprojection, $P _ { U }$

Suppose U is a finite-dimensional subspace of V. The orthogonal projection of V onto U is the operator $P U \in { \mathcal { L } } ( V )$ defined as follows: For $\nu \in V ,$ write $\nu = u + w$ , where $u \in U$ and $w \in U ^ { \perp }$ . Then $P _ { U } \nu = u$

The direct sum decomposition $V = U \oplus U ^ { \perp }$ given by 6.47 shows that each $\nu \in V$ can be uniquely written in the form $\nu = u + w$ with $u \in U$ and $w \in U ^ { \perp }$ . Thus $P _ { U } \nu$ is well defined.

6.54 Example Suppose $x \in V$ with $x \neq 0$ and $U = \operatorname { s p a n } ( x )$ . Show that

$$
P _ {U} v = \frac {\langle v , x \rangle}{\| x \| ^ {2}} x
$$

for every $\nu \in V .$

Solution Suppose $\nu \in V .$ Then

$$
v = \frac {\langle v , x \rangle}{\| x \| ^ {2}} x + \Big (v - \frac {\langle v , x \rangle}{\| x \| ^ {2}} x \Big),
$$

where the first term on the right is in span.x/ (and thus in U) and the second term on the right is orthogonal to x (and thus is in $U ^ { \perp } )$ . Thus $P _ { U } \nu$ equals the first term on the right, as desired.

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
6.55 Properties of the orthogonal projection  $P_{U}$ 

Suppose U is a finite-dimensional subspace of V and  $v \in V$ . Then

(a)  $P_{U} \in \mathcal{L}(V)$ ;

(b)  $P_{U}u = u$  for every  $u \in U$ ;

(c)  $P_{U}w = 0$  for every  $w \in U^{\perp}$ ;

(d) range  $P_{U} = U$ ;

(e) null  $P_{U} = U^{\perp}$ ;

(f)  $v - P_{U}v \in U^{\perp}$ ;

(g)  $P_{U}^{2} = P_{U}$ ;

(h)  $\|P_{U}v\| \leq \|v\|$ ;

(i) for every orthonormal basis  $e_{1}, \ldots, e_{m}$  of U,

 $P_{U}v = \langle v, e_{1} \rangle e_{1} + \cdots + \langle v, e_{m} \rangle e_{m}$ .
</div>

Proof

(a) To show that $P _ { U }$ is a linear map on V, suppose $\nu _ { 1 } , \nu _ { 2 } \in V .$ Write

$$
v _ {1} = u _ {1} + w _ {1} \quad \text { and } \quad v _ {2} = u _ {2} + w _ {2}
$$

with $u _ { 1 } , u _ { 2 } \in U$ and $w _ { 1 } , w _ { 2 } \in U ^ { \perp }$ . Thus $P _ { U } \nu _ { 1 } = u _ { 1 }$ and $P _ { U } \nu _ { 2 } = u _ { 2 }$ Now

$$
v _ {1} + v _ {2} = (u _ {1} + u _ {2}) + (w _ {1} + w _ {2}),
$$

where $u _ { 1 } + u _ { 2 } \in U$ and $w _ { 1 } + w _ { 2 } \in U ^ { \perp }$ . Thus

$$
P _ {U} (v _ {1} + v _ {2}) = u _ {1} + u _ {2} = P _ {U} v _ {1} + P _ {U} v _ {2}.
$$

Similarly, suppose $\lambda \in \mathbf { F }$ . The equation $\nu = u + w$ with $u \in U$ and $w \in U ^ { \perp }$ implies that $\lambda \nu = \lambda u + \lambda w$ with $\lambda u \in U$ and $\lambda w \in U ^ { \perp }$ Thus $P _ { U } ( \lambda \nu ) = \lambda u = \lambda P _ { U } \nu .$

Hence $P _ { U }$ is a linear map from V to V.

(b) Suppose $u \in U .$ . We can write $u = u + 0$ , where $u \in U$ and $0 \in U ^ { \perp }$ Thus $P _ { U } u = u$

(c) Suppose $w \in U ^ { \perp }$ . We can write $w = 0 + w$ , where $0 \in U$ and $w \in U ^ { \perp }$ Thus $P _ { U } w = 0 .$

(d) The definition of $P _ { U }$ implies that range $P _ { U } \subset U .$ . Part (b) implies that $U \subset { \mathrm { r a n g e } } P { U } .$ Thus range $P _ { U } = U .$

(e) Part (c) implies that $U ^ { \perp } \subset \mathrm { n u l l } \ : P _ { U } .$ To prove the inclusion in the other direction, note that if v null $P _ { U }$ then the decomposition given by $6 . 4 7$ must be $\nu = 0 + \nu ,$ , where $0 \in U$ and $\nu \in U ^ { \perp }$ . Thus null $P _ { U } \subset U ^ { \perp }$

(f) If $\nu = u + w$ with $u \in U$ and $w \in U ^ { \perp }$ , then

$$
v - P _ {U} v = v - u = w \in U ^ {\perp}.
$$

(g) $\operatorname { I f } \nu = u + w$ with $u \in U$ and $w \in U ^ { \perp }$ , then

$$
(P _ {U} ^ {2}) v = P _ {U} (P _ {U} v) = P _ {U} u = u = P _ {U} v.
$$

(h) If $\nu = u + w$ with $u \in U$ and $w \in U ^ { \perp }$ , then

$$
\| P _ {U} v \| ^ {2} = \| u \| ^ {2} \leq \| u \| ^ {2} + \| w \| ^ {2} = \| v \| ^ {2},
$$

where the last equality comes from the Pythagorean Theorem.

(i) The formula for $P _ { U } \nu$ follows from equation 6.49 in the proof of 6.47.

## Minimization Problems

The remarkable simplicity ofthe solution to this minimization problem has led to many important applications of inner product spaces outside ofpure mathematics.

The following problem often arises: given a subspace U of V and a point $\nu \in V ,$ find a point $u \in U$ such that $\| \nu - u \|$ is as small as possible. The next proposition shows that this minimization problem is solved by taking $u = P _ { U } \nu .$

## 6.56 Minimizing the distance to a subspace

Suppose U is a finite-dimensional subspace of $V , \nu \in V ,$ and $u \in U .$ Then

$$
\left\| v - P _ {U} v \right\| \leq \left\| v - u \right\|.
$$

Furthermore, the inequality above is an equality if and only if $u = P _ { U } \nu .$

Proof We have

6.57

$$
\begin{array}{r l} & {\| v - P _ {U} v \| ^ {2} \leq \| v - P _ {U} v \| ^ {2} + \| P _ {U} v - u \| ^ {2}} \\ & {\qquad = \| (v - P _ {U} v) + (P _ {U} v - u) \| ^ {2}} \\ & {\qquad = \| v - u \| ^ {2},} \end{array}
$$

where the first line above holds because $0 \leq \| P _ { U } \nu - u \| ^ { 2 }$ , the second line above comes from the Pythagorean Theorem [which applies because $\nu - P _ { U } \nu \in U ^ { \perp }$ by 6.55(f), and $P _ { U ^ { \nu } } - u \in U ]$ , and the third line above holds by simple algebra. Taking square roots gives the desired inequality.

Our inequality above is an equality if and only if 6.57 is an equality, which happens if and only if $\| P _ { U } \nu - u \| = 0$ , which happens if and only if $u = P _ { U } \nu _ { \ l }$

![](/images/2145559af56b3096c2e9e47b46f017f5572c97e5890d348b6d411432054ed011.jpg)  
$P _ { U } \nu$ is the closest point in U to v.

The last result is often combined with the formula 6.55(i) to compute explicit solutions to minimization problems.

6.58 Example Find a polynomial u with real coefficients and degree at most 5 that approximates sin x as well as possible on the interval $[ - \pi , \pi ]$ , in the sense that

$$
\int_ {- \pi} ^ {\pi} | \sin x - u (x) | ^ {2} d x
$$

is as small as possible. Compare this result to the Taylor series approximation.

Solution Let $C _ { \mathbf { R } } [ - \pi , \pi ]$ denote the real inner product space of continuous real-valued functions on $[ - \pi , \pi ]$ with inner product

$$
\langle f, g \rangle = \int_ {- \pi} ^ {\pi} f (x) g (x) d x.\tag{6.59}
$$

Let $\nu \in C _ { \mathbf { R } } [ - \pi , \pi ]$ be the function defined by $\nu ( x ) = \sin x$ . Let U denote the subspace of $C _ { \mathbf { R } } [ - \pi , \pi ]$ consisting of the polynomials with real coefficients and degree at most 5. Our problem can now be reformulated as follows:

Find $u \in U$ such that $\lVert \nu - u \rVert$ is as small as possible.

To compute the solution to our approximation problem, first apply the Gram–Schmidt Procedure (using the in-

A computer that can perform integrations is useful here.

ner product given by 6.59) to the basis $1 , x , x ^ { 2 } , x ^ { 3 } , x ^ { 4 } , x ^ { 5 }$ of $U ,$ producing an orthonormal basis $e _ { 1 } , e _ { 2 } , e _ { 3 } , e _ { 4 } , e _ { 5 } , e _ { 6 }$ of U. Then, again using the inner product given by 6.59, compute $P _ { U } \nu$ using 6.55(i) (with $m = 6 )$ . Doing this computation shows that $P _ { U } \nu$ is the function u defined by

$$
u (x) = 0. 9 8 7 8 6 2 x - 0. 1 5 5 2 7 1 x ^ {3} + 0. 0 0 5 6 4 3 1 2 x ^ {5},\tag{6.60}
$$

where the $\pi ^ { \prime } s$ that appear in the exact answer have been replaced with a good decimal approximation.

By 6.56, the polynomial u above is the best approximation to sin x on $[ - \pi , \pi ]$ using polynomials of degree at most 5 (here “best approximation” means in the sense of minimizing $\begin{array} { r } { \int _ { - \pi } ^ { \pi } | \sin x - u ( x ) | ^ { 2 } d x ) } \end{array}$ . To see how good Rthis approximation is, the next figure shows the graphs of both sin x and our approximation $u ( x )$ given by 6.60 over the interval $[ - \pi , \pi ]$

![](/images/75b0be09ddc21b6a815a15f171999e0e8a1bfee8b7db05d6eb5e116fa4681b27.jpg)  
Graphs on Œ ;  of sin x (blue) and its approximation u.x/ (red) given by 6.60.

Our approximation 6.60 is so accurate that the two graphs are almost identical—our eyes may see only one graph! Here the blue graph is placed almost exactly over the red graph. If you are viewing this on an electronic device, try enlarging the picture above, especially near 3 or <sub></sub>3, to see a small gap between the two graphs.

Another well-known approximation to sin x by a polynomial of degree 5 is given by the Taylor polynomial

## 6.61

$$
x - \frac {x ^ {3}}{3 !} + \frac {x ^ {5}}{5 !}.
$$

To see how good this approximation is, the next picture shows the graphs of both sin x and the Taylor polynomial 6.61 over the interval $[ - \pi , \pi ]$

![](/images/16352a2e2d7021d00d11ed3746d910f6eceeec96bcd36b284d7c17b9b3309142.jpg)  
Graphs on $[ - \pi , \pi ]$ of sin x (blue) and the Taylor polynomial 6.61 (red).

The Taylor polynomial is an excellent approximation to sin x for x near 0. But the picture above shows that for $| x | > 2$ , the Taylor polynomial is not so accurate, especially compared to 6.60. For example, taking $x = 3$ , our approximation 6.60 estimates sin 3 with an error of about 0:001, but the Taylor series 6.61 estimates sin 3 with an error of about 0:4. Thus at $x = 3$ , the error in the Taylor series is hundreds of times larger than the error given by 6.60. Linear algebra has helped us discover an approximation to sin x that improves upon what we learned in calculus!

## EXERCISES 6.C

1 Suppose $\nu _ { 1 } , \dots , \nu _ { m } \in V .$ . Prove that

$$
\left. \left\{v _ {1}, \dots , v _ {m} \right\} ^ {\perp} = \left(\operatorname{span} \left(v _ {1}, \dots , v _ {m}\right)\right) ^ {\perp}. \right.
$$

2 Suppose U is a finite-dimensional subspace of V. Prove that $U ^ { \perp } = \{ 0 \}$ if and only if $U = V .$

[Exercise $\cal { I } 4 ( a )$ shows that the result above is not true without the hypothesis that U isfinite-dimensional.]

3 Suppose U is a subspace of V with basis $u _ { 1 } , \ldots , u _ { m }$ and

$$
u _ {1}, \dots , u _ {m}, w _ {1}, \dots , w _ {n}
$$

is a basis of V. Prove that if the Gram–Schmidt Procedure is applied to the basis of V above, producing a list $e _ { 1 } , \ldots , e _ { m } , f _ { 1 } , \ldots , f _ { n }$ , then $e _ { 1 } , \ldots , e _ { m }$ is an orthonormal basis of U and $f _ { 1 } , \ldots , f _ { n }$ is an orthonormal basis of $U ^ { \perp }$

4 Suppose U is the subspace of ${ \mathbf { R } } ^ { 4 }$ defined by

$$
U = \operatorname{span} \bigl ((1, 2, 3, - 4), (- 5, 4, 3, 2) \bigr).
$$

Find an orthonormal basis of U and an orthonormal basis of $U ^ { \perp }$

5 Suppose V is finite-dimensional and U is a subspace of V. Show that $P _ { U ^ { \perp } } = I - P _ { U } ,$ , where I is the identity operator on V.

6 Suppose U and W are finite-dimensional subspaces of V. Prove that $P _ { U } P _ { W } = 0$ if and only if $\langle u , w \rangle = 0$ for all $u \in U$ and all $w \in W .$

7 Suppose V is finite-dimensional and $P \in { \mathcal { L } } ( V )$ is such that $P ^ { 2 } = P$ and every vector in null P is orthogonal to every vector in range P . Prove that there exists a subspace U of V such that $P = P _ { U }$

8 Suppose V is finite-dimensional and $P \in { \mathcal { L } } ( V )$ is such that $P ^ { 2 } = P$ and

$$
\| P v \| \leq \| v \|
$$

for every $\nu \in V .$ Prove that there exists a subspace U of V such that $P = P _ { U }$

9 Suppose $T \in { \mathcal { L } } ( V )$ and U is a finite-dimensional subspace of V. Prove that U is invariant under T if and only if $P _ { U } T P _ { U } = T P _ { U }$

Suppose V is finite-dimensional, $T ~ \in ~ { \mathcal { L } } ( V )$ , and U is a subspace of V. Prove that $U$ and $U ^ { \perp }$ are both invariant under T if and only if $P _ { U } T = T P _ { U }$

11 In ${ \mathbf { R } } ^ { 4 }$ , let

$$
U = \operatorname{span} \bigl ((1, 1, 0, 0), (1, 1, 1, 2) \bigr).
$$

Find $u \in U$ such that $\| u - ( 1 , 2 , 3 , 4 ) \|$ is as small as possible.

Find $p \in \mathcal { P } _ { 3 } ( \mathbf { R } )$ such that $p ( 0 ) = 0 , p ^ { \prime } ( 0 ) = 0$ , and

$$
\int_ {0} ^ {1} | 2 + 3 x - p (x) | ^ {2} d x
$$

is as small as possible.

Find $p \in \mathcal { P } _ { 5 } ( \mathbf { R } )$ that makes

$$
\int_ {- \pi} ^ {\pi} | \sin x - p (x) | ^ {2} d x
$$

as small as possible.

[The polynomial 6.60 is an excellent approximation to the answer to this exercise, but here you are asked tofind the exact solution, which involves powers of. A computer that can perform symbolic integration will be useful.]

Suppose $C _ { \mathbf { R } } ( [ - 1 , 1 ] )$ is the vector space of continuous real-valued functions on the interval Œ<sub></sub>1; 1 with inner product given by

$$
\langle f, g \rangle = \int_ {- 1} ^ {1} f (x) g (x) d x
$$

for $f , g \in C _ { \mathbf { R } } ( [ - 1 , 1 ] )$ . Let U be the subspace of $C _ { \mathbf { R } } ( [ - 1 , 1 ] )$ defined by

$$
U = \{f \in C _ {\mathbf {R}} ([ - 1, 1 ]): f (0) = 0 \}.
$$

(a) Show that $U ^ { \perp } = \{ 0 \}$

(b) Show that 6.47 and 6.51 do not hold without the finite-dimensional hypothesis.

![](/images/7c77ed70b37e80bfafb6051c3e3ca62a8b56d65ad4c502a508a4a5e928fb0508.jpg)

![](/images/da38ff7cdf5ec425d4d02f7edb5221fa944f9599e7bd70a6dbb4cd2169564528.jpg)  
Isaac Newton (1642–1727), as envisioned by British poet and artist William Blake in this 1795 painting.
