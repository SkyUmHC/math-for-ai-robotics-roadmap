# Day 3: Minibatch Gradients and the Adam Step

**Today's question.** When the gradient is computed from a few samples instead of all of them, what does it estimate, how noisy is it, and what does the Adam step do with it?

**By the end of today you can:**

- write a training loss as a mean of sample losses and compute its full gradient and the gradient of one sample or a minibatch;
- show that a uniformly chosen sample gradient is an unbiased estimate of the full gradient, and compute its variance, including how a batch of size $B$ divides it;
- derive the noise floor $\eta\sigma^2/(B(2-\eta))$ of constant-step SGD on a simple loss and say how $\eta$ and $B$ move it;
- carry out Adam steps with bias correction by hand, and explain why the first step has size about $\eta$ whatever the scale of the gradient;
- say what Adam does differently from SGD for two parameters whose gradients differ by a large factor.

**You need.** The gradient of a sum and the chain rule on $\tfrac12(wx-y)^2$ (Week 4, Day 1; Week 5, Day 2). The affine recurrence $x_{k+1}=ax_k+b$ and its fixed point (Week 7, Day 4). Gradient descent and momentum (Days 1 and 2). The little probability used today is defined below; Weeks 8 and 9 treat it fully.

## Study notes

### 1. The loss is an average

In supervised learning the loss over $N$ training samples is a mean of sample losses, and so is its gradient:
$$L(w)=\frac1N\sum_{i=1}^N\ell_i(w),\qquad\nabla L(w)=\frac1N\sum_{i=1}^N\nabla\ell_i(w).$$
Computing $\nabla L$ means touching all $N$ samples at every step, which is too expensive when $N$ is large.

> **Definition 11.16 (Minibatch gradient and SGD).** Let each $\ell_i:\mathbb{R}^n\to\mathbb{R}$, $i=1,\dots,N$, be differentiable and let $B\ge1$ be a whole number. A *minibatch gradient* of size $B$ is
>
> $$g_B(w)=\frac1B\sum_{j=1}^B\nabla\ell_{I_j}(w),$$
>
> where the indices $I_1,\dots,I_B$ are drawn at random from $\{1,\dots,N\}$, either *with replacement* (each uniform, independently of the others) or, for $B\le N$, *without replacement* (all ordered choices of $B$ different indices equally likely). *Stochastic gradient descent* (SGD) is $w_{k+1}=w_k-\eta\,g_B(w_k)$, with a new, independent draw at every step.

For a model with prediction $wx$ and sample loss $\ell_i=\tfrac12(wx_i-y_i)^2$ the sample gradient is $\nabla\ell_i=x_i(wx_i-y_i)$: the residual times the input.

### 2. What a minibatch gradient estimates

A minibatch gradient is a random vector, so we need two words about such vectors.

> **Definition 11.17 (Expectation, variance, unbiased).** Let the random vector $X$ take the values $x_1,\dots,x_M$ with probabilities $p_1,\dots,p_M$. Its *expectation* is $E[X]=\sum_ip_ix_i$ and its *variance* is $\operatorname{Var}X=E\,\lVert X-E[X]\rVert^2$. A random quantity $X$ used to estimate a fixed $g$ is *unbiased* if $E[X]=g$.

Expectation is linear: $E[aX+bY]=aE[X]+bE[Y]$ for numbers $a,b$. For *independent* draws the joint probabilities multiply, so the expectation of a product is the product of the expectations.

> **Proposition 11.18 (The minibatch gradient is unbiased).** With or without replacement, $E[g_B(w)]=\nabla L(w)$.

*Proof.* In both schemes each single index $I_j$ takes each value $1,\dots,N$ with probability $\tfrac1N$. So $E[\nabla\ell_{I_j}]=\tfrac1N\sum_i\nabla\ell_i=\nabla L$. Average over $j$ and use linearity. $\square$

Unbiased does not mean accurate. The spread of one sample gradient around the full gradient is its variance.

