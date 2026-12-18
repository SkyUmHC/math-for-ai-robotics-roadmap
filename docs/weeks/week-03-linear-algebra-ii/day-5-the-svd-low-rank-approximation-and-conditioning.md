# Day 5: The SVD, Low-Rank Approximation, and Conditioning

**Today's question.** How can any matrix, square or not, be written as a stretch along perpendicular directions, and how do the stretch factors measure both how well the matrix compresses and how badly it amplifies errors?

**By the end of today you can:**

- compute the singular values of a matrix as the square roots of the eigenvalues of $A^\top A$, and the vectors $v_i$, $u_i$ with $Av_i=\sigma_iu_i$;
- write $A=U\Sigma V^\top=\sum\sigma_iu_iv_i^\top$ and check it by multiplying out;
- state the Eckart-Young theorem and use it to give the best rank-$k$ approximation and its error;
- compute the condition number $\sigma_1/\sigma_n$ and use it to bound how much a relative error in $b$ can grow in $x$;
- turn a condition number into a number of lost digits or bits, and explain why forming $A^\top A$ is costly.

**You need.** Day 4 (eigenvalues; symmetric matrices have perpendicular eigenvectors). Day 3 (orthonormal columns, $Q^\top Q=I$). Day 2 ($A^\top A$). Week 2, Day 5 (rank, column space) and Day 1 (norms).

## Study notes

### 1. The picture

Apply a matrix to every point of the unit circle. The image is an ellipse (a line segment or a point if the matrix has low rank). The ellipse has two perpendicular axes. Their half-lengths are the **singular values** $\sigma_1\ge\sigma_2\ge0$. The unit vectors that land on the axes are $v_1,v_2$ (perpendicular, in the input), and the directions of the axes in the output are $u_1,u_2$ (also perpendicular):
$$Av_1=\sigma_1u_1,\qquad Av_2=\sigma_2u_2.$$
Figure 3.5 shows this for $A=\begin{pmatrix}2&2\\-1&1\end{pmatrix}$, which Example 1 below works out. The new fact compared with Day 4 is that the input directions $v_i$ and the output directions $u_i$ are different, and a perpendicular pair always exists, for every matrix.

![Left: the unit circle with two perpendicular unit vectors v1 and v2. Right: its image, an ellipse, with the images of v1 and v2 lying along the two axes of the ellipse](../../assets/figures/w03/d5-svd.svg)

*Figure 3.5. The matrix $\begin{pmatrix}2&2\\-1&1\end{pmatrix}$ maps the circle to an ellipse. The perpendicular pair $v_1,v_2$ goes to $\sigma_1u_1$ and $\sigma_2u_2$, along the ellipse's axes.*

### 2. The statement

> **Definition 3.30 (Singular value decomposition).** Let $A\in\mathbb{R}^{m\times n}$. A singular value decomposition (SVD) of $A$ is a factorisation
>
> $$A=U\Sigma V^\top=\sigma_1u_1v_1^\top+\sigma_2u_2v_2^\top+\dots+\sigma_ru_rv_r^\top,$$
>
> where $U\in\mathbb{R}^{m\times m}$ and $V\in\mathbb{R}^{n\times n}$ are orthogonal matrices with columns $u_i$ and $v_i$, and $\Sigma\in\mathbb{R}^{m\times n}$ has $\sigma_1\ge\sigma_2\ge\dots\ge\sigma_r>0$ in positions $(1,1),\dots,(r,r)$ and zeros elsewhere. The $\sigma_i$ are the singular values (with $\sigma_i=0$ for $r<i\le\min(m,n)$), and $u_i$, $v_i$ are the left and right singular vectors.

The second form, a sum of $r$ rank-one pieces $\sigma_iu_iv_i^\top$ (outer products, Day 1), is the one we use for approximation. Often only the first $r$ columns of $U$ and $V$ are kept (the "thin" form).

### 3. Where $\sigma_i$, $v_i$, $u_i$ come from

> **Theorem 3.31 (Existence of the SVD).** Every real $m\times n$ matrix $A$ has an SVD. The squares $\sigma_i^2$ are the eigenvalues of $A^\top A$, the $v_i$ are orthonormal eigenvectors of $A^\top A$, $Av_i=\sigma_iu_i$, and the number $r$ of nonzero singular values is $\operatorname{rank}A$.

