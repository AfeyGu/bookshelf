# Eigenvalues, Eigenvectors, and Invariant Subspaces

Linear maps from one vector space to another vector space were the objects of study in Chapter 3. Now we begin our investigation of linear maps from a finite-dimensional vector space to itself. Their study constitutes the most important part of linear algebra.

Our standing assumptions are as follows:

5.1 Notation F, V

F denotes R or C.

V denotes a vector space over F.

## LEARNING OBJECTIVES FOR THIS CHAPTER

invariant subspaces

eigenvalues, eigenvectors, and eigenspaces

each operator on a finite-dimensional complex vector space has an eigenvalue and an upper-triangular matrix with respect to some basis

© Springer International Publishing 2015 S. Axler, Linear Algebra Done Right, Undergraduate Texts in Mathematics, DOI 10.1007/978-3-319-11080-6\_\_5

## 5.A Invariant Subspaces

In this chapter we develop the tools that will help us understand the structure of operators. Recall that an operator is a linear map from a vector space to itself. Recall also that we denote the set of operators on V by ${ \mathcal { L } } ( V )$ ; in other words, $\mathcal { L } ( V ) = \mathcal { L } ( V , V )$

Let’s see how we might better understand what an operator looks like. Suppose $T \in { \mathcal { L } } ( V )$ . If we have a direct sum decomposition

$$
V = U _ {1} \oplus \dots \oplus U _ {m},
$$

where each $U _ { j }$ is a proper subspace of V, then to understand the behavior of T, we need only understand the behavior of each $T | _ { U _ { j } }$ ; here $T | _ { U _ { j } }$ denotes the restriction of T to the smaller domain $U _ { j }$ . Dealing with $T | _ { U _ { j } }$ should be easier than dealing with T because $U _ { j }$ is a smaller vector space than V.

However, if we intend to apply tools useful in the study of operators (such as taking powers), then we have a problem: $T | _ { U _ { j } }$ may not map $U _ { j }$ into itself; in other words, $T | _ { U _ { j } }$ may not be an operator on $U _ { j }$ . Thus we are led to consider only decompositions of V of the form above where $T$ maps each $U _ { j }$ into itself.

The notion of a subspace that gets mapped into itself is sufficiently important to deserve a name.

## 5.2 Definition invariant subspace

Suppose $T \in { \mathcal { L } } ( V )$ . A subspace U of V is called invariant under T if $u \in U$ implies $T u \in U .$

In other words, U is invariant under T if $T | _ { U }$ is an operator on U.

5.3 Example Suppose $T ~ \in ~ { \mathcal { L } } ( V )$ . Show that each of the following subspaces of V is invariant under T:

(a) f0g;

(b) V ;

(c) null T ;

(d) range T.

The mostfamous unsolved problem infunctional analysis is called the invariant subspace problem. It deals with invariant subspaces of operators on infinite-dimensional vector spaces.

Solution

(a) If $u \in \{ 0 \}$ , then $u = 0$ and hence $T u = 0 \in \{ 0 \}$ . Thus f0g is invariant under T.

(b) If $u \in V ,$ then $T u \in V .$ Thus V is invariant under $T .$

(c) If $u \in \mathrm { { n u l l } } T ,$ then $T u = 0$ , and hence $T u \in \mathrm { n u l l } T .$ Thus null $T$ is invariant under $T .$

(d) If $u \in { \mathrm { r a n g e } } T ,$ then $T u \in { \mathrm { r a n g e } } T .$ Thus range $T$ is invariant under T.

Must an operator $T \in { \mathcal { L } } ( V )$ have any invariant subspaces other than f0g and V? Later we will see that this question has an affirmative answer if V is finite-dimensional and dim $V > 1 ( \mathrm { f o r } \mathbf { F } = \mathbf { C } )$ or dim $V > 2 \left( \mathrm { f o r } \mathbf { F } = \mathbf { R } \right)$ ; see 5.21 and 9.8.

Although null T and range $T$ are invariant under $T ,$ they do not necessarily provide easy answers to the question about the existence of invariant subspaces other than f0g and $V _ { ; }$ , because null $T$ may equal f0g and range $T$ may equal V (this happens when $T$ is invertible).

5.4 Example Suppose that $T \ \in \ { \mathcal { L } } { \big ( } { \mathcal { P } } ( \mathbf { R } ) { \big ) }$ is defined by $T p \ = \ p ^ { \prime } .$ Then ${ \mathcal { P } } _ { 4 } ( \mathbf { R } )$ , which is a subspace of $\mathcal { P } ( \mathbf { R } )$ , is invariant under T because if $p \in { \mathcal { P } } ( \mathbf { R } )$ has degree at most 4, then $p ^ { \prime }$ also has degree at most 4.

## Eigenvalues and Eigenvectors

We will return later to a deeper study of invariant subspaces. Now we turn to an investigation of the simplest possible nontrivial invariant subspaces—invariant subspaces with dimension 1.

Take any $\nu \in V$ with $\nu \neq 0$ and let U equal the set of all scalar multiples of v:

$$
U = \{\lambda v: \lambda \in \mathbf {F} \} = \operatorname{span} (v).
$$

Then $U$ is a 1-dimensional subspace of V (and every 1-dimensional subspace of $V$ is of this form for an appropriate choice of v). If U is invariant under an operator $T \in { \mathcal { L } } ( V )$ , then $T \nu \in U ,$ , and hence there is a scalar $\lambda \in \mathbf { F }$ such that

$$
T v = \lambda v.
$$

Conversely, if $T \nu = \lambda \nu$ for some $\lambda \in \mathbf { F }$ , then span.v/ is a 1-dimensional subspace of V invariant under T.

The equation

$$
T v = \lambda v,
$$

which we have just seen is intimately connected with 1-dimensional invariant subspaces, is important enough that the vectors v and scalars - satisfying it are given special names.

## 5.5 Definition eigenvalue

Suppose $T \in { \mathcal { L } } ( V )$ . A number $\lambda \in \mathbf { F }$ is called an eigenvalue of T if there exists $\nu \in V$ such that $\nu \neq 0$ and $T \nu = \lambda \nu$

The word eigenvalue is half-German, half-English. The German adjective eigen means “own” in the sense ofcharacterizing an intrinsic property. Some mathematicians use the term characteristic value instead ofeigenvalue.

The comments above show that T has a 1-dimensional invariant subspace if and only if T has an eigenvalue.

In the definition above, we require that $\nu \neq 0$ because every scalar $\lambda \in \mathbf { F }$ satisfies $T 0 = \lambda 0$

## 5.6 Equivalent conditions to be an eigenvalue

Suppose V is finite-dimensional, $T ~ \in ~ { \mathcal { L } } ( V )$ , and $\lambda ~ \in ~ F$ Then the following are equivalent:

(a) - is an eigenvalue of T;

(b) $T - \lambda I$ is not injective;

(c) $T - \lambda I$ is not surjective;

Recall that $I \in { \mathcal { L } } ( V )$ is the identity operator defined by $I \nu = \nu f o r$ all v 2 V.

(d) $T - \lambda I$ is not invertible.

Proof Conditions (a) and (b) are equivalent because the equation $T \nu = \lambda \nu$ is equivalent to the equation $( T - \lambda I ) \nu = 0$ . Conditions (b), (c), and (d) are equivalent by 3.69.

## 5.7 Definition eigenvector

Suppose $T \in { \mathcal { L } } ( V )$ and $\lambda \in \mathbf { F }$ is an eigenvalue of T. A vector $\nu \in V$ is called an eigenvector of T corresponding to - if $\nu \neq 0$ and $T \nu = \lambda \nu$

Because $T \nu = \lambda \nu$ if and only if $( T - \lambda I ) \nu = 0 .$ , a vector $\nu \in V$ with $\nu \neq 0$ is an eigenvector of $T$ corresponding to - if and only if $\nu \in \mathrm { n u l l } ( T - \lambda I )$

5.8 Example Suppose $T \in \mathcal { L } ( \mathbf { F } ^ { 2 } )$ is defined by

$$
T (w, z) = (- z, w).
$$

(a) Find the eigenvalues and eigenvectors of $T \operatorname { i f } \mathbf { F } = \mathbf { R }$

(b) Find the eigenvalues and eigenvectors of $T \ { \mathrm { i f } } \ \mathbf { F } = \mathbf { C } .$

Solution

(a) If $\textbf { F } = \textbf { R }$ , then $T$ is a counterclockwise rotation by $9 0 ^ { \circ }$ about the origin in ${ \bf R } ^ { 2 }$ . An operator has an eigenvalue if and only if there exists a nonzero vector in its domain that gets sent by the operator to a scalar multiple of itself. A $9 0 ^ { \circ }$ counterclockwise rotation of a nonzero vector in ${ \bf R } ^ { 2 }$ obviously never equals a scalar multiple of itself. Conclusion: if $\mathbf { F } = \mathbf { R }$ , then $T$ has no eigenvalues (and thus has no eigenvectors).

(b) To find eigenvalues of $T ,$ we must find the scalars - such that

$$
T (w, z) = \lambda (w, z)
$$

has some solution other than $w = z = 0$ . The equation above is equivalent to the simultaneous equations

5.9

$$
- z = \lambda w, \quad w = \lambda z.
$$

Substituting the value for w given by the second equation into the first equation gives

$$
- z = \lambda^ {2} z.
$$

