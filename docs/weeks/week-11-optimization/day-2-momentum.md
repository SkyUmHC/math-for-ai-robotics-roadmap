# Day 2: Momentum

**Today's question.** What does a velocity term add to a gradient step, how do you compute it without mixing up the parameter and the velocity, and why can the iterate overshoot and still converge faster?

**By the end of today you can:**

- carry out momentum steps $v_t=\beta v_{t-1}+g_t$, $\theta_t=\theta_{t-1}-\eta v_t$ by hand, keeping the parameter and the velocity in separate columns of a table;
- unroll the velocity as a weighted sum of past gradients and find the effective step $\eta/(1-\beta)$ for a steady gradient;
- eliminate $v$ on a quadratic to get a second-order difference equation, and read stability and oscillation from its roots;
- use the window $(1-\sqrt\beta)^2<\eta\lambda<(1+\sqrt\beta)^2$ to explain why tuned momentum has rate $\sqrt\beta$ in every direction at once;
- explain why a sign change in the iterate is expected under momentum and is not by itself a failure.

**You need.** Gradient descent on a quadratic, the error recurrence and the best rate $(\kappa-1)/(\kappa+1)$ (Day 1). Second-order difference equations and their characteristic polynomial (Week 7, Day 4). Complex numbers and their modulus (Week 1, Day 5).

## Study notes

### 1. The problem momentum tries to fix

Day 1 ended with a bad trade. In a long narrow valley the step size must be small enough for the steep direction, so progress along the valley floor is slow. With a larger step the iterate zigzags across the valley (Figure 11.2): the part of the gradient across the valley points alternately one way and the other, while the small part along the valley keeps the same sign step after step. **Momentum** keeps a running memory of past gradients. A component that keeps changing sign largely cancels in the memory. A component that keeps its sign adds up.

### 2. The update rule

> **Definition 11.11 (Gradient descent with momentum).** Let $f:\mathbb{R}^n\to\mathbb{R}$ be differentiable, $\eta>0$ a step size, $0\le\beta<1$ the *momentum parameter*, $\theta_0$ a start and $v_0=0$ the initial *velocity*. For $t=1,2,\dots$,
>
> $$g_t=\nabla f(\theta_{t-1}),\qquad v_t=\beta\,v_{t-1}+g_t,\qquad\theta_t=\theta_{t-1}-\eta\,v_t.$$

This is also called the *heavy-ball method*. With $\beta=0$ it is plain gradient descent. Sources differ in how they write it. Resource W11R5 puts the step size inside the velocity: it keeps $\tilde v_t=\mu\tilde v_{t-1}-\eta g_t$ and sets $\theta_t=\theta_{t-1}+\tilde v_t$. With a constant step size, $\tilde v_t=-\eta v_t$ when $\mu=\beta$, so both forms give the same parameters. Other sources use $(1-\beta)g_t$ in place of $g_t$, which rescales the velocity and therefore the step size. State the form before you compare numbers.

Compute with a table of columns $t$, $g_t$, $v_t$, $\theta_t$, filled one row at a time: *new velocity from old velocity and current gradient, then new parameter from old parameter and new velocity.*

**Worked example 1 (supplied gradients).** Take $\beta=0.9$, $\eta=0.2$, $\theta_0=3$, $v_0=0$ and the gradients $g_1=1$, $g_2=2$, $g_3=-1$.

| $t$ | $g_t$ | $v_t=0.9\,v_{t-1}+g_t$ | $\theta_t=\theta_{t-1}-0.2\,v_t$ |
|---|---|---|---|
| $1$ | $1$ | $0+1=1$ | $3-0.2=2.8$ |
| $2$ | $2$ | $0.9+2=2.9$ | $2.8-0.58=2.22$ |
| $3$ | $-1$ | $2.61-1=1.61$ | $2.22-0.322=1.898$ |

At $t=3$ the gradient has changed sign, yet the velocity is still positive, so $\theta$ keeps moving in the old direction. That is the memory at work.

### 3. What the velocity is

