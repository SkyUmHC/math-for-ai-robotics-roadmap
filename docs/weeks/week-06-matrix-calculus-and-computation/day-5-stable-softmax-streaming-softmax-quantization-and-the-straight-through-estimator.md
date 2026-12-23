# Day 5: Stable Softmax, Streaming Softmax, Quantization, and the Straight-Through Estimator

**Today's question.** The same matrix calculus runs on a computer with finite range and finite precision. How do you compute a softmax and a log-sum-exp that cannot overflow, how do you do it in one pass over a long row, and how do you differentiate through the rounding step of a quantizer?

**By the end of today you can:**

- show that softmax is unchanged by subtracting a constant, and use the maximum to compute a softmax and $\operatorname{lse}(x)=\max x+\ln\sum_ie^{x_i-\max x}$ without overflow;
- state the point at which $e^x$ overflows in half, single and double precision, and say what goes wrong with the naive formula;
- run the streaming update $d\leftarrow d\,e^{m_{\text{old}}-m_{\text{new}}}+e^{x-m_{\text{new}}}$ on a stream and justify it;
- apply the affine quantizer $q=\operatorname{round}(r/S)+Z$ and $\hat r=S(q-Z)$, and prove that the error is at most $S/2$ when no clipping occurs;
- take a straight-through step and say, in one sentence, why the estimator is biased but useful.

**You need.** Exponentials and logarithms and their rules (Week 1, Day 1: Functions, Inverses, Exponentials, and Logarithms). Floating-point range, rounding and cancellation (Week 4, Day 5: Floating Point, Rounding, and Cancellation). The Jacobian and the vector gradient (Day 1 of this week: Vector Derivatives and the Jacobian). The chain rule on a graph and the elementwise vector-Jacobian product (Day 3 of this week: Chain Rule on a Computational Graph).

## Study notes

### 1. Softmax and its shift invariance

> **Definition 6.33 (Softmax and log-sum-exp).** For $x\in\mathbb{R}^n$ the softmax of $x$ is the vector $p=\operatorname{softmax}(x)$, and the log-sum-exp of $x$ is the number $\operatorname{lse}(x)$, given by
>
> $$p_i=\frac{e^{x_i}}{\sum_je^{x_j}},\qquad\operatorname{lse}(x)=\ln\sum_je^{x_j}.$$

The entries of $p$ are positive and sum to $1$, and $\ln p_i=x_i-\operatorname{lse}(x)$. The log-sum-exp is a smooth version of the maximum.

> **Proposition 6.34 (Shift invariance).** Let $\mathbf 1\in\mathbb{R}^n$ be the vector of ones and $c\in\mathbb{R}$. Then $\operatorname{softmax}(x+c\mathbf 1)=\operatorname{softmax}(x)$ and $\operatorname{lse}(x+c\mathbf 1)=\operatorname{lse}(x)+c$. Moreover, $\operatorname{softmax}(x)=\operatorname{softmax}(z)$ exactly when $x-z$ is a multiple of $\mathbf 1$.

*Proof.* $e^{x_i+c}=e^c\,e^{x_i}$. The factor $e^c$ cancels between numerator and denominator of the softmax, and in $\ln\big(e^c\sum_je^{x_j}\big)$ it contributes $c$. So if $x=z+c\mathbf 1$ the two softmaxes are equal. Conversely, if they are equal, then $\ln p_i=x_i-\operatorname{lse}(x)$ gives $x_i-z_i=\operatorname{lse}(x)-\operatorname{lse}(z)$ for every $i$. $\square$

Only the differences between entries matter to the softmax. That is the whole idea of its numerical stability: you are free to choose $c$.

### 2. How the naive formula fails

Floating-point numbers have a largest finite value. In double precision it is about $1.8\times10^{308}$, in single precision about $3.4\times10^{38}$, and in half precision $65504$.

> **Proposition 6.35 (Where the exponential overflows).** Let $x_{\max}$ be the largest finite number of a floating-point format (Week 4, Day 5). Then the exact value $e^x$ exceeds $x_{\max}$ exactly when $x>\ln x_{\max}$.

*Proof.* The logarithm is strictly increasing and $\ln e^x=x$. $\square$

So the thresholds are
$$\ln(1.8\times10^{308})\approx709.78,\qquad\ln(3.4\times10^{38})\approx88.72,\qquad\ln(65504)\approx11.09.$$
Past that point (apart from a sliver that still rounds down to $x_{\max}$) the computer returns infinity. Figure 6.6 shows the three thresholds: on the vertical axis is $\log_{10}e^x=x/\ln10$, a straight line, and each format cuts it at a different height. NumPy agrees: in double precision $e^{709}$ is finite and $e^{710}$ is $\infty$; in half precision $e^{11}\approx5.99\times10^4$ is finite and $e^{11.1}$ is $\infty$.

