## Polynomials

This short chapter contains material on polynomials that we will need to understand operators. Many of the results in this chapter will already be familiar to you from other courses; they are included here for completeness.

Because this chapter is not about linear algebra, your instructor may go through it rapidly. You may not be asked to scrutinize all the proofs. Make sure, however, that you at least read and understand the statements of all the results in this chapter—they will be used in later chapters.

The standing assumption we need for this chapter is as follows:

## 4.1 Notation F

F denotes R or C.

## LEARNING OBJECTIVES FOR THIS CHAPTER

Division Algorithm for Polynomials

factorization of polynomials over C

factorization of polynomials over R

## Complex Conjugate and Absolute Value

Before discussing polynomials with complex or real coefficients, we need to learn a bit more about the complex numbers.

## 4.2 Definition Re z, Im z

Suppose $z = a + b i$ , where a and b are real numbers.

\- The real part of z, denoted $\mathbf { R e } z$ , is defined by $\boldsymbol { \mathrm { R e } } \boldsymbol { z } = \boldsymbol { a }$

\- The imaginary part of z, denoted Im z, is defined by $\operatorname { I m } z = b$ .

Thus for every complex number z, we have

$$
z = \operatorname{Re} z + (\operatorname{Im} z) i.
$$

4.3 Definition complex conjugate, zN, absolute value, $| z |$ Suppose $z \in \mathbf { C }$

<sub>-</sub> The complex conjugate of $z \in \mathbf { C }$ , denoted zN, is defined by

$$
\bar {z} = \operatorname{Re} z - (\operatorname{Im} z) i.
$$

\- The absolute value of a complex number z, denoted $| z |$ , is defined by

$$
| z | = \sqrt {(\operatorname{Re} z) ^ {2} + (\operatorname{Im} z) ^ {2}}.
$$

4.4 Example Suppose $z = 3 + 2 i$ . Then

$\mathbf { R e } z = 3$ and Im z 2;

$\bar { z } = 3 - 2 i$

$| z | = { \sqrt { 3 ^ { 2 } + 2 ^ { 2 } } } = { \sqrt { 1 3 } } .$

Note that $| z |$ is a nonnegative number for every $z \in \mathbf { C }$

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
You should verify that $z = \bar{z}$ if and only if $z$ is a real number.
</div>

The real and imaginary parts, complex conjugate, and absolute value have the following properties:

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
$\overline{\bar{z}} = z;$
</div>

4.5 Properties of complex numbers

Suppose w; z 2 C. Then

sum of z and zN

difference of z and zN

$$
z - \bar {z} = 2 (\mathrm{Im} z) i;
$$

product of z and zN

additivity and multiplicativity of complex conjugate

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
$\overline{w + z} = \bar{w} +\bar{z}$ and $\overline{wz} = \bar{w}\bar{z};$
</div>

conjugate of conjugate

real and imaginary parts are bounded by jzj

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
$| \operatorname{Re} z | \leq |z| \text{ and } | \operatorname{Im} z | \leq |z|$
</div>

absolute value of the complex conjugate

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
$|\bar{z}| = |z|$;
</div>

multiplicativity of absolute value

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
$|wz| = |w||z|$;
</div>

Triangle Inequality

$$
| w + z | \leq | w | + | z |.
$$

![](/images/2c93d4b3d21a209bc8f6b150e0a5b88ed4937557435bc46b7d9fb6098739bbf9.jpg)

Proof Except for the last item, the routine verifications of the assertions above are left to the reader. To verify the last item, we have

$$
\begin{array}{r l} & {| w + z | ^ {2} = (w + z) (\bar {w} + \bar {z})} \\ & {\qquad = w \bar {w} + z \bar {z} + w \bar {z} + z \bar {w}} \\ & {\qquad = | w | ^ {2} + | z | ^ {2} + w \bar {z} + \overline {{w \bar {z}}}} \\ & {\qquad = | w | ^ {2} + | z | ^ {2} + 2 \operatorname{Re} (w \bar {z})} \\ & {\qquad \leq | w | ^ {2} + | z | ^ {2} + 2 | w \bar {z} |} \\ & {\qquad = | w | ^ {2} + | z | ^ {2} + 2 | w | | z |} \\ & {\qquad = (| w | + | z |) ^ {2}.} \end{array}
$$