> **Proposition 11.12 (The velocity is a weighted sum of past gradients).** In Definition 11.11,
>
> $$v_t=\sum_{s=1}^{t}\beta^{\,t-s}g_s.$$
>
> If every $g_s=g$, then $v_t=\dfrac{1-\beta^t}{1-\beta}\,g$, which tends to $\dfrac{g}{1-\beta}$. If $g_s=(-1)^{s+1}g$, then $v_t=(-1)^{t+1}\dfrac{1-(-\beta)^t}{1+\beta}\,g$, whose size tends to $\dfrac{\lVert g\rVert}{1+\beta}$.

*Proof.* The formula holds for $t=1$, and $v_t=\beta v_{t-1}+g_t$ carries it from $t-1$ to $t$. The two special cases are geometric series with ratio $\beta$ and $-\beta$. $\square$

Check against the table: $v_3=g_3+0.9g_2+0.81g_1=-1+1.8+0.81=1.61$. Recent gradients count most and old ones fade geometrically. For a steady gradient each step moves the parameter by about $\dfrac{\eta}{1-\beta}\,g$ in the long run: with $\beta=0.9$ that is ten times the plain step. For an alternating gradient the velocity is smaller than a single gradient. Consistent directions are amplified and zigzag directions are damped.

### 4. Momentum on a quadratic

> **Proposition 11.13 (Momentum on a quadratic).** Let $f$ be the quadratic of Proposition 11.5, let $q$ be a unit eigenvector of $H$ with eigenvalue $\lambda$, and let $c_t=q^\top(\theta_t-x^\ast)$ be the error along $q$. Then $c_1=(1-\eta\lambda)\,c_0$, and for $t\ge2$
>
> $$c_t=(1+\beta-\eta\lambda)\,c_{t-1}-\beta\,c_{t-2}.$$

*Proof.* Here $g_t=H(\theta_{t-1}-x^\ast)$, and $q^\top H=\lambda q^\top$. With $u_t=q^\top v_t$, taking $q^\top$ of the two update equations gives $u_t=\beta u_{t-1}+\lambda c_{t-1}$ and $c_t=c_{t-1}-\eta u_t$. Since $u_0=0$, $c_1=c_0-\eta\lambda c_0$. For $t\ge2$ the second equation gives $u_t=(c_{t-1}-c_t)/\eta$ and $u_{t-1}=(c_{t-2}-c_{t-1})/\eta$. Put both into the first and multiply by $\eta$:
$$c_{t-1}-c_t=\beta\,(c_{t-2}-c_{t-1})+\eta\lambda\,c_{t-1}.\qquad\square$$

So each eigen-direction of the Hessian again moves on its own, and now obeys a second-order difference equation (Week 7, Day 4). Its characteristic polynomial is
$$p(r)=r^2-a\,r+\beta,\qquad a=1+\beta-\eta\lambda.$$
The solutions are built from powers of its two roots, so everything depends on the size of the roots.

> **Theorem 11.14 (Stability and oscillation).** Let $0\le\beta<1$, $\eta>0$, $\lambda>0$ and $p$ as above.
>
> (i) Both roots of $p$ have modulus below $1$ exactly when $0<\eta\lambda<2(1+\beta)$.
>
> (ii) If $\beta>0$ and $(1-\sqrt\beta)^2<\eta\lambda<(1+\sqrt\beta)^2$, the roots are a non-real conjugate pair of modulus $\sqrt\beta$.
>
> (iii) At the two ends of this window the root is repeated, $\sqrt\beta$ or $-\sqrt\beta$. Outside the closed window the roots are real and different, and one has modulus above $\sqrt\beta$.
>
> (iv) On the quadratic of Proposition 11.5, momentum converges to $x^\ast$ from every start exactly when $\eta\lambda_{\max}<2(1+\beta)$.

*Proof.* The roots $r_1,r_2$ satisfy $r_1r_2=\beta$, and $p(1)=\eta\lambda$, $p(-1)=2(1+\beta)-\eta\lambda$.

(i) Non-real roots are conjugates with $\lvert r_1\rvert^2=\beta<1$. Then $p$ has no real zero, so $p(1)$ and $p(-1)$ are both positive. Real roots inside $(-1,1)$ make $p(\pm1)=(\pm1-r_1)(\pm1-r_2)$ positive. Conversely, let the roots be real with $p(1)>0$ and $p(-1)>0$. From $p(1)>0$ both lie on the same side of $1$; both above $1$ would make the product exceed $1$, so both are below. In the same way both are above $-1$. Since $p(1)=\eta\lambda>0$ already, the condition is $p(-1)>0$.

