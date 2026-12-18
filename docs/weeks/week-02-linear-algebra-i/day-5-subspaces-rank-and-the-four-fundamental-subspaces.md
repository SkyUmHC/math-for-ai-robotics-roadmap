# Day 5: Subspaces, Rank, and the Four Fundamental Subspaces

**Today's question.** Which vectors can a matrix produce, which vectors does it destroy, and how do rank and the four fundamental subspaces describe the answer?

**By the end of today you can:**

- decide whether a set of vectors is a subspace, using the two closure rules;
- row-reduce a matrix to reduced echelon form, read off its rank and its pivot and free columns, and find a basis of the null space from the free columns;
- state the dimensions of the four fundamental subspaces of an $m\times n$ matrix of rank $r$ and check them on an example;
- find a vector in the left null space and say what it tells you about which right-hand sides $b$ are reachable;
- explain why the row space is perpendicular to the null space, and the column space to the left null space.

**You need.** Elimination, pivots and the three outcomes (Week 2, Day 3). The column picture of $Ax$ (Day 2). Matrix products and outer products (Day 4). The dot product and perpendicularity (Day 1).

## Study notes

### 1. Subspaces

> **Definition 2.35 (Subspace, span).** A subspace of $\mathbb{R}^n$ is a set $S\subseteq\mathbb{R}^n$ such that
>
> (S1) $0\in S$;
>
> (S2) if $u,v\in S$ then $u+v\in S$ (closed under addition);
>
> (S3) if $u\in S$ and $c\in\mathbb{R}$ then $cu\in S$ (closed under scalar multiplication).
>
> The span of $v_1,\dots,v_k\in\mathbb{R}^n$ is the set $\operatorname{span}\{v_1,\dots,v_k\}$ of all linear combinations $c_1v_1+\dots+c_kv_k$ with $c_i\in\mathbb{R}$.

Together (S2) and (S3) say that every linear combination of vectors of $S$ stays in $S$.

Subspaces of $\mathbb{R}^3$ are exactly: the point $\{0\}$, the lines through the origin, the planes through the origin, and $\mathbb{R}^3$ itself. Examples that are *not* subspaces show why each rule is needed. The plane $x+y+z=1$ misses $0$. The first quadrant of $\mathbb{R}^2$ is closed under addition but not under multiplication by $-1$. The union of the two axes of $\mathbb{R}^2$ contains $e_1$ and $e_2$ but not $e_1+e_2$. The plane $x+y+z=0$, by contrast, is a subspace: if both $u$ and $v$ have entries summing to zero, so do $u+v$ and $cu$.

A span is always a subspace, because a combination of combinations is a combination (and $0$ is the combination with all $c_i=0$).

### 2. The column space and the null space

Every matrix $A$ carries two subspaces, and its transpose $A^\top$ (the $n\times m$ matrix with $(A^\top)_{ij}=a_{ji}$) carries two more.

> **Definition 2.36 (The four fundamental subspaces).** Let $A$ be an $m\times n$ real matrix.
>
> - The column space $C(A)=\operatorname{span}\{a_1,\dots,a_n\}\subseteq\mathbb{R}^m$ is the span of the columns.
> - The null space (or kernel) $N(A)=\{x\in\mathbb{R}^n:Ax=0\}$.
> - The row space $C(A^\top)\subseteq\mathbb{R}^n$ is the span of the rows (as column vectors).
> - The left null space $N(A^\top)=\{y\in\mathbb{R}^m:A^\top y=0\}=\{y:y^\top A=0\}$.

Today starts with the first two; the other two are the same constructions applied to $A^\top$ and return in Section 5.

> **Proposition 2.37 (Solvability and the structure of solutions).** Let $A$ be $m\times n$ and $b\in\mathbb{R}^m$.
>
> (a) $C(A)$ is the set of all outputs $\{Ax:x\in\mathbb{R}^n\}$, and $C(A)$ and $N(A)$ are subspaces.
>
> (b) $Ax=b$ has a solution if and only if $b\in C(A)$.
>
> (c) If $x_p$ is one solution of $Ax=b$, then the set of all solutions is $\{x_p+x_n:x_n\in N(A)\}$.