*Proof.* The matrix $A^\top A$ is symmetric, so by the spectral theorem (Theorem 3.27(iii)) it has orthonormal eigenvectors $v_1,\dots,v_n$ and real eigenvalues $\lambda_1\ge\dots\ge\lambda_n$. They are not negative: $\lambda_i=v_i^\top A^\top Av_i=\lVert Av_i\rVert^2\ge0$. Define $\sigma_i=\sqrt{\lambda_i}$, so $\sigma_i=\lVert Av_i\rVert$. For $\sigma_i>0$ put $u_i=Av_i/\sigma_i$, a unit vector. These $u_i$ are perpendicular to each other:
$$(Av_i)\cdot(Av_j)=v_i^\top A^\top Av_j=\lambda_j\,v_i\cdot v_j=0\qquad(i\neq j).$$
Vectors $v_i$ with $\sigma_i=0$ satisfy $Av_i=0$; complete $u_1,\dots,u_r$ to an orthonormal basis $u_1,\dots,u_m$ of $\mathbb{R}^m$ (apply Gram-Schmidt to $u_1,\dots,u_r$ followed by the standard basis, dropping zero remainders as in Proposition 3.19). Then $Av_i=\sigma_iu_i$ for all $i$, which in matrix form is $AV=U\Sigma$, and since $VV^\top=I$ (Proposition 3.15(v)) this is $A=U\Sigma V^\top$. Finally, every column of $A=\sum_{i\le r}\sigma_iu_iv_i^\top$ is a combination of $u_1,\dots,u_r$, and each $u_i=A(v_i/\sigma_i)$ lies in $C(A)$; so $u_1,\dots,u_r$ is an orthonormal basis of $C(A)$ and $r=\operatorname{rank}A$. $\square$

This gives the working rule:

> **Singular values are the square roots of the eigenvalues of $A^\top A$.**

Careful: it is the square roots. The eigenvalues of $A^\top A$ are $\sigma_i^2$.

### 4. Worked example 1

$A=\begin{pmatrix}2&2\\-1&1\end{pmatrix}$. Then $A^\top A=\begin{pmatrix}5&3\\3&5\end{pmatrix}$, with trace $10$ and determinant $16$, so $\lambda^2-10\lambda+16=(\lambda-8)(\lambda-2)=0$. The singular values are $\sigma_1=\sqrt8=2\sqrt2\approx2.83$ and $\sigma_2=\sqrt2\approx1.41$.

Eigenvectors of $A^\top A$: for $8$, $\begin{pmatrix}-3&3\\3&-3\end{pmatrix}v=0$ gives $v_1=\tfrac1{\sqrt2}(1,1)^\top$; for $2$, $v_2=\tfrac1{\sqrt2}(1,-1)^\top$. Then
$$Av_1=\tfrac1{\sqrt2}(4,0)^\top=2\sqrt2\,(1,0)^\top\ \Rightarrow\ u_1=(1,0)^\top,\qquad Av_2=\tfrac1{\sqrt2}(0,-2)^\top=\sqrt2\,(0,-1)^\top\ \Rightarrow\ u_2=(0,-1)^\top.$$
So $A=\sigma_1u_1v_1^\top+\sigma_2u_2v_2^\top=\begin{pmatrix}2&2\\0&0\end{pmatrix}+\begin{pmatrix}0&0\\-1&1\end{pmatrix}$. Add the two pieces to confirm $A$.

Checks. $\sigma_1\sigma_2=4=\lvert\det A\rvert$. The sum of the squares of the entries of $A$ is $4+4+1+1=10=\sigma_1^2+\sigma_2^2=8+2$ (Section 6 explains why).

### 5. Worked example 2: a tall matrix