> **Theorem 11.19 (Variance of a minibatch gradient).** At a fixed $w$ let $\sigma^2=\frac1N\sum_{i=1}^N\lVert\nabla\ell_i-\nabla L\rVert^2$. With replacement,
>
> $$\operatorname{Var}g_B=\frac{\sigma^2}{B}.$$
>
> Without replacement, for $N\ge2$ and $B\le N$,
>
> $$\operatorname{Var}g_B=\frac{\sigma^2}{B}\cdot\frac{N-B}{N-1}.$$

*Proof.* Put $d_i=\nabla\ell_i-\nabla L$, so $\sum_id_i=0$ and $g_B-\nabla L=\frac1B\sum_jd_{I_j}$. Expand the squared length:
$$\operatorname{Var}g_B=\frac1{B^2}\Bigl(\sum_{j}E\lVert d_{I_j}\rVert^2+\sum_{j\neq k}E\bigl[d_{I_j}\cdot d_{I_k}\bigr]\Bigr).$$
Each of the $B$ first terms equals $\sigma^2$. With replacement, $I_j$ and $I_k$ are independent, so each cross term is $\bigl(\tfrac1N\sum_id_i\bigr)\cdot\bigl(\tfrac1N\sum_id_i\bigr)=0$. Without replacement, the $N(N-1)$ ordered pairs $i\neq i'$ are equally likely, so each cross term is
$$\frac{1}{N(N-1)}\sum_{i\neq i'}d_i\cdot d_{i'}=\frac{1}{N(N-1)}\Bigl(\Bigl\lVert\sum_id_i\Bigr\rVert^2-\sum_i\lVert d_i\rVert^2\Bigr)=-\frac{\sigma^2}{N-1}.$$
There are $B(B-1)$ cross terms, which gives $\frac{\sigma^2}{B}\bigl(1-\frac{B-1}{N-1}\bigr)$. $\square$

With one sample, $B=1$, both formulas give $\sigma^2$. With $B=N$ and no replacement the batch is the whole data set and the variance is $0$.

**Worked example 1.** Data $(x,y)=(1,2),(2,1),(3,0)$, loss $\tfrac12(wx-y)^2$, current $w=2$.

1. Sample gradients $x(wx-y)$: $1(2-2)=0$, $2(4-1)=6$, $3(6-0)=18$.
2. Full gradient: $\tfrac{0+6+18}{3}=8$.
3. Variance of one sample gradient: the deviations are $-8,-2,10$, so $\sigma^2=\tfrac{64+4+100}{3}=56$.
4. Updates with $\eta=0.05$: the full gradient gives $w=2-0.4=1.6$; sample 3 alone gives $2-0.9=1.1$; sample 1 alone gives $2$.
5. Batches of size $2$ without replacement: the three pairs have means $\tfrac{0+6}{2}=3$, $\tfrac{0+18}{2}=9$, $\tfrac{6+18}{2}=12$. Their average is $8$ (unbiased). Their variance is $\tfrac{25+1+16}{3}=14=\tfrac{56}{2}\cdot\tfrac{3-2}{3-1}$.
6. With replacement there are nine equally likely ordered pairs, and the variance of their means is $28=\tfrac{56}{2}$.

The average of the three single-sample updates is exactly the full update, although none of the three equals it.

### 3. Why a constant step size leaves a noise floor

Take the simplest case, one parameter and $\ell_i(w)=\tfrac12(w-a_i)^2$. Then $L$ is smallest at $w^\ast=\bar a$, the mean of the $a_i$, and the sample gradient is $w-a_i$.

> **Theorem 11.20 (Noise floor of constant-step SGD).** Let $\ell_i(w)=\tfrac12(w-a_i)^2$, $\sigma^2=\frac1N\sum_i(a_i-\bar a)^2$, $0<\eta<2$, $w_0$ fixed, and let SGD draw each batch of size $B$ with replacement. Then $e_k=w_k-\bar a$ satisfies
>
> $$E[e_{k+1}^2]=(1-\eta)^2E[e_k^2]+\frac{\eta^2\sigma^2}{B},$$
>
> and
>
> $$E[e_k^2]\;\to\;F=\frac{\eta\,\sigma^2}{B\,(2-\eta)}.$$