Taking the square root of both sides of the inequality $| w + z | ^ { 2 } \leq ( | w | + | z | ) ^ { 2 }$ now gives the desired inequality. ■

## Uniqueness of Coefficients for Polynomials

Recall that a function $p \colon \mathbf { F }  \mathbf { F }$ is called a polynomial with coefficients in F if there exist $a _ { 0 } , \ldots , a _ { m } \in \mathbf { F }$ such that

## 4.6

$$
p (z) = a _ {0} + a _ {1} z + a _ {2} z ^ {2} + \dots + a _ {m} z ^ {m}
$$

for all $z \in \mathbf { F }$

4.7 If a polynomial is the zero function, then all coefficients are 0

Suppose $a _ { 0 } , \ldots , a _ { m } \in \mathbf { F }$ . If

$$
a _ {0} + a _ {1} z + \dots + a _ {m} z ^ {m} = 0
$$

for every $z \in \mathbf { F }$ , then $a _ { 0 } = \cdots = a _ { m } = 0 .$

Proof We will prove the contrapositive. If not all the coefficients are 0, then by changing m we can assume $a _ { m } \neq 0$ . Let

$$
z = \frac {| a _ {0} | + | a _ {1} | + \cdots + | a _ {m - 1} |}{| a _ {m} |} + 1.
$$

Note that $z \geq 1$ , and thus $z ^ { j } \leq z ^ { m - 1 }$ for $j = 0 , 1 , \dotsc , m - 1$ . Using the Triangle Inequality, we have

$$
\begin{array}{c} | a _ {0} + a _ {1} z + \dots + a _ {m - 1} z ^ {m - 1} | \leq (| a _ {0} | + | a _ {1} | + \dots + | a _ {m - 1} |) z ^ {m - 1} \\ <   | a _ {m} z ^ {m} |. \end{array}
$$

Thus $a _ { 0 } + a _ { 1 } z + \dots + a _ { m - 1 } z ^ { m - 1 } \neq - a _ { m } z ^ { m }$ . Hence we conclude that $a _ { 0 } + a _ { 1 } z + \cdots + a _ { m - 1 } z ^ { m - 1 } + a _ { m } z ^ { m } \neq 0 .$ ■

The result above implies that the coefficients of a polynomial are uniquely determined (because if a polynomial had two different sets of coefficients, then subtracting the two representations of the polynomial would give a contradiction to the result above).

Recall that if a polynomial p can be written in the form 4.6 with $a _ { m } \neq 0$ then we say that p has degree m and we write deg $p = m$

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
The 0 polynomial is declared to have degree $-\infty$ so that exceptions are not needed for various reasonable results. For example, $\deg(pq) = \deg p + \deg q$ even if $p = 0$.
</div>

The degree of the 0 polynomial is defined to be $- \infty$ . When necessary, use the obvious arithmetic with $- \infty$ . For example, $- \infty < m$ and $- \infty + m =$ $- \infty$ for every integer m.

## The Division Algorithm for Polynomials

If p and s are nonnegative integers, with $s \neq 0$ , then there exist nonnegative integers q and r such that

$$
p = s q + r
$$

and $r \ < s$ . Think of dividing p by s, getting quotient q with remainder r. Our next task is to prove an analogous result for polynomials.

The result below is often called the Division Algorithm for Polynomials, although as stated here it is not really an algorithm, just a useful result.

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
Think of the Division Algorithm for Polynomials as giving the remainder $r$ when $p$ is divided by $s$.
</div>

Recall that ${ \mathcal { P } } ( \mathbf { F } )$ denotes the vector space of all polynomials with coefficients in F and that ${ \mathcal { P } } _ { m } ( \mathbf { F } )$ is the subspace of ${ \mathcal { P } } ( \mathbf { F } )$ consisting of the polynomials with coefficients in F and degree at most m.