$A=\begin{pmatrix}1&0\\0&1\\1&0\end{pmatrix}$ is $3\times2$. $A^\top A=\operatorname{diag}(2,1)$, so $\sigma_1=\sqrt2$, $\sigma_2=1$, $v_1=(1,0)^\top$, $v_2=(0,1)^\top$, $u_1=Av_1/\sqrt2=\tfrac1{\sqrt2}(1,0,1)^\top$, $u_2=(0,1,0)^\top$. Here $U$ has two columns from the construction and a third, $u_3=\tfrac1{\sqrt2}(1,0,-1)^\top$, completes the orthonormal basis of $\mathbb{R}^3$; it satisfies $A^\top u_3=0$ (it lies in the left null space, Week 2, Day 5). The number of nonzero singular values is the rank. For instance $A=\begin{pmatrix}3&4\\6&8\\6&8\end{pmatrix}=(1,2,2)^\top(3,4)$ has $A^\top A=\begin{pmatrix}81&108\\108&144\end{pmatrix}$ with eigenvalues $225$ and $0$, so its singular values are $15$ and $0$: it is rank one.

### 6. Two ways to measure the size of a matrix

> **Definition 3.32 (Spectral norm, Frobenius norm).** For $A\in\mathbb{R}^{m\times n}$, the spectral norm is the largest stretch, $\lVert A\rVert_2=\max_{\lVert x\rVert=1}\lVert Ax\rVert$, and the Frobenius norm is $\lVert A\rVert_F=\big(\sum_{i,j}a_{ij}^2\big)^{1/2}$, the length of $A$ read as one long vector.

> **Proposition 3.33 (Norms from singular values).** For every $A\in\mathbb{R}^{m\times n}$ with singular values $\sigma_1\ge\dots\ge\sigma_r>0$,
>
> $$\lVert A\rVert_2=\sigma_1,\qquad \lVert A\rVert_F^2=\sigma_1^2+\dots+\sigma_r^2.$$

*Proof.* Spectral norm: write a unit vector as $x=\sum c_iv_i$ with $\sum c_i^2=1$ (Proposition 3.15(ii) and (iii)). Then $\lVert Ax\rVert^2=x^\top A^\top Ax=\sum\lambda_ic_i^2\le\lambda_1$, with equality for $x=v_1$; take square roots. Frobenius norm: $\lVert A\rVert_F^2$ is the sum of the squared lengths of the columns of $A$. Multiplying on the left by an orthogonal matrix keeps each column length (Proposition 3.15(iii)), and $\lVert A^\top\rVert_F=\lVert A\rVert_F$. So $\lVert U\Sigma V^\top\rVert_F=\lVert\Sigma V^\top\rVert_F=\lVert V\Sigma^\top\rVert_F=\lVert\Sigma^\top\rVert_F$, whose square is $\sum\sigma_i^2$. $\square$

In Example 1, $\lVert Av_1\rVert=2\sqrt2=\sigma_1$, and the Frobenius identity is the second check used above.

### 7. Low-rank approximation and Eckart-Young

Keep only the first $k$ pieces of the sum:
$$A_k=\sigma_1u_1v_1^\top+\dots+\sigma_ku_kv_k^\top\quad(\text{rank }k).$$
> **Theorem 3.34 (Eckart-Young).** Let $A\in\mathbb{R}^{m\times n}$ have the SVD $A=\sum_{i=1}^r\sigma_iu_iv_i^\top$, let $0\le k<r$, and let $A_k=\sum_{i=1}^k\sigma_iu_iv_i^\top$. Then $\operatorname{rank}A_k=k$,
>
> $$\lVert A-A_k\rVert_2=\sigma_{k+1},\qquad \lVert A-A_k\rVert_F=\sqrt{\sigma_{k+1}^2+\dots+\sigma_r^2},$$
>
> and $\lVert A-B\rVert_2\ge\sigma_{k+1}$ and $\lVert A-B\rVert_F\ge\lVert A-A_k\rVert_F$ for every $B\in\mathbb{R}^{m\times n}$ of rank at most $k$ (this optimality is stated without proof).

*Proof.* $A_k$ is the SVD of a matrix with exactly $k$ nonzero singular values, so its rank is $k$ by Theorem 3.31. Next, $A-A_k=\sum_{i>k}\sigma_iu_iv_i^\top$ is itself an SVD, with the same orthonormal vectors and largest singular value $\sigma_{k+1}$, so Proposition 3.33 gives both error formulas. That no matrix of rank at most $k$ does better is beyond this course; see W03V9 and W03R5. $\square$

