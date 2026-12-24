# Day 1: Convexity, Gradient Descent, and Step Size

**Today's question.** On a quadratic loss, how does a gradient step change the error, and how do the eigenvalues of the Hessian decide which step sizes work and which is best?

**By the end of today you can:**

- compute the gradient, the Hessian and the minimiser of a quadratic, and use the eigenvalues of the Hessian to say whether a function is convex;
- derive the error recurrence $e_{k+1}=(I-\eta H)e_k$ and solve it as $e_k=(I-\eta H)^ke_0$;
- find the range of step sizes for which the error shrinks in every direction, namely $0<\eta<2/\lambda_{\max}$;
- find the best step size $\eta^\ast=2/(\lambda_{\min}+\lambda_{\max})$ and its rate $(\kappa-1)/(\kappa+1)$, and turn a rate into a number of steps;
- explain, with a picture, why a large condition number $\kappa$ makes gradient descent slow.

**You need.** The symmetry of second partial derivatives (Week 5, Day 1), the gradient and steepest ascent (Week 5, Day 2), and the Hessian with the second-order Taylor expansion (Week 5, Day 3). Eigenvalues, eigenvectors, the spectral theorem and powers acting on eigenvectors (Week 3, Day 4). The condition number (Week 3, Day 5). A difference equation $x_{k+1}=ax_k$ and the condition $\lvert a\rvert<1$ for decay (Week 7, Day 4).

## Study notes

### 1. Downhill, one step at a time

Training a model means choosing parameters $x$ that make a loss $f(x)$ small. For most losses you cannot solve for the minimum in closed form, so you improve a guess repeatedly. A small move $d$ changes $f$ by about $\nabla f(x)^\top d$. Among all moves of a given length, this change is most negative when $d$ points opposite to $\nabla f(x)$: that is steepest ascent (Week 5, Day 2) with the sign reversed.

> **Definition 11.1 (Gradient descent).** Let $f:\mathbb{R}^n\to\mathbb{R}$ be differentiable, let $x_0\in\mathbb{R}^n$ and let $\eta>0$. *Gradient descent* with *step size* $\eta$ is the iteration
>
> $$x_{k+1}=x_k-\eta\,\nabla f(x_k),\qquad k=0,1,2,\dots$$

In machine learning $\eta$ is called the learning rate. With $d=-\eta\nabla f(x)$ the predicted change in $f$ is $-\eta\lVert\nabla f(x)\rVert^2$. The prediction is good only for small $\eta$, because it ignores curvature. The rest of today asks how small "small" must be.

### 2. Convexity: when a stationary point is the answer

> **Definition 11.2 (Convex function).** A function $f:\mathbb{R}^n\to\mathbb{R}$ is *convex* if for all $x,y\in\mathbb{R}^n$ and all $\theta\in[0,1]$
>
> $$f(\theta x+(1-\theta)y)\le\theta f(x)+(1-\theta)f(y).$$
>
> It is *strictly convex* if the inequality is strict whenever $x\neq y$ and $0<\theta<1$.

In words: the chord between two points of the graph never dips below the graph. Recall that a symmetric matrix $M$ is *positive semidefinite* if $d^\top Md\ge0$ for every $d$, which means that all its eigenvalues are at least $0$, and *positive definite* if $d^\top Md>0$ for every $d\neq0$ (Week 5, Day 3).

> **Theorem 11.3 (Tests for convexity).** Let $f:\mathbb{R}^n\to\mathbb{R}$ have continuous second partial derivatives, with Hessian $H(x)$. The following three statements are equivalent.
>
> (i) $f$ is convex.
>
> (ii) $f(y)\ge f(x)+\nabla f(x)^\top(y-x)$ for all $x,y$: the graph lies above every tangent plane.
>
> (iii) $H(x)$ is positive semidefinite at every $x$.
>
> If $H(x)$ is positive definite at every $x$, then $f$ is strictly convex.