The next result can be proved without linear algebra, but the proof given here using linear algebra is appropriate for a linear algebra textbook.

## 4.8 Division Algorithm for Polynomials

Suppose that $p , s \in { \mathcal { P } } ( \mathbf { F } )$ , with $s \neq 0$ Then there exist unique polynomials $q , r \in \mathcal { P } ( \mathbf { F } )$ such that

$$
p = s q + r
$$

and deg r < deg s.

Proof Let $n = \deg p$ and $m = \deg s$ . If $n < m$ , then take $q = 0$ and $r = p$ to get the desired result. Thus we can assume that $n \geq m$

Define $T \colon { \mathcal { P } } _ { n - m } ( \mathbf { F } ) \times { \mathcal { P } } _ { m - 1 } ( \mathbf { F } ) \to { \mathcal { P } } _ { n } ( \mathbf { F } )$ by

$$
T (q, r) = s q + r.
$$

The reader can easily verify that T is a linear map. If $( q , r ) \in$ null T, then $s q + r = 0$ , which implies that $q \ = \ 0$ and $r \ = \ 0$ [because otherwise deg $s q \ge m$ and thus sq cannot equal r]. Thus dim null $T = 0$ (proving the “unique” part of the result).

From 3.76 we have

$$
\dim \left(P _ {n - m} (\mathbf {F}) \times \mathcal {P} _ {m - 1} (\mathbf {F})\right) = (n - m + 1) + (m - 1 + 1) = n + 1.
$$

The Fundamental Theorem of Linear Maps (3.22) and the equation displayed above now imply that dim range $T = n + 1$ , which equals dim ${ \mathcal { P } } _ { n } ( \mathbf { F } )$ . Thus range $T = \mathcal { P } _ { n } ( \mathbf { F } )$ , and hence there exist $q \in \mathcal { P } _ { n - m } ( \mathbf { F } )$ and $r \in \mathscr { P } _ { m - 1 } ( \mathbf { F } )$ such that $p = T ( q , r ) = s q + r$ ■

## Zeros of Polynomials

The solutions to the equation $p ( z ) = 0$ play a crucial role in the study of a polynomial $p \in { \mathcal { P } } ( \mathbf { F } )$ . Thus these solutions have a special name.

## 4.9 Definition zero ofa polynomial

A number $\lambda \in \mathbf { F }$ is called a zero (or root) of a polynomial $p \in { \mathcal { P } } ( \mathbf { F } )$ if

$$
p (\lambda) = 0.
$$

## 4.10 Definition factor

A polynomial $s \in \mathcal { P } ( \mathbf { F } )$ is called afactor of $p \in { \mathcal { P } } ( \mathbf { F } )$ if there exists a polynomial $q \in { \mathcal { P } } ( \mathbf { F } )$ such that $p = s q$

We begin by showing that - is a zero of a polynomial $p \in { \mathcal { P } } ( \mathbf { F } )$ if and only if $z - \lambda$ is a factor of $p$ .

## 4.11 Each zero of a polynomial corresponds to a degree-1 factor

Suppose $p \in { \mathcal { P } } ( \mathbf { F } )$ and $\lambda \in \mathbf { F }$ Then $p ( \lambda ) = 0$ if and only if there is a polynomial $q \in { \mathcal { P } } ( \mathbf { F } )$ such that

$$
p (z) = (z - \lambda) q (z)
$$

for every $z \in \mathbf { F }$

Proof One direction is obvious. Namely, suppose there is a polynomial $q \in { \mathcal { P } } ( \mathbf { F } )$ such that $p ( z ) = ( z - \lambda ) q ( z )$ for all $z \in \mathbf { F }$ . Then

$$
p (\lambda) = (\lambda - \lambda) q (\lambda) = 0,
$$

as desired.

To prove the other direction, suppose $p ( \lambda ) = 0$ . The polynomial $z - \lambda$ has degree 1. Because a polynomial with degree less than 1 is a constant function, the Division Algorithm for Polynomials (4.8) implies that there exist a polynomial $q \in { \mathcal { P } } ( \mathbf { F } )$ and a number $r \in \mathbf { F }$ such that

