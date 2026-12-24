# Day 4: Bias-Variance, Regularization, and Soft-Thresholding

**Today's question.** When you pull a fitted number towards zero on purpose, what do you gain, what do you lose, and why does one penalty produce exact zeros while another does not?

**By the end of today you can:**

- split a mean squared error into squared bias and variance, and compare an estimator with a shrunk copy of it;
- find the minimiser of a squared loss with an $\ell_2$ penalty, for one number and for least squares;
- minimise $\tfrac12(w-z)^2+\lambda\lvert w\rvert$ by soft-thresholding and say when the answer is exactly zero;
- take proximal-gradient (ISTA) steps for an $\ell_1$ problem and test whether a point is a minimiser;
- derive the $\ell_2$ and $\ell_1$ penalties from a Gaussian and a Laplace prior.

**You need.** Gradient descent, the condition number and the tests for convexity (Day 1). Expectation and variance (Day 3). The normal equations of least squares (Week 3, Day 2). The SVD (Week 3, Day 5). The Gaussian density (Week 5, Day 5).

## Study notes

### 1. Two kinds of error

A fitted number is computed from a random sample, and another sample would give another number. So judge the rule that produces it, not one result.

> **Definition 11.24 (Estimator, bias, variance, mean squared error).** Let $\theta$ be a fixed unknown number. An *estimator* $\hat\theta$ of $\theta$ is a number computed from random data. Expectation $E$ and variance are probability-weighted averages, as on Day 3. Assume that $E[\hat\theta^2]$ is finite. Then
>
> $$\operatorname{bias}=E[\hat\theta]-\theta,\qquad\operatorname{Var}\hat\theta=E\bigl[(\hat\theta-E[\hat\theta])^2\bigr],\qquad\operatorname{MSE}=E\bigl[(\hat\theta-\theta)^2\bigr].$$

Bias is the error of the average answer, variance is the scatter of the answers around their own average, and the mean squared error (MSE) is the average squared distance from the truth.

Because expectation is linear, $\operatorname{Var}(cX)=c^2\operatorname{Var}X$ for a fixed $c$. Let $\bar x$ be the average of $n$ independent observations, each with mean $\mu$ and variance $\sigma^2$. Then $E[\bar x]=\mu$ and $\operatorname{Var}\bar x=\sigma^2/n$, the same calculation as for a minibatch gradient on Day 3.

> **Theorem 11.25 (Bias-variance decomposition).** For every estimator $\hat\theta$ of $\theta$ with $E[\hat\theta^2]$ finite,
>
> $$E\bigl[(\hat\theta-\theta)^2\bigr]=\operatorname{bias}^2+\operatorname{Var}\hat\theta.$$

*Proof.* Put $m=E[\hat\theta]$, so $\hat\theta-\theta=(\hat\theta-m)+(m-\theta)$, where the second bracket is a fixed number, the bias. Square and take expectations:

$$E[(\hat\theta-\theta)^2]=\operatorname{Var}\hat\theta+2(m-\theta)\,E[\hat\theta-m]+(m-\theta)^2,$$

and $E[\hat\theta-m]=0$. $\square$

> **Corollary 11.26 (Error of a prediction).** Let $y=\theta+\varepsilon$ be a new observation, where the noise $\varepsilon$ has mean $0$ and variance $\tau^2$ and is independent of the data behind $\hat\theta$. Then
>
> $$E\bigl[(y-\hat\theta)^2\bigr]=\tau^2+\operatorname{bias}^2+\operatorname{Var}\hat\theta.$$

*Proof.* Write $y-\hat\theta=\varepsilon+(\theta-\hat\theta)$ and square. By independence the cross term is $2E[\varepsilon]\,E[\theta-\hat\theta]=0$. Apply Theorem 11.25 to the last square. $\square$

The term $\tau^2$ is noise that no rule can remove. The other two depend on your choice, and lowering one often raises the other: a flexible model has small bias and large variance, a rigid one the reverse.

### 2. Shrinking on purpose

The average $\bar x$ is unbiased. Is it the best you can do? Try $c\,\bar x$ with a fixed factor $c$.

