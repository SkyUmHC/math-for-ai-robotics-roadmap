# Day 6: Optimization Checkpoint

**Purpose.** Show, on paper and without notes, that you can take a gradient step on a least-squares loss, update parameters from the average of sample gradients, find a constrained minimum with a multiplier and apply soft-thresholding. Week 12 returns to least squares, one measurement at a time, so a gap found today is cheapest to repair today.

**Rules.** Closed notes and no new video. Work the four parts of the Task in about 45 minutes, then mark yourself against the scheme below (or have a teacher do it) in about 15 minutes. Show every step: a correct number with no working earns at most half the marks. Before you move on, run the check that belongs to each part (did the loss fall; does the average lie between the sample gradients; does the point satisfy the constraint; does each thresholded value keep its sign or become zero). The bridge problem and the cumulative review are done afterwards, with notes allowed.

**You need.** Everything from Days 1 to 5 of this week. For the bridge problem and the review: Week 1 (geometric series), Week 2 (norms), Week 3 (projection, least squares, eigenvalues and singular values), Week 4 (the Taylor remainder), Week 5 (gradient and Hessian), Week 6 (the gradient of a linear layer) and Week 7 (difference equations, the matrix exponential and Euler's method).

## The week on one page

Copy this onto a card.

**Convexity.** $f$ is convex when every chord lies on or above the graph. With continuous second derivatives this is the same as a positive semidefinite Hessian everywhere, and the same as a graph above all its tangent planes. For a convex function a zero gradient gives a global minimum.

**The quadratic model.** $f(x)=\tfrac12x^\top Hx-b^\top x+c$ with $H$ symmetric positive definite has $\nabla f=Hx-b$ and one minimiser, $x^*=H^{-1}b$. Least squares with independent columns has $H=A^\top A$ and gradient $A^\top(Ax-b)$ for the loss $\tfrac12\lVert Ax-b\rVert^2$.

**Gradient descent.** $x_{k+1}=x_k-\eta\nabla f(x_k)$. On the quadratic the error obeys $e_{k+1}=(I-\eta H)e_k$, so each eigen-direction is multiplied by $1-\eta\lambda_i$. It converges from every start exactly when $0<\eta<2/\lambda_{\max}$. The best step is $\eta^*=2/(\lambda_{\min}+\lambda_{\max})$ with rate $(\kappa-1)/(\kappa+1)$, where $\kappa=\lambda_{\max}/\lambda_{\min}$. To cut the error by $R$ take $k\ge\ln R/\ln(1/\rho)$ steps, rounded up.

**Momentum.** $v_t=\beta v_{t-1}+g_t$, then $\theta_t=\theta_{t-1}-\eta v_t$. The velocity is $\sum_s\beta^{t-s}g_s$, so a steady gradient gives $g/(1-\beta)$. On a quadratic each direction obeys $c_t=(1+\beta-\eta\lambda)c_{t-1}-\beta c_{t-2}$. It is stable when $0<\eta\lambda<2(1+\beta)$, and both roots have size $\sqrt\beta$ when $(1-\sqrt\beta)^2\le\eta\lambda\le(1+\sqrt\beta)^2$. Overshoot is normal.

**Minibatches.** The batch gradient is unbiased. Its variance is $\sigma^2/B$ with replacement, with the extra factor $(N-B)/(N-1)$ without. On the simple loss of Day 3, with a constant step, the mean square error settles at a noise floor, not at zero.

**Adam.** Keep $m_t=\beta_1m_{t-1}+(1-\beta_1)g_t$ and $v_t=\beta_2v_{t-1}+(1-\beta_2)g_t^2$, divide by $1-\beta_1^t$ and $1-\beta_2^t$, and step by $-\eta\,\hat m_t/(\sqrt{\hat v_t}+\varepsilon)$, component by component. The first step has size about $\eta$ whatever the scale of the gradient, as long as $\varepsilon$ is negligible.

**Bias and variance.** Mean squared error is squared bias plus variance. Shrinking an unbiased average a little towards zero always lowers it.

**Penalties.** Ridge: $w=(A^\top A+\lambda I)^{-1}A^\top b$. Soft-thresholding $S_\lambda(z)$ moves $z$ towards zero by $\lambda$ and stops at zero; it minimises $\tfrac12(w-z)^2+\lambda\lvert w\rvert$. The ISTA step is $S_{\eta\lambda}\bigl(w-\eta\nabla f(w)\bigr)$. A Gaussian prior gives $\ell_2$ with $\lambda=\tau^2/\sigma^2$; a Laplace prior gives $\ell_1$ with $\lambda=\tau^2/\beta$.

**Constraints.** One equality: $\nabla f=\lambda\nabla h$ and $h=0$, provided $\nabla h\neq0$; $\lambda$ is the rate at which the minimum changes with the right side. KKT, for $g\le0$: stationarity $\nabla f+\sum\mu_i\nabla g_i+\sum\nu_j\nabla h_j=0$, feasibility, $\mu_i\ge0$, and $\mu_ig_i=0$. For a convex problem these prove a global minimum. Projected gradient takes a step and returns to the nearest feasible point; on a box it clips each entry.

**How the pieces connect.** Day 1 reads descent as a Week 7 difference equation. Day 2 gives it a memory, which makes the equation second order. Day 3 adds noise, Day 4 adds a penalty and Day 5 adds constraints. ISTA and projected gradient share one pattern: a gradient step, then a simple correction.

## Today's work

<!-- plan:start -->
Closed notes. No new video. Repair path: if (a) fails, redo Day 1; (b), redo Day 3; (c), redo Day 5; (d), redo Day 4; then retry a different problem of the same type.

**Task.** (a) For $L=\frac12\|Ax-b\|^2$ with $A=\mathrm{diag}(1,2)$, $b=(1,0)^\top$, and $x=(0,1)^\top$, take one step of size $\frac14$. (b) Average the sample gradients $(2,0)^\top$ and $(0,4)^\top$ and update $\theta=(1,1)^\top$ with step $0.1$. (c) Minimise $3x^2+y^2$ subject to $x+y=8$ using a multiplier. (d) Apply soft-thresholding with $\lambda=1$ to $2.5$ and to $-0.4$.

**Check.** (a) Gradient $A^\top(Ax-b)=(-1,4)^\top$, new $x=(\frac14,0)^\top$. (b) Mean gradient $(1,2)^\top$, new $\theta=(0.9,0.8)^\top$. (c) $x=2$, $y=6$, with multiplier $12$. (d) $1.5$ and $0$.

**Keep:** Corrected answers, with the failed step named.

---
<!-- plan:end -->

## Marking scheme and worked solutions

The Task is worth $20$ marks. A part is **secure** if you earn at least three quarters of its marks. A final answer without working earns at most half of a part.

| Part | Marks | Where the marks are |
|---|---|---|
| (a) gradient step | 8 | the gradient formula with the transpose (2), the residual (2), the gradient values (2), the new point, with the minus sign (2) |
| (b) sample gradients | 4 | the mean gradient, component by component (2), the new $\theta$ (2) |
| (c) multiplier | 4 | the two multiplier equations and the constraint (2), $\lambda$ (1), the point (1) |
| (d) soft-thresholding | 4 | each of the two values, with the case of the rule that applies (2 each) |

<details markdown="1">
<summary>Worked solution (a)</summary>

The loss $L(x)=\tfrac12\lVert Ax-b\rVert^2$ has gradient $\nabla L=A^\top(Ax-b)$ (Week 5, Day 3; the factor $\tfrac12$ cancels the $2$). At $x=(0,1)^\top$:

$$Ax=(0,2)^\top,\qquad Ax-b=(-1,2)^\top,\qquad\nabla L=A^\top(Ax-b)=(-1,4)^\top.$$

One step of size $\tfrac14$ gives

$$x_1=(0,1)^\top-\tfrac14(-1,4)^\top=\bigl(\tfrac14,0\bigr)^\top.$$

*Check.* The loss falls from $\tfrac52$ to $\tfrac9{32}$.

*Why one entry is already right.* Here $H=A^\top A=\operatorname{diag}(1,4)$ and $x^*=(1,0)^\top$. The error factors are $1-\tfrac14=\tfrac34$ and $1-\tfrac44=0$. The step equals $1/\lambda_{\max}$, so the stiff direction lands on its target at once, and the flat direction keeps three quarters of its error. The step is inside the range $0<\eta<\tfrac12$ (Theorem 11.7).

</details>

<details markdown="1">
<summary>Worked solution (b)</summary>

The mean gradient is

$$\bar g=\tfrac12\bigl[(2,0)^\top+(0,4)^\top\bigr]=(1,2)^\top,$$

and the update is $\theta_1=(1,1)^\top-0.1\,(1,2)^\top=(0.9,0.8)^\top$.

*Check.* Each entry of $\bar g$ lies between the two sample values. Using one sample alone would give $(0.8,1)^\top$ or $(1,0.6)^\top$. Their average is $(0.9,0.8)^\top$: a sample chosen at random moves you correctly on average (Proposition 11.18), although neither single move equals the full one. The variance of the one-sample gradient here is $\sigma^2=5$.

</details>

<details markdown="1">
<summary>Worked solution (c)</summary>

Put $h(x,y)=x+y-8$. Its gradient $(1,1)^\top$ is never zero, so Theorem 11.37 applies:

$$6x=\lambda,\qquad2y=\lambda,\qquad x+y=8.$$

The first two give $x=\lambda/6$ and $y=\lambda/2$, and the constraint gives $\tfrac23\lambda=8$, so $\lambda=12$. So $x=2$ and $y=6$, with value $48$.

*Check by substitution.* With $y=8-x$ the function is $3x^2+(8-x)^2$, whose derivative $8x-16$ vanishes at $x=2$. The point is a global minimum, because $f$ is convex and the constraint is affine (Theorem 11.43, with $\nu=-\lambda$). For $x+y=c$ the minimum is $3c^2/4$, whose derivative at $c=8$ is $12=\lambda$.

</details>

<details markdown="1">
<summary>Worked solution (d)</summary>

With $\lambda=1$ the rule of Definition 11.30 moves a value towards zero by $1$ and stops at zero.

- $2.5>1$, so $S_1(2.5)=2.5-1=1.5$.
- $\lvert-0.4\rvert\le1$, so $S_1(-0.4)=0$.

*Check the zero.* For $\varphi(w)=\tfrac12(w+0.4)^2+\lvert w\rvert$ the slope just right of $0$ is $1.4>0$ and just left of $0$ is $-0.6<0$. So $0$ is the minimum. An $\ell_2$ penalty of the same strength would give $z/2$, that is $1.25$ and $-0.2$, with no zero.

</details>

## Repair paths

| Part | Day to redo | What to review |
|---|---|---|
| (a) gradient step | Day 1 | The gradient of a squared loss, the step with its minus sign, the error recurrence |
| (b) sample gradients | Day 3 | The loss as a mean, the minibatch gradient, unbiasedness |
| (c) multiplier | Day 5 | $\nabla f=\lambda\nabla h$ with the constraint, the substitution check |
| (d) soft-thresholding | Day 4 | The three cases of $S_\lambda$, why a small value becomes exactly zero |

After the repair, retry a different problem of the same type and mark it the same way:

- (a) $L=\tfrac12\lVert Ax-b\rVert^2$ with $A=\operatorname{diag}(3,1)$, $b=(3,2)^\top$, $x=(0,0)^\top$ and one step of size $0.1$;
- (b) sample gradients $(4,-2)^\top$ and $(0,6)^\top$, $\theta=(2,0)^\top$, step $0.5$;
- (c) minimise $x^2+y^2$ subject to $3x+y=10$;
- (d) soft-threshold $-5$, $1.5$ and $2.7$ with $\lambda=2$.

<details markdown="1">
<summary>Answers to the retry problems</summary>

(a) The gradient is $(-9,-2)^\top$ and the new point $(0.9,0.2)^\top$; the loss falls from $6.5$ to $1.665$. (b) The mean gradient is $(2,2)^\top$ and the new $\theta$ is $(1,-1)^\top$. (c) $x=3$, $y=1$ with $\lambda=2$. (d) $-3$, $0$ and $0.7$.

</details>

## Bridge problem

This problem needs Weeks 3, 5 and 7 as well as this week. Notes are allowed. Let

$$A=\begin{pmatrix}2&1\\1&2\\1&-1\end{pmatrix},\qquad b=\begin{pmatrix}6\\6\\3\end{pmatrix},\qquad L(w)=\tfrac12\lVert Aw-b\rVert^2.$$

1. Find the gradient and the Hessian $H$ of $L$ (Week 5, Day 3). Solve the normal equations for the minimiser $w^*$ (Week 3, Day 2) and check that the residual is perpendicular to the columns of $A$.
2. Find the eigenvalues of $H$ and the singular values of $A$ (Week 3, Days 4 and 5). How are the two condition numbers related?
3. Write gradient descent as a recurrence $w_{k+1}=Mw_k+c$ (Week 7, Day 4). What is its fixed point, and for which $\eta$ does it converge?
4. Take $\eta=\tfrac16$ and $w_0=0$. Find $e_k=w_k-w^*$ in closed form and the number of steps that cuts its length by a factor of $500$.
5. Gradient flow is $w'=-\nabla L(w)$. Which numerical method turns it into gradient descent (Week 7, Day 5)? Compare the factor per step of the exact flow at times $t=k\eta$ with yours.
6. Add the penalty $\tfrac32\lVert w\rVert^2$, that is $\lambda=3$. Find the new minimiser, the new best step and its rate, and say which prior this penalty corresponds to (Day 4).

<details markdown="1">
<summary>Solution</summary>

1. $\nabla L=A^\top(Aw-b)$ and $H=A^\top A=\begin{pmatrix}6&3\\3&6\end{pmatrix}$, with $A^\top b=(21,15)^\top$. Solving $Hw=A^\top b$ gives $w^*=(3,1)^\top$. The residual is $b-Aw^*=(-1,1,1)^\top$. Its dot products with the columns $(2,1,1)^\top$ and $(1,2,-1)^\top$ are both zero.
2. The eigenvalues are $9$ and $3$, with eigenvectors $(1,1)^\top$ and $(1,-1)^\top$. The singular values of $A$ are their square roots, $3$ and $\sqrt3$. So $\kappa(H)=3=\kappa(A)^2$: forming $A^\top A$ squares the condition number.
3. $w_{k+1}=(I-\eta H)w_k+\eta A^\top b$. A fixed point satisfies $Hw=A^\top b$, so it is $w^*$. The error obeys $e_{k+1}=(I-\eta H)e_k$, and it converges from every start exactly when $0<\eta<\tfrac29$.
4. The factors are $1-\tfrac96=-\tfrac12$ and $1-\tfrac36=\tfrac12$. Since $e_0=(-3,-1)^\top=-2\,(1,1)^\top-(1,-1)^\top$,
$$e_k=-2\,\Bigl(-\tfrac12\Bigr)^k\begin{pmatrix}1\\1\end{pmatrix}-\Bigl(\tfrac12\Bigr)^k\begin{pmatrix}1\\-1\end{pmatrix},\qquad\lVert e_k\rVert=\frac{\sqrt{10}}{2^k}.$$
The first iterates are $w_1=(3.5,2.5)^\top$ and $w_2=(2.25,0.75)^\top$. We need $2^k\ge500$, so $9$ steps.
5. Euler's method with step $h=\eta$: $w_{k+1}=w_k-h\nabla L(w_k)$. The exact flow has $e(t)=e^{-Ht}e(0)$ (Week 7, Day 3), so at the times $k\eta$ its factors per step are $e^{-9/6}\approx0.223$ and $e^{-3/6}\approx0.607$. Both are positive. Yours are $-\tfrac12$ and $\tfrac12$: in the stiff direction the step jumps across the minimiser, which the flow never does. Euler is stable only for $h<\tfrac29$, while the exact flow decays at every time.
6. The minimiser solves $(H+3I)w=A^\top b$, that is $\begin{pmatrix}9&3\\3&9\end{pmatrix}w=(21,15)^\top$, so $w=(2,1)^\top$, shorter than $w^*$. The eigenvalues become $12$ and $6$, so $\kappa=2$, the best step is $\tfrac2{18}=\tfrac19$ and its rate is $\tfrac13$, against $\tfrac12$ without the penalty. This is the MAP estimate with Gaussian noise of variance $\tau^2$ and independent Gaussian priors of variance $\sigma^2$ on the weights, with $\tau^2/\sigma^2=3$ (Theorem 11.35).

</details>

## Cumulative review

Questions from Weeks 1 to 7. Work them with notes if you need to.

**R1 (Week 1, Day 4: Sums, Products, Geometric Series, and Number Bases).** Momentum with $\beta=0.7$ sees the gradient $1$ at every step. Write $v_8$ as a geometric sum and evaluate it. After how many steps is the velocity within $1\%$ of its limit?

<details markdown="1">
<summary>Solution</summary>

$v_8=\sum_{s=0}^{7}0.7^s=\dfrac{1-0.7^8}{1-0.7}\approx3.141$. The limit is $\tfrac1{0.3}=\tfrac{10}3$, and the shortfall is the fraction $0.7^t$ of it. We need $0.7^t\le0.01$, so $t\ge\ln100/\ln(1/0.7)\approx12.9$: $13$ steps.

</details>

**R2 (Week 2, Day 1: Vectors, the Dot Product, and Norms).** For $u=(3,0,-4,0)^\top$ give $\lVert u\rVert_0$, $\lVert u\rVert_1$ and $\lVert u\rVert_2$. Then soft-threshold $u$ with $\lambda=3.5$ and give the three values again.

<details markdown="1">
<summary>Solution</summary>

$\lVert u\rVert_0=2$, $\lVert u\rVert_1=7$, $\lVert u\rVert_2=5$. Soft-thresholding gives $(0,0,-0.5,0)^\top$, with $\lVert\cdot\rVert_0=1$ and $\lVert\cdot\rVert_1=\lVert\cdot\rVert_2=0.5$. The count of nonzero entries went down, which shrinking by a factor cannot do.

</details>

**R3 (Week 3, Day 1: Orthogonal Projection).** Project $b=(4,3)^\top$ onto the line spanned by $a=(1,2)^\top$. Then find the same point by minimising $\tfrac12\lVert x-b\rVert^2$ subject to $2x_1-x_2=0$ with a multiplier.

<details markdown="1">
<summary>Solution</summary>

$p=\dfrac{a^\top b}{a^\top a}\,a=\dfrac{10}5\,(1,2)^\top=(2,4)^\top$, with error $(2,-1)^\top$ perpendicular to $a$. With a multiplier, $x-b=\lambda\,(2,-1)^\top$, so $x=(4+2\lambda,\ 3-\lambda)^\top$. The constraint reads $5+5\lambda=0$, so $\lambda=-1$ and $x=(2,4)^\top$. The sign of an equality multiplier is free.

</details>

**R4 (Week 3, Day 5: The SVD, Low-Rank Approximation, and Conditioning).** A matrix $A$ with independent columns has singular values from $10$ down to $0.5$. For gradient descent on $\tfrac12\lVert Ax-b\rVert^2$ find the best step, its rate and the number of steps that cuts the error by a factor of $10$.

<details markdown="1">
<summary>Solution</summary>

$H=A^\top A$ has largest eigenvalue $100$ and smallest $0.25$, so $\kappa=400=20^2$. The best step is $\tfrac2{100.25}\approx0.01995$ and the rate $\tfrac{399}{401}$. Then $k\ge\ln10/\ln(401/399)\approx460.5$, so $461$ steps.

</details>

**R5 (Week 4, Day 3: Taylor Remainder and Error Bounds).** In a direction with $\eta\lambda=0.2$ a gradient step multiplies the error by $0.8$, and gradient flow over the same time multiplies it by $e^{-0.2}$. Bound the difference with the Lagrange remainder.

<details markdown="1">
<summary>Solution</summary>

$e^{-0.2}=1-0.2+\tfrac12(0.2)^2e^{c}$ for some $c$ between $-0.2$ and $0$. So $e^{-0.2}-0.8=\tfrac12(0.04)\,e^c$, which is positive and at most $0.02$. The actual difference is about $0.0187$.

</details>

**R6 (Week 5, Day 3: The Hessian, Second-Order Taylor, and Least Squares).** Is $f(x,y)=x^4+y^2$ convex? Is its Hessian positive definite everywhere?

<details markdown="1">
<summary>Solution</summary>

$H=\operatorname{diag}(12x^2,\,2)$ is positive semidefinite everywhere, so $f$ is convex (Theorem 11.3). It is not positive definite on the line $x=0$. The function is still strictly convex, since $x^4$ and $y^2$ are. So a positive definite Hessian is enough for strict convexity but not needed.

</details>

**R7 (Week 6, Day 4: Backpropagation Through a Linear Layer).** A linear layer with one output has inputs $X=\begin{pmatrix}1&2\\3&0\end{pmatrix}$, one example in each row, weights $w=(1,1)^\top$ and targets $y=(2,4)^\top$. The loss is the mean of $\tfrac12(x_i^\top w-y_i)^2$. Find the two sample gradients and the gradient of the loss.

<details markdown="1">
<summary>Solution</summary>

The residuals are $Xw-y=(1,-1)^\top$. The sample gradients are $x_i$ times the residual: $(1,2)^\top$ and $(-3,0)^\top$. Their mean is $(-1,1)^\top$, which is the backward pass $X^\top G$ of the layer with $G=\tfrac12(Xw-y)$.

</details>

**R8 (Week 7, Day 4: Difference Equations).** Solve $x_{k+1}=x_k-\tfrac14x_{k-1}$ with $x_0=4$ and $x_1=3$. Which momentum situation on Day 2 has this kind of solution?

<details markdown="1">
<summary>Solution</summary>

The characteristic equation $r^2-r+\tfrac14=0$ has the repeated root $\tfrac12$, so $x_k=(C_1+C_2k)/2^k$. From $x_0$ and $x_1$, $C_1=4$ and $C_2=2$. Check: $x_2=3-1=2$ and $(4+4)/4=2$. This is momentum with $\beta=\tfrac14$ at an end of the window, where the error carries a factor that grows like $k$ in front of $(\sqrt\beta)^k$.

</details>

## Reflection

Write a few sentences for each.

1. Which of the four parts was slowest, and what was the first step at which you hesitated? Which check did you actually run?
2. Explain without formulas why the step size is limited by the steepest direction while the speed is limited by the flattest.
3. Name one mistake you could have made today that would still give a plausible number, and say how you would catch it.

## Teacher's notes

<details markdown="1">
<summary>Teacher's notes</summary>

**Marking.** Mark against the scheme and record which parts are secure for each student. To pass, a student needs at least $15$ of the $20$ marks and no part below half. Read the working: in (a) a missing transpose does no harm here, because $A$ is diagonal, so ask for the formula.

**Common failures.** In (a), using $Ax-b$ as the gradient, which leaves out $A^\top$, or adding the gradient instead of subtracting it. In (b), adding the two sample gradients without halving. In (c), stopping at $y=3x$ and never using the constraint, or giving no multiplier. In (d), writing $S_1(-0.4)=0.6$ or $-1.4$: the value has been shifted without stopping at zero.

**Bridge and review.** The bridge problem joins the week to Weeks 3, 5 and 7: one small fit seen as normal equations, as a recurrence, as Euler's method and as a MAP estimate. If more than a third of the class cannot do steps 3 and 4, go back over Day 1, Sections 4 and 5. Step 5 is worth doing aloud.

**Momentum.** The Task does not test Day 2. While marking, ask each student for one oral answer: with $\beta=0.9$ and a steady gradient, how much larger than a plain step is the long-run step, and why can the parameter overshoot?

**If time is short.** Mark (a) to (d) in class and set the bridge problem and the review as homework.

</details>