*Proof.* (i) gives (ii): put $d=y-x$. For $0<t\le1$ convexity gives $f(x+td)\le(1-t)f(x)+tf(y)$, that is $\bigl(f(x+td)-f(x)\bigr)/t\le f(y)-f(x)$. Let $t\to0$. By the chain rule along a path (Week 5, Day 2) the left side tends to $\nabla f(x)^\top d$.

(ii) gives (i): let $z=\theta x+(1-\theta)y$. Apply (ii) from $z$ to $x$ and from $z$ to $y$, multiply by $\theta$ and $1-\theta$, and add. The gradient terms add to $\nabla f(z)^\top\bigl(\theta x+(1-\theta)y-z\bigr)=0$, which leaves $\theta f(x)+(1-\theta)f(y)\ge f(z)$.

(iii) gives (ii): by the second-order Taylor expansion with remainder (Week 5, Day 3), with $d=y-x$ and some $\tau\in(0,1)$,
$$f(y)=f(x)+\nabla f(x)^\top d+\tfrac12\,d^\top H(x+\tau d)\,d,$$
and the last term is at least $0$.

(ii) gives (iii): suppose $d^\top H(x)d<0$ for some $x$ and $d$. The second derivatives are continuous, so $d^\top H(x+td)\,d<0$ for all $t\in[0,s]$ with some $s>0$. The same expansion for the step $sd$ then gives $f(x+sd) < f(x)+\nabla f(x)^\top(sd)$, against (ii).

For the last statement, the expansion shows that (ii) is strict whenever $y\neq x$. In the step "(ii) gives (i)", $x\neq y$ and $0<\theta<1$ make both $x$ and $y$ differ from $z$, so the result is strict too. $\square$

> **Corollary 11.4 (A stationary point of a convex function is a global minimiser).** Let $f$ be as in Theorem 11.3, convex, with $\nabla f(x^\ast)=0$. Then $f(y)\ge f(x^\ast)$ for every $y$. If $f$ is strictly convex, $x^\ast$ is the only minimiser.

*Proof.* Put $x=x^\ast$ in Theorem 11.3(ii): the gradient term vanishes. If two different points both had the smallest value, strict convexity would give their midpoint a smaller one. $\square$

Without convexity a zero gradient proves little. The function $f(x,y)=x^2-y^2$ has $\nabla f=0$ at the origin, but $f(0,y)=-y^2$ is negative for $y\neq0$, so the origin is a saddle, not a minimum.

### 3. The quadratic model

The simplest convex loss with curvature is a quadratic.

> **Proposition 11.5 (The quadratic model).** Let $H$ be a symmetric positive definite $n\times n$ matrix, $b\in\mathbb{R}^n$, $c\in\mathbb{R}$ and $f(x)=\tfrac12x^\top Hx-b^\top x+c$. Then $\nabla f(x)=Hx-b$, the Hessian is $H$ at every point, $f$ is strictly convex, its only minimiser is $x^\ast=H^{-1}b$, and for every $x$
>
> $$f(x)-f(x^\ast)=\tfrac12\,(x-x^\ast)^\top H\,(x-x^\ast).$$

*Proof.* Differentiating, and using $H^\top=H$, gives the gradient $Hx-b$ and then the Hessian $H$. So $f$ is strictly convex by Theorem 11.3. The matrix $H$ is invertible, since $Hv=0$ gives $v^\top Hv=0$ and hence $v=0$. So $x^\ast=H^{-1}b$ is the only stationary point, and Corollary 11.4 applies. For the identity put $x=x^\ast+e$ and expand: $f(x^\ast+e)=f(x^\ast)+e^\top(Hx^\ast-b)+\tfrac12e^\top He$, and the middle term is zero. $\square$

Least squares (Week 3, Day 2) with independent columns is the case $H=A^\top A$, $b=A^\top y$, and $Hx^\ast=b$ are the normal equations. Near a minimum of a smooth loss where the Hessian is positive definite, the second-order Taylor expansion has this form, so the quadratic is a model of the final stretch of training.