Now $z$ cannot equal 0 [otherwise 5.9 implies that $w = 0$ ; we are looking for solutions to 5.9 where $( w , z )$ is not the 0 vector], so the equation above leads to the equation

$$
- 1 = \lambda^ {2}.
$$

The solutions to this equation are $\lambda = i$ and $\lambda = - i$ . You should be able to verify easily that i and i are eigenvalues of T. Indeed, the eigenvectors corresponding to the eigenvalue i are the vectors of the form $( w , - w i )$ , with $w \in \mathbf { C }$ and $w \ne 0$ , and the eigenvectors corresponding to the eigenvalue i are the vectors of the form $( w , w i )$ with $w \in \mathbf { C }$ and w $\neq 0$

Now we show that eigenvectors corresponding to distinct eigenvalues are linearly independent.

## 5.10 Linearly independent eigenvectors

Let $T \in { \mathcal { L } } ( V )$ . Suppose $\lambda _ { 1 } , \ldots , \lambda _ { m }$ are distinct eigenvalues of $T$ and $\nu _ { 1 } , \ldots , \nu _ { m }$ are corresponding eigenvectors. Then $\nu _ { 1 } , \ldots , \nu _ { m }$ is linearly independent.

Proof Suppose $\nu _ { 1 } , \ldots , \nu _ { m }$ is linearly dependent. Let k be the smallest positive integer such that

## 5.11

$$
v _ {k} \in \mathrm{span} (v _ {1}, \ldots , v _ {k - 1});
$$

the existence of $k$ with this property follows from the Linear Dependence Lemma (2.21). Thus there exist $a _ { 1 } , \dotsc , a _ { k - 1 } \in \mathbf { F }$ such that

## 5.12

$$
v _ {k} = a _ {1} v _ {1} + \dots + a _ {k - 1} v _ {k - 1}.
$$

Apply T to both sides of this equation, getting

$$
\lambda_ {k} v _ {k} = a _ {1} \lambda_ {1} v _ {1} + \dots + a _ {k - 1} \lambda_ {k - 1} v _ {k - 1}.
$$

Multiply both sides of 5.12 by $\lambda _ { k }$ and then subtract the equation above, getting

$$
0 = a _ {1} (\lambda_ {k} - \lambda_ {1}) v _ {1} + \dots + a _ {k - 1} (\lambda_ {k} - \lambda_ {k - 1}) v _ {k - 1}.
$$