> **Proposition 11.27 (A shrunk estimator).** Let $E[\bar x]=\mu$ and $\operatorname{Var}\bar x=s^2>0$, and let $c$ be a fixed number. As an estimator of $\mu$, $c\bar x$ has bias $(c-1)\mu$, variance $c^2s^2$ and
>
> $$\operatorname{MSE}(c)=(c-1)^2\mu^2+c^2s^2.$$
>
> The MSE is smallest at $c^*=\mu^2/(\mu^2+s^2)<1$, and $\operatorname{MSE}(c)<\operatorname{MSE}(1)=s^2$ exactly when $2c^*-1<c<1$.

*Proof.* Linearity gives $E[c\bar x]=c\mu$ and $\operatorname{Var}(c\bar x)=c^2s^2$, and Theorem 11.25 adds them. The derivative $2(c-1)\mu^2+2cs^2$ vanishes at $c^*$. The graph is a parabola that opens upwards and is symmetric about $c^*$. It has the value $s^2$ at $c=1$, hence also at the mirror point $2c^*-1$, and lies below that value in between. $\square$

So some shrinkage always beats none. The catch is that $c^*$ contains the unknown $\mu$, so in practice the amount of shrinkage is chosen by testing on data that were not used for the fit. Shrinking helps most when $\mu^2$ is small compared with $s^2$: weak signal, noisy data.

**Worked example 1.** Each observation is $1$ or $7$ with probability $\tfrac12$, so $\mu=4$ and $\sigma^2=9$. Average $n=3$ of them: $s^2=3$.

| $c$ | bias | variance | MSE |
|---|---|---|---|
| $1$ | $0$ | $3$ | $3$ |
| $\tfrac34$ | $-1$ | $\tfrac{27}{16}$ | $\tfrac{43}{16}\approx2.69$ |
| $\tfrac12$ | $-2$ | $\tfrac34$ | $\tfrac{19}{4}=4.75$ |

The best factor is $c^*=\tfrac{16}{19}$, with MSE $\tfrac{48}{19}\approx2.53$, and every $c$ between $\tfrac{13}{19}$ and $1$ improves on $\bar x$. So $c=\tfrac34$ gains and $c=\tfrac12$ loses: a little bias pays, a lot does not (Figure 11.7). The code in Section 7 confirms the three MSE values by listing all eight equally likely samples.

![Squared bias, variance and mean squared error of a shrunk average against the shrink factor c. Squared bias falls to zero at c equal to 1, variance rises, and their sum has its minimum a little below 1.](../../assets/figures/w11/d4-mse.svg)

*Figure 11.7. Worked example 1. In the shaded interval the shrunk average has a smaller mean squared error than the average itself.*

### 3. Penalties and ridge regression

You can build shrinkage into a fit by charging for large weights.

> **Definition 11.28 (Penalised loss).** Let $f:\mathbb{R}^n\to\mathbb{R}$ be a loss and $\lambda\ge0$. The *penalised loss* is $f(w)+\lambda R(w)$. The *$\ell_2$ penalty* is $R(w)=\tfrac12\lVert w\rVert^2$ and the *$\ell_1$ penalty* is $R(w)=\lVert w\rVert_1=\sum_j\lvert w_j\rvert$.

Adding a penalty is called **regularization**, and $\lambda$ sets its strength. Sources scale $\lambda$ differently (with or without the $\tfrac12$, or divided by the number of samples), so compare formulas before you compare values.

For one number, minimise $\tfrac12(w-z)^2+\tfrac\lambda2w^2$. The derivative $(w-z)+\lambda w$ vanishes at $w=z/(1+\lambda)$: every $z$ is multiplied by the same factor, which is the $c\bar x$ of Section 2.

> **Theorem 11.29 (Ridge regression).** Let $A\in\mathbb{R}^{m\times n}$, $b\in\mathbb{R}^m$ and $\lambda>0$. The loss $J(w)=\tfrac12\lVert Aw-b\rVert^2+\tfrac\lambda2\lVert w\rVert^2$ has exactly one minimiser,
>
> $$w_\lambda=(A^\top A+\lambda I)^{-1}A^\top b.$$