### 4. The error recurrence

Let $e_k=x_k-x^\ast$ be the *error*.

> **Theorem 11.6 (The error recurrence).** Let $f$ be as in Proposition 11.5 and let $x_k$ come from gradient descent with step size $\eta$. Then:
>
> (i) $e_{k+1}=(I-\eta H)\,e_k$, so $e_k=(I-\eta H)^ke_0$.
>
> (ii) Let $q_1,\dots,q_n$ be orthonormal eigenvectors of $H$, $Hq_i=\lambda_iq_i$, and $e_0=\sum_ic_iq_i$. Then
>
> $$e_k=\sum_{i=1}^nc_i\,(1-\eta\lambda_i)^kq_i,\qquad\lVert e_k\rVert^2=\sum_{i=1}^nc_i^2\,(1-\eta\lambda_i)^{2k}.$$

*Proof.* (i) Because $Hx^\ast=b$, the gradient is $\nabla f(x_k)=Hx_k-Hx^\ast=He_k$. Subtract $x^\ast$ from both sides of $x_{k+1}=x_k-\eta He_k$, then use induction. (ii) Orthonormal eigenvectors exist by the spectral theorem (Week 3, Day 4). Since $(I-\eta H)q_i=(1-\eta\lambda_i)q_i$, powers act on $q_i$ by powers of $1-\eta\lambda_i$. The length follows because the $q_i$ are orthonormal. $\square$

This is a linear difference equation (Week 7, Day 4). Each eigen-direction of the Hessian is a separate scalar problem, multiplied at every step by its own factor $1-\eta\lambda_i$.

### 5. The range of step sizes

> **Theorem 11.7 (Which step sizes converge).** Let $f$ be as in Proposition 11.5, let $\lambda_{\max}$ be the largest eigenvalue of $H$, and let $\eta>0$. Then $x_k\to x^\ast$ from every start exactly when
>
> $$\eta<\frac{2}{\lambda_{\max}}.$$

*Proof.* For $\lambda>0$, $\lvert1-\eta\lambda\rvert<1$ means $-1<1-\eta\lambda<1$, that is $0<\eta\lambda<2$. If $\eta<2/\lambda_{\max}$ this holds for every eigenvalue, so every term of $\lVert e_k\rVert^2$ in Theorem 11.6 tends to $0$. If $\eta\ge2/\lambda_{\max}$, start with $e_0$ equal to a unit eigenvector for $\lambda_{\max}$: then $\lVert e_k\rVert=\lvert1-\eta\lambda_{\max}\rvert^k\ge1$. $\square$

The **stiffest** direction, the one with the largest curvature, sets the limit. At $\eta=2/\lambda_{\max}$ its factor is exactly $-1$: the step jumps over the bottom of the valley to a point as high as the start, and repeats this for ever. For a larger $\eta$ that component grows at every step and the iteration diverges.

### 6. The best step size and the rate

The slowest direction decides how fast the whole error falls.

> **Definition 11.8 (Contraction factor, condition number).** Let $H$ be symmetric positive definite with smallest eigenvalue $m=\lambda_{\min}$ and largest eigenvalue $L=\lambda_{\max}$. The *contraction factor*, or *rate*, of gradient descent with step $\eta$ is $\rho(\eta)=\max_i\lvert1-\eta\lambda_i\rvert$. The *condition number* of $H$ is $\kappa=L/m$.

This $\kappa$ is the condition number of Week 3, Day 5, because the singular values of a symmetric positive definite matrix are its eigenvalues. Theorem 11.6(ii) gives $\lVert e_k\rVert\le\rho(\eta)^k\lVert e_0\rVert$, with equality when $e_0$ is an eigenvector that attains the maximum.

