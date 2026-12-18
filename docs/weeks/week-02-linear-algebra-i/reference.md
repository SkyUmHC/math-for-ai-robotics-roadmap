# Week 2 reference sheet

Every definition and result of Week 2 in one place, with the numbers used in the lessons. Use it to revise before the Day 6 checkpoint and to look up a statement later in the course. It contains nothing that the lessons do not teach; the proofs are in the study notes of the day given.

## Notation

| Symbol | Meaning | First used |
|---|---|---|
| $\mathbb{R}^n$ | The set of column vectors with $n$ real entries | Day 1 |
| $u^\top$ | The transpose of $u$: the same entries written as a row | Day 1 |
| $u\cdot v$, $u^\top v$ | Dot product $\sum_iu_iv_i$ | Day 1 |
| $\lVert u\rVert$, $\lVert u\rVert_2$ | Euclidean ($\ell_2$) norm $\sqrt{u\cdot u}$ | Day 1 |
| $\lVert u\rVert_1$, $\lVert u\rVert_\infty$ | Sum of absolute values; largest absolute value | Day 1 |
| $\lVert u\rVert_0$ | Number of nonzero entries (a count, not a norm) | Day 1 |
| $\theta$, $\cos\theta$ | Angle between nonzero vectors, defined by the cosine formula | Day 1 |
| $u\perp v$ | $u$ and $v$ are orthogonal: $u\cdot v=0$ | Day 1 |
| $A=(a_{ij})$ | Matrix with entry $a_{ij}$ in row $i$, column $j$; size $m\times n$ means $m$ rows and $n$ columns | Day 2 |
| $a_j$, $r_i^\top$ | Column $j$ and row $i$ of $A$ | Day 2 |
| $e_j$ | Standard basis vector: $1$ in position $j$, $0$ elsewhere | Day 2 |
| $I$ | Identity matrix, with columns $e_1,\dots,e_n$ | Day 2 |
| $\det A$ | Determinant; for $2\times2$ matrices $ad-bc$ | Day 2 |
| $A^{-1}$ | Inverse matrix: $AA^{-1}=A^{-1}A=I$ | Day 2 |
| $E_{ij}$ | Elimination matrix: the identity with $-\ell_{ij}$ in position $(i,j)$ | Day 3 |
| $\ell_{ij}$ | Multiplier used to clear position $(i,j)$ | Day 3 |
| $L$, $U$, $P$ | Unit lower-triangular, upper-triangular and permutation matrices | Day 3 |
| $uv^\top$ | Outer product, the $m\times n$ matrix with entries $u_iv_j$ | Day 4 |
| $\operatorname{span}\{v_1,\dots,v_k\}$ | All linear combinations of $v_1,\dots,v_k$ | Day 5 |
| $C(A)$, $N(A)$ | Column space and null space of $A$ | Day 5 |
| $C(A^\top)$, $N(A^\top)$ | Row space and left null space of $A$ | Day 5 |
| $R$ | Reduced row echelon form of $A$ | Day 5 |
| $r$, $\operatorname{rank}A$ | Rank: $\dim C(A)$, the number of pivots | Day 5 |
| $\dim S$ | Dimension: the number of vectors in a basis of $S$ | Day 5 |
| $S^\perp$ | Orthogonal complement: all vectors orthogonal to every vector of $S$ | Day 5 |

## Definitions