*Proof.* (a) By Proposition 2.13(b), $Ax=\sum_jx_ja_j$, and as $x$ ranges over $\mathbb{R}^n$ these are exactly the combinations of the columns. $C(A)$ is a span, hence a subspace. For $N(A)$: $A0=0$, and if $Ax=0$ and $Ay=0$ then $A(x+y)=0$ and $A(cx)=0$ by linearity. (b) restates (a). (c) $A(x_p+x_n)=b+0=b$; and if $Ax=b$ then $A(x-x_p)=0$, so $x-x_p\in N(A)$. $\square$

The null space is the set of inputs the matrix destroys, and (c) is the *superposition principle* for linear equations: particular solution plus homogeneous solutions. So a system with a nonzero null space has infinitely many solutions whenever it has one, and the null space gives their shape.

### 3. Independence, basis, dimension, rank

> **Definition 2.38 (Independence, basis, dimension, rank).** Vectors $v_1,\dots,v_k\in\mathbb{R}^n$ are linearly independent if $c_1v_1+\dots+c_kv_k=0$ holds only for $c_1=\dots=c_k=0$. A basis of a subspace $S$ is a list of independent vectors in $S$ whose span is $S$. Every basis of $S$ has the same number of vectors (stated without proof; see W02R5); that number is the dimension $\dim S$, with $\dim\{0\}=0$. The rank of a matrix $A$ is $r=\operatorname{rank}A=\dim C(A)$.

A basis is enough to reach everything, with nothing wasted. For example $e_1,e_2$ and $(1,1)^\top,(1,-1)^\top$ are both bases of $\mathbb{R}^2$, and $\dim\mathbb{R}^n=n$ because $e_1,\dots,e_n$ is a basis. How to find the rank is the content of the next section.

### 4. Reduced echelon form, rank and the null space

Continue the elimination of Day 3 until each pivot is $1$ and has zeros above as well as below it.

> **Definition 2.39 (Reduced row echelon form).** A matrix $R$ is in reduced row echelon form if it is in echelon form (Definition 2.25), every pivot equals $1$, and every other entry in a pivot column is $0$. Every matrix $A$ can be brought to such a form $R$ by elementary row operations (scale each pivot row by $1/\text{pivot}$, then clear above each pivot), and $R$ is uniquely determined by $A$ (uniqueness stated without proof).

The pivot columns of $R$ are columns of the identity; the other columns are the free columns.

**Worked example 1.** Let
$$A=\begin{pmatrix}1&3&0&2\\2&6&1&7\\1&3&1&5\end{pmatrix}.$$
Subtract $2R_1$ from $R_2$ and $R_1$ from $R_3$, giving rows $(0,0,1,3)$ and $(0,0,1,3)$, then subtract the new row 2 from row 3:
$$R=\begin{pmatrix}1&3&0&2\\0&0&1&3\\0&0&0&0\end{pmatrix}.$$
Pivots sit in columns $1$ and $3$, so the rank is $r=2$; columns $2$ and $4$ are free.

The example shows the general pattern, which the next theorem states.

> **Theorem 2.40 (Bases from the reduced form).** Let $A$ be $m\times n$ with reduced row echelon form $R$, and let $R$ have $p$ pivots. Then:
>
> (a) the columns of $A$ in the pivot positions form a basis of $C(A)$, so $\operatorname{rank}A=p$, the number of pivots;
>
> (b) the special solutions, one for each free column, obtained by setting that free variable to $1$, the other free variables to $0$ and solving $Rx=0$ for the pivot variables, form a basis of $N(A)$, so $\dim N(A)=n-p$.

*Proof.* (a) Row operations do not change the solutions of $Ax=0$ (Lemma 2.20), and a solution $x$ is exactly a list of weights with $\sum_jx_ja_j=0$. So a combination of columns of $A$ is zero exactly when the same combination of columns of $R$ is zero. In $R$ the pivot columns are distinct columns of the identity, so they are independent, and each free column is a combination of them (its entries sit only in pivot rows, since the rows below the last pivot are zero). The same relations hold in $A$. Hence the pivot columns of $A$ are independent, and every free column of $A$ lies in their span, so their span is all of $C(A)$. (b) $Rx=0$ expresses each pivot variable in terms of the free variables, so every solution is determined by its free variables: if the free variables are $t_1,\dots,t_{n-p}$, the solution is $t_1s_1+\dots+t_{n-p}s_{n-p}$, where $s_k$ are the special solutions. So they span $N(A)$. They are independent because $s_k$ has $1$ in the position of the $k$th free variable, where all the others have $0$. $\square$

