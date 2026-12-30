## Trace and Determinant

Throughout this book our emphasis has been on linear maps and operators rather than on matrices. In this chapter we pay more attention to matrices as we define the trace and determinant of an operator and then connect these notions to the corresponding notions for matrices. The book concludes with an explanation of the important role played by determinants in the theory of volume and integration.

Our assumptions for this chapter are as follows:

10.1 Notation F, V

F denotes R or C.

\- V denotes a finite-dimensional nonzero vector space over F.

## LEARNING OBJECTIVES FOR THIS CHAPTER

change of basis and its effect upon the matrix of an operator

trace of an operator and of a matrix

determinant of an operator and of a matrix

determinants and volume

```txt
10.A Trace
```

For our study of the trace and determinant, we will need to know how the matrix of an operator changes with a change of basis. Thus we begin this chapter by developing the necessary material about change of basis.

## Change of Basis

With respect to every basis of V, the matrix of the identity operator $I \in { \mathcal { L } } ( V )$ is the diagonal matrix with 1’s on the diagonal and 0’s elsewhere. We also use the symbol I for the name of this matrix, as shown in the next definition.

## 10.2 Definition identity matrix, I

Suppose n is a positive integer. The n-by-n diagonal matrix

$$
\left( \begin{array}{c c c} 1 & & 0 \\ & \ddots & \\ 0 & & 1 \end{array} \right)
$$

is called the identity matrix and is denoted I.

Note that we use the symbol I to denote the identity operator (on all vector spaces) and the identity matrix (of all possible sizes). You should always be able to tell from the context which particular meaning of I is intended. For example, consider the equation $\mathcal { M } ( I ) = I$ on the left side I denotes the identity operator, and on the right side I denotes the identity matrix.

If A is a square matrix (with entries in F, as usual) with the same size as I, then $A I = I A = A$ , as you should verify.

## 10.3 Definition invertible, inverse, $A ^ { - 1 }$

A square matrix A is called invertible if there is a square matrix B of the same size such that $A B = B A = I$ ; we call B the inverse of A and denote it by $A ^ { - 1 }$

Some mathematicians use the terms nonsingular, which means the same as invertible, and singular, which means the same as noninvertible.

The same proof as used in 3.54 shows that if A is an invertible square matrix, then there is a unique matrix B such that $A B = B A = I$ (and thus the notation $B = A ^ { - 1 }$ is justified).

In Section 3.C we defined the matrix of a linear map from one vector space to another with respect to two bases—one basis of the first vector space and another basis of the second vector space. When we study operators, which are linear maps from a vector space to itself, we almost always use the same basis for both vector spaces (after all, the two vector spaces in question are equal). Thus we usually refer to the matrix of an operator with respect to a basis and display at most one basis because we are using one basis in two capacities.

The next result is one of the unusual cases in which we use two different bases even though we have operators from a vector space to itself. It is just a convenient restatement of 3.43 (with U and W both equal to $V )$ , but now we are being more careful to include the various bases explicitly in the notation. The result below holds because we defined matrix multiplication to make it true—see 3.43 and the material preceding it.

## 10.4 The matrix of the product of linear maps

Suppose $u _ { 1 } , \ldots , u _ { n }$ and $\nu _ { 1 } , \ldots , \nu _ { n }$ and $w _ { 1 } , \ldots , w _ { n }$ are all bases of V. Suppose S; $T \in { \mathcal { L } } ( V )$ . Then

$$
\begin{array}{l} \mathcal {M} \big (S T, (u _ {1}, \ldots , u _ {n}), (w _ {1}, \ldots , w _ {n}) \big) = \\ \mathcal {M} \big (S, (v _ {1}, \ldots , v _ {n}), (w _ {1}, \ldots , w _ {n}) \big) \mathcal {M} \big (T, (u _ {1}, \ldots , u _ {n}), (v _ {1}, \ldots , v _ {n}) \big). \end{array}
$$

The next result deals with the matrix of the identity operator I with respect to two different bases. Note that the $k ^ { \mathrm { { t h } } }$ column of the matrix $\mathcal { M } \big ( I , ( u _ { 1 } , \dots , u _ { n } ) , ( \nu _ { 1 } , \dots , \nu _ { n } ) \big )$ consists of the scalars needed to write $u _ { k }$ -as a linear combination of $\nu _ { 1 } , \ldots , \nu _ { n }$

## 10.5 Matrix of the identity with respect to two bases

Suppose $u _ { 1 } , \ldots , u _ { n }$ and $\nu _ { 1 } , \ldots , \nu _ { n }$ are bases of V. Then the matrices $\mathcal { M } \big ( I , ( u _ { 1 } , \ldots , u _ { n } ) , ( \nu _ { 1 } , \ldots , \nu _ { n } ) \big )$ and $\mathcal { M } \big ( I , ( \nu _ { 1 } , \dots , \nu _ { n } ) , ( u _ { 1 } , \dots , u _ { n } ) \big )$ -  -are invertible, and each is the inverse of the other.

Proof In 10.4, replace $w _ { j }$ with $u _ { j }$ , and replace S and T with I, getting

$$
I = \mathcal {M} \big (I, (v _ {1}, \dots , v _ {n}), (u _ {1}, \dots , u _ {n}) \big) \mathcal {M} \big (I, (u _ {1}, \dots , u _ {n}), (v _ {1}, \dots , v _ {n}) \big).
$$

Now interchange the roles of the $u ^ { \prime } \mathrm { s }$ and $\nu \mathbf { \bar { s } } .$ , getting

$$
I = \mathcal {M} \big (I, (u _ {1}, \dots , u _ {n}), (v _ {1}, \dots , v _ {n}) \big) \mathcal {M} \big (I, (v _ {1}, \dots , v _ {n}), (u _ {1}, \dots , u _ {n}) \big).
$$

These two equations give the desired result.

10.6 Example Consider the bases .4; 2/; .5; 3/ and .1; 0/; .0; 1/ of $\mathbf { F } ^ { 2 }$ . Obviously

$$
\mathcal {M} \Big (I, \big ((4, 2), (5, 3) \big), \big ((1, 0), (0, 1) \big) \Big) = \left( \begin{array}{c c} 4 & 5 \\ 2 & 3 \end{array} \right),
$$

because $I ( 4 , 2 ) = 4 ( 1 , 0 ) + 2 ( 0 , 1 )$ and $I ( 5 , 3 ) = 5 ( 1 , 0 ) + 3 ( 0 , 1 )$

The inverse of the matrix above is

$$
\left( \begin{array}{c c} \frac {3}{2} & - \frac {5}{2} \\ - 1 & 2 \end{array} \right),
$$

as you should verify. Thus 10.5 implies that

$$
\mathcal {M} \Big (I, \big ((1, 0), (0, 1) \big), \big ((4, 2), (5, 3) \big) \Big) = \left( \begin{array}{c c} \frac {3}{2} & - \frac {5}{2} \\ - 1 & 2 \end{array} \right).
$$

Now we can see how the matrix of $T$ changes when we change bases. In the result below, we have two different bases of V. Recall that the notation $\mathcal { M } \big ( T , ( u _ { 1 } , \ldots , u _ { n } ) \big )$ is shorthand for $\mathcal { M } \big ( T , ( u _ { 1 } , \dots , u _ { n } ) , ( u _ { 1 } , \dots , u _ { n } ) \big )$

## 10.7 Change of basis formula

Suppose $T \in { \mathcal { L } } ( V )$ . Let $u _ { 1 } , \ldots , u _ { n }$ and $\nu _ { 1 } , \ldots , \nu _ { n }$ be bases of V. Let $A = \mathcal { M } \big ( I , ( u _ { 1 } , \ldots , u _ { n } ) , ( \nu _ { 1 } , \ldots , \nu _ { n } ) \big )$ . Then

$$
\mathcal {M} \big (T, (u _ {1}, \dots , u _ {n}) \big) = A ^ {- 1} \mathcal {M} \big (T, (v _ {1}, \dots , v _ {n}) \big) A.
$$

Proof In 10.4, replace $w _ { j }$ with $u _ { j }$ and replace S with I, getting

$$
\mathcal {M} \big (T, (u _ {1}, \dots , u _ {n}) \big) = A ^ {- 1} \mathcal {M} \big (T, (u _ {1}, \dots , u _ {n}), (v _ {1}, \dots , v _ {n}) \big), \tag {10.8}
$$

where we have used 10.5.

Again use 10.4, this time replacing $w _ { j }$ with $\nu _ { j }$ . Also replace $T$ with I and replace $S$ with T, getting

$$
\mathcal {M} \big (T, (u _ {1}, \dots , u _ {n}), (v _ {1}, \dots , v _ {n}) \big) = \mathcal {M} \big (T, (v _ {1}, \dots , v _ {n}) \big) A.
$$

Substituting the equation above into 10.8 gives the desired result.

## Trace: A Connection Between Operators and Matrices

Suppose $T ~ \in ~ { \mathcal { L } } ( V )$ and - is an eigenvalue of T. Let n <sub>D</sub> dim V. Recall that we defined the multiplicity of $\lambda$ to be the dimension of the generalized eigenspace $G ( \lambda , T )$ (see 8.24) and that this multiplicity equals dim null $( T - \lambda I ) ^ { n }$ (see 8.11). Recall also that if $V$ is a complex vector space, then the sum of the multiplicities of all the eigenvalues of $T$ equals n (see 8.26).

In the definition below, the sum of the eigenvalues “with each eigenvalue repeated according to its multiplicity” means that if $\lambda _ { 1 } , \ldots , \lambda _ { m }$ are the distinct eigenvalues of $T$ (or of $T _ { \mathbf { C } }$ if $V$ is a real vector space) with multiplicities $d _ { 1 } , \ldots , d _ { m }$ , then the sum is

$$
d _ {1} \lambda_ {1} + \dots + d _ {m} \lambda_ {m}.
$$

Or if you prefer to list the eigenvalues with each repeated according to its multiplicity, then the eigenvalues could be denoted $\lambda _ { 1 } , \ldots , \lambda _ { n }$ (where the index n equals dim V) and the sum is

$$
\lambda_ {1} + \dots + \lambda_ {n}.
$$

## 10.9 Definition trace of an operator

Suppose $T \in { \mathcal { L } } ( V )$

If F C, then the trace of T is the sum of the eigenvalues of T, with each eigenvalue repeated according to its multiplicity.

\- If $\mathbf { F } = \mathbf { R }$ , then the trace of T is the sum of the eigenvalues of $T _ { \mathbf { C } }$ with each eigenvalue repeated according to its multiplicity.

The trace of T is denoted by trace $T .$

10.10 Example Suppose $T \in \mathcal { L } ( \mathbf { C } ^ { 3 } )$ is the operator whose matrix is

$$
\left( \begin{array}{c c c} 3 & - 1 & - 2 \\ 3 & 2 & - 3 \\ 1 & 2 & 0 \end{array} \right).
$$

Then the eigenvalues of T are 1, $2 + 3 i$ , and $2 - 3 i$ , each with multiplicity 1, as you can verify. Computing the sum of the eigenvalues, we find that trace $T = 1 + ( 2 + 3 i ) + ( 2 - 3 i )$ ; in other words, trace $T = 5$

