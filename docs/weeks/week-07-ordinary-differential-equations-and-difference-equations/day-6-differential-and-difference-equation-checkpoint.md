# Day 6: Differential and Difference Equation Checkpoint

**Purpose.** Show, on paper and without notes, that you can decide the stability of $x'=Ax$ and of $x_{k+1}=Bx_k$ from eigenvalues, find the step sizes for which Euler's method is stable, and rewrite a second-order equation as a first-order system. Week 11 reads gradient descent as a difference equation and Week 15 unrolls a recurrence into a convolution, so a gap found today is cheapest to repair today.

**Rules.** Closed notes and no new video. Work the four parts of the Task in about 60 minutes, then mark yourself against the scheme below (or have a teacher do it) in about 15 minutes. Show every step: a correct number with no working earns at most half the marks. Before you move on, run the check that belongs to each part (which test, real part or size; put a step $h$ back into the factor; compare the eigenvalues with the trace and determinant). The bridge problem and the cumulative review are done afterwards, with notes allowed.

**You need.** Everything from Days 1 to 5 of this week. For the bridge problem and the review: Week 1 (complex numbers), Week 2 (elimination), Week 3 (eigenvalues, matrix powers and singular values), Week 4 (Taylor series, error bounds and numerical integration), Week 5 (the Hessian) and Week 6 (log-sum-exp).

## The week on one page

Copy this onto a card.

**First order.** $x'=ax$, $x(0)=x_0$, has exactly one solution, $x_0e^{at}$. The time constant is $1/\lvert a\rvert$; the halving time is $\ln2/\lvert a\rvert$ when $a < 0$ and the doubling time is $\ln2/a$ when $a > 0$. With a constant push, $x'=ax+b$ with $a\neq0$, the solution is $x^*+(x_0-x^*)e^{at}$, where $x^*=-b/a$.

**Equilibria.** For $x'=f(x)$, with $f'$ continuous, an equilibrium has $f(x^*)=0$. It is stable if $f'(x^*) < 0$ and unstable if $f'(x^*) > 0$; if $f'(x^*)=0$ the test says nothing. A solution that is not constant only rises or only falls.

**Second order.** For $x''+bx'+cx=0$ solve $r^2+br+c=0$. Real different roots: $C_1e^{r_1t}+C_2e^{r_2t}$. One repeated root: $(C_1+C_2t)\,e^{rt}$. Roots $\alpha\pm i\beta$: $e^{\alpha t}(C_1\cos\beta t+C_2\sin\beta t)$. With $b,c > 0$ the motion is overdamped, critically damped or underdamped as $b^2$ is above, equal to or below $4c$.

