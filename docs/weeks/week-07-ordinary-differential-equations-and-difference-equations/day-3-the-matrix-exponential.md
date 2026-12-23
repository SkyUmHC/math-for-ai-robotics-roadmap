# Day 3: The Matrix Exponential

**Today's question.** The equation $u'=au$ is solved by $e^{at}u(0)$: is there an $e^{At}$ for a matrix that solves $u'=Au$ in the same way, and how do you compute it?

**By the end of today you can:**

- define $e^{At}$ by its series and show that $u(t)=e^{At}u(0)$ is the only solution of $u'=Au$;
- compute $e^{At}$ and $e^{At}u(0)$ by eigenvectors, as $Se^{\Lambda t}S^{-1}$;
- compute $e^{At}$ from the series when $A$ has a nilpotent part, including a repeated eigenvalue with one eigenvector;
- decide stability from the real parts of the eigenvalues and say which eigenvalue dominates late times.

**You need.** The equation $x'=ax$ (Day 1) and the eigenvector solutions and repeated eigenvalues of Day 2. Diagonalisation $A=S\Lambda S^{-1}$ (Week 3, Day 4), the Cauchy-Schwarz inequality (Week 3, Day 1) and the Frobenius norm (Week 3, Day 5). The series of $e^x$, $\sin x$ and $\cos x$ and term-by-term differentiation of a power series (Week 4, Days 2 and 3).

## Study notes

### 1. An exponential of a matrix

Week 4 writes $e^{at}$ as the series $1+at+(at)^2/2!+\cdots$. The right side uses only powers, multiples and sums, and all three make sense for a square matrix.

> **Definition 7.22 (Matrix exponential).** For a square matrix $A$ with real or complex entries and a number $t$,
>
> $$e^{At}=I+At+\frac{(At)^2}{2!}+\frac{(At)^3}{3!}+\cdots=\sum_{k=0}^{\infty}\frac{t^k}{k!}A^k,$$
>
> the sum being taken entry by entry.

> **Proposition 7.23 (The series converges).** For every square matrix $A$ and every $t$, each entry of the series converges absolutely.

*Proof.* Let $\lVert M\rVert_F$ be the Frobenius norm. Entry $(i,j)$ of $MN$ is $\sum_km_{ik}n_{kj}$, so by the Cauchy-Schwarz inequality $\lvert(MN)_{ij}\rvert^2\le\bigl(\sum_k\lvert m_{ik}\rvert^2\bigr)\bigl(\sum_k\lvert n_{kj}\rvert^2\bigr)$. Adding over $i$ and $j$ gives $\lVert MN\rVert_F\le\lVert M\rVert_F\lVert N\rVert_F$. Hence $\lVert A^k\rVert_F\le\lVert A\rVert_F^k$ for $k\ge1$, and each entry of $t^kA^k/k!$ has size at most $(\lvert t\rvert\,\lVert A\rVert_F)^k/k!$. These numbers add up to $e^{\lvert t\rvert\,\lVert A\rVert_F}$, so each entry of the series converges absolutely by comparison. $\square$

For a diagonal matrix the powers stay diagonal, so $e^{At}=\operatorname{diag}(e^{a_1t},\dots,e^{a_nt})$. For other matrices $e^{At}$ is **not** the matrix of the exponentials of the entries.

### 2. It solves the system, and nothing else does

> **Theorem 7.24 (Derivative of the exponential).** For every square matrix $A$, $e^{A\cdot0}=I$ and
>
> $$\frac{d}{dt}e^{At}=Ae^{At}=e^{At}A.$$

*Proof.* At $t=0$ only the first term survives. Each entry is a power series in $t$ that converges for every $t$ (Proposition 7.23), so it may be differentiated term by term (Week 4, Day 2, where this is stated without proof; apply it to real and imaginary parts). The derivative of $t^kA^k/k!$ is $t^{k-1}A^k/(k-1)!$, so
$$\frac{d}{dt}e^{At}=\sum_{k=1}^{\infty}\frac{t^{k-1}}{(k-1)!}A^k=A\sum_{j=0}^{\infty}\frac{t^j}{j!}A^j=Ae^{At}.$$
Taking the factor $A$ out on the right instead gives $e^{At}A$. $\square$