*Proof.* The minibatch gradient is $w-\bar a_B$, where $\bar a_B$ is the mean of the drawn values. So $w_{k+1}=(1-\eta)w_k+\eta\,\bar a_B$, and subtracting $\bar a$,
$$e_{k+1}=(1-\eta)\,e_k+\eta\,\xi_k,\qquad\xi_k=\bar a_B-\bar a.$$
By Proposition 11.18 and Theorem 11.19, $E[\xi_k]=0$ and $E[\xi_k^2]=\sigma^2/B$. The new batch is independent of $e_k$, so $E[e_k\xi_k]=E[e_k]\,E[\xi_k]=0$. Square and take expectations to get the recurrence. It is affine with factor $(1-\eta)^2$, which is below $1$, so it tends to its fixed point $F=(1-\eta)^2F+\eta^2\sigma^2/B$ (Week 7, Day 4). Solve for $F$ using $1-(1-\eta)^2=\eta(2-\eta)$. $\square$

This is the Day 1 recurrence with a noise term added. The first part shrinks the old error as plain descent does; the second keeps injecting noise. In fact $E[e_k^2]=F+(1-\eta)^{2k}(e_0^2-F)$: the mean square error approaches the floor $F$, from above or below, and not $0$. For small $\eta$ the floor is about $\eta\sigma^2/(2B)$.

**Worked example 2.** Let $a=(1,2,6)$, so $\bar a=3$ and $\sigma^2=\tfrac{4+1+9}{3}=\tfrac{14}3$. With $\eta=0.2$ and $B=1$ the floor is $\tfrac{0.2\cdot14/3}{1.8}=\tfrac{14}{27}\approx0.519$. With $B=2$ it halves to $\tfrac7{27}\approx0.259$. With $\eta=0.1$ and $B=1$ it is $\tfrac{0.1\cdot14/3}{1.9}\approx0.246$, about half, but the gap to the floor then shrinks by $0.81$ per step instead of $0.64$. Starting from $w_0=0$, so that $e_0^2=9$, one step with $\eta=0.2$, $B=1$ gives $E[e_1^2]=0.64\cdot9+0.04\cdot\tfrac{14}3\approx5.95$.

So there are two levers. A smaller step lowers the floor but slows the early progress. A larger batch lowers the floor at a higher cost per step.

![Mean squared error on a log axis against step number for SGD with batch sizes 1 and 4 and for full-gradient descent, with dotted horizontal lines at the noise floors and one thin noisy random run](../../assets/figures/w11/d3-sgd.svg)

*Figure 11.5. Constant-step SGD with $\eta=0.2$ and $a=(1,2,6)$ from $w_0=0$. The thick curves are $E[e_k^2]$; the thin line is $e_k^2$ in one random run. Full-gradient descent keeps falling; SGD levels off at $\eta\sigma^2/(B(2-\eta))$.*

### 4. The Adam step

SGD uses one step size for all parameters, although their gradients can differ in scale by factors of thousands. **Adam** keeps a running average of the gradient and of its square, separately for each parameter, and divides.

> **Definition 11.21 (Adam).** Let $\eta>0$, $\beta_1\in[0,1)$, $\beta_2\in(0,1)$ and $\varepsilon\ge0$. Start with $m_0=v_0=0$. At step $t=1,2,\dots$ let $g_t$ be the gradient at $\theta_{t-1}$ and set, component by component,
>
> $$m_t=\beta_1m_{t-1}+(1-\beta_1)\,g_t,\qquad v_t=\beta_2v_{t-1}+(1-\beta_2)\,g_t^2,$$
>
> $$\hat m_t=\frac{m_t}{1-\beta_1^t},\qquad\hat v_t=\frac{v_t}{1-\beta_2^t},\qquad\theta_t=\theta_{t-1}-\eta\,\frac{\hat m_t}{\sqrt{\hat v_t}+\varepsilon}.$$

The usual values are $\beta_1=0.9$ and $\beta_2=0.999$, with $\varepsilon$ about $10^{-8}$ to keep the division safe. The *first moment* $m_t$ is $(1-\beta_1)$ times the velocity of Day 2 with $\beta=\beta_1$. The *second moment* $v_t$ is **not** the velocity, despite the letter: $\sqrt{v_t}$ measures the typical size of the recent gradients.