**Example 1 again.** The best rank-one approximation of $A=\begin{pmatrix}2&2\\-1&1\end{pmatrix}$ is $A_1=\sigma_1u_1v_1^\top=\begin{pmatrix}2&2\\0&0\end{pmatrix}$. The error matrix is $A-A_1=\begin{pmatrix}0&0\\-1&1\end{pmatrix}$, a rank-one matrix whose largest stretch is $\sqrt2=\sigma_2$, as the theorem says. Compare another rank-one candidate, $B=\begin{pmatrix}2&2\\-1&-1\end{pmatrix}$ (it has proportional rows): $A-B=\begin{pmatrix}0&0\\0&2\end{pmatrix}$ has spectral norm $2>\sqrt2$. No rank-one matrix gets below $\sqrt2$.

**Why this is useful.** An $m\times n$ matrix stores $mn$ numbers; $A_k$ stores $k(m+n+1)$ ($k$ values of $\sigma$, $k$ vectors $u$ and $k$ vectors $v$). For a $200\times100$ matrix and $k=3$ that is $903$ numbers instead of $20\,000$. If the singular values fall quickly, the error $\sigma_{k+1}$ is small and almost nothing is lost. Figure 3.6 shows a test matrix whose first three singular values dominate: rank $3$ already reproduces the visible structure, and what remains is noise. Replacing a large weight matrix by a product of two thin factors is this idea.

![Four grey-scale images of a 48 by 48 test matrix: the original and its approximations of rank 1, 3 and 8, with their relative errors, above a plot of the singular values on a logarithmic scale in which three values stand out above a slowly decaying floor](../../assets/figures/w03/d5-lowrank.svg)

*Figure 3.6. Truncated SVD of a $48\times48$ test matrix. The errors shown are $\lVert A-A_k\rVert_F/\lVert A\rVert_F$. Three singular values stand out; ranks beyond $3$ add little.*

### 8. Conditioning

Solve $Ax=b$ with $A$ square and invertible, and suppose $b$ is known only up to a small error $\delta b$, so the computed solution is off by $\delta x=A^{-1}\delta b$. How large can the *relative* error $\lVert\delta x\rVert/\lVert x\rVert$ be compared with $\lVert\delta b\rVert/\lVert b\rVert$?

> **Definition 3.35 (Condition number).** Let $A\in\mathbb{R}^{m\times n}$ have rank $n$ (so $m\ge n$ and the columns are independent), with singular values $\sigma_1\ge\dots\ge\sigma_n>0$. Its condition number (in the 2-norm) is
>
> $$\kappa(A)=\frac{\sigma_1}{\sigma_n}\ge1.$$

The matrix $A^{-1}$ has singular values $1/\sigma_i$ (same vectors, roles of $u$ and $v$ swapped: $A^{-1}=V\Sigma^{-1}U^\top$), so for square invertible $A$, $\lVert A^{-1}\rVert_2=1/\sigma_n$ and $\kappa(A)=\lVert A\rVert_2\,\lVert A^{-1}\rVert_2$.

> **Theorem 3.36 (Perturbation bound).** Let $A\in\mathbb{R}^{n\times n}$ be invertible, $b\neq0$, $Ax=b$ and $A(x+\delta x)=b+\delta b$. Then
>
> $$\frac{\lVert\delta x\rVert}{\lVert x\rVert}\le\kappa(A)\,\frac{\lVert\delta b\rVert}{\lVert b\rVert},$$
>
> with equality when $b$ is a multiple of $u_1$ and $\delta b$ a multiple of $u_n$.

*Proof.* Subtracting the two equations gives $A\,\delta x=\delta b$, so $\delta x=A^{-1}\delta b$ and $\lVert\delta x\rVert\le\lVert A^{-1}\rVert_2\lVert\delta b\rVert=\lVert\delta b\rVert/\sigma_n$. Also $\lVert b\rVert=\lVert Ax\rVert\le\sigma_1\lVert x\rVert$, so $1/\lVert x\rVert\le\sigma_1/\lVert b\rVert$. Multiply the two inequalities. If $b=\beta u_1$ and $\delta b=\gamma u_n$, then $x=(\beta/\sigma_1)v_1$ and $\delta x=(\gamma/\sigma_n)v_n$, and both inequalities are equalities. $\square$