![A rising straight line for the base-ten logarithm of e to the x against x, with three dashed horizontal lines at the largest finite value of half, single and double precision, each meeting the line at a marked point](../../assets/figures/w06/d5-overflow.svg)

*Figure 6.6. The curve $\log_{10}(e^x)$ against $x$. A format overflows where the curve crosses the dashed line of its largest value: at $x=11.09$ (half), $88.72$ (single) and $709.78$ (double).*

Now try the naive softmax of $x=(710,709,705)$ in double precision. The first exponential is $\infty$, so the sum is $\infty$, and the first entry is $\infty/\infty=\text{nan}$, "not a number". The result has nothing to do with the true answer. There is a mirror-image failure at the other end: for $x=(-1000,-1001)$ both exponentials *underflow* to $0$, the sum is $0$ and every entry is $0/0=\text{nan}$. The naive log-sum-exp of the same vector returns $-\infty$, although the true value is finite.

### 3. The fix: shift by the maximum

> **Theorem 6.36 (Shifting by the maximum).** Let $x\in\mathbb{R}^n$, $m=\max_ix_i$ and $d=\sum_je^{x_j-m}$. Then
>
> (i) $\operatorname{softmax}(x)_i=e^{x_i-m}/d$ and $\operatorname{lse}(x)=m+\ln d$;
>
> (ii) every exponent $x_j-m$ is at most $0$, and $1\le d\le n$;
>
> (iii) $\max_ix_i\le\operatorname{lse}(x)\le\max_ix_i+\ln n$.

*Proof.* (i) is Proposition 6.34 with $c=-m$. (ii) $x_j\le m$ for every $j$, so each term of $d$ lies in $(0,1]$, and at least one term equals $e^0=1$. (iii) Take logarithms in $1\le d\le n$ and add $m$. $\square$

So no exponential can overflow, the sum cannot be zero and the division is safe. Entries far below the maximum may underflow to $0$, but then they really are negligible next to a term equal to $1$. The upper bound in (iii) is reached when all entries are equal.

**Example 1.** $x=(710,709,705)$. With $m=710$ the shifted vector is $(0,-1,-5)$ and the exponentials are $(1,\;0.367879,\;0.006738)$, with sum $d=1.374617$. So
$$p=(0.727475,\;0.267623,\;0.004902).$$
The naive formula gave nan on the same input. For $x=(-1000,-1001)$: $\operatorname{lse}=-1000+\ln(1+e^{-1})=-999.6867$, where the naive formula gives $-\infty$. NumPy's two-argument function `np.logaddexp` computes $\ln(e^a+e^b)$ without this failure.

**Example 2.** $x=(0,2,3)$. Here $m=3$, the shifted exponentials are $(0.049787,\;0.367879,\;1)$ with sum $1.417667$, so
$$\operatorname{lse}=3+\ln1.417667=3.349012,\qquad p=(0.035119,\;0.259496,\;0.705385).$$
The bounds hold: $3\le3.349\le3+\ln3=4.0986$. The log-softmax is $\ln p_i=x_i-\operatorname{lse}(x)$, computed without ever forming $p_i$: $(-3.349,\;-1.349,\;-0.349)$. Do not forget to add $m$ back in the log-sum-exp.

> **Theorem 6.37 (Derivatives of lse and softmax).** For every $x\in\mathbb{R}^n$, with $p=\operatorname{softmax}(x)$,
>
> $$\nabla\operatorname{lse}(x)=p,\qquad J_{\operatorname{softmax}}(x)=\operatorname{diag}(p)-pp^\top.$$
>
> The Jacobian is symmetric and each of its rows sums to zero.

*Proof.* By the chain rule, $\dfrac{\partial}{\partial x_j}\ln\sum_ie^{x_i}=\dfrac{e^{x_j}}{\sum_ie^{x_i}}=p_j$. Since $\ln p_i=x_i-\operatorname{lse}(x)$, it follows that $\partial\ln p_i/\partial x_j=\delta_{ij}-p_j$, where $\delta_{ij}$ is $1$ if $i=j$ and $0$ otherwise. So $\partial p_i/\partial x_j=p_i(\delta_{ij}-p_j)$, entry $(i,j)$ of $\operatorname{diag}(p)-pp^\top$. These partial derivatives are continuous, so both functions are differentiable (Week 5, Day 1). Symmetry is visible, and row $i$ sums to $p_i-p_i\sum_jp_j=0$. $\square$