- **Definition 2.1 (Dot product)**, Day 1: for $u,v\in\mathbb{R}^n$, $u\cdot v=u^\top v=\sum_{i=1}^nu_iv_i$.
- **Definition 2.3 (Euclidean norm, distance, unit vector)**, Day 1: $\lVert u\rVert_2=\sqrt{u\cdot u}$; the distance between $u$ and $v$ is $\lVert u-v\rVert_2$; a unit vector has norm $1$.
- **Definition 2.7 (Angle and orthogonality in $\mathbb{R}^n$)**, Day 1: for nonzero $u,v$, the angle is the unique $\theta\in[0,\pi]$ with $\cos\theta=\dfrac{u\cdot v}{\lVert u\rVert\lVert v\rVert}$; $u\perp v$ means $u\cdot v=0$.
- **Definition 2.8 (Norm)**, Day 1: a function $\lVert\cdot\rVert$ on $\mathbb{R}^n$ with (N1) $\lVert x\rVert\ge0$ and $\lVert x\rVert=0$ only for $x=0$; (N2) $\lVert cx\rVert=\lvert c\rvert\lVert x\rVert$; (N3) $\lVert x+y\rVert\le\lVert x\rVert+\lVert y\rVert$.
- **Definition 2.9 ($\ell_1$ norm, $\ell_\infty$ norm, $\ell_0$ count)**, Day 1: $\lVert x\rVert_1=\sum_i\lvert x_i\rvert$, $\lVert x\rVert_\infty=\max_i\lvert x_i\rvert$, $\lVert x\rVert_0=\#\{i:x_i\neq0\}$.
- **Definition 2.12 (Matrix-vector product)**, Day 2: for $A$ of size $m\times n$ and $x\in\mathbb{R}^n$, $(Ax)_i=\sum_{j=1}^na_{ij}x_j$; defined only when $x$ has as many entries as $A$ has columns.
- **Definition 2.14 (Linear map)**, Day 2: $T:\mathbb{R}^n\to\mathbb{R}^m$ with $T(x+y)=T(x)+T(y)$ and $T(cx)=cT(x)$ for all $x,y$ and all real $c$.
- **Definition 2.16 (Determinant of a $2\times2$ matrix)**, Day 2: $\det\begin{pmatrix}a&b\\c&d\end{pmatrix}=ad-bc$.
- **Definition 2.19 (Elementary row operations)**, Day 3: (R1) subtract $\ell$ times row $j$ from row $i\neq j$; (R2) exchange two rows; (R3) multiply a row by $c\neq0$. Systems with the same solution set are equivalent.
- **Definition 2.21 (Pivot, multiplier, upper-triangular matrix)**, Day 3: $U$ is upper triangular if $u_{ij}=0$ for $i>j$. In elimination without exchanges, the $j$th pivot is the current $(j,j)$ entry and the multiplier is $\ell_{ij}=(\text{current entry }(i,j))/(\text{pivot }j)$ for $i>j$.
- **Definition 2.25 (Echelon form, pivot columns, free columns)**, Day 3: zero rows at the bottom, and each row's first nonzero entry (its pivot) strictly to the right of the one above; columns with a pivot are pivot columns, the others are free columns with free variables.
- **Definition 2.28 (Matrix product)**, Day 4: for $A$ of size $m\times n$ and $B$ of size $n\times p$, $AB$ is $m\times p$ with $(AB)_{ij}=\sum_{k=1}^na_{ik}b_{kj}$; the inner sizes must agree.
- **Definition 2.35 (Subspace, span)**, Day 5: $S\subseteq\mathbb{R}^n$ with $0\in S$ and closed under addition and scalar multiplication; the span of $v_1,\dots,v_k$ is the set of all their linear combinations.
- **Definition 2.36 (The four fundamental subspaces)**, Day 5: for $A$ of size $m\times n$, $C(A)\subseteq\mathbb{R}^m$ (span of the columns), $N(A)=\{x:Ax=0\}\subseteq\mathbb{R}^n$, $C(A^\top)\subseteq\mathbb{R}^n$ (span of the rows), $N(A^\top)=\{y:A^\top y=0\}\subseteq\mathbb{R}^m$.
- **Definition 2.38 (Independence, basis, dimension, rank)**, Day 5: $v_1,\dots,v_k$ are independent if only the zero combination gives $0$; a basis of $S$ is an independent list spanning $S$; all bases of $S$ have the same size, $\dim S$; $\operatorname{rank}A=\dim C(A)$.
- **Definition 2.39 (Reduced row echelon form)**, Day 5: echelon form with every pivot equal to $1$ and zeros elsewhere in every pivot column; every matrix has exactly one.

## Results