In a box:
$$\boxed{\frac{\lVert\delta x\rVert}{\lVert x\rVert}\le\kappa\,\frac{\lVert\delta b\rVert}{\lVert b\rVert},\qquad \kappa=\frac{\sigma_1}{\sigma_n}}$$
The bound cannot be improved in general. A small $\kappa$ (near $1$) is a well-conditioned problem. A large $\kappa$ means nearly dependent columns, and $A$ is almost singular in a precise sense:

> **Corollary 3.37 (Distance to the nearest singular matrix).** Let $A\in\mathbb{R}^{n\times n}$ be invertible. Then $\min\{\lVert A-B\rVert_2: B\in\mathbb{R}^{n\times n}\text{ singular}\}=\sigma_n$, so $\sigma_n/\sigma_1=1/\kappa(A)$ is the relative distance from $A$ to the singular matrices.

*Proof.* A singular $n\times n$ matrix is a matrix of rank at most $n-1$. Theorem 3.34 with $k=n-1$ says the smallest distance is $\lVert A-A_{n-1}\rVert_2=\sigma_n$; divide by $\lVert A\rVert_2=\sigma_1$. $\square$

**Example.** $A=\begin{pmatrix}1&1\\1&1.01\end{pmatrix}$ has nearly equal columns. For $b=(2,2.01)^\top$ the solution is $x=(1,1)^\top$. Change $b$ to $(2,2.02)^\top$, a relative change of $\tfrac{0.01}{2.84}\approx0.35\%$. Now $x_1+x_2=2$ and $x_1+1.01x_2=2.02$ give $0.01x_2=0.02$, so $x=(0,2)^\top$: the relative change in $x$ is $\tfrac{\sqrt2}{\sqrt2}=100\%$. The amplification is about $283$. The singular values are about $2.005$ and $0.00499$, so $\kappa\approx402$, which is indeed larger than $283$. Figure 3.7 shows the cause: the two equations describe lines that are almost parallel, so a tiny shift of one of them slides the intersection a long way.

![Two nearly parallel lines whose intersection is the point (1,1), and a third line shifted by a hair that meets the first at the point (0,2)](../../assets/figures/w03/d5-conditioning.svg)

*Figure 3.7. The lines $x_1+x_2=2$ and $x_1+1.01x_2=2.01$ meet at $(1,1)$. Raising the second right-hand side to $2.02$ moves the intersection to $(0,2)$.*

**Digits and bits.** With relative errors of size $\epsilon$ in the data, the solution can have relative error about $\kappa\epsilon$. Taking base-10 and base-2 logarithms, you lose about $\log_{10}\kappa$ decimal digits or $\log_2\kappa$ bits. For $\kappa=10^6$ that is $\log_2 10^6\approx19.9$ bits, about $6$ digits. Double precision has $53$ bits in the significand (Week 4), so about $33$ bits remain.

**The cost of $A^\top A$.**

> **Proposition 3.38 (Normal equations square the condition number).** Let $A\in\mathbb{R}^{m\times n}$ have independent columns. Then the singular values of $A^\top A$ are $\sigma_1^2,\dots,\sigma_n^2$, and $\kappa(A^\top A)=\kappa(A)^2$.

*Proof.* From $A=U\Sigma V^\top$, $A^\top A=V\Sigma^\top U^\top U\Sigma V^\top=V(\Sigma^\top\Sigma)V^\top$, and $\Sigma^\top\Sigma=\operatorname{diag}(\sigma_1^2,\dots,\sigma_n^2)$. This is an SVD of $A^\top A$, so its singular values are $\sigma_i^2$ and $\kappa(A^\top A)=\sigma_1^2/\sigma_n^2$. $\square$

For the $4\times2$ matrix of Day 2, Section 2, $\kappa(A)\approx3.76$ and $\kappa(A^\top A)\approx14.1$. Solving the normal equations squares the sensitivity; $QR$ (Day 3) does not, since $A=QR$ with $Q$ length-preserving gives $\kappa(R)=\kappa(A)$.