The zero row sums are shift invariance seen through derivatives: moving every $x_i$ together does not change $p$. For Example 2 the first row is $(0.033886,\,-0.009113,\,-0.024772)$, which sums to $0$ up to the rounding shown.

```python
import numpy as np

x = np.array([710.0, 709.0, 705.0])
with np.errstate(all='ignore'):
    naive = np.exp(x) / np.exp(x).sum()                      # inf / inf
    naive_lse = np.log(np.sum(np.exp([-1000.0, -1001.0])))   # log(0)
m = x.max(); e = np.exp(x - m)
print(naive, naive_lse)                                      # nan appears; -inf
print(e / e.sum(), m + np.log(e.sum()))                      # stable softmax and lse
print(np.logaddexp(-1000.0, -1001.0))                        # about -999.6867
```

### 4. Streaming softmax

The stable formula needs the maximum, which takes a pass over the whole row, then the sum, which takes a second pass, then the division, a third. For a very long row held in slow memory, each pass is costly. Can you track the maximum and the sum together in one pass?

> **Definition 6.38 (Streaming summary).** For a row $x_1,x_2,\dots,x_n$ and $1\le j\le n$, the summary after $j$ entries is the pair
>
> $$m_j=\max(x_1,\dots,x_j),\qquad d_j=\sum_{i\le j}e^{x_i-m_j}.$$
>
> Before the first entry put $m_0=-\infty$ and $d_0=0$, and read $e^{-\infty}$ as $0$.

These are what Theorem 6.36 would need if the row ended at $j$.

> **Theorem 6.39 (Streaming update).** For $j=1,\dots,n$,
>
> $$m_j=\max(m_{j-1},x_j),\qquad d_j=d_{j-1}\,e^{m_{j-1}-m_j}+e^{x_j-m_j}.$$
>
> At the end, $\operatorname{softmax}(x)_i=e^{x_i-m_n}/d_n$ and $\operatorname{lse}(x)=m_n+\ln d_n$.

*Proof.* By induction on $j$. For $j=1$ the first term is $d_0\,e^{-\infty}=0$ and the second is $e^0=1$, which is $d_1$. Let $j\ge2$ and suppose that the update has produced $(m_{j-1},d_{j-1})$ as defined. The formula for $m_j$ is clear. For every $i<j$, $e^{x_i-m_j}=e^{x_i-m_{j-1}}\,e^{m_{j-1}-m_j}$, so
$$d_j=e^{m_{j-1}-m_j}\sum_{i\le j-1}e^{x_i-m_{j-1}}+e^{x_j-m_j}=d_{j-1}\,e^{m_{j-1}-m_j}+e^{x_j-m_j}.$$
The last statement is Theorem 6.36(i) with $m=m_n$ and $d=d_n$. $\square$

In words, the old sum is **rescaled** to the new maximum and the new term is added. If the maximum does not change, the factor is $1$; it is never more than $1$, so nothing overflows.

**Example 3.** Stream $x=(2,5,1,5,3)$.

| Step $j$ | $x_j$ | $m_j$ | $d_j$ | Why |
|---|---|---|---|---|
| 1 | 2 | 2 | 1 | first term is $e^0$ |
| 2 | 5 | 5 | $1\cdot e^{-3}+1=1.049787$ | new maximum, old sum rescaled |
| 3 | 1 | 5 | $1.049787+e^{-4}=1.068103$ | maximum unchanged |
| 4 | 5 | 5 | $1.068103+1=2.068103$ | equals the maximum |
| 5 | 3 | 5 | $2.068103+e^{-2}=2.203438$ | maximum unchanged |

The direct sum $\sum_ie^{x_i-5}$ is $e^{-3}+1+e^{-4}+1+e^{-2}=2.203438$, the same. One more pass gives the output $p_i=e^{x_i-m_n}/d_n$: two passes instead of three.

> **Proposition 6.40 (Merging two blocks).** Let two blocks $A$ and $B$ of a row have summaries $(m_A,d_A)$ and $(m_B,d_B)$. Then the two blocks together have $m=\max(m_A,m_B)$ and $d=d_Ae^{m_A-m}+d_Be^{m_B-m}$.

*Proof.* $\sum_{i\in A}e^{x_i-m}=e^{m_A-m}\sum_{i\in A}e^{x_i-m_A}=d_Ae^{m_A-m}$, and the same for $B$. Add the two. $\square$