> **Theorem 7.25 (The solution of $u'=Au$).** For every square matrix $A$ and every vector $u_0$, the problem $u'=Au$, $u(0)=u_0$, has exactly one solution, $u(t)=e^{At}u_0$.

*Proof.* Existence: Theorem 7.24 gives $(e^{At}u_0)'=Ae^{At}u_0$, and $e^{A\cdot0}u_0=u_0$. Uniqueness: first put $F(t)=e^{At}e^{-At}$. Then $F'=Ae^{At}e^{-At}-e^{At}Ae^{-At}=0$, because $e^{At}A=Ae^{At}$. So $F(t)=F(0)=I$, and the two factors may also be taken in the other order (replace $A$ by $-A$). Now let $u$ be any solution and put $w=e^{-At}u$. By the product rule
$$w'=-e^{-At}Au+e^{-At}u'=-e^{-At}Au+e^{-At}Au=0.$$
So $w=w(0)=u_0$, and $u=e^{At}e^{-At}u=e^{At}w=e^{At}u_0$. $\square$

This is Theorem 7.3 with a matrix in the exponent. Column $j$ of $e^{At}$ is the solution that starts at the $j$-th standard basis vector.

> **Corollary 7.26 (Rules for $e^{At}$).** For square matrices of one size and all times $s,t$:
>
> (i) $e^{At}$ is invertible, with inverse $e^{-At}$;
>
> (ii) $e^{A(s+t)}=e^{As}e^{At}$;
>
> (iii) if $AB=BA$, then $e^{(A+B)t}=e^{At}e^{Bt}$.

*Proof.* (i) was shown inside the proof of Theorem 7.25. (ii) As functions of $t$, both $e^{A(s+t)}$ and $e^{At}e^{As}$ satisfy $X'=AX$ with $X(0)=e^{As}$, so by Theorem 7.25, column by column, they are equal. The left side is symmetric in $s$ and $t$, so the factors may be swapped. (iii) $B$ commutes with every power of $A$, so $e^{At}B=Be^{At}$. Then $G=e^{At}e^{Bt}$ has $G'=Ae^{At}e^{Bt}+e^{At}Be^{Bt}=(A+B)\,G$ and $G(0)=I$, so $G=e^{(A+B)t}$ by Theorem 7.25. $\square$

The condition in (iii) matters. Take $A=\begin{pmatrix}1&1\\0&0\end{pmatrix}$ and $B=\begin{pmatrix}0&0\\1&1\end{pmatrix}$. Each satisfies $M^2=M$, so its series gives $e^M=I+(e-1)M$. Their sum satisfies $(A+B)^2=2(A+B)$, so $e^{A+B}=I+\tfrac12(e^2-1)(A+B)$. The results differ:
$$e^{A+B}=\frac12\begin{pmatrix}e^2+1&e^2-1\\e^2-1&e^2+1\end{pmatrix},\qquad e^Ae^B=\begin{pmatrix}e^2-e+1&e^2-e\\e-1&e\end{pmatrix}.$$
The first is symmetric and the second is not.

### 3. Diagonalisable matrices

> **Theorem 7.27 (Exponential of a diagonalisable matrix).** If $A=S\Lambda S^{-1}$ with $\Lambda=\operatorname{diag}(\lambda_1,\dots,\lambda_n)$, then
>
> $$e^{At}=Se^{\Lambda t}S^{-1},\qquad e^{\Lambda t}=\operatorname{diag}(e^{\lambda_1t},\dots,e^{\lambda_nt}).$$

*Proof.* $A^k=S\Lambda^kS^{-1}$ (Week 3, Day 4), so each partial sum of the series of $e^{At}$ is $S$ times the partial sum for $\Lambda$ times $S^{-1}$; let the number of terms grow. Since $\Lambda^k=\operatorname{diag}(\lambda_1^k,\dots,\lambda_n^k)$, the matrix $e^{\Lambda t}$ is diagonal with entries $f(t)=\sum_k(\lambda_it)^k/k!$. Differentiating term by term, $f'=\lambda_if$ and $f(0)=1$, so $f=e^{\lambda_it}$ by Theorem 7.3, also for complex $\lambda_i$. $\square$

Read $e^{At}u_0=Se^{\Lambda t}S^{-1}u_0$ from right to left: find the coefficients $c=S^{-1}u_0$, multiply each by $e^{\lambda_it}$, and add up the eigenvectors. That is Theorem 7.14 again. To find $u(t)$ you solve $Sc=u_0$; you need the whole matrix $e^{At}$ only if it is asked for or if you have many starts.

**Worked example 1.** Take $A=\begin{pmatrix}-6&4\\-3&1\end{pmatrix}$ and $u_0=(2,1)^\top$.

1. $\operatorname{tr}A=-5$ and $\det A=-6+12=6$, so $\lambda^2+5\lambda+6=(\lambda+2)(\lambda+3)$.
2. For $-2$: $A+2I=\begin{pmatrix}-4&4\\-3&3\end{pmatrix}$, so $v_1=(1,1)^\top$. For $-3$: $A+3I=\begin{pmatrix}-3&4\\-3&4\end{pmatrix}$, so $v_2=(4,3)^\top$.
3. $S=\begin{pmatrix}1&4\\1&3\end{pmatrix}$ has determinant $-1$ and $S^{-1}=\begin{pmatrix}-3&4\\1&-1\end{pmatrix}$, so $c=S^{-1}u_0=(-2,1)^\top$.

$$u(t)=-2e^{-2t}\begin{pmatrix}1\\1\end{pmatrix}+e^{-3t}\begin{pmatrix}4\\3\end{pmatrix}.$$
The whole matrix is
$$e^{At}=S\begin{pmatrix}e^{-2t}&0\\0&e^{-3t}\end{pmatrix}S^{-1}=\begin{pmatrix}-3e^{-2t}+4e^{-3t}&4e^{-2t}-4e^{-3t}\\-3e^{-2t}+3e^{-3t}&4e^{-2t}-3e^{-3t}\end{pmatrix}.$$
Checks: at $t=0$ the matrix is $I$; $u'(0)=4(1,1)^\top-3(4,3)^\top=(-8,-5)^\top$ equals $Au_0=(-12+4,\,-6+1)^\top$. This last check is cheap and catches most slips.

**Worked example 2 (turning and shrinking).** Take $A=\begin{pmatrix}-2&-3\\3&-2\end{pmatrix}=-2I+K$ with $K=\begin{pmatrix}0&-3\\3&0\end{pmatrix}$. Since $K^2=-9I$, the even powers of $K$ are multiples of $I$ and the odd powers are multiples of $K$, so the series splits into two:
$$e^{Kt}=\Bigl(1-\frac{(3t)^2}{2!}+\cdots\Bigr)I+\Bigl(3t-\frac{(3t)^3}{3!}+\cdots\Bigr)\frac K3=(\cos3t)\,I+\frac{\sin3t}{3}\,K.$$
Because $-2I$ commutes with $K$, Corollary 7.26(iii) gives
$$e^{At}=e^{-2t}\begin{pmatrix}\cos3t&-\sin3t\\\sin3t&\cos3t\end{pmatrix}:$$
a rotation through the angle $3t$, shrunk by $e^{-2t}$. The eigenvalues are $-2\pm3i$, so the real part is the decay rate and the imaginary part is the rate of turning, as on Day 2.

### 4. When there are not enough eigenvectors

> **Definition 7.28 (Defective matrix, nilpotent matrix).** A square matrix is *defective* if it is not diagonalisable, that is, if it has no basis of eigenvectors. A square matrix $N$ is *nilpotent* if $N^m=0$ for some positive integer $m$.

> **Proposition 7.29 (Exponential with a nilpotent part).** (i) If $N^m=0$, the series stops:
>
> $$e^{Nt}=I+Nt+\frac{N^2t^2}{2!}+\dots+\frac{N^{m-1}t^{m-1}}{(m-1)!}.$$
>
> (ii) If $A=\lambda I+N$ with $N$ nilpotent, then $e^{At}=e^{\lambda t}e^{Nt}$.

*Proof.* (i) Every term with $k\ge m$ contains the factor $N^m=0$. (ii) The matrix $\lambda I$ commutes with $N$, and the series gives $e^{\lambda It}=e^{\lambda t}I$. Apply Corollary 7.26(iii). $\square$

This is where powers of $t$ come from. A $2\times2$ matrix with a repeated eigenvalue $\lambda$ has $N=A-\lambda I$ with $N^2=0$ (Proposition 7.18), so $e^{At}=e^{\lambda t}\bigl(I+t\,(A-\lambda I)\bigr)$. If $A\neq\lambda I$, it is defective.

**Worked example 3 (a defective matrix).** $A=\begin{pmatrix}-5&4\\-1&-1\end{pmatrix}$ has trace $-6$ and determinant $9$, so $\lambda=-3$ twice. Then $N=A+3I=\begin{pmatrix}-2&4\\-1&2\end{pmatrix}$, and $N^2=0$. The only eigenvector direction is $(2,1)^\top$. Hence
$$e^{At}=e^{-3t}\begin{pmatrix}1-2t&4t\\-t&1+2t\end{pmatrix},$$
and from $u_0=(0,1)^\top$ the solution is $u=e^{-3t}(4t,\;1+2t)^\top$. Check: $u'(0)=(4,\,-1)^\top=Au_0$. The factor $t$ lifts the first component from $0$ to a peak at $t=\tfrac13$ before $e^{-3t}$ wins.

**Worked example 4 (three by three).** For $N=\begin{pmatrix}0&2&1\\0&0&3\\0&0&0\end{pmatrix}$, $N^2$ has a single nonzero entry, a $6$ in the top right corner, and $N^3=0$. So
$$e^{Nt}=I+Nt+\tfrac12N^2t^2=\begin{pmatrix}1&2t&t+3t^2\\0&1&3t\\0&0&1\end{pmatrix}.$$

### 5. Stability

> **Theorem 7.30 (Stability of $u'=Au$).** Let $A$ be a real square matrix.
>
> (i) If the system is stable, every eigenvalue of $A$ has negative real part.
>
> (ii) If every eigenvalue has negative real part and $A$ is diagonalisable or $2\times2$, the system is stable.
>
> (iii) The conclusion of (ii) holds for every square matrix.

*Proof.* (i) is the last step of the proof of Theorem 7.19, which does not use the size of $A$: an eigenvalue with $\operatorname{Re}\lambda\ge0$ gives a real solution that does not tend to $0$. (ii) For diagonalisable $A$ every solution is a sum of terms $c_ie^{\lambda_it}v_i$ (Theorem 7.14), of length $\lvert c_i\rvert e^{(\operatorname{Re}\lambda_i)t}\lVert v_i\rVert\to0$. The $2\times2$ case is Theorem 7.19. $\square$

Part (iii), for defective matrices of size $3$ or more, is stated without proof. It needs the Jordan form, which is beyond this course, and this week's resources do not prove it. The idea is that the extra factors are powers of $t$, and a decaying exponential beats every power.

> **Proposition 7.31 (The slowest mode dominates).** Let $A$ be diagonalisable with eigenvectors $v_i$ and eigenvalues $\lambda_i$, where $\lambda_1$ is real and $\operatorname{Re}\lambda_i<\lambda_1$ for every $i\ge2$. For $u(t)=\sum_ic_ie^{\lambda_it}v_i$,
>
> $$e^{-\lambda_1t}u(t)\to c_1v_1\qquad\text{as }t\to\infty.$$

*Proof.* $e^{-\lambda_1t}u=c_1v_1+\sum_{i\ge2}c_ie^{(\lambda_i-\lambda_1)t}v_i$, and $\lvert e^{(\lambda_i-\lambda_1)t}\rvert=e^{(\operatorname{Re}\lambda_i-\lambda_1)t}\to0$. $\square$

So when $c_1\neq0$, the late solution is close to $c_1e^{\lambda_1t}v_1$: the eigenvalue with the largest real part sets the rate, and its eigenvector the direction. In Worked example 1, $e^{2t}u(t)\to-2\,(1,1)^\top$.

**Stability is about late times.** Before then the length can grow. The matrix $\begin{pmatrix}-1&10\\0&-3\end{pmatrix}$ has eigenvalues $-1$ and $-3$, yet from $(0,1)^\top$ its solution is $\bigl(5(e^{-t}-e^{-3t}),\,e^{-3t}\bigr)^\top$, whose first component rises to about $1.92$ at $t=\tfrac12\ln3$ before it dies (Figure 7.5).

![Left: the length of the solution against time for two matrices with the same eigenvalues; one curve rises to about two before decaying and the other only decays. Right: the two paths in the plane, one bulging far to the right before it returns to the origin and the other a straight segment down to it](../../assets/figures/w07/d3-transient.svg)

*Figure 7.5. Two stable systems with eigenvalues $-1$ and $-3$, both started at $(0,1)^\top$. With the large off-diagonal entry the length grows before it decays. The dotted line marks $t=\tfrac12\ln3$, where the first component peaks.*

### 6. Check it by computer

```python
import numpy as np

A, t = np.array([[-6.0, 4.0], [-3.0, 1.0]]), 0.5
term, total = np.eye(2), np.eye(2)
for k in range(1, 30):                     # partial sum of the series
    term = term @ A * t / k
    total = total + term
lam, S = np.linalg.eig(A)
formula = S @ np.diag(np.exp(lam * t)) @ np.linalg.inv(S)
print(total)
print(np.allclose(total, formula))         # True
```

Adding the series is fine for this small case. For a large $At$ the terms grow before they shrink and rounding errors build up (Week 4, Day 5), so libraries use other methods.

## Today's work

<!-- plan:start -->
**Watch:** W07V7. **Read:** W07R6 and the 18.03SC "Exponential Matrix" notes. Practice: 18.06SC lecture 23 problems and solutions.

**Task.** (a) For $A=\begin{bmatrix}0&1\\-2&-3\end{bmatrix}$ and $u(0)=(1,0)^\top$ find $u(t)=e^{At}u(0)$ by eigenvectors. (b) Verify $u'(0)=Au(0)$. (c) What is $\lim_{t\to\infty}u(t)$, and which eigenvalue dominates the late behaviour? (d) For the nilpotent $N=\begin{bmatrix}0&1\\0&0\end{bmatrix}$ compute $e^{Nt}$ from the series.

**Check.** (a) The eigenvectors are $(1,-1)^\top$ for $-1$ and $(1,-2)^\top$ for $-2$; writing $u(0)=2(1,-1)^\top-(1,-2)^\top$ gives $u(t)=\big(2e^{-t}-e^{-2t},\;-2e^{-t}+2e^{-2t}\big)^\top$. (b) $u'(0)=(0,-2)^\top=Au(0)$. (c) The limit is $0$; the slower decay $e^{-t}$ (eigenvalue $-1$) dominates. (d) $N^2=0$, so $e^{Nt}=I+Nt=\begin{bmatrix}1&t\\0&1\end{bmatrix}$.

**Keep:** The closed form, the check, and the stability statement "all eigenvalues have negative real part".
<!-- plan:end -->


## Practice with solutions

Work each problem on paper before opening the solution.

**A1 (routine).** For $A=\operatorname{diag}(-4,\tfrac12)$ and $u(0)=(3,2)^\top$ write down $e^{At}$ and $u(t)$. Is the system stable?

<details markdown="1">

<summary>Solution</summary>

$e^{At}=\operatorname{diag}(e^{-4t},e^{t/2})$ and $u=(3e^{-4t},\,2e^{t/2})^\top$. It is not stable: the eigenvalue $\tfrac12$ is positive, and the second component grows without bound.

</details>

**A2 (routine).** Compute $e^{Nt}$ from the series for $N=\begin{pmatrix}0&0&0\\4&0&0\\3&2&0\end{pmatrix}$.

<details markdown="1">

<summary>Solution</summary>

$N^2$ has a single nonzero entry, an $8$ in the bottom left corner, and $N^3=0$. So
$$e^{Nt}=I+Nt+\tfrac12N^2t^2=\begin{pmatrix}1&0&0\\4t&1&0\\3t+4t^2&2t&1\end{pmatrix}.$$
Check: the derivative at $t=0$ is $N$.

</details>

**B1 (standard).** For $A=\begin{pmatrix}1&-4\\2&-5\end{pmatrix}$ find $e^{At}$, then $u(t)$ from $u(0)=(3,1)^\top$. Which mode dominates at late times?

<details markdown="1">

<summary>Solution</summary>

$\tau=-4$ and $\Delta=-5+8=3$, so $\lambda=-1,-3$, with $v=(2,1)^\top$ and $(1,1)^\top$. Then $S=\begin{pmatrix}2&1\\1&1\end{pmatrix}$, $S^{-1}=\begin{pmatrix}1&-1\\-1&2\end{pmatrix}$ and
$$e^{At}=\begin{pmatrix}2e^{-t}-e^{-3t}&-2e^{-t}+2e^{-3t}\\e^{-t}-e^{-3t}&-e^{-t}+2e^{-3t}\end{pmatrix}.$$
Here $c=S^{-1}u(0)=(2,-1)^\top$, so $u=2e^{-t}(2,1)^\top-e^{-3t}(1,1)^\top=(4e^{-t}-e^{-3t},\;2e^{-t}-e^{-3t})^\top$. Check: $u'(0)=(-1,1)^\top=Au(0)$. The mode $e^{-t}$ along $(2,1)^\top$ dominates.

</details>

**C1 (stretch).** Show that $A=\begin{pmatrix}-4&1\\-1&-2\end{pmatrix}$ is defective, find $e^{At}$, and solve from $u(0)=(1,3)^\top$. Why does the factor $t$ not spoil stability?

<details markdown="1">

<summary>Solution</summary>

$\tau=-6$, $\Delta=9$, so $\lambda=-3$ twice. $N=A+3I=\begin{pmatrix}-1&1\\-1&1\end{pmatrix}$ has $N^2=0$, and $Nv=0$ only for multiples of $(1,1)^\top$, so there is one eigenvector direction. Then
$$e^{At}=e^{-3t}\begin{pmatrix}1-t&t\\-t&1+t\end{pmatrix},\qquad u=e^{-3t}\begin{pmatrix}1+2t\\3+2t\end{pmatrix}.$$
Check: $u'(0)=(-1,-7)^\top=Au(0)$. Both components tend to $0$ because $te^{-3t}\to0$: the exponential beats the power.

</details>

**D1 (find the error).** A student writes $e^{At}=\begin{pmatrix}e^{-t}&1\\e^{2t}&e^{-t}\end{pmatrix}$ for $A=\begin{pmatrix}-1&0\\2&-1\end{pmatrix}$. Find the error and the correct matrix.

<details markdown="1">

<summary>Solution</summary>

The student exponentiated the entries. At $t=0$ their matrix has every entry $1$, but $e^{A\cdot0}=I$. Write $A=-I+N$ with $N=\begin{pmatrix}0&0\\2&0\end{pmatrix}$ and $N^2=0$. By Proposition 7.29, $e^{At}=e^{-t}\begin{pmatrix}1&0\\2t&1\end{pmatrix}$.

</details>

**E1 (transfer: two rooms).** Two rooms lose heat outdoors and exchange heat with each other. Their temperatures above the outdoor value obey $x_1'=-3x_1+x_2$, $x_2'=x_1-3x_2$. Solve from $(4,0)^\top$ and compare the sum and the difference.

<details markdown="1">

<summary>Solution</summary>

$\tau=-6$ and $\Delta=8$ give $\lambda=-2$ with $(1,1)^\top$ and $\lambda=-4$ with $(1,-1)^\top$. The start is $2(1,1)^\top+2(1,-1)^\top$, so $x=2e^{-2t}(1,1)^\top+2e^{-4t}(1,-1)^\top$. The sum is $4e^{-2t}$ and the difference is $4e^{-4t}$: the rooms even out faster than they cool.

</details>

## Common mistakes

- **Exponentiating entry by entry.** Put $t=0$: you must get $I$. Off the diagonal of a diagonal matrix the answer is $0$, not $e^0$.
- **Using $e^{(A+B)t}=e^{At}e^{Bt}$ for matrices that do not commute.** Compute $AB$ and $BA$ before you split.
- **Multiplying in the order $S^{-1}e^{\Lambda t}S$.** Both orders give $I$ at $t=0$, so test the derivative: $u'(0)$ must equal $Au(0)$.
- **Assuming two eigenvectors exist for a repeated eigenvalue.** If $A-\lambda I\neq0$ there is only one direction, and the solution contains $te^{\lambda t}$.
- **Calling eigenvalues $0$ or $\pm i\beta$ stable.** Stability here needs every real part strictly negative.

## Why it matters

A linear model $x'=Ax$ read every $\Delta t$ seconds advances by exactly $e^{A\Delta t}$, which is how a controller or a state estimator steps such a model forward (Ctrl, Rob), and it is the exact answer against which a simulator's step rule can be tested (Sim). State-space layers describe a hidden state by a linear differential equation and turn it into a step of this kind (Inf). The transient example matters in practice: a loop with safe eigenvalues can still swing far before it settles (Ctrl).

## Self-test

1. What is $e^{At}$ at $t=0$, and what is its derivative there?
2. If $Av=\lambda v$, what is $e^{At}v$?
3. If $N^2=0$, what is $e^{Nt}$?
4. A real matrix has eigenvalues $-0.1$ and $-5\pm20i$ and three independent eigenvectors. Is the system stable, and which part dominates late on?
5. Why is $e^{At}$ always invertible?

<details markdown="1">

<summary>Answers</summary>

1. $I$, and $A$.
2. $e^{\lambda t}v$, because every term of the series acts on $v$ by a power of $\lambda$.
3. $I+Nt$.
4. Stable, since all real parts are negative. The mode of $-0.1$ dies slowest and dominates; the oscillating pair is gone much earlier.
5. $e^{-At}$ is its inverse (Corollary 7.26).

</details>

## Teacher's notes

<details markdown="1">

<summary>Teacher's notes</summary>

**Emphasise.** One formula, $u=e^{At}u(0)$, covers every case, and there are two ways to compute it: eigenvectors when there are enough, the stopping series when there is a nilpotent part. Say that $e^{At}$ is defined by a series and computed by structure.

**Board plan (about 30 minutes).** Write the scalar series, then replace $a$ by $A$. Differentiate term by term for Theorem 7.24. Prove uniqueness with $w=e^{-At}u$: it is the Day 1 proof with a matrix. Then do Worked example 1 up to $u(t)$, and Worked example 3 to show the factor $t$.

**Ask.** What is $e^{At}$ applied to an eigenvector? Which column of $e^{At}$ is the solution from $(1,0)^\top$? Can a stable system have a solution whose length grows at first?

**Spot the misconception.** Students who exponentiate entries, and students who multiply $S$ and $S^{-1}$ in the wrong order. Ask for the check at $t=0$ and then the check on $u'(0)$.

**If time is short.** State Proposition 7.23 and Theorem 7.24 without proof. Keep Theorem 7.25, Theorem 7.27, the nilpotent series and the stability statement. Leave Worked examples 2 and 4 and the transient to reading.

</details>

## Go further

- Show that $\det e^{At}=e^{(\operatorname{tr}A)\,t}$ when $A$ is diagonalisable.
- For $A=\begin{pmatrix}0&1\\1&0\end{pmatrix}$ use the series to show that $e^{At}=(\cosh t)\,I+(\sinh t)\,A$.
- The alternative source W07A1 lists a video on the matrix exponential.