- **Proposition 2.2 (Properties of the dot product)**, Day 1. For all $u,v,w\in\mathbb{R}^n$ and real $c$: $u\cdot v=v\cdot u$; $(cu+w)\cdot v=c\,u\cdot v+w\cdot v$; $u\cdot u\ge0$ with equality only for $u=0$. *Use:* expanding $\lVert u\pm v\rVert^2$.
- **Proposition 2.4 (Dot product and angle)**, Day 1. For nonzero $u,v$ in $\mathbb{R}^2$ or $\mathbb{R}^3$ with angle $\theta$, $u\cdot v=\lVert u\rVert\lVert v\rVert\cos\theta$. *Use:* the sign of $u\cdot v$ tells acute, right or obtuse.
- **Theorem 2.5 (Cauchy-Schwarz inequality)**, Day 1. For all $u,v\in\mathbb{R}^n$, $\lvert u\cdot v\rvert\le\lVert u\rVert\lVert v\rVert$, with equality exactly when one vector is a multiple of the other. *Use:* makes the cosine formula a valid definition in every dimension.
- **Corollary 2.6 (Triangle inequality)**, Day 1. For all $u,v\in\mathbb{R}^n$, $\lVert u+v\rVert\le\lVert u\rVert+\lVert v\rVert$. *Use:* shows $\ell_2$ is a norm; bounds a distance through an intermediate point.
- **Proposition 2.10 (Which of these are norms)**, Day 1. $\ell_1$ and $\ell_\infty$ are norms; for $n\ge1$ the $\ell_0$ count fails homogeneity. *Use:* test any proposed length with $\lVert2x\rVert=2\lVert x\rVert$.
- **Proposition 2.11 (Comparison of norms)**, Day 1. For every $x\in\mathbb{R}^n$, $\lVert x\rVert_\infty\le\lVert x\rVert_2\le\lVert x\rVert_1\le\sqrt{\lVert x\rVert_0}\,\lVert x\rVert_2\le\sqrt n\,\lVert x\rVert_2$. *Use:* check norm computations by their order; relate sparsity to $\ell_1$.
- **Proposition 2.13 (Row picture and column picture)**, Day 2. For $A$ of size $m\times n$: $(Ax)_i=r_i\cdot x$, and $Ax=x_1a_1+\dots+x_na_n$. *Use:* compute $Ax$ two ways; $Ax$ always lies in the span of the columns.
- **Theorem 2.15 (Matrices are the linear maps)**, Day 2. $x\mapsto Ax$ is linear, and every linear $T:\mathbb{R}^n\to\mathbb{R}^m$ is $x\mapsto Ax$ for exactly one $A$, the one with columns $T(e_j)$. *Use:* build the matrix of a rotation, scaling, shear or reflection.
- **Proposition 2.17 (Determinant and area)**, Day 2. The parallelogram spanned by the columns of a real $2\times2$ matrix has area $\lvert\det A\rvert$; the sign records orientation. *Use:* area scaling of a map; $\det A=0$ means the plane is flattened.
- **Proposition 2.18 (Inverse of a $2\times2$ matrix)**, Day 2. If $\det A\neq0$, $A^{-1}=\frac{1}{ad-bc}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}$ and $Ax=b$ has exactly one solution; if $\det A=0$ and $A\neq0$, some $x\neq0$ has $Ax=0$. *Use:* solve $2\times2$ systems; recognise maps that cannot be undone.
- **Lemma 2.20 (Row operations preserve solutions)**, Day 3. Each elementary row operation gives an equivalent system and can be undone. *Use:* justifies elimination and the reduced form.
- **Proposition 2.22 (Elimination matrices)**, Day 3. For $i\neq j$, $E_{ij}A$ subtracts $\ell$ times row $j$ from row $i$, and $E_{ij}^{-1}$ is $E_{ij}$ with $+\ell$. *Use:* writes elimination as matrix multiplication.
- **Theorem 2.23 ($LU$ factorisation)**, Day 3. If elimination on an $n\times n$ matrix runs without exchanges and with nonzero pivots, then $A=LU$, with the multipliers $\ell_{ij}$ below the unit diagonal of $L$ and the pivots on the diagonal of $U$. *Use:* factor once, then solve each new $b$ with two triangular solves.
- **Theorem 2.24 ($PA=LU$)**, Day 3, stated without proof. Every square $A$ has a permutation $P$ with $PA=LU$. *Use:* elimination with row exchanges in matrix form.
- **Theorem 2.26 (Pivots decide the number of solutions)**, Day 3. For square $A$: $n$ pivots give exactly one solution for every $b$; fewer pivots give no solution for some $b$ and infinitely many for the others. *Use:* decide solvability from the echelon form.
- **Proposition 2.27 (Determinant from the pivots)**, Day 3, stated without proof. With $s$ row exchanges, $\det A=(-1)^s u_{11}\cdots u_{nn}$. *Use:* a zero pivot means $\det A=0$.
- **Proposition 2.29 (Operation counts of products)**, Day 4. Dot product $2n-1$; $Ax$ costs $m(2n-1)\approx2mn$; $AB$ costs $mp(2n-1)\approx2mnp$. *Use:* compare algorithms without running them.
- **Proposition 2.30 (Four views of the matrix product)**, Day 4. $(AB)_{ij}$ is row $i$ of $A$ dotted with column $j$ of $B$; column $j$ of $AB$ is $Ab_j$; row $i$ of $AB$ is (row $i$ of $A$)$B$; $AB=\sum_k(\text{column }k\text{ of }A)(\text{row }k\text{ of }B)$. *Use:* choose the view that fits the question.
- **Theorem 2.31 (Associativity; failure of commutativity)**, Day 4. $(AB)C=A(BC)$ whenever the sizes fit; $AB\neq BA$ in general. *Use:* licence to regroup a product to lower its cost.
- **Proposition 2.32 (Cost of the two groupings of $ABx$)**, Day 4. $(AB)x$ costs about $2mnp+2mp$, and $A(Bx)$ about $2np+2mn$. *Use:* apply matrices to a vector one at a time.
- **Proposition 2.33 (Block multiplication)**, Day 4. With the columns of $A$ and the rows of $B$ cut at the same place, $AB=A_1B_1+A_2B_2$; a row split of $A$ splits $AB$ into $A_1B$ and $A_2B$. *Use:* split a large product across devices.
- **Proposition 2.34 (Cost of elimination)**, Day 4. Elimination on an $n\times n$ matrix costs exactly $\frac{(n-1)n(4n+1)}{6}\approx\frac23n^3$ operations; a triangular solve costs about $n^2$. *Use:* reuse an $LU$ factorisation for many right-hand sides.
- **Proposition 2.37 (Solvability and the structure of solutions)**, Day 5. $C(A)=\{Ax\}$ and $N(A)$ are subspaces; $Ax=b$ is solvable iff $b\in C(A)$; all solutions are $x_p+N(A)$. *Use:* write the complete solution.
- **Theorem 2.40 (Bases from the reduced form)**, Day 5. The pivot columns of $A$ are a basis of $C(A)$, so the rank is the number of pivots; the special solutions are a basis of $N(A)$. *Use:* compute rank and bases by elimination.
- **Theorem 2.41 (Dimensions of the four fundamental subspaces; rank-nullity)**, Day 5. For $A$ of size $m\times n$ and rank $r$: $\dim C(A)=\dim C(A^\top)=r$, $\dim N(A)=n-r$, $\dim N(A^\top)=m-r$. *Use:* check every rank computation by the counts.
- **Proposition 2.42 (Orthogonality of the fundamental subspaces)**, Day 5. $C(A^\top)\perp N(A)$ and $C(A)\perp N(A^\top)$; if $y\in N(A^\top)$ and $y\cdot b\neq0$, $Ax=b$ has no solution. *Use:* prove that a system has no solution.
- **Theorem 2.43 (Orthogonal complements)**, Day 5. $N(A)=C(A^\top)^\perp$ and $N(A^\top)=C(A)^\perp$; $Ax=b$ is solvable iff $y\cdot b=0$ for all $y\in N(A^\top)$. *Use:* test solvability with a few dot products.
- **Corollary 2.44 (Full rank)**, Day 5. $r=n$ gives at most one solution; $r=m$ gives at least one for every $b$; $r=m=n$ gives exactly one, and $A$ is invertible. *Use:* classify a system from its rank alone.
- **Proposition 2.45 (Rank of products)**, Day 5. $\operatorname{rank}(AB)\le\operatorname{rank}A$, and $uv^\top$ has rank $1$ for nonzero $u,v$. *Use:* a product of $m\times k$ and $k\times n$ factors has rank at most $k$.

