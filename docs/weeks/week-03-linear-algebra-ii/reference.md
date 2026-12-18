# Week 3 reference sheet

This sheet collects the notation, definitions, results and formulas of Week 3 in one place, with the numbering used in the day pages. It adds no new mathematics: every item is taught and, where possible, proved in the lesson named next to it.

## Notation

| Symbol | Meaning | First used |
|---|---|---|
| $a^\top b$, $a\cdot b$ | Dot product of column vectors $a,b\in\mathbb{R}^n$ | Day 1 |
| $aa^\top$ | Outer product: the $n\times n$ matrix with entries $a_ia_j$ | Day 1 |
| $\hat{x}$ | Projection coefficient (Day 1) or least-squares solution (Day 2) | Day 1 |
| $p$, $e$ | Projection (fitted vector) and error (residual), $e=b-p$ | Day 1 |
| $P$ | Projection matrix | Day 1 |
| $L^\perp$, $W^\perp$ | Orthogonal complement of a line or subspace | Day 1 |
| $C(A)$, $N(A)$, $N(A^\top)$ | Column space, null space, left null space | Day 2 |
| $\bar{t}$, $\bar{y}$ | Means of the data $t_i$ and $y_i$ | Day 2 |
| $q_1,\dots,q_n$, $Q$ | Orthonormal vectors and the matrix with these columns | Day 3 |
| $a_k'$ | Gram-Schmidt remainder of $a_k$ | Day 3 |
| $R$, $r_{ij}$ | Upper triangular factor in $A=QR$, $r_{ij}=q_i\cdot a_j$ | Day 3 |
| $\lambda$, $v$ | Eigenvalue and eigenvector, $Av=\lambda v$ | Day 4 |
| $\operatorname{tr}A$, $\det A$ | Trace and determinant | Day 4 |
| $S$, $\Lambda$ | Eigenvector matrix and diagonal eigenvalue matrix, $A=S\Lambda S^{-1}$ | Day 4 |
| $\bar{\lambda}$, $\lvert\lambda\rvert$ | Complex conjugate and modulus of an eigenvalue | Day 4 |
| $\sigma_i$, $u_i$, $v_i$ | Singular values, left and right singular vectors | Day 5 |
| $U$, $\Sigma$, $V$ | Factors of the SVD $A=U\Sigma V^\top$ | Day 5 |
| $A_k$ | Truncated SVD of rank $k$ | Day 5 |
| $\lVert A\rVert_2$, $\lVert A\rVert_F$ | Spectral norm and Frobenius norm | Day 5 |
| $\kappa(A)$ | Condition number $\sigma_1/\sigma_n$ | Day 5 |
| $\epsilon$, $u$ | Machine epsilon $2^{-52}$ and unit roundoff $2^{-53}$ | Day 5 |

## Definitions

- **Definition 3.1 (Orthogonal projection onto a line)**, Day 1: for $a\neq0$, the projection of $b$ onto $L=\{xa\}$ is the point $p\in L$ with $a\cdot(b-p)=0$; $L^\perp=\{y:a\cdot y=0\}$.
- **Definition 3.3 (Projection matrix onto a line)**, Day 1: $P=aa^\top/(a^\top a)$ for $a\neq0$. A square $M$ with $M^2=M$ is idempotent.
- **Definition 3.6 (Least-squares solution)**, Day 2: $\hat{x}$ with $\lVert b-A\hat{x}\rVert\le\lVert b-Ax\rVert$ for all $x$; fitted vector $p=A\hat{x}$, residual $e=b-A\hat{x}$.
- **Definition 3.7 (Orthogonal complement)**, Day 2: $W^\perp=\{y:y\cdot w=0\text{ for all }w\in W\}$ for a subspace $W$ of $\mathbb{R}^m$.
- **Definition 3.14 (Orthonormal set, orthogonal matrix)**, Day 3: $q_i\cdot q_j=0$ for $i\neq j$ and $q_i\cdot q_i=1$; a square matrix with orthonormal columns is orthogonal.
- **Definition 3.20 (Eigenvalue, eigenvector, eigenspace)**, Day 4: $Av=\lambda v$ with $v\neq0$, $\lambda\in\mathbb{C}$; the eigenspace is $N(A-\lambda I)$.
- **Definition 3.21 (Trace, determinant, characteristic polynomial)**, Day 4: for a $2\times2$ matrix, $\operatorname{tr}A=a+d$, $\det A=ad-bc$, and $\det(A-\lambda I)=\lambda^2-(\operatorname{tr}A)\lambda+\det A$.
- **Definition 3.24 (Diagonalisable matrix)**, Day 4: $A=S\Lambda S^{-1}$ with $S$ invertible and $\Lambda$ diagonal.
- **Definition 3.30 (Singular value decomposition)**, Day 5: $A=U\Sigma V^\top=\sum_{i=1}^r\sigma_iu_iv_i^\top$ with $U$, $V$ orthogonal and $\sigma_1\ge\dots\ge\sigma_r>0$.
- **Definition 3.32 (Spectral norm, Frobenius norm)**, Day 5: $\lVert A\rVert_2=\max_{\lVert x\rVert=1}\lVert Ax\rVert$ and $\lVert A\rVert_F=\big(\sum_{i,j}a_{ij}^2\big)^{1/2}$.
- **Definition 3.35 (Condition number)**, Day 5: for $A$ of rank $n$ with $n$ columns, $\kappa(A)=\sigma_1/\sigma_n$.