For Example 1, the relations are column $2=3\times$ column $1$ and column $4=2\times$ column $1+3\times$ column $3$, in $R$ and in $A$. So columns $1$ and $3$ of $A$, namely $(1,2,1)^\top$ and $(0,1,1)^\top$, form a basis of $C(A)$: the dimension is $2$. Check the relation on $A$: $2(1,2,1)+3(0,1,1)=(2,7,5)$, the fourth column.

*The null space.* The free variables $x_2=s$ and $x_4=t$ can be chosen at will; the pivot variables follow from $R$: $x_1=-3s-2t$ and $x_3=-3t$. Set $(s,t)=(1,0)$ and $(0,1)$ to get the two **special solutions**
$$n_1=(-3,1,0,0)^\top,\qquad n_2=(-2,0,-3,1)^\top,$$
a basis of $N(A)$ with $\dim N(A)=n-r=4-2=2$. Check by multiplying: $An_2=-2(1,2,1)-3(0,1,1)+(2,7,5)=(0,0,0)$. This check, $A\,n=0$, is the one to run on every null-space vector.

**The complete solution.** Row reduction also carries $b$ along. For $b=(2,5,3)^\top$ the reduced right-hand side is $(2,1,0)$: the last row reads $0=0$, so a solution exists, and $x_1+3x_2+2x_4=2$, $x_3+3x_4=1$. With free variables $0$ a particular solution is $x_p=(2,0,1,0)^\top$ (check: $Ax_p=(2,5,3)^\top$). So every solution is
$$x=\begin{pmatrix}2\\0\\1\\0\end{pmatrix}+s\begin{pmatrix}-3\\1\\0\\0\end{pmatrix}+t\begin{pmatrix}-2\\0\\-3\\1\end{pmatrix}.$$

### 5. The four fundamental subspaces

> **Theorem 2.41 (Dimensions of the four fundamental subspaces; rank-nullity).** Let $A$ be an $m\times n$ real matrix of rank $r$. Then
>
> $$\dim C(A)=r,\qquad \dim C(A^\top)=r,\qquad \dim N(A)=n-r,\qquad \dim N(A^\top)=m-r.$$
>
> In particular $\operatorname{rank}A=\operatorname{rank}A^\top$ (row rank equals column rank), and $\operatorname{rank}A+\dim N(A)=n$ (the rank-nullity theorem).

*Proof.* $\dim C(A)=r$ is the definition of rank, and by Theorem 2.40 $r$ is the number of pivots. *Row space.* A row operation replaces rows by combinations of rows and can be reversed (Lemma 2.20), so $A$ and $R$ have the same row space. The nonzero rows of $R$ are independent, since each has a $1$ in a pivot column where all the others have $0$, and there are $r$ of them. So $\dim C(A^\top)=r$. *Null space.* One special solution per free column, and there are $n-r$ free columns (Theorem 2.40(b)). *Left null space.* It is the null space of $A^\top$, which is $n\times m$; its rank is $\dim C(A^\top)=r$, so by the null-space count applied to $A^\top$, $\dim N(A^\top)=m-r$. $\square$

In summary, with bases:

- **Column space $C(A)$.** Lives in $\mathbb{R}^m$. Dimension $r$. A basis is the pivot columns of $A$.
- **Null space $N(A)$.** Lives in $\mathbb{R}^n$. Dimension $n-r$. A basis is the special solutions.
- **Row space $C(A^\top)$.** Lives in $\mathbb{R}^n$. Dimension $r$. A basis is the nonzero rows of $R$.
- **Left null space $N(A^\top)$.** Lives in $\mathbb{R}^m$. Dimension $m-r$. It consists of the vectors $y$ with $y^\top A=0$.

In Example 1 the row space has basis $(1,3,0,2)$ and $(0,0,1,3)$.