For the blocks $A=(1,4)$ and $B=(3,1)$: $(m_A,d_A)=(4,1.049787)$ and $(m_B,d_B)=(3,1.135335)$, so $m=4$ and $d=1.049787+1.135335\,e^{-1}=1.467455$, which is $e^{-3}+1+e^{-1}+e^{-3}$ computed directly. Blocks can be processed on different units and merged afterwards.

```python
import numpy as np

x = [2.0, 5.0, 1.0, 5.0, 3.0]
m, d = -np.inf, 0.0
for v in x:
    m_new = max(m, v)
    d = d * np.exp(m - m_new) + np.exp(v - m_new)   # rescale the old sum, add the new term
    m = m_new
    print(m, d)
print(np.exp(np.array(x) - m).sum())                 # direct sum with the final maximum
```

### 5. The affine quantizer

To store a real number in few bits, choose a step size and an offset, and keep only an integer.

> **Definition 6.41 (Affine quantizer).** Let $S>0$ (the **scale**), let $Z$ be an integer (the **zero-point**), let $q_{\min}\le q_{\max}$ be the smallest and largest allowed integers, and let $\operatorname{round}$ send a real number to a nearest integer. A real number $r$ is stored as the integer $q$ and stands for $\hat r$, where
>
> $$q=\min\Bigl(\max\bigl(\operatorname{round}(r/S)+Z,\;q_{\min}\bigr),\;q_{\max}\Bigr),\qquad\hat r=S\,(q-Z).$$
>
> Replacing an integer outside $[q_{\min},q_{\max}]$ by the nearer end is called **clipping**.

Without clipping this is $q=\operatorname{round}(r/S)+Z$. For $b$ bits, unsigned, the allowed integers are $0,\dots,2^b-1$, and the representable values $S(q-Z)$ form a grid. If $Z$ is an allowed integer, then $r=0$ maps to $q=Z$, so zero is represented without error.

**Choosing $S$ and $Z$.** To cover a range $[\alpha,\beta]$ with $\alpha\le0\le\beta$ by the integers $0,\dots,2^b-1$, take $S=(\beta-\alpha)/(2^b-1)$ and let $Z$ be $-\alpha/S$ rounded to an integer. If $-\alpha/S$ is already an integer, the grid runs exactly from $\alpha$ to $\beta$; otherwise rounding $Z$ shifts the whole grid by at most $S/2$. For $b=3$ and the range $[-1,\,2.5]$: $S=3.5/7=0.5$ and $Z=1/0.5=2$. The eight grid values are $-1,-0.5,0,0.5,\dots,2.5$.

> **Theorem 6.42 (Rounding error of the affine quantizer).** In the setting of Definition 6.41, in exact arithmetic:
>
> (i) if $q_{\min}\le\operatorname{round}(r/S)+Z\le q_{\max}$ (no clipping), then $\lvert r-\hat r\rvert\le S/2$;
>
> (ii) $\lvert r-\hat r\rvert\le S/2$ holds exactly for the $r$ in the interval $\bigl[S(q_{\min}-Z-\tfrac12),\;S(q_{\max}-Z+\tfrac12)\bigr]$.

*Proof.* (i) Without clipping $\hat r=S\operatorname{round}(r/S)$, so $r-\hat r=S\bigl(r/S-\operatorname{round}(r/S)\bigr)$, and a nearest integer is at distance at most $\tfrac12$. (ii) Put $t=r/S$ and let $r$ be in the interval. Then a nearest integer to $t$ lies between $q_{\min}-Z$ and $q_{\max}-Z$, so that (i) applies, unless $t$ is at an end of the interval and the tie is broken outwards. In that case clipping returns the end integer, at distance exactly $\tfrac12$ from $t$. If $r$ is above the interval, then $t>q_{\max}-Z+\tfrac12$ while $q-Z\le q_{\max}-Z$, so $\lvert r-\hat r\rvert>S/2$. Below the interval the same holds with the signs reversed. $\square$

The error bound is half the scale:
$$\boxed{\lvert r-\hat r\rvert\le\frac S2\quad\text{when nothing is clipped.}}$$
For the grid above the interval of (ii) is $[-1.25,\,2.75]$. Outside it the error is the distance to the nearest end of the grid, and it exceeds $S/2$.

**Example 4.** With $S=0.5$, $Z=2$ and $q\in\{0,\dots,7\}$:

- $r=1.3$: $r/S=2.6$, $\operatorname{round}=3$, $q=5$, $\hat r=0.5\cdot3=1.5$, error $0.2$.
- $r=-0.74$: $r/S=-1.48$, round $-1$, $q=1$, $\hat r=-0.5$, error $0.24$.
- $r=3.0$: $r/S=6$, and $6+2=8$ is outside the integer range, so it is clipped to $7$, $\hat r=2.5$ and the error is $0.5>S/2$.

Figure 6.7 shows the staircase and the error. Inside the range the error is a sawtooth between $-S/2$ and $S/2$.

![Top, a staircase of dequantized value against input with eight marked grid values; bottom, the error against input, a sawtooth between plus and minus half the step inside the range and growing linearly in the shaded clipped regions at both ends](../../assets/figures/w06/d5-quantizer.svg)

*Figure 6.7. The 3-bit quantizer with $S=0.5$ and $Z=2$. Top: $\hat r$ against $r$. Bottom: the error $r-\hat r$, bounded by $S/2$ inside $[-1.25,2.75]$ and growing in the clipped regions.*

**Ties.** When $r/S$ is exactly halfway between two integers, the error is exactly $S/2$ for either choice. NumPy's `np.round` sends halves to the nearest even integer ($0.5\to0$, $1.5\to2$, $2.5\to2$); some other libraries round halves upwards or away from zero. The bound is the same.

```python
import numpy as np

S, Z, qmin, qmax = 0.5, 2, 0, 7
quant = lambda r: np.clip(np.round(r / S) + Z, qmin, qmax)
dequant = lambda q: S * (q - Z)
r = np.random.default_rng(0).uniform(-1.25, 2.75, 100000)   # inside the unclipped range
print(np.abs(r - dequant(quant(r))).max() <= S / 2 + 1e-12)  # True: error at most S/2
print(dequant(quant(3.0)), abs(3.0 - dequant(quant(3.0))))   # clipped: error 0.5
```

### 6. Differentiating through a rounding step

Suppose that a weight $w$ is used through its quantized value $y=S\operatorname{round}(w/S)$ and that the loss is $L(y)$. Then $y$ is a staircase function of $w$: constant on each step, with jumps between.

> **Definition 6.43 (Straight-through estimator).** For $y=S\operatorname{round}(w/S)$ and a loss $L$ differentiable at $y$, the straight-through estimator of the derivative with respect to $w$ is $g_{\text{ST}}(w)=L'(y)$: the backward pass treats the rounding step as if $\partial y/\partial w$ were $1$.

> **Proposition 6.44 (The straight-through estimator is not the derivative).** Let $S>0$, $y(w)=S\operatorname{round}(w/S)$, $L$ differentiable and $F(w)=L(y(w))$. At every $w$ for which $w/S$ is not halfway between two integers, $F'(w)=0$. So $g_{\text{ST}}(w)\neq F'(w)$ at every such $w$ with $L'(y(w))\neq0$.

*Proof.* If $w/S$ is not halfway between two integers, then $\operatorname{round}(w/S)$ is constant on an interval around $w$. So $y$ and $F$ are constant there and $F'(w)=0$. $\square$

At the jump points $F'$ need not exist. With the true derivative, gradient descent therefore never moves $w$. With the estimator, the loss sees the quantized $y$ in the forward pass, and in the backward pass the gradient computed at $y$ is passed to $w$ unchanged. The motivation is that $y$ stays within $S/2$ of $w$ (Theorem 6.42; Figure 6.8, dotted line). Closeness of values says nothing about derivatives, so this is not a proof that the method works. It is a **biased** substitute that often points in a useful direction. The idea of passing a gradient across a hard threshold as if it were the identity comes from work on stochastic binary neurons (W06R8).

**Example 5.** $S=0.25$, target $t=0.2$, loss $L=(y-t)^2$, learning rate $\eta=0.1$, start $w=0.8$.

| Step | $w$ | $w/S$ | $y$ | $\partial L/\partial y=2(y-t)$ | new $w$ |
|---|---|---|---|---|---|
| 0 | 0.80 | 3.2 | 0.75 | 1.1 | 0.69 |
| 1 | 0.69 | 2.76 | 0.75 | 1.1 | 0.58 |
| 2 | 0.58 | 2.32 | 0.50 | 0.6 | 0.52 |
| 3 | 0.52 | 2.08 | 0.50 | 0.6 | 0.46 |
| 4 | 0.46 | 1.84 | 0.50 | 0.6 | 0.40 |
| 5 | 0.40 | 1.60 | 0.50 | 0.6 | 0.34 |
| 6 | 0.34 | 1.36 | 0.25 | 0.1 | 0.33 |

