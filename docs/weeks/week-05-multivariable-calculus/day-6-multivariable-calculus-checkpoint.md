# Day 6: Multivariable Calculus Checkpoint

**Purpose.** Show, on paper and without notes, that you can build a tangent plane, compute a gradient and a directional derivative, write the gradient and Hessian of the least-squares loss, integrate over a disk in polar coordinates and state the Gaussian integral. Week 6 builds matrix calculus and backpropagation on the gradient and the chain rule, and Weeks 9 and 11 use the Hessian and the Gaussian integral again, so a gap found today is cheapest to repair today.

**Rules.** Closed notes and no new video. Work the four parts of the Task in about 75 minutes, then mark yourself against the scheme below (or have a teacher do it) in about 15 minutes. Show every step: a correct number with no working earns at most half the marks. Before you move on, run the check that belongs to each part (is the estimate close to $f(a,b)$, is the direction a unit vector, do the shapes match, does the area agree with $\pi R^2$). The bridge problem and the cumulative review are done afterwards, with notes allowed.

**You need.** Everything from Days 1 to 5 of this week. For the bridge problem and the review: Week 1 (trigonometry on the unit circle), Week 2 (matrix products and operation counts), Week 3 (least squares, eigenvalues, singular values and the condition number) and Week 4 (linear and quadratic approximation, Taylor error bounds, numerical integration and floating point).

## The week on one page

Copy this onto a card.

**Partial derivatives and the tangent plane.** $f_x$ and $f_y$: differentiate in one variable and hold the other fixed. If $f$ is $C^2$ then $f_{xy}=f_{yx}$. The tangent-plane approximation at $(a,b)$ is $L=f(a,b)+f_x(a,b)\,(x-a)+f_y(a,b)\,(y-b)$. Differentiable means that the error $f-L$ is small compared with the length of the step; continuous partial derivatives guarantee it. When the second derivatives are continuous the error is of second order: half the step, about a quarter of the error.

**Gradient and directional derivative.** $\nabla f$ is the column of partial derivatives. For a unit vector $u$, $D_uf=\nabla f\cdot u=\lVert\nabla f\rVert\cos\theta$. The steepest increase is along $\nabla f$, at rate $\lVert\nabla f\rVert$, and $\nabla f$ is perpendicular to the level curve. Along a path, $\dfrac{d}{dt}f(x(t))=\nabla f\cdot x'(t)$.

**Jacobian and chain rule.** A map $F:\mathbb{R}^n\to\mathbb{R}^m$ has the $m\times n$ Jacobian with entries $\partial F_i/\partial x_j$, and $F(a+\delta)\approx F(a)+J_F\delta$. The chain rule is $J_{G\circ F}(a)=J_G(F(a))\,J_F(a)$, with the later map on the left. For a scalar $f$, $\nabla(f\circ F)=J_F^\top\nabla f$. The polar map has $\det J=r$.

**Hessian.** $H$ holds the second partial derivatives and is symmetric for a $C^2$ function. $f(a+\delta)\approx f(a)+\nabla f^\top\delta+\tfrac12\,\delta^\top H\delta$. At a critical point ($\nabla f=0$): all eigenvalues of $H$ positive (positive definite) gives a strict local minimum; all negative, a strict local maximum; both signs (indefinite), a saddle; a zero eigenvalue with no mixed signs, no conclusion. In two variables, with $H=\begin{pmatrix}A&B\\B&C\end{pmatrix}$: $AC-B^2<0$ is a saddle; $AC-B^2>0$ is a minimum if $A>0$ and a maximum if $A<0$.

**Least squares.** For $g(x)=\lVert Ax-b\rVert^2$: $\nabla g=2A^\top(Ax-b)$ and $H=2A^\top A$, and the second-order expansion is exact. $\nabla g=0$ is $A^\top A\hat x=A^\top b$, and $g(x)=g(\hat x)+\lVert A(x-\hat x)\rVert^2$. To first order a small change $\delta$ at a minimum costs nothing; to second order it costs $\tfrac12\delta^\top H\delta$.

**Double integrals.** A double integral is a limit of sums of $f$ times small areas. Compute it as two single integrals: inner limits may depend on the outer variable, outer limits are constants. Sketch the region before you reverse the order. In polar coordinates $x=r\cos\theta$, $y=r\sin\theta$ and $dA=r\,dr\,d\theta$.

**Change of variables.** $dA_{xy}=\Bigl\lvert\dfrac{\partial(x,y)}{\partial(u,v)}\Bigr\rvert\,du\,dv$, where $\partial(x,y)/\partial(u,v)$ is the reciprocal of $\partial(u,v)/\partial(x,y)$. A linear map multiplies every area by $\lvert\det M\rvert$.