**State form.** $u=(x,x')^\top$ obeys $u'=Mu$ with $M=\begin{pmatrix}0&1\\-c&-b\end{pmatrix}$, and the eigenvalues of $M$ are the characteristic roots.

**Systems.** With independent eigenvectors, $x(t)=\sum c_ie^{\lambda_it}v_i$ where $\sum c_iv_i=x_0$. For a complex pair take the real and imaginary parts of $e^{\lambda t}v$. A repeated eigenvalue of a $2\times2$ matrix gives $e^{\lambda t}\bigl(x_0+t(A-\lambda I)x_0\bigr)$.

**Trace and determinant.** $\lambda^2-\tau\lambda+\Delta=0$. $\Delta < 0$: saddle. $\Delta > 0$ and $\tau^2\ge4\Delta$: node. $\tau^2 < 4\Delta$: spiral, or centre when $\tau=0$. $\Delta=0$: a zero eigenvalue. A real $2\times2$ system is stable exactly when $\tau < 0$ and $\Delta > 0$.

**Matrix exponential.** $e^{At}=\sum_k t^kA^k/k!$, and $u=e^{At}u_0$ is the only solution of $u'=Au$, $u(0)=u_0$. If $A=S\Lambda S^{-1}$ then $e^{At}=Se^{\Lambda t}S^{-1}$. If $A=\lambda I+N$ with $N$ nilpotent, $e^{At}=e^{\lambda t}(I+Nt+\tfrac12N^2t^2+\dots)$, a sum that stops. Split $e^{(A+B)t}$ only when $AB=BA$. The eigenvalue with the largest real part dominates late on, yet a stable system can grow first.

**Difference equations.** $x_{k+1}=Ax_k$ gives $x_k=A^kx_0=\sum c_i\lambda_i^kv_i$ (the sum needs independent eigenvectors). For $x_{k+1}=px_k+qx_{k-1}$ solve $r^2-pr-q=0$. For $x_{k+1}=Ax_k+b$, with $1$ not an eigenvalue, $x^*=(I-A)^{-1}b$ and $x_k=x^*+A^k(x_0-x^*)$. Sampling $u'=Au$ every $h$ gives $x_{k+1}=e^{Ah}x_k$.

**Numerical methods.** Euler: $x_{n+1}=x_n+hf(x_n)$, order $1$. Heun: average the slopes at $x_n$ and at $x_n+hf(x_n)$, order $2$. RK4: four slopes with weights $1,2,2,1$ divided by $6$, order $4$. On $x'=\lambda x$ each multiplies by $R(z)$, $z=h\lambda$: $1+z$, then $1+z+\tfrac12z^2$, then $1+z+\tfrac12z^2+\tfrac16z^3+\tfrac1{24}z^4$. The step is stable when $\lvert R(h\lambda)\rvert < 1$. For Euler and real $\lambda < 0$ this is $0 < h < 2/\lvert\lambda\rvert$. On a pure rotation Euler grows for every $h$.

**The two tests.**

| | $x'=Ax$ | $x_{k+1}=Ax_k$ |
|---|---|---|
| Solution | $e^{At}x_0$ | $A^kx_0$ |
| Stable when every eigenvalue has | $\operatorname{Re}\lambda < 0$ | $\lvert\lambda\rvert < 1$ |

**How the pieces connect.** Day 1 solves one equation and stacks a second-order one into a system. Days 2 and 3 solve the system with eigenvalues and with $e^{At}$. Day 4 replaces time by steps, and Day 5 shows that a numerical method turns the first kind of equation into the second, with a multiplier that depends on your step.

## Today's work

<!-- plan:start -->
Closed notes. No new video. Repair path: if (a) fails, redo Day 2; (b), Day 4; (c), Day 5; (d), Day 1; then retry a different problem of the same type.

**Task.** (a) For $A=\begin{bmatrix}-2&0\\0&1\end{bmatrix}$ find the eigenvalues and state whether $x'=Ax$ is stable. (b) For $x_{k+1}=Bx_k$ with $B=\begin{bmatrix}0.5&0\\0&-1.2\end{bmatrix}$, is the system stable? Why? (c) Euler is applied to $x'=-10x$. For which $h$ is it stable? (d) Write $y''+4y=0$ as a first-order system and find its eigenvalues.

**Check.** (a) Eigenvalues $-2$ and $1$: unstable because of the positive one. (b) Unstable: $|-1.2|>1$ even though $0.5$ decays. (c) $|1-10h|<1$ gives $0<h<0.2$. (d) The matrix $\begin{bmatrix}0&1\\-4&0\end{bmatrix}$ has eigenvalues $\pm2i$, a pure oscillation of frequency $2$.

**Keep:** Corrected answers, with the failed step named.

---
<!-- plan:end -->

## Marking scheme and worked solutions

The Task is worth $20$ marks. A part is **secure** if you earn at least three quarters of its marks. A final answer without working earns at most half of a part.

| Part | Marks | Where the marks are |
|---|---|---|
| (a) eigenvalues of $A$ | 4 | both eigenvalues with a reason (2), the test named, real parts (1), the verdict with the growing direction (1) |
| (b) recurrence | 4 | both eigenvalues (1), their sizes (1), the test $\lvert\lambda\rvert < 1$ named (1), the verdict with an orbit that does not die (1) |
| (c) stable Euler step | 8 | the Euler step written out (1), the factor $1-10h$ (2), the condition $\lvert1-10h\rvert < 1$ (2), both ends of the range (2), what happens at $h=0.2$ (1) |
| (d) state form | 4 | $v=y'$ and the two first-order equations (1), the matrix (1), the eigenvalues (1), what they say about the motion (1) |

<details markdown="1">
<summary>Worked solution (a)</summary>

$\det(A-\lambda I)=(-2-\lambda)(1-\lambda)=0$, so $\lambda=-2$ and $\lambda=1$: a diagonal matrix shows its eigenvalues on the diagonal. The eigenvectors are $(1,0)^\top$ and $(0,1)^\top$, and the solutions are

$$x(t)=\begin{pmatrix}c_1e^{-2t}\\c_2e^{t}\end{pmatrix}.$$

The eigenvalue $1$ has positive real part, so every solution with $c_2\neq0$ grows without bound: the system is **unstable** (Theorem 7.30(i)). Cross-check: $\tau=-1$ and $\Delta=-2 < 0$, a saddle (Proposition 7.21). The trace is negative and the system is still unstable.

A small component in the bad direction is enough. From $x(0)=(1,\,0.001)^\top$, at $t=10$ the first entry is $e^{-20}\approx2.1\times10^{-9}$ and the second is $0.001\,e^{10}\approx22.0$.

</details>

<details markdown="1">
<summary>Worked solution (b)</summary>

$B$ is diagonal, so its eigenvalues are $0.5$ and $-1.2$, with sizes $0.5$ and $1.2$. A recurrence is stable only if every $\lvert\lambda\rvert < 1$ (Theorem 7.34(i)). Since $1.2 > 1$, the system is **unstable**. The solutions are

$$x_k=\begin{pmatrix}c_1\,0.5^k\\c_2\,(-1.2)^k\end{pmatrix}.$$

From $x_0=(0,1)^\top$ the second entry runs $1,\,-1.2,\,1.44,\,-1.728,\dots$: it changes sign at every step and grows. By $k=10$ it is about $6.19$, while $0.5^{10}\approx0.00098$.

Mark the reason, not only the verdict. The test for $x'=Bx$ would also answer "unstable", because $0.5 > 0$, but it blames the harmless eigenvalue and passes the harmful one.

</details>

<details markdown="1">
<summary>Worked solution (c)</summary>

One Euler step for $x'=-10x$ is

$$x_{n+1}=x_n+h\,(-10x_n)=(1-10h)\,x_n,\qquad x_n=(1-10h)^nx_0.$$

The values tend to $0$ exactly when $\lvert1-10h\rvert < 1$, that is $-1 < 1-10h < 1$, that is $0 < h < 0.2$ (Theorem 7.48). The endpoint is excluded: at $h=0.2$ the factor is $-1$, and the values alternate $x_0,-x_0,x_0,\dots$ for ever.

| $h$ | $0.05$ | $0.1$ | $0.15$ | $0.2$ | $0.25$ |
|---|---|---|---|---|---|
| Euler factor $1-10h$ | $0.5$ | $0$ | $-0.5$ | $-1$ | $-1.5$ |
| Exact factor $e^{-10h}$ | $0.607$ | $0.368$ | $0.223$ | $0.135$ | $0.082$ |

Stable does not mean accurate. At $h=0.1$ the computed value is $0$ after one step, while the true value is $x_0/e$.

The same test works for any $\lambda$. For a fixed $h$ the stable values satisfy $\lvert1+h\lambda\rvert < 1$: a disc with centre $-1/h$ and radius $1/h$. For $h=0.25$ the centre is $-4$ and the radius $4$. The rate $\lambda=-10$ of this part lies outside it, as it must, since $0.25 > 0.2$. Figure 7.11 marks four other rates. At $a=-3$ and $b=-6$ Euler is stable. At $c=-1+3i$ and $d=-1+5.2i$ it is not, although the exact solutions decay: $c$ needs $h < 0.2$ and $d$ needs $h < 0.0713$.

![The complex plane of lambda with the left half plane shaded and a smaller disc of radius four about minus four inside it. The points a and b lie inside the disc, and the points c and d lie in the left half plane but outside the disc](../../assets/figures/w07/d6-three-regions.svg)

*Figure 7.11. For $h=0.25$ Euler's method is stable when $\lambda$ lies inside the disc. All four points have negative real part, but only $a$ and $b$ lie in the disc.*

</details>

<details markdown="1">
<summary>Worked solution (d)</summary>

Put $v=y'$. Then $y'=v$ and $v'=y''=-4y$, so with $u=(y,v)^\top$

$$u'=Mu,\qquad M=\begin{pmatrix}0&1\\-4&0\end{pmatrix}.$$

$\det(M-\lambda I)=\lambda^2+4=0$, so $\lambda=\pm2i$. These are the roots of $r^2+4=0$, as Proposition 7.12 says. The solutions $y=C_1\cos2t+C_2\sin2t$ oscillate with angular frequency $2$ and period $\pi$. They neither grow nor decay: a centre, which is not stable in the sense of Definition 7.13.

Check: $4y^2+v^2$ is constant, because its derivative is $8yv+2v\,(-4y)=0$. Euler's method applied to this system grows for every $h > 0$, since $\lvert1\pm2ih\rvert=\sqrt{1+4h^2} > 1$.

</details>

## Repair paths

| Part | Day to redo | What to review |
|---|---|---|
| (a) eigenvalues of $A$ | Day 2 | Eigenpairs as solutions, the sign of the real part, the trace-determinant test |
| (b) recurrence | Day 4 | $x_k=A^kx_0$, the test on the size of $\lambda$, the two tests side by side |
| (c) stable Euler step | Day 5 | The multiplier $1+h\lambda$, both sides of the inequality, the endpoint |
| (d) state form | Day 1 | $v=x'$, the companion matrix, roots and eigenvalues |

After the repair, retry a different problem of the same type and mark it the same way: (a) $A=\begin{pmatrix}-3&2\\2&-1\end{pmatrix}$; (b) $B=\begin{pmatrix}0.9&1\\0&-0.7\end{pmatrix}$; (c) $x'=-25x$; (d) $y''+9y=0$.

<details markdown="1">
<summary>Answers to the retry problems</summary>

(a) $\Delta=-1 < 0$, a saddle with $\lambda=-2\pm\sqrt5$: unstable. (b) The eigenvalues $0.9$ and $-0.7$ are below $1$ in size: stable. (c) $\lvert1-25h\rvert < 1$ gives $0 < h < 0.08$. (d) $M=\begin{pmatrix}0&1\\-9&0\end{pmatrix}$ with $\lambda=\pm3i$: an oscillation that neither grows nor decays.

</details>

## Bridge problem

This problem needs Week 3 and Week 4 as well as this week. Notes are allowed. Let

$$A=\begin{pmatrix}-13&12\\12&-13\end{pmatrix},\qquad x'=Ax,\qquad x(0)=\begin{pmatrix}2\\0\end{pmatrix}.$$

1. Find the eigenvalues and orthonormal eigenvectors of $A$ (Week 3, Day 4) and solve the problem.
2. For which $h$ is Euler's method stable? Which eigenvalue sets the limit?
3. Take $h=0.1$. Write $x_n$ and compare $x_{10}$ with $x(1)$.
4. Take $h=0.05$ and compare $x_{20}$ with $x(1)$. Bound the error of one step along the slow eigenvector by the Taylor remainder (Week 4, Day 3), then bound the error at $t=1$.
5. Find the singular values and the condition number of $A$ (Week 3, Day 5). What does it tell you about the number of steps Euler needs?

<details markdown="1">
<summary>Solution</summary>

1. $\tau=-26$ and $\Delta=169-144=25$, so $\lambda^2+26\lambda+25=0$ and $\lambda=-1,-25$. The unit eigenvectors are $q_1=\tfrac1{\sqrt2}(1,1)^\top$ and $q_2=\tfrac1{\sqrt2}(1,-1)^\top$, perpendicular because $A$ is symmetric. Since $(2,0)^\top=(1,1)^\top+(1,-1)^\top$,
$$x(t)=e^{-t}\begin{pmatrix}1\\1\end{pmatrix}+e^{-25t}\begin{pmatrix}1\\-1\end{pmatrix}.$$
2. Every eigenvalue must satisfy $\lvert1+h\lambda\rvert < 1$ (Theorem 7.48(iv)). The rate $-1$ allows $h < 2$ and the rate $-25$ allows $h < 0.08$. So the range is $0 < h < 0.08$, set by the fast eigenvalue.
3. Euler's factors are $1-0.1=0.9$ and $1-2.5=-1.5$, so $x_n=0.9^n(1,1)^\top+(-1.5)^n(1,-1)^\top$. Then $0.9^{10}\approx0.3487$ and $(-1.5)^{10}\approx57.67$, giving $x_{10}\approx(58.01,\,-57.32)^\top$. The exact value is $x(1)\approx(0.3679,\,0.3679)^\top$. A part of the solution that should be invisible by now has taken over.
4. The factors are $0.95$ and $-0.25$. Since $0.25^{20}$ is below $10^{-12}$, both entries of $x_{20}$ are $0.95^{20}\approx0.3585$, an error of about $0.0094$. The coefficient $y$ of $(1,1)^\top$ obeys $y'=-y$, $y(0)=1$. One step that starts on the exact solution misses by $e^{-h}-(1-h)=\tfrac12h^2e^{-c}$ times the current value, with $0 < c < h$, so by at most $\tfrac12h^2=0.00125$ times that value. Corollary 7.45(i), with $L=1$ and $M=1$, bounds the error at $t=1$ by $\tfrac h2(e-1)\approx0.043$. Here you can do better: the factor $0.95$ is below $1$, so earlier errors shrink, and $20\cdot0.00125=0.025$ is also a bound.
5. For a symmetric matrix the singular values are the sizes of the eigenvalues, $25$ and $1$, so $\kappa(A)=25$. The largest one limits the step to $h < 2/25$, and the smallest one sets the time the solution takes to die, here a time constant of $1$. So Euler needs more than $12.5$ steps for each time constant of the slow part, at every time, even after the fast part has vanished from the true solution. A large condition number makes a slow computation.

</details>

## Cumulative review

Questions from Weeks 1 to 6. Work them with notes if you need to.

**R1 (Week 1, Day 5: Complex Numbers).** Find the modulus and argument of $\mu=0.6+0.8i$. What does a mode with this multiplier do in $x_{k+1}=Ax_k$?

<details markdown="1">
<summary>Solution</summary>

$\lvert\mu\rvert=\sqrt{0.36+0.64}=1$ and $\theta=\arctan(4/3)\approx0.927$ radians. So $\mu^k=\cos k\theta+i\sin k\theta$ stays on the unit circle: the mode turns by $\theta$ at each step and neither grows nor dies. A real system with this multiplier is not stable.

</details>

**R2 (Week 2, Day 3: Gaussian Elimination and Pivots).** Write $x_0=(5,10)^\top$ as $c_1(2,1)^\top+c_2(1,3)^\top$ by elimination.

<details markdown="1">
<summary>Solution</summary>

The system is $2c_1+c_2=5$, $c_1+3c_2=10$. Subtract half of the first equation from the second: $\tfrac52c_2=\tfrac{15}2$, so $c_2=3$ and then $c_1=1$. This is the step that fits a start to eigenvectors.

</details>

**R3 (Week 3, Day 4: Eigenvalues, Rotation, and Powers).** Compute $A^5(1,0)^\top$ for $A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$ without multiplying matrices.

<details markdown="1">
<summary>Solution</summary>

The eigenvalues are $3$ and $1$, with eigenvectors $(1,1)^\top$ and $(1,-1)^\top$, and $(1,0)^\top=\tfrac12(1,1)^\top+\tfrac12(1,-1)^\top$. So $A^5(1,0)^\top=\tfrac{243}2(1,1)^\top+\tfrac12(1,-1)^\top=(122,121)^\top$.

</details>

**R4 (Week 4, Day 3: Taylor Remainder and Error Bounds).** The exact step of $x'=-x$ with $h=0.5$ multiplies by $e^{-0.5}$. Estimate it with the Taylor polynomial of degree $3$ and bound the error.

<details markdown="1">
<summary>Solution</summary>

$1-0.5+\tfrac12(0.25)-\tfrac16(0.125)=\tfrac{29}{48}\approx0.60417$. The remainder is $e^c(0.5)^4/24$ with $c$ between $-0.5$ and $0$, so it is at most $\tfrac1{384}\approx0.0026$. The actual error is about $0.0024$.

</details>

**R5 (Week 4, Day 4: Numerical Integration).** Take two Heun steps with $h=0.5$ for $x'=t^2$, $x(0)=0$, using the slope at the matching time. Which rule have you applied, and how large is the error at $t=1$?

<details markdown="1">
<summary>Solution</summary>

The first step is $\tfrac{0.5}2(0+0.25)=0.0625$ and the second adds $\tfrac{0.5}2(0.25+1)=0.3125$, so $x_2=0.375$. This is the trapezoid rule with two panels. The exact value is $\tfrac13$, so the error is $\tfrac1{24}\approx0.042$.

</details>

**R6 (Week 5, Day 3: The Hessian, Second-Order Taylor, and Least Squares).** For $f(x)=x_1^2+x_1x_2+x_2^2$ show that the origin is a minimum. Is the flow $x'=-\nabla f(x)$ stable, and for which $h$ is Euler's method stable on it?

<details markdown="1">
<summary>Solution</summary>

The Hessian is $H=\begin{pmatrix}2&1\\1&2\end{pmatrix}$, with eigenvalues $1$ and $3$, both positive: a minimum. Since $\nabla f(x)=Hx$, the flow is $x'=-Hx$, with eigenvalues $-1$ and $-3$: stable. Euler gives $x_{n+1}=(I-hH)x_n$, stable when $\lvert1-h\rvert < 1$ and $\lvert1-3h\rvert < 1$, that is $0 < h < \tfrac23$. This is gradient descent with step size $h$.

</details>

**R7 (Week 6, Day 5: Stable Softmax, Streaming Softmax, Quantization, and the Straight-Through Estimator).** Two growing modes have reached $e^{800}$ and $e^{802}$, too large for double precision. Compute $\ln\bigl(e^{800}+e^{802}\bigr)$.

<details markdown="1">
<summary>Solution</summary>

Shift by the maximum: $802+\ln\bigl(e^{-2}+1\bigr)\approx802.1269$. Neither exponential is formed.

</details>

## Reflection

Write a few sentences for each.

1. Which of the four parts was slowest, and what was the first step at which you hesitated? Which check did you actually run?
2. Explain without formulas why the same eigenvalue can be safe for a differential equation and unsafe for a recurrence.
3. Name one mistake you could have made today that gives the right verdict for a wrong reason, and say how you would still catch it.

## Teacher's notes

<details markdown="1">
<summary>Teacher's notes</summary>

**Marking.** Mark against the scheme and record which parts are secure for each student. To pass, a student needs at least $15$ of the $20$ marks and no part below half. Read the reasons: in (b) the wrong test reaches the right verdict, and in (a) a student who only looks at the trace reaches the wrong one.

**Common failures.** In (a), answering "stable" because $\tau < 0$. In (b), testing the sign of $\lambda$ instead of its size. In (c), giving $h < 0.1$ (the range where the factor stays positive), including $h=0.2$, or writing the factor as $1+10h$. In (d), writing the companion matrix with $+4$, or calling a pure oscillation stable.

**Bridge and review.** The bridge problem shows why the fastest eigenvalue sets the step. If more than a third of the class cannot do steps 1 and 2, go back over Day 5, section 3. R6 is worth doing aloud, because Week 11 starts from it.

**If time is short.** Mark (a) to (d) in class and set the bridge problem and the review as homework.

</details>