The latent weight $w$ slides smoothly; the quantized weight $y$ stays put until $w$ crosses a rounding boundary, then jumps (Figure 6.8). By step $6$, $y=0.25$, the grid value nearest the target $0.2$. The bias shows up later. The gradient is evaluated at $y=0.25$, not at $w$, so $w$ keeps drifting downwards until it crosses the boundary $0.125$, where $y$ drops to $0$ and the gradient reverses. From step $24$ on, $w$ repeats the five values $0.16$, $0.15$, $0.14$, $0.13$, $0.12$: $y$ is $0.25$ for four steps and $0$ for the fifth.

![The staircase of the quantized weight against the latent weight with the identity line dotted, a horizontal dashed line at the target, and nine orange points showing the latent weight moving left in small steps along the staircase](../../assets/figures/w06/d5-ste.svg)

*Figure 6.8. Example 5: the start and the first eight straight-through steps. The nine orange points $(w,y)$ move left along the staircase; the quantized weight $y$ changes only when $w$ crosses a rounding boundary.*

```python
import numpy as np

S, t, eta, w = 0.25, 0.2, 0.1, 0.8
for k in range(7):
    y = S * np.round(w / S)            # forward: the quantized weight
    g = 2 * (y - t)                    # dL/dy for L = (y - t)^2
    print(k, round(w, 2), y, round(g, 2))
    w = w - eta * g                    # backward: treat dy/dw as 1
```

When a weight is clipped (outside the grid), the true derivative of the clipping step is $0$, and implementations commonly pass zero gradient there. That refinement is stated here, not derived.

## Today's work

<!-- plan:start -->
**Watch:** none required (optional W06V8, short portion). **Read:** W06R5, W06R6, W06R7 (sections 2.1 and 3), W06R8 (section 4). Practice: round-trip check of the quantizer below.

**Task.** (a) The vector $x=(1000,1001,1002)$ overflows in $e^{x_i}$. Shift by the maximum, compute the softmax, and compute $\mathrm{lse}(x)=\max x+\ln\sum e^{x_i-\max x}$. (b) Process the stream $x=(1,2,3)$ with a running maximum $m$ and sum $d$ ($m_0=-\infty$, $d_0=0$; update $d\leftarrow d\,e^{m_{\text{old}}-m_{\text{new}}}+e^{x-m_{\text{new}}}$) and compare with the direct $\sum e^{x_i-3}$. (c) Quantize with $S=0.05$ and $Z=10$ using $q=\mathrm{round}(r/S)+Z$ and $\hat r=S(q-Z)$ for $r=0.73$, $-0.4$, and $1.234$, and compare each error with $S/2$. (d) For $y=S\,\mathrm{round}(w/S)$ and $L=(y-1)^2$ at $w=0.73$, the true gradient $\partial y/\partial w$ is $0$ almost everywhere. Take one step with the straight-through estimator (treat $\partial y/\partial w=1$) and learning rate $0.1$.

**Check.** (a) The shifted vector is $(-2,-1,0)$, so the softmax is $(0.0900,\,0.2447,\,0.6652)$ and $\mathrm{lse}=1002+\ln(e^{-2}+e^{-1}+1)=1002.4076$. (b) The state evolves $m=1,d=1$; then $m=2$, $d=e^{-1}+1=1.3679$; then $m=3$, $d=1.3679\,e^{-1}+1=1.5032$, equal to $e^{-2}+e^{-1}+1=1.5032$. (c) $r=0.73\to q=25$, $\hat r=0.75$, error $0.02$; $r=-0.4\to q=2$, $\hat r=-0.4$, error $0$; $r=1.234\to q=35$, $\hat r=1.25$, error $0.016$; all are at most $S/2=0.025$. (d) $y=0.75$, $\partial L/\partial y=2(0.75-1)=-0.5$, so the straight-through gradient is $-0.5$ and the new weight is $0.73+0.05=0.78$, which quantizes to $y=0.80$.

**Keep:** The shift-by-maximum rule, the running-sum update, the bound error $\le S/2$, and the sentence "the straight-through estimator is a biased but useful gradient".
<!-- plan:end -->

## Practice with solutions

Work each problem on paper before opening the solution.

**A1 (routine).** Compute $\operatorname{softmax}(900,898,897)$ and $\operatorname{lse}(900,898,897)$ without overflow.

<details markdown="1">
<summary>Solution</summary>