> **Proposition 11.22 (What the bias correction does).**
>
> (i) $\hat m_t$ is a weighted average of $g_1,\dots,g_t$ whose weights $\dfrac{(1-\beta_1)\,\beta_1^{t-s}}{1-\beta_1^t}$ add to $1$, and $\hat v_t$ is the same kind of average of $g_1^2,\dots,g_t^2$ with $\beta_2$.
>
> (ii) If every $g_s=g$, then $\hat m_t=g$ and $\hat v_t=g^2$ for all $t$.
>
> (iii) If the $g_s$ are random with the same expectation $\bar g$, then $E[m_t]=(1-\beta_1^t)\,\bar g$ and $E[\hat m_t]=\bar g$.

*Proof.* (i) Unrolling the recursion gives $m_t=(1-\beta_1)\sum_{s=1}^t\beta_1^{t-s}g_s$, and $\sum_{s=1}^t\beta_1^{t-s}=\frac{1-\beta_1^t}{1-\beta_1}$. The same holds for $v_t$. (ii) An average of equal values is that value. (iii) Take expectations in (i). $\square$

Both averages start at $0$, which pulls the early values towards zero: with a constant gradient $g$, $m_1=0.1\,g$, only a tenth of the truth. Part (iii) is why the division is called *bias correction*. Figure 11.6 (right) shows the raw and corrected first moment for $g=1$.

> **Theorem 11.23 (The first step, and the scale of the gradient).**
>
> (i) In each component with $\varepsilon>0$ or $g_1\neq0$, $\theta_1-\theta_0=-\eta\,\dfrac{g_1}{\lvert g_1\rvert+\varepsilon}$. Its size is at most $\eta$, and it equals $\eta$ when $\varepsilon=0$.
>
> (ii) Let $\varepsilon=0$ and $g_1\neq0$ in a component. If that component of all of $g_1,\dots,g_t$ is multiplied by the same number $s>0$, the step $\theta_t-\theta_{t-1}$ in that component is unchanged.

*Proof.* (i) At $t=1$ the bias correction gives $\hat m_1=g_1$ and $\hat v_1=g_1^2$, and $\sqrt{g_1^2}=\lvert g_1\rvert$. (ii) By Proposition 11.22(i), $\hat m_t$ is multiplied by $s$ and $\hat v_t$ by $s^2$, so $\sqrt{\hat v_t}$ is multiplied by $s$. Also $\hat v_t>0$ because $g_1\neq0$. The ratio $\hat m_t/\sqrt{\hat v_t}$ does not change. $\square$

So the first step is close to $-\eta$ times the sign of the gradient, and **Adam's step does not depend on the scale of the gradient**, as long as $\varepsilon$ is negligible. SGD's step $\eta g$ scales with the gradient. If the whole loss is multiplied by $s>0$, then by induction an Adam run with $\varepsilon=0$ visits exactly the same points.

**Worked example 3.** Take $\beta_1=0.9$, $\beta_2=0.999$, $\eta=0.05$, gradients $g_1=3$, $g_2=1$ for one parameter, $\varepsilon$ negligible.

- $t=1$: $m_1=0.3$, $v_1=0.001\cdot9=0.009$. Corrections: $\hat m_1=\tfrac{0.3}{0.1}=3$, $\hat v_1=\tfrac{0.009}{0.001}=9$. Step size: $0.05\cdot\tfrac{3}{3}=0.05$.
- $t=2$: $m_2=0.9(0.3)+0.1(1)=0.37$ and $v_2=0.999(0.009)+0.001(1)=0.009991$. Corrections: $\hat m_2=\tfrac{0.37}{0.19}\approx1.947$ and $\hat v_2=\tfrac{0.009991}{0.001999}\approx4.998$. Step size: $0.05\cdot\tfrac{1.947}{2.236}\approx0.0436$.

Without the correction the first step would be $0.05\cdot\tfrac{0.3}{\sqrt{0.009}}\approx0.158$, about $3.16$ times too large. That factor is $(1-\beta_1)/\sqrt{1-\beta_2}$.