> **Theorem 11.9 (Best fixed step size).** In the setting of Definition 11.8, $\rho(\eta)$ is smallest at exactly one step size,
>
> $$\eta^\ast=\frac{2}{m+L},\qquad\text{where}\qquad\rho(\eta^\ast)=\frac{L-m}{L+m}=\frac{\kappa-1}{\kappa+1}.$$

*Proof.* For fixed $\eta$ the function $\lambda\mapsto\lvert1-\eta\lambda\rvert$ is the absolute value of a straight line, so on $[m,L]$ it is largest at an end: $\rho(\eta)=\max\bigl(\lvert1-\eta m\rvert,\lvert1-\eta L\rvert\bigr)$. At $\eta^\ast$ the two numbers are $1-\eta^\ast m=\frac{L-m}{L+m}$ and $1-\eta^\ast L=-\frac{L-m}{L+m}$. Call this size $\rho^\ast$. If $\eta<\eta^\ast$, then $\rho(\eta)\ge1-\eta m>1-\eta^\ast m=\rho^\ast$. If $\eta>\eta^\ast$, then $\rho(\eta)\ge\eta L-1>\eta^\ast L-1=\rho^\ast$. $\square$

So the best step is where the two curves $\lvert1-\eta m\rvert$ and $\lvert1-\eta L\rvert$ cross, with the large-curvature factor negative. Figure 11.1 (left) shows this for $m=1$, $L=9$.

![Left: the contraction factor as a function of the step size for Hessian eigenvalues 1 and 9, with a V-shaped minimum at step size 0.2 and divergence above 0.222. Right: error norm against step number on a log axis for three step sizes: two straight falling lines, and one curve that dips and then rises](../../assets/figures/w11/d1-rate.svg)

*Figure 11.1. Left: $\rho(\eta)$ for the eigenvalues $1$ and $9$. Right: $\lVert e_k\rVert$ on a log axis from $e_0=(4,1)^\top$. A straight line means a constant factor per step, and a steeper line means a smaller factor.*

If $\kappa=1$, then $\rho^\ast=0$ and one step lands on the minimiser. If $\kappa$ is large, then $\rho^\ast\approx1-2/\kappa$ and progress per step is tiny. A large $\kappa$ means that the loss is a long narrow valley: a step size small enough to be safe across the valley is far too small along it. Figure 11.2 shows this.

![Contour ellipses of a quadratic with eigenvalues 1 and 9, and two gradient-descent paths from the same start: a small step that creeps along the valley and a larger step that zigzags across it and gets much closer to the minimiser](../../assets/figures/w11/d1-paths.svg)

*Figure 11.2. Gradient descent on $f=\tfrac12(x^2+9y^2)$, $14$ steps from the same start. The small step ($\eta=0.05$) is safe but slow along the long axis. The best step ($\eta=0.2$) jumps across the short axis at every step, shrinking that component by $0.8$ each time.*

### 7. How many steps?

> **Corollary 11.10 (Number of steps).** Suppose $0<\rho(\eta)<1$ and $R>1$. Every whole number
>
> $$k\ge\frac{\ln R}{\ln(1/\rho(\eta))}$$
>
> gives $\lVert e_k\rVert\le\lVert e_0\rVert/R$.

*Proof.* We have $\lVert e_k\rVert\le\rho^k\lVert e_0\rVert$, and $\rho^k\le1/R$ is the same as $k\ln(1/\rho)\ge\ln R$. $\square$

Round up, never down. For the worst start the smallest such $k$ is also needed. With the best step, $\ln(1/\rho^\ast)\approx2/\kappa$ when $\kappa$ is large, so the number of steps grows in proportion to $\kappa$.

### 8. Worked example 1: a Hessian that is not diagonal

Take $f(x,y)=x^2+xy+y^2-3x$, that is $H=\begin{pmatrix}2&1\\1&2\end{pmatrix}$ and $b=(3,0)^\top$.

