# Week 11 computational lab

The six exercises below test the ideas of the week on a computer. Each one prints a few numbers; your task is to predict them with pencil and paper where you can, and then to explain any difference.

## Setup

You need Python 3 with NumPy. No other library is used. Each script runs on its own in a few seconds, uses a fixed random seed where it needs random numbers, and reads and writes no files.

Plan about 90 minutes, after Day 5. Lab 1 needs Day 1 only, Labs 2 and 3 need Days 2 and 3, and Labs 4 and 5 need Day 4, so a fast class can do them early.

For each lab: read the question, write down your prediction, run the code, compare with the expected output, then read the interpretation.

## Exercises

### Lab 1: Gradient descent below and above the step-size limit

Take $f(x)=\tfrac12x^\top Hx$ with $H=\begin{pmatrix}5&4\\4&5\end{pmatrix}$. The minimiser is $0$, so the iterate $x_k$ is itself the error $e_k$. Find the eigenvalues of $H$ first. Then predict, for the step sizes $0.1$, $0.2$, $0.22$ and $0.23$, the factor by which the error changes per step in the long run. Which steps converge? Is the largest step that converges a good one?

```python
import numpy as np
H = np.array([[5.0, 4.0], [4.0, 5.0]])              # eigenvalues 1 and 9
x0 = np.array([3.0, 1.0])                           # f(x) = 0.5 x'Hx has its minimiser at 0
for eta in (0.1, 0.2, 0.22, 0.23):
    x, e = x0, [np.linalg.norm(x0)]                 # e[k] is the distance from the minimiser
    for _ in range(1000):
        x = x - eta * (H @ x)                       # the gradient of f is Hx
        e.append(np.linalg.norm(x))
    below = [k for k, size in enumerate(e) if size < 1e-4 * e[0]]
    factor = max(abs(1 - eta), abs(1 - 9 * eta))
    print(f"eta = {eta:<4}  predicted factor {factor:.2f}  measured {e[60] / e[59]:.4f}"
          f"  e_60 {e[60]:.2e}  steps to e_0/10^4: {below[0] if below else 'never'}")
```

<details markdown="1">
<summary>Expected output</summary>

```text
eta = 0.1   predicted factor 0.90  measured 0.9000  e_60 2.54e-03  steps to e_0/10^4: 80
eta = 0.2   predicted factor 0.80  measured 0.8000  e_60 4.85e-06  steps to e_0/10^4: 42
eta = 0.22  predicted factor 0.98  measured 0.9800  e_60 8.42e-01  steps to e_0/10^4: 451
eta = 0.23  predicted factor 1.07  measured 1.0700  e_60 1.64e+02  steps to e_0/10^4: never
```

</details>

The update is $e_{k+1}=(I-\eta H)e_k$, the error recurrence of Day 1. Along the two eigenvectors the factors are $1-\eta$ and $1-9\eta$, and the larger size wins in the long run. The error shrinks exactly when $0<\eta<\tfrac29$, which is why $0.22$ converges and $0.23$ does not. The best step is $\eta=2/(1+9)=0.2$, where both factors have size $0.8=(\kappa-1)/(\kappa+1)$ with $\kappa=9$. At $\eta=0.1$ the flat direction (eigenvalue $1$) is the slow one. At $\eta=0.22$ the steep direction (eigenvalue $9$) is the slow one: its factor is $-0.98$, so that part of the error jumps from side to side and dies very slowly. A step just inside the limit is far worse than a cautious one.

### Lab 2: Momentum, with overshoot

Use the form of Day 2: $v_t=\beta v_{t-1}+g_t$ and $\theta_t=\theta_{t-1}-\eta v_t$, with $v_0=0$. First take $f=\tfrac12\theta^2$, $\theta_0=4$ and $\eta=0.2$. Compare $\beta=0$ with $\beta=0.7$: will either sequence change sign? Then take $f=\tfrac12(\theta_1^2+25\theta_2^2)$, where the curvatures differ by a factor of $25$. The best step without momentum is $\eta=2/(1+25)=1/13$. The pair $\eta=1/9$, $\beta=4/9$ is the tuned choice of Day 2 for this quadratic. Guess how many steps each setting needs.