In Example 1 the left null space has dimension $3-2=1$. The relation among rows is row $3=$ row $2-$ row $1$: $(2,6,1,7)-(1,3,0,2)=(1,3,1,5)$. So $y=(1,-1,1)^\top$ satisfies $y^\top A=0$. The left null space tells you which right-hand sides are reachable: if $Ax=b$ then $y^\top b=y^\top Ax=0$, so $b_1-b_2+b_3=0$. For $b=(2,5,3)^\top$: $2-5+3=0$. For $b=(1,1,1)^\top$ the sum is $1$, so there is no solution.

**Perpendicularity.** Two pairs of the subspaces are perpendicular, and the proofs are short.

> **Proposition 2.42 (Orthogonality of the fundamental subspaces).** Let $A$ be $m\times n$. Every vector of the row space $C(A^\top)$ is orthogonal to every vector of $N(A)$, and every vector of $C(A)$ is orthogonal to every vector of $N(A^\top)$. Consequently, if $y\in N(A^\top)$ and $y\cdot b\neq0$, then $Ax=b$ has no solution.

*Proof.* *Row space $\perp$ null space.* If $Ax=0$, each row of $A$ has dot product $0$ with $x$ (Proposition 2.13(a)), so every combination of rows does too. *Column space $\perp$ left null space.* If $A^\top y=0$ then for any $x$, $(Ax)\cdot y=x^\top A^\top y=x^\top0=0$. For the last claim, if $Ax=b$ had a solution then $b\in C(A)$ and $y\cdot b=0$. $\square$

Because the dimensions add up ($r+(n-r)=n$ and $r+(m-r)=m$) and each pair meets only in $0$ (a vector orthogonal to itself is $0$), each pair splits its ambient space into two perpendicular pieces. The precise statement uses the name *orthogonal complement*: the orthogonal complement $S^\perp$ of a subspace $S\subseteq\mathbb{R}^k$ is the set of all vectors orthogonal to every vector of $S$.

> **Theorem 2.43 (Orthogonal complements).** For every $m\times n$ real matrix $A$,
>
> $$N(A)=C(A^\top)^\perp\ \text{in }\mathbb{R}^n,\qquad N(A^\top)=C(A)^\perp\ \text{in }\mathbb{R}^m.$$
>
> In particular $Ax=b$ has a solution if and only if $y\cdot b=0$ for every $y\in N(A^\top)$.

*Proof.* $x\in N(A)$ means that every row of $A$ has dot product $0$ with $x$, which by linearity of the dot product is the same as $x$ being orthogonal to every combination of rows, that is to all of $C(A^\top)$. The same argument applied to $A^\top$, whose rows are the columns of $A$, gives $N(A^\top)=C(A)^\perp$. For the last claim, "only if" is Proposition 2.42. For "if", take a basis $y_1,\dots,y_{m-r}$ of $N(A^\top)$ and let $B$ be the $(m-r)\times m$ matrix with rows $y_k^\top$. Its rows are independent, so $\operatorname{rank}B=m-r$ (Theorem 2.41), and by rank-nullity $\dim N(B)=m-(m-r)=r$. Now $C(A)\subseteq N(B)$ by Proposition 2.42, and both have dimension $r$. A subspace contained in another of the same finite dimension equals it (an independent list of $r$ vectors in an $r$-dimensional subspace is a basis of it; stated without proof, see W02R5). So $C(A)=N(B)$, which is the set of $b$ with $y_k\cdot b=0$ for all $k$. $\square$

Figure 2.8 shows the whole picture for Example 1.

![Two columns of boxes. On the left, R4 contains the row space of dimension 2 and the null space of dimension 2 at a right angle. On the right, R3 contains the column space of dimension 2 and the left null space of dimension 1 at a right angle. An arrow maps the row space onto the column space and the null space to the origin](../../assets/figures/w02/d5-four-subspaces.svg)

*Figure 2.8. The four fundamental subspaces of the $3\times4$ matrix of Example 1, with $r=2$. The matrix sends the row space onto the column space and sends the null space to zero.*

### 6. A second example, in three dimensions