*Proof.* Put $M=A^\top A+\lambda I$. For $v\neq0$, $v^\top Mv=\lVert Av\rVert^2+\lambda\lVert v\rVert^2>0$, so $M$ is positive definite and invertible. Expanding $J$ and using $Mw_\lambda=A^\top b$ gives

$$J(w)=J(w_\lambda)+\tfrac12(w-w_\lambda)^\top M(w-w_\lambda),$$

which exceeds $J(w_\lambda)$ unless $w=w_\lambda$. $\square$

Three remarks. First, unlike the plain normal equations (Week 3, Day 2), this works even when the columns of $A$ are dependent. Second, $\lambda$ is added to every eigenvalue of $A^\top A$, so the condition number falls (unless it is already $1$) and gradient descent on $J$ is faster (Day 1). Third, with the SVD $A=\sum_i\sigma_iu_iv_i^\top$ (Week 3, Day 5),

$$w_\lambda=\sum_i\frac{\sigma_i}{\sigma_i^2+\lambda}\,(u_i^\top b)\,v_i.$$

Compared with least squares, the part along $v_i$ is multiplied by $\sigma_i^2/(\sigma_i^2+\lambda)$: directions that the data hardly determine are shrunk most.

A gradient step on $f(w)+\tfrac\lambda2\lVert w\rVert^2$ reads $w_{k+1}=(1-\eta\lambda)\,w_k-\eta\nabla f(w_k)$. Each step first shrinks the weights, which explains the name **weight decay**.

### 4. Soft-thresholding

The $\ell_1$ penalty has a corner at zero, so you cannot simply set a derivative to zero.

> **Definition 11.30 (Soft-thresholding).** For $\lambda\ge0$ the *soft-thresholding* function is
>
> $$S_\lambda(z)=\begin{cases}z-\lambda&\text{if }z>\lambda,\\0&\text{if }\lvert z\rvert\le\lambda,\\z+\lambda&\text{if }z<-\lambda.\end{cases}$$
>
> On a vector it acts entry by entry.

In words: move $z$ towards zero by $\lambda$, and stop at zero.

> **Theorem 11.31 (The $\ell_1$ problem in one variable).** For every real $z$ and every $\lambda\ge0$, the function $\varphi(w)=\tfrac12(w-z)^2+\lambda\lvert w\rvert$ has exactly one minimiser, $w^*=S_\lambda(z)$.

*Proof.* If $\lvert z\rvert\le\lambda$, then $\varphi(w)-\varphi(0)=\tfrac12w^2-zw+\lambda\lvert w\rvert\ge\tfrac12w^2+(\lambda-\lvert z\rvert)\lvert w\rvert$, which is positive for $w\neq0$. If $z>\lambda$, put $p=z-\lambda>0$. Since $\lambda\lvert w\rvert\ge\lambda w$,

$$\varphi(w)\ge\tfrac12(w-z)^2+\lambda w=\tfrac12(w-p)^2+\lambda z-\tfrac12\lambda^2=\tfrac12(w-p)^2+\varphi(p),$$

so $p$ is the only minimiser. The case $z<-\lambda$ follows by replacing $w,z$ with $-w,-z$. $\square$

Why exact zeros? At $w=0$ the slope of $\varphi$ is $\lambda-z$ to the right and $-\lambda-z$ to the left. Zero is the minimum when the first is at least $0$ and the second at most $0$, that is for a whole interval of data, $\lvert z\rvert\le\lambda$. The $\ell_2$ penalty has slope $0$ at $0$, so $z/(1+\lambda)$ is zero only if $z=0$ (Figure 11.8).

**Worked example 2.** Take $\lambda=0.8$.

| $z$ | $3$ | $-0.5$ | $1.2$ | $-1.6$ |
|---|---|---|---|---|
| $\ell_1$: $S_{0.8}(z)$ | $2.2$ | $0$ | $0.4$ | $-0.8$ |
| $\ell_2$: $z/1.8$ | $1.667$ | $-0.278$ | $0.667$ | $-0.889$ |

The $\ell_1$ penalty subtracts a fixed amount and the $\ell_2$ penalty divides by a fixed number. So $\ell_2$ takes more from the large entry $3$, while $\ell_1$ removes the small entry altogether.