```python
import numpy as np
def run(lams, start, eta, beta, n):                 # f = 0.5 * sum(lams * theta**2)
    theta, v, path = np.array(start), 0, [np.array(start)]
    for _ in range(n):
        v = beta * v + np.array(lams) * theta       # velocity from the gradient
        theta = theta - eta * v
        path.append(theta)
    return np.array(path)
for beta in (0.0, 0.7):
    print(f"beta = {beta}:", " ".join(f"{t:5.2f}" for t in run([1.0], [4.0], 0.2, beta, 8)[:, 0]))
for eta, beta in ((1 / 13, 0.0), (1 / 9, 0.0), (1 / 9, 4 / 9), (1 / 9, 0.9)):
    rho = max(max(abs(np.roots([1, -(1 + beta - eta * lam), beta]))) for lam in (1, 25))
    size = np.linalg.norm(run([1.0, 25.0], [1.0, 1.0], eta, beta, 400), axis=1)
    steps = max(np.flatnonzero(size >= 1e-4 * size[0])) + 1 if rho < 1 else "never"
    print(f"eta = {eta:.4f}  beta = {beta:.3f}  largest root size {rho:.4f}  steps to 1/10^4: {steps}")
```

<details markdown="1">
<summary>Expected output</summary>

```text
beta = 0.0:  4.00  3.20  2.56  2.05  1.64  1.31  1.05  0.84  0.67
beta = 0.7:  4.00  3.20  2.00  0.76 -0.26 -0.92 -1.20 -1.16 -0.89
eta = 0.0769  beta = 0.000  largest root size 0.9231  steps to 1/10^4: 116
eta = 0.1111  beta = 0.000  largest root size 1.7778  steps to 1/10^4: never
eta = 0.1111  beta = 0.444  largest root size 0.6667  steps to 1/10^4: 32
eta = 0.1111  beta = 0.900  largest root size 0.9487  steps to 1/10^4: 178
```

</details>

Removing $v$ from the two update lines gives, in a direction of curvature $\lambda$, the second-order recurrence $\theta_{t+1}=(1+\beta-\eta\lambda)\theta_t-\beta\theta_{t-1}$, so the roots of $r^2-(1+\beta-\eta\lambda)r+\beta=0$ decide everything (Week 7, Day 4, the second-order recurrence). In the first experiment momentum gets near $0$ sooner, then passes it and oscillates. Its roots are complex with size $\sqrt{0.7}\approx0.837$, larger than the factor $0.8$ of plain descent, so here momentum is slower in the long run. In the second experiment momentum pays off: the root size drops from $12/13$ to $2/3$ and the step count from $116$ to $32$, even though $\eta=1/9$ without momentum diverges. The count is above the $23$ that $(2/3)^k$ alone would suggest, because the roots are repeated and the error carries an extra factor that grows like $k$. Too much momentum ($\beta=0.9$) is slower than none.

### Lab 3: Unbiased minibatches and the scale of an Adam step

Four samples have loss $\tfrac12(wx_i-y_i)^2$ with $x=(1,2,3,4)$ and $y=(3,3,10,9)$, and $w=2$. Draw a batch of $b$ samples with replacement, each sample equally likely. List every possible batch: what are the mean and the variance of the batch gradient over that list, for $b=1,2,4$? Then take two Adam steps with learning rate $0.05$, $\beta_1=0.8$, $\beta_2=0.99$ and $\varepsilon=10^{-8}$, using the full gradient first and the gradient of the second sample next. Multiply both gradients by $c$. Which values of $c$ change the steps?

