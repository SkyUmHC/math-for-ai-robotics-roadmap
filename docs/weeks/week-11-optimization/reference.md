# Week 11 reference sheet

This sheet collects the notation, definitions, results and formulas of Week 11 in one place, with the numbering used in the day pages. It adds no new mathematics: every item is taught in the lesson named next to it, and proved there unless the entry says otherwise.

## Notation

| Symbol | Meaning | First used |
|---|---|---|
| $\nabla f$, $H$ | Gradient and Hessian | Day 1 |
| $\eta$ | Step size, also called the learning rate | Day 1 |
| $x^*$, $e_k=x_k-x^*$ | Minimiser and error | Day 1 |
| $\lambda_i$, $q_i$ | Eigenvalues and orthonormal eigenvectors of $H$ | Day 1 |
| $m$, $L$, $\kappa=L/m$ | Smallest and largest eigenvalue, condition number | Day 1 |
| $\rho(\eta)$ | Contraction factor, or rate | Day 1 |
| $\theta_t$, $g_t$, $v_t$, $\beta$ | Parameter, gradient, velocity, momentum parameter | Day 2 |
| $\mu$, $L$ | Bounds on the eigenvalues of $H$ in tuned momentum | Day 2 |
| $\ell_i$, $N$, $B$, $g_B$ | Sample loss, number of samples, batch size, batch gradient | Day 3 |
| $E[\cdot]$, $\operatorname{Var}$, $\sigma^2$ | Expectation, variance, variance of one sample gradient | Day 3 |
| $m_t$, $v_t$, $\beta_1$, $\beta_2$, $\varepsilon$ | Moment averages of Adam and its constants | Day 3 |
| $\hat\theta$, $\operatorname{MSE}$ | Estimator and mean squared error | Day 4 |
| $\lambda$, $S_\lambda$ | Penalty strength and soft-thresholding | Day 4 |
| $\tau^2$, $\sigma^2$, $\beta$ | Noise variance, Gaussian prior variance, Laplace prior scale | Day 4 |
| $h_j$, $g_i$, $C$ | Equality and inequality constraints, feasible set | Day 5 |
| $\lambda$, $\mu_i$, $\nu_j$ | Lagrange and KKT multipliers | Day 5 |
| $P_C$ | Projection onto the set $C$ | Day 5 |

Several letters change meaning during the week. $\lambda$ is an eigenvalue, then a penalty strength, then a multiplier. $v_t$ is the velocity on Day 2 and the average of squared gradients in Adam. $\mu$ is a lower eigenvalue bound on Day 2, a mean on Day 4 and a KKT multiplier on Day 5. Read the sentence that introduces each one.

## Definitions