If $A$ has orthonormal columns, then $\lVert Aw-b\rVert^2=\lVert w-z\rVert^2+\text{constant}$ with $z=A^\top b$, the least-squares answer. Both penalised problems then split into one-variable problems: $\ell_1$ gives $S_\lambda(z_j)$ and $\ell_2$ gives $z_j/(1+\lambda)$.

![Left: two penalised objectives for the same small data value. The l1 curve has a kink with its minimum at zero, while the smooth l2 curve has its minimum to the right of zero. Right: the minimiser against the data value, a straight shrunk line for l2 and a line with a flat zero stretch for l1.](../../assets/figures/w11/d4-shrink.svg)

*Figure 11.8. $\lambda=0.8$. Left: for $z=0.5$ the kink of the $\ell_1$ objective holds the minimum at zero. Right: soft-thresholding is flat on $\lvert z\rvert\le\lambda$; the $\ell_2$ answer is zero only at $z=0$.*

### 5. ISTA: a gradient step, then a threshold

When the columns are not orthonormal, the weights are coupled. Near the current $w_k$, replace the loss by its linear part plus $\tfrac1{2\eta}\lVert w-w_k\rVert^2$, and keep the penalty exact:

$$\min_w\ \nabla f(w_k)^\top(w-w_k)+\tfrac1{2\eta}\lVert w-w_k\rVert^2+\lambda\lVert w\rVert_1.$$

After completing the square and multiplying by $\eta$, this is $\tfrac12\lVert w-(w_k-\eta\nabla f(w_k))\rVert^2+\eta\lambda\lVert w\rVert_1$ plus a constant, which Theorem 11.31 solves entry by entry.

> **Definition 11.32 (ISTA step).** For a differentiable loss $f$, a step size $\eta>0$ and $\lambda\ge0$, the *proximal-gradient step* for $f(w)+\lambda\lVert w\rVert_1$ is
>
> $$w_{k+1}=S_{\eta\lambda}\bigl(w_k-\eta\nabla f(w_k)\bigr).$$
>
> For $f(w)=\tfrac12\lVert Aw-b\rVert^2$ it is called ISTA, the iterative soft-thresholding algorithm.

The threshold is $\eta\lambda$, not $\lambda$.

> **Theorem 11.33 (Fixed points of ISTA are minimisers).** Let $f$ be convex and differentiable on $\mathbb{R}^n$, $\lambda\ge0$ and $\eta>0$, and put $g=\nabla f(w^*)$. The following are equivalent.
>
> (i) $w^*=S_{\eta\lambda}(w^*-\eta g)$.
>
> (ii) For every $j$: $g_j=-\lambda$ if $w^*_j>0$, $g_j=\lambda$ if $w^*_j<0$, and $\lvert g_j\rvert\le\lambda$ if $w^*_j=0$.
>
> (iii) $w^*$ minimises $F(w)=f(w)+\lambda\lVert w\rVert_1$.

*Proof.* (i) and (ii): a positive value of $S_{\eta\lambda}$ comes only from its first case, so for $w_j^*>0$ equation (i) reads $w_j^*=w_j^*-\eta g_j-\eta\lambda$, that is $g_j=-\lambda$. A negative entry is alike, and $w_j^*=0$ means $\lvert\eta g_j\rvert\le\eta\lambda$.

(ii) gives (iii): for any $u$, convexity gives $f(u)\ge f(w^*)+g^\top(u-w^*)$ (Day 1, tests for convexity; that step of the proof needs only differentiability). So it is enough that $g_j(u_j-w_j^*)+\lambda\lvert u_j\rvert-\lambda\lvert w_j^*\rvert\ge0$. This equals $\lambda(\lvert u_j\rvert-u_j)$ if $w_j^*>0$ and $\lambda(\lvert u_j\rvert+u_j)$ if $w_j^*<0$. If $w_j^*=0$ it is at least $(\lambda-\lvert g_j\rvert)\lvert u_j\rvert$.

(iii) gives (ii): change only entry $j$. At the minimum the right derivative is at least $0$ and the left derivative at most $0$. For $w_j^*\neq0$ both equal $g_j\pm\lambda$, with the sign of $w_j^*$. For $w_j^*=0$ they are $g_j+\lambda$ and $g_j-\lambda$. $\square$