1. Gradient: $\nabla f=(2x+y-3,\ x+2y)^\top=Hx-b$.
2. Eigenvalues of $H$: the trace is $4$ and the determinant is $3$, so $\lambda=1$ with eigenvector $(1,-1)^\top$ and $\lambda=3$ with eigenvector $(1,1)^\top$. Both are positive, so $f$ is strictly convex.
3. Minimiser: $x^\ast=H^{-1}b=\tfrac13\begin{pmatrix}2&-1\\-1&2\end{pmatrix}(3,0)^\top=(2,-1)^\top$. Check: $Hx^\ast=(4-1,\ 2-2)^\top=b$. Also $f(x^\ast)=4-2+1-6=-3$.
4. Best step: $\eta^\ast=\tfrac{2}{1+3}=\tfrac12$ and $\rho^\ast=\tfrac{3-1}{3+1}=\tfrac12$. Then $I-\tfrac12H=\begin{pmatrix}0&-\tfrac12\\-\tfrac12&0\end{pmatrix}$, with eigenvalues $\pm\tfrac12$.
5. Start at $x_0=(0,0)^\top$, so $e_0=(-2,1)^\top$. One step: $e_1=(I-\tfrac12H)e_0=(-\tfrac12,1)^\top$, hence $x_1=x^\ast+e_1=(\tfrac32,0)^\top$. Check directly: $\nabla f(x_0)=(-3,0)^\top$, so $x_1=0-\tfrac12(-3,0)^\top=(\tfrac32,0)^\top$. Then $f(x_1)=\tfrac94-\tfrac92=-\tfrac94$, down from $f(x_0)=0$ towards $-3$.
6. Both factors have size exactly $\tfrac12$, so the error norm halves at every step: $\lVert e_0\rVert=\sqrt5$, $\lVert e_1\rVert=\sqrt{5/4}$, $\lVert e_2\rVert=\sqrt{5/16}$.

### 9. Worked example 2: counting steps

Let $H=\operatorname{diag}(1,9)$, so $\kappa=9$. The range that converges is $0<\eta<\tfrac29\approx0.222$. The best step is $\eta^\ast=\tfrac2{10}=0.2$, with factors $1-0.2=0.8$ and $1-1.8=-0.8$, so $\rho^\ast=0.8=\tfrac{9-1}{9+1}$. To cut the error by $R=100$ take $k\ge\ln100/\ln1.25=20.64$, so $21$ steps. With the smaller step $\eta=0.05$ the factors are $0.95$ and $0.55$, so $\rho=0.95$, and Corollary 11.10 asks for $90$ steps. A direct count from $e_0=(4,1)^\top$ also gives $90$. The step $\eta=0.23$, above $\tfrac29$, gives the factor $1-9(0.23)=-1.07$, and the error grows.

### 10. Check it by computer

```python
import numpy as np

H = np.array([[2.0, 1.0], [1.0, 2.0]]); b = np.array([3.0, 0.0])
xstar = np.linalg.solve(H, b)
eta, x = 0.5, np.zeros(2)
print(np.linalg.eigvalsh(np.eye(2) - eta * H))   # the two contraction factors
for k in range(1, 5):
    x = x - eta * (H @ x - b)                      # one gradient step
    e = x - xstar
    print(k, x, np.linalg.norm(e) * 2**k / np.sqrt(5))   # 1.0 each time
```

The last number is $1$ at every step because $\lVert e_k\rVert=\sqrt5/2^k$ exactly in this example.

## Today's work

<!-- plan:start -->
**Watch:** W11V1. **Read:** W11R1, sections 3.1 and 9.3.

**Task.** (a) For $f(x,y)=x^2+2y^2$ find the gradient, Hessian, and global minimiser. From $(1,1)$ take one gradient-descent step of size $\frac14$ and compare $f$ before and after. (b) Write the update on the error $e_k$ (the distance from the minimiser) as $e_{k+1}=(I-\eta H)e_k$. Find the range of $\eta$ for which the error shrinks in every direction and the step size that shrinks it fastest, with the resulting rate. (c) For $f=\frac12(x^2+100y^2)$ the rate is $(\kappa-1)/(\kappa+1)$ with $\kappa=100$. How many steps cut the error by a factor $1000$?