**Worked example 2.** Let $A=\begin{pmatrix}1&0\\0&1\\1&2\end{pmatrix}$. Elimination gives two pivots, so $r=2=n$: the columns are independent and $N(A)=\{0\}$. The column space is the plane spanned by $(1,0,1)^\top$ and $(0,1,2)^\top$, which is $\{z=x+2y\}$ in $\mathbb{R}^3$; its dimension is $2$ and the left null space has dimension $3-2=1$. The vector $y=(1,2,-1)^\top$ is perpendicular to both columns ($1+0-1=0$ and $0+2-2=0$), so it lies in $N(A^\top)$; as that space has dimension $1$, the nonzero vector $y$ spans it, and it is the normal to the plane. Figure 2.9 shows it.

![A tilted plane through the origin spanned by two column vectors, a vector perpendicular to the plane drawn as the left null space, and a point off the plane marking a right-hand side that cannot be reached](../../assets/figures/w02/d5-column-plane.svg)

*Figure 2.9. The column space of $A=\begin{pmatrix}1&0\\0&1\\1&2\end{pmatrix}$ is a plane in $\mathbb{R}^3$; the left null space is the line along its normal $y=(1,2,-1)^\top$. The vector $b=(1,1,1)^\top$ is off the plane.*

Now test two right-hand sides. For $b=(1,1,1)^\top$: $y\cdot b=1+2-1=2\neq0$, so $b\notin C(A)$ and $Ax=b$ has no solution. For $b=(1,1,3)^\top$: $y\cdot b=1+2-3=0$, so $b\in C(A)$ by Theorem 2.43, and since $N(A)=\{0\}$ the solution is unique: $x=(1,1)^\top$ (check: $(1,1,1+2)=(1,1,3)$).

### 7. The shape of the answers

The rank decides everything.

> **Corollary 2.44 (Full rank).** Let $A$ be $m\times n$ of rank $r$ (so $r\le\min(m,n)$).
>
> (a) If $r=n$ (full column rank), then $N(A)=\{0\}$, and $Ax=b$ has at most one solution for each $b$.
>
> (b) If $r=m$ (full row rank), then $C(A)=\mathbb{R}^m$, and $Ax=b$ has at least one solution for every $b$.
>
> (c) If $r=m=n$, then $Ax=b$ has exactly one solution for every $b$, and $A$ is invertible.

*Proof.* $r\le n$ because $C(A)$ is spanned by $n$ columns, and $r\le m$ because $r=\dim C(A^\top)$ and the row space is spanned by $m$ rows. (a) $\dim N(A)=n-r=0$ by Theorem 2.41, and then Proposition 2.37(c) leaves at most one solution. (b) $\dim N(A^\top)=m-r=0$, so $N(A^\top)=\{0\}$ and the condition of Theorem 2.43 holds for every $b$. (c) Combine (a) and (b); for a square matrix $r=n$ means $n$ pivots, which is invertibility in the sense of Day 3. $\square$

> **Proposition 2.45 (Rank of products).** Let $A$ be $m\times n$ and $B$ be $n\times p$. Then $\operatorname{rank}(AB)\le\operatorname{rank}A$. For nonzero $u\in\mathbb{R}^m$ and $v\in\mathbb{R}^n$, the outer product $uv^\top$ has rank $1$.

*Proof.* By Proposition 2.30(b) each column of $AB$ is $Ab_j$, which lies in $C(A)$; so $C(AB)\subseteq C(A)$, and a subspace of $C(A)$ has dimension at most $\dim C(A)$ (stated without proof, see W02R5). Column $j$ of $uv^\top$ is $v_ju$, so $C(uv^\top)\subseteq\operatorname{span}\{u\}$, and since some $v_j\neq0$ the column $v_ju$ is a nonzero vector of it; so the column space is exactly the line through $u$. $\square$

A weight matrix written as a product of an $m\times r$ and an $r\times n$ matrix therefore has rank at most $r$; Week 3 uses this for low-rank approximation.

### 8. Check it by computer