(ii) The discriminant $a^2-4\beta$ is negative exactly when $-2\sqrt\beta<a<2\sqrt\beta$, which rearranges to the window. Then $\lvert r\rvert^2=r_1r_2=\beta$.

(iii) At the ends $a=\pm2\sqrt\beta$ and the root is $a/2$. Outside, $a^2>4\beta$ gives two different real roots with product $\beta$. They cannot both have modulus at most $\sqrt\beta$, because that would force two equal values $\pm\sqrt\beta$.

(iv) If $\eta\lambda_{\max}<2(1+\beta)$, then by (i) every root in every direction is inside the unit circle, so every $c_t\to0$. Otherwise, for $\beta=0$ this is Theorem 11.7. For $\beta>0$ take $\lambda=\lambda_{\max}$ and $c_0\neq0$. One root $r$ has $\lvert r\rvert\ge1$; it is real, and the other root $s$ has $\lvert s\rvert < 1$. The recurrence with $c_{-1}=c_0$ reproduces $c_1=(1-\eta\lambda)c_0$, so $c_t=Cr^t+Ds^t$ for $t\ge-1$. If $c_t\to0$ then $C=0$, and $c_0=c_{-1}$ gives $s=1$, which is impossible as $p(1)=\eta\lambda\neq0$. $\square$

Three consequences. First, plain gradient descent allows $\eta\lambda<2$, so momentum in this form allows a larger step. Second, *every* direction whose $\eta\lambda$ lies inside the window has root modulus exactly $\sqrt\beta$, whatever its curvature. Third, complex roots mean a rotation: the solution is $c_t=(\sqrt\beta)^t(C_1\cos t\varphi+C_2\sin t\varphi)$, so it swings across zero inside a shrinking envelope. This is overshoot: the velocity carries the iterate past the minimiser, and it comes back. It is the normal behaviour of an underdamped system, not a bug.

![Largest root modulus against the product of step size and curvature for three momentum values. The curve for beta equal to 0 is a V that reaches zero at 1. The curves for 0.36 and 0.81 have flat floors at 0.6 and 0.9 over a long interval, then rise past 1 at the stability limit](../../assets/figures/w11/d2-modulus.svg)

*Figure 11.3. The larger root modulus as a function of $\eta\lambda$. Plain descent ($\beta=0$) has a sharp V. With momentum the curve is flat at $\sqrt\beta$ across the whole window.*

**Worked example 2 (an untuned choice is not automatically better).** Take one direction with $\lambda=4$, $\beta=0.6$, $\eta=0.15$ and $\theta_0=2$, so $\eta\lambda=0.6$ and $a=1$. This is inside the window, and $1-4\cdot0.6=-1.4$ is the negative discriminant, so the roots have modulus $\sqrt{0.6}\approx0.775$. Running the rule of Definition 11.11:
$$\theta_1=0.8,\ \theta_2=-0.4,\ \theta_3=-0.88,\ \theta_4=-0.64,\ \theta_5=-0.112.$$
The sign changes between $t=1$ and $t=2$. Check with Proposition 11.13: $\theta_2=\theta_1-0.6\,\theta_0=0.8-1.2=-0.4$. Plain gradient descent with the same $\eta$ has factor $1-0.6=0.4$, far below $0.775$, so here it converges much faster. Momentum pays off only when a range of curvatures forces plain descent to use a small step.

### 5. Tuning: why the rate becomes $\sqrt\beta$

> **Theorem 11.15 (Tuned momentum on a quadratic).** Let all eigenvalues of $H$ lie in $[\mu,L]$ with $0<\mu\le L$, and let $\kappa=L/\mu$. Choose
>
> $$\sqrt\beta=\frac{\sqrt\kappa-1}{\sqrt\kappa+1},\qquad\eta=\frac{4}{(\sqrt L+\sqrt\mu)^2}.$$
>
> Then in every eigen-direction both roots have modulus $\sqrt\beta$.