### 9. Check it by computer

```python
import numpy as np

A = np.array([[2.0, 2.0], [-1.0, 1.0]])
U, s, Vt = np.linalg.svd(A)
print(s)                                      # [2.828 1.414]
A1 = s[0] * np.outer(U[:, 0], Vt[0])          # best rank-1 approximation
print(A1)
print(np.linalg.norm(A - A1, 2), s[1])        # spectral error = sigma_2
print(s[0] / s[1], np.linalg.cond(A))         # condition number
print(np.allclose(U @ np.diag(s) @ Vt, A))    # A = U Sigma V^T
```

The signs of the columns of $U$ and rows of $V^\top$ may differ from the hand calculation; each pair $u_iv_i^\top$ is unchanged.

## Today's work

<!-- plan:start -->
**Watch:** W03V9 and W03V10. **Read:** W03R5. Practice: 18.06SC session 3.5 problems and solutions.

**Task.** Let $S=\begin{pmatrix}3&0\\4&5\end{pmatrix}$. (a) Compute $S^\top S$ and its eigenvalues, then the singular values of $S$. (b) State the Eckart-Young error for the best rank-$1$ approximation of $S$ in the spectral norm. (c) Find the condition number $\sigma_1/\sigma_2$. (d) A problem has condition number $10^4$. About how many bits of accuracy can it lose?

**Check.** (a) $S^\top S=\begin{pmatrix}25&20\\20&25\end{pmatrix}$ has eigenvalues $45$ and $5$, so $\sigma_1=\sqrt{45}\approx6.708$ and $\sigma_2=\sqrt5\approx2.236$. (b) The error equals the dropped singular value, $\sigma_2=\sqrt5\approx2.236$. (c) $\sqrt{45}/\sqrt5=3$. (d) About $\log_2 10^4\approx13.3$ bits.

**Keep:** The singular values from the eigenvalues of $S^\top S$ and the statement of Eckart-Young.
<!-- plan:end -->


## Practice with solutions

Work each problem on paper before opening the solution.

**A1 (routine).** Find the singular values of $A=\begin{pmatrix}-2&2\\1&2\end{pmatrix}$, the vectors $v_1,v_2$, and the condition number. Check with $\lvert\det A\rvert$ and the sum of squares of the entries.

<details markdown="1">
<summary>Solution</summary>

$A^\top A=\begin{pmatrix}5&-2\\-2&8\end{pmatrix}$, trace $13$, determinant $36$, so $\lambda^2-13\lambda+36=(\lambda-9)(\lambda-4)=0$ and $\sigma_1=3$, $\sigma_2=2$. For $\lambda=9$: $\begin{pmatrix}-4&-2\\-2&-1\end{pmatrix}v=0$ gives $v_1=\tfrac1{\sqrt5}(1,-2)^\top$. For $\lambda=4$: $v_2=\tfrac1{\sqrt5}(2,1)^\top$. Then $u_1=Av_1/3=\tfrac1{\sqrt5}(-2,-1)^\top$ and $u_2=Av_2/2=\tfrac1{\sqrt5}(-1,2)^\top$. Condition number $\tfrac32$. Checks: $\sigma_1\sigma_2=6=\lvert\det A\rvert=\lvert-4-2\rvert$; entries squared $4+4+1+4=13=9+4$. The best rank-one error is $\sigma_2=2$.

</details>

**A2 (routine: reading the spectrum).** A matrix has singular values $8,3,2,1$. Give $\lVert A-A_1\rVert_2$, $\lVert A-A_2\rVert_F$, and the fraction of $\lVert A\rVert_F^2$ kept by $A_2$. How many numbers does $A_3$ store if $A$ is $200\times100$?

<details markdown="1">
<summary>Solution</summary>

$\lVert A-A_1\rVert_2=\sigma_2=3$. $\lVert A-A_2\rVert_F=\sqrt{2^2+1^2}=\sqrt5$. $\lVert A\rVert_F^2=64+9+4+1=78$, and $A_2$ keeps $64+9=73$, a fraction $\tfrac{73}{78}\approx93.6\%$. Storage: $3(200+100+1)=903$ numbers, against $20\,000$.