The trace has a close connection with the characteristic polynomial. Suppose $\lambda _ { 1 } , \ldots , \lambda _ { n }$ are the eigenvalues of $T$ (or of $T _ { \mathbf { C } }$ if V is a real vector space) with each eigenvalue repeated according to its multiplicity. Then by definition (see 8.34 and 9.21), the characteristic polynomial of T equals

$$
(z - \lambda_ {1}) \dots (z - \lambda_ {n}).
$$

Expanding the polynomial above, we can write the characteristic polynomial of T in the form

## 10.11

$$
z ^ {n} - (\lambda_ {1} + \dots + \lambda_ {n}) z ^ {n - 1} + \dots + (- 1) ^ {n} (\lambda_ {1} \dots \lambda_ {n}).
$$

The expression above immediately leads to the following result.

## 10.12 Trace and characteristic polynomial

Suppose $T \in { \mathcal { L } } ( V )$ . Let n dim V. Then trace T equals the negative of the coefficient of $z ^ { n - 1 }$ in the characteristic polynomial of T.

Most of the rest of this section is devoted to discovering how to compute trace T from the matrix of $T$ (with respect to an arbitrary basis).

Let’s start with the easiest situation. Suppose V is a complex vector space, $T \in { \mathcal { L } } ( V )$ , and we choose a basis of V as in 8.29. With respect to that basis, T has an upper-triangular matrix with the diagonal of the matrix containing precisely the eigenvalues of $T ,$ each repeated according to its multiplicity. Thus trace $T$ equals the sum of the diagonal entries of ${ \mathcal { M } } ( T )$ with respect to that basis.

The same formula works for the operator $T \in \mathcal { L } ( \mathbf { C } ^ { 3 } )$ in Example 10.10 whose trace equals 5. In that example, the matrix is not in upper-triangular form. However, the sum of the diagonal entries of the matrix in that example equals 5, which is the trace of the operator T.

At this point you should suspect that trace T equals the sum of the diagonal entries of the matrix of T with respect to an arbitrary basis. Remarkably, this suspicion turns out to be true. To prove it, we start by making the following definition.

## 10.13 Definition trace of a matrix

The trace of a square matrix A, denoted trace A, is defined to be the sum of the diagonal entries of A.

Now we have defined the trace of an operator and the trace of a square matrix, using the same word “trace” in two different contexts. This would be bad terminology unless the two concepts turn out to be essentially the same. As we will see, it is indeed true that trace $T = \operatorname { t r a c e } \mathcal { M } \big ( T , ( \nu _ { 1 } , \dots , \nu _ { n } ) \big )$ where $\nu _ { 1 } , \ldots , \nu _ { n }$ - is an arbitrary basis of V. We will need the following result for the proof.

## 10.14 Trace of AB equals trace of BA

If A and B are square matrices of the same size, then

$$
\operatorname{trace} (A B) = \operatorname{trace} (B A).
$$

Proof Suppose

$$
A = \left( \begin{array}{c c c} A _ {1, 1} & \ldots & A _ {1, n} \\ \vdots & & \vdots \\ A _ {n, 1} & \ldots & A _ {n, n} \end{array} \right), \quad B = \left( \begin{array}{c c c} B _ {1, 1} & \ldots & B _ {1, n} \\ \vdots & & \vdots \\ B _ {n, 1} & \ldots & B _ {n, n} \end{array} \right).
$$

The $j ^ { \mathrm { t h } }$ term on the diagonal of AB equals

$$
\sum_ {k = 1} ^ {n} A _ {j, k} B _ {k, j}.
$$

Thus

$$
\begin{array}{l} \operatorname{trace} (A B) = \sum_ {j = 1} ^ {n} \sum_ {k = 1} ^ {n} A _ {j, k} B _ {k, j} \\ \qquad = \sum_ {k = 1} ^ {n} \sum_ {j = 1} ^ {n} B _ {k, j} A _ {j, k} \\ \qquad = \sum_ {k = 1} ^ {n} k ^ {\text {th}} \text {term on the diagonal of BA} \\ \qquad = \operatorname{trace} (B A), \end{array}
$$

as desired.

Now we can prove that the sum of the diagonal entries of the matrix of an operator is independent of the basis with respect to which the matrix is computed.

## 10.15 Trace of matrix of operator does not depend on basis

Let $T \in { \mathcal { L } } ( V )$ . Suppose $u _ { 1 } , \ldots , u _ { n }$ and $\nu _ { 1 } , \ldots , \nu _ { n }$ are bases of V. Then

$$
\operatorname{trace} \mathcal {M} \bigl (T, (u _ {1}, \dots , u _ {n}) \bigr) = \operatorname{trace} \mathcal {M} \bigl (T, (v _ {1}, \dots , v _ {n}) \bigr).
$$

Proof Let $A = \mathcal { M } \big ( I , ( u _ { 1 } , \ldots , u _ { n } ) , ( \nu _ { 1 } , \ldots , \nu _ { n } ) \big )$ . Then

$$
\begin{array}{l} \text {trace \mathcal {M} (T,(u_{1},\ldots,u_{n})) = trace\Big(A^{-1} (\mathcal {M} (T,(v_{1},\ldots,v_{n}))A)\Big)} \\ \qquad = \text {trace\Big((\mathcal {M} (T,(v_{1},\ldots,v_{n}))A)A^{-1}\Big)} \\ \qquad = \text {trace \mathcal {M} (T,(v_{1},\ldots,v_{n}))}, \end{array}
$$

where the first equality comes from 10.7 and the second equality follows from 10.14. The third equality completes the proof.

The result below, which is the most important result in this section, states that the trace of an operator equals the sum of the diagonal entries of the matrix of the operator. This theorem does not specify a basis because, by the result above, the sum of the diagonal entries of the matrix of an operator is the same for every choice of basis.

## 10.16 Trace of an operator equals trace of its matrix

Suppose $T \in { \mathcal { L } } ( V )$ . Then trace $T = \mathrm { t r a c e } \mathcal { M } ( T )$ .

Proof As noted above, trace ${ \mathcal { M } } ( T )$ is independent of which basis of V we choose (by 10.15). Thus to show that

$$
\operatorname{trace} T = \operatorname{trace} \mathcal {M} (T)
$$

for every basis of V, we need only show that the equation above holds for some basis of $V .$

As we have already discussed, if V is a complex vector space, then choosing the basis as in 8.29 gives the desired result. If V is a real vector space, then applying the complex case to the complexification $T _ { \mathbf { C } }$ (which is used to define trace $T )$ gives the desired result. ■

If we know the matrix of an operator on a complex vector space, the result above allows us to find the sum of all the eigenvalues without finding any of the eigenvalues, as shown by the next example.

10.17 Example Consider the operator on $\mathbf { C } ^ { 5 }$ whose matrix is

$$
\left( \begin{array}{c c c c c} 0 & 0 & 0 & 0 & - 3 \\ 1 & 0 & 0 & 0 & 6 \\ 0 & 1 & 0 & 0 & 0 \\ 0 & 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 1 & 0 \end{array} \right).
$$

No one can find an exact formula for any of the eigenvalues of this operator. However, we do know that the sum of the eigenvalues equals 0, because the sum of the diagonal entries of the matrix above equals 0.

We can use 10.16 to give easy proofs of some useful properties about traces of operators by shifting to the language of traces of matrices, where certain properties have already been proved or are obvious. The proof of the next result is an example of this technique. The eigenvalues of $S + T$ are not, in general, formed from adding together eigenvalues of S and eigenvalues of T. Thus the next result would be difficult to prove without using 10.16.

10.18 Trace is additive

Suppose S; $T \in { \mathcal { L } } ( V )$ . Then trace $( S + T ) = \operatorname { t r a c e } S + \operatorname { t r a c e } T .$

Proof Choose a basis of V. Then

$$
\begin{array}{r l} \operatorname{trace} (S + T) & = \operatorname{trace} \mathcal {M} (S + T) \\ & = \operatorname{trace} \bigl (\mathcal {M} (S) + \mathcal {M} (T) \bigr) \\ & = \operatorname{trace} \mathcal {M} (S) + \operatorname{trace} \mathcal {M} (T) \\ & = \operatorname{trace} S + \operatorname{trace} T, \end{array}
$$

where again the first and last equalities come from 10.16; the third equality is obvious from the definition of the trace of a matrix. ■

The techniques we have developed have the following curious consequence. A generalization of this result to infinitedimensional vector spaces has important consequences in modern physics, particularly in quantum theory.

The statement of the next result does not involve traces, although the short proofuses traces. Whenever something like this happens in mathematics, we can be sure that a good definition lurks in the background.

10.19 The identity is not the difference of ST and TS

There do not exist operators $S , T \in { \mathcal { L } } ( V )$ such that $S T - T S = I .$

Proof Suppose S; $T \in { \mathcal { L } } ( V )$ . Choose a basis of V. Then

$$
\begin{array}{l} \operatorname{trace} (S T - T S) = \operatorname{trace} (S T) - \operatorname{trace} (T S) \\ \qquad = \operatorname{trace} \mathcal {M} (S T) - \operatorname{trace} \mathcal {M} (T S) \\ \qquad = \operatorname{trace} \bigl (\mathcal {M} (S) \mathcal {M} (T) \bigr) - \operatorname{trace} \bigl (\mathcal {M} (T) \mathcal {M} (S) \bigr) \\ \qquad = 0, \end{array}
$$

where the first equality comes from 10.18, the second equality comes from 10.16, the third equality comes from 3.43, and the fourth equality comes from 10.14. Clearly the trace of I equals dim V, which is not 0. Because $S T - T S$ and I have different traces, they cannot be equal. ■

## EXERCISES 10.A

1 Suppose $T \in { \mathcal { L } } ( V )$ and $\nu _ { 1 } , \ldots , \nu _ { n }$ is a basis of V. Prove that the matrix $\mathcal { M } \big ( T , ( \nu _ { 1 } , \dots , \nu _ { n } ) \big )$ is invertible if and only if T is invertible.

2 Suppose A and B are square matrices of the same size and $A B \ = \ I .$ Prove that $B A = I$

3 Suppose $T \in { \mathcal { L } } ( V )$ has the same matrix with respect to every basis of V. Prove that T is a scalar multiple of the identity operator.

4 Suppose $u _ { 1 } , \ldots , u _ { n }$ and $\nu _ { 1 } , \ldots , \nu _ { n }$ are bases of V. Let $T \in { \mathcal { L } } ( V )$ be the operator such that $T \nu _ { k } = u _ { k }$ for $k = 1 , \ldots , n$ . Prove that

$$
\mathcal {M} \big (T, (v _ {1}, \dots , v _ {n}) \big) = \mathcal {M} \big (I, (u _ {1}, \dots , u _ {n}), (v _ {1}, \dots , v _ {n}) \big).
$$

5 Suppose B is a square matrix with complex entries. Prove that there exists an invertible square matrix A with complex entries such that $A ^ { - 1 } B A$ is an upper-triangular matrix.

6 Give an example of a real vector space V and $T \in { \mathcal { L } } ( V )$ such that trace $( T ^ { 2 } ) < 0$

7 Suppose V is a real vector space, $T \in { \mathcal { L } } ( V )$ , and V has a basis consisting of eigenvectors of T. Prove that trace. $( T ^ { 2 } ) \geq 0$