```python
import sympy as sp

A = sp.Matrix([[1, 3, 0, 2], [2, 6, 1, 7], [1, 3, 1, 5]])
R, pivots = A.rref()
print(R, pivots, A.rank())            # pivots (0, 2), rank 2
for n in A.nullspace():               # the special solutions
    print(n.T, (A * n).T)             # second printout is zero
print(A.T.nullspace()[0].T)           # a left null vector, (1, -1, 1)
print(A.columnspace(), A.rowspace())  # bases of C(A) and of the row space
```

## Today's work

<!-- plan:start -->
**Watch:** W02V10 and W02V11. **Read:** W02R5. Practice: 18.06SC sessions 1.10 and 1.6 problems and solutions.

**Task.** Let $A=\begin{pmatrix}1&2&0&1\\2&4&1&3\\3&6&1&4\end{pmatrix}$. (a) Row-reduce $A$ and find the rank. (b) Find a basis for the null space. (c) State the dimension of each of the four fundamental subspaces. (d) Row 3 equals row 1 plus row 2: which subspace does this relation show up in?

**Check.** (a) The reduced form is $\begin{pmatrix}1&2&0&1\\0&0&1&1\\0&0&0&0\end{pmatrix}$, so the rank is $2$. (b) A basis is $(-2,1,0,0)^\top$ and $(-1,0,-1,1)^\top$. (c) Column space $2$, row space $2$, null space $4-2=2$, left null space $3-2=1$. (d) The left null space: $(-1,-1,1)A=0$.

**Keep:** The four dimensions in terms of $m$, $n$, $r$ and the check $A\cdot(\text{null-space vector})=0$.
<!-- plan:end -->

## Practice with solutions

Work each problem on paper before opening the solution.

**A1 (routine).** Which of these are subspaces of the plane or of $\mathbb{R}^3$? (i) $\{(x,y,z):x+y+z=0\}$. (ii) $\{(x,y):xy=0\}$. (iii) $\{(x,y):y=2x+1\}$. Give a reason each time.

<details markdown="1">
<summary>Solution</summary>

(i) Yes. It contains $0$, and sums and multiples of vectors with entries summing to $0$ again have entries summing to $0$. (ii) No. $(1,0)$ and $(0,1)$ are in it (each has $xy=0$) but their sum $(1,1)$ has $xy=1$. (iii) No. The line misses the origin: $0=2\cdot0+1$ is false.

</details>

**A2 (routine).** For $B=\begin{pmatrix}1&1&2\\2&3&5\\1&2&3\end{pmatrix}$ find the reduced echelon form, the rank, a basis of the null space and a vector in the left null space. Check the null-space vector by multiplying.

<details markdown="1">
<summary>Solution</summary>

$R_2-2R_1=(0,1,1)$, $R_3-R_1=(0,1,1)$, then $R_3-R_2=0$. Clearing above the second pivot ($R_1-R_2$) gives $R=\begin{pmatrix}1&0&1\\0&1&1\\0&0&0\end{pmatrix}$. Pivots in columns $1$ and $2$, so $r=2$. The free variable $x_3=1$ gives $x_1=x_2=-1$: the basis is $(-1,-1,1)^\top$. Check: $B(-1,-1,1)^\top=(-1-1+2,\,-2-3+5,\,-1-2+3)^\top=0$. For the left null space, row $3-$ row $2+$ row $1=0$, so $y=(1,-1,1)^\top$ and $y^\top B=0$.

</details>

**B1 (standard).** Give the four dimensions $\dim C(A)$, $\dim N(A^\top)$, $\dim C(A^\top)$, $\dim N(A)$ for (i) a $4\times6$ matrix of rank $3$, (ii) a $5\times3$ matrix of rank $3$, (iii) a $3\times3$ matrix of rank $3$.

<details markdown="1">
<summary>Solution</summary>

(i) $r=3$, $m-r=1$, $r=3$, $n-r=3$. (ii) $3$, $5-3=2$, $3$, $3-3=0$: the columns are independent, so a solution is unique if it exists. (iii) $3,0,3,0$: invertible. In each case the column-side dimensions add to $m$ and the row-side dimensions add to $n$: (i) $3+1=4$ and $3+3=6$; (ii) $3+2=5$ and $3+0=3$; (iii) $3+0=3$ twice.

</details>