**Check.** (a) Gradient $(2x,4y)$, Hessian $\mathrm{diag}(2,4)$, minimiser $(0,0)$. The new point is $(\frac12,0)$; $f$ falls from $3$ to $\frac14$. (b) The factors are $1-2\eta$ and $1-4\eta$, so the error shrinks for $0<\eta<\frac12$. The fastest rate is at $\eta=\frac13$, where both factors have magnitude $\frac13$. (c) $\frac{99}{101}$ per step. Since $\ln1000/\ln\frac{101}{99}\approx345.4$, you need $346$ steps.

**Keep:** The recurrence, the convergence range, and the best step size, with the eigenvalues of $H$ named.
<!-- plan:end -->

## Practice with solutions

Work each problem on paper before opening the solution.

**A1 (routine).** For $f(x,y)=3x^2+y^2-6x+2y+7$ find the gradient, the Hessian, the minimiser and the minimum value. Take one gradient step of size $\tfrac18$ from the origin and compare $f$ before and after.

<details markdown="1">
<summary>Solution</summary>

$\nabla f=(6x-6,\ 2y+2)^\top$ and $H=\operatorname{diag}(6,2)$, with positive eigenvalues, so $f$ is strictly convex. Setting the gradient to zero gives $x^\ast=(1,-1)^\top$ and $f(x^\ast)=3+1-6-2+7=3$. At the origin $f=7$ and $\nabla f=(-6,2)^\top$. The step gives $(0,0)^\top-\tfrac18(-6,2)^\top=(\tfrac34,-\tfrac14)^\top$, where $f=\tfrac{27}{16}+\tfrac1{16}-\tfrac92-\tfrac12+7=\tfrac{15}4$. The value fell from $7$ towards the minimum $3$.

</details>

**A2 (routine).** A quadratic has $H=\operatorname{diag}(2,8)$. Give the range of $\eta$ for which gradient descent converges, the best $\eta$ and its rate, and a number of steps that cuts the error to at most $1\%$ of its starting size.

<details markdown="1">
<summary>Solution</summary>

$\lambda_{\max}=8$, so $0<\eta<\tfrac28=\tfrac14$. The best step is $\eta^\ast=\tfrac2{2+8}=\tfrac15$ with factors $1-\tfrac25=\tfrac35$ and $1-\tfrac85=-\tfrac35$, so $\rho^\ast=\tfrac35=\tfrac{\kappa-1}{\kappa+1}$ with $\kappa=4$. We need $(\tfrac35)^k\le0.01$: $k\ge\ln100/\ln(5/3)=9.02$, so $10$ steps. Check: $(0.6)^9=0.0101$ is still above $0.01$, and $(0.6)^{10}=0.0060$ is below it.

</details>

**B1 (standard).** Let $H=\begin{pmatrix}4&1\\1&4\end{pmatrix}$ and $b=(5,10)^\top$. Find $x^\ast$ and the eigenvalues of $H$. With $\eta=\tfrac15$ and $x_0=(0,0)^\top$, compute $x_1$ directly and then again through $e_1=(I-\eta H)e_0$, and confirm that they agree.

<details markdown="1">
<summary>Solution</summary>

$x^\ast=H^{-1}b=\tfrac1{15}\begin{pmatrix}4&-1\\-1&4\end{pmatrix}(5,10)^\top=\tfrac1{15}(10,35)^\top=(\tfrac23,\tfrac73)^\top$. The eigenvalues are $4\pm1$, that is $3$ and $5$. Directly: $\nabla f(x_0)=Hx_0-b=(-5,-10)^\top$, so $x_1=(1,2)^\top$. Through the error: $e_0=-x^\ast=(-\tfrac23,-\tfrac73)^\top$ and $I-\tfrac15H=\tfrac15\begin{pmatrix}1&-1\\-1&1\end{pmatrix}$, so $e_1=(\tfrac13,-\tfrac13)^\top$ and $x_1=x^\ast+e_1=(1,2)^\top$. The two routes agree.