- **Definition 11.1 (Gradient descent)**, Day 1: for differentiable $f$, a start $x_0$ and $\eta > 0$, the iteration $x_{k+1}=x_k-\eta\nabla f(x_k)$.
- **Definition 11.2 (Convex function)**, Day 1: $f(\theta x+(1-\theta)y)\le\theta f(x)+(1-\theta)f(y)$ for all $x,y$ and all $\theta\in[0,1]$. Strictly convex if the inequality is strict whenever $x\neq y$ and $0 < \theta < 1$.
- **Definition 11.8 (Contraction factor, condition number)**, Day 1: for symmetric positive definite $H$ with smallest eigenvalue $m$ and largest $L$: $\rho(\eta)=\max_i\lvert1-\eta\lambda_i\rvert$ and $\kappa=L/m$.
- **Definition 11.11 (Gradient descent with momentum)**, Day 2: $\eta > 0$, $0\le\beta < 1$, $v_0=0$, and for $t\ge1$: $g_t=\nabla f(\theta_{t-1})$, $v_t=\beta v_{t-1}+g_t$, $\theta_t=\theta_{t-1}-\eta v_t$.
- **Definition 11.16 (Minibatch gradient and SGD)**, Day 3: $g_B(w)=\frac1B\sum_{j=1}^B\nabla\ell_{I_j}(w)$ with random indices drawn with replacement, or without replacement when $B\le N$. SGD is $w_{k+1}=w_k-\eta g_B(w_k)$ with a new independent draw at every step.
- **Definition 11.17 (Expectation, variance, unbiased)**, Day 3: $E[X]=\sum_ip_ix_i$, $\operatorname{Var}X=E\lVert X-E[X]\rVert^2$, and an estimate $X$ of a fixed $g$ is unbiased if $E[X]=g$.
- **Definition 11.21 (Adam)**, Day 3: $\eta > 0$, $\beta_1\in[0,1)$, $\beta_2\in(0,1)$, $\varepsilon\ge0$, $m_0=v_0=0$, all operations component by component: $m_t=\beta_1m_{t-1}+(1-\beta_1)g_t$, $v_t=\beta_2v_{t-1}+(1-\beta_2)g_t^2$, $\hat m_t=m_t/(1-\beta_1^t)$, $\hat v_t=v_t/(1-\beta_2^t)$ and $\theta_t=\theta_{t-1}-\eta\,\hat m_t/(\sqrt{\hat v_t}+\varepsilon)$. The usual values are $\beta_1=0.9$, $\beta_2=0.999$ and $\varepsilon$ about $10^{-8}$.
- **Definition 11.24 (Estimator, bias, variance, mean squared error)**, Day 4: for a fixed unknown $\theta$ and an estimator $\hat\theta$ with $E[\hat\theta^2]$ finite: bias $E[\hat\theta]-\theta$, variance $E[(\hat\theta-E[\hat\theta])^2]$, mean squared error $E[(\hat\theta-\theta)^2]$.
- **Definition 11.28 (Penalised loss)**, Day 4: $f(w)+\lambda R(w)$ with $\lambda\ge0$. The $\ell_2$ penalty is $R(w)=\tfrac12\lVert w\rVert^2$ and the $\ell_1$ penalty is $R(w)=\lVert w\rVert_1$.
- **Definition 11.30 (Soft-thresholding)**, Day 4: for $\lambda\ge0$, $S_\lambda(z)$ equals $z-\lambda$ if $z > \lambda$, equals $0$ if $\lvert z\rvert\le\lambda$, and equals $z+\lambda$ if $z < -\lambda$. On a vector it acts entry by entry.
- **Definition 11.32 (ISTA step)**, Day 4: for differentiable $f$, $\eta > 0$, $\lambda\ge0$: $w_{k+1}=S_{\eta\lambda}(w_k-\eta\nabla f(w_k))$. The name ISTA is used when $f=\tfrac12\lVert Aw-b\rVert^2$.
- **Definition 11.34 (Posterior and MAP estimate)**, Day 4: posterior $p(w\mid D)\propto p(D\mid w)\,p(w)$. A MAP estimate is a $w$ at which it is largest.
- **Definition 11.36 (Constrained problem)**, Day 5: minimise $f(x)$ subject to $g_i(x)\le0$ and $h_j(x)=0$. The feasible set $C$ holds the points that satisfy every constraint; local and global minimisers are taken within $C$.
- **Definition 11.40 (KKT conditions)**, Day 5: stationarity $\nabla f+\sum_i\mu_i\nabla g_i+\sum_j\nu_j\nabla h_j=0$; feasibility $g_i\le0$, $h_j=0$; sign condition $\mu_i\ge0$; complementary slackness $\mu_ig_i=0$. The constraint $g_i$ is active where $g_i=0$.
- **Definition 11.44 (Projection and projected-gradient step)**, Day 5: $C$ is convex if it contains the segment between any two of its points. For nonempty closed convex $C$, $P_C(y)$ is the nearest point of $C$ to $y$, and the step is $x_{k+1}=P_C(x_k-\eta\nabla f(x_k))$.

## Results