**B2 (standard).** With the matrix $A$ of Worked example 1, decide whether $Ax=b$ is solvable for $b=(1,1,1)^\top$ and for $b=(1,3,2)^\top$ using the left null vector $y=(1,-1,1)^\top$. For the solvable one write all solutions.

<details markdown="1">
<summary>Solution</summary>

$y\cdot(1,1,1)=1\neq0$: not solvable. $y\cdot(1,3,2)=1-3+2=0$: solvable. Reduce $b$: $3-2\cdot1=1$, $2-1=1$, then $1-1=0$, so the equations are $x_1+3x_2+2x_4=1$ and $x_3+3x_4=1$. A particular solution is $x_p=(1,0,1,0)^\top$ (check: $Ax_p=(1,3,2)^\top$). All solutions: $x_p+s(-3,1,0,0)^\top+t(-2,0,-3,1)^\top$.

</details>

**C1 (stretch: a rank-one matrix).** Let $u=(1,2,3)^\top$, $v=(2,-1,0,1)^\top$ and $A=uv^\top$ ($3\times4$). Find the dimension and a basis of each of the four subspaces.

<details markdown="1">
<summary>Solution</summary>

Every column of $A$ is a multiple of $u$, so $C(A)=\operatorname{span}\{u\}$, dimension $1$ and $r=1$. Every row is a multiple of $v^\top$, so the row space is $\operatorname{span}\{v\}$, dimension $1$. $N(A)=\{x:v\cdot x=0\}$ since $Ax=u(v^\top x)$; it has dimension $4-1=3$, with basis $(1,2,0,0)^\top$, $(0,0,1,0)^\top$, $(0,1,0,1)^\top$ (each has $v\cdot x=0$). $N(A^\top)=\{y:u\cdot y=0\}$ has dimension $3-1=2$, with basis $(-2,1,0)^\top$, $(-3,0,1)^\top$ (check: $-2+2=0$ and $-3+3=0$).

</details>

**D1 (find the error).** A student writes: "$A=\begin{pmatrix}1&2\\2&4\end{pmatrix}$ has two nonzero rows, so rank $2$, so $N(A)=\{0\}$." The student then finds $A(2,-1)^\top=(0,0)^\top$. What is wrong?

<details markdown="1">
<summary>Solution</summary>

A rank-$2$ matrix with $n=2$ would have $\dim N(A)=n-r=0$, but $(2,-1)^\top$ is a nonzero vector with $A(2,-1)^\top=0$, so the two statements contradict each other. The error is counting nonzero rows of $A$ instead of pivots. Row $2$ is twice row $1$, elimination makes it zero, and the rank is $1$. Then $\dim N(A)=1$, spanned by $(2,-1)^\top$, and the column space is the line through $(1,2)^\top$.

</details>

**E1 (transfer: which outputs can a layer reach?).** A layer has the weight matrix $W=\begin{pmatrix}1&0&1\\0&1&1\\1&1&2\end{pmatrix}$. Find its rank, a null-space vector and a left null vector. Is the output $(1,2,3)^\top$ reachable? Is $(1,1,1)^\top$?

<details markdown="1">
<summary>Solution</summary>

Column $3=$ column $1+$ column $2$, so $r=2$. The null space is spanned by $(1,1,-1)^\top$: $W(1,1,-1)^\top=(1-1,\,1-1,\,2-2)^\top=0$. The input direction $(1,1,-1)^\top$ is erased. For the left null space, $y=(1,1,-1)^\top$ gives $y^\top W=(1+0-1,\,0+1-1,\,1+1-2)=0$. So reachable outputs satisfy $b_1+b_2-b_3=0$. For $(1,2,3)^\top$: $1+2-3=0$, reachable (for instance $x=(1,2,0)^\top$). For $(1,1,1)^\top$: $1+1-1=1\neq0$, not reachable.

</details>

## Common mistakes