So if ISTA stops, it has stopped at a minimiser. That it converges to one for $f=\tfrac12\lVert Aw-b\rVert^2$ and $0<\eta\le1/\lambda_{\max}(A^\top A)$ is stated without proof (W11R4).

**Worked example 3.** Take $f(w)=\tfrac12w^\top Hw-b^\top w$ with $H=\begin{pmatrix}2&1\\1&2\end{pmatrix}$, $b=(4,1)^\top$ and $\lambda=1$. The eigenvalues of $H$ are $1$ and $3$, so $\eta=\tfrac14$ is small enough. The threshold is $\tfrac14$.

| $k$ | $w_k$ | $Hw_k-b$ | before threshold | $w_{k+1}$ |
|---|---|---|---|---|
| $0$ | $(0,0)$ | $(-4,-1)$ | $(1,\,0.25)$ | $(0.75,\,0)$ |
| $1$ | $(0.75,0)$ | $(-2.5,-0.25)$ | $(1.375,\,0.0625)$ | $(1.125,\,0)$ |
| $2$ | $(1.125,0)$ | $(-1.75,0.125)$ | $(1.5625,\,-0.03125)$ | $(1.3125,\,0)$ |

The limit is $(1.5,0)$. Test it with (ii): $Hw-b=(-1,0.5)$, so the positive entry has $g_1=-\lambda$ and the zero entry has $\lvert g_2\rvert\le\lambda$. For comparison, the unpenalised minimiser is $(\tfrac73,-\tfrac23)$ and the ridge answer with $\lambda=1$ is $(\tfrac{11}8,-\tfrac18)$. Only $\ell_1$ makes the second weight exactly zero.

### 6. Where the penalties come from

> **Definition 11.34 (Posterior and MAP estimate).** A *prior* $p(w)$ is a density that describes the weights before you see the data $D$. The *likelihood* $p(D\mid w)$ is the density of the data when the weights are $w$. By Bayes' rule the *posterior* is $p(w\mid D)\propto p(D\mid w)\,p(w)$, where $\propto$ means up to a factor without $w$. A *maximum a posteriori (MAP) estimate* is a $w$ at which the posterior is largest.

Because $\ln$ is increasing, a MAP estimate minimises $-\ln p(D\mid w)-\ln p(w)$. Below, $N(m,s^2)$ is the Gaussian with density $\frac{1}{s\sqrt{2\pi}}e^{-(x-m)^2/(2s^2)}$.

> **Theorem 11.35 (Gaussian and Laplace priors).** Let $y=Aw+\varepsilon$, where the entries of $\varepsilon$ are independent $N(0,\tau^2)$.
>
> (i) If the $w_j$ are a priori independent $N(0,\sigma^2)$, the MAP estimate minimises $\tfrac12\lVert Aw-y\rVert^2+\tfrac\lambda2\lVert w\rVert^2$ with $\lambda=\tau^2/\sigma^2$.
>
> (ii) If the $w_j$ are a priori independent with the Laplace density $\frac{1}{2\beta}e^{-\lvert w_j\rvert/\beta}$, the MAP estimate minimises $\tfrac12\lVert Aw-y\rVert^2+\lambda\lVert w\rVert_1$ with $\lambda=\tau^2/\beta$.

*Proof.* Independent densities multiply, so $-\ln p(y\mid w)=\frac{1}{2\tau^2}\lVert y-Aw\rVert^2+\text{constant}$. In case (i), $-\ln p(w)=\frac{1}{2\sigma^2}\lVert w\rVert^2+\text{constant}$; in case (ii), $\frac1\beta\lVert w\rVert_1+\text{constant}$. Add and multiply by $\tau^2$, which does not move the minimiser. $\square$

A narrow prior (small $\sigma$ or $\beta$) or noisy data (large $\tau$) means a strong penalty.

**Worked example 4.** One weight is measured four times, giving $3$, $1$, $2.4$ and $0.8$, with mean $\bar y=1.8$ and noise $\tau=2$. Here $A$ is a column of ones and $\tfrac12\lVert Aw-y\rVert^2=2(w-\bar y)^2+\text{constant}$.