$$
p (z) = (z - \lambda) q (z) + r
$$

for every $z \in \mathbf { F }$ . The equation above and the equation $p ( \lambda ) = 0$ imply that $r = 0$ . Thus $p ( z ) = ( z - \lambda ) q ( z )$ for every $z \in \mathbf { F }$ ■

Now we can prove that polynomials do not have too many zeros.

## 4.12 A polynomial has at most as many zeros as its degree

Suppose $p \in { \mathcal { P } } ( \mathbf { F } )$ is a polynomial with degree $m \geq 0$ Then $p$ has at most m distinct zeros in F.

Proof If $m = 0$ , then $p ( z ) = a _ { 0 } \neq 0$ and so p has no zeros.

If $m = 1$ , then $p ( z ) = a _ { 0 } + a _ { 1 } z$ , with $a _ { 1 } \neq 0$ , and thus $p$ has exactly one zero, namely, $- a _ { 0 } / a _ { 1 }$

Now suppose $m \ > \ 1$ . We use induction on m, assuming that every polynomial with degree m 1 has at most m 1 distinct zeros. If $p$ has no zeros in $\mathbf { F } .$ , then we are done. If $p$ has a zero $\lambda \in \mathbf { F }$ , then by 4.11 there is a polynomial $q$ such that

$$
p (z) = (z - \lambda) q (z)
$$

for all $z \in \mathbf { F }$ . Clearly deg $q = m - 1$ . The equation above shows that if $p ( z ) = 0$ , then either $z = \lambda$ or $q ( z ) = 0$ . In other words, the zeros of $p$ consist of - and the zeros of q. By our induction hypothesis, $q$ has at most $m - 1$ distinct zeros in F. Thus $p$ has at most m distinct zeros in F.

## Factorization of Polynomials over C

So far we have been handling polynomials with complex coefficients and polynomials with real coefficients simultaneously through our convention that F denotes R or C. Now we will see some differences between these two cases. First we treat polynomials with complex coefficients. Then we will use our results about polynomials with complex coefficients to prove corresponding results for polynomials with real coefficients.

The next result, although called the Fundamental Theorem of Algebra, uses analysis its proof. The short proof presented here uses tools from complex analysis. If you have not had a course in complex analysis, this proof will almost certainly be meaningless to you. In that case, just accept the Fundamental Theorem of Algebra as something that we need to use but whose proof requires more advanced tools that you may learn in later courses.

The Fundamental Theorem of Algebra is an existence theorem. Its proofdoes not lead to a methodfor finding zeros. The quadratic formula gives the zeros explicitly for polynomials of degree 2. Similar but more complicatedformulas existfor polynomials ofdegree 3 and 4. No suchformulas existfor polynomials ofdegree 5 and above.

## 4.13 Fundamental Theorem of Algebra

Every nonconstant polynomial with complex coefficients has a zero.

Proof Let $p$ be a nonconstant polynomial with complex coefficients. Suppose p has no zeros. Then $1 / p$ is an analytic function on C. Furthermore, $| p ( z ) | \to \infty$ as $| z | \to \infty$ , which implies that $1 / p  0$ as $| z | \to \infty$ . Thus $1 / p$ is a bounded analytic function on C. By Liouville’s theorem, every such function is constant. But if $1 / p$ is constant, then $p$ is constant, contradicting our assumption that $p$ is nonconstant.

Although the proof given above is probably the shortest proof of the Fundamental Theorem of Algebra, a web search can lead you to several other proofs that use different techniques. All proofs of the Fundamental Theorem of Algebra need to use some analysis, because the result is not true if C is replaced, for example, with the set of numbers of the form $c + d i$ where c; d are rational numbers.

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
The cubic formula, which was discovered in the $16^{th}$ century, is presented below for your amusement only. Do not memorize it.

Suppose

$p(x) = ax^3 + bx^2 + cx + d$,

where $a \neq 0$. Set