The maximum is $900$, so the shifted vector is $(0,-2,-3)$ and the exponentials are $(1,\;0.135335,\;0.049787)$ with sum $1.185122$. The softmax is $(0.843795,\;0.114195,\;0.042010)$, which sums to $1$. Then $\operatorname{lse}=900+\ln1.185122=900.169846$. The naive formula would give $\infty/\infty$ for every entry.

</details>

**A2 (routine).** With the quantizer $S=0.5$, $Z=2$, integers $0,\dots,7$, quantize $r=-0.6$, $2.2$ and $2.9$. Give $q$, $\hat r$ and the error, and say which errors are within $S/2$.

<details markdown="1">
<summary>Solution</summary>

$r=-0.6$: $r/S=-1.2$, rounds to $-1$, $q=1$, $\hat r=-0.5$, error $0.1$. $r=2.2$: $r/S=4.4$, rounds to $4$, $q=6$, $\hat r=2.0$, error $0.2$. $r=2.9$: $r/S=5.8$, rounds to $6$, $6+2=8$ is clipped to $7$, $\hat r=2.5$, error $0.4$. The first two are within $0.25$. The third exceeds it because $2.9$ lies above $2.75$, the top of the interval in Theorem 6.42.

</details>

**B1 (standard).** Run the streaming update on $x=(0,3,3,1)$. Give $m_j$ and $d_j$ at every step and compare the final $d$ with $\sum_ie^{x_i-3}$.

<details markdown="1">
<summary>Solution</summary>

Step 1: $m=0$, $d=1$. Step 2: new maximum $3$, $d=1\cdot e^{-3}+1=1.049787$. Step 3: $x=3$ equals the maximum, so $d=1.049787+1=2.049787$. Step 4: $x=1$, $d=2.049787+e^{-2}=2.185122$, with $m=3$. Directly, $\sum_ie^{x_i-3}=e^{-3}+1+1+e^{-2}=2.185122$. They agree.

</details>

**C1 (stretch: merging two blocks).** For the blocks $A=(7,4)$ and $B=(8,10)$, find both summaries, merge them with Proposition 6.40 and check against the direct sum. Then show that for any two blocks, the lse of the whole row is the lse of the pair $\bigl(\operatorname{lse}(A),\operatorname{lse}(B)\bigr)$, and check this on the numbers.

<details markdown="1">
<summary>Solution</summary>

$(m_A,d_A)=(7,\;1+e^{-3})=(7,1.049787)$ and $(m_B,d_B)=(10,\;1+e^{-2})=(10,1.135335)$. Then $m=10$ and $d=1.049787\,e^{-3}+1.135335=1.187601$. Directly, $e^{-3}+e^{-6}+e^{-2}+1=1.187601$.

In general $e^{\operatorname{lse}(A)}=\sum_{i\in A}e^{x_i}$, and the same for $B$. So $\ln\bigl(e^{\operatorname{lse}(A)}+e^{\operatorname{lse}(B)}\bigr)=\ln\sum_{\text{all}}e^{x_i}$. Numerically, $\operatorname{lse}(A)=7+\ln1.049787=7.048587$ and $\operatorname{lse}(B)=10+\ln1.135335=10.126928$. The lse of this pair is $10.171934$, and so is $m+\ln d=10+\ln1.187601$.

</details>

**D1 (find the error).** A student computes $\operatorname{lse}(500,498)$ as $\ln\big(1+e^{-2}\big)=0.1269$. What is wrong, and how could you have seen it without computing anything?

<details markdown="1">
<summary>Solution</summary>

The shift was not added back. The formula is $m+\ln\sum e^{x_i-m}$ with $m=500$, giving $500.1269$. The student's value is below $\max x=500$, which is impossible because $\operatorname{lse}(x)\ge\max x$ (Theorem 6.36(iii)). The inequality is a quick test for any log-sum-exp.

</details>

**E1 (transfer: one straight-through step).** A weight is quantized as $y=0.1\operatorname{round}(w/0.1)$, with loss $L=(y-0.2)^2$. At $w=0.47$ take one step with the straight-through estimator and learning rate $0.5$. What are the true gradient and the new $y$?

<details markdown="1">
<summary>Solution</summary>

$w/0.1=4.7$ rounds to $5$, so $y=0.5$. The true gradient $\partial L/\partial w$ is $0$ (Proposition 6.44). The straight-through estimator uses $\partial L/\partial y=2(0.5-0.2)=0.6$, so $w_{\text{new}}=0.47-0.5\cdot0.6=0.17$. Then $0.17/0.1=1.7$ rounds to $2$ and $y=0.2$, exactly the target. A single step crossed several rounding boundaries because the step was large.

