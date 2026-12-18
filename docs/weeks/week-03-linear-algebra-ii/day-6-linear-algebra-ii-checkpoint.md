# Day 6: Linear Algebra II Checkpoint

**Purpose.** Show, on paper and without notes, that you can project onto a line, fit a model by least squares, find eigenvalues, and read singular values and the Eckart-Young error. The mathematics of this week feeds directly into Week 5 (the gradient of $\lVert Ax-b\rVert^2$), Week 7 (eigenvalues and stability) and Week 16 (orthogonal matrices and complex eigenvalues), so a gap found today is cheapest to repair today.

**Rules.** Closed notes and no new video. Work the four parts of the Task in about 75 minutes, then mark yourself against the scheme below (or have a teacher do it) in about 15 minutes. Show every step: a correct number with no working earns half the marks. Run the check that belongs to each part (perpendicularity, $A^\top e=0$, trace and determinant, sum of squares) before you move on. The bridge problem and the cumulative review are done afterwards, with notes allowed.

**You need.** Everything from Days 1 to 5 of this week. For the bridge problem and the review: Week 1 (complex numbers in polar form, logarithms) and Week 2 (rank, null spaces, elimination, dot products, operation counts).

## The week on one page

Copy this onto a card.

**Projection onto a line.** For $a\neq0$: $\hat{x}=\dfrac{a^\top b}{a^\top a}$, $p=\hat{x}\,a$, $e=b-p$, $a^\top e=0$. $P=\dfrac{aa^\top}{a^\top a}$, $P^2=P$, $P^\top=P$, $\operatorname{tr}P=1$. $\lVert b\rVert^2=\lVert p\rVert^2+\lVert e\rVert^2$, so $\lVert p\rVert\le\lVert b\rVert$. The error is perpendicular to the subspace, and that is why $p$ is the closest point.

**Least squares.** When $Ax=b$ has no solution, minimise $\lVert b-Ax\rVert^2$. The error is perpendicular to every column: $A^\top e=0$, which gives the normal equations $A^\top A\hat{x}=A^\top b$. $p=A\hat{x}$, $e=b-p$. $A^\top A$ is invertible exactly when the columns are independent, and $P=A(A^\top A)^{-1}A^\top$. For a line fit $y=C+Dt$ the columns are ones and $t$; residuals sum to zero and the line passes through the point of means. Models that are linear in the unknowns, such as $C+Dt^2$, are handled the same way.

**Gram-Schmidt and $QR$.** $a_k'=a_k-\sum_{j<k}(q_j\cdot a_k)q_j$, $q_k=a_k'/\lVert a_k'\rVert$. $A=QR$ with $Q^\top Q=I$, $R=Q^\top A$ upper triangular, $r_{jk}=q_j\cdot a_k$, $r_{kk}=\lVert a_k'\rVert>0$. Least squares: $R\hat{x}=Q^\top b$. A zero remainder means dependent columns. Square $Q$ with orthonormal columns: $Q^{-1}=Q^\top$, lengths preserved.

**Eigenvalues.** $Av=\lambda v$, $v\neq0$. $2\times2$: $\lambda^2-(\operatorname{tr}A)\lambda+\det A=0$, $\sum\lambda=\operatorname{tr}A$, $\prod\lambda=\det A$. Eigenvectors: null space of $A-\lambda I$. $x=c_1v_1+c_2v_2\Rightarrow A^kx=c_1\lambda_1^kv_1+c_2\lambda_2^kv_2$. $A=S\Lambda S^{-1}$. Symmetric matrices have perpendicular eigenvectors. Rotation by $\theta$: $\lambda=e^{\pm i\theta}$, no real eigenvector. Complex eigenvalues come in conjugate pairs; $\lambda^k=\lvert\lambda\rvert^ke^{ik\phi}$. $x_{k+1}=Ax_k$ settles to $0$ when all $\lvert\lambda\rvert<1$ and blows up when one $\lvert\lambda\rvert>1$.