$u = \frac{9abc - 2b^3 - 27a^2d}{54a^3}$

and then set

$v = u^2 + \left(\frac{3ac - b^2}{9a^2}\right)^3$.

Suppose $v \geq 0$. Then

$-\frac{b}{3a} + \sqrt[3]{u + \sqrt{v}} + \sqrt[3]{u - \sqrt{v}}$

is a zero of $p$.
</div>

Remarkably, mathematicians have proved that no formula exists for the zeros of polynomials of degree 5 or higher. But computers and calculators can use clever numerical methods to find good approximations to the zeros of any polynomial, even when exact zeros cannot be found.

For example, no one will ever be able to give an exact formula for a zero of the polynomial $p$ defined by

$$
p (x) = x ^ {5} - 5 x ^ {4} - 6 x ^ {3} + 1 7 x ^ {2} + 4 x - 7.
$$

However, a computer or symbolic calculator can find approximate zeros of this polynomial.

The Fundamental Theorem of Algebra leads to the following factorization result for polynomials with complex coefficients. Note that in this factorization, the numbers $\lambda _ { 1 } , \ldots , \lambda _ { m }$ are precisely the zeros of $p$ , for these are the only values of $z$ for which the right side of the equation in the next result equals 0.

## 4.14 Factorization of a polynomial over C

If $p \in \mathcal { P } ( \mathbf { C } )$ is a nonconstant polynomial, then $p$ has a unique factorization (except for the order of the factors) of the form

$$
p (z) = c (z - \lambda_ {1}) \dots (z - \lambda_ {m}),
$$

where $c , \lambda _ { 1 } , \ldots , \lambda _ { m } \in \mathbf { C } .$

Proof Let $p \in { \mathcal { P } } ( \mathbf { C } )$ and let $m = \deg p$ . We will use induction on m. If $m = 1$ , then clearly the desired factorization exists and is unique. So assume that $m \ > \ 1$ and that the desired factorization exists and is unique for all polynomials of degree $m - 1$

First we will show that the desired factorization of p exists. By the Fundamental Theorem of Algebra (4.13), $p$ has a zero -. By 4.11, there is a polynomial $q$ such that

$$
p (z) = (z - \lambda) q (z)
$$

for all $z \in \mathbf { C }$ . Because deg $q = m - 1$ , our induction hypothesis implies that $q$ has the desired factorization, which when plugged into the equation above gives the desired factorization of $p$ .

Now we turn to the question of uniqueness. Clearly $c$ is uniquely determined as the coefficient of $z ^ { m }$ in $p$ . So we need only show that except for the order, there is only one way to choose $\lambda _ { 1 } , \ldots , \lambda _ { m }$ . If

$$
(z - \lambda_ {1}) \dots (z - \lambda_ {m}) = (z - \tau_ {1}) \dots (z - \tau_ {m})
$$

for all $z \in \mathbf { C }$ , then because the left side of the equation above equals 0 when $z = \lambda _ { 1 }$ , one of the $\tau { } ^ { \prime } \mathrm { s }$ on the right side equals $\lambda _ { 1 }$ . Relabeling, we can assume that $\tau _ { 1 } = \lambda _ { 1 }$ . Now for $z \neq \lambda _ { 1 }$ , we can divide both sides of the equation above by $z - \lambda _ { 1 }$ , getting

$$
(z - \lambda_ {2}) \dots (z - \lambda_ {m}) = (z - \tau_ {2}) \dots (z - \tau_ {m})
$$

for all $z \in \mathbf { C }$ except possibly $z = \lambda _ { 1 }$ . Actually the equation above holds for all $z \in \mathbf { C }$ , because otherwise by subtracting the right side from the left side we would get a nonzero polynomial that has infinitely many zeros. The equation above and our induction hypothesis imply that except for the order, the $\lambda \mathbf { \bar { s } }$ are the same as the $\tau ^ { \prime } \mathbf { s } .$ , completing the proof of uniqueness. ■

## Factorization of Polynomials over R

```txt
The failure of the Fundamental Theorem of Algebra for R accounts for the differences between operators on real and complex vector spaces, as we will see in later chapters.
```