## Formulas and identities

**Vectors and norms.**
$$u\cdot v=\sum_{i=1}^nu_iv_i,\qquad \lVert u\rVert_2=\sqrt{u\cdot u},\qquad \cos\theta=\frac{u\cdot v}{\lVert u\rVert\lVert v\rVert}.$$
$$\lVert u\pm v\rVert^2=\lVert u\rVert^2\pm2\,u\cdot v+\lVert v\rVert^2,\qquad \lVert u-v\rVert^2=2-2\cos\theta\ \text{ for unit vectors }u,v.$$
$$\lVert x\rVert_\infty\le\lVert x\rVert_2\le\lVert x\rVert_1\le\sqrt{\lVert x\rVert_0}\,\lVert x\rVert_2\le\sqrt n\,\lVert x\rVert_2.$$

**Matrices of the plane.**
$$R_\theta=\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix},\qquad \det\begin{pmatrix}a&b\\c&d\end{pmatrix}=ad-bc,\qquad \begin{pmatrix}a&b\\c&d\end{pmatrix}^{-1}=\frac{1}{ad-bc}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}.$$
A rotation has determinant $1$; $\mathrm{diag}(1,-1)$ has determinant $-1$; a shear $\begin{pmatrix}1&k\\0&1\end{pmatrix}$ has determinant $1$.