- Gaussian prior, $\sigma=1$: $\lambda=4$. Minimising $2(w-1.8)^2+2w^2$ gives $w=0.9$.
- Laplace prior, $\beta=0.5$: $\lambda=8$. The loss $2(w-1.8)^2+8\lvert w\rvert$ is $4$ times $\tfrac12(w-1.8)^2+2\lvert w\rvert$, so $w=S_2(1.8)=0$.
- Laplace prior, $\beta=2$: $\lambda=2$, the threshold is $0.5$ and $w=1.3$.

With $n$ measurements the answers are $\dfrac{n\sigma^2}{n\sigma^2+\tau^2}\,\bar y$, a shrunk average as in Section 2, and $S_{\tau^2/(n\beta)}(\bar y)$. More data weaken the pull of the prior.

### 7. Check it by computer

```python
import numpy as np

S = lambda z, t: np.where(np.abs(z) > t, z - t * np.sign(z), 0.0)
H, b = np.array([[2.0, 1.0], [1.0, 2.0]]), np.array([4.0, 1.0])
w = np.zeros(2)
for k in range(30):
    w = S(w - 0.25 * (H @ w - b), 0.25)          # ISTA with lambda = 1
print(w)                                           # close to (1.5, 0)
print(np.linalg.solve(H + np.eye(2), b))           # ridge: no exact zero
means = np.array(np.meshgrid([1, 7], [1, 7], [1, 7])).reshape(3, -1).mean(axis=0)
for c in (1, 0.75, 0.5):
    print(c, np.mean((c * means - 4) ** 2))        # 3, 2.6875, 4.75
```

## Today's work

<!-- plan:start -->
**Watch:** W11V4 (up to 60 minutes). **Read:** W11R3, then the "Example: ISTA" slides of W11R4.

**Task.** (a) An estimator $\bar x$ has mean $\mu=2$ and variance $\sigma^2/n=1$. Compare $\bar x$ with the shrunk estimator $c\bar x$ by computing bias, variance, and mean squared error for $c=1$ and $c=\frac45$. (b) Minimise $\frac12(w-2)^2+\frac{\lambda}{2}w^2$ for general $\lambda$ and for $\lambda=\frac32$. (c) Minimise $\frac12(w-z)^2+\lambda|w|$ by soft-thresholding for $\lambda=\frac32$ and $z=2$ and $z=1$, and compare with the $\ell_2$ answers. (d) State which prior gives $\ell_2$ and which gives $\ell_1$, and write the penalty each produces.

**Check.** (a) $c=1$: bias $0$, variance $1$, MSE $1$. $c=\frac45$: bias $-0.4$, variance $0.64$, MSE $0.16+0.64=0.80$. Shrinkage lowers the MSE here. (b) $w^*=\frac{2}{1+\lambda}$, which is $0.8$ for $\lambda=\frac32$. (c) $z=2$: soft-threshold $=0.5$, $\ell_2$ gives $0.8$. $z=1$: soft-threshold $=0$, $\ell_2$ gives $0.4$. The $\ell_1$ penalty produces an exact zero. (d) A Gaussian prior gives $\frac{1}{2\sigma^2}w^2$ ($\ell_2$); a Laplace prior gives a multiple of $|w|$ ($\ell_1$).

**Keep:** The MSE comparison, both minimisers, and one sentence on why $\ell_1$ gives zeros and $\ell_2$ does not.
<!-- plan:end -->

## Practice with solutions

Work each problem on paper before opening the solution.

**A1 (routine).** Two estimators of $\theta=10$: the first has expectation $10$ and variance $7$, the second has expectation $9$ and variance $4$. Which has the smaller mean squared error?

<details markdown="1">

<summary>Solution</summary>

The first has MSE $0^2+7=7$ and the second $(-1)^2+4=5$. The biased estimator is better by this measure.

</details>

**A2 (routine).** Apply soft-thresholding with $\lambda=0.5$ to $z=(0.3,-0.9,1.7,-0.45)$, and compare with the $\ell_2$ answers $z/(1+\lambda)$.

<details markdown="1">