</details>

**B1 (standard: conditioning).** Let $A=\operatorname{diag}(5,0.01)$. Find $\kappa$. Take $b=(5,0.01)^\top$ and $b'=(5,0.02)^\top$; compute the relative changes in $b$ and in $x$ and compare their ratio with $\kappa$. Then choose $b$ and $\delta b$ so that the ratio equals $\kappa$.

<details markdown="1">
<summary>Solution</summary>

$\kappa=\tfrac5{0.01}=500$. The solutions are $x=(1,1)^\top$ and $x'=(1,2)^\top$. Relative change in $b$: $\tfrac{0.01}{\sqrt{25.0001}}\approx0.002$. Relative change in $x$: $\tfrac{1}{\sqrt2}\approx0.707$. Ratio $\approx353.6<500$. For equality, put $b$ along $u_1$ and the error along $u_2$: $b=(5,0)^\top$, $\delta b=(0,0.01)^\top$. Then $x=(1,0)^\top$ and $\delta x=(0,1)^\top$, relative changes $\tfrac{0.01}{5}=0.002$ and $1$, ratio $500=\kappa$.

</details>

**C1 (stretch: squaring).** Prove that $\kappa(A^\top A)=\kappa(A)^2$ for an $m\times n$ matrix with independent columns, using the SVD, and check it for $A=\operatorname{diag}(1,0.01)$.

<details markdown="1">
<summary>Solution</summary>

$A^\top A=V\Sigma^\top U^\top U\Sigma V^\top=V(\Sigma^\top\Sigma)V^\top$, with $\Sigma^\top\Sigma=\operatorname{diag}(\sigma_1^2,\dots,\sigma_n^2)$. This is an orthogonal diagonalisation of a symmetric positive matrix, so its eigenvalues are its singular values: $\sigma_i^2$. Then $\kappa(A^\top A)=\sigma_1^2/\sigma_n^2=\kappa(A)^2$. For $A=\operatorname{diag}(1,0.01)$: $\kappa(A)=100$, $A^\top A=\operatorname{diag}(1,10^{-4})$, $\kappa(A^\top A)=10^4$. In bits: the normal equations lose about $\log_2 10^4\approx13.3$ bits where $\log_2100\approx6.6$ would do.

</details>

**D1 (find the error).** A student writes: "For $A=\begin{pmatrix}1&2\\2&1\end{pmatrix}$, $A^\top A=\begin{pmatrix}5&4\\4&5\end{pmatrix}$ has eigenvalues $9$ and $1$, so the singular values are $9$ and $1$." Find the error with a check, and give the right values.

<details markdown="1">
<summary>Solution</summary>

The eigenvalues of $A^\top A$ are $\sigma_i^2$, so the singular values are $\sqrt9=3$ and $\sqrt1=1$. The sum-of-squares check catches it: the entries of $A$ give $1+4+4+1=10$, but $9^2+1^2=82$; with the correct values, $3^2+1^2=10$. (This $A$ is symmetric with eigenvalues $3$ and $-1$, and for a symmetric matrix the singular values are the absolute values of the eigenvalues.)

</details>

**E1 (transfer: counting parameters).** A weight matrix is $4096\times4096$. Replace it by a product $BA$ with $B$ of size $4096\times8$ and $A$ of size $8\times4096$. How many numbers does each version store, and what is the ratio?

<details markdown="1">
<summary>Solution</summary>

The full matrix stores $4096^2=16\,777\,216$ numbers. The product stores $2\cdot4096\cdot8=65\,536$. The ratio is $\tfrac{4096}{16}=256$. The product has rank at most $8$, so by Eckart-Young the best any such product can do is $\sigma_9$ in the spectral norm; whether that error is small depends on how fast the singular values of the original matrix fall.

</details>

## Common mistakes