```python
import itertools
import numpy as np
x, y = np.array([1.0, 2.0, 3.0, 4.0]), np.array([3.0, 3.0, 10.0, 9.0])
g = (2.0 * x - y) * x                               # gradients of 0.5*(w*x - y)**2 at w = 2
print("sample gradients:", g, "  full mean gradient:", g.mean())
for b in (1, 2, 4):                                 # every batch of size b, drawn with replacement
    means = np.array([g[list(i)].mean() for i in itertools.product(range(4), repeat=b)])
    print(f"b = {b}: {len(means):3d} batches  mean {means.mean():.4f}  variance {means.var():.4f}")
for c in (1e-10, 1e-3, 1.0, 1e3):                   # two Adam steps, every gradient multiplied by c
    m, v, steps = 0.0, 0.0, []
    for t, gt in enumerate((c * g.mean(), c * g[1]), 1):
        m, v = 0.8 * m + 0.2 * gt, 0.99 * v + 0.01 * gt**2
        steps.append(-0.05 * (m / (1 - 0.8**t)) / (np.sqrt(v / (1 - 0.99**t)) + 1e-8))
    print(f"c = {c:<6g} Adam steps {steps[0]:.6f} {steps[1]:.6f}   first plain step {-0.05 * c * g.mean():.2e}")
```

<details markdown="1">
<summary>Expected output</summary>

```text
sample gradients: [ -1.   2. -12.  -4.]   full mean gradient: -3.75
b = 1:   4 batches  mean -3.7500  variance 27.1875
b = 2:  16 batches  mean -3.7500  variance 13.5938
b = 4: 256 batches  mean -3.7500  variance 6.7969
c = 1e-10  Adam steps 0.001807 0.000270   first plain step 1.88e-11
c = 0.001  Adam steps 0.050000 0.009256   first plain step 1.88e-04
c = 1      Adam steps 0.050000 0.009256   first plain step 1.88e-01
c = 1000   Adam steps 0.050000 0.009256   first plain step 1.88e+02
```

</details>

For every batch size the mean over all batches equals the full gradient: the minibatch gradient is unbiased (Day 3). The variance is divided by $b$. A batch of four drawn with replacement is not the full data set, so its variance is not zero. In the first Adam step the bias corrections give $\hat m=g$ and $\hat v=g^2$, so the step is $-0.05\,g/(\lvert g\rvert+\varepsilon)$: its size is the learning rate whenever $\lvert g\rvert$ is much larger than $\varepsilon$. The second step is not of that size, but it is still the same for $c=10^{-3}$, $1$ and $10^3$, because $m$ and $\sqrt v$ both scale with $c$. At $c=10^{-10}$ the gradient is smaller than $\varepsilon$ and the property is lost. A plain gradient step is proportional to $c$ throughout.

### Lab 4: Bias and variance by simulation

You estimate a mean $\mu=1.5$ from $n=6$ normal samples with standard deviation $\sigma=3$, using $c$ times the sample mean $\bar x$. The bias of an estimator is its expected value minus the truth. Work out the bias, the variance and the mean squared error of $c\bar x$ for $c=1,0.75,0.6,0.2,0$, then compare with $200\,000$ simulated data sets. Which $c$ is best, and is it still a good choice if the truth is $\mu=6$?

```python
import numpy as np
mu, sigma, n = 1.5, 3.0, 6                          # estimate mu by c times the sample mean
rng = np.random.default_rng(11)
means = rng.normal(mu, sigma, size=(200000, n)).mean(axis=1)
for c in (1.0, 0.75, 0.6, 0.2, 0.0):
    est = c * means
    bias, var, mse = est.mean() - mu, est.var(), np.mean((est - mu) ** 2)
    b0, v0 = (c - 1) * mu, c**2 * sigma**2 / n      # the exact bias and variance
    print(f"c = {c:<4}  bias {bias:6.3f} ({b0:6.3f})  variance {var:.3f} ({v0:.3f})  MSE {mse:.3f} ({b0**2 + v0:.3f})")
print("best c:", round(mu**2 / (mu**2 + sigma**2 / n), 3))
for truth in (1.5, 6.0):                            # the same c = 0.6 when mu is something else
    print(f"mu = {truth}: exact MSE with c = 0.6 is {0.16 * truth**2 + 0.54:.2f}, with c = 1 it is 1.50")
```

<details markdown="1">
<summary>Expected output</summary>