**Two parameters at different scales.** Let the first gradients be $(0.02,\ 50)$. SGD with $\eta=0.05$ moves them by $(0.001,\ 2.5)$, a ratio of $2500$. Adam moves both by $0.05$. This separate rescaling of each parameter is why Adam is popular for models whose parameters have very different gradient scales. One caution: if $\lvert g\rvert$ is not much larger than $\varepsilon$, the step shrinks. With $g=10^{-9}$, $\varepsilon=10^{-8}$ and $\eta=0.05$ the step is $0.05\cdot\tfrac{10^{-9}}{10^{-9}+10^{-8}}\approx0.0045$.

![Left: first-step size against gradient size on log axes. The SGD step is a rising straight line and the Adam step is a flat line at the learning rate. Right: the raw first moment rises slowly towards 1 for a constant gradient of 1, while the bias-corrected value equals 1 from the first step](../../assets/figures/w11/d3-adam.svg)

*Figure 11.6. Left: SGD's first step grows with the gradient; Adam's does not (here $\eta=0.05$). Right: the bias correction removes the start-up shortfall of $m_t$.*

### 5. Check it by computer

```python
import numpy as np

x = np.array([1.0, 2.0, 3.0]); y = np.array([2.0, 1.0, 0.0]); w = 2.0
g = x * (w * x - y)                      # one gradient per sample
print(g, g.mean(), g.var())              # [0 6 18], 8, 56
print([float(g[list(p)].mean()) for p in [(0, 1), (0, 2), (1, 2)]])   # batches of two

m = v = 0.0
for t, gt in enumerate([3.0, 1.0], start=1):
    m = 0.9 * m + 0.1 * gt; v = 0.999 * v + 0.001 * gt**2
    step = 0.05 * (m / (1 - 0.9**t)) / np.sqrt(v / (1 - 0.999**t))
    print(t, round(float(step), 4))                  # 0.05, 0.0436
```

## Today's work

<!-- plan:start -->
**Watch:** W11V3. **Read:** W11R5, "Per-parameter adaptive learning rate methods"; optionally W11R6, Algorithm 1.

**Task.** (a) For prediction $wx$ and sample loss $\frac12(wx-y)^2$ with data $(x,y)=(1,1)$ and $(2,0)$, current $w=1$, and step size $0.1$, compute both sample gradients, the full mean-gradient update, and the update from sample 2 alone. Find the expectation and variance of the gradient when one sample is chosen uniformly. (b) Take the first Adam step on the full gradient with $\beta_1=0.9$, $\beta_2=0.999$, learning rate $0.1$, and $\varepsilon$ negligible. Find $m$, $v$, their bias-corrected values, and the step. Then repeat with all gradients multiplied by $10$.

**Check.** (a) Sample gradients $0$ and $4$; full mean gradient $2$ gives $w=0.8$; sample 2 alone gives $w=0.6$. The expectation of the one-sample gradient is $2$ (the full gradient) and its variance is $4$. (b) Full gradient $g=2$: $m=0.2$, $v=0.004$, corrected $\hat m=2$, $\hat v=4$, step $0.1\cdot2/\sqrt4=0.1$. Multiplying the gradients by $10$ leaves the step unchanged at $0.1$.

**Keep:** The sample gradients, the unbiasedness statement, and why the first Adam step does not depend on gradient scale.
<!-- plan:end -->

## Practice with solutions

Work each problem on paper before opening the solution.

**A1 (routine).** Prediction $wx$, sample loss $\tfrac12(wx-y)^2$, data $(x,y)=(1,3),(3,3)$, $w=2$, $\eta=0.2$. Find both sample gradients, the full gradient and the update from it, the update from sample 1 alone, and the expectation and variance of the one-sample gradient.

<details markdown="1">
<summary>Solution</summary>

Sample gradients: $1(2-3)=-1$ and $3(6-3)=9$. Full gradient: $\tfrac{-1+9}{2}=4$, giving $w=2-0.8=1.2$. Sample 1 alone gives $2-0.2(-1)=2.2$. The expectation of the one-sample gradient is $4$, the full gradient. Its variance is $\tfrac{(-5)^2+5^2}{2}=25$.

</details>

**A2 (routine).** Continue A1 with a minibatch of size $2$. List the four equally likely ordered pairs drawn with replacement and their gradient means. Confirm the mean of the batch gradient and find its variance. What happens without replacement?