</details>

**C1 (stretch: rescaling a variable).** For $f=\tfrac12(x^2+16y^2)$ find the rate with the best step and the number of steps that cuts the error by a factor $100$. Then substitute $u=4y$, find the condition number of $f$ in the variables $(x,u)$, and say what one gradient step with $\eta=1$ does there.

<details markdown="1">
<summary>Solution</summary>

$\kappa=16$, so $\rho^\ast=\tfrac{15}{17}$ and $k\ge\ln100/\ln(17/15)=36.8$, so $37$ steps. Since $16y^2=u^2$, the function is $f=\tfrac12(x^2+u^2)$, with Hessian $I$ and $\kappa=1$. The gradient is $(x,u)^\top$, and the step $(x,u)^\top-1\cdot(x,u)^\top=(0,0)^\top$ lands on the minimiser in one move. The only change was a rescaling of one coordinate. Rescaling inputs so that the curvatures are similar (standardising features) often lowers $\kappa$ and speeds up gradient descent.

</details>

**D1 (find the error).** A student has $H=\operatorname{diag}(2,10)$ and writes: "The factors are $1-2\eta$ and $1-10\eta$. Both are smaller than $1$ in size when $\eta<1$, so every $\eta<1$ converges." Find the mistake and give the correct range, with a value of $\eta$ that shows the claim is false.

<details markdown="1">
<summary>Solution</summary>

The condition $\lvert1-\eta\lambda\rvert<1$ means $0<\eta\lambda<2$, so $\eta<2/\lambda$, and the *largest* eigenvalue gives the tightest limit. The student used $2/\lambda_{\min}=1$. The correct range is $0<\eta<\tfrac2{10}=0.2$. Counterexample: $\eta=0.5$ is below $1$ and gives the factors $0$ and $1-5=-4$, so the second component is multiplied by $-4$ at every step and the iteration diverges.

</details>

**E1 (transfer: convex or not?).** Is $f(x,y)=x^2+4xy+3y^2$ convex? Find its Hessian, its eigenvalues and its only stationary point, and say what kind of point it is.

<details markdown="1">
<summary>Solution</summary>

$H=\begin{pmatrix}2&4\\4&6\end{pmatrix}$ has trace $8$ and determinant $12-16=-4$, which is negative, so the eigenvalues have opposite signs: $4\pm2\sqrt5$, about $8.47$ and $-0.47$. By Theorem 11.3 the function is not convex. The gradient $(2x+4y,\ 4x+6y)^\top$ vanishes only at the origin. There $f(1,0)=1$ is positive but $f(3,-2)=9-24+12=-3$ is negative, so the origin is a saddle point, not a minimum.

</details>

## Common mistakes

- **Using the smallest eigenvalue for the step limit.** The limit is $2/\lambda_{\max}$. You notice it when your "safe" step makes the error grow along the steepest direction.
- **Forgetting that the factor can be negative.** A factor such as $-0.8$ shrinks that component by $0.8$ per step but flips its sign: the iterate jumps across the valley. Only the size $\lvert1-\eta\lambda\rvert$ counts.
- **Quoting the best rate for another step.** $(\kappa-1)/(\kappa+1)$ belongs to $\eta^\ast=2/(\lambda_{\min}+\lambda_{\max})$ only. For any other $\eta$ compute $\max_i\lvert1-\eta\lambda_i\rvert$.
- **Rounding the step count down.** $k\ge20.64$ means $21$ steps. After $20$ steps the factor $0.8^{20}=0.0115$ has not yet reached $0.01$.
- **Treating a zero gradient as a minimum.** For a convex function it is a minimum. Otherwise check the signs of the Hessian eigenvalues.