8 Suppose V is an inner product space and v; $w \in V .$ Define $T \in { \mathcal { L } } ( V )$ by $T u = \langle u , \nu \rangle w$ . Find a formula for trace T.

9 Suppose $P \in { \mathcal { L } } ( V )$ satisfies $P ^ { 2 } = P$ . Prove that

$$
\text { trace } P = \dim \text { range } P.
$$

10 Suppose V is an inner product space and $T \in { \mathcal { L } } ( V )$ . Prove that

$$
\operatorname{trace} T ^ {*} = \overline {{\operatorname{trace} T}}.
$$

11 Suppose V is an inner product space. Suppose $T \in { \mathcal { L } } ( V )$ is a positive operator and trace $T = 0$ . Prove that $T = 0$

12 Suppose V is an inner product space and P; $Q \in { \mathcal { L } } ( V )$ are orthogonal projections. Prove that trace $( P Q ) \ge 0$

13 Suppose $T \in \mathcal { L } ( \mathbf { C } ^ { 3 } )$ is the operator whose matrix is

$$
\left( \begin{array}{c c c} 5 1 & - 1 2 & - 2 1 \\ 6 0 & - 4 0 & - 2 8 \\ 5 7 & - 6 8 & 1 \end{array} \right).
$$

Someone tells you (accurately) that 48 and 24 are eigenvalues of T. Without using a computer or writing anything down, find the third eigenvalue of T.

14 Suppose $T \in { \mathcal { L } } ( V )$ and $c \in \mathbf { F }$ . Prove that trace $( c T ) = c$ trace T.

15 Suppose S; $T \in { \mathcal { L } } ( V )$ . Prove that trace $( S T ) = \operatorname { t r a c e } ( T S )$

16 Prove or give a counterexample: if $S , T \in { \mathcal { L } } ( V )$ , then trace. $( S T ) =$ .trace S/.trace T/.

17 Suppose $T \in { \mathcal { L } } ( V )$ is such that trace $( S T ) = 0$ for all $S \in { \mathcal { L } } ( V )$ . Prove that $T = 0$

18 Suppose V is an inner product space with orthonormal basis $e _ { 1 } , \ldots , e _ { n }$ and $T \in { \mathcal { L } } ( V )$ . Prove that

$$
\operatorname{trace} \left(T ^ {*} T\right) = \left\| T e _ {1} \right\| ^ {2} + \dots + \left\| T e _ {n} \right\| ^ {2}.
$$

Conclude that the right side of the equation above is independent of which orthonormal basis $e _ { 1 } , \ldots , e _ { n }$ is chosen for V.

Suppose V is an inner product space. Prove that

$$
\langle S, T \rangle = \operatorname{trace} (S T ^ {*})
$$

defines an inner product on ${ \mathcal { L } } ( V )$

Suppose V is a complex inner product space and $T ~ \in ~ { \mathcal { L } } ( V )$ . Let $\lambda _ { 1 } , \ldots , \lambda _ { n }$ be the eigenvalues of T, repeated according to multiplicity. Suppose

$$
\left( \begin{array}{c c c} A _ {1, 1} & \ldots & A _ {1, n} \\ \vdots & & \vdots \\ A _ {n, 1} & \ldots & A _ {n, n} \end{array} \right)
$$

is the matrix of T with respect to some orthonormal basis of V. Prove that

$$
\left| \lambda_ {1} \right| ^ {2} + \dots + \left| \lambda_ {n} \right| ^ {2} \leq \sum_ {k = 1} ^ {n} \sum_ {j = 1} ^ {n} \left| A _ {j, k} \right| ^ {2}.
$$

21 Suppose V is an inner product space. Suppose $T \in { \mathcal { L } } ( V )$ and

$$
\| T ^ {*} v \| \leq \| T v \|
$$

for every $\nu \in V .$ . Prove that T is normal.

[The exercise abovefails on infinite-dimensional inner product spaces, leading to what are called hyponormal operators, which have a welldeveloped theory.]

## 10.B Determinant

## Determinant of an Operator

Now we are ready to define the determinant of an operator. Notice that the definition below mimics the approach we took when defining the trace, with the product of the eigenvalues replacing the sum of the eigenvalues.

## 10.20 Definition determinant ofan operator, det $T$

Suppose $T \in { \mathcal { L } } ( V )$ .

If $\mathbf { F } = \mathbf { C }$ , then the determinant of $T$ is the product of the eigenvalues of T, with each eigenvalue repeated according to its multiplicity.

\- If $\mathbf { F } = \mathbf { R }$ , then the determinant of $T$ is the product of the eigenvalues of $T _ { \mathbf { C } }$ , with each eigenvalue repeated according to its multiplicity.

The determinant of $T$ is denoted by det $T .$

If $\lambda _ { 1 } , \ldots , \lambda _ { m }$ are the distinct eigenvalues of $T$ (or of $T _ { \mathbf { C } }$ if $V$ is a real vector space) with multiplicities $d _ { 1 } , \ldots , d _ { m }$ , then the definition above implies

$$
\det T = \lambda_ {1} ^ {d _ {1}} \dots \lambda_ {m} ^ {d _ {m}}.
$$

Or if you prefer to list the eigenvalues with each repeated according to its multiplicity, then the eigenvalues could be denoted $\lambda _ { 1 } , \ldots , \lambda _ { n }$ (where the index n equals dim V) and the definition above implies

$$
\det T = \lambda_ {1} \dots \lambda_ {n}.
$$

10.21 Example Suppose $T \in \mathcal { L } ( \mathbf { C } ^ { 3 } )$ is the operator whose matrix is

$$
\left( \begin{array}{c c c} 3 & - 1 & - 2 \\ 3 & 2 & - 3 \\ 1 & 2 & 0 \end{array} \right).
$$

Then the eigenvalues of $T$ are $1 , 2 + 3 i$ , and $2 - 3 i$ , each with multiplicity 1, as you can verify. Computing the product of the eigenvalues, we find that det $T = 1 \cdot ( 2 + 3 i ) \cdot ( 2 - 3 i )$ ; in other words, det $T = 1 3 .$

The determinant has a close connection with the characteristic polynomial. Suppose $\lambda _ { 1 } , \ldots , \lambda _ { n }$ are the eigenvalues of $T$ (or of $T _ { \mathbf { C } }$ if V is a real vector space) with each eigenvalue repeated according to its multiplicity. Then the expression for the characteristic polynomial of T given by 10.11 gives the following result.

## 10.22 Determinant and characteristic polynomial

Suppose $T \in { \mathcal { L } } ( V )$ . Let n dim V. Then det T equals $( - 1 ) ^ { n }$ times the constant term of the characteristic polynomial of T.

Combining the result above and 10.12, we have the following result.

## 10.23 Characteristic polynomial, trace, and determinant

Suppose $T \in { \mathcal { L } } ( V )$ Then the characteristic polynomial of T can be written as

$$
z ^ {n} - (\operatorname{trace} T) z ^ {n - 1} + \dots + (- 1) ^ {n} (\det T).
$$

We turn now to some simple but important properties of determinants. Later we will discover how to calculate det T from the matrix of T (with respect to an arbitrary basis).

The crucial result below has an easy proof due to our definition.

## 10.24 Invertible is equivalent to nonzero determinant

An operator on V is invertible if and only if its determinant is nonzero.

Proof First suppose V is a complex vector space and $T ~ \in ~ { \mathcal { L } } ( V )$ The operator T is invertible if and only if 0 is not an eigenvalue of T. Clearly this happens if and only if the product of the eigenvalues of $T$ is not 0. Thus $T$ is invertible if and only if det $T \neq 0$ , as desired.

Now consider the case where V is a real vector space and $T \in { \mathcal { L } } ( V )$ Again, T is invertible if and only if 0 is not an eigenvalue of T, which happens if and only if 0 is not an eigenvalue of $T _ { \mathbf { C } }$ (because $T _ { \mathbf { C } }$ and T have the same real eigenvalues by 9.11). Thus again we see that T is invertible if and only if det $T \neq 0$

Some textbooks take the result below as the definition of the characteristic polynomial and then have our definition of the characteristic polynomial as a consequence.

## 10.25 Characteristic polynomial of T equals det $( z I - T )$

Suppose $T \in { \mathcal { L } } ( V )$ Then the characteristic polynomial of T equals $\operatorname* { d e t } ( z I - T )$

Proof First suppose V is a complex vector space. If $\lambda , z \in \mathbf { C }$ , then - is an eigenvalue of $T$ if and only $\mathrm { i f } \ z - \lambda$ is an eigenvalue of $z I - T ,$ , as can be seen from the equation

$$
- (T - \lambda I) = (z I - T) - (z - \lambda) I.
$$

Raising both sides of this equation to the dim V power and then taking nul spaces of both sides shows that the multiplicity of - as an eigenvalue of $T$ equals the multiplicity of $z - \lambda$ as an eigenvalue of $z I - T .$

Let $\lambda _ { 1 } , \ldots , \lambda _ { n }$ denote the eigenvalues of $T ,$ repeated according to multiplicity. Thus for $z \in \mathbf { C }$ , the paragraph above shows that the eigenvalues of $z I - T$ are $z - \lambda _ { 1 } , \ldots , z - \lambda _ { n }$ , repeated according to multiplicity. The determinant of $z I - T$ is the product of these eigenvalues. In other words,

$$
\det (z I - T) = (z - \lambda_ {1}) \dots (z - \lambda_ {n}).
$$

The right side of the equation above is, by definition, the characteristic polynomial of $T ,$ completing the proof when V is a complex vector space.

Now suppose V is a real vector space. Applying the complex case to $T _ { \mathbf { C } }$ gives the desired result.

## Determinant of a Matrix

Our next task is to discover how to compute det T from the matrix of T (with respect to an arbitrary basis). Let’s start with the easiest situation. Suppose V is a complex vector space, $T \in { \mathcal { L } } ( V )$ , and we choose a basis of V as in 8.29. With respect to that basis, T has an upper-triangular matrix with the diagonal of the matrix containing precisely the eigenvalues of $T ,$ each repeated according to its multiplicity. Thus det $T$ equals the product of the diagonal entries of ${ \mathcal { M } } ( T )$ with respect to that basis.

When dealing with the trace in the previous section, we discovered that the formula (trace = sum of diagonal entries) that worked for the upper-triangular matrix given by 8.29 also worked with respect to an arbitrary basis. Could that also work for determinants? In other words, is the determinant of an operator equal to the product of the diagonal entries of the matrix of the operator with respect to an arbitrary basis?

Unfortunately, the determinant is more complicated than the trace. In particular, det $T$ need not equal the product of the diagonal entries of ${ \mathcal { M } } ( T )$ with respect to an arbitrary basis. For example, the operator in Example 10.21 has determinant 13 but the product of the diagonal entries of its matrix equals 0.

For each square matrix A, we want to define the determinant of $A .$ , denoted det $A$ , so that det $\boldsymbol { T } = \operatorname* { d e t } \boldsymbol { \mathcal { M } } ( \boldsymbol { T } )$ regardless of which basis is used to compute ${ \mathcal { M } } ( T )$ . We begin our search for the correct definition of the determinant of a matrix by calculating the determinants of some special operators.