<summary>Solution</summary>

$S_{0.5}(z)=(0,\,-0.4,\,1.2,\,0)$, with two exact zeros. The $\ell_2$ answers are $(0.2,\,-0.6,\,1.133,\,-0.3)$, with none.

</details>

**B1 (standard).** Let $A=\begin{pmatrix}1&0\\1&1\\0&1\end{pmatrix}$ and $b=(2,3,1)^\top$. Find the least-squares solution and the ridge solution with $\lambda=1$. Compare their lengths and the condition numbers of the two matrices you solved with.

<details markdown="1">

<summary>Solution</summary>

$A^\top A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$ and $A^\top b=(5,4)^\top$. Least squares gives $(2,1)^\top$, which fits $b$ exactly. Ridge solves $\begin{pmatrix}3&1\\1&3\end{pmatrix}w=(5,4)^\top$, so $w=(\tfrac{11}8,\tfrac78)^\top$. The lengths are $\sqrt5\approx2.236$ and $\sqrt{170}/8\approx1.630$. The eigenvalues move from $1,3$ to $2,4$, so the condition number falls from $3$ to $2$. The part along $(1,1)^\top$ was multiplied by $\tfrac34$ and the part along $(1,-1)^\top$ by $\tfrac12$.

</details>

**B2 (standard).** You observe $y=w+\varepsilon$ with noise $\tau=0.5$. Find the MAP estimate for $y=0.7$ and for $y=-1.9$, first with a Laplace prior with $\beta=0.25$, then with a Gaussian prior with $\sigma=0.5$.

<details markdown="1">

<summary>Solution</summary>

Laplace: $\lambda=\tau^2/\beta=1$, so the estimates are $S_1(0.7)=0$ and $S_1(-1.9)=-0.9$. Gaussian: $\lambda=\tau^2/\sigma^2=1$, so they are $y/2$, that is $0.35$ and $-0.95$.

</details>

**C1 (stretch: both penalties at once).** Show that the minimiser of $\tfrac12(w-z)^2+\lambda\lvert w\rvert+\tfrac\mu2w^2$, with $\mu\ge0$, is $S_\lambda(z)/(1+\mu)$. Evaluate it for $z=4$, $\lambda=1$, $\mu=0.5$.

<details markdown="1">

<summary>Solution</summary>

Collect the squares: the function is $(1+\mu)\left[\tfrac12\left(w-\dfrac{z}{1+\mu}\right)^2+\dfrac{\lambda}{1+\mu}\lvert w\rvert\right]+\text{constant}$. By Theorem 11.31 the minimiser is $S_{\lambda/(1+\mu)}\bigl(z/(1+\mu)\bigr)$. Scaling both $z$ and $\lambda$ by the same positive number scales the result, so this is $S_\lambda(z)/(1+\mu)$. The value is $3/1.5=2$.

</details>

**D1 (find the error).** A student says: "$0.5\,\bar x$ has a quarter of the variance of $\bar x$, so it is the better estimator of $\mu$." Test the claim with $\mu=6$ and $\operatorname{Var}\bar x=2$.

<details markdown="1">

<summary>Solution</summary>

The student ignored the bias. $\operatorname{MSE}(1)=2$, but $\operatorname{MSE}(0.5)=(-3)^2+0.5=9.5$. Here $c^*=\tfrac{36}{38}=\tfrac{18}{19}$, and only factors between $\tfrac{17}{19}$ and $1$ improve on $\bar x$.

</details>

**E1 (transfer: pruning a small layer).** Weights $w=(0.9,-0.05,0.02)$ have loss gradient $(0.5,0.2,-0.1)$. With $\eta=0.1$ and $\lambda=1$, take one ISTA step for the $\ell_1$ penalty and one gradient step for the $\ell_2$ penalty.

<details markdown="1">

<summary>Solution</summary>

The plain gradient step gives $(0.85,-0.07,0.03)$. ISTA thresholds it at $\eta\lambda=0.1$: $(0.75,0,0)$. Weight decay gives $(1-0.1)w-0.1\,(0.5,0.2,-0.1)=(0.76,-0.065,0.028)$. The $\ell_1$ step removes the two small weights, the $\ell_2$ step keeps all three.