**SVD.** $A=U\Sigma V^\top=\sum\sigma_iu_iv_i^\top$; $\sigma_i=\sqrt{\lambda_i(A^\top A)}$, $Av_i=\sigma_iu_i$. $\lVert A\rVert_2=\sigma_1$, $\lVert A\rVert_F^2=\sum\sigma_i^2$. Eckart-Young: the best rank-$k$ approximation is $A_k=\sum_{i\le k}\sigma_iu_iv_i^\top$ with $\lVert A-A_k\rVert_2=\sigma_{k+1}$ and $\lVert A-A_k\rVert_F^2=\sum_{i>k}\sigma_i^2$ (stated, not proved). Storage of $A_k$: $k(m+n+1)$.

**Conditioning.** $\dfrac{\lVert\delta x\rVert}{\lVert x\rVert}\le\kappa\dfrac{\lVert\delta b\rVert}{\lVert b\rVert}$, $\kappa=\sigma_1/\sigma_n$. About $\log_2\kappa$ bits (or $\log_{10}\kappa$ digits) are lost. $\kappa(A^\top A)=\kappa(A)^2$.

**How the pieces connect.** Day 1 gives the one idea behind Days 2 and 3: the closest point of a subspace to $b$ is the one whose error is perpendicular to the subspace. Day 2 applies it to a column space and gets the normal equations. Day 3 builds perpendicular columns so that the same problem becomes a triangular system. Day 4 asks which directions a matrix leaves alone, and the answer decides what repeated application does. Day 5 shows that every matrix has such a perpendicular pair of bases, one for the input and one for the output, and that the stretch factors measure both how well it compresses and how much it amplifies errors. Whenever an answer looks suspicious, ask which check of the week would expose it.

## Today's work

<!-- plan:start -->
Closed notes. No new video. Repair path: if (a) fails, redo Day 1; (b), Day 2; (c), Day 4; (d), Day 5; then retry a different problem of the same type.

**Task.** (a) Project $b=(3,1)^\top$ onto the line through $a=(1,1)^\top$. (b) Fit $y=C+Dt$ to $(0,1)$, $(1,2)$, $(2,2)$ and give the residual. (c) Find the eigenvalues of $\begin{pmatrix}1&2\\0&3\end{pmatrix}$. (d) Find the singular values of $\mathrm{diag}(3,-4)$ and the error of its best rank-$1$ approximation.

**Check.** (a) $p=\frac{4}{2}(1,1)^\top=(2,2)^\top$. (b) $\hat x=(\tfrac76,\tfrac12)^\top$; residual $(-\tfrac16,\tfrac13,-\tfrac16)^\top$. (c) $1$ and $3$ (triangular, so the diagonal). (d) Singular values $4$ and $3$; the error is $3$.

**Keep:** Corrected answers, with the failed step named.

---
<!-- plan:end -->

## Marking scheme and worked solutions

The Task is worth $20$ marks. A part is **secure** if you earn at least three quarters of its marks. A final answer without working earns at most half of a part.

| Part | Marks | Where the marks are |
|---|---|---|
| (a) projection | 4 | formula $\tfrac{a\cdot b}{a\cdot a}$ (1), coefficient (1), vector $p$ (1), a check ($e\cdot a=0$ or $\lVert p\rVert\le\lVert b\rVert$) (1) |
| (b) line fit | 6 | $A$ and $b$ (1), $A^\top A$ and $A^\top b$ (2), $\hat{x}$ (1), residual (1), check $A^\top e=0$ (1) |
| (c) eigenvalues | 4 | characteristic equation or the triangular argument (2), both eigenvalues (1), an eigenvector or the trace and determinant check (1) |
| (d) SVD | 6 | $A^\top A$ (1), singular values with the square roots (2), best rank-one approximation (1), error $\sigma_2$ with its reason (1), the statement of Eckart-Young (1) |

<details markdown="1">
<summary>Worked solution (a)</summary>

With $a=(1,1)^\top$ and $b=(3,1)^\top$: $a\cdot b=4$ and $a\cdot a=2$, so $\hat{x}=2$ and $p=2(1,1)^\top=(2,2)^\top$. The error is $e=b-p=(1,-1)^\top$, and $e\cdot a=1-1=0$. Length check: $\lVert b\rVert^2=10=\lVert p\rVert^2+\lVert e\rVert^2=8+2$.