## Results

- **Theorem 3.2 (Projection onto a line)**, Day 1. For $a\neq0$: $p=\frac{a^\top b}{a^\top a}a$ is the unique projection and the unique closest point of the line. *Use:* compute any one-dimensional projection; it is the building block of Days 2 and 3.
- **Proposition 3.4 (Properties of the projection matrix)**, Day 1. For $a\neq0$: $P^\top=P$, $P^2=P$, $Pa=a$, $Py=0$ for $y\perp a$, $I-P$ is a projection, $\operatorname{rank}P=\operatorname{tr}P=1$. *Use:* check a computed $P$.
- **Corollary 3.5 (Pythagoras; Cauchy-Schwarz)**, Day 1. $\lVert b\rVert^2=\lVert p\rVert^2+\lVert e\rVert^2$, so $\lVert p\rVert\le\lVert b\rVert$ and $(a\cdot b)^2\le\lVert a\rVert^2\lVert b\rVert^2$. *Use:* the length check that catches a wrong denominator.
- **Lemma 3.8 ($C(A)^\perp=N(A^\top)$)**, Day 2. Any $A$. *Use:* turns "perpendicular to the column space" into the equation $A^\top y=0$.
- **Theorem 3.9 (Normal equations)**, Day 2. Any $A$, $b$: $\hat{x}$ is a least-squares solution if and only if $A^\top A\hat{x}=A^\top b$; all solutions share $p$. *Use:* set up and solve every small least-squares problem.
- **Lemma 3.10 ($N(A^\top A)=N(A)$)**, Day 2. Any $A$. *Use:* proves invertibility of $A^\top A$.
- **Theorem 3.11 (Existence and uniqueness)**, Day 2. A least-squares solution always exists; it is unique, $\hat{x}=(A^\top A)^{-1}A^\top b$, when the columns are independent. *Use:* decide whether to expect one answer or a family.
- **Corollary 3.12 (Fits with a constant term)**, Day 2. With a column of ones the residuals sum to zero, and a line fit passes through $(\bar{t},\bar{y})$. *Use:* a quick check on any line fit.
- **Proposition 3.13 (Projection matrix onto a column space)**, Day 2. Independent columns: $P=A(A^\top A)^{-1}A^\top$ is symmetric, idempotent, of rank and trace $n$. *Use:* projections onto planes and higher subspaces.
- **Proposition 3.15 (Orthonormal columns)**, Day 3. $Q^\top Q=I$; coordinates are $c_j=q_j\cdot b$; lengths and dot products are kept; projection is $QQ^\top$; a square $Q$ has $Q^{-1}=Q^\top$. *Use:* every computation with an orthonormal basis.
- **Theorem 3.16 (Gram-Schmidt)**, Day 3. Independent $a_1,\dots,a_n$: the recipe gives orthonormal $q$'s with the same nested spans. *Use:* build an orthonormal basis by hand.
- **Theorem 3.17 (QR factorisation)**, Day 3. Independent columns: $A=QR$, $R$ upper triangular with positive diagonal, $R=Q^\top A$. *Use:* read $R$ off as dot products.
- **Corollary 3.18 (Least squares by QR)**, Day 3. Independent columns: $R\hat{x}=Q^\top b$, $p=QQ^\top b$, $A^\top A=R^\top R$. *Use:* the numerically preferred route to least squares.
- **Proposition 3.19 (Gram-Schmidt detects dependence)**, Day 3. Any vectors: a zero remainder means dependence; the number of $q$'s is the rank. *Use:* rank by orthogonalisation.
- **Theorem 3.22 (Eigenvalues of a $2\times2$ matrix)**, Day 4. Real or complex entries: $\lambda^2-(\operatorname{tr}A)\lambda+\det A=0$, $\lambda_1+\lambda_2=\operatorname{tr}A$, $\lambda_1\lambda_2=\det A$. *Use:* find and check eigenvalues.
- **Proposition 3.23 (Powers act on eigenvectors)**, Day 4. $A^kx=\sum c_i\lambda_i^kv_i$ for $x=\sum c_iv_i$, $k\ge0$. *Use:* compute $A^kx$ without matrix powers.
- **Theorem 3.25 (Diagonalisation)**, Day 4. Diagonalisable if and only if there are $n$ independent eigenvectors; then $A^k=S\Lambda^kS^{-1}$. *Use:* matrix form of the power rule.
- **Proposition 3.26 (Distinct eigenvalues)**, Day 4. Eigenvectors for $\lambda_1\neq\lambda_2$ are independent. *Use:* a $2\times2$ matrix with distinct eigenvalues is diagonalisable.
- **Theorem 3.27 (Spectral theorem)**, Day 4. Real symmetric $A$: real eigenvectors for different eigenvalues are perpendicular; real eigenvalues and an orthonormal eigenbasis (proved for $n=2$, stated in general). *Use:* the foundation of the SVD.
- **Proposition 3.28 (Complex eigenvalues of real matrices)**, Day 4. Real $A$: eigenvalues come in conjugate pairs; the rotation $R_\theta$ has $e^{\pm i\theta}$. *Use:* predict spirals from a negative discriminant.
- **Theorem 3.29 (Long-run behaviour of powers)**, Day 4. Diagonalisable $A$: all $\lvert\lambda_i\rvert<1$ gives decay; a strictly dominant $\lambda_1$ gives convergence of direction at rate $\lvert\lambda_2/\lambda_1\rvert^k$. *Use:* stability of $x_{k+1}=Ax_k$ and the power method.
- **Theorem 3.31 (Existence of the SVD)**, Day 5. Every real matrix; $\sigma_i^2$ are the eigenvalues of $A^\top A$, $Av_i=\sigma_iu_i$, $r=\operatorname{rank}A$. *Use:* compute an SVD by hand.
- **Proposition 3.33 (Norms from singular values)**, Day 5. $\lVert A\rVert_2=\sigma_1$, $\lVert A\rVert_F^2=\sum\sigma_i^2$. *Use:* the Frobenius check on a hand SVD.
- **Theorem 3.34 (Eckart-Young)**, Day 5. $0\le k<r$: $\lVert A-A_k\rVert_2=\sigma_{k+1}$, $\lVert A-A_k\rVert_F=(\sum_{i>k}\sigma_i^2)^{1/2}$, and no rank-$k$ matrix does better (optimality stated without proof). *Use:* the error of low-rank compression.
- **Theorem 3.36 (Perturbation bound)**, Day 5. $A$ square invertible, $b\neq0$: relative error in $x$ is at most $\kappa(A)$ times that in $b$, with equality possible. *Use:* estimate lost digits.
- **Corollary 3.37 (Distance to the nearest singular matrix)**, Day 5. $A$ invertible: the distance in the 2-norm is $\sigma_n$. *Use:* read a large $\kappa$ as near singularity.
- **Proposition 3.38 (Normal equations square the condition number)**, Day 5. Independent columns: $\kappa(A^\top A)=\kappa(A)^2$. *Use:* the reason to prefer QR.