</details>

## Common mistakes

- **Using $\lambda$ as the ISTA threshold.** The threshold is $\eta\lambda$. You notice it when the limit changes with the step size, or fails condition (ii) of Theorem 11.33.
- **Writing $S_\lambda(z)=z-\lambda$ for every $z$.** A negative $z$ moves up, to $z+\lambda$, and a small $z$ becomes $0$. The result never has the opposite sign to $z$.
- **Judging an estimator by its variance or its bias alone.** Add squared bias to variance before you compare.
- **Turning $\lambda=\tau^2/\sigma^2$ upside down.** Check the limits: a very wide prior must give almost no penalty.
- **Expecting zeros from $\ell_2$.** It shrinks by a factor, so a nonzero value stays nonzero.

## Why it matters

Weight decay is the $\ell_2$ penalty inside a gradient step and is common in training networks (Train). The $\ell_1$ penalty with soft-thresholding produces exact zeros, the mathematical basis of sparse models that need less memory and arithmetic (Inf, HW). A state estimator that leans on a predicted value is less disturbed by measurement noise, at the price of bias when the prediction is wrong (Rob, Ctrl). Ridge also keeps a nearly singular least-squares fit from producing huge weights (Sim).

## Self-test

1. State the bias-variance decomposition of the mean squared error.
2. What minimises $\tfrac12(w-6)^2+\tfrac\lambda2w^2$ for $\lambda=2$?
3. Compute $S_2(5)$, $S_2(-1)$ and $S_2(-7)$.
4. In an ISTA step with $\eta=0.2$ and $\lambda=0.5$, what is the threshold?
5. Which prior gives the $\ell_1$ penalty, and what is $\lambda$ for noise variance $\tau^2$ and prior scale $\beta$?
6. Why can a biased estimator have a smaller MSE than an unbiased one?

<details markdown="1">

<summary>Answers</summary>

1. $E[(\hat\theta-\theta)^2]=\operatorname{bias}^2+\operatorname{Var}\hat\theta$.
2. $6/3=2$.
3. $3$, $0$ and $-5$.
4. $\eta\lambda=0.1$.
5. A Laplace prior with density $\frac1{2\beta}e^{-\lvert w\rvert/\beta}$, giving $\lambda=\tau^2/\beta$.
6. Its variance can be smaller by more than the squared bias it adds.

</details>

## Teacher's notes

<details markdown="1">

<summary>Teacher's notes</summary>

**Emphasise.** The day has one theme in three forms: shrinking costs bias and buys stability. It appears as the factor $c$ on an average, as a penalty on weights, and as a prior. Say explicitly that bias and variance are properties of the rule over many samples, not of the one data set on the desk.

**Board plan (about 30 minutes).** Prove the decomposition in three lines. Draw the three curves of Figure 11.7 from Worked example 1. Then draw $\tfrac12(w-z)^2$, add $\lambda\lvert w\rvert$, and move $z$ until the minimum leaves zero. Finish with one row of the ISTA table.

**Ask.** Which $c$ would you choose if the true mean might be zero? Where does the kink go when you add $\tfrac\lambda2w^2$ instead? What happens to the MAP estimate as the number of measurements grows?

**Spot the misconception.** Students who apply $z-\lambda$ to negative numbers, or who threshold at $\lambda$ inside ISTA. Problem E1 finds the second.

**If time is short.** This is the heaviest day. Give the proofs of Theorems 11.29 and 11.33 as reading, and keep the decomposition, soft-thresholding and the two priors. The index suggests swapping W11V4 for the shorter W11V6 and reading regularization only.

</details>

## Go further

- For which $\lambda$ is $w=0$ the minimiser in Worked example 3? Use condition (ii) of Theorem 11.33 to show that the answer is $\lambda\ge4$, the largest entry of $b$ in size.
- Use the SVD formula of Section 3 to prove that $\lVert w_\lambda\rVert$ never increases as $\lambda$ grows.
- The slides of W11V4 call the penalised loss the augmented error and the $\ell_2$ penalty weight decay. Write their formula next to Definition 11.28 and find the relation between the two values of $\lambda$.