A polynomial with real coefficients may have no real zeros. For example, the polynomial $1 + x ^ { 2 }$ has no real zeros.

To obtain a factorization theorem over R, we will use our factorization theorem over C. We begin with the following result.

## 4.15 Polynomials with real coefficients have zeros in pairs

Suppose $p \in \mathcal { P } ( \mathbf { C } )$ is a polynomial with real coefficients. If $\lambda \in \mathbf { C }$ is a zero of p, then so is $\bar { \lambda }$

Proof Let

$$
p (z) = a _ {0} + a _ {1} z + \dots + a _ {m} z ^ {m},
$$

where $a _ { 0 } , \ldots , a _ { m }$ are real numbers. Suppose $\lambda \in \mathbf { C }$ is a zero of $p$ . Then

$$
a _ {0} + a _ {1} \lambda + \dots + a _ {m} \lambda^ {m} = 0.
$$

Take the complex conjugate of both sides of this equation, obtaining

$$
a _ {0} + a _ {1} \bar {\lambda} + \dots + a _ {m} \bar {\lambda} ^ {m} = 0,
$$

where we have used basic properties of complex conjugation (see 4.5). The equation above shows that $\bar { \lambda }$ is a zero of $p$

Think about the connection between the quadratic formula and 4.16.

We want a factorization theorem for polynomials with real coefficients. First we need to characterize the polynomials of degree 2 with real coefficients that can be written as the product of two polynomials of degree 1 with real coefficients.

## 4.16 Factorization of a quadratic polynomial

Suppose $b , c \in \mathbf { R }$ . Then there is a polynomial factorization of the form

$$
x ^ {2} + b x + c = (x - \lambda_ {1}) (x - \lambda_ {2})
$$

with $\lambda _ { 1 } , \lambda _ { 2 } \in \mathbf { R }$ if and only if $b ^ { 2 } \geq 4 c$

Proof Notice that

$$
x ^ {2} + b x + c = \left(x + \frac {b}{2}\right) ^ {2} + \left(c - \frac {b ^ {2}}{4}\right).
$$

First suppose $b ^ { 2 } < 4 c$ . Then clearly the right side of the equation above is positive for every $x \in \textbf { R }$ . Hence the polynomial $x ^ { 2 } + b x + c$ has no real zeros and thus cannot be factored in the form $( x - \lambda _ { 1 } ) ( x - \lambda _ { 2 } )$ with $\lambda _ { 1 } , \lambda _ { 2 } \in \mathbf { R }$

The equation above is the basis ofthe technique called completing the square.

Conversely, now suppose $b ^ { 2 } \geq 4 c$ . Then there is a real number d such that $\begin{array} { r } { d ^ { 2 } = \frac { b ^ { 2 } } { 4 } - c } \end{array}$ . From the displayed equation above, we have

$$
\begin{array}{c} x ^ {2} + b x + c = \Big (x + \frac {b}{2} \Big) ^ {2} - d ^ {2} \\ = \Big (x + \frac {b}{2} + d \Big) \Big (x + \frac {b}{2} - d \Big), \end{array}
$$

which gives the desired factorization.

The next result gives a factorization of a polynomial over R. The idea of the proof is to use the factorization 4.14 of $p$ as a polynomial with complex coefficients. Complex but nonreal zeros of $p$ come in pairs; see 4.15. Thus if the factorization of $p$ as an element of $\mathcal { P } ( \mathbf { C } )$ includes terms of the form $( x - \lambda )$ with $\lambda$ a nonreal complex number, then $( x - { \bar { \lambda } } )$ is also a term in the factorization. Multiplying together these two terms, we get

$$
\left(x ^ {2} - 2 (\operatorname{Re} \lambda) x + | \lambda | ^ {2}\right),
$$

which is a quadratic term of the required form.