```text
c = 1.0   bias  0.003 ( 0.000)  variance 1.495 (1.500)  MSE 1.495 (1.500)
c = 0.75  bias -0.373 (-0.375)  variance 0.841 (0.844)  MSE 0.980 (0.984)
c = 0.6   bias -0.598 (-0.600)  variance 0.538 (0.540)  MSE 0.896 (0.900)
c = 0.2   bias -1.199 (-1.200)  variance 0.060 (0.060)  MSE 1.498 (1.500)
c = 0.0   bias -1.500 (-1.500)  variance 0.000 (0.000)  MSE 2.250 (2.250)
best c: 0.6
mu = 1.5: exact MSE with c = 0.6 is 0.90, with c = 1 it is 1.50
mu = 6.0: exact MSE with c = 0.6 is 6.30, with c = 1 it is 1.50
```

</details>

The simulated values agree with the exact ones (in brackets) to within $0.005$: what is left is the randomness of a finite simulation. The exact values follow the decomposition of Day 4, mean squared error equals bias squared plus variance, with bias $(c-1)\mu$ and variance $c^2\sigma^2/n$. The best factor is $c=\mu^2/(\mu^2+\sigma^2/n)=0.6$. Shrinking to $c=0.2$ gives back the whole gain: the added bias costs as much as the removed variance saves. The best $c$ depends on the unknown $\mu$. If the truth is far from $0$, the point you shrink towards, the same $c=0.6$ is much worse than no shrinkage.

### Lab 5: Ridge against soft-thresholding

Data are made from six coefficients, of which only two are non-zero: $4$ in position 1 and $-3$ in position 4. Fit $\tfrac12\lVert Aw-b\rVert^2$ plus a penalty with $\lambda=10$: either $\tfrac{\lambda}{2}\lVert w\rVert^2$ (ridge) or $\lambda\sum_j\lvert w_j\rvert$ (often called the lasso). Ridge has a formula. For the lasso use ISTA: a gradient step on the squared error, then soft-thresholding by $\eta\lambda$. Which method gives exact zeros?

```python
import numpy as np
def soft(z, t): return np.sign(z) * np.maximum(np.abs(z) - t, 0) + 0.0     # + 0.0 turns -0 into 0
rng = np.random.default_rng(3)
A = rng.standard_normal((30, 6))
b = A @ np.array([4.0, 0.0, 0.0, -3.0, 0.0, 0.0]) + rng.standard_normal(30)
lam, G = 10.0, A.T @ A
eta, w = 1 / np.linalg.eigvalsh(G).max(), np.zeros(6)
for _ in range(500):                                # ISTA: a gradient step, then soft-threshold
    w = soft(w - eta * A.T @ (A @ w - b), eta * lam)
ridge = np.linalg.solve(G + lam * np.eye(6), A.T @ b)
for name, u in (("least squares", np.linalg.solve(G, A.T @ b)), ("ridge", ridge), ("lasso by ISTA", w)):
    print(f"{name:14s}", " ".join(f"{t:6.3f}" for t in u), "  exact zeros:", int(np.sum(u == 0)))
print(f"{'slope / lambda':14s}", " ".join(f"{t:6.3f}" for t in A.T @ (b - A @ w) / lam))
```

<details markdown="1">
<summary>Expected output</summary>

```text
least squares   4.107  0.107 -0.080 -2.817  0.064  0.327   exact zeros: 0
ridge           3.115 -0.089  0.069 -2.376  0.092  0.288   exact zeros: 0
lasso by ISTA   3.794  0.000  0.000 -2.656  0.000  0.000   exact zeros: 4
slope / lambda  1.000  0.009  0.081 -1.000  0.212  0.702
```

</details>

Ridge shrinks the two large coefficients and leaves all six non-zero. Soft-thresholding sets four of them exactly to $0$ and shrinks the other two, as on Day 4. The last line shows why the iteration has stopped. Write $s=A^\top(b-Aw)$. A vector that one ISTA step leaves unchanged has $s_j=\lambda$ times the sign of $w_j$ where $w_j\neq0$, and $\lvert s_j\rvert\le\lambda$ where $w_j=0$. So a coefficient stays at zero while the data pull on it less strongly than the penalty does. The zeros here match the true ones, but that is a property of this data and this $\lambda$, not a promise. The two non-zero values are smaller in size than the true $4$ and $3$: the penalty adds bias.