<details markdown="1">
<summary>Solution</summary>

The pairs $(1,1),(1,2),(2,1),(2,2)$ give the means $-1,\ 4,\ 4,\ 9$. Their average is $4$, so the batch gradient is unbiased. The variance is $\tfrac{25+0+0+25}{4}=12.5=\tfrac{25}{2}=\sigma^2/B$. Without replacement the batch always contains both samples, so it always equals $4$ and the variance is $0$, as the factor $\tfrac{N-B}{N-1}=0$ says.

</details>

**B1 (standard).** Take the first two Adam steps with $\beta_1=0.9$, $\beta_2=0.999$, $\eta=0.01$, gradients $g_1=-4$, $g_2=-2$, and $\varepsilon$ negligible. Give $m_t,v_t,\hat m_t,\hat v_t$ and the step $\theta_t-\theta_{t-1}$ each time.

<details markdown="1">
<summary>Solution</summary>

$t=1$: $m_1=-0.4$, $v_1=0.001\cdot16=0.016$, $\hat m_1=-4$, $\hat v_1=16$, step $=-0.01\cdot\tfrac{-4}{4}=+0.01$. $t=2$: $m_2=0.9(-0.4)+0.1(-2)=-0.56$; $v_2=0.999(0.016)+0.001(4)=0.019984$; $\hat m_2=\tfrac{-0.56}{0.19}\approx-2.947$; $\hat v_2=\tfrac{0.019984}{0.001999}\approx9.997$, so $\sqrt{\hat v_2}\approx3.162$; step $\approx-0.01\cdot\tfrac{-2.947}{3.162}\approx+0.00932$. The gradient is negative, so the parameter increases.

</details>

**C1 (stretch: the noise floor).** For $\ell_i=\tfrac12(w-a_i)^2$ with $a=(0,3,9)$, find $\bar a$ and $\sigma^2$, and the floor for $\eta=0.1$, $B=1$; for $\eta=0.05$, $B=1$; and for $\eta=0.1$, $B=4$. Which change costs more per step, and which slows the early progress?

<details markdown="1">
<summary>Solution</summary>

$\bar a=4$ and $\sigma^2=\tfrac{16+1+25}{3}=14$. Floors: $\tfrac{0.1\cdot14}{1.9}=\tfrac{14}{19}\approx0.737$; $\tfrac{0.05\cdot14}{1.95}\approx0.359$; $\tfrac{0.1\cdot14}{4\cdot1.9}=\tfrac{7}{38}\approx0.184$. Halving $\eta$ roughly halves the floor, but the factor on the mean error goes from $0.9$ to $0.95$ per step, so early progress is slower. Taking $B=4$ cuts the floor to a quarter and keeps the factor $0.9$, but each step touches four samples instead of one.

</details>

**D1 (find the error).** A student computes the first Adam step for $g_1=5$ ($\beta_1=0.9$, $\beta_2=0.999$, $\eta=0.02$, $\varepsilon$ negligible) as $0.02\cdot\dfrac{m_1}{\sqrt{v_1}}=0.02\cdot\dfrac{0.5}{\sqrt{0.025}}\approx0.0632$ and concludes that Adam's first step is larger than $\eta$. Find the mistake and give the correct step.

<details markdown="1">
<summary>Solution</summary>

The student skipped the bias correction. Correctly $\hat m_1=\tfrac{0.5}{0.1}=5$ and $\hat v_1=\tfrac{0.025}{0.001}=25$, so the step has size $0.02\cdot\tfrac{5}{5}=0.02=\eta$, the same for every $g_1>0$. The uncorrected value is $(1-\beta_1)/\sqrt{1-\beta_2}\approx3.16$ times too large.

</details>

**E1 (transfer: parameters on different scales).** Two parameters have first gradients $(4\cdot10^{-4},\ 0.2)$. Compare the SGD steps and the Adam first steps for $\eta=0.05$ and $\varepsilon=10^{-8}$, and give the ratio of the two step sizes in each case.

<details markdown="1">
<summary>Solution</summary>