10.26 Example Suppose $a _ { 1 } , \dotsc , a _ { n } \in \mathbf { F }$ . Let

$$
A = \left( \begin{array}{c c c c c} 0 & & & & a _ {n} \\ a _ {1} & 0 & & & \\ & a _ {2} & 0 & & \\ & & \ddots & \ddots & \\ & & & a _ {n - 1} & 0 \end{array} \right);
$$

here all entries of the matrix are 0 except for the upper-right corner and along the line just below the diagonal. Suppose $\nu _ { 1 } , \ldots , \nu _ { n }$ is a basis of $V$ and $T \in { \mathcal { L } } ( V )$ is such that $\mathcal { M } ( T , ( \nu _ { 1 } , \ldots , \nu _ { n } ) ) = A$ . Find the determinant of $T .$

Solution First assume $a _ { j } \neq 0$ for each $j = 1 , \dotsc , n - 1$ . Note that the list $\nu _ { 1 } , T \nu _ { 1 } , T ^ { 2 } \nu _ { 1 } , . . . , T ^ { n - 1 } \nu _ { 1 }$ equals $\nu _ { 1 } , a _ { 1 } \nu _ { 2 } , a _ { 1 } a _ { 2 } \nu _ { 3 } , \ldots , a _ { 1 } \cdots a _ { n - 1 } \nu _ { n }$

```txt
Computing the minimal polynomial is often an efficient method of finding the characteristic polynomial, as is done in this example.
```

Thus $\nu _ { 1 } , T \nu _ { 1 } , \ldots , T ^ { n - 1 } \nu _ { 1 }$ is linearly independent (because the $\boldsymbol { a } ^ { \prime } \boldsymbol { \mathrm { s } }$ are all nonzero). Hence if $p$ is a monic polynomial with degree at most $n - 1$ , then $p ( T ) \nu _ { 1 } \neq 0$ . Thus the minimal polynomial of T cannot have degree less than n.

As you should verify, $T ^ { n } \nu _ { j } = a _ { 1 } \cdot \cdot \cdot a _ { n } \nu _ { j }$ for each $j$ . Thus we have $T ^ { n } = a _ { 1 } \cdots a _ { n } I .$ Hence $z ^ { n } - a _ { 1 } \cdots a _ { n }$ is the minimal polynomial of $T .$ Because $n = \dim V$ and the characteristic polynomial is a polynomial multiple of the minimal polynomial (9.26), this implies that $z ^ { n } - a _ { 1 } \cdots a _ { n }$ is also the characteristic polynomial of $T .$

Thus 10.22 implies that

$$
\det T = (- 1) ^ {n - 1} a _ {1} \dots a _ {n}.
$$

If some $a _ { j }$ equals $0 ,$ then $T \nu _ { j } = 0$ for some $j$ , which implies that 0 is an eigenvalue of $T$ and hence det $T = 0$ . In other words, the formula above also holds if some $a _ { j }$ equals 0.

Thus in order to have det $T = \operatorname* { d e t } \mathcal { M } ( T )$ , we will have to make the determinant of the matrix in Example 10.26 equal to $( - 1 ) ^ { n - 1 } a _ { 1 } \cdot \cdot \cdot a _ { n }$ . However, we do not yet have enough evidence to make a reasonable guess about the proper definition of the determinant of an arbitrary square matrix.

To compute the determinants of a more complicated class of operators, we introduce the notion of permutation.

## 10.27 Definition permutation, perm n

A permutation of $( 1 , \ldots , n )$ is a list $( m _ { 1 } , \ldots , m _ { n } )$ that contains each of the numbers $1 , \ldots , n$ exactly once.

\- The set of all permutations of $( 1 , \ldots , n )$ is denoted perm n.

For example, .2; 3; 4; 5; 1/ 2 perm 5. You should think of an element of perm n as a rearrangement of the first n integers.

10.28 Example Suppose $a _ { 1 } , \dotsc , a _ { n } \in \mathbf { F }$ and $\nu _ { 1 } , \ldots , \nu _ { n }$ is a basis of V. Consider a permutation $( p _ { 1 } , \ldots , p _ { n } ) \in$ perm n that can be obtained as follows: break $( 1 , \ldots , n )$ into lists of consecutive integers and in each list move the first term to the end of that list. For example, taking $n = 9 .$ , the permutation

$$
(2, 3, 1, 5, 6, 7, 4, 9, 8)
$$

is obtained from .1; 2; 3/; .4; 5; 6; 7/; .8; 9/ by moving the first term of each of these lists to the end, producing .2; 3; 1/; .5; 6; 7; 4/; .9; 8/, and then putting these together to form the permutation displayed above.

Let $T \in { \mathcal { L } } ( V )$ be the operator such that

$$
T v _ {k} = a _ {k} v _ {p _ {k}}
$$

for $k = 1 , \ldots , n$ . Find det T.

Solution This generalizes Example 10.26, because if $( p _ { 1 } , \ldots , p _ { n } )$ is the permutation $( 2 , 3 , \ldots , n , 1 )$ , then our operator T is the same as the operator $T$ in Example 10.26.

With respect to the basis $\nu _ { 1 } , \ldots , \nu _ { n }$ , the matrix of the operator $T$ is a block diagonal matrix

$$
A = \left( \begin{array}{c c c} A _ {1} & & 0 \\ & \ddots & \\ 0 & & A _ {M} \end{array} \right),
$$

where each block is a square matrix of the form of the matrix in 10.26.

Correspondingly, we can write $V = V _ { 1 } \oplus \cdots \oplus V _ { M }$ , where each $V _ { j }$ is invariant under $T$ and each $T | _ { V _ { j } }$ is of the form of the operator in 10.26. Because det $T = ( \mathrm { d e t } T | _ { V _ { 1 } } ) \cdot \cdot \cdot$ .det $T | _ { V _ { M } } )$ (because the dimensions of the generalized eigenspaces in the $V _ { j }$ add up to dim $V )$ , we have

$$
\det T = (- 1) ^ {n _ {1} - 1} \dots (- 1) ^ {n _ {M} - 1} a _ {1} \dots a _ {n},
$$

where $V _ { j }$ has dimension $n _ { j }$ (and correspondingly each $A _ { j }$ has size $n _ { j } { \mathrm { - } } \mathsf { b y } { \mathrm { - } } n _ { j } )$ and we have used the result from 10.26.

The number $( - 1 ) ^ { n _ { 1 } - 1 } \cdots ( - 1 ) ^ { n _ { M } - 1 }$ that appears above is called the sign of the corresponding permutation $( p _ { 1 } , \ldots , p _ { n } )$ , denoted sign $( p _ { 1 } , \ldots , p _ { n } )$ [this is a temporary definition that we will change to an equivalent definition later, when we define the sign of an arbitrary permutation].

To put this into a form that does not depend on the particular permutation $( p _ { 1 } , \ldots , p _ { n } )$ , let $A _ { j , k }$ denote the entry in row $j$ , column $k$ , of the matrix A from Example 10.28. Thus