</details>

<details markdown="1">
<summary>Worked solution (b)</summary>

The equations $C+Dt=y$ at $t=0,1,2$ give $A=\begin{pmatrix}1&0\\1&1\\1&2\end{pmatrix}$ and $b=(1,2,2)^\top$. Then $A^\top A=\begin{pmatrix}3&3\\3&5\end{pmatrix}$ and $A^\top b=(5,6)^\top$. The equations $3C+3D=5$, $3C+5D=6$ give $2D=1$, so $D=\tfrac12$ and $C=\tfrac53-\tfrac12=\tfrac76$. So $\hat{x}=(\tfrac76,\tfrac12)^\top$ and the line is $y=\tfrac76+\tfrac12t$. The fitted values are $p=A\hat{x}=(\tfrac76,\tfrac53,\tfrac{13}{6})^\top$, and the residual is $e=b-p=(-\tfrac16,\tfrac13,-\tfrac16)^\top$. Check: the entries of $e$ sum to $0$, and $t\cdot e=0+\tfrac13-\tfrac13=0$, so $A^\top e=0$. Also $\lVert e\rVert^2=\tfrac1{36}+\tfrac19+\tfrac1{36}=\tfrac16$.

</details>

<details markdown="1">
<summary>Worked solution (c)</summary>

For $\begin{pmatrix}1&2\\0&3\end{pmatrix}$: $\operatorname{tr}=4$ and $\det=3$, so $\lambda^2-4\lambda+3=(\lambda-1)(\lambda-3)=0$ and $\lambda=1,3$. Because the matrix is triangular, the eigenvalues are the diagonal entries. Eigenvectors: for $\lambda=1$, $\begin{pmatrix}0&2\\0&2\end{pmatrix}v=0$ gives $v=(1,0)^\top$; for $\lambda=3$, $\begin{pmatrix}-2&2\\0&0\end{pmatrix}v=0$ gives $v=(1,1)^\top$. Check: $1+3=4$ and $1\cdot3=3$.

</details>

<details markdown="1">
<summary>Worked solution (d)</summary>

For $\operatorname{diag}(3,-4)$: $A^\top A=\operatorname{diag}(9,16)$, with eigenvalues $16$ and $9$, so the singular values are $\sigma_1=4$ and $\sigma_2=3$. (The eigenvalues of the matrix itself are $3$ and $-4$; singular values are always non-negative and sorted largest first.) The best rank-one approximation keeps the larger piece, $\operatorname{diag}(0,-4)$. The error matrix is $\operatorname{diag}(3,0)$, whose spectral norm is $3=\sigma_2$, as Eckart-Young states: the error of the best rank-$k$ approximation in the spectral norm is $\sigma_{k+1}$. Check: $\sum\sigma_i^2=25$ equals the sum of squares of the entries, $9+16$.

</details>

## Repair paths

| Part | Day to redo | What to review |
|---|---|---|
| (a) projection | Day 1 | $\hat{x}=a^\top b/a^\top a$ (the denominator is $a^\top a$, not $\lVert a\rVert$), the check $a\cdot e=0$, and the length check |
| (b) least squares | Day 2 (and Day 3 if you solved it with QR) | Setting up $A$ with a column of ones, forming $A^\top A$ and $A^\top b$, solving, and the check $A^\top e=0$; for $QR$, the recipe and $R\hat{x}=Q^\top b$ |
| (c) eigenvalues | Day 4 | Trace and determinant, eigenvectors from $A-\lambda I$, triangular matrices, complex pairs |
| (d) singular values | Day 5 | $\sigma=\sqrt{\lambda(A^\top A)}$, the sum-of-squares check, the statement of Eckart-Young |

After the repair, retry a different problem of the same type, for example a different set of three points in (b) or a different $2\times2$ matrix in (d), and mark it the same way.

## Bridge problem

This problem needs earlier weeks. Notes are allowed.

(i) The matrix $M=\begin{pmatrix}1&-\sqrt3\\\sqrt3&1\end{pmatrix}$ acts on the plane like multiplication by a complex number. Find its eigenvalues, write them in polar form (Week 1, Day 5), and use that form to find $M^6$ without multiplying matrices. Confirm by computing $M^3$.