Because we chose $k$ to be the smallest positive integer satisfying 5.11, $\nu _ { 1 } , \ldots , \nu _ { k - 1 }$ is linearly independent. Thus the equation above implies that all the $a \mathrm { { ' s } }$ are 0 (recall that $\lambda _ { k }$ is not equal to any of $\lambda _ { 1 } , \ldots , \lambda _ { k - 1 } )$ . However, this means that $\nu _ { k }$ equals 0 (see 5.12), contradicting our hypothesis that $\nu _ { k }$ is an eigenvector. Therefore our assumption that $\nu _ { 1 } , \ldots , \nu _ { m }$ is linearly dependent was false. ■

The corollary below states that an operator cannot have more distinct eigenvalues than the dimension of the vector space on which it acts.

## 5.13 Number of eigenvalues

Suppose V is finite-dimensional. Then each operator on V has at most dim V distinct eigenvalues.

Proof Let $T \in { \mathcal { L } } ( V )$ . Suppose $\lambda _ { 1 } , \ldots , \lambda _ { m }$ are distinct eigenvalues of $T .$ Let $\nu _ { 1 } , \ldots , \nu _ { m }$ be corresponding eigenvectors. Then 5.10 implies that the list $\nu _ { 1 } , \ldots , \nu _ { m }$ is linearly independent. Thus $m \leq \dim V$ (see 2.23), as desired.

## Restriction and Quotient Operators

If $T \in { \mathcal { L } } ( V )$ and U is a subspace of V invariant under $T ,$ then $U$ determines two other operators $T | _ { U } \in { \mathcal { L } } ( U )$ and $T / U \in { \mathcal { L } } ( V / U )$ in a natural way, as defined below.

## 5.14 Definition $T | _ { U }$ and $T / U$

Suppose $T \in { \mathcal { L } } ( V )$ and U is a subspace of V invariant under $T .$

<sub>-</sub> The restriction operator $T | _ { U } \in { \mathcal { L } } ( U )$ is defined by

$$
T | _ {U} (u) = T u
$$

for $u \in U .$

<sub>-</sub> The quotient operator $T / U \in { \mathcal { L } } ( V / U )$ is defined by

$$
(T / U) (v + U) = T v + U
$$

$$
\mathrm{for} v \in V.
$$

For both the operators defined above, it is worthwhile to pay attention to their domains and to spend a moment thinking about why they are well defined as operators on their domains. First consider the restriction operator $T | _ { U } \in { \mathcal { L } } ( U )$ , which is $T$ with its domain restricted to $U ,$ thought of as mapping into $U$ instead of into $V .$ The condition that $U$ is invariant under $T$ is what allows us to think of $T | _ { U }$ as an operator on $U ,$ meaning a linear map into the same space as the domain, rather than as simply a linear map from one vector space to another vector space.

To show that the definition above of the quotient operator makes sense, we need to verify that if $\nu + U = w + U ,$ , then $T \nu + U = T w + U .$ . Hence suppose $\nu + U = w + U .$ . Thus $\nu - w \in U$ (see 3.85). Because $U$ is invariant under $T ,$ we also have $T ( \nu - w ) \in U ,$ , which implies that $T \nu - T w \in U ,$ which implies that $T \nu + U = T w + U ,$ as desired.

Suppose T is an operator on a finite-dimensional vector space V and $U$ is a subspace of $V$ invariant under $T ,$ with $U \neq \{ 0 \}$ and $U \neq V .$ In some sense, we can learn about $T$ by studying the operators $T | _ { U }$ and $T / U ,$ , each of which is an operator on a vector space with smaller dimension than $V .$ For example, proof 2 of 5.27 makes nice use of $T / U .$

However, sometimes $T | _ { U }$ and $T / U$ do not provide enough information about $T .$ In the next example, both $T | _ { U }$ and $T / U$ are $_ 0$ even though $T$ is not the 0 operator.

5.15 Example Define an operator $T \in \mathcal { L } ( \mathbf { F } ^ { 2 } )$ / by $T ( x , y ) = ( y , 0 )$ . Let $U = \{ ( x , 0 ) : x \in \mathbf { F } \}$ . Show that

(a) U is invariant under T and $T | _ { U }$ is the 0 operator on $U$ ;

(b) there does not exist a subspace W of $\mathbf { F } ^ { 2 }$ that is invariant under T and such that $\mathbf { F } ^ { 2 } = U \oplus W$ ;

(c) $T / U$ is the 0 operator on $\mathbf { F } ^ { 2 } / U .$

Solution

(a) For $( x , 0 ) \in U ,$ we have $T ( x , 0 ) = ( 0 , 0 ) \in U$ . Thus U is invariant under T and $T | _ { U }$ is the 0 operator on U.

(b) Suppose W is a subspace of V such that $\mathbf { F } ^ { 2 } = { \boldsymbol { U } } \oplus { \boldsymbol { W } } .$ . Because dim $\mathbf { F } ^ { 2 } = 2$ and dim $U = 1$ , we have dim W 1. If W were invariant under T, then each nonzero vector in W would be an eigenvector of T. However, it is easy to see that 0 is the only eigenvalue of T and that all eigenvectors of T are in U. Thus W is not invariant under T.

(c) For $( x , y ) \in \mathbf { F } ^ { 2 }$ , we have

$$
\begin{array}{c} (T / U) \bigl ((x, y) + U \bigr) = T (x, y) + U \\ = (y, 0) + U \\ = 0 + U, \end{array}
$$

where the last equality holds because $( y , 0 ) \in U .$ The equation above shows that $T / U$ is the 0 operator.

## EXERCISES 5.A

1 Suppose $T \in { \mathcal { L } } ( V )$ and U is a subspace of V.

(a) Prove that if $U \subset$ null T, then U is invariant under T.

(b) Prove that if range $T \subset U ,$ then U is invariant under T.

2 Suppose S; $T \in { \mathcal { L } } ( V )$ are such that $S T = T S$ . Prove that null S is invariant under T.

3 Suppose S; $T \in { \mathcal { L } } ( V )$ are such that $S T = T S$ . Prove that range S is invariant under T.

4 Suppose that $T \in { \mathcal { L } } ( V )$ and $U _ { 1 } , \dots , U _ { m }$ are subspaces of V invariant under T. Prove that $U _ { 1 } + \cdots + U _ { m }$ is invariant under T.

5 Suppose $T \in { \mathcal { L } } ( V )$ . Prove that the intersection of every collection of subspaces of V invariant under T is invariant under T.

6 Prove or give a counterexample: if V is finite-dimensional and U is a subspace of V that is invariant under every operator on V, then $U = \{ 0 \}$ or $U = V .$

7 Suppose $T \in \mathcal { L } ( { \bf R } ^ { 2 } )$ is defined by $T ( x , y ) \ = \ ( - 3 y , x )$ . Find the eigenvalues of T.

8 Define $T \in \mathcal { L } ( \mathbf { F } ^ { 2 } )$ by

$$
T (w, z) = (z, w).
$$

Find all eigenvalues and eigenvectors of T.

9 Define $T \in \mathcal { L } ( \mathbf { F } ^ { 3 } )$ by

$$
T (z _ {1}, z _ {2}, z _ {3}) = (2 z _ {2}, 0, 5 z _ {3}).
$$

Find all eigenvalues and eigenvectors of T.

10 Define $T \in { \mathcal { L } } ( \mathbf { F } ^ { n } )$ by

$$
T (x _ {1}, x _ {2}, x _ {3}, \dots , x _ {n}) = (x _ {1}, 2 x _ {2}, 3 x _ {3}, \dots , n x _ {n}).
$$

(a) Find all eigenvalues and eigenvectors of T.

(b) Find all invariant subspaces of T.

Define $T \colon { \mathcal { P } } ( \mathbf { R } ) \  \ { \mathcal { P } } ( \mathbf { R } )$ by $T p \ = \ p ^ { \prime } .$ Find all eigenvalues and eigenvectors of T.

12 Define $T \in \mathcal { L } \big ( \mathcal { P } _ { 4 } ( { \bf R } ) \big )$ by

$$
(T p) (x) = x p ^ {\prime} (x)
$$

for all $x \in \mathbf { R }$ . Find all eigenvalues and eigenvectors of T.

13 Suppose V is finite-dimensional, $T \in { \mathcal { L } } ( V )$ , and $\lambda \in \mathbf { F }$ . Prove that there exists $\alpha \in \mathbf { F }$ such that $\begin{array} { r } { | \alpha - \lambda | < \frac { 1 } { 1 0 0 0 } } \end{array}$ and $T - \alpha I$ is invertible.

Suppose $V = U \oplus W ,$ where U and W are nonzero subspaces of V. Define $P \in { \mathcal { L } } ( V )$ by $P ( u + w ) = u$ for $u \in U$ and $w \in W .$ Find all eigenvalues and eigenvectors of P .

15 Suppose $T \in { \mathcal { L } } ( V )$ . Suppose $S \in { \mathcal { L } } ( V )$ is invertible.

(a) Prove that T and $S ^ { - 1 } T S$ have the same eigenvalues.

(b) What is the relationship between the eigenvectors of T and the eigenvectors of $S ^ { - 1 } T S ?$

Suppose V is a complex vector space, $T \in { \mathcal { L } } ( V )$ , and the matrix of T with respect to some basis of V contains only real entries. Show that if - is an eigenvalue of T, then so is $\bar { \lambda }$ .

Give an example of an operator $T \in \mathcal { L } ( \mathbf { R } ^ { 4 } )$ such that T has no (real) eigenvalues.

18 Show that the operator $T \in { \mathcal { L } } ( \mathbf { C } ^ { \infty } )$ defined by

$$
T (z _ {1}, z _ {2}, \ldots) = (0, z _ {1}, z _ {2}, \ldots)
$$

has no eigenvalues.

Suppose n is a positive integer and $T \in { \mathcal { L } } ( \mathbf { F } ^ { n } )$ is defined by

$$
T (x _ {1}, \dots , x _ {n}) = (x _ {1} + \dots + x _ {n}, \dots , x _ {1} + \dots + x _ {n});
$$

in other words, T is the operator whose matrix (with respect to the standard basis) consists of all $1 { \mathrm { : } } \mathrm { s }$ . Find all eigenvalues and eigenvectors of T.

Find all eigenvalues and eigenvectors of the backward shift operator $T \in { \mathcal { L } } ( \mathbf { F } ^ { \infty } )$ defined by

$$
T (z _ {1}, z _ {2}, z _ {3}, \dots) = (z _ {2}, z _ {3}, \dots).
$$

Suppose $T \in { \mathcal { L } } ( V )$ is invertible.

(a) Suppose $\lambda \in \mathbf { F }$ with $\lambda \neq 0$ . Prove that - is an eigenvalue of $T$ if and only if $\frac { 1 } { \lambda }$ is an eigenvalue of $T ^ { - 1 }$

(b) Prove that $T$ and $T ^ { - 1 }$ have the same eigenvectors.

Suppose $T \in { \mathcal { L } } ( V )$ and there exist nonzero vectors v and w in V such that

$$
T v = 3 w \quad \text { and } \quad T w = 3 v.
$$

Prove that 3 or 3 is an eigenvalue of T.

Suppose V is finite-dimensional and S; $T \in { \mathcal { L } } ( V )$ . Prove that $S T$ and $T S$ have the same eigenvalues.

24 Suppose A is an $n { \mathrm { - } } \mathbf { b } \mathbf { y } { \mathrm { - } } n$ matrix with entries in F. Define $T \in { \mathcal { L } } ( \mathbf { F } ^ { n } )$ by $T x = A x$ , where elements of $\mathbf { F } ^ { n }$ are thought of as n-by-1 column vectors.

(a) Suppose the sum of the entries in each row of A equals 1. Prove that 1 is an eigenvalue of T.

(b) Suppose the sum of the entries in each column of A equals 1. Prove that 1 is an eigenvalue of T.

Suppose $T \in { \mathcal { L } } ( V )$ and u; v are eigenvectors of T such that $u + \nu$ is also an eigenvector of T. Prove that u and v are eigenvectors of T corresponding to the same eigenvalue.

26 Suppose $T \in { \mathcal { L } } ( V )$ is such that every nonzero vector in V is an eigenvector of T. Prove that T is a scalar multiple of the identity operator.

27 Suppose V is finite-dimensional and $T \in { \mathcal { L } } ( V )$ is such that every subspace of V with dimension dim $V - 1$ is invariant under T. Prove that $T$ is a scalar multiple of the identity operator.

28 Suppose V is finite-dimensional with dim $V \geq 3$ and $T \in { \mathcal { L } } ( V )$ is such that every 2-dimensional subspace of V is invariant under T. Prove that T is a scalar multiple of the identity operator.

29 Suppose $T \in { \mathcal { L } } ( V )$ and dim range $T = k$ . Prove that T has at most $k + 1$ distinct eigenvalues.

30 Suppose $T \in \mathcal { L } ( { \mathbf { R } } ^ { 3 } )$ and 4, 5, and $\sqrt { 7 }$ are eigenvalues of T. Prove that there exists $\boldsymbol { x } \in \mathbf { R } ^ { 3 }$ such that $T x - 9 x = ( - 4 , 5 , \sqrt { 7 } )$

31 Suppose V is finite-dimensional and $\nu _ { 1 } , \ldots , \nu _ { m }$ is a list of vectors in V. Prove that $\nu _ { 1 } , \ldots , \nu _ { m }$ is linearly independent if and only if there exists $T \in { \mathcal { L } } ( V )$ such that $\nu _ { 1 } , \ldots , \nu _ { m }$ are eigenvectors of T corresponding to distinct eigenvalues.

Suppose $\lambda _ { 1 } , \ldots , \lambda _ { n }$ is a list of distinct real numbers. Prove that the list $e ^ { \lambda _ { 1 } x } , \ldots , e ^ { \lambda _ { n } x }$ is linearly independent in the vector space of real-valued functions on R.

Hint: Let $V = \operatorname { s p a n } ( e ^ { \lambda _ { 1 } x } , \dots , e ^ { \lambda _ { n } x } )$ , and define an operator $T \in { \mathcal { L } } ( V )$ by $T f = f ^ { \prime } .$ - Find eigenvalues and eigenvectors of T.

Suppose $T \in { \mathcal { L } } ( V )$ . Prove that $T / ( \mathrm { r a n g e } T ) = 0$

Suppose $T \in { \mathcal { L } } ( V )$ . Prove that $T / ( \mathrm { n u l l } T )$ is injective if and only if .null T/ \ .range T/ <sub>D</sub> f0g.

35 Suppose V is finite-dimensional, $T \in { \mathcal { L } } ( V )$ , and U is invariant under T. Prove that each eigenvalue of $T / U$ is an eigenvalue of T.

[The exercise below asks you to verify that the hypothesis that V is finite-dimensional is neededfor the exercise above.]

36 Give an example of a vector space V, an operator $T ~ \in ~ { \mathcal { L } } ( V )$ , and a subspace U of V that is invariant under T such that $T / U$ has an eigenvalue that is not an eigenvalue of T.

## 5.B Eigenvectors and Upper-Triangular Matrices

## Polynomials Applied to Operators

The main reason that a richer theory exists for operators (which map a vector space into itself) than for more general linear maps is that operators can be raised to powers. We begin this section by defining that notion and the key concept of applying a polynomial to an operator.

If $T \in { \mathcal { L } } ( V )$ , then $T T$ makes sense and is also in ${ \mathcal { L } } ( V )$ . We usually write $T ^ { 2 }$ instead of TT. More generally, we have the following definition.

## 5.16 Definition $T ^ { m }$

Suppose $T \in { \mathcal { L } } ( V )$ and m is a positive integer.

\- $T ^ { m }$ is defined by

$$
T ^ {m} = \underbrace {T \cdots T} _ {m \text { times}}.
$$

\- $T ^ { 0 }$ is defined to be the identity operator I on $V .$

\- If T is invertible with inverse $T ^ { - 1 }$ , then $T ^ { - m }$ is defined by

$$
T ^ {- m} = (T ^ {- 1}) ^ {m}.
$$

You should verify that if T is an operator, then

$$
T ^ {m} T ^ {n} = T ^ {m + n} \quad \text { and } \quad (T ^ {m}) ^ {n} = T ^ {m n},
$$

where m and n are allowed to be arbitrary integers if T is invertible and nonnegative integers if T is not invertible.

## 5.17 Definition $p ( T )$

Suppose $T \in { \mathcal { L } } ( V )$ and $p \in { \mathcal { P } } ( \mathbf { F } )$ is a polynomial given by

$$
p (z) = a _ {0} + a _ {1} z + a _ {2} z ^ {2} + \dots + a _ {m} z ^ {m}
$$

for $z \in \mathbf { F }$ . Then $p ( T )$ is the operator defined by

$$
p (T) = a _ {0} I + a _ {1} T + a _ {2} T ^ {2} + \dots + a _ {m} T ^ {m}.
$$

This is a new use of the symbol $p$ because we are applying it to operators, not just elements of F.

5.18 Example Suppose $D \in \mathcal { L } \big ( \mathcal { P } ( \mathbf { R } ) \big )$ is the differentiation operator defined by $D q = q ^ { \prime }$ and $p$ - is the polynomial defined by $p ( x ) = 7 - 3 x + 5 x ^ { 2 }$ Then $p ( D ) = 7 I - 3 D + 5 D ^ { 2 }$ ; thus

$$
(p (D)) q = 7 q - 3 q ^ {\prime} + 5 q ^ {\prime \prime}
$$

for every $q \in { \mathcal { P } } ( \mathbf { R } )$

If we fix an operator $T \in { \mathcal { L } } ( V )$ , then the function from ${ \mathcal { P } } ( \mathbf { F } )$ to ${ \mathcal { L } } ( V )$ given by $p \mapsto p ( T )$ is linear, as you should verify.

## 5.19 Definition product ofpolynomials

If $p , q \in { \mathcal { P } } ( \mathbf { F } )$ , then $p q \in { \mathcal { P } } ( \mathbf { F } )$ is the polynomial defined by

$$
(p q) (z) = p (z) q (z)
$$

for $z \in \mathbf { F }$ .

Any two polynomials of an operator commute, as shown below.

## 5.20 Multiplicative properties

Suppose $p , q \in { \mathcal { P } } ( \mathbf { F } )$ and $T \in { \mathcal { L } } ( V )$ Then

(a) $( p q ) ( T ) = p ( T ) q ( T )$ ;

Part (a) holds because when expanding a product ofpolynomials using the distributive property, it does not matter whether the sym-$b o l \ i s \ z \ o r \ T .$

(b) $p ( T ) q ( T ) = q ( T ) p ( T ) .$

Proof

(a) Suppose $\textstyle p ( z ) = \sum _ { j = 0 } ^ { m } a _ { j } z ^ { j }$ and $\begin{array} { r } { q ( z ) = \sum _ { k = 0 } ^ { n } b _ { k } z ^ { k } } \end{array}$ for $z \in \textbf { F }$ Then

$$
(p q) (z) = \sum_ {j = 0} ^ {m} \sum_ {k = 0} ^ {n} a _ {j} b _ {k} z ^ {j + k}.
$$

Thus

$$
\begin{array}{l} (p q) (T) = \sum_ {j = 0} ^ {m} \sum_ {k = 0} ^ {n} a _ {j} b _ {k} T ^ {j + k} \\ \qquad = \Big (\sum_ {j = 0} ^ {m} a _ {j} T ^ {j} \Big) \Big (\sum_ {k = 0} ^ {n} b _ {k} T ^ {k} \Big) \\ \qquad = p (T) q (T). \end{array}
$$

(b) Part (a) implies $p ( T ) q ( T ) = ( p q ) ( T ) = ( q p ) ( T ) = q ( T ) p ( T )$

## Existence of Eigenvalues

Now we come to one of the central results about operators on complex vector spaces.

## 5.21 Operators on complex vector spaces have an eigenvalue

Every operator on a finite-dimensional, nonzero, complex vector space has an eigenvalue.

Proof Suppose V is a complex vector space with dimension $n > 0$ and $T \in { \mathcal { L } } ( V )$ . Choose $\nu \in V$ with $\nu \neq 0$ . Then

$$
v, T v, T ^ {2} v, \ldots , T ^ {n} v
$$

is not linearly independent, because V has dimension n and we have $n + 1$ vectors. Thus there exist complex numbers $a _ { 0 } , \ldots , a _ { n }$ , not all 0, such that

$$
0 = a _ {0} v + a _ {1} T v + \dots + a _ {n} T ^ {n} v.
$$

Note that $a _ { 1 } , \ldots , a _ { n }$ cannot all be 0, because otherwise the equation above would become $0 = a _ { 0 } \nu _ { \cdot }$ , which would force $a _ { 0 }$ also to be 0.

Make the $\boldsymbol { a } ^ { \prime } \boldsymbol { \mathrm { s } }$ the coefficients of a polynomial, which by the Fundamental Theorem of Algebra (4.14) has a factorization

$$
a _ {0} + a _ {1} z + \dots + a _ {n} z ^ {n} = c (z - \lambda_ {1}) \dots (z - \lambda_ {m}),
$$

where c is a nonzero complex number, each $\lambda _ { j }$ is in C, and the equation holds for all $z \in \mathbf { C }$ (here m is not necessarily equal to n, because $a _ { n }$ may equal 0). We then have

$$
\begin{array}{l} 0 = a _ {0} v + a _ {1} T v + \dots + a _ {n} T ^ {n} v \\ \qquad = (a _ {0} I + a _ {1} T + \dots + a _ {n} T ^ {n}) v \\ \qquad = c (T - \lambda_ {1} I) \dots (T - \lambda_ {m} I) v. \end{array}
$$

Thus $T - \lambda _ { j } I$ is not injective for at least one j . In other words, $T$ has an eigenvalue.

The proof above depends on the Fundamental Theorem of Algebra, which is typical of proofs of this result. See Exercises 16 and 17 for possible ways to rewrite the proof above using the idea of the proof in a slightly different form.

## Upper-Triangular Matrices

In Chapter 3 we discussed the matrix of a linear map from one vector space to another vector space. That matrix depended on a choice of a basis of each of the two vector spaces. Now that we are studying operators, which map a vector space to itself, the emphasis is on using only one basis.

## 5.22 Definition matrix ofan operator, ${ \mathcal { M } } ( T )$

Suppose $T \in { \mathcal { L } } ( V )$ and $\nu _ { 1 } , \ldots , \nu _ { n }$ is a basis of V. The matrix of T with respect to this basis is the n-by-n matrix

$$
\mathcal {M} (T) = \left( \begin{array}{c c c} A _ {1, 1} & \ldots & A _ {1, n} \\ \vdots & & \vdots \\ A _ {n, 1} & \ldots & A _ {n, n} \end{array} \right)
$$

whose entries $A _ { j , k }$ are defined by

$$
T v _ {k} = A _ {1, k} v _ {1} + \dots + A _ {n, k} v _ {n}.
$$

If the basis is not clear from the context, then the notation $\mathcal { M } \big ( T , ( \nu _ { 1 } , \dots , \nu _ { n } ) \big )$ is used.

Note that the matrices of operators are square arrays, rather than the more general rectangular arrays that we considered earlier for linear maps.

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
The $k^{th}$ column of the matrix $\mathcal{M}(T)$ is formed from the coefficients used to write $Tv_{k}$ as a linear combination of $v_{1},\ldots ,v_{n}$.
</div>

If T is an operator on $\mathbf { F } ^ { n }$ and no basis is specified, assume that the basis in question is the standard one (where the $j ^ { \mathrm { t h } }$ basis vector is 1 in the $j ^ { \mathrm { t h } }$ slot and 0 in all the other slots). You can

then think of the $j ^ { \mathrm { t h } }$ column of ${ \mathcal { M } } ( T )$ as $T$ applied to the $j ^ { \mathrm { t h } }$ basis vector.

5.23 Example Define $T \in \mathcal { L } ( \mathbf { F } ^ { 3 } )$ by $T ( x , y , z ) = ( 2 x + y , 5 y + 3 z , 8 z )$ Then

$$
\mathcal {M} (T) = \left( \begin{array}{c c c} 2 & 1 & 0 \\ 0 & 5 & 3 \\ 0 & 0 & 8 \end{array} \right).
$$

A central goal of linear algebra is to show that given an operator $T \in { \mathcal { L } } ( V )$ there exists a basis of $V$ with respect to which $T$ has a reasonably simple matrix. To make this vague formulation a bit more precise, we might try to choose a basis of V such that ${ \mathcal { M } } ( T )$ has many $0 ^ { \prime } s$

If V is a finite-dimensional complex vector space, then we already know enough to show that there is a basis of V with respect to which the matrix of T has $0 \mathrm { { ^ , } s }$ everywhere in the first column, except possibly the first entry. In other words, there is a basis of V with respect to which the matrix of T looks like

$$
\left( \begin{array}{c c c c} \lambda & & \\ 0 & * & \\ \vdots & & \\ 0 & & \end{array} \right);
$$

here the denotes the entries in all the columns other than the first column. To prove this, let - be an eigenvalue of $T$ (one exists by 5.21) and let v be a corresponding eigenvector. Extend v to a basis of V. Then the matrix of $T$ with respect to this basis has the form above.

Soon we will see that we can choose a basis of V with respect to which the matrix of T has even more $0 ^ { \circ } \mathrm { s }$

## 5.24 Definition diagonal ofa matrix

The diagonal of a square matrix consists of the entries along the line from the upper left corner to the bottom right corner.

For example, the diagonal of the matrix in 5.23 consists of the entries 2; 5; 8.

## 5.25 Definition upper-triangular matrix

A matrix is called upper triangular if all the entries below the diagonal equal 0.

For example, the matrix in 5.23 is upper triangular.

Typically we represent an upper-triangular matrix in the form

$$
\left( \begin{array}{c c c} \lambda_ {1} & & * \\ & \ddots & \\ 0 & & \lambda_ {n} \end{array} \right);
$$

the 0 in the matrix above indicates that all entries below the diagonal in this n-by-n matrix equal 0. Uppertriangular matrices can be considered reasonably simple—for n large, almost half its entries in an n-by-n uppertriangular matrix are 0.

We often use to denote matrix entries that we do not know about or that are irrelevant to the questions being discussed.

The following proposition demonstrates a useful connection between upper-triangular matrices and invariant subspaces.

## 5.26 Conditions for upper-triangular matrix

Suppose $T \in { \mathcal { L } } ( V )$ and $\nu _ { 1 } , \ldots , \nu _ { n }$ is a basis of V. Then the following are equivalent:

(a) the matrix of T with respect to $\nu _ { 1 } , \ldots , \nu _ { n }$ is upper triangular;

(b) $T \nu _ { j } \in \operatorname { s p a n } ( \nu _ { 1 } , \dots , \nu _ { j } ) { \mathrm { ~ f o r ~ e a c h ~ } } j = 1 , \dots , n ;$

(c) $\operatorname { s p a n } ( \nu _ { 1 } , \ldots , \nu _ { j } )$ is invariant under T for each $j = 1 , \dots , n$

Proof The equivalence of (a) and (b) follows easily from the definitions and a moment’s thought. Obviously (c) implies (b). Hence to complete the proof, we need only prove that (b) implies (c).

Thus suppose (b) holds. Fix $j \in \{ 1 , \dotsc , n \}$ . From (b), we know that

$$
T v _ {1} \in \operatorname{span} (v _ {1}) \subset \operatorname{span} (v _ {1}, \dots , v _ {j});
$$

$$
T v _ {2} \in \operatorname{span} (v _ {1}, v _ {2}) \subset \operatorname{span} (v _ {1}, \dots , v _ {j});
$$

$$
T v _ {j} \in \operatorname{span} (v _ {1}, \dots , v _ {j}).
$$

Thus if v is a linear combination of $\nu _ { 1 } , \dots , \nu _ { j }$ , then

$$
T v \in \operatorname{span} (v _ {1}, \dots , v _ {j}).
$$

In other words, span $( \nu _ { 1 } , \ldots , \nu _ { j } )$ is invariant under T, completing the proof.

The next result does not hold on real vector spaces, because thefirst vector in a basis with respect to which an operator has an uppertriangular matrix is an eigenvector of the operator. Thus if an operator on a real vector space has no eigenvalues [see 5.8(a) for an example], then there is no basis with respect to which the operator has an upper-triangular matrix.

Now we can prove that for each operator on a finite-dimensional complex vector space, there is a basis of the vector space with respect to which the matrix of the operator has only 0’s below the diagonal. In Chapter 8 we will improve even this result.

Sometimes more insight comes from seeing more than one proof of a theorem. Thus two proofs are presented of the next result. Use whichever appeals more to you.

## 5.27 Over C, every operator has an upper-triangular matrix

Suppose V is a finite-dimensional complex vector space and $T \in { \mathcal { L } } ( V )$ Then T has an upper-triangular matrix with respect to some basis of V.

Proof 1 We will use induction on the dimension of V. Clearly the desired result holds if dim $V = 1$

Suppose now that dim $V > 1$ and the desired result holds for all complex vector spaces whose dimension is less than the dimension of V. Let - be any eigenvalue of T (5.21 guarantees that T has an eigenvalue). Let

$$
U = \mathrm{range} (T - \lambda I).
$$

Because $T - \lambda I$ is not surjective (see 3.69), dim $U \ <$ dim V. Furthermore, U is invariant under T. To prove this, suppose $u \in U .$ . Then

$$
T u = (T - \lambda I) u + \lambda u.
$$

Obviously $( T - \lambda I ) u \in U$ (because U equals the range of $T - \lambda I )$ and $\lambda u \in U$ . Thus the equation above shows that $T u \in U .$ . Hence U is invariant under T, as claimed.

Thus $T | _ { U }$ is an operator on U. By our induction hypothesis, there is a basis $u _ { 1 } , \ldots , u _ { m }$ of U with respect to which $T | _ { U }$ has an upper-triangular matrix. Thus for each j we have (using 5.26)

## 5.28

$$
T u _ {j} = (T | _ {U}) (u _ {j}) \in \operatorname{span} (u _ {1}, \dots , u _ {j}).
$$

Extend $u _ { 1 } , \ldots , u _ { m }$ to a basis $u _ { 1 } , \ldots , u _ { m } , \nu _ { 1 } , \ldots , \nu _ { n }$ of V. For each $k$ , we have

$$
T v _ {k} = (T - \lambda I) v _ {k} + \lambda v _ {k}.
$$

The definition of U shows that $( T - \lambda I ) \nu _ { k } \in U = \operatorname { s p a n } ( u _ { 1 } , \dots , u _ { m } )$ . Thus the equation above shows that

## 5.29

$$
T v _ {k} \in \operatorname{span} (u _ {1}, \dots , u _ {m}, v _ {1}, \dots , v _ {k}).
$$

From 5.28 and 5.29, we conclude (using 5.26) that T has an uppertriangular matrix with respect to the basis $u _ { 1 } , \ldots , u _ { m } , \nu _ { 1 } , \ldots , \nu _ { n }$ of $V ,$ as desired. ■

Proof 2 We will use induction on the dimension of V. Clearly the desired result holds if dim $V = 1$

Suppose now that dim $V = n > 1$ and the desired result holds for all complex vector spaces whose dimension is $n - 1$ . Let $\nu _ { 1 }$ be any eigenvector of $T$ (5.21 guarantees that T has an eigenvector). Let $U = \operatorname { s p a n } ( \nu _ { 1 } )$ . Then U is an invariant subspace of T and dim $U = 1$

Because dim $V / U = n - 1$ (see 3.89), we can apply our induction hypothesis to $T / U \in { \mathcal { L } } ( V / U )$ . Thus there is a basis $\nu _ { 2 } + U , \ldots , \nu _ { n } + U$ of $V / U$ such that $T / U$ has an upper-triangular matrix with respect to this basis. Hence by 5.26,

$$
(T / U) (v _ {j} + U) \in \operatorname{span} (v _ {2} + U, \dots , v _ {j} + U)
$$

for each $j = 2 , \ldots , n$ . Unraveling the meaning of the inclusion above, we see that

$$
T v _ {j} \in \operatorname{span} (v _ {1}, \dots , v _ {j})
$$

for each $j = 1 , \dotsc , n$ . Thus by 5.26, $T$ has an upper-triangular matrix with respect to the basis $\nu _ { 1 } , \ldots , \nu _ { n }$ of $V ,$ as desired (it is easy to verify that $\nu _ { 1 } , \ldots , \nu _ { n }$ is a basis of V; see Exercise 13 in Section 3.E for a more general result).

How does one determine from looking at the matrix of an operator whether the operator is invertible? If we are fortunate enough to have a basis with respect to which the matrix of the operator is upper triangular, then this problem becomes easy, as the following proposition shows.

## 5.30 Determination of invertibility from upper-triangular matrix

Suppose $T \in { \mathcal { L } } ( V )$ has an upper-triangular matrix with respect to some basis of V. Then T is invertible if and only if all the entries on the diagonal of that upper-triangular matrix are nonzero.

Proof Suppose $\nu _ { 1 } , \ldots , \nu _ { n }$ is a basis of V with respect to which T has an upper-triangular matrix

$$
\mathcal {M} (T) = \left( \begin{array}{c c c c} \lambda_ {1} & & & * \\ & \lambda_ {2} & & \\ & & \ddots & \\ 0 & & & \lambda_ {n} \end{array} \right).\tag{5.31}
$$

We need to prove that T is invertible if and only if all the $\lambda _ { j } \mathrm { ^ { \circ } s }$ are nonzero.

First suppose the diagonal entries $\lambda _ { 1 } , \ldots , \lambda _ { n }$ are all nonzero. The uppertriangular matrix in 5.31 implies that $T \nu _ { 1 } = \lambda _ { 1 } \nu _ { 1 }$ . Because $\lambda _ { 1 } \neq 0$ , we have $T ( \nu _ { 1 } / \lambda _ { 1 } ) = \nu _ { 1 }$ ; thus $\nu _ { 1 } ~ \in$ range T.

Now

$$
T (v _ {2} / \lambda_ {2}) = a v _ {1} + v _ {2}
$$

for some $a \in \mathbf { F }$ . The left side of the equation above and $a \nu _ { 1 }$ are both in range $T$ ; thus $\nu _ { 2 } \in$ range $T .$

Similarly, we see that

$$
T (v _ {3} / \lambda_ {3}) = b v _ {1} + c v _ {2} + v _ {3}
$$

for some $b , c \in \mathbf { F }$ . The left side of the equation above and $b \nu _ { 1 } , c \nu _ { 2 }$ are all in range $T$ ; thus $\nu _ { 3 } \in$ range T.

Continuing in this fashion, we conclude that $\nu _ { 1 } , . . . , \nu _ { n } \in \mathrm { r a n g e } T .$ Because $\nu _ { 1 } , \ldots , \nu _ { n }$ is a basis of $V ,$ this implies that range $T = V .$ In other words, $T$ is surjective. Hence $T$ is invertible (by 3.69), as desired.

To prove the other direction, now suppose that T is invertible. This implies that $\lambda _ { 1 } \neq 0$ , because otherwise we would have $T \nu _ { 1 } = 0$

Let $1 < j \le n$ , and suppose $\lambda _ { j } = 0$ . Then 5.31 implies that T maps $\operatorname { s p a n } ( \nu _ { 1 } , \ldots , \nu _ { j } )$ into span $\left( \nu _ { 1 } , \ldots , \nu _ { j - 1 } \right)$ . Because

dim span.v1; : : : ; v<sub>j</sub> / <sub>D</sub> j and dim span $( \nu _ { 1 } , . . . , \nu _ { j - 1 } ) = j - 1$

this implies that T restricted to dim span $( \nu _ { 1 } , \ldots , \nu _ { j } )$ is not injective (by 3.23). Thus there exists $\nu \in \operatorname { s p a n } ( \nu _ { 1 } , \ldots , \nu _ { j } )$ such that $\nu \neq 0$ and $T \nu = 0$ . Thus $T$ is not injective, which contradicts our hypothesis (for this direction) that $T$ is invertible. This contradiction means that our assumption that $\lambda _ { j } = 0$ must be false. Hence $\lambda _ { j } \neq 0$ , as desired. ■

As an example of the result above, we see that the operator in Example 5.23 is invertible.

Unfortunately no method exists for exactly computing the eigenvalues of an operator from its matrix. However, if we are fortunate enough to find a basis with respect to which the matrix of the operator is upper triangular, then the problem of computing the eigenvalues becomes trivial, as the following proposition shows.

```txt
Powerful numeric techniques exist for finding good approximations to the eigenvalues of an operator from its matrix.
```

## 5.32 Determination of eigenvalues from upper-triangular matrix

Suppose $T \in { \mathcal { L } } ( V )$ has an upper-triangular matrix with respect to some basis of V. Then the eigenvalues of $T$ are precisely the entries on the diagonal of that upper-triangular matrix.

Proof Suppose $\nu _ { 1 } , \ldots , \nu _ { n }$ is a basis of V with respect to which $T$ has an upper-triangular matrix

$$
\mathcal {M} (T) = \left( \begin{array}{c c c c} \lambda_ {1} & & & * \\ & \lambda_ {2} & & \\ & & \ddots & \\ 0 & & & \lambda_ {n} \end{array} \right).
$$

Let $\lambda \in \mathbf { F }$ . Then

$$
\mathcal {M} (T - \lambda I) = \left( \begin{array}{c c c c} \lambda_ {1} - \lambda & & & * \\ & \lambda_ {2} - \lambda & & \\ & & \ddots & \\ 0 & & & \lambda_ {n} - \lambda \end{array} \right).
$$

Hence $T - \lambda I$ is not invertible if and only if - equals one of the numbers $\lambda _ { 1 } , \ldots , \lambda _ { n }$ (by 5.30). Thus - is an eigenvalue of T if and only if - equals one of the numbers $\lambda _ { 1 } , \ldots , \lambda _ { n }$ ■

5.33 Example Define $T \in \mathcal { L } ( \mathbf { F } ^ { 3 } )$ by $T ( x , y , z ) = ( 2 x + y , 5 y + 3 z , 8 z )$ What are the eigenvalues of $T ?$

Solution The matrix of T with respect to the standard basis is

$$
\mathcal {M} (T) = \left( \begin{array}{c c c} 2 & 1 & 0 \\ 0 & 5 & 3 \\ 0 & 0 & 8 \end{array} \right).
$$

Thus ${ \mathcal { M } } ( T )$ is an upper-triangular matrix. Now 5.32 implies that the eigenvalues of T are 2, 5, and 8.

Once the eigenvalues of an operator on $\mathbf { F } ^ { n }$ are known, the eigenvectors can be found easily using Gaussian elimination.

1 Suppose $T \in { \mathcal { L } } ( V )$ and there exists a positive integer n such that $T ^ { n } = 0$

(a) Prove that $I - T$ is invertible and that

$$
(I - T) ^ {- 1} = I + T + \dots + T ^ {n - 1}.
$$

(b) Explain how you would guess the formula above.

2 Suppose $T \in { \mathcal { L } } ( V )$ and $( T - 2 I ) ( T - 3 I ) ( T - 4 I ) = 0$ . Suppose - is an eigenvalue of T. Prove that $\lambda = 2 \operatorname { o r } \lambda = 3 \operatorname { o r } \lambda = 4$

3 Suppose $T \in { \mathcal { L } } ( V )$ and $T ^ { 2 } = I$ and 1 is not an eigenvalue of T. Prove that $T = I .$

4 Suppose $P \in { \mathcal { L } } ( V )$ and $P ^ { 2 } = P$ . Prove that $V = { \mathrm { n u l l } } P \oplus$ range P .

5 Suppose $S , T \in { \mathcal { L } } ( V )$ and S is invertible. Suppose $p \in { \mathcal { P } } ( \mathbf { F } )$ is a polynomial. Prove that

$$
p (S T S ^ {- 1}) = S p (T) S ^ {- 1}.
$$

6 Suppose $T \in { \mathcal { L } } ( V )$ and U is a subspace of V invariant under T. Prove that U is invariant under $p ( T )$ for every polynomial $p \in { \mathcal { P } } ( \mathbf { F } )$

7 Suppose $T \in { \mathcal { L } } ( V )$ . Prove that 9 is an eigenvalue of $T ^ { 2 }$ if and only if 3 or 3 is an eigenvalue of T.

8 Give an example of $T \in \mathcal { L } ( { \mathbf { R } } ^ { 2 } )$ such that $T ^ { 4 } = - 1$

9 Suppose V is finite-dimensional, $T \in { \mathcal { L } } ( V )$ , and $\nu \in V$ with $\nu \neq 0$ Let p be a nonzero polynomial of smallest degree such that $p ( T ) \nu = 0$ Prove that every zero of p is an eigenvalue of T.

10 Suppose $T \in { \mathcal { L } } ( V )$ and v is an eigenvector of T with eigenvalue -. Suppose $p \in { \mathcal { P } } ( \mathbf { F } )$ . Prove that $p ( T ) \nu = p ( \lambda ) \nu$

11 Suppose $\mathbf { F } = \mathbf { C } , T \in \mathcal { L } ( V ) , p \in \mathcal { P } ( \mathbf { C } )$ is a polynomial, and $\alpha \in \mathbf { C }$ Prove that ˛ is an eigenvalue of $p ( T )$ if and only if $\alpha = p ( \lambda )$ for some eigenvalue - of T.

12 Show that the result in the previous exercise does not hold if C is replaced with R.

Suppose W is a complex vector space and $T \in { \mathcal { L } } ( W )$ has no eigenvalues. Prove that every subspace of W invariant under T is either f0g or infinitedimensional.

14 Give an example of an operator whose matrix with respect to some basis contains only 0’s on the diagonal, but the operator is invertible.

[The exercise above and the exercise below show that 5.30fails without the hypothesis that an upper-triangular matrix is under consideration.]

15 Give an example of an operator whose matrix with respect to some basis contains only nonzero numbers on the diagonal, but the operator is not invertible.

16 Rewrite the proof of 5.21 using the linear map that sends $p \in \mathcal { P } _ { n } ( \mathbf { C } )$ to $\big ( p ( T ) \big ) \nu \in V$ (and use 3.23).

17 Rewrite the proof of 5.21 using the linear map that sends $p \in \mathcal { P } _ { n ^ { 2 } } ( \mathbf { C } )$ to $p ( T ) \in \mathcal { L } ( V )$ (and use 3.23).

18 Suppose V is a finite-dimensional complex vector space and $T \in { \mathcal { L } } ( V )$ Define a function $f \colon \mathbf { C }  \mathbf { R } \quad$ by

$$
f (\lambda) = \dim \operatorname{range} (T - \lambda I).
$$

Prove that f is not a continuous function.

Suppose V is finite-dimensional with dim V > 1 and $T \in { \mathcal { L } } ( V )$ . Prove that

$$
\{p (T): p \in \mathcal {P} (\mathbf {F}) \} \neq \mathcal {L} (V).
$$

Suppose V is a finite-dimensional complex vector space and $T \in { \mathcal { L } } ( V )$ Prove that T has an invariant subspace of dimension k for each $k =$ 1; : : : ; dim V.

## 5.C Eigenspaces and Diagonal Matrices

## 5.34 Definition diagonal matrix

A diagonal matrix is a square matrix that is 0 everywhere except possibly along the diagonal.

## 5.35 Example

$$
\left( \begin{array}{c c c} 8 & 0 & 0 \\ 0 & 5 & 0 \\ 0 & 0 & 5 \end{array} \right)
$$

is a diagonal matrix.

Obviously every diagonal matrix is upper triangular. In general, a diagonal matrix has many more $0 ^ { \circ } \mathrm { s }$ than an upper-triangular matrix.

If an operator has a diagonal matrix with respect to some basis, then the entries along the diagonal are precisely the eigenvalues of the operator; this follows from 5.32 (or find an easier proof for diagonal matrices).

## 5.36 Definition eigenspace, $E ( \lambda , T )$

Suppose $T \in { \mathcal { L } } ( V )$ and $\lambda \in \mathbf { F }$ . The eigenspace of $T$ corresponding to -, denoted $E ( \lambda , T )$ , is defined by

$$
E (\lambda , T) = \operatorname{null} (T - \lambda I).
$$

In other words, $E ( \lambda , T )$ is the set of all eigenvectors of T corresponding to -, along with the 0 vector.

For $T \in { \mathcal { L } } ( V )$ and $\lambda \in \mathbf { F }$ , the eigenspace $E ( \lambda , T )$ is a subspace of V (because the null space of each linear map on V is a subspace of V). The definitions imply that $\lambda$ is an eigenvalue of $T$ if and only if $E ( \lambda , T ) \neq \{ 0 \}$

5.37 Example Suppose the matrix of an operator $T \in { \mathcal { L } } ( V )$ with respect to a basis $\nu _ { 1 } , \nu _ { 2 } , \nu _ { 3 }$ of V is the matrix in Example 5.35 above. Then

$$
E (8, T) = \operatorname{span} (v _ {1}), \quad E (5, T) = \operatorname{span} (v _ {2}, v _ {3}).
$$

If - is an eigenvalue of an operator $T ~ \in ~ { \mathcal { L } } ( V )$ , then $T$ restricted to $E ( \lambda , T )$ is just the operator of multiplication by -.

## 5.38 Sum of eigenspaces is a direct sum

Suppose V is finite-dimensional and $T ~ \in ~ { \mathcal { L } } ( V )$ . Suppose also that $\lambda _ { 1 } , \ldots , \lambda _ { m }$ are distinct eigenvalues of T. Then

$$
E (\lambda_ {1}, T) + \dots + E (\lambda_ {m}, T)
$$

is a direct sum. Furthermore,

$$
\dim E \left(\lambda_ {1}, T\right) + \dots + \dim E \left(\lambda_ {m}, T\right) \leq \dim V.
$$

Proof To show that $E ( \lambda _ { 1 } , T ) + \cdots + E ( \lambda _ { m } , T )$ is a direct sum, suppose

$$
u _ {1} + \dots + u _ {m} = 0,
$$

where each $u _ { j }$ is in $E ( \lambda , T )$ . Because eigenvectors corresponding to distinct eigenvalues are linearly independent (see 5.10), this implies that each $u _ { j }$ equals 0. This implies (using 1.44) that $E ( \lambda _ { 1 } , T ) + \cdot \cdot \cdot + E ( \lambda _ { m } , T )$ is a direct sum, as desired.

Now

$$
\begin{array}{c} \dim E (\lambda_ {1}, T) + \dots + \dim E (\lambda_ {m}, T) = \dim \bigl (E (\lambda_ {1}, T) \oplus \dots \oplus E (\lambda_ {m}, T) \bigr) \\ \leq \dim V, \end{array}
$$

where the equality above follows from Exercise 16 in Section 2.C.

## 5.39 Definition diagonalizable

An operator $T ~ \in ~ { \mathcal { L } } ( V )$ is called diagonalizable if the operator has a diagonal matrix with respect to some basis of V.

5.40 Example Define $T \in \mathcal { L } ( { \mathbf { R } } ^ { 2 } )$ by

$$
T (x, y) = (4 1 x + 7 y, - 2 0 x + 7 4 y).
$$

The matrix of T with respect to the standard basis of ${ \bf R } ^ { 2 }$ is

$$
\left( \begin{array}{c c} 4 1 & 7 \\ - 2 0 & 7 4 \end{array} \right),
$$

which is not a diagonal matrix. However, T is diagonalizable, because the matrix of T with respect to the basis $( 1 , 4 ) , ( 7 , 5 )$ is

$$
\left( \begin{array}{c c} 6 9 & 0 \\ 0 & 4 6 \end{array} \right),
$$

as you should verify.

## 5.41 Conditions equivalent to diagonalizability

Suppose $V$ is finite-dimensional and $T \in { \mathcal { L } } ( V )$ . Let $\lambda _ { 1 } , \ldots , \lambda _ { m }$ denote the distinct eigenvalues of T. Then the following are equivalent:

(a) T is diagonalizable;

(b) V has a basis consisting of eigenvectors of $T$ ;

(c) there exist 1-dimensional subspaces $U _ { 1 } , \dots , U _ { n }$ of $V ,$ each invariant under $T ,$ such that

$$
V = U _ {1} \oplus \dots \oplus U _ {n};
$$

(d) $V = E ( \lambda _ { 1 } , T ) \oplus \cdots \oplus E ( \lambda _ { m } , T )$ ;

(e) dim $V = \dim E ( \lambda _ { 1 } , T ) + \cdots + \dim E ( \lambda _ { m } , T )$

Proof An operator $T \in { \mathcal { L } } ( V )$ has a diagonal matrix

$$
\left( \begin{array}{c c c} \lambda_ {1} & & 0 \\ & \ddots & \\ 0 & & \lambda_ {n} \end{array} \right)
$$

with respect to a basis $\nu _ { 1 } , \ldots , \nu _ { n }$ of V if and only if $T \nu _ { j } = \lambda _ { j } \nu _ { j }$ for each $j$ . Thus (a) and (b) are equivalent.

Suppose (b) holds; thus V has a basis $\nu _ { 1 } , \ldots , \nu _ { n }$ consisting of eigenvectors of T. For each $j$ , let $U _ { j } = \operatorname { s p a n } ( \nu _ { j } )$ . Obviously each $U _ { j }$ is a 1-dimensional subspace of V that is invariant under $T .$ . Because $\nu _ { 1 } , \ldots , \nu _ { n }$ is a basis of $V ,$ each vector in V can be written uniquely as a linear combination of $\nu _ { 1 } , \ldots , \nu _ { n }$ In other words, each vector in V can be written uniquely as a sum $u _ { 1 } + \cdots + u _ { n }$ where each $u _ { j }$ is in $U _ { j }$ . Thus $V = U _ { 1 } \oplus \cdots \oplus U _ { n }$ . Hence (b) implies (c).

Suppose now that (c) holds; thus there are 1-dimensional subspaces $U _ { 1 } , \dots , U _ { n }$ of $V ,$ each invariant under T, such that $V = U _ { 1 } \oplus \cdots \oplus U _ { n }$ For each $j$ , let $\nu _ { j }$ be a nonzero vector in $U _ { j }$ . Then each $\nu _ { j }$ is an eigenvector of $T .$ Because each vector in $V$ can be written uniquely as a sum $u _ { 1 } + \cdots + u _ { n }$ where each $u _ { j }$ is in $U _ { j }$ (so each $u _ { j }$ is a scalar multiple of $\nu _ { j } )$ , we see that $\nu _ { 1 } , \ldots , \nu _ { n }$ is a basis of V. Thus (c) implies (b).

At this stage of the proof we know that (a), (b), and (c) are all equivalent. We will finish the proof by showing that (b) implies (d), that (d) implies (e), and that (e) implies (b).

Suppose (b) holds; thus V has a basis consisting of eigenvectors of T. Hence every vector in V is a linear combination of eigenvectors of T, which implies that

$$
V = E \left(\lambda_ {1}, T\right) + \dots + E \left(\lambda_ {m}, T\right).
$$

Now 5.38 shows that (d) holds.

That (d) implies (e) follows immediately from Exercise 16 in Section 2.C. Finally, suppose (e) holds; thus

## 5.42

$$
\dim V = \dim E (\lambda_ {1}, T) + \dots + \dim E (\lambda_ {m}, T).
$$

Choose a basis of each $E ( \lambda _ { j } , T )$ ; put all these bases together to form a list $\nu _ { 1 } , \ldots , \nu _ { n }$ of eigenvectors of T, where n dim V (by 5.42). To show that this list is linearly independent, suppose

$$
a _ {1} v _ {1} + \dots + a _ {n} v _ {n} = 0,
$$

where $a _ { 1 } , \dotsc , a _ { n } \in \mathbf { F }$ . For each $j = 1 , \dots , m$ , let $u _ { j }$ denote the sum of all the terms $a _ { k } \nu _ { k }$ such that $\nu _ { k } \in E ( \lambda _ { j } , T )$ . Thus each $u _ { j }$ is in $E ( \lambda _ { j } , T )$ , and

$$
u _ {1} + \dots + u _ {m} = 0.
$$

Because eigenvectors corresponding to distinct eigenvalues are linearly independent (see 5.10), this implies that each $u _ { j }$ equals 0. Because each $u _ { j }$ is a sum of terms $a _ { k } \nu _ { k }$ , where the $\nu _ { k } { } ^ { \prime } { \mathfrak { s } }$ s were chosen to be a basis of $E ( \lambda _ { j } , T )$ , this implies that all the $\boldsymbol { a } _ { k } \boldsymbol { ^ { \mathbf { \acute { s } } } }$ equal 0. Thus $\nu _ { 1 } , \ldots , \nu _ { n }$ is linearly independent and hence is a basis of V (by 2.39). Thus (e) implies (b), completing the proof.

Unfortunately not every operator is diagonalizable. This sad state of affairs can arise even on complex vector spaces, as shown by the next example.

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
5.43 Example Show that the operator $T \in \mathcal{L}(\mathbf{C}^2)$ defined by $T(w, z) = (z, 0)$ is not diagonalizable. Solution As you should verify, 0 is the only eigenvalue of $T$ and furthermore $E(0, T) = \{(w, 0) \in \mathbf{C}^2 : w \in \mathbf{C}\}$. Thus conditions (b), (c), (d), and (e) of 5.41 are easily seen to fail (of course, because these conditions are equivalent, it is only necessary to check that one of them fails). Thus condition (a) of 5.41 also fails, and hence $T$ is not diagonalizable.
</div>

The next result shows that if an operator has as many distinct eigenvalues as the dimension of its domain, then the operator is diagonalizable.

## 5.44 Enough eigenvalues implies diagonalizability

If $T \in { \mathcal { L } } ( V )$ has dim V distinct eigenvalues, then T is diagonalizable.

Proof Suppose $T \in { \mathcal { L } } ( V )$ has dim V distinct eigenvalues $\lambda _ { 1 } , \dots , \lambda _ { \dim V }$ For each $j$ , let $\nu _ { j } \in V$ be an eigenvector corresponding to the eigenvalue $\lambda _ { j }$ Because eigenvectors corresponding to distinct eigenvalues are linearly independent (see $5 . 1 0 ) , \nu _ { 1 } , \dots , \nu _ { \dim V }$ is linearly independent. A linearly independent list of dim V vectors in V is a basis of $V$ (see 2.39); thus $\nu _ { 1 } , \dots , \nu _ { \dim V }$ is a basis of V. With respect to this basis consisting of eigenvectors, $T$ has a diagonal matrix. ■

5.45 Example Define $T \in \mathcal { L } ( \mathbf { F } ^ { 3 } )$ by $T ( x , y , z ) = ( 2 x + y , 5 y + 3 z , 8 z )$ Find a basis of $\mathbf { F } ^ { 3 }$ with respect to which T has a diagonal matrix.

Solution With respect to the standard basis, the matrix of T is

$$
\left( \begin{array}{c c c} 2 & 1 & 0 \\ 0 & 5 & 3 \\ 0 & 0 & 8 \end{array} \right).
$$

The matrix above is upper triangular. Thus by 5.32, the eigenvalues of T are 2, 5, and 8. Because T is an operator on a vector space with dimension 3 and T has three distinct eigenvalues, 5.44 assures us that there exists a basis of $\mathbf { F } ^ { 3 }$ with respect to which T has a diagonal matrix.

To find this basis, we only have to find an eigenvector for each eigenvalue. In other words, we have to find a nonzero solution to the equation

$$
T (x, y, z) = \lambda (x, y, z)
$$

for $\lambda = 2$ , then for $\lambda = 5$ , and then for $\lambda = 8$ . These simple equations are easy to solve: for $\lambda = 2$ we have the eigenvector $( 1 , 0 , 0 )$ ; for $\lambda = 5$ we have the eigenvector .1; 3; 0/; for $\lambda = 8$ we have the eigenvector .1; 6; 6/.

Thus $( 1 , 0 , 0 ) , ( 1 , 3 , 0 ) , ( 1 , 6 , 6 )$ is a basis of $\mathbf { F } ^ { 3 }$ , and with respect to this basis the matrix of $T$ is

$$
\left( \begin{array}{c c c} 2 & 0 & 0 \\ 0 & 5 & 0 \\ 0 & 0 & 8 \end{array} \right).
$$

The converse of 5.44 is not true. For example, the operator T defined on the three-dimensional space $\mathbf { F } ^ { 3 }$ by

$$
T (z _ {1}, z _ {2}, z _ {3}) = (4 z _ {1}, 4 z _ {2}, 5 z _ {3})
$$

has only two eigenvalues (4 and 5), but this operator has a diagonal matrix with respect to the standard basis.

In later chapters we will find additional conditions that imply that certain operators are diagonalizable.

## EXERCISES 5.C

1 Suppose $T \in { \mathcal { L } } ( V )$ is diagonalizable. Prove that $V = { \mathrm { n u l l } } T \oplus$ range T.

2 Prove the converse of the statement in the exercise above or give a counterexample to the converse.

3 Suppose V is finite-dimensional and $T \in { \mathcal { L } } ( V )$ . Prove that the following are equivalent:

(a) V <sub>D</sub> null T ˚ range T.

(b) V <sub>D</sub> null T C range T.

(c) null T \ range T f0g.

4 Give an example to show that the exercise above is false without the hypothesis that V is finite-dimensional.

5 Suppose V is a finite-dimensional complex vector space and $T \in { \mathcal { L } } ( V )$ Prove that T is diagonalizable if and only if

$$
V = \operatorname{null} (T - \lambda I) \oplus \operatorname{range} (T - \lambda I)
$$

for every $\lambda \in \mathbf { C }$

6 Suppose V is finite-dimensional, $T \in { \mathcal { L } } ( V )$ has dim V distinct eigenvalues, and $S \in { \mathcal { L } } ( V )$ has the same eigenvectors as $T$ (not necessarily with the same eigenvalues). Prove that $S T = T S$

7 Suppose $T \in { \mathcal { L } } ( V )$ has a diagonal matrix A with respect to some basis of V and that $\lambda \in \mathbf { F }$ . Prove that - appears on the diagonal of A precisely dim $E ( \lambda , T )$ times.

8 Suppose $T \in \mathcal { L } ( \mathbf { F } ^ { 5 } )$ and dim $E ( 8 , T ) = 4$ . Prove that $T - 2 I$ or $T - 6 I$ is invertible.
9 Suppose $T \in { \mathcal { L } } ( V )$ is invertible. Prove that $E ( \lambda , T ) = E ( \frac { 1 } { \lambda } , T ^ { - 1 } )$ for every $\lambda \in \mathbf { F }$ with $\lambda \neq 0$

10 Suppose that V is finite-dimensional and $T \in { \mathcal { L } } ( V )$ . Let $\lambda _ { 1 } , \ldots , \lambda _ { m }$ denote the distinct nonzero eigenvalues of T. Prove that

$$
\dim E (\lambda_ {1}, T) + \dots + \dim E (\lambda_ {m}, T) \leq \dim \text { range } T.
$$

11 Verify the assertion in Example 5.40.

12 Suppose R; $T \in \mathcal { L } ( \mathbf { F } ^ { 3 } )$ each have 2, 6, 7 as eigenvalues. Prove that there exists an invertible operator $S \in \mathcal { L } ( \mathbf { F } ^ { 3 } )$ such that $R = S ^ { - 1 } T S$

13 Find R; $T \in \mathcal { L } ( \mathbf { F } ^ { 4 } )$ such that R and T each have 2, 6, 7 as eigenvalues, R and T have no other eigenvalues, and there does not exist an invertible operator $S \in \mathcal { L } ( \mathbf { F } ^ { 4 } )$ such that $R = S ^ { - 1 } T S$

14 Find $T \in \mathcal { L } ( \mathbf { C } ^ { 3 } )$ such that 6 and 7 are eigenvalues of T and such that T does not have a diagonal matrix with respect to any basis of ${ \bf C } ^ { 3 }$

15 Suppose $T \in \mathcal { L } ( \mathbf { C } ^ { 3 } )$ is such that 6 and 7 are eigenvalues of T. Furthermore, suppose T does not have a diagonal matrix with respect to any basis of ${ \bf C } ^ { 3 }$ . Prove that there exists $( x , y , z ) \in \mathbf { F } ^ { 3 }$ such that $T ( x , y , z ) = ( 1 7 + 8 x , { \sqrt { 5 } } + 8 y , 2 \pi + 8 z )$

16 The Fibonacci sequence $F _ { 1 } , F _ { 2 } , \ldots$ is defined by

$$
F _ {1} = 1, F _ {2} = 1, \quad \text { and } \quad F _ {n} = F _ {n - 2} + F _ {n - 1} \text {   for   } n \geq 3.
$$

Define $T \in \mathcal { L } ( \mathbf { R } ^ { 2 } )$ by $T ( x , y ) = ( y , x + y )$

(a) Show that $T ^ { n } ( 0 , 1 ) = \left( F _ { n } , F _ { n + 1 } \right)$ for each positive integer n.

(b) Find the eigenvalues of T.

(c) Find a basis of ${ \bf R } ^ { 2 }$ consisting of eigenvectors of T.

(d) Use the solution to part (c) to compute $T ^ { n } ( 0 , 1 )$ . Conclude that

$$
F _ {n} = \frac {1}{\sqrt {5}} \left[ \left(\frac {1 + \sqrt {5}}{2}\right) ^ {n} - \left(\frac {1 - \sqrt {5}}{2}\right) ^ {n} \right]
$$

for each positive integer n.

(e) Use part (d) to conclude that for each positive integer n, the Fibonacci number $F _ { n }$ is the integer that is closest to

$$
\frac {1}{\sqrt {5}} \left(\frac {1 + \sqrt {5}}{2}\right) ^ {n}.
$$

![](/images/b6f397c341d681cfe0fe282e518e3978bfc984e6f677b5b1268b2561ce0e3d56.jpg)

CHAPTER

![](/images/d9b82c464828b7ff3d422d45a0c6f52715c7ec8bb9f54278a161e76766f147d5.jpg)  
Woman teaching geometry,from a fourteenth-century edition ofEuclid’s geometry book.