*Proof.* Here $\sqrt\beta=\dfrac{\sqrt L-\sqrt\mu}{\sqrt L+\sqrt\mu}$, so $1-\sqrt\beta=\dfrac{2\sqrt\mu}{\sqrt L+\sqrt\mu}$ and $1+\sqrt\beta=\dfrac{2\sqrt L}{\sqrt L+\sqrt\mu}$. Squaring shows $(1-\sqrt\beta)^2=\eta\mu$ and $(1+\sqrt\beta)^2=\eta L$. So every $\eta\lambda$ lies in the closed window, and Theorem 11.14(ii) and (iii) apply. $\square$

Compare with plain descent, whose best rate is $\dfrac{\kappa-1}{\kappa+1}$: with momentum the condition number enters as $\sqrt\kappa$, so for large $\kappa$ the number of steps on a quadratic falls from order $\kappa$ to order $\sqrt\kappa$. At the two ends of the window the roots are repeated, which puts an extra factor $1+Ct$ in front of $(\sqrt\beta)^t$; it does not change the rate.

**Worked example 3 (tuned for $\kappa=16$).** Curvatures $\mu=1$, $L=16$. Then $\sqrt\kappa=4$, $\sqrt\beta=\tfrac35$, $\beta=0.36$ and $\eta=\tfrac{4}{(4+1)^2}=0.16$. Check the window: $\eta\mu=0.16=(1-0.6)^2$ and $\eta L=2.56=(1+0.6)^2$. Both directions have root modulus $0.6$, against the best plain rate $\tfrac{15}{17}\approx0.88$. From $(12,1)^\top$ on $f=\tfrac12(x^2+16y^2)$, reducing $\lVert\theta\rVert$ to $10^{-4}$ of its start takes $74$ plain steps and $23$ momentum steps.

![Contour ellipses of a quadratic with eigenvalues 1 and 16 and two paths from the same start point at the right. Gradient descent zigzags with small steps and is still some way from the minimiser after 24 steps. The momentum path swings wider but ends at the minimiser](../../assets/figures/w11/d2-paths.svg)

*Figure 11.4. $24$ steps of plain descent (best step, rate $15/17$) and of tuned momentum ($\beta=0.36$, $\eta=0.16$, rate $0.6$) on the same quadratic.*

### 6. Check it by computer

```python
import numpy as np

H = np.diag([1.0, 16.0])
def run(beta, eta, n=24):
    x, v = np.array([12.0, 1.0]), np.zeros(2)
    for _ in range(n):
        v = beta * v + H @ x          # velocity first
        x = x - eta * v               # then the parameter
    return np.linalg.norm(x)

print(run(0.0, 2 / 17))   # plain descent: about 0.6
print(run(0.36, 0.16))    # momentum: about 6e-4
```

The two printed numbers are the sizes of the iterate after $24$ steps. The start has size about $12.04$.

## Today's work

<!-- plan:start -->
**Watch:** W11V2. **Read:** W11R5, the momentum part of "SGD and bells and whistles".

**Task.** (a) Use $v_t=0.5v_{t-1}+g_t$ and $\theta_t=\theta_{t-1}-0.1v_t$ with $\theta_0=1$, $v_0=0$, and supplied gradients $g_1=2$, $g_2=1$. Compute both updates. (b) For $f=\frac12\theta^2$ (so $g=\theta$) with $\theta_0=1$, $v_0=0$, $v_t=0.5v_{t-1}+g_t$, and $\theta_t=\theta_{t-1}-0.5v_t$, compute three steps. What does the sign of $\theta_3$ show?

**Check.** (a) $v_1=2$, $\theta_1=0.8$; $v_2=2$, $\theta_2=0.6$. (b) $\theta_1=0.5$, $\theta_2=0$, $\theta_3=-0.25$. The iterate passes through the minimiser and overshoots: momentum can oscillate.

**Keep:** Two momentum steps with parameter and velocity kept distinct, and the overshoot sequence.
<!-- plan:end -->

## Practice with solutions

Work each problem on paper before opening the solution.

**A1 (routine).** With $\beta=0.6$, $\eta=0.2$, $\theta_0=2$, $v_0=0$ and supplied gradients $g_1=3$, $g_2=1$, compute $v_1,\theta_1,v_2,\theta_2$ in a table.

<details markdown="1">
<summary>Solution</summary>