**Products.**
$$(AB)_{ij}=\sum_ka_{ik}b_{kj},\qquad AB=\sum_k a_k\beta_k^\top,\qquad (AB)C=A(BC),\qquad \begin{pmatrix}A_1&A_2\end{pmatrix}\begin{pmatrix}B_1\\B_2\end{pmatrix}=A_1B_1+A_2B_2.$$

**Elimination.**
$$\ell_{ij}=\frac{\text{entry }(i,j)}{\text{pivot }j},\qquad E_{ij}=I-\ell_{ij}e_ie_j^\top,\qquad A=LU,\qquad PA=LU,\qquad \det A=(-1)^su_{11}\cdots u_{nn}.$$
To solve $Ax=b$ with $A=LU$: solve $Ly=b$ from the top, then $Ux=y$ from the bottom.

**Operation counts** (one operation per addition, subtraction, multiplication or division).

| Computation | Exact count | Leading term |
|---|---|---|
| Dot product, length $n$ | $2n-1$ | $2n$ |
| $Ax$, $A$ of size $m\times n$ | $m(2n-1)$ | $2mn$ |
| $AB$, sizes $m\times n$ and $n\times p$ | $mp(2n-1)$ | $2mnp$ |
| $(uv^\top)x$ as $u(v^\top x)$ | $2n-1+m$ | $2n+m$ |
| Elimination on $n\times n$ | $\frac{(n-1)n(4n+1)}{6}$ | $\frac23n^3$ |
| Back-substitution $Ux=y$ | $n^2$ | $n^2$ |
| $(QK^\top)V$ against $Q(K^\top V)$, $Q,K,V$ of size $N\times d$ | | $4N^2d$ against $4Nd^2$ |

**Subspaces.** For $A$ of size $m\times n$ and rank $r$:
$$\dim C(A)=\dim C(A^\top)=r,\qquad \dim N(A)=n-r,\qquad \dim N(A^\top)=m-r,\qquad r\le\min(m,n).$$

## Common pitfalls

- **Wrong:** $\cos\theta=\dfrac{u\cdot v}{\lVert u\rVert+\lVert v\rVert}$. **Right:** the denominator is the product $\lVert u\rVert\lVert v\rVert$; any cosine outside $[-1,1]$ signals the slip.
- **Wrong:** "the $\ell_0$ norm is a norm". **Right:** $\lVert2x\rVert_0=\lVert x\rVert_0\neq2\lVert x\rVert_0$ for $x\neq0$, so homogeneity (N2) fails; it is a count (Proposition 2.10).
- **Wrong:** $\lvert u\cdot v\rvert=\lVert u\rVert\lVert v\rVert$ for all vectors. **Right:** Cauchy-Schwarz is an inequality, with equality only when one vector is a multiple of the other.
- **Wrong:** "$Ae_1$ is the first row of $A$". **Right:** $Ae_1$ is the first column; $Ax$ combines the columns of $A$ with weights $x_j$.
- **Wrong:** "a negative determinant is a negative area". **Right:** the area is $\lvert\det A\rvert$; the sign records whether orientation is reversed.
- **Wrong:** a row operation applied to the coefficients only. **Right:** it is applied to the whole augmented row, right-hand side included; check the answer in the original equations.
- **Wrong:** $E=E_{32}E_{31}E_{21}$ has the multipliers in its entries. **Right:** the multipliers appear unmixed in $L=E_{21}^{-1}E_{31}^{-1}E_{32}^{-1}$, not in $E$.
- **Wrong:** "$AB$ costs $2mn+2np$ operations". **Right:** it costs about $2mnp$: $mp$ entries, each a dot product of length $n$.
- **Wrong:** $AB=BA$. **Right:** matrix multiplication is associative but not commutative (Theorem 2.31).
- **Wrong:** "the rank is the number of nonzero rows of $A$". **Right:** it is the number of pivots after elimination, which equals the number of nonzero rows of the echelon form.
- **Wrong:** "the pivot columns of $R$ are a basis of $C(A)$". **Right:** the pivot columns of the original $A$ are; row operations change the column space and preserve only the relations among the columns.
- **Wrong:** "$N(A)$ and $N(A^\top)$ live in the same space". **Right:** $N(A)\subseteq\mathbb{R}^n$ has $\dim n-r$; $N(A^\top)\subseteq\mathbb{R}^m$ has $\dim m-r$.
- **Wrong:** "a zero row in the reduced system means no solution". **Right:** a row $0=0$ is no restriction; only $0=c$ with $c\neq0$ means no solution.