- **Forgetting the square root.** The eigenvalues of $A^\top A$ are $\sigma^2$. Notice it with the check $\sum\sigma_i^2=\sum a_{ij}^2$.
- **Confusing singular values with eigenvalues.** They agree up to sign for symmetric matrices only. A non-symmetric matrix can have complex eigenvalues and still have real singular values. Notice it when someone reports a negative singular value.
- **Mixing up the vectors.** $v_i$ are eigenvectors of $A^\top A$ (inputs); $u_i=Av_i/\sigma_i$ are outputs. Notice it when $Av_i\neq\sigma_iu_i$.
- **Quoting the wrong Eckart-Young error.** The spectral error is the *first dropped* singular value, $\sigma_{k+1}$, not the last kept one, and not a sum. Notice it when the error is $\sigma_k$ or larger than $\lVert A\rVert_2$.
- **Treating $\kappa$ as a property of the algorithm.** It belongs to the problem. A good algorithm cannot remove the amplification; a bad one can add to it.

## Why it matters

Replacing a large weight matrix by two thin factors is the truncated SVD idea behind low-rank adaptation, and Eckart-Young says the truncation is the closest matrix of that rank (Inf, Train). The condition number $\sigma_1/\sigma_n$ says how many bits of accuracy rounding can cost when a matrix is applied or inverted (Inf, HW). The same singular values rank the directions of a data matrix by importance, which is the starting point of principal component analysis (Train).

## Self-test

1. What are the singular values of $\operatorname{diag}(3,-4)$ in order?
2. How do you get $\sigma_i$ from $A^\top A$?
3. State the error of the best rank-$k$ approximation in the spectral norm.
4. A matrix has $\sigma_1=50$ and $\sigma_n=0.5$. What is $\kappa$, and about how many bits can be lost?
5. If $A$ is $5\times3$ of rank $2$, how many nonzero singular values does it have?
6. Why is solving the normal equations worse than solving by $QR$ for an ill-conditioned $A$?

<details markdown="1">
<summary>Answers</summary>

1. $4$ and $3$ (absolute values, largest first).
2. Take the square roots of the eigenvalues of $A^\top A$.
3. $\sigma_{k+1}$ (Eckart-Young).
4. $\kappa=100$; $\log_2100\approx6.6$ bits.
5. Two.
6. $\kappa(A^\top A)=\kappa(A)^2$, so twice as many bits can be lost; $QR$ works with $R$, which has the same condition number as $A$.

</details>

## Teacher's notes

<details markdown="1">
<summary>Teacher's notes</summary>

**Emphasise.** One idea: a matrix is a sum of rank-one pieces ordered by size, and the size of a piece is its singular value. Approximation (drop the small pieces) and conditioning (the ratio of the largest to the smallest) are two uses of the same list of numbers. Insist on the square root and on the sum-of-squares check.

**Board plan (about 30 minutes around the Read block).** Draw Figure 3.5: circle, ellipse, the two pairs of arrows. Derive $\sigma_i=\sqrt{\lambda_i}$ from the three lines of Section 3. Do Example 1 through to $A_1$. Then draw two nearly parallel lines (Figure 3.7) and ask what moves when one is nudged.

**Ask.** What are the singular values of a rotation matrix? (All $1$.) Of a diagonal matrix? Of a projection onto a line? What is the condition number of an orthogonal matrix? (Exactly $1$.) Why can a matrix with a huge $\kappa$ still be fine for one particular $b$?

**Spot the misconception.** Students who report singular values equal to the eigenvalues of $A^\top A$ fail the sum-of-squares check. Students who call $\sigma_{k+1}$ "the $k$th singular value" are off by one when they quote the Eckart-Young error.

**If time is short.** Keep Sections 1 to 4, the statement of Eckart-Young with its example, and the condition number with the Task's bit count. Drop the proof of the spectral norm and Section 5. The theorem is stated, not proved: say so plainly, and do not let students believe they have seen the proof. The optional resources W03V11 and W03V12 cover the SVD basics and conditioning at greater length; treat them as optional.

</details>

## Go further

- Show that the singular values of an orthogonal matrix are all $1$, so its condition number is $1$.
- Explain why $\sigma_n$ is the distance from $A$ to the nearest singular matrix, using Eckart-Young with $k=n-1$. For $A=\begin{pmatrix}1&1\\1&1.01\end{pmatrix}$ roughly how far from singular is it?
- Resource W03E1 introduces low-rank adaptation of large models (only its abstract has been checked); read it after Day 5 to see the product $BA$ of Practice E1 in use.