### Lab 6: Projected gradient and the KKT conditions

Minimise $f(w)=\tfrac12(w-a)^\top H(w-a)$ subject to $0\le w_i\le1$, with $H$ and $a$ as in the code. The matrix is positive definite, so the problem is convex. The point $a$ breaks two of the bounds. Is the answer just $a$ with those two entries clipped to the bounds? Projected gradient takes a gradient step and then clips, again and again. At the end, find a multiplier $\mu_i$ for each upper bound and $\nu_i$ for each lower bound, with $\nabla f+\mu-\nu=0$.

```python
import numpy as np
H = np.array([[4.0, 1.0, 0.0], [1.0, 3.0, 1.0], [0.0, 1.0, 2.0]])
a = np.array([1.8, -0.4, 0.6])                      # the minimiser without constraints
f = lambda w: 0.5 * (w - a) @ H @ (w - a)
def solve(top):                                     # projected gradient on 0 <= w <= top
    w = np.zeros(3)
    for _ in range(200):
        w = np.clip(w - H @ (w - a) / 5, 0, top)    # step 1/5, below 1/(largest eigenvalue)
    return w
w = solve([1, 1, 1]); g = H @ (w - a); clipped = np.clip(a, 0, 1)
up, low = np.where(w == 1, -g, 0.0), np.where(w == 0, g, 0.0)         # multipliers
print("w =", np.round(w, 6), f" f = {f(w):.4f}    clipped a =", clipped, f" f = {f(clipped):.4f}")
print("upper multipliers", np.round(up, 6), "  lower multipliers", np.round(low, 6))
print("stationary:", np.allclose(g + up - low, 0), "  multipliers >= 0:", bool(min(*up, *low) >= 0))
print(f"raise the top of w1 to 1.01: f changes by {f(solve([1.01, 1, 1])) - f(w):.5f}, -0.01*multiplier = {-0.01 * up[0]:.5f}")
```

<details markdown="1">
<summary>Expected output</summary>

```text
w = [1.  0.  0.4]  f = 1.1600    clipped a = [1.  0.  0.6]  f = 1.2000
upper multipliers [2.8 0.  0. ]   lower multipliers [0.  0.2 0. ]
stationary: True   multipliers >= 0: True
raise the top of w1 to 1.01: f changes by -0.02780, -0.01*multiplier = -0.02800
```

</details>

Clipping $a$ gives a feasible point that is not the minimiser. The variables are coupled through $H$, so once $w_1$ and $w_2$ are held at their bounds the best $w_3$ moves from $0.6$ to $0.4$. The code gives an inactive constraint the multiplier $0$, so complementary slackness holds by construction. What it tests is the rest of the KKT conditions of Day 5: the gradient vanishes in the free coordinate, and both active constraints have multipliers that are not negative. Feasibility is guaranteed by the clipping. For a convex problem these conditions prove that the point is the minimiser. The last line shows the multiplier as a price: loosening the first upper bound by $0.01$ lowers $f$ by about $0.01\mu_1$. The gap of $0.0002$ is the second-order term $\tfrac12\cdot4\cdot0.01^2$.

## What the lab shows

| Lab | Idea tested | What the numbers show |
|---|---|---|
| 1 | Day 1, error recurrence and step size | The eigenvalues of the Hessian set the limit, the best step and the rate |
| 2 | Day 2, momentum | It can overshoot; well chosen it is much faster, badly chosen it is slower |
| 3 | Day 3, minibatch gradients and Adam | Batches are right on average, and the first Adam step ignores gradient scale |
| 4 | Day 4, bias and variance | A little bias can lower the mean squared error, but not for every truth |
| 5 | Day 4, ridge and soft-thresholding | Only soft-thresholding produces exact zeros |
| 6 | Day 5, KKT conditions | A computed point can be certified, and its multipliers have a meaning |

Keep two habits from this lab. Labs 1 and 2 show that you can predict the speed of an iteration from the roots or eigenvalues of its linear recurrence before you run it. Labs 5 and 6 show that you do not have to trust a solver because it stopped: check the optimality conditions at the point it returns.