</details>

## Common mistakes

- **Subtracting the minimum or the mean instead of the maximum.** Shift invariance allows any constant, but only the maximum guarantees that all exponents are at most $0$. Subtracting the minimum of $(0,800)$ leaves $(0,800)$ and overflows.
- **Forgetting to add $m$ back in the log-sum-exp.** The softmax does not need it but the lse does. A result below $\max x$ is a sign.
- **Forgetting to rescale the old sum in the streaming update.** If the maximum changes, $d$ must be multiplied by $e^{m_{\text{old}}-m_{\text{new}}}$, which is less than $1$. Skipping it gives a sum measured against the wrong maximum.
- **Quoting the bound $S/2$ for clipped values.** The bound needs $r$ inside the interval of Theorem 6.42. Compare $r$ with the ends of the grid first.
- **Thinking the straight-through gradient is the gradient.** It is a substitute that is easy to compute. Gradient descent with it can cycle near a rounding boundary, as in Example 5.

## Why it matters

A softmax over a row of scores must not overflow, and the streaming form finds the normaliser of a long row in one pass over memory, which some fast implementations use for attention scores (Inf, HW). Storing weights as small integers with a scale and zero-point is a basis of low-bit inference (Inf, HW), and training with the rounding step inside the forward pass needs the straight-through trick (Train, Inf). The log-sum-exp returns in Week 10 as the normaliser of the cross-entropy loss.

## Self-test

1. At about what value of $x$ does $e^x$ overflow in double precision, and why is that value $\ln$ of something?
2. Why is the maximum, rather than any other constant, the right shift?
3. Between which two values does $\operatorname{lse}(x)$ lie for a vector with $n$ entries?
4. Under what condition is the quantization error at most $S/2$?
5. Why is the straight-through estimator called biased?

<details markdown="1">
<summary>Answers</summary>

1. About $709.78$, the natural logarithm of the largest finite double, about $1.8\times10^{308}$: $e^x$ exceeds that number exactly when $x$ exceeds its logarithm.
2. It makes every exponent at most $0$, so nothing overflows, and the largest term is $1$, so the sum is at least $1$ and the division is safe.
3. Between $\max x$ and $\max x+\ln n$.
4. When nothing is clipped, that is when $r$ is not beyond the ends of the grid by more than $S/2$.
5. It is not the true derivative: that is $0$ wherever the rounding step is differentiable, and the estimator replaces it by $1$, a systematic difference.

</details>

## Teacher's notes

<details markdown="1">
<summary>Teacher's notes</summary>

**Emphasise.** One trick, three uses: shift invariance gives the stable softmax, the same shift gives lse, and rescaling the shift gives the streaming update. For quantization, the heart of the error bound is one line: rounding to a nearest integer moves a number by at most one half.

**Board plan (about 25 minutes).** Start with the failure: write $e^{710}$ and ask what the computer returns. Derive the shift, then the streaming update, by splitting off the old sum. Draw the staircase of Figure 6.7 and mark the sawtooth. End with the table of Example 5, which shows the latent weight and the jumping quantized weight side by side.

**Ask.** "Why does the shifted sum lie between $1$ and $n$?" "If the new element is smaller than the current maximum, what is the rescaling factor?" "Where is the derivative of the rounding step nonzero?" (Nowhere that it exists.)

**Spot the misconception.** Students often mix up the clipping error with the rounding error. Give $r=3.0$ in the $S=0.5$ quantizer and ask whether the bound holds. Students who think the straight-through gradient is exact should be asked what the true gradient is in Example 5 (zero).

**If time is short.** Do A1, B1, D1 and E1. The quantization material can be reduced to the formula, the bound and one clipped example. The optional video W06V8 is extra, outside the session; the resource table gives only titles and links, and the content was not inspected.

</details>

## Go further

- Show that the softmax with a temperature $\tau>0$, $\operatorname{softmax}(x/\tau)$, is also shift invariant, and use Theorem 6.36(iii) to show that $\tau\,\operatorname{lse}(x/\tau)\to\max x$ as $\tau\to0$ from above.
- Extend the streaming update to carry a weighted sum of vectors $v_i$ with weights $e^{x_i-m_j}$, so that $\sum_ip_iv_i$ is available after one pass. What must be rescaled when the maximum changes?
- For the quantizer, find the largest value of $S$ that guarantees an error of at most $0.01$ on the range $[-1,1]$, and the number of bits that this needs. Week 9 returns to the typical (not worst-case) size of the error.