**The Gaussian integral.** $\int_{-\infty}^{\infty}e^{-x^2}dx=\sqrt\pi$, proved with a square, two disks and a squeeze. For $c>0$, $\int_{-\infty}^{\infty}e^{-c(x-\mu)^2}dx=\sqrt{\pi/c}$. A probability density is a continuous $p\ge0$ with integral $1$; the standard normal density is $\dfrac1{\sqrt{2\pi}}e^{-x^2/2}$.

**How the pieces connect.** Day 1 replaces a function near a point by a linear one. Day 2 names that linear map (gradient, Jacobian) and composes such maps. Day 3 adds the quadratic term, which decides the shape at a critical point and solves least squares. Days 4 and 5 turn from differences to sums: cut a region into small cells, and when the coordinates change, the determinant of the Jacobian from Day 2 says how big each cell is.

## Today's work

<!-- plan:start -->
Closed notes. No new video. Repair path: if (a) fails, redo Day 1; (b), Day 2; (c), Day 3; (d), Day 5; then retry a different problem of the same type.

**Task.** (a) For $f(x,y)=xy+y^2$ find the tangent-plane approximation at $(1,1)$ and use it for $f(1.1,0.9)$. (b) Find $\nabla f$ at $(1,1)$ and the directional derivative along $(0,1)$. (c) For $g(x)=\|Ax-b\|^2$ write $\nabla g$ and the Hessian in terms of $A$ and $b$. (d) Compute $\iint_{x^2+y^2\le4}dA$ using polar coordinates and state $\int e^{-x^2}dx$.

**Check.** (a) $f(1,1)=2$, $f_x=y=1$, $f_y=x+2y=3$, so $f\approx2+0.1-0.3=1.8$ (exact $0.99+0.81=1.80$). (b) $\nabla f=(1,3)^\top$; the directional derivative along $(0,1)$ is $3$. (c) $\nabla g=2A^\top(Ax-b)$ and $H=2A^\top A$. (d) $4\pi$; $\sqrt\pi$.

**Keep:** Corrected answers, with the failed step named.

---
<!-- plan:end -->

## Marking scheme and worked solutions

The Task is worth $20$ marks. A part is **secure** if you earn at least three quarters of its marks. A final answer without working earns at most half of a part.

| Part | Marks | Where the marks are |
|---|---|---|
| (a) tangent plane | 4 | $f(1,1)$ (1), both partial derivatives at $(1,1)$ (1), the formula for $L$ (1), the estimate compared with the exact value (1) |
| (b) gradient and direction | 4 | gradient as a column vector (1), check that $(0,1)^\top$ is a unit vector (1), the dot product (1), a check against $\lVert\nabla f\rVert$ (1) |
| (c) least squares | 8 | expansion of the squared length or an equivalent derivation (2), $\nabla g$ (3), the Hessian (2), a shape check or the link to the normal equations (1) |
| (d) disk and Gaussian | 4 | limits for $r$ and $\theta$ (1), the factor $r$ written in $dA$ (1), the area (1), the value of the Gaussian integral (1) |

<details markdown="1">
<summary>Worked solution (a)</summary>

For $f(x,y)=xy+y^2$: $f(1,1)=1+1=2$. The partial derivatives are $f_x=y$ and $f_y=x+2y$, so $f_x(1,1)=1$ and $f_y(1,1)=3$. The tangent-plane approximation at $(1,1)$ is

$$L(x,y)=2+(x-1)+3(y-1).$$

At $(1.1,0.9)$ this is $L=2+0.1-0.3=1.8$. The exact value is $1.1\cdot0.9+0.9^2=0.99+0.81=1.80$, so the error is $0$.

Do not conclude that the tangent plane is exact. With $h$ and $k$ for the two steps, $f(1+h,1+k)=2+h+3k+(hk+k^2)$, so the error is $k(h+k)$. This step has $h=-k$, which makes it vanish. For the step $(0.1,0.1)$ instead, $L=2.4$ while $f(1.1,1.1)=2.42$, an error of $0.02$.

</details>

<details markdown="1">
<summary>Worked solution (b)</summary>

From (a), $\nabla f(1,1)=(1,3)^\top$. The direction $u=(0,1)^\top$ has length $1$, so no normalising is needed, and

$$D_uf(1,1)=\nabla f\cdot u=1\cdot0+3\cdot1=3.$$