- **Reading the rank from the number of nonzero rows of $A$.** Rank is the number of pivots after elimination. A sign of this slip: a "basis" of the null space contains a nonzero vector although you claimed full column rank.
- **Taking the pivot columns of $R$ as the basis of the column space.** The basis is the pivot columns of the original $A$, because row operations change the column space. Only the pattern of which columns carry pivots is read from $R$.
- **A null-space vector that is not checked.** Multiply by $A$. A sign: the result is not zero.
- **Mixing up the two zero-spaces.** $N(A)$ lives in $\mathbb{R}^n$ and satisfies $Ax=0$; $N(A^\top)$ lives in $\mathbb{R}^m$ and satisfies $y^\top A=0$. A sign: the vector has the wrong number of entries.
- **Treating "infinitely many solutions" as "no solution".** A zero row $0=0$ in the reduced system is not a contradiction; only $0=c$ with $c\neq0$ is.

## Why it matters

The null space is the set of changes to an input that a layer cannot see, and the column space is the set of outputs it can produce (Train, Inf). A weight matrix of rank $r$ stored as an $m\times r$ factor times an $r\times n$ factor stores $r(m+n)$ numbers instead of $mn$, which is the saving that low-rank methods exploit (Inf, HW). In a robot, a Jacobian that loses rank at some configuration has a left null vector: a direction in which no joint motion can move the hand (Rob, Ctrl). In a database, a redundant table column is a column that is a combination of others, a null-space vector (DB).

## Self-test

1. Is the set of vectors $(x,y)$ with $x\ge0$ a subspace of $\mathbb{R}^2$? Which rule fails?
2. A $5\times8$ matrix has rank $4$. State the dimension of each of the four subspaces.
3. If $A$ has two equal rows, what vector lies in the left null space?
4. What is $\dim N(A)$ for a $4\times7$ matrix of rank $4$, and does $Ax=b$ always have a solution?
5. Why is every vector of the null space perpendicular to every row of $A$?

<details markdown="1">
<summary>Answers</summary>

1. No. Multiplying $(1,0)$ by $-1$ gives $(-1,0)$, which has $x<0$: closure under scalar multiplication fails.
2. $\dim C(A)=4$, $\dim N(A^\top)=5-4=1$, $\dim C(A^\top)=4$, $\dim N(A)=8-4=4$.
3. A vector with $1$ and $-1$ in the positions of the two rows and zeros elsewhere, since row $i-$ row $j=0$.
4. $7-4=3$. Yes, because $r=m=4$, so the column space is all of $\mathbb{R}^4$.
5. $Ax=0$ says each row dotted with $x$ is $0$.

</details>

## Teacher's notes

<details markdown="1">
<summary>Teacher's notes</summary>

**Emphasise.** The four dimensions in terms of $m$, $n$, $r$ and the habit of checking a null-space vector by multiplying. Also that the left null space is not an exotic object: it is the list of relations among the rows, and it tells you which $b$ are reachable.

**Board plan (about 35 minutes).** Do Worked example 1 in full: reduce, mark pivots, read the special solutions, then find the left null vector from the row relation. Draw the diagram of Figure 2.8 around the finished example and write each dimension on it. Draw the tilted plane of Figure 2.9 and put $y$ at a right angle to it. Prove one perpendicularity (row space $\perp$ null space) aloud.

**Ask.** Ask what rank $r$ means for each of the four, before writing the table. Ask a student to say in one sentence why $\dim N(A)=n-r$. Ask what the matrix does to a vector of the null space, and what a vector of the left null space says about $b$.

**Spot the misconception.** The most common slip is the basis of the column space taken from $R$ instead of $A$. Ask a student to compute the pivot columns of $R$ for the example and show that they do not even lie in $C(A)$. The second is $\dim N(A^\top)$ confused with $\dim N(A)$: check that the vector has $m$ entries.

**If time is short.** Do Sections 1, 2, 4 and the table of Section 5; state the perpendicularity facts without proof; give Section 6 as reading. Day 6 asks for rank and the null-space dimension only.

</details>

## Go further

- Prove that if $u_1,\dots,u_k$ are nonzero and mutually perpendicular, they are independent. (Take the dot product of $c_1u_1+\dots+c_ku_k=0$ with $u_j$.)
- Show that $N(A^\top A)=N(A)$. (If $A^\top Ax=0$, then $x^\top A^\top Ax=\lVert Ax\rVert^2=0$.) Week 3 uses this for least squares.
- Use W02V10 to compare the diagram of the four subspaces with Figure 2.8, and use W02V11 to redo the computation of Example 1 in a different order.