The idea sketched in the paragraph above almost provides a proof of the existence of our desired factorization. However, we need to be careful about one point. Suppose $\lambda$ is a nonreal complex number and $( x - \lambda )$ is a term in the factorization of $p$ as an element of $\mathcal { P } ( \mathbf { C } )$ . We are guaranteed by 4.15 that $( x - { \bar { \lambda } } )$ also appears as a term in the factorization, but 4.15 does not state that these two factors appear the same number of times, as needed to make the idea above work. However, the proof works around this point.

In the next result, either m or M may equal 0. The numbers $\lambda _ { 1 } , \ldots , \lambda _ { m }$ are precisely the real zeros of $p$ , for these are the only real values of x for which the right side of the equation in the next result equals 0.

## 4.17 Factorization of a polynomial over R

Suppose $p \in { \mathcal { P } } ( \mathbf { R } )$ is a nonconstant polynomial. Then $p$ has a unique factorization (except for the order of the factors) of the form

$$
p (x) = c (x - \lambda_ {1}) \dots (x - \lambda_ {m}) (x ^ {2} + b _ {1} x + c _ {1}) \dots (x ^ {2} + b _ {M} x + c _ {M}),
$$

where $c , \lambda _ { 1 } , \ldots , \lambda _ { m } , b _ { 1 } , \ldots , b _ { M } , c _ { 1 } , \ldots , c _ { M } \in \mathbf { R }$ with ${ b _ { j } } ^ { 2 } < 4 c _ { j }$ for each $j$

Proof Think of $p$ as an element of $\mathcal { P } ( \mathbf { C } )$ . If all the (complex) zeros of $p$ are real, then we are done by 4.14. Thus suppose $p$ has a zero $\lambda \in \mathbf { C }$ with $\lambda \not \in \mathbf { R }$ By 4.15, $\bar { \lambda }$ is a zero of $p$ . Thus we can write

$$
\begin{array}{c} p (x) = (x - \lambda) (x - \bar {\lambda}) q (x) \\ = \bigl (x ^ {2} - 2 (\mathrm{Re} \lambda) x + | \lambda | ^ {2} \bigr) q (x) \end{array}
$$

for some polynomial $q \in \mathcal { P } ( \mathbf { C } )$ with degree two less than the degree of $p$ . If we can prove that $q$ has real coefficients, then by using induction on the degree of $p$ , we can conclude that $( x - \lambda )$ appears in the factorization of $p$ exactly as many times as $( x - { \bar { \lambda } } )$

To prove that $q$ has real coefficients, we solve the equation above for $q$ , getting

$$
q (x) = \frac {p (x)}{x ^ {2} - 2 (\mathrm{Re} \lambda) x + | \lambda | ^ {2}}
$$

for all $x \in \mathbf { R }$ . The equation above implies that $q ( x ) \in \mathbf { R }$ for all $x \in \mathbf { R }$ Writing

$$
q (x) = a _ {0} + a _ {1} x + \dots + a _ {n - 2} x ^ {n - 2},
$$

where $n = \deg p$ and $a _ { 0 } , \dotsc , a _ { n - 2 } \in \mathbf { C }$ , we thus have

$$
0 = \operatorname{Im} q (x) = (\operatorname{Im} a _ {0}) + (\operatorname{Im} a _ {1}) x + \dots + (\operatorname{Im} a _ {n - 2}) x ^ {n - 2}
$$

for all $x \in \mathbf { R }$ . This implies that Im $a _ { 0 } , . . . .$ ; Im $a _ { n - 2 }$ all equal 0 (by 4.7). Thus all the coefficients of $q$ are real, as desired. Hence the desired factorization exists.

Now we turn to the question of uniqueness of our factorization. A factor of $p$ of the form $x ^ { 2 } + b _ { j } x + c _ { j }$ with ${ b _ { j } } ^ { 2 } < 4 c _ { j }$ can be uniquely written as $( x - \lambda _ { j } ) ( x - \overline { { \lambda _ { j } } } )$ with $\lambda _ { j } \in \mathbf { C }$ . A moment’s thought shows that two different factorizations of $p$ as an element of $\mathcal { P } ( \mathbf { R } )$ would lead to two different factorizations of $p$ as an element of $\mathcal { P } ( \mathbf { C } )$ , contradicting 4.14.