## Why it matters

The quadratic is the smallest model of a loss surface, and the rate $(\kappa-1)/(\kappa+1)$ says why badly scaled problems train slowly (Train). The same recurrence appears when a controller or a simulator repeats a correction step, where $\eta\lambda_{\max}<2$ is a stability limit (Ctrl, Sim). Standardising inputs often lowers $\kappa$ and is a cheap way to make training faster (Train, Inf). Day 2 shows how momentum improves the dependence on $\kappa$.

## Self-test

1. For symmetric $H$, write the gradient and the Hessian of $f(x)=\tfrac12x^\top Hx-b^\top x$.
2. If $H$ has eigenvalues $1$ and $4$, for which $\eta$ does gradient descent converge? What is the best $\eta$ and its rate?
3. What does $e_k=(I-\eta H)^ke_0$ tell you about the error in the direction of the eigenvector with eigenvalue $\lambda_i$?
4. If $\kappa=1$, how many steps does gradient descent need with the best step?
5. At $\eta=2/\lambda_{\max}$, what happens to the error in the stiffest direction?

<details markdown="1">
<summary>Answers</summary>

1. $\nabla f=Hx-b$, and the Hessian is $H$.
2. $0<\eta<\tfrac24=\tfrac12$. The best step is $\eta^\ast=\tfrac25$ and the rate is $\tfrac{4-1}{4+1}=\tfrac35$.
3. It is multiplied by $1-\eta\lambda_i$ at each step, so it is $(1-\eta\lambda_i)^k$ times its starting size.
4. One step, because $\rho^\ast=0$.
5. The factor is $-1$: the component keeps its size and changes sign at every step, so there is no convergence.

</details>

## Teacher's notes

<details markdown="1">
<summary>Teacher's notes</summary>

**Emphasise.** One chain of three facts does all the work: $\nabla f=He$, hence $e_{k+1}=(I-\eta H)e_k$, hence the factors $1-\eta\lambda_i$. Students who see that each eigen-direction is its own scalar recurrence from Week 7 stop treating gradient descent as mysterious. Say plainly that the step size limit comes from the largest curvature and the speed from the smallest.

**Board plan (about 25 minutes).** Draw a narrow valley with ellipses. Write $f=\tfrac12x^\top Hx-b^\top x$ and derive $\nabla f=He$ in two lines. Draw the graph of $\max_i\lvert1-\eta\lambda_i\rvert$ against $\eta$ with the two curves crossing at the minimum, and read $\eta^\ast$ off the crossing.

**Ask.** Before any computation, ask which direction of the valley limits the step and which limits the speed. Ask what happens when the factor $1-\eta\lambda$ is negative; students who say "it diverges" have confused sign with size.

**Spot the misconception.** Anyone who writes the range as $\eta<2/\lambda_{\min}$, or who quotes $(\kappa-1)/(\kappa+1)$ for an arbitrary $\eta$. Ask them to substitute a concrete $\eta$ into each factor.

**If time is short.** State Theorem 11.3 and prove only that a positive semidefinite Hessian puts the graph above its tangent planes. Do A2, B1 and D1 in class and set C1 as homework.

</details>

## Go further

- Use $f(x)-f(x^\ast)=\tfrac12e^\top He$ to show that for $0<\eta<2/\lambda_{\max}$ the loss falls at every step while $e_k\neq0$. Find the largest factor by which $f(x_k)-f(x^\ast)$ can be multiplied in one step, and compare it with the factor for $\lVert e_k\rVert$.
- Explain why $\eta=1/\lambda_{\max}$ always converges, and find the rate it gives when $\kappa=9$.
- Resource W11R1, section 9.3, treats gradient descent with a line search for more general convex functions. Find the constants that play the part of $\lambda_{\min}$ and $\lambda_{\max}$, and compare its statement with Theorem 11.9.