- **Theorem 11.3 (Tests for convexity)**, Day 1. $f$ with continuous second partial derivatives. Equivalent: $f$ is convex; $f(y)\ge f(x)+\nabla f(x)^\top(y-x)$ for all $x,y$; $H(x)$ is positive semidefinite at every $x$. If $H(x)$ is positive definite everywhere, $f$ is strictly convex.
- **Corollary 11.4 (A stationary point of a convex function is a global minimiser)**, Day 1. $f$ as in Theorem 11.3, convex, $\nabla f(x^*)=0$. If $f$ is strictly convex, $x^*$ is the only minimiser.
- **Proposition 11.5 (The quadratic model)**, Day 1. $H$ symmetric positive definite, $f=\tfrac12x^\top Hx-b^\top x+c$: $\nabla f=Hx-b$, strictly convex, only minimiser $x^*=H^{-1}b$, and $f(x)-f(x^*)=\tfrac12(x-x^*)^\top H(x-x^*)$.
- **Theorem 11.6 (The error recurrence)**, Day 1. Gradient descent on that $f$: $e_{k+1}=(I-\eta H)e_k$. With orthonormal eigenvectors and $e_0=\sum c_iq_i$: $e_k=\sum c_i(1-\eta\lambda_i)^kq_i$ and $\lVert e_k\rVert^2=\sum c_i^2(1-\eta\lambda_i)^{2k}$.
- **Theorem 11.7 (Which step sizes converge)**, Day 1. Same $f$, $\eta > 0$: $x_k\to x^*$ from every start exactly when $\eta < 2/\lambda_{\max}$.
- **Theorem 11.9 (Best fixed step size)**, Day 1. $\rho(\eta)$ is smallest at exactly one step, $\eta^*=2/(m+L)$, where $\rho=(L-m)/(L+m)=(\kappa-1)/(\kappa+1)$.
- **Corollary 11.10 (Number of steps)**, Day 1. $0 < \rho(\eta) < 1$ and $R > 1$: every whole $k\ge\ln R/\ln(1/\rho)$ gives $\lVert e_k\rVert\le\lVert e_0\rVert/R$.
- **Proposition 11.12 (The velocity is a weighted sum of past gradients)**, Day 2. $v_t=\sum_{s=1}^t\beta^{t-s}g_s$. A steady $g$ gives $\frac{1-\beta^t}{1-\beta}g\to\frac{g}{1-\beta}$; alternating $\pm g$ gives a size tending to $\lVert g\rVert/(1+\beta)$.
- **Proposition 11.13 (Momentum on a quadratic)**, Day 2. $q$ a unit eigenvector of $H$ with eigenvalue $\lambda$, $c_t=q^\top(\theta_t-x^*)$: $c_1=(1-\eta\lambda)c_0$, and $c_t=(1+\beta-\eta\lambda)c_{t-1}-\beta c_{t-2}$ for $t\ge2$.
- **Theorem 11.14 (Stability and oscillation)**, Day 2. $0\le\beta < 1$, $\eta > 0$, $\lambda > 0$, $p(r)=r^2-(1+\beta-\eta\lambda)r+\beta$. (i) Both roots have modulus below $1$ exactly when $0 < \eta\lambda < 2(1+\beta)$. (ii) If $\beta > 0$ and $(1-\sqrt\beta)^2 < \eta\lambda < (1+\sqrt\beta)^2$, the roots are a non-real conjugate pair of modulus $\sqrt\beta$. (iii) At the two ends the root is repeated; outside the closed window the roots are real and different, and one exceeds $\sqrt\beta$ in size. (iv) On a positive definite quadratic, momentum converges from every start exactly when $\eta\lambda_{\max} < 2(1+\beta)$.
- **Theorem 11.15 (Tuned momentum on a quadratic)**, Day 2. Eigenvalues in $[\mu,L]$, $0 < \mu\le L$, $\kappa=L/\mu$, $\sqrt\beta=(\sqrt\kappa-1)/(\sqrt\kappa+1)$ and $\eta=4/(\sqrt L+\sqrt\mu)^2$: every root has modulus $\sqrt\beta$.
- **Proposition 11.18 (The minibatch gradient is unbiased)**, Day 3. With or without replacement, $E[g_B(w)]=\nabla L(w)$.
- **Theorem 11.19 (Variance of a minibatch gradient)**, Day 3. At a fixed $w$, $\sigma^2=\frac1N\sum\lVert\nabla\ell_i-\nabla L\rVert^2$. With replacement $\operatorname{Var}g_B=\sigma^2/B$. Without replacement, $N\ge2$ and $B\le N$: $\frac{\sigma^2}{B}\cdot\frac{N-B}{N-1}$.
- **Theorem 11.20 (Noise floor of constant-step SGD)**, Day 3. $\ell_i=\tfrac12(w-a_i)^2$, $\sigma^2$ the variance of the $a_i$, $0 < \eta < 2$, fixed $w_0$, batches with replacement, $e_k=w_k-\bar a$: $E[e_{k+1}^2]=(1-\eta)^2E[e_k^2]+\eta^2\sigma^2/B$ and $E[e_k^2]\to\eta\sigma^2/(B(2-\eta))$.
- **Proposition 11.22 (What the bias correction does)**, Day 3. $\hat m_t$ and $\hat v_t$ are weighted averages, with weights adding to $1$, of the gradients and of their squares. A constant $g$ gives $\hat m_t=g$, $\hat v_t=g^2$. Random gradients with common expectation $\bar g$ give $E[m_t]=(1-\beta_1^t)\bar g$ and $E[\hat m_t]=\bar g$.
- **Theorem 11.23 (The first step, and the scale of the gradient)**, Day 3. In a component with $\varepsilon > 0$ or $g_1\neq0$, $\theta_1-\theta_0=-\eta g_1/(\lvert g_1\rvert+\varepsilon)$, of size at most $\eta$, and equal to $\eta$ when $\varepsilon=0$. With $\varepsilon=0$ and $g_1\neq0$, multiplying all gradients of a component by $s > 0$ leaves its steps unchanged.
- **Theorem 11.25 (Bias-variance decomposition)**, Day 4. $E[\hat\theta^2]$ finite: $E[(\hat\theta-\theta)^2]=\operatorname{bias}^2+\operatorname{Var}\hat\theta$.
- **Corollary 11.26 (Error of a prediction)**, Day 4. $y=\theta+\varepsilon$ with noise of mean $0$, variance $\tau^2$, independent of the data: $E[(y-\hat\theta)^2]=\tau^2+\operatorname{bias}^2+\operatorname{Var}\hat\theta$.
- **Proposition 11.27 (A shrunk estimator)**, Day 4. $E[\bar x]=\mu$, $\operatorname{Var}\bar x=s^2 > 0$, fixed $c$: $\operatorname{MSE}(c)=(c-1)^2\mu^2+c^2s^2$, smallest at $c^*=\mu^2/(\mu^2+s^2) < 1$, and below $s^2$ exactly when $2c^*-1 < c < 1$.
- **Theorem 11.29 (Ridge regression)**, Day 4. $A\in\mathbb{R}^{m\times n}$, $b\in\mathbb{R}^m$, $\lambda > 0$: $\tfrac12\lVert Aw-b\rVert^2+\tfrac\lambda2\lVert w\rVert^2$ has exactly one minimiser, $(A^\top A+\lambda I)^{-1}A^\top b$.
- **Theorem 11.31 (The $\ell_1$ problem in one variable)**, Day 4. Every real $z$, $\lambda\ge0$: $\tfrac12(w-z)^2+\lambda\lvert w\rvert$ has exactly one minimiser, $S_\lambda(z)$.
- **Theorem 11.33 (Fixed points of ISTA are minimisers)**, Day 4. $f$ convex and differentiable, $\lambda\ge0$, $\eta > 0$, $g=\nabla f(w^*)$. Equivalent: $w^*=S_{\eta\lambda}(w^*-\eta g)$; for every $j$, $g_j=-\lambda$ if $w^*_j > 0$, $g_j=\lambda$ if $w^*_j < 0$, $\lvert g_j\rvert\le\lambda$ if $w^*_j=0$; $w^*$ minimises $f+\lambda\lVert w\rVert_1$. That ISTA converges for $f=\tfrac12\lVert Aw-b\rVert^2$ and $0 < \eta\le1/\lambda_{\max}(A^\top A)$ is stated without proof.
- **Theorem 11.35 (Gaussian and Laplace priors)**, Day 4. $y=Aw+\varepsilon$, independent $N(0,\tau^2)$ noise, independent priors on the $w_j$. $N(0,\sigma^2)$ priors: the MAP estimate minimises $\tfrac12\lVert Aw-y\rVert^2+\tfrac\lambda2\lVert w\rVert^2$, $\lambda=\tau^2/\sigma^2$. Laplace priors $\frac1{2\beta}e^{-\lvert w_j\rvert/\beta}$: it minimises $\tfrac12\lVert Aw-y\rVert^2+\lambda\lVert w\rVert_1$, $\lambda=\tau^2/\beta$.
- **Theorem 11.37 (Lagrange multiplier)**, Day 5. $f,h$ with continuous partial derivatives, $x^*$ a local minimiser or maximiser on $h=0$, $\nabla h(x^*)\neq0$: $\nabla f(x^*)=\lambda\nabla h(x^*)$ for some $\lambda$, and $h(x^*)=0$. For a curved constraint the proof uses the implicit function theorem, stated without proof.
- **Proposition 11.38 (The multiplier is a price)**, Day 5. $x(c)$ a differentiable family of minimisers subject to $h=c$ with multiplier $\lambda(c)$: $p(c)=f(x(c))$ has $p'(c)=\lambda(c)$.
- **Proposition 11.39 (A penalty is a constraint in disguise)**, Day 5. $\lambda\ge0$: a minimiser $w^*$ of $f+\lambda R$ minimises $f$ subject to $R(w)\le R(w^*)$.
- **Theorem 11.41 (KKT is necessary on a box)**, Day 5. $f$ with continuous partial derivatives, $x^*$ a local minimiser on $l_j\le x_j\le u_j$, $l_j < u_j$: $\partial_jf$ is zero inside, at least zero at $l_j$, at most zero at $u_j$. So KKT holds.
- **Theorem 11.42 (KKT is necessary under Slater's condition)**, Day 5 (stated without proof). $f,g_i$ convex and differentiable, $h_j$ affine, some feasible point with every $g_i < 0$: every minimiser satisfies KKT.
- **Theorem 11.43 (KKT is sufficient for convex problems)**, Day 5. $f,g_i$ convex and differentiable, $h_j$ affine: a point satisfying KKT is a global minimiser.
- **Theorem 11.45 (Projection)**, Day 5. $C$ nonempty, closed, convex, $z\in C$: $z=P_C(y)$ exactly when $(y-z)^\top(x-z)\le0$ for all $x\in C$, and the nearest point is unique. On a box it clips each coordinate.
- **Theorem 11.46 (Where projected gradient stops)**, Day 5. $C$ as above, $f$ convex and differentiable, $\eta > 0$: $x^*$ minimises $f$ on $C$ exactly when $x^*=P_C(x^*-\eta\nabla f(x^*))$.

## Formulas and identities

**Gradient descent on a quadratic.**
$$e_{k+1}=(I-\eta H)e_k,\qquad0 < \eta < \frac2{\lambda_{\max}},\qquad\eta^*=\frac2{\lambda_{\min}+\lambda_{\max}},\qquad\rho^*=\frac{\kappa-1}{\kappa+1}.$$

**Least squares.** For $\tfrac12\lVert Aw-b\rVert^2$: gradient $A^\top(Aw-b)$ and Hessian $A^\top A$. With the penalty $\tfrac\lambda2\lVert w\rVert^2$ add $\lambda w$ and $\lambda I$. In the SVD of $A$,
$$w_\lambda=\sum_i\frac{\sigma_i}{\sigma_i^2+\lambda}\,(u_i^\top b)\,v_i.$$

**Momentum.** Velocity first, then parameter. Effective step for a steady gradient: $\eta/(1-\beta)$.

**Adam at step 1.** $m_1=(1-\beta_1)g_1$, $v_1=(1-\beta_2)g_1^2$, $\hat m_1=g_1$, $\hat v_1=g_1^2$.

**Shrinking one number.**
$$\ell_2:\ \frac z{1+\lambda},\qquad\ell_1:\ S_\lambda(z),\qquad\text{both penalties }\lambda\lvert w\rvert+\tfrac{\mu}2w^2:\ \frac{S_\lambda(z)}{1+\mu}.$$

**Weight decay.** A gradient step on $f+\tfrac\lambda2\lVert w\rVert^2$ is $w_{k+1}=(1-\eta\lambda)w_k-\eta\nabla f(w_k)$.

**Lagrangian.** Day 5 uses $L=f-\lambda h$ for one equality; in the KKT form the multiplier is $\nu=-\lambda$.

## Common pitfalls

- **Wrong:** "gradient descent converges when $\eta < 2/\lambda_{\min}$." **Right:** $\eta < 2/\lambda_{\max}$ (Theorem 11.7).
- **Wrong:** "a factor $1-\eta\lambda$ that is negative means divergence." **Right:** only its size matters; $-0.8$ converges (Theorem 11.6).
- **Wrong:** "the rate is $(\kappa-1)/(\kappa+1)$ whatever the step." **Right:** that holds at $\eta^*$ only; otherwise take $\max_i\lvert1-\eta\lambda_i\rvert$ (Theorem 11.9).
- **Wrong:** "the first velocity is $\beta\theta_0+g_1$." **Right:** $v_1=g_1$, because $v_0=0$ (Definition 11.11).
- **Wrong:** "momentum is always faster than plain descent." **Right:** in one direction with $\eta\lambda=0.6$ and $\beta=0.6$ the root size is about $0.775$, against a plain factor of $0.4$ (Theorem 11.14).
- **Wrong:** "an unbiased batch gradient is an accurate one." **Right:** its variance is $\sigma^2/B$ with replacement (Theorem 11.19).
- **Wrong:** "constant-step SGD converges to the minimiser." **Right:** the mean square error settles at a floor (Theorem 11.20).
- **Wrong:** "the first Adam step is $\eta m_1/\sqrt{v_1}$." **Right:** use $\hat m_1$ and $\hat v_1$; with the usual constants the uncorrected step is about $3.16$ times too large (Theorem 11.23).
- **Wrong:** "the estimator with the smaller variance is better." **Right:** compare squared bias plus variance (Theorem 11.25).
- **Wrong:** "the ISTA threshold is $\lambda$." **Right:** it is $\eta\lambda$ (Definition 11.32).
- **Wrong:** "$S_\lambda(z)=z-\lambda$." **Right:** only for $z > \lambda$ (Definition 11.30).
- **Wrong:** "an $\ell_2$ penalty sets small weights to zero." **Right:** it shrinks them by a factor (Theorem 11.29).
- **Wrong:** "$\lambda=\sigma^2/\tau^2$." **Right:** $\lambda=\tau^2/\sigma^2$: a wide prior gives a weak penalty (Theorem 11.35).
- **Wrong:** "every solution of $\nabla f=\lambda\nabla h$ is a minimum." **Right:** it is a candidate and may be a maximum (Theorem 11.37).
- **Wrong:** "a negative $\mu$ is acceptable." **Right:** it rejects the guess about which constraints are active (Definition 11.40).
- **Wrong:** "clip the unconstrained minimiser to solve a box problem." **Right:** this fails in general when the variables are coupled (Theorem 11.46).