1 Verify all the assertions in 4.5 except the last one.

2 Suppose m is a positive integer. Is the set

$$
\{0 \} \cup \{p \in \mathcal {P} (\mathbf {F}): \deg p = m \}
$$

a subspace of $\mathcal { P } ( \mathbf { F } ) \mathcal { ! }$

3 Is the set

$$
\{0 \} \cup \{p \in \mathcal {P} (\mathbf {F}): \deg p \text {   is   even } \}
$$

a subspace of $\mathcal { P } ( \mathbf { F } ) \mathcal { ! }$

4 Suppose m and n are positive integers with $\textit { m } \leq \textit { n }$ , and suppose $\lambda _ { 1 } , \ldots , \lambda _ { m } \in \mathbf { F }$ . Prove that there exists a polynomial $p \in { \mathcal { P } } ( \mathbf { F } )$ with deg $p = n$ such that $0 = p ( \lambda _ { 1 } ) = \cdots = p ( \lambda _ { m } )$ and such that $p$ has no other zeros.

5 Suppose m is a nonnegative integer, $z _ { 1 } , \dots , z _ { m + 1 }$ are distinct elements of F, and $w _ { 1 } , \dotsc , w _ { m + 1 } \in \mathbf { F }$ . Prove that there exists a unique polynomial $p \in \mathscr { P } _ { m } ( \mathbf { F } )$ such that

$$
p (z _ {j}) = w _ {j}
$$

for $j = 1 , \ldots , m + 1$

[This result can be proved without using linear algebra. However, try to find the clearer, shorter proofthat uses some linear algebra.]

6 Suppose $p \in \mathcal { P } ( \mathbf { C } )$ has degree m. Prove that p has m distinct zeros if and only if p and its derivative $p ^ { \prime }$ have no zeros in common.

7 Prove that every polynomial of odd degree with real coefficients has a real zero.

8 Define $T \colon \mathcal { P } ( \mathbf { R } )  \mathbf { R } ^ { \mathbf { R } }$ by

$$
T p = \left\{ \begin{array}{l l} \frac {p - p (3)}{x - 3} & \text { if } x \neq 3, \\ p ^ {\prime} (3) & \text { if } x = 3. \end{array} \right.
$$

Show that $T p \in { \mathcal { P } } ( \mathbf { R } )$ for every polynomial $p \in { \mathcal { P } } ( \mathbf { R } )$ and that $T$ is a linear map.

Suppose $p \in \mathcal { P } ( \mathbf { C } )$ . Define $q \colon \mathbf { C }  \mathbf { C }$ by

$$
q (z) = p (z) \overline {{p (\bar {z})}}.
$$

Prove that q is a polynomial with real coefficients.

Suppose m is a nonnegative integer and $p \in \mathcal { P } _ { m } ( \mathbf { C } )$ is such that there exist distinct real numbers $x _ { 0 } , x _ { 1 } , \ldots , x _ { m }$ such that $p ( x _ { j } ) \in \textbf { R }$ for $j = 0 , 1 , \ldots , m$ . Prove that all the coefficients of p are real.

11 Suppose $p \in { \mathcal { P } } ( \mathbf { F } )$ with $p \neq 0 .$ . Let $U = \{ p q : q \in { \mathcal { P } } ( \mathbf { F } ) \}$

(a) Show that dim $\mathcal { P } ( \mathbf { F } ) / U = \deg p$

(b) Find a basis of dim ${ \mathcal { P } } ( \mathbf { F } ) / U$

![](/images/6c15a96bda62bc0189449a3cbab195b1b219e80074af6964ed7e0328a7857b86.jpg)

![](/images/9484ff3050347dbd8f860c125f2187f4536463771c5e98d3eab985ed30468161.jpg)  
Statue ofItalian mathematician Leonardo ofPisa (1170–1250, approximate dates), also known as Fibonacci. Exercise 16 in Section 5.C shows how linear algebra can be used tofind an explicitformulafor the Fibonacci sequence.