This is $f_y(1,1)$, as it must be: the derivative along an axis is a partial derivative. Check: no directional derivative can exceed $\lVert\nabla f\rVert=\sqrt{10}\approx3.162$, and $3$ does not. The direction $(0,1)^\top$ is about $18.4^\circ$ away from the steepest direction, since $\cos\theta=3/\sqrt{10}$.

</details>

<details markdown="1">
<summary>Worked solution (c)</summary>

Write $r=Ax-b$ for the residual at $x$. Then

$$g(x+\delta)=\lVert r+A\delta\rVert^2=\lVert r\rVert^2+2(A\delta)^\top r+\lVert A\delta\rVert^2=g(x)+\bigl[2A^\top r\bigr]^\top\delta+\tfrac12\,\delta^\top\bigl(2A^\top A\bigr)\delta.$$

Read off the linear and the quadratic term:

$$\nabla g(x)=2A^\top(Ax-b),\qquad H=2A^\top A.$$

Shapes: if $A$ is $m\times n$ then $Ax-b$ has $m$ entries, $\nabla g$ has $n$ entries and $H$ is $n\times n$ and symmetric, as a gradient and a Hessian in $n$ variables must be. Setting $\nabla g=0$ gives the normal equations $A^\top Ax=A^\top b$ of Week 3.

A check with one unknown: let $A=(1,2)^\top$ and $b=(1,1)^\top$. Then $g(x)=(x-1)^2+(2x-1)^2=5x^2-6x+2$, so $g'(x)=10x-6$ and $g''(x)=10$. The formulas give $2A^\top(Ax-b)=2\bigl((x-1)+2(2x-1)\bigr)=10x-6$ and $2A^\top A=10$.

</details>

<details markdown="1">
<summary>Worked solution (d)</summary>

The disk $x^2+y^2\le4$ has radius $2$, so in polar coordinates it is $0\le r\le2$, $0\le\theta\le2\pi$, and $dA=r\,dr\,d\theta$:

$$\iint_{x^2+y^2\le4}dA=\int_0^{2\pi}\!\int_0^2r\,dr\,d\theta=\int_0^{2\pi}2\,d\theta=4\pi\approx12.566.$$

Check: the area of a disk is $\pi R^2=4\pi$. This check does not catch a missing $r$ here, because $\int_0^{2\pi}\!\int_0^2dr\,d\theta$ is also $4\pi$ when the radius is $2$. So mark the factor $r$ from the written integral, not from the answer.

The Gaussian integral is

$$\int_{-\infty}^{\infty}e^{-x^2}\,dx=\sqrt\pi\approx1.7725$$

(Theorem 5.35). The reason in one line: the square of the integral is $\int_0^{2\pi}\!\int_0^{\infty}e^{-r^2}r\,dr\,d\theta=\pi$.

</details>

## Repair paths

| Part | Day to redo | What to review |
|---|---|---|
| (a) tangent plane | Day 1 | The constant term $f(a,b)$, partial derivatives evaluated at the base point, and the step-halving test |
| (b) gradient and direction | Day 2 | The column gradient, the unit vector, $D_uf=\nabla f\cdot u$ and the bound $\lVert\nabla f\rVert$ |
| (c) least squares | Day 3 | The expansion of $\lVert r+A\delta\rVert^2$, the shapes of $\nabla g$ and $H$, and the link to the normal equations |
| (d) disk and Gaussian | Day 5 (and Day 4 if the disk integral was the failed step) | The polar trick for the square of the integral, the factor $r$ and the limits for a disk |

After the repair, retry a different problem of the same type, for example the tangent plane of $f(x,y)=x^2-xy$ at $(2,1)$ for (a) or the disk of radius $3$ for (d), and mark it the same way.

## Bridge problem

This problem needs Week 3 as well as this week. Notes are allowed. Let

$$A=\begin{pmatrix}1&0\\1&1\\1&1\\0&1\end{pmatrix},\qquad b=\begin{pmatrix}2\\1\\4\\3\end{pmatrix},\qquad g(x)=\lVert Ax-b\rVert^2,\quad x\in\mathbb{R}^2.$$

1. Find $g(0)$ and $\nabla g(0)$. Which unit direction is steepest downhill from the origin, and at what rate?
2. Solve $\nabla g=0$. Check that the residual $b-A\hat x$ is perpendicular to both columns of $A$ (Week 3, Day 2) and find $g(\hat x)$.
3. Find the eigenvalues and unit eigenvectors of the Hessian (Week 3, Day 4). What kind of point is $\hat x$?
4. Without recomputing the loss, say how much $g$ rises when you move from $\hat x$ a distance $t$ along each eigenvector. Evaluate for $t=0.1$.
5. Find the singular values and the condition number of $A$ (Week 3, Day 5), and say what they tell you about the level curves of $g$.