SGD: $0.05\cdot(4\cdot10^{-4},\,0.2)=(2\cdot10^{-5},\ 0.01)$, ratio $500$. Adam: both gradients are much larger than $\varepsilon$, so both steps are about $0.05$, ratio $1$. The parameter that SGD would barely move is moved as much as the other one.

</details>

## Common mistakes

- **Saying "unbiased" when you mean "accurate".** Unbiased means that the average over the random choice is correct. A single sample gradient can be far from $\nabla L$; its variance is $\sigma^2$.
- **Dividing the variance by $B$ twice, or not at all.** One draw has variance $\sigma^2$, and a mean of $B$ independent draws has $\sigma^2/B$. A batch drawn without replacement from $N$ items has the extra factor $(N-B)/(N-1)$.
- **Forgetting the bias correction.** Using $m_t$ and $v_t$ directly makes the first step about $3.16$ times too large with the usual values, and the next few steps are even further off. You notice it when the first step is not $\eta$.
- **Treating Adam's operations as matrix operations.** The square, the square root and the division are taken component by component.
- **Expecting constant-step SGD to converge to the minimiser.** The mean square error settles at a noise floor. To drive it to zero you need the full gradient, a shrinking step or a growing batch.

## Why it matters

Training sets are too large to use every sample at each step, so the gradient is estimated from a minibatch and the loss curve shows noise (Train). Adam rescales each parameter's step by the typical size of its own gradient, so parameters with very different gradient scales all make progress (Train). The unbiasedness fact is the same one that justifies estimating an average by sampling (Sim, Inf).

## Self-test

1. Why is a uniformly chosen sample gradient an unbiased estimate of the full gradient?
2. If one sample gradient has variance $\sigma^2$, what is the variance of the mean of $B$ independent draws?
3. In Theorem 11.20, what is the long-run mean square error for $B=1$?
4. What are $\hat m_1$ and $\hat v_1$ in terms of $g_1$?
5. If all gradients are multiplied by $100$, what happens to SGD's step and to Adam's step?

<details markdown="1">
<summary>Answers</summary>

1. Each sample has probability $1/N$, so the expected gradient is $\tfrac1N\sum_i\nabla\ell_i=\nabla L$.
2. $\sigma^2/B$.
3. $\eta\sigma^2/(2-\eta)$, not zero.
4. $\hat m_1=g_1$ and $\hat v_1=g_1^2$.
5. SGD's step is multiplied by $100$. Adam's step is unchanged when $\varepsilon$ is negligible.

</details>

## Teacher's notes

<details markdown="1">
<summary>Teacher's notes</summary>

**Emphasise.** Two separate ideas share the day. First: the sample gradient is a random vector with the full gradient as its expectation, so its error is measured by a variance that a batch divides. Second: Adam's step is a ratio in which the scale cancels. Keep the two apart; students merge them because both appear in the same training loop.

**Board plan (about 25 minutes).** Write the three sample gradients of Worked example 1 in a row, take their mean, then take the three pair means and show that they average to the same number. Next, write $e_{k+1}=(1-\eta)e_k+\eta\xi_k$ and ask what the Day 1 recurrence is missing. For Adam, fill one table of $m,v,\hat m,\hat v$ for two steps.

**Ask.** "If I choose sample 3 alone, I move too far. Why is the method still sound?" (On average it moves correctly.) "What would Adam do if I multiplied the loss by $1000$?" (Take the same steps, while $\varepsilon$ is negligible.)

**Spot the misconception.** A student who gives the variance $0$ for a randomly chosen sample has confused the expectation with the value of one draw. A student whose first Adam step is about $3.16\,\eta$ skipped the correction.

**If time is short.** Do A1, B1 and D1. State Theorem 11.19 for replacement only, give the floor formula without its derivation and leave C1 for later.

</details>

## Go further

- With a step size that shrinks like $\eta_k=\eta_0/(1+ck)$, what does the recurrence of Theorem 11.20 suggest about the long-run error? Test it numerically.
- Draw $10\,000$ minibatches of size $2$ with and without replacement from the data of Worked example 1, with a fixed random seed, and compare the sample variances with Theorem 11.19.
- Resource W11R6, Algorithm 1, is the original statement of Adam. It writes $\alpha$ for the step size. Match each of its lines with a line of Definition 11.21.