$v_1=0.6\cdot0+3=3$ and $\theta_1=2-0.2\cdot3=1.4$. Then $v_2=0.6\cdot3+1=2.8$ and $\theta_2=1.4-0.56=0.84$. Check by Proposition 11.12: $v_2=g_2+0.6\,g_1=1+1.8=2.8$.

</details>

**A2 (routine).** For $\beta=0.8$ and a steady gradient $g=1$, write $v_t$ for $t=1,\dots,4$, give the limit of $v_t$, and say how many times larger than the plain step the long-run step is.

<details markdown="1">
<summary>Solution</summary>

$v_1=1$, $v_2=1.8$, $v_3=2.44$, $v_4=2.952$. The limit is $\tfrac1{1-0.8}=5$, so the long-run step is $5$ times the plain step $\eta g$.

</details>

**B1 (standard).** One direction has $\lambda=2$, with $\beta=0.4$, $\eta=0.3$, $\theta_0=1$, $v_0=0$ and $g_t=2\theta_{t-1}$. Compute $\theta_1,\dots,\theta_4$ with the table rule, then confirm $\theta_2$ and $\theta_3$ from Proposition 11.13. Are the roots real or complex?

<details markdown="1">
<summary>Solution</summary>

Table: $v_1=2$, $\theta_1=1-0.6=0.4$; $v_2=0.8+0.8=1.6$, $\theta_2=0.4-0.48=-0.08$; $v_3=0.64-0.16=0.48$, $\theta_3=-0.08-0.144=-0.224$; $v_4=0.192-0.448=-0.256$, $\theta_4=-0.224+0.0768=-0.1472$. Recurrence: $a=1.4-0.6=0.8$, so $\theta_2=0.8(0.4)-0.4(1)=-0.08$ and $\theta_3=0.8(-0.08)-0.4(0.4)=-0.224$. The discriminant $0.64-1.6$ is negative, so the roots are complex, with modulus $\sqrt{0.4}\approx0.632$. The rotation is why $\theta$ crosses zero.

</details>

**C1 (stretch: tuning).** Curvatures lie in $[1,9]$. Find the tuned $\beta$ and $\eta$ from Theorem 11.15, find the roots at both ends, and compare the rate with plain descent at its best step.

<details markdown="1">
<summary>Solution</summary>

$\kappa=9$, $\sqrt\kappa=3$, $\sqrt\beta=\tfrac{3-1}{3+1}=\tfrac12$, so $\beta=\tfrac14$, and $\eta=\tfrac4{(3+1)^2}=\tfrac14$. At $\lambda=1$, $a=1+\tfrac14-\tfrac14=1$ and $r^2-r+\tfrac14$ has the repeated root $\tfrac12$. At $\lambda=9$, $a=\tfrac54-\tfrac94=-1$ and $r^2+r+\tfrac14$ has the repeated root $-\tfrac12$. The rate is $\tfrac12$, against $\tfrac{9-1}{9+1}=\tfrac45$ for plain descent.

</details>

**D1 (find the error).** A student has $\beta=0.6$, $\eta=0.2$, $\theta_0=2$, $g_1=3$, and writes: "$v_1=0.6\,\theta_0+g_1=4.2$, so $\theta_1=2-0.84=1.16$." Find the mistake and give the correct values.

<details markdown="1">
<summary>Solution</summary>

The factor $\beta$ multiplies the previous *velocity* $v_0$, not the parameter $\theta_0$. Since $v_0=0$, $v_1=0.6\cdot0+3=3$ and $\theta_1=2-0.6=1.4$. A quick check: at the first step the velocity must equal the gradient.

</details>

**E1 (transfer: what the memory does).** With $\beta=0.9$, compare the long-run velocity for a gradient that is constant, $g_s=1$, with one that alternates, $g_s=(-1)^{s+1}$. What does this say about a zigzag across a valley?

<details markdown="1">
<summary>Solution</summary>

Constant: $v_t\to\tfrac1{1-0.9}=10$. Alternating: the velocity settles into a cycle with value $c$ at odd steps and $d$ at even steps, where $c=0.9d+1$ and $d=0.9c-1$. These give $c=\tfrac{0.1}{0.19}\approx0.526$ and $d=-0.526$, so the size is $\tfrac1{1+0.9}$, as in Proposition 11.12. A consistent component is amplified tenfold while a component that flips sign at every step stays below $1$, so the zigzag across the valley is damped relative to the steady drift along it.