$$
A _ {j, k} = \left\{ \begin{array}{l l} 0 & \text { if } j \neq p _ {k}; \\ a _ {k} & \text { if } j = p _ {k}. \end{array} \right.
$$

Example 10.28 shows that we want

10.29

$$
\det A = \sum_ {(m _ {1}, \dots , m _ {n}) \in \operatorname{perm} n} \left(\operatorname{sign} (m _ {1}, \dots , m _ {n})\right) A _ {m _ {1}, 1} \dots A _ {m _ {n}, n};
$$

note that each summand is 0 except the one corresponding to the permutation $( p _ { 1 } , \ldots , p _ { n } )$ [which is why it does not matter that the sign of the other permutations is not yet defined].

We can now guess that det A should be defined by 10.29 for an arbitrary square matrix A. This will turn out to be correct. We will now dispense with the motivation and begin the more formal approach. First we will need to define the sign of an arbitrary permutation.

## 10.30 Definition sign of a permutation

\- The sign of a permutation $( m _ { 1 } , \ldots , m _ { n } )$ is defined to be 1 if the number of pairs of integers .j; k/ with $1 \leq j < k \leq n$ such that j appears after $k$ in the list $( m _ { 1 } , \ldots , m _ { n } )$ is even and 1 if the number of such pairs is odd.

\- In other words, the sign of a permutation equals 1 if the natural order has been changed an even number of times and equals 1 if the natural order has been changed an odd number of times.

## 10.31 Example sign ofpermutation

\- The only pair of integers .j; k/ with j < k such that j appears after k in the list .2; 1; 3; 4/ is .1; 2/. Thus the permutation .2; 1; 3; 4/ has sign <sub></sub>1.

\- In the permutation .2; 3; : : : ; n; 1/, the only pairs .j; k/ with j < k that appear with changed order are .1; 2/; .1; 3/; : : : ; .1; n/; because we have n 1 such pairs, the sign of this permutation equals . 1/<sup>n-1</sup> (note that the same quantity appeared in Example 10.26).

The next result shows that interchanging two entries of a permutation changes the sign of the permutation.

## 10.32 Interchanging two entries in a permutation

Interchanging two entries in a permutation multiplies the sign of the permutation by 1.

Proof Suppose we have two permutations, where the second permutation is obtained from the first by interchanging two entries. If the two interchanged entries were in their natural order in the first permutation, then they no longer are in the second permutation, and vice versa, for a net change (so far) of 1 or 1 (both odd numbers) in the number of pairs not in their natural order.

Consider each entry between the two interchanged entries. If an intermediate entry was originally in the natural order

Some texts use the term signum, which means the same as sign.

with respect to both interchanged entries, then it is now in the natural order with respect to neither interchanged entry. Similarly, if an intermediate entry was originally in the natural order with respect to neither of the interchanged entries, then it is now in the natural order with respect to both interchanged entries. If an intermediate entry was originally in the natural order with respect to exactly one of the interchanged entries, then that is still true. Thus the net change for each intermediate entry in the number of pairs not in their natural order is 2, 2, or 0 (all even numbers).

For all the other entries, there is no change in the number of pairs not in their natural order. Thus the total net change in the number of pairs not in their natural order is an odd number. Thus the sign of the second permutation equals 1 times the sign of the first permutation. ■

Our motivation for the next definition comes from 10.29.

## 10.33 Definition determinant ofa matrix, det A

Suppose A is an n-by-n matrix

$$
A = \left( \begin{array}{c c c} A _ {1, 1} & \ldots & A _ {1, n} \\ \vdots & & \vdots \\ A _ {n, 1} & \ldots & A _ {n, n} \end{array} \right).
$$

The determinant of A, denoted det A, is defined by

$$
\det A = \sum_ {(m _ {1}, \dots , m _ {n}) \in \operatorname{perm} n} \left(\operatorname{sign} (m _ {1}, \dots , m _ {n})\right) A _ {m _ {1}, 1} \dots A _ {m _ {n}, n}.
$$

## 10.34 Example determinants

\- If A is the 1-by-1 matrix $[ A _ { 1 , 1 } ]$ , then det $A = A _ { 1 , 1 }$ , because perm 1 has only one element, namely .1/, which has sign 1.

\- Clearly perm 2 has only two elements, namely .1; 2/, which has sign 1, and .2; 1/, which has sign <sub></sub>1. Thus

$$
\det \left( \begin{array}{c c} A _ {1, 1} & A _ {1, 2} \\ A _ {2, 1} & A _ {2, 2} \end{array} \right) = A _ {1, 1} A _ {2, 2} - A _ {2, 1} A _ {1, 2}.
$$

The set perm 3 contains six elements. In general, perm n contains nŠ elements. Note that nŠ rapidly grows large as n increases.

To make sure you understand this process, you should now find the formula for the determinant of an arbitrary 3-by-3 matrix using just the definition given above.

10.35 Example Compute the determinant of an upper-triangular matrix

$$
A = \left( \begin{array}{c c c} A _ {1, 1} & & * \\ & \ddots & \\ 0 & & A _ {n, n} \end{array} \right).
$$

Solution The permutation $( 1 , 2 , \ldots , n )$ has sign 1 and thus contributes a term of $A _ { 1 , 1 } \cdots A _ { n , n }$ to the sum defining det A in 10.33. Any other permutation $( m _ { 1 } , \ldots , m _ { n } ) \in$ perm n contains at least one entry $m _ { j }$ with $m _ { j } > j$ , which means that $A _ { m _ { j } , j } = 0$ (because A is upper triangular). Thus all the other terms in the sum in 10.33 make no contribution.

Hence det $A = A _ { 1 , 1 } \cdots A _ { n , n }$ . In other words, the determinant of an uppertriangular matrix equals the product of the diagonal entries.

Suppose V is a complex vector space, $T \in { \mathcal { L } } ( V )$ , and we choose a basis of V as in 8.29. With respect to that basis, $T$ has an upper-triangular matrix with the diagonal of the matrix containing precisely the eigenvalues of $T ,$ each repeated according to its multiplicity. Thus Example 10.35 tells us that det $T = \operatorname* { d e t } \mathcal { M } ( T )$ , where the matrix is with respect to that basis.

Our goal is to prove that det $T = \operatorname* { d e t } \mathcal { M } ( T )$ for every basis of $V ,$ not just the basis from 8.29. To do this, we will need to develop some properties of determinants of matrices. The result below is the first of the properties we will need.

## 10.36 Interchanging two columns in a matrix

Suppose A is a square matrix and B is the matrix obtained from A by interchanging two columns. Then

$$
\det A = - \det B.
$$

Proof Think of the sum defining det A in 10.33 and the corresponding sum defining det B. The same products of $\boldsymbol { A } _ { j , \boldsymbol { k } } \mathrm { \tilde { \Sigma } }$ appear in both sums, although they correspond to different permutations. The permutation corresponding to a given product of $\boldsymbol { A } _ { j , \boldsymbol { k } } \mathrm { \tilde { s } }$ when computing det B is obtained by interchanging two entries in the corresponding permutation when computing det A, thus multiplying the sign of the permutation by 1 (see 10.32). Hence we see that det $A = - \operatorname* { d e t } B$ ■

If $T \in { \mathcal { L } } ( V )$ and the matrix of T (with respect to some basis) has two equal columns, then $T$ is not injective and hence det $T = 0$ . Although this comment makes the next result plausible, it cannot be used in the proof, because we do not yet know that det $T = \operatorname* { d e t } \mathcal { M } ( T )$ for every choice of basis.

## 10.37 Matrices with two equal columns

If A is a square matrix that has two equal columns, then det $A = 0$

Proof Suppose A is a square matrix that has two equal columns. Interchanging the two equal columns of A gives the original matrix A. Thus from 10.36 (with $B = A )$ , we have

$$
\det A = - \det A,
$$

which implies that det $A = 0$

Recall from 3.44 that if A is an n-by-n matrix

$$
A = \left( \begin{array}{c c c} A _ {1, 1} & \ldots & A _ {1, n} \\ \vdots & & \vdots \\ A _ {n, 1} & \ldots & A _ {n, n} \end{array} \right),
$$

then we can think of the $k ^ { \mathrm { { t h } } }$ column of A as an n-by-1 matrix denoted $A _ { \cdot , k }$ :

$$
A _ {., k} = \left( \begin{array}{c} A _ {1, k} \\ \vdots \\ A _ {n, k} \end{array} \right).
$$

Some books define the determinant to be the function defined on the square matrices that is linear as a function of each column separately and that satisfies 10.38 and det I 1. To prove that such a function exists and that it is unique takes a nontrivial amount ofwork.

Note that $A _ { j , k }$ , with two subscripts, denotes an entry of A, whereas $A _ { \cdot , k }$ , with a dot as a placeholder and one subscript, denotes a column of A. This notation allows us to write A in the form

$$
( \begin{array}{c c c} A _ {., 1} & \ldots & A _ {., n} \end{array} ),
$$

which will be useful.

The next result shows that a permutation of the columns of a matrix changes the determinant by a factor of the sign of the permutation.

## 10.38 Permuting the columns of a matrix

Suppose $A = \left( \begin{array} { l l l } { A . , 1 } & { \ldots } & { A . , n } \end{array} \right)$ is an n-by-n matrix and $( m _ { 1 } , \ldots , m _ { n } )$ is a permutation. Then

$$
\det (A _ {\cdot , m _ {1}} \dots A _ {\cdot , m _ {n}}) = (\operatorname{sign} (m _ {1}, \dots , m _ {n})) \det A.
$$

Proof We can transform the matrix $\left( \begin{array} { l l l } { A . , . m _ { 1 } } & { \ldots } & { A . , . m _ { n } } \end{array} \right)$ into A through a series of steps. In each step, we interchange two columns and hence multiply the determinant by 1 (see 10.36). The number of steps needed equals the number of steps needed to transform the permutation $( m _ { 1 } , \ldots , m _ { n } )$ into the permutation $( 1 , \ldots , n )$ by interchanging two entries in each step. The proof is completed by noting that the number of such steps is even if $( m _ { 1 } , \ldots , m _ { n } )$ has sign 1, odd if $( m _ { 1 } , \ldots , m _ { n } )$ has sign 1 (this follows from 10.32, along with the observation that the permutation $( 1 , \ldots , n )$ has sign 1).

The next result about determinants will also be useful.

## 10.39 Determinant is a linear function of each column

Suppose k; n are positive integers with $1 \leq k \leq n$ . Fix n-by-1 matrices $A \cdot , _ { 1 } , \ldots , A \cdot , _ { n }$ except $A _ { \cdot , k }$ Then the function that takes an n-by-1 column vector $A _ { \cdot , k }$ to

$$
\det (A _ {., 1} \dots A _ {., k} \dots A _ {., n})
$$

is a linear map from the vector space of n-by-1 matrices with entries in F to F.

Proof The linearity follows easily from 10.33, where each term in the sum contains precisely one entry from the $k ^ { \mathrm { { t h } } }$ column of A. ■

Now we are ready to prove one of the key properties about determinants of square matrices. This property will enable us to connect the determinant of an operator with the determinant of its

The result below was first proved in 1812 by French mathematicians Jacques Binet and Augustin-Louis Cauchy.

matrix. Note that this proof is considerably more complicated than the proof of the corresponding result about the trace (see 10.14).

## 10.40 Determinant is multiplicative

Suppose A and B are square matrices of the same size. Then

$$
\det (A B) = \det (B A) = (\det A) (\det B).
$$

Proof Write $A = \left( \begin{array} { l l l } { A . , } & { \ . \cdot } & { A . , n } \end{array} \right)$ , where each $A _ { \cdot , k }$ is an n-by-1 column of A. Also write

$$
B = \left( \begin{array}{c c c} B _ {1, 1} & \ldots & B _ {1, n} \\ \vdots & & \vdots \\ B _ {n, 1} & \ldots & B _ {n, n} \end{array} \right) = ( \begin{array}{c c c} B _ {\cdot , 1} & \ldots & B _ {\cdot , n} \end{array} ),
$$

where each $B _ { \cdot , k }$ is an n-by-1 column of B. Let $e _ { k }$ denote the n-by-1 matrix that equals 1 in the $k ^ { \mathrm { { t h } } }$ row and 0 elsewhere. Note that $A e _ { k } = A . _ { , k }$ and $B { e } _ { k } = B _ { \cdot , k }$ . Furthermore, $\begin{array} { r } { B _ { \cdot , k } = \sum _ { m = 1 } ^ { n } B _ { m , k } e _ { m } } \end{array}$

First we will prove det $( A B ) = ( \operatorname * { d e t } A ) ( \operatorname * { d e t } B )$ . As we observed earlier (see 3.49), the definition of matrix multiplication easily implies that $A B = ( \ A B . , . . . . . . . . . . . . . . .$ . Thus

$$
\begin{array}{l} \det (A B) = \det (A B _ {\cdot , 1} \dots A B _ {\cdot , n}) \\ \qquad = \det (A (\sum_ {m _ {1} = 1} ^ {n} B _ {m _ {1}, 1} e _ {m _ {1}}) \dots A (\sum_ {m _ {n} = 1} ^ {n} B _ {m _ {n}, n} e _ {m _ {n}})) \\ \qquad = \det (\sum_ {m _ {1} = 1} ^ {n} B _ {m _ {1}, 1} A e _ {m _ {1}} \dots \sum_ {m _ {n} = 1} ^ {n} B _ {m _ {n}, n} A e _ {m _ {n}}) \\ \qquad = \sum_ {m _ {1} = 1} ^ {n} \dots \sum_ {m _ {n} = 1} ^ {n} B _ {m _ {1}, 1} \dots B _ {m _ {n}, n} \det (A e _ {m _ {1}} \dots A e _ {m _ {n}}), \end{array}
$$

where the last equality comes from repeated applications of the linearity of det as a function of one column at a time (10.39). In the last sum above, all terms in which $m _ { j } = m _ { k }$ for some $j \neq k$ can be ignored, because the determinant of a matrix with two equal columns is 0 (by 10.37). Thus instead of summing over all $m _ { 1 } , \ldots , m _ { n }$ with each $m _ { j }$ taking on values $1 , \ldots , n$ , we can sum just over the permutations, where the $m _ { j } \mathbf { \bar { s } }$ have distinct values. In other words,

$$
\begin{array}{l} \det (A B) = \sum_ {(m _ {1}, \dots , m _ {n}) \in \operatorname{perm} n} B _ {m _ {1}, 1} \dots B _ {m _ {n}, n} \det (A e _ {m _ {1}} \dots A e _ {m _ {n}}) \\ = \sum_ {(m _ {1}, \dots , m _ {n}) \in \operatorname{perm} n} B _ {m _ {1}, 1} \dots B _ {m _ {n}, n} (\operatorname{sign} (m _ {1}, \dots , m _ {n})) \det A \\ = (\det A) \sum_ {(m _ {1}, \dots , m _ {n}) \in \operatorname{perm} n} (\operatorname{sign} (m _ {1}, \dots , m _ {n})) B _ {m _ {1}, 1} \dots B _ {m _ {n}, n} \\ = (\det A) (\det B), \end{array}
$$

where the second equality comes from 10.38.

In the paragraph above, we proved that de $( A B ) = ( \operatorname* { d e t } A ) ( \operatorname* { d e t } B )$ . Interchanging the roles of A and B, we have $\operatorname* { d e t } ( B A ) = ( \operatorname* { d e t } B ) ( \operatorname* { d e t } A )$ . The last equation can be rewritten as det $( B A ) = ( \operatorname* { d e t } A ) ( \operatorname* { d e t } B )$ , completing the proof.

Note the similarity of the proof of the next result to the proof of the analogous result about the trace (see 10.15).

Now we can prove that the determinant of the matrix of an operator is independent of the basis with respect to which the matrix is computed.

## 10.41 Determinant of matrix of operator does not depend on basis

Let $T \in { \mathcal { L } } ( V )$ . Suppose $u _ { 1 } , \ldots , u _ { n }$ and $\nu _ { 1 } , \ldots , \nu _ { n }$ are bases of V. Then

$$
\det \mathcal {M} \big (T, (u _ {1}, \dots , u _ {n}) \big) = \det \mathcal {M} \big (T, (v _ {1}, \dots , v _ {n}) \big).
$$

Proof Let $A = \mathcal { M } \big ( I , ( u _ { 1 } , \ldots , u _ { n } ) , ( \nu _ { 1 } , \ldots , \nu _ { n } ) \big )$ . Then

$$
\begin{array}{l} \det \mathcal {M} \big (T, (u _ {1}, \ldots , u _ {n}) \big) = \det \Big (A ^ {- 1} \big (\mathcal {M} \big (T, (v _ {1}, \ldots , v _ {n}) \big) A \big) \Big) \\ \qquad = \det \Big (\big (\mathcal {M} \big (T, (v _ {1}, \ldots , v _ {n}) \big) A \big) A ^ {- 1} \Big) \\ \qquad = \det \mathcal {M} \big (T, (v _ {1}, \ldots , v _ {n}) \big), \end{array}
$$

where the first equality follows from 10.7 and the second equality follows from 10.40. The third equality completes the proof. ■

The result below states that the determinant of an operator equals the determinant of the matrix of the operator. This theorem does not specify a basis because, by the result above, the determinant of the matrix of an operator is the same for every choice of basis.

10.42 Determinant of an operator equals determinant of its matrix

Suppose $T \in { \mathcal { L } } ( V )$ . Then det $T = \operatorname* { d e t } \mathcal { M } ( T )$

Proof As noted above, 10.41 implies that det ${ \mathcal { M } } ( T )$ is independent of which basis of V we choose. Thus to show that det $T = \operatorname* { d e t } \mathcal { M } ( T )$ for every basis of V, we need only show that the result holds for some basis of V.

As we have already discussed, if V is a complex vector space, then choosing a basis of V as in 8.29 gives the desired result. If V is a real vector space, then applying the complex case to the complexification $T _ { \mathbf { C } }$ (which is used to define det T) gives the desired result. ■

If we know the matrix of an operator on a complex vector space, the result above allows us to find the product of all the eigenvalues without finding any of the eigenvalues.

10.43 Example Suppose $T$ is the operator on $\mathbf { C } ^ { 5 }$ whose matrix is

$$
\left( \begin{array}{c c c c c} 0 & 0 & 0 & 0 & - 3 \\ 1 & 0 & 0 & 0 & 6 \\ 0 & 1 & 0 & 0 & 0 \\ 0 & 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 1 & 0 \end{array} \right).
$$

No one knows an exact formula for any of the eigenvalues of this operator. However, we do know that the product of the eigenvalues equals 3, because the determinant of the matrix above equals 3.

We can use 10.42 to give easy proofs of some useful properties about determinants of operators by shifting to the language of determinants of matrices, where certain properties have already been proved or are obvious. We carry out this procedure in the next result.

## 10.44 Determinant is multiplicative

Suppose S; $T \in { \mathcal { L } } ( V )$ . Then

$$
\det (S T) = \det (T S) = (\det S) (\det T).
$$

Proof Choose a basis of V. Then

$$
\begin{array}{r l} \det (S T) & = \det \mathcal {M} (S T) \\ & = \det \bigl (\mathcal {M} (S) \mathcal {M} (T) \bigr) \\ & = \bigl (\det \mathcal {M} (S) \bigr) \bigl (\det \mathcal {M} (T) \bigr) \\ & = (\det S) (\det T), \end{array}
$$

where the first and last equalities come from 10.42 and the third equality comes from 10.40.

In the paragraph above, we proved that de $( S T ) = ( \operatorname * { d e t } S ) ( \operatorname * { d e t } T )$ . Interchanging the roles of S and T, we have det $( T S ) = ( \operatorname * { d e t } T ) ( \operatorname * { d e t } S )$ . Because multiplication of elements of F is commutative, the last equation can be rewritten as det $( T S ) = ( \operatorname * { d e t } S ) ( \operatorname * { d e t } T )$ , completing the proof. ■

## The Sign of the Determinant

We proved the basic results of linear algebra before introducing determinants in this final chapter. Although determinants have value as a research tool in more advanced subjects, they play little role in basic linear algebra (when the subject is done right).

Most applied mathematicians agree that determinants should rarely be used in serious numeric calculations.

Determinants do have one important application in undergraduate mathematics, namely, in computing certain volumes and integrals. In this subsection we interpret the meaning of the sign of

the determinant on a real vector space. Then in the final subsection we will use the linear algebra we have learned to make clear the connection between determinants and these applications. Thus we will be dealing with a part of analysis that uses linear algebra.

We will begin with some purely linear algebra results that will also be useful when investigating volumes. Our setting will be inner product spaces. Recall that an isometry on an inner product space is an operator that preserves norms. The next result shows that every isometry has determinant with absolute value 1.

## 10.45 Isometries have determinant with absolute value 1

Suppose V is an inner product space and $S \in { \mathcal { L } } ( V )$ is an isometry. Then jdet $S | = 1$

Proof First consider the case where V is a complex inner product space. Then all the eigenvalues of S have absolute value 1 (see the proof of 7.43). Thus the product of the eigenvalues of S, counting multiplicity, has absolute value one. In other words, jdet $S | = 1$ , as desired.

Now suppose V is a real inner product space. We present two different proofs in this case.

Proof 1: With respect to the inner product on the complexification $V _ { \mathbf { C } }$ given by Exercise 3 in Section 9.B, it is easy to see that $S _ { \mathbf { C } }$ is an isometry on $V _ { \mathbf { C } }$ Thus by the complex case that we have already done, we have jdet $S _ { \mathbf { C } } | = 1$ By definition of the determinant on real vector spaces, we have det $S = \operatorname* { d e t } S _ { \mathbf { C } }$ and thus jdet $S | = 1$ , completing the proof.

Proof 2: By 9.36, there is an orthonormal basis of V with respect to which ${ \mathcal { M } } ( S )$ is a block diagonal matrix, where each block on the diagonal is a 1-by-1 matrix containing 1 $\mathrm { o r } - 1$ or a 2-by-2 matrix of the form

$$
\left( \begin{array}{c c} \cos \theta & - \sin \theta \\ \sin \theta & \cos \theta \end{array} \right),
$$

with $\theta \in ( 0 , \pi )$ . Note that the determinant of each 2-by-2 matrix of the form above equals 1 (because $\cos ^ { 2 } \theta + \sin ^ { 2 } \theta = 1 )$ . Thus the determinant of $S$ , which is the product of the determinants of the blocks (see Exercise 6), is the product of $1 \mathrm { { } } \mathrm { { } } \mathrm { { s } }$ and $- 1 \ ' _ { \mathrm { s } }$ . Hence, jdet $S | = 1$ , as desired. ■

The Real Spectral Theorem 7.29 states that a self-adjoint operator $T$ on a real inner product space has an orthonormal basis consisting of eigenvectors. With respect to such a basis, the number of times each eigenvalue appears on the diagonal of ${ \mathcal { M } } ( T )$ is its multiplicity. Thus det $T$ equals the product of its eigenvalues, counting multiplicity (of course, this holds for every operator, self-adjoint or not, on a complex vector space).

Recall that if V is an inner product space and $T \in { \mathcal { L } } ( V )$ , then $T ^ { * } T$ is a positive operator and hence has a unique positive square root, denoted $\sqrt { T ^ { * } T }$ (see 7.35 and 7.36). Because $\sqrt { T ^ { * } T }$ is positive, all its eigenvalues are nonnegative (again, see 7.35), and hence det $\sqrt { T ^ { * } T } \geq 0$ . These considerations play a role in next example.

10.46 Example Suppose V is a real inner product space and $T \in { \mathcal { L } } ( V )$ is invertible (and thus det T is either positive or negative). Attach a geometric meaning to the sign of det T.

Solution First we consider an isometry $S \in { \mathcal { L } } ( V )$ . By 10.45, the determinant of S equals 1 or 1. Note that

$$
\{v \in V: S v = - v \}
$$

```txt
We are not formally defining the phrase “reverses direction” because these comments are meant only as an intuitive aid to our understanding.
```

is the eigenspace $E ( - 1 , S )$ . Thinking geometrically, we could say that this is the subspace on which S reverses direction. An examination of proof 2 of 10.45 shows that det $S ~ = ~ 1$ if this subspace has even dimension and det $S ~ = ~ - 1$ if this subspace has odd dimension.

Returning to our arbitrary invertible operator $T \in { \mathcal { L } } ( V )$ , by the Polar Decomposition (7.45) there is an isometry $S \in { \mathcal { L } } ( V )$ such that

$$
T = S \sqrt {T ^ {*} T}.
$$

Now 10.44 tells us that

$$
\det T = (\det S) (\det \sqrt {T ^ {*} T}).
$$

The remarks just before this example pointed out that det $\sqrt { T ^ { * } T } \geq 0$ . Thus whether det T is positive or negative depends on whether det S is positive or negative. As we saw in the paragraph above, this depends on whether the subspace on which S reverses direction has even or odd dimension.

Because T is the product of S and an operator that never reverses direction (namely, $\sqrt { T ^ { * } T } )$ , we can reasonably say that whether det $T$ is positive or negative depends on whether T reverses vectors an even or an odd number of times.

## Volume

The next result will be a key tool in our investigation of volume. Recall that our remarks before Example 10.46 pointed out that det $\sqrt { T ^ { * } T } \geq 0$

10.47 jdet Tj <sub>D</sub> det <sup>p</sup>T<sup></sup>T

Suppose V is an inner product space and $T \in { \mathcal { L } } ( V )$ . Then

$$
| \det T | = \det \sqrt {T ^ {*} T}.
$$

Proof

By the Polar Decomposition (7.45), Another proofofthis result is sugthere is an isometry $S ~ \in ~ { \mathcal { L } } ( V )$ such gested in Exercise 8. that

$$
T = S \sqrt {T ^ {*} T}.
$$

Thus

$$
\begin{array}{c} | \det T | = | \det S | \det \sqrt {T ^ {*} T} \\ = \det \sqrt {T ^ {*} T}, \end{array}
$$

where the first equality follows from 10.44 and the second equality follows from 10.45.

Now we turn to the question of volume in $\mathbf { R } ^ { n }$ . Fix a positive integer n for the rest of this subsection. We will consider only the real inner product space $\mathbf { R } ^ { n }$ , with its standard inner product.

We would like to assign to each subset $\Omega$ of $\mathbf { R } ^ { n }$ its n-dimensional volume (when $n = 2$ , this is usually called area instead of volume). We begin with boxes, where we have a good intuitive notion of volume.

## 10.48 Definition box

A box in $\mathbf { R } ^ { n }$ is a set of the form

$$
\{(y _ {1}, \dots , y _ {n}) \in \mathbf {R} ^ {n}: x _ {j} <   y _ {j} <   x _ {j} + r _ {j} \text {   for   } j = 1, \dots , n \},
$$

where $r _ { 1 } , \ldots , r _ { n }$ are positive numbers and $( x _ { 1 } , \ldots , x _ { n } ) \in \mathbf { R } ^ { n }$ . The numbers $r _ { 1 } , \ldots , r _ { n }$ are called the side lengths of the box.

You should verify that when $n = 2 .$ , a box is a rectangle with sides parallel to the coordinate axes, and that when $n = 3$ , a box is a familiar 3-dimensional box with sides parallel to the coordinate axes.

The next definition fits with our intuitive notion of volume, because we define the volume of a box to be the product of the side lengths of the box.

## 10.49 Definition volume ofa box

The volume of a box B in $\mathbf { R } ^ { n }$ with side lengths $r _ { 1 } , \ldots , r _ { n }$ is defined to be $r _ { 1 } \cdots r _ { n }$ and is denoted by volume B.

```txt
Readers familiar with outer measure will recognize that concept here.
```

To define the volume of an arbitrary set $\Omega \subset \mathbf { R } ^ { n }$ , the idea is to write $\Omega$ as a subset of a union of many small boxes, then add up the volumes of these small

boxes. As we approximate $\Omega$ more accurately by unions of small boxes, we get a better estimate of volume .

## 10.50 Definition volume

Suppose $\Omega \subset \mathbf { R } ^ { n }$ . Then the volume of $\Omega$ , denoted volume $\Omega$ , is defined to be the infimum of

$$
\text { volume } B _ {1} + \text { volume } B _ {2} + \dots ,
$$

where the infimum is taken over all sequences $B _ { 1 } , B _ { 2 } , \ldots$ : of boxes in $\mathbf { R } ^ { n }$ whose union contains .

We will work only with an intuitive notion of volume. Our purpose in this book is to understand linear algebra, whereas notions of volume belong to analysis (although volume is intimately connected with determinants, as we will soon see). Thus for the rest of this section we will rely on intuitive notions of volume rather than on a rigorous development, although we shall maintain our usual rigor in the linear algebra parts of what follows. Everything said here about volume will be correct if appropriately interpreted—the intuitive approach used here can be converted into appropriate correct definitions, correct statements, and correct proofs using the machinery of analysis.

## 10.51 Notation T. /

For T a function defined on a set , define $T ( \Omega )$ by

$$
T (\Omega) = \{T x: x \in \Omega \}.
$$

For $T \in \mathcal { L } ( \mathbf { R } ^ { n } )$ and $\Omega \subset \mathbf { R } ^ { n }$ , we seek a formula for volume $T ( \Omega )$ in terms of $T$ and volume $\Omega$ . We begin by looking at positive operators.

## 10.52 Positive operators change volume by factor of determinant

Suppose $T \in { \mathcal { L } } ( \mathbf { R } ^ { n } )$ is a positive operator and $\Omega \subset \mathbf { R } ^ { n }$ . Then

$$
\text { volume } T (\Omega) = (\det T) (\text { volume } \Omega).
$$

Proof To get a feeling for why this result is true, first consider the special case where $\lambda _ { 1 } , \ldots , \lambda _ { n }$ are positive numbers and $T \in { \mathcal { L } } ( \mathbf { R } ^ { n } )$ is defined by

$$
T (x _ {1}, \ldots , x _ {n}) = (\lambda_ {1} x _ {1}, \ldots , \lambda_ {n} x _ {n}).
$$

This operator stretches the $j ^ { \mathrm { t h } }$ standard basis vector by a factor of $\lambda _ { j }$ . If B is a box in $\mathbf { R } ^ { n }$ with side lengths $r _ { 1 } , \ldots , r _ { n }$ , then $T ( B )$ is a box in $\mathbf { R } ^ { n }$ with side lengths $\lambda _ { 1 } r , \ldots , \lambda _ { n } r$ . The box $T ( B )$ thus has volume $\lambda _ { 1 } \cdots \lambda _ { n } r _ { 1 } \cdots r _ { n }$ , whereas the box $\Omega$ has volume $r _ { 1 } \cdots r _ { n }$ . Note that det $T = \lambda _ { 1 } \cdots \lambda _ { n }$ . Thus

$$
\text { volume } T (B) = (\det T) (\text { volume } B)
$$

for every box B in $\mathbf { R } ^ { n }$ . Because the volume of $\Omega$ is approximated by sums of volumes of boxes, this implies that volume $T ( \Omega ) = ( \operatorname * { d e t } T )$ .volume /.

Now consider an arbitrary positive operator $T \in \mathcal { L } ( \mathbf { R } ^ { n } )$ . By the Real Spectral Theorem (7.29), there exist an orthonormal basis $e _ { 1 } , \ldots , e _ { n }$ of $\mathbf { R } ^ { n }$ and nonnegative numbers $\lambda _ { 1 } , \ldots , \lambda _ { n }$ such that $T e _ { j } = \lambda _ { j } e _ { j }$ for $j = 1 , \dotsc , n$ In the special case where $e _ { 1 } , \ldots , e _ { n }$ is the standard basis of $\mathbf { R } ^ { n }$ , this operator is the same one as defined in the paragraph above. For an arbitrary orthonormal basis $e _ { 1 } , \ldots , e _ { n }$ , this operator has the same behavior as the one in the paragraph above—it stretches the $j ^ { \mathrm { t h } }$ basis vector in an orthonormal basis by a factor of $\lambda _ { j }$ . Your intuition about volume should convince you that volume behaves the same with respect to each orthonormal basis. That intuition, and the special case of the paragraph above, should convince you that $T$ multiplies volume by a factor of $\lambda _ { 1 } \cdots \lambda _ { n }$ , which again equals det $T .$ ■

Our next tool is the following result, which states that isometries do not change volume.

## 10.53 An isometry does not change volume

Suppose $S \in { \mathcal { L } } ( \mathbf { R } ^ { n } )$ is an isometry and $\Omega \subset \mathbf { R } ^ { n }$ . Then

$$
\text { volume } S (\Omega) = \text { volume } \Omega .
$$

Proof For $x , y \in \mathbf { R } ^ { n }$ , we have

$$
\begin{array}{c} \| S x - S y \| = \| S (x - y) \| \\ = \| x - y \|. \end{array}
$$

In other words, S does not change the distance between points. That property alone may be enough to convince you that S does not change volume.

However, if you need stronger persuasion, consider the complete description of isometries on real inner product spaces provided by 9.36. According to 9.36, S can be decomposed into pieces, each of which is the identity on some subspace (which clearly does not change volume) or multiplication by 1 on some subspace (which again clearly does not change volume) or a rotation on a 2-dimensional subspace (which again does not change volume). Or use 9.36 in conjunction with Exercise 7 in Section 9.B to write S as a product of operators, each of which does not change volume. Either way, you should be convinced that S does not change volume. ■

Now we can prove that an operator $T \in { \mathcal { L } } ( \mathbf { R } ^ { n } )$ changes volume by a factor of jdet Tj. Note the huge importance of the Polar Decomposition in the proof.

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
10.54 T changes volume by factor of  $|\det T|$ 
Suppose  $T \in \mathcal{L}(\mathbf{R}^{n})$  and  $\Omega \subset R^{n}$ . Then
volume  $T(\Omega) = |\det T|$ (volume  $\Omega$ ).
</div>

Proof By the Polar Decomposition (7.45), there is an isometry $S \in { \mathcal { L } } ( V )$ such that

$$
T = S \sqrt {T ^ {*} T}.
$$

If $\Omega \subset \mathbf { R } ^ { n }$ , then $T ( \Omega ) = S \left( \sqrt { T ^ { * } T } ( \Omega ) \right)$ . Thus

$$
\begin{array}{r l} \text {volume} T (\Omega) & = \text {volume} S \big (\sqrt {T ^ {*} T} (\Omega) \big) \\ & = \text {volume} \sqrt {T ^ {*} T} (\Omega) \\ & = (\det \sqrt {T ^ {*} T}) (\text {volume} \Omega) \\ & = | \det T | (\text {volume} \Omega), \end{array}
$$

where the second equality holds because volume is not changed by the isometry S (by 10.53), the third equality holds by 10.52 (applied to the positive operator $\sqrt { T ^ { * } T } )$ , and the fourth equality holds by 10.47. ■

The result that we just proved leads to the appearance of determinants in the formula for change of variables in multivariable integration. To describe this, we will again be vague and intuitive.

Throughout this book, almost all the functions we have encountered have been linear. Thus please be aware that the functions f and $\sigma$ in the material below are not assumed to be linear.

The next definition aims at conveying the idea of the integral; it is not intended as a rigorous definition.

## 10.55 Definition integral, $\textstyle \int _ { \Omega } f$

If $\Omega \subset \mathbf { R } ^ { n }$ and $f$ is a real-valued function on $\Omega$ , then the integral of $f$ over $\Omega$ , denoted $\textstyle \int _ { \Omega } f \operatorname { o r } \int _ { \Omega } f ( x ) d x$ , is defined by breaking $\Omega$ into pieces Rsmall enough that $f$ Ris almost constant on each piece. On each piece, multiply the (almost constant) value of $f$ by the volume of the piece, then add up these numbers for all the pieces, getting an approximation to the integral that becomes more accurate as is divided into finer pieces.

Actually, $\Omega$ in the definition above needs to be a reasonable set (for example, open or measurable) and $f$ needs to be a reasonable function (for example, continuous or measurable), but we will not worry about those technicalities. Also, notice that the x in $\textstyle \int _ { \Omega } f ( x )$ dx is a dummy variable and Rcould be replaced with any other symbol.

Now we define the notions of differentiable and derivative. Notice that in this context, the derivative is an operator, not a number as in one-variable calculus. The uniqueness of $T$ in the definition below is left as Exercise 9.

## 10.56 Definition differentiable, derivative, $\sigma ^ { \prime } ( x )$

Suppose $\Omega$ is an open subset of $\mathbf { R } ^ { n }$ and $\sigma$ is a function from $\Omega$ to $\mathbf { R } ^ { n }$ For $x \in \Omega$ , the function $\sigma$ is called differentiable at x if there exists an operator $T \in { \mathcal { L } } ( \mathbf { R } ^ { n } )$ such that

$$
\lim _ {y \to 0} \frac {\| \sigma (x + y) - \sigma (x) - T y \|}{\| y \|} = 0.
$$

If $\sigma$ is differentiable at x, then the unique operator $T \in { \mathcal { L } } ( \mathbf { R } ^ { n } )$ satisfying the equation above is called the derivative of $\sigma$ at x and is denoted by $\sigma ^ { \prime } ( x )$

$I f n = 1$ , then the derivative in the sense ofthe definition above is the operator on R ofmultiplication by the derivative in the usual sense of one-variable calculus.

The idea of the derivative is that for x fixed and $\| y \|$ small,

$$
\sigma (x + y) \approx \sigma (x) + \bigl (\sigma^ {\prime} (x) \bigr) (y);
$$

because $\boldsymbol { \sigma } ^ { \prime } ( \boldsymbol { x } ) \ \in \ \mathcal { L } ( \mathbf { R } ^ { n } )$ , this makes sense.

Suppose $\Omega$ is an open subset of $\mathbf { R } ^ { n }$ and $\sigma$ is a function from $\Omega$ to $\mathbf { R } ^ { n }$ . We can write

$$
\sigma (x) = \bigl (\sigma_ {1} (x), \dots , \sigma_ {n} (x) \bigr),
$$

where each $\sigma _ { j }$ is a function from $\Omega$ to R. The partial derivative of $\sigma _ { j }$ with respect to the $k ^ { \mathrm { { t h } } }$ coordinate is denoted $D _ { k } \sigma _ { j }$ . Evaluating this partial derivative at a point $x \in \Omega$ gives $D _ { k } \sigma _ { j } ( x )$ . If $\sigma$ is differentiable at x, then the matrix of $\sigma ^ { \prime } ( x )$ with respect to the standard basis of $\mathbf { R } ^ { n }$ contains $D _ { k } \sigma _ { j } ( x )$ in row $j$ , column $k$ (this is left as an exercise). In other words,

$$
\mathcal {M} \big (\sigma^ {\prime} (x) \big) = \left( \begin{array}{c c c} D _ {1} \sigma_ {1} (x) & \ldots & D _ {n} \sigma_ {1} (x) \\ \vdots & & \vdots \\ D _ {1} \sigma_ {n} (x) & \ldots & D _ {n} \sigma_ {n} (x) \end{array} \right).\tag{10.57}
$$

Now we can state the change of variables integration formula. Some additional mild hypotheses are needed for $f$ and $\sigma ^ { \prime }$ (such as continuity or measurability), but we will not worry about them because the proof below is really a pseudoproof that is intended to convey the reason the result is true.

The result below is called a change of variables formula because you can think of $y = \sigma ( x )$ as a change of variables, as illustrated by the two examples that follow the proof.

## 10.58 Change of variables in an integral

Suppose $\Omega$ is an open subset of $\mathbf { R } ^ { n }$ and $\sigma \colon \Omega \to \mathbf { R } ^ { n }$ is differentiable at every point of . If $f$ is a real-valued function defined on $\sigma ( \Omega )$ , then

$$
\int_ {\sigma (\Omega)} f (y) d y = \int_ {\Omega} f (\sigma (x)) | \det \sigma^ {\prime} (x) | d x.
$$

Let $x \in \Omega$ and let  be a small subset of containing x such that $f$ is approximately equal to the constant $f ( \sigma ( x ) )$ on the set $\sigma ( \Gamma )$

Adding a fixed vector [such as $\sigma ( x ) ]$ to each vector in a set produces another set with the same volume. Thus our approximation for $\sigma$ near x using the derivative shows that

$$
\text { volume } \sigma (\Gamma) \approx \text { volume } \big [ \big (\sigma^ {\prime} (x) \big) (\Gamma) \big ].
$$

Using 10.54 applied to the operator $\sigma ^ { \prime } ( x )$ , this becomes

$$
\text { volume } \sigma (\Gamma) \approx | \det \sigma^ {\prime} (x) | (\text { volume } \Gamma).
$$

Let $y = \sigma ( x )$ . Multiply the left side of the equation above by $f ( y )$ and the right side by $f ( \sigma ( x ) )$ [because $y = \sigma ( x )$ , these two quantities are equal], getting

$$
f (y) \text {   volume   } \sigma (\Gamma) \approx f \big (\sigma (x) \big) | \det \sigma^ {\prime} (x) | (\text { volume   } \Gamma).
$$

Now break $\Omega$ into many small pieces and add the corresponding versions of the equation above, getting the desired result. ■

The key point when making a change of variables is that the factor of jdet $\sigma ^ { \prime } ( x ) |$ must be included when making a substitution $y = f ( x )$ , as in the right side of 10.58. We finish up by illustrating this point with two important examples.

## 10.59 Example polar coordinates

Define $\sigma \colon { \mathbf { R } } ^ { 2 }  { \mathbf { R } } ^ { 2 }$ by

$$
\sigma (r, \theta) = (r \cos \theta , r \sin \theta),
$$

where we have used $r , \theta$ as the coordinates instead of $x _ { 1 } , x _ { 2 }$ for reasons that will be obvious to everyone familiar with polar coordinates (and will be a mystery to everyone else). For this choice of $\sigma$ , the matrix of partial derivatives corresponding to 10.57 is

$$
\left( \begin{array}{c c} \cos \theta & - r \sin \theta \\ \sin \theta & r \cos \theta \end{array} \right),
$$

as you should verify. The determinant of the matrix above equals r, thus explaining why a factor of r is needed when computing an integral in polar coordinates.

For example, note the extra factor of r in the following familiar formula involving integrating a function $f$ over a disk in ${ \bf R } ^ { 2 }$ :

$$
\int_ {- 1} ^ {1} \int_ {- \sqrt {1 - x ^ {2}}} ^ {\sqrt {1 - x ^ {2}}} f (x, y) d y d x = \int_ {0} ^ {2 \pi} \int_ {0} ^ {1} f (r \cos \theta , r \sin \theta) r d r d \theta .
$$

## 10.60 Example spherical coordinates

Define 
 W $\mathbf { R } ^ { 3 }  \mathbf { R } ^ { 3 }$ by

$$
\sigma (\rho , \varphi , \theta) = (\rho \sin \varphi \cos \theta , \rho \sin \varphi \sin \theta , \rho \cos \varphi),
$$

where we have used $\rho , \theta , \varphi$ as the coordinates instead of $x _ { 1 } , x _ { 2 } , x _ { 3 }$ for reasons that will be obvious to everyone familiar with spherical coordinates (and will be a mystery to everyone else). For this choice of $\sigma$ , the matrix of partial derivatives corresponding to 10.57 is

$$
\left( \begin{array}{c c c} \sin \varphi \cos \theta & \rho \cos \varphi \cos \theta & - \rho \sin \varphi \sin \theta \\ \sin \varphi \sin \theta & \rho \cos \varphi \sin \theta & \rho \sin \varphi \cos \theta \\ \cos \varphi & - \rho \sin \varphi & 0 \end{array} \right),
$$

as you should verify. The determinant of the matrix above equals $\rho ^ { 2 }$ sin $\varphi$ , thus explaining why a factor of $\rho ^ { 2 }$ sin $\varphi$ is needed when computing an integral in spherical coordinates.

For example, note the extra factor of $\rho ^ { 2 }$ sin $\varphi$ in the following familiar formula involving integrating a function f over a ball in ${ \mathbf { R } } ^ { 3 }$ :

$$
\begin{array}{l} \int_ {- 1} ^ {1} \int_ {- \sqrt {1 - x ^ {2}}} ^ {\sqrt {1 - x ^ {2}}} \int_ {- \sqrt {1 - x ^ {2} - y ^ {2}}} ^ {\sqrt {1 - x ^ {2} - y ^ {2}}} f (x, y, z)   d z   d y   d x \\ = \int_ {0} ^ {2 \pi} \int_ {0} ^ {\pi} \int_ {0} ^ {1} f (\rho \sin \varphi \cos \theta , \rho \sin \varphi \sin \theta , \rho \cos \varphi) \rho^ {2} \sin \varphi   d \rho   d \varphi   d \theta . \end{array}
$$

## EXERCISES 10.B

1 Suppose V is a real vector space. Suppose $T \in { \mathcal { L } } ( V )$ has no eigenvalues. Prove that det $T > 0$

2 Suppose V is a real vector space with even dimension and $T \in { \mathcal { L } } ( V )$ Suppose det $T < 0$ . Prove that T has at least two distinct eigenvalues.

3 Suppose $T \in { \mathcal { L } } ( V )$ and $n = \dim V > 2$ . Let $\lambda _ { 1 } , \ldots , \lambda _ { n }$ denote the eigenvalues of T (or of T if V is a real vector space), repeated according to multiplicity.

(a) Find a formula for the coefficient of $z ^ { n - 2 }$ in the characteristic polynomial of $T$ in terms of $\lambda _ { 1 } , \ldots , \lambda _ { n }$

(b) Find a formula for the coefficient of z in the characteristic polynomial of $T$ in terms of $\lambda _ { 1 } , \ldots , \lambda _ { n }$

4 Suppose $T \in { \mathcal { L } } ( V )$ and $c \in \mathbf { F }$ . Prove that det $( c T ) = c ^ { \dim V }$ det T.

5 Prove or give a counterexample: if S; $T \in { \mathcal { L } } ( V )$ , then det $( S + T ) =$ det $S +$ det T.

6 Suppose A is a block upper-triangular matrix

$$
A = \left( \begin{array}{c c c} A _ {1} & & * \\ & \ddots & \\ 0 & & A _ {m} \end{array} \right),
$$

where each $A _ { j }$ along the diagonal is a square matrix. Prove that

$$
\det A = (\det A _ {1}) \dots (\det A _ {m}).
$$

Suppose $A$ is an n-by-n matrix with real entries. Let $S \in { \mathcal { L } } ( \mathbf { C } ^ { n } )$ denote the operator on $\mathbf { C } ^ { n }$ whose matrix equals A, and let $T \in \mathcal { L } ( \mathbf { R } ^ { n } )$ denote the operator on $\mathbf { R } ^ { n }$ whose matrix equals A. Prove that trace S trace $T$ and det $S = \operatorname* { d e t } T .$

Suppose V is an inner product space and $T \in { \mathcal { L } } ( V )$ . Prove that

$$
\det T ^ {*} = \overline {{\det T}}.
$$

Use this to prove that jdet $T | = \operatorname* { d e t } { \sqrt { T ^ { * } T } }$ , giving a different proof than was given in 10.47.

9 Suppose is an open subset of $\mathbf { R } ^ { n }$ and $\sigma$ is a function from $\Omega$ to $\mathbf { R } ^ { n }$ Suppose $x \in \Omega$ and $\sigma$ is differentiable at x. Prove that the operator $T \in { \mathcal { L } } ( \mathbf { R } ^ { n } )$ satisfying the equation in 10.56 is unique.

[This exercise shows that the notation $\sigma ^ { \prime } ( x )$ is justified.]

Suppose $T \in { \mathcal { L } } ( \mathbf { R } ^ { n } )$ and $x \in \mathbf { R } ^ { n }$ . Prove that T is differentiable at x and $T ^ { \prime } ( x ) = T .$

11 Find a suitable hypothesis on 
 and then prove 10.57.

12 Let $a , b , c$ be positive numbers. Find the volume of the ellipsoid

$$
\left\{(x, y, z) \in \mathbf {R} ^ {3}: \frac {x ^ {2}}{a ^ {2}} + \frac {y ^ {2}}{b ^ {2}} + \frac {z ^ {2}}{c ^ {2}} <   1 \right\}
$$

by finding a set $\Omega \subset \mathbf { R } ^ { 3 }$ whose volume you know and an operator $T \in \mathcal { L } ( { \mathbf { R } } ^ { 3 } )$ such that $T ( \Omega )$ equals the ellipsoid above.