<details markdown="1">
<summary>Solution</summary>

1. $g(0)=\lVert b\rVert^2=4+1+16+9=30$. With $A^\top b=(7,8)^\top$, $\nabla g(0)=-2A^\top b=(-14,-16)^\top$. The steepest downhill direction is $-\nabla g/\lVert\nabla g\rVert=(14,16)^\top/\sqrt{452}$, and $g$ falls at rate $\sqrt{452}=2\sqrt{113}\approx21.26$ per unit distance (Corollary 5.10).
2. $A^\top A=\begin{pmatrix}3&2\\2&3\end{pmatrix}$. The normal equations $3x_1+2x_2=7$, $2x_1+3x_2=8$ give $\hat x=(1,2)^\top$. Then $A\hat x=(1,3,3,2)^\top$ and $e=b-A\hat x=(1,-2,1,1)^\top$. Against the first column: $1-2+1=0$. Against the second: $-2+1+1=0$. The loss is $g(\hat x)=1+4+1+1=7$.
3. $H=2A^\top A=\begin{pmatrix}6&4\\4&6\end{pmatrix}$, with trace $12$ and determinant $20$, so $\lambda^2-12\lambda+20=0$ and $\lambda=10,2$. The unit eigenvectors are $q_1=\tfrac1{\sqrt2}(1,1)^\top$ and $q_2=\tfrac1{\sqrt2}(1,-1)^\top$. Both eigenvalues are positive, so $\hat x$ is a strict local minimum, and by Corollary 5.23 it is the only global one.
4. The expansion about $\hat x$ is exact and has no linear term: $g(\hat x+tq_i)=7+\tfrac12\lambda_it^2$. The rise is $5t^2$ along $q_1$ and $t^2$ along $q_2$. For $t=0.1$ these are $0.05$ and $0.01$. The same step length costs five times more in one direction than in the other.
5. The eigenvalues of $A^\top A$ are $5$ and $1$, so $\sigma_1=\sqrt5$, $\sigma_2=1$ and $\kappa(A)=\sqrt5\approx2.236$. A level curve $g=7+c$ with $c>0$ is $5c_1^2+c_2^2=c$, where $c_i=q_i\cdot(x-\hat x)$: an ellipse with its long axis along $q_2$, and with axis lengths in the ratio $\kappa(A)=\sqrt5$. The Hessian has condition number $10/2=5=\kappa(A)^2$.

</details>

## Cumulative review

Questions from Weeks 1 to 4. Work them with notes if you need to.

**R1 (Week 4, Day 1: Derivative as Linear and Quadratic Approximation).** Estimate $e^{-0.2}$ with the linear and then the quadratic approximation at $0$, and give both errors. Use $e^{-0.2}\approx0.818731$.

<details markdown="1">
<summary>Solution</summary>

For $f(x)=e^{-x}$: $f(0)=1$, $f'(0)=-1$, $f''(0)=1$. The linear estimate is $1-0.2=0.8$, with error about $0.0187$. The quadratic estimate is $1-0.2+\tfrac12(0.04)=0.82$, with error about $0.0013$.

</details>

**R2 (Week 4, Day 3: Taylor Remainder and Error Bounds).** Bound the error of $\sin x\approx x$ at $x=0.3$, and compare with the actual error. Use $\sin0.3\approx0.295520$.

<details markdown="1">
<summary>Solution</summary>

The coefficient of $x^2$ in the sine series is zero, so $x$ is also the Taylor polynomial of degree $2$, and the remainder involves the third derivative. Since $\lvert\cos t\rvert\le1$, the bound is $0.3^3/6=0.0045$. The actual error is $0.3-0.295520=0.004480$, just inside the bound.

</details>

**R3 (Week 4, Day 4: Numerical Integration).** Apply the midpoint rule with $2$ and then $4$ panels to $\int_0^1x^3\,dx$. By what factor does the error fall?

<details markdown="1">
<summary>Solution</summary>

$M_2=\tfrac12\bigl(0.25^3+0.75^3\bigr)=\tfrac7{32}=0.21875$, with error $\tfrac14-\tfrac7{32}=\tfrac1{32}$. $M_4=\tfrac14\bigl(0.125^3+0.375^3+0.625^3+0.875^3\bigr)=\tfrac{31}{128}\approx0.2422$, with error $\tfrac1{128}$. The error falls by a factor of $4$ when the step is halved, so the rule has order $2$.

</details>