</details>

## Common mistakes

- **Mixing up the parameter and the velocity.** Multiplying $\beta$ by $\theta$ instead of by the previous $v$. You notice that the first velocity differs from the first gradient; it must equal it.
- **Updating in the wrong order.** Compute the new $v_t$ first, then $\theta_t$ with that new $v_t$. Using $v_{t-1}$ in the parameter update shifts every row.
- **Reading overshoot as failure.** A sign change is expected when the roots are complex. What matters is that the envelope $(\sqrt\beta)^t$ shrinks.
- **Assuming momentum is always faster.** In one direction with a well-chosen plain step, momentum can be slower (Worked example 2). The gain is for a wide range of curvatures.
- **Comparing forms without checking.** A source that puts $\eta$ inside the velocity, or uses $(1-\beta)g_t$, has different velocity values.

## Why it matters

Momentum is the standard first improvement to gradient descent in training: the velocity damps the zigzag across a ravine and speeds the drift along it (Train). The same kind of second-order difference equation describes a damped system sampled in time, which can overshoot and settle, such as a position controller (Ctrl, Rob). Day 3 adds noise to the gradient, and Adam combines an average of gradients with a separate scale for each parameter.

## Self-test

1. Write the two momentum equations and say which is computed first.
2. For $\beta=0.9$ and a steady gradient, how large is the long-run step compared with plain descent?
3. On a quadratic, what second-order recurrence does the error along an eigenvector satisfy?
4. For which values of $\eta\lambda$ do both roots have modulus $\sqrt\beta$?
5. If the error along an eigenvector changes sign again and again, what can you say about the roots?

<details markdown="1">
<summary>Answers</summary>

1. First $v_t=\beta v_{t-1}+g_t$, then $\theta_t=\theta_{t-1}-\eta v_t$.
2. Ten times as large, the factor $1/(1-\beta)$.
3. $c_t=(1+\beta-\eta\lambda)c_{t-1}-\beta c_{t-2}$.
4. For $(1-\sqrt\beta)^2\le\eta\lambda\le(1+\sqrt\beta)^2$.
5. At least one root is not a positive number: the roots are complex (inside the window) or negative (above it). Positive real roots cannot make the sign change more than once.

</details>

## Teacher's notes

<details markdown="1">
<summary>Teacher's notes</summary>

**Emphasise.** The table discipline: two columns, parameter and velocity, new velocity before new parameter. Then the one idea behind the theory: eliminating $v$ turns momentum into a Week 7 second-order difference equation, so stability and oscillation are the root analysis students already know.

**Board plan (about 25 minutes).** Do Worked example 1 as a table on the board, with the class calling out each entry. Unroll $v_3$ and check it against the table. Then derive the recurrence of Proposition 11.13 and draw the root-modulus picture of Figure 11.3: a V for $\beta=0$ and a flat floor for $\beta>0$.

**Ask.** After the table: "the gradient changed sign at $t=3$; why does $\theta$ still move the same way?" After the recurrence: "which roots give a sign change?" Ask students to predict, before computing, whether $\theta_3$ in the second part of the Task is positive or negative.

**Spot the misconception.** Walk the room during the table work. A first velocity that differs from the first gradient means that $\beta$ was applied to $\theta$. Students who say "overshoot means momentum is broken" need Worked example 2 and Figure 11.3.

**If time is short.** Do A1, B1 and D1. State Theorem 11.14 and prove only the window for complex roots, and leave C1 as homework.

</details>

## Go further

- Write one momentum step along an eigenvector as a $2\times2$ matrix acting on the pair (velocity, error), and check that its characteristic polynomial is $p(r)=r^2-ar+\beta$.
- Nesterov's variant evaluates the gradient at the look-ahead point $\theta_{t-1}-\eta\beta v_{t-1}$ instead of at $\theta_{t-1}$. Read about it in W11R5, take two steps with the numbers of Worked example 2, and compare.
- Show that if $v_0=0$ and $0<\eta\lambda<(1-\sqrt\beta)^2$, the error along the eigenvector never changes sign.