## Formulas and identities

**Projection.**
$$p=\frac{a^\top b}{a^\top a}\,a,\qquad P=\frac{aa^\top}{a^\top a},\qquad P=A(A^\top A)^{-1}A^\top,\qquad P=QQ^\top,\qquad P^2=P=P^\top.$$

**Least squares.**
$$A^\top A\hat{x}=A^\top b,\qquad A^\top e=0,\qquad \lVert b\rVert^2=\lVert p\rVert^2+\lVert e\rVert^2,\qquad R\hat{x}=Q^\top b.$$
For the line $y=C+Dt$, the first column of $A$ is all ones and the second holds the $t_i$; the slope is $\hat{D}=\dfrac{\sum(t_i-\bar{t})(y_i-\bar{y})}{\sum(t_i-\bar{t})^2}$ and $\hat{C}=\bar{y}-\hat{D}\bar{t}$.

**Gram-Schmidt and QR.**
$$a_k'=a_k-\sum_{j<k}(q_j\cdot a_k)\,q_j,\qquad q_k=\frac{a_k'}{\lVert a_k'\rVert},\qquad r_{jk}=q_j\cdot a_k,\qquad r_{kk}=\lVert a_k'\rVert.$$
Operation count for an $m\times n$ matrix, counting a square root as one operation:
$$(4m-1)\,\frac{n(n-1)}{2}+3mn\;\approx\;2mn^2.$$

**Eigenvalues.**
$$\lambda^2-(\operatorname{tr}A)\lambda+\det A=0,\qquad A=S\Lambda S^{-1},\qquad A^k=S\Lambda^kS^{-1},\qquad R_\theta:\ \lambda=e^{\pm i\theta}.$$
The power method error after $k$ steps behaves like $\lvert\lambda_2/\lambda_1\rvert^k$.

**SVD, norms, conditioning.**
$$A=U\Sigma V^\top=\sum_{i=1}^r\sigma_iu_iv_i^\top,\qquad Av_i=\sigma_iu_i,\qquad \sigma_i=\sqrt{\lambda_i(A^\top A)}.$$
$$\lVert A\rVert_2=\sigma_1,\qquad \lVert A\rVert_F^2=\sum\sigma_i^2,\qquad \sigma_1\sigma_2=\lvert\det A\rvert\ (2\times2),\qquad \lVert A-A_k\rVert_2=\sigma_{k+1}.$$
$$\frac{\lVert\delta x\rVert}{\lVert x\rVert}\le\kappa(A)\,\frac{\lVert\delta b\rVert}{\lVert b\rVert},\qquad \kappa(A)=\frac{\sigma_1}{\sigma_n}=\lVert A\rVert_2\lVert A^{-1}\rVert_2,\qquad \kappa(A^\top A)=\kappa(A)^2.$$
A rank-$k$ truncation of an $m\times n$ matrix stores $k(m+n+1)$ numbers instead of $mn$. With a condition number $\kappa$ you lose about $\log_{10}\kappa$ decimal digits, or $\log_2\kappa$ bits, of the $53$ bits of a double-precision significand.

## Common pitfalls

- **Wrong:** $p=\dfrac{a\cdot b}{\lVert a\rVert}\,a$. **Right:** the denominator is $a^\top a=\lVert a\rVert^2$. A projection longer than $b$ shows the slip (Corollary 3.5).
- **Wrong:** "$A^\top A\hat{x}=A^\top b$, so cancel $A^\top$ and $A\hat{x}=b$." **Right:** $A^\top$ is not invertible; the equations say $A^\top e=0$, not $e=0$ (Theorem 3.9).
- **Wrong:** "the error is perpendicular to $b$." **Right:** the error is perpendicular to the line or to the column space, $A^\top e=0$, and hence to $p$.
- **Wrong:** "$A^\top A$ is always invertible." **Right:** it is invertible exactly when the columns of $A$ are independent (Lemma 3.10, Theorem 3.11); otherwise $\hat{x}$ is not unique but $p$ is.
- **Wrong:** "an $m\times n$ matrix with orthonormal columns satisfies $QQ^\top=I$." **Right:** $Q^\top Q=I_n$ always; $QQ^\top=I$ only when $Q$ is square. In general $QQ^\top$ is the projection onto $C(Q)$ (Proposition 3.15).
- **Wrong:** "classical Gram-Schmidt is as good as any QR on a computer." **Right:** the formulas are exact, but classical Gram-Schmidt can lose orthogonality in floating point; modified Gram-Schmidt and Householder reflections are more accurate.
- **Wrong:** "the eigenvalues are the diagonal entries after row reduction." **Right:** elimination changes eigenvalues; use $\det(A-\lambda I)=0$ and check with the trace (Theorem 3.22).
- **Wrong:** "a real matrix has real eigenvalues." **Right:** non-real eigenvalues occur in conjugate pairs, for example a rotation (Proposition 3.28); only symmetric matrices are guaranteed real eigenvalues (Theorem 3.27).
- **Wrong:** "$x_k$ settles when every $\lambda<1$." **Right:** the test is on the modulus, $\lvert\lambda\rvert<1$ for every eigenvalue (Theorem 3.29).
- **Wrong:** "the singular values are the eigenvalues of $A^\top A$" or "the eigenvalues of $A$." **Right:** they are the square roots of the eigenvalues of $A^\top A$; in general they differ from the eigenvalues of $A$: $\begin{pmatrix}2&2\\-1&1\end{pmatrix}$ has non-real eigenvalues but singular values $2\sqrt2$ and $\sqrt2$ (Theorem 3.31).
- **Wrong:** "$\kappa$ is the error you will get." **Right:** $\kappa$ bounds the amplification of relative error; the bound is attained only for special directions of $b$ and $\delta b$ (Theorem 3.36).