**R4 (Week 4, Day 5: Floating Point, Rounding, and Cancellation).** In the bridge problem, move from $\hat x$ by $t=10^{-9}$ along $q_1$. What is the exact rise in $g$? Why can you not find it in double precision by subtracting $g(\hat x)$ from $g(\hat x+tq_1)$, and what should you compute instead?

<details markdown="1">
<summary>Solution</summary>

The exact rise is $5t^2=5\times10^{-18}$. Near $7$, neighbouring double-precision numbers are $2^{-50}\approx8.9\times10^{-16}$ apart, far more than the rise. So the computed difference is $0$ or a multiple of that spacing, made of rounding error. Compute $\lVert A(tq_1)\rVert^2$ instead (Corollary 5.23): it subtracts nothing and keeps full relative accuracy.

</details>

**R5 (Week 3, Day 4: Eigenvalues, Rotation, and Powers).** Find the eigenvalues and eigenvectors of $M=\begin{pmatrix}5&2\\2&2\end{pmatrix}$. What does this say about the quadratic form $\delta^\top M\delta$?

<details markdown="1">
<summary>Solution</summary>

The trace is $7$ and the determinant is $6$, so $\lambda^2-7\lambda+6=0$ and $\lambda=6,1$. The eigenvectors are $(2,1)^\top$ and $(1,-2)^\top$, which are perpendicular, as they must be for a symmetric matrix. Both eigenvalues are positive, so $M$ is positive definite: $\delta^\top M\delta>0$ for every $\delta\neq0$.

</details>

**R6 (Week 2, Day 4: Matrix Multiplication and Operation Counts).** A gradient is the product $J_fJ_GJ_F$, where $J_f$ is $1\times1000$, $J_G$ is $1000\times1000$ and $J_F$ is $1000\times50$. Count the multiplications in $(J_fJ_G)J_F$ and in $J_f(J_GJ_F)$.

<details markdown="1">
<summary>Solution</summary>

$(J_fJ_G)J_F$: $1\cdot1000\cdot1000=1\,000\,000$ for the first product and $1\cdot1000\cdot50=50\,000$ for the second, $1\,050\,000$ in total. $J_f(J_GJ_F)$: $1000\cdot1000\cdot50=50\,000\,000$ and then $50\,000$, $50\,050\,000$ in total. Starting from the scalar end is about $47.7$ times cheaper.

</details>

**R7 (Week 1, Day 2: Trigonometry on the Unit Circle).** Find polar coordinates of the point $(-1,\sqrt3)$.

<details markdown="1">
<summary>Solution</summary>

$r=\sqrt{1+3}=2$. Then $\cos\theta=-\tfrac12$ and $\sin\theta=\tfrac{\sqrt3}2$, so the angle is in the second quadrant: $\theta=\tfrac{2\pi}3$. The formula $\arctan(y/x)$ alone would give $-\tfrac\pi3$, which points the opposite way.

</details>

## Reflection

Write a few sentences for each.

1. Which of the four parts was slowest, and what was the first step at which you hesitated? Which check (size of the estimate, unit length, shapes, area of the disk) did you actually run?
2. Pick one object of the week, a gradient, a Jacobian, a Hessian or a change of variables. Explain in your own words what it tells you, without using a formula.
3. Name one mistake you could have made today that gives the right number by accident, and say how you would still catch it.

## Teacher's notes

<details markdown="1">
<summary>Teacher's notes</summary>

**Marking.** Mark against the scheme and record which parts are secure for each student. To pass, a student needs at least $15$ of the $20$ marks and no part below half. Mark the written steps, not only the answers: in (a) the step chosen by the Task happens to give an exact estimate, and in (d) a missing factor $r$ still gives $4\pi$, so both answers can be right for a wrong reason.

**Common failures.** In (a), leaving out $f(1,1)$ or evaluating the partial derivatives at $(1.1,0.9)$. In (b), dividing $(0,1)^\top$ by something it does not need, or reporting the gradient as the directional derivative. In (c), writing $\nabla g=2(Ax-b)$, losing the factor $2$, or writing $AA^\top$ for the Hessian. In (d), omitting $r$, or answering $\pi$ for the Gaussian integral, which is its square.

**Bridge and review.** The bridge problem is the test of the link between Week 3 and this week. If more than a third of the class cannot do steps 1 and 2, go back over Day 3, section 5 before Week 6, which starts from this gradient. If steps 3 and 5 fail, revisit Week 3, Days 4 and 5. R4 is worth discussing aloud even if the class is short of time.

**If time is short.** Mark (a) to (d) in class and set the bridge problem and the review as homework.

</details>