(ii) A straight line $y=C+Dt$ is fitted by least squares at $t=0,1,2,3,4$. Using the four fundamental subspaces (Week 2, Day 5), say in which subspace the residual always lies, give its dimension and a basis, and for the data $y=(2,1,4,3,6)^\top$ express the residual in your basis.

<details markdown="1">
<summary>Solution</summary>

(i) $\operatorname{tr}M=2$ and $\det M=1+3=4$, so $\lambda^2-2\lambda+4=0$ and $\lambda=1\pm i\sqrt3$. In polar form $\lvert\lambda\rvert=\sqrt{1+3}=2$ and the angle is $\arctan\sqrt3=\tfrac\pi3$, so $\lambda=2e^{\pm i\pi/3}$. (Week 1 supplies the modulus, angle and de Moivre's rule.) The eigenvalues are distinct, so $M=S\Lambda S^{-1}$ and $M^6=S\Lambda^6S^{-1}$ with $\lambda^6=2^6e^{\pm i2\pi}=64$ for both eigenvalues. Hence $\Lambda^6=64I$ and $M^6=64I$. Check by multiplying: $M^2=\begin{pmatrix}-2&-2\sqrt3\\2\sqrt3&-2\end{pmatrix}$ and $M^3=M^2M=\begin{pmatrix}-8&0\\0&-8\end{pmatrix}$, so $M^6=(-8)^2I=64I$. This agrees with $\lambda^3=8e^{\pm i\pi}=-8$: $M$ scales by $2$ and turns by $60^\circ$ per step, so six steps give a full turn and a scale of $64$.

(ii) The matrix $A$ has rows $(1,t)$ for $t=0,\dots,4$: it is $5\times2$ with independent columns, so rank $2$. The residual satisfies $A^\top e=0$, so it lies in the left null space $N(A^\top)$, of dimension $5-2=3$ (Week 2, Day 5). Three independent vectors in it are the second differences $d_1=(1,-2,1,0,0)^\top$, $d_2=(0,1,-2,1,0)^\top$, $d_3=(0,0,1,-2,1)^\top$: each has entries summing to $0$ and $t\cdot d_k=0$ (for $d_1$: $0-2+2=0$), and they are independent because each has a nonzero entry where the later ones are zero. For $y=(2,1,4,3,6)^\top$: $A^\top A=\begin{pmatrix}5&10\\10&30\end{pmatrix}$ and $A^\top y=(16,42)^\top$, so $5C+10D=16$, $10C+30D=42$ give $D=1$ and $C=\tfrac65$. The fitted values are $p=\tfrac65+t=(\tfrac65,\tfrac{11}5,\tfrac{16}5,\tfrac{21}5,\tfrac{26}5)^\top$ and the residual is $e=\tfrac15(4,-6,4,-6,4)^\top$. In the basis, $e=\tfrac45d_1+\tfrac25d_2+\tfrac45d_3$: the first entry fixes the coefficient of $d_1$, the last fixes that of $d_3$, and the fourth entry then fixes that of $d_2$. Check the second entry: $\tfrac45(-2)+\tfrac25(1)=-\tfrac65$.

</details>

## Cumulative review

Questions from Weeks 1 and 2. Work them with notes if you need to.

**R1 (Week 2, Day 3).** Solve $x+y+z=6$, $2x+3y+z=11$, $3x+y+2z=11$ by elimination.

<details markdown="1">
<summary>Solution</summary>

Subtract $2\times$ row 1 from row 2: $y-z=-1$. Subtract $3\times$ row 1 from row 3: $-2y-z=-7$. Add $2\times$ the new row 2 to the new row 3: $-3z=-9$, so $z=3$. Then $y=z-1=2$ and $x=6-2-3=1$. Check in the original equations: $2+6+3=11$ and $3+2+6=11$.

</details>

**R2 (Week 2, Day 5).** For $A=\begin{pmatrix}1&2&1\\2&4&3\\3&6&4\end{pmatrix}$ find the rank, a basis of the null space, and a vector in the left null space.

<details markdown="1">
<summary>Solution</summary>

Column 2 is twice column 1, and row 3 is row 1 plus row 2. Columns 1 and 3 are independent, so the rank is $2$. The null space has dimension $3-2=1$: $(-2,1,0)^\top$ is in it, since column 2 minus twice column 1 is zero. The left null space has dimension $3-2=1$: $(-1,-1,1)$ times $A$ gives row 3 minus row 1 minus row 2, which is zero.

</details>

**R3 (Week 2, Day 1).** Find the cosine of the angle between $u=(1,2,2)^\top$ and $v=(4,0,3)^\top$, and the angle.

<details markdown="1">
<summary>Solution</summary>

$u\cdot v=4+0+6=10$, $\lVert u\rVert=3$, $\lVert v\rVert=5$, so $\cos\theta=\tfrac{10}{15}=\tfrac23$ and $\theta=\arccos\tfrac23\approx48.2^\circ$.

</details>

**R4 (Week 1, Day 5).** Compute $(\sqrt3+i)^6$ using polar form.

<details markdown="1">
<summary>Solution</summary>

$\lvert\sqrt3+i\rvert=2$ and the angle is $\tfrac\pi6$. So $(\sqrt3+i)^6=2^6e^{i\pi}=-64$.

</details>

**R5 (Week 2, Day 4).** For $200\times200$ matrices $A$, $B$ and a vector $x$, count multiplications in $(AB)x$ and in $A(Bx)$. Which is cheaper, and by what factor?

<details markdown="1">
<summary>Solution</summary>

A matrix-matrix product $AB$ takes $200^3=8\,000\,000$ multiplications and then $(AB)x$ takes $200^2=40\,000$ more: $8\,040\,000$ in total. In $A(Bx)$ each of the two matrix-vector products takes $40\,000$, total $80\,000$. The second is cheaper by a factor of $\tfrac{8\,040\,000}{80\,000}=100.5$.

</details>

**R6 (Week 1, Day 1).** Using only natural logarithms, find $\log_2(3\cdot10^5)$. (This is the number of bits lost by a problem with condition number $3\cdot10^5$.)

<details markdown="1">
<summary>Solution</summary>

$\log_2y=\dfrac{\ln y}{\ln2}$. $\ln(3\cdot10^5)=\ln3+5\ln10\approx1.099+11.513=12.612$ and $\ln2\approx0.6931$, so $\log_2(3\cdot10^5)\approx18.19$ bits.

</details>

## Reflection

Write a few sentences for each.

1. Which of the four parts was slowest, and what was the first step at which you hesitated? Which check (perpendicularity, $A^\top e=0$, trace and determinant, sum of squares) did you actually run?
2. Pick one object of the week, a projection, a factorisation, an eigenvector or a singular vector. Explain in your own words what it is and what problem it solves, without using a formula.
3. Name one place where a mistake of the kind you made today would have gone unnoticed without a check, and say what the check would have shown.

## Teacher's notes

<details markdown="1">
<summary>Teacher's notes</summary>

**Marking.** Mark against the scheme and record, for each student, which parts are secure (at least $15$ of $20$ overall with no part below half). Mark the checks as carefully as the numbers: a student who gets (b) right but did not verify $A^\top e=0$ has been lucky. Note which step failed, not only which part, because the repair path names the day but the step names the misunderstanding.

**Common failures.** In (a), dividing by $\lVert a\rVert$ instead of $a^\top a$. In (b), a wrong top-left entry of $A^\top A$ or a $b$ that is not the vector of $y$ values. In (c), forgetting that triangular matrices show their eigenvalues on the diagonal and doing needless work, or sign errors in $A-\lambda I$. In (d), reporting $3$ and $-4$, or $9$ and $16$, as singular values, and naming $\sigma_1$ (or $\sigma_2$ misread as $\sigma_1$) as the error.

**Bridge and review.** The bridge problem is the real test of whether Weeks 1 and 2 are secure. If more than a third of the class cannot do (i), plan a short Week 1 revision on polar form before Week 16; if (ii) fails, revisit the four subspaces. The review questions are short; set them as homework if the checkpoint takes the whole session.

**If time is short.** Mark (a) to (d) in class and leave the review for Day 7.

</details>
