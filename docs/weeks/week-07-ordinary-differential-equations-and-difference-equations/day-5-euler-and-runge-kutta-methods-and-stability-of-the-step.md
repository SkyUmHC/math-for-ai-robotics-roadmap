# Day 5: Euler and Runge-Kutta Methods, and Stability of the Step

**Today's question.** A computer follows $x'=f(x)$ in steps: how large is the error of a step, and when does the step size itself make a decaying solution grow?

**By the end of today you can:**

- take Euler and improved Euler (Heun) steps by hand and compare them with an exact solution;
- state the local and global error orders, and derive those of Euler from Taylor's theorem;
- find the multiplier of a method on $x'=\lambda x$ and the step sizes for which it is stable, also for complex $\lambda$;
- explain why forward Euler grows on a pure rotation.

**You need.** Taylor's theorem with the Lagrange remainder (Week 4, Day 3) and the left-rectangle, trapezoid and Simpson rules (Week 4, Day 4). The modulus of a complex number (Week 1, Day 5). Stability of a recurrence (Day 4).

## Study notes

### 1. Following the slope

To compute a solution of $x'=f(x)$, $x(0)=x_0$, choose a step $h>0$ and find values $x_n$ that approximate $x(t_n)$ at the times $t_n=nh$.

> **Definition 7.40 (Euler's method).** For $x'=f(x)$, with $x$ a number or a vector, *Euler's method* (forward Euler) with step $h$ is
>
> $$x_{n+1}=x_n+h\,f(x_n).$$

Each step follows the tangent line at the current point. Better methods look at the slope in more than one place.

> **Definition 7.41 (Improved Euler and classical Runge-Kutta).** *Improved Euler*, also called *Heun's method* and a Runge-Kutta method of second order (RK2), predicts with an Euler step, $\tilde x=x_n+hf(x_n)$, and then averages the two slopes:
>
> $$x_{n+1}=x_n+\frac h2\bigl(f(x_n)+f(\tilde x)\bigr).$$
>
> The *classical fourth-order Runge-Kutta method* (RK4) uses four slopes, $k_1=f(x_n)$, $k_2=f(x_n+\tfrac h2k_1)$, $k_3=f(x_n+\tfrac h2k_2)$ and $k_4=f(x_n+hk_3)$:
>
> $$x_{n+1}=x_n+\frac h6\,(k_1+2k_2+2k_3+k_4).$$

If the slope depends on $t$ only, $x'=g(t)$, these methods, with each slope taken at the matching time, are the left-rectangle, trapezoid and Simpson rules of Week 4.

**Worked example 1.** Take $x'=-4x$, $x(0)=3$, and go to $t=0.15$, where the exact value is $3e^{-0.6}\approx1.6464$.

- Euler, $h=0.15$: $x_1=3+0.15\cdot(-12)=1.2$, an error of $0.446$.
- Heun, $h=0.15$: $\tilde x=1.2$, the slopes are $-12$ and $-4.8$, their average is $-8.4$, and $x_1=3-0.15\cdot8.4=1.74$, an error of $0.094$.

Now take two steps of $h=0.075$. Euler multiplies by $0.7$ each time: $x_2=1.47$, an error of $0.176$. Heun multiplies by $0.745$: $x_2\approx1.6651$, an error of $0.0186$. Halving the step divided Euler's error by about $2.5$ and Heun's by about $5$. For smaller steps these ratios approach $2$ and $4$.

**Worked example 2 (equal work).** For $x'=-x^2$, $x(0)=4$, the exact solution is $4/(1+4t)$, so $x(\tfrac14)=2$. Each method may evaluate $f$ four times.

- Euler, four steps of $0.0625$: $4,\ 3,\ 2.4375,\ 2.0662,\ 1.7993$. Error $0.201$.
- Heun, two steps of $0.125$. First step: slopes $-16$ and $-4$, so $x_1=2.75$. Second step: $x_2\approx2.0738$. Error $0.074$.
- RK4, one step of $0.25$: $k_1=-16$, $k_2=-4$, $k_3=-12.25$, $k_4\approx-0.8789$, so $x_1\approx1.9425$. Error $0.057$.

### 2. How large is the error?

> **Definition 7.42 (Local error, global error, order).** Write $\Phi_h(y)$ for the result of one step of size $h$ from $y$. The *local error* at time $t$ is $x(t+h)-\Phi_h(x(t))$, the error of one step that starts on the exact solution. The *global error* after $n$ steps is $x(t_n)-x_n$. A method has *order* $p$ if, for smooth $f$, the global error at a fixed time is at most a constant times $h^p$ for all small $h$.

> **Proposition 7.43 (Local errors of Euler and Heun).** Let $x$ solve the scalar equation $x'=f(x)$ on an open interval containing $[0,T]$, with $f$ twice continuously differentiable and $t+h\le T$.
>
> (i) The local error of Euler is $\tfrac12h^2x''(c)$ for some $c$ between $t$ and $t+h$.
>
> (ii) If $f'$ and $f''$ are bounded, the local error of Heun is at most $Ch^3$, with $C$ independent of $t$ and $h$.

*Proof.* (i) $x''=f'(x)\,x'$ exists, so Taylor's theorem gives $x(t+h)=x(t)+h\,x'(t)+\tfrac12h^2x''(c)$. The first two terms are Euler's step. (ii) Differentiating once more, $x'''=f''(x)f^2+f'(x)^2f$ is continuous, hence bounded on $[0,T]$. With $f$, $f'$ evaluated at $x(t)$,
$$x(t+h)=x+hf+\tfrac12h^2f'f+\tfrac16h^3x'''(c).$$
Taylor's theorem for $f$ gives $f(x+hf)=f+hf'f+\tfrac12f''(d)\,h^2f^2$ for some $d$, so Heun's step is $\Phi_h(x)=x+hf+\tfrac12h^2f'f+\tfrac14h^3f''(d)f^2$. The difference is $h^3\bigl[\tfrac16x'''(c)-\tfrac14f''(d)f^2\bigr]$, and every quantity in the bracket is bounded on $[0,T]$. $\square$

Errors made early are carried forward by the later steps. The next theorem says how much.

> **Theorem 7.44 (From local error to global error).** Let a one-step method, a solution $x$ on $[0,T]$ and constants $K>0$, $C$, $p$ and $h_0$ satisfy, for all $0 < h\le h_0$: (a) $\lvert\Phi_h(y)-\Phi_h(z)\rvert\le(1+hK)\lvert y-z\rvert$ for all $y,z$; (b) the local error is at most $Ch^{p+1}$. If $x_0=x(0)$ and $t_n=nh\le T$, then
>
> $$\lvert x(t_n)-x_n\rvert\le\frac{Ch^p}{K}\bigl(e^{Kt_n}-1\bigr).$$

*Proof.* Put $e_n=x(t_n)-x_n$ and split
$$e_{n+1}=\bigl[x(t_n+h)-\Phi_h(x(t_n))\bigr]+\bigl[\Phi_h(x(t_n))-\Phi_h(x_n)\bigr].$$
The first bracket is a local error and the second is controlled by (a), so $\lvert e_{n+1}\rvert\le Ch^{p+1}+(1+hK)\lvert e_n\rvert$. Since $e_0=0$, induction gives the geometric sum
$$\lvert e_n\rvert\le Ch^{p+1}\sum_{j=0}^{n-1}(1+hK)^j=Ch^{p+1}\,\frac{(1+hK)^n-1}{hK}.$$
Finally $1+hK\le e^{hK}$, so $(1+hK)^n\le e^{Kt_n}$. $\square$

> **Corollary 7.45 (Orders of Euler, Heun and RK4).** (i) If $\lvert f'\rvert\le L$ with $L>0$ and $\lvert x''\rvert\le M$ on $[0,T]$, Euler's global error is at most $\dfrac{Mh}{2L}\bigl(e^{Lt_n}-1\bigr)$: order $1$.
>
> (ii) Under the hypotheses of Proposition 7.43(ii), Heun has order $2$.
>
> (iii) For smooth $f$, RK4 has local error of size $h^5$ and order $4$.

*Proof.* (i) By the mean value theorem, $\Phi_h(y)=y+hf(y)$ satisfies (a) with $K=L$, and Proposition 7.43(i) gives (b) with $C=M/2$ and $p=1$. (ii) With $\lvert f'\rvert\le L$ and $L>0$, Heun's slopes at $y$ and $z$ differ by at most $L\lvert y-z\rvert$ and $L(1+hL)\lvert y-z\rvert$. Hence $\lvert\Phi_h(y)-\Phi_h(z)\rvert\le\bigl(1+hL+\tfrac12h^2L^2\bigr)\lvert y-z\rvert$, so (a) holds for $h\le h_0$ with $K=L+\tfrac12h_0L^2$. Use $p=2$. $\square$

Part (iii) is stated without proof: it is a long Taylor computation. Resource W07R9 states the orders $1$, $2$ and $4$. You can see them in numbers, since halving $h$ should divide the error by about $2^p$ (Figure 7.8).

![The error at time one against the step size on logarithmic axes: three straight lines for Euler, Heun and RK4, falling with slopes one, two and four, with dotted reference lines](../../assets/figures/w07/d5-order.svg)

*Figure 7.8. Global error at $t=1$ for $x'=-x$, $x(0)=1$. On logarithmic axes a method of order $p$ gives a line of slope $p$.*

### 3. Stability of the step

An error bound that contains $e^{Kt}$ does not say whether the computed values decay. Test each method on $x'=\lambda x$, whose exact step multiplies by $e^{h\lambda}$.

> **Definition 7.46 (Amplification factor, stable step).** Applied to $x'=\lambda x$, a method of Definitions 7.40 and 7.41 reduces to $x_{n+1}=R(z)\,x_n$ with $z=h\lambda$. The number $R(z)$ is the *amplification factor* (multiplier). The step $h$ is *stable* for $\lambda$ if $x_n\to0$ for every $x_0$.

> **Proposition 7.47 (The three factors).** Euler: $R=1+z$. Heun: $R=1+z+\tfrac12z^2$. RK4: $R=1+z+\tfrac12z^2+\tfrac16z^3+\tfrac1{24}z^4$.

*Proof.* Euler: $x+h\lambda x=(1+z)x$. Heun: $\tilde x=(1+z)x$, so $x_{n+1}=x+\tfrac z2\bigl(x+(1+z)x\bigr)$. RK4: in turn $hk_1=zx$, $hk_2=(z+\tfrac12z^2)x$, $hk_3=(z+\tfrac12z^2+\tfrac14z^3)x$ and $hk_4=(z+z^2+\tfrac12z^3+\tfrac14z^4)x$; add with weights $1,2,2,1$ and divide by $6$. $\square$

These are the Taylor polynomials of $e^z$ of degrees $1$, $2$ and $4$, which matches the orders.

> **Theorem 7.48 (Stability of the step).** Let $\lambda$ be real or complex and $h>0$.
>
> (i) For a method with factor $R$, the step is stable exactly when $\lvert R(h\lambda)\rvert<1$.
>
> (ii) For Euler this is $\lvert1+h\lambda\rvert<1$: the point $h\lambda$ lies in the open disc of radius $1$ about $-1$.
>
> (iii) For $\lambda=\alpha+i\beta$, Euler is stable exactly when $\alpha<0$ and $h<\dfrac{-2\alpha}{\alpha^2+\beta^2}$. For real $\lambda<0$ this is $h<2/\lvert\lambda\rvert$.
>
> (iv) For $x'=Ax$ with $A$ real and diagonalisable (complex eigenvalues allowed), Euler's method is stable exactly when $\lvert1+h\lambda\rvert<1$ for every eigenvalue $\lambda$ of $A$.

*Proof.* (i) $\lvert x_n\rvert=\lvert R\rvert^n\lvert x_0\rvert$. (ii) is (i) for Euler. (iii) $\lvert1+h\lambda\rvert^2=1+2h\alpha+h^2(\alpha^2+\beta^2)$, which is below $1$ exactly when $h(\alpha^2+\beta^2)<-2\alpha$. (iv) Euler's step is $x_{n+1}=(I+hA)x_n$, and $I+hA$ has the eigenvectors of $A$ with eigenvalues $1+h\lambda$. Apply Theorem 7.34. $\square$

For real $\lambda<0$ the factor $1+h\lambda$ shows three kinds of behaviour. For $h<1/\lvert\lambda\rvert$ it is positive and the values decay smoothly. For $1/\lvert\lambda\rvert < h<2/\lvert\lambda\rvert$ it is negative: they alternate in sign while decaying. For $h>2/\lvert\lambda\rvert$ they alternate and grow.

**Worked example 3.** For $x'=-8x$ the factor is $1-8h$. The steps $h=0.075,\,0.1875,\,0.3125$ give $0.4$, $-0.5$ and $-1.5$, and the stable range is $0 < h<\tfrac14$ (Figure 7.9, left). The exact solution decays, whatever step you choose.

![Left: Euler approximations to a decaying exponential with three step sizes, one decaying smoothly, one oscillating while decaying and one oscillating with growing size. Right: in the plane, Euler points spiral outwards from the unit circle while the Runge-Kutta points stay on it](../../assets/figures/w07/d5-behaviour.svg)

*Figure 7.9. Left: Euler on $x'=-8x$. Right: a rotation at angular frequency $3$ with $h=0.05$ for two turns; Euler spirals out, and RK4 stays on the circle as far as the eye can tell.*

**Worked example 4 (complex rates).** Let $\lambda=-1+7i$. The exact solution decays like $e^{-t}$, but Euler needs $h<2/50=0.04$. With $h=0.05$, $\lvert0.95+0.35i\rvert=\sqrt{1.025}\approx1.012$ and the computed values grow. With $h=0.02$, $\lvert0.98+0.14i\rvert=\sqrt{0.98}\approx0.990$ and they decay.

In a system every eigenvalue must pass the test, so the fastest one sets the step. With eigenvalues $-1$ and $-50$ Euler needs $h<0.04$, even though the part belonging to $-50$ has all but vanished after a short time.

Heun and RK4 have larger regions, but still bounded ones (Figure 7.10). On the negative real axis Heun stops at $z=-2$, like Euler, and RK4 at about $-2.785$.

![Three nested regions in the complex plane of z equals h times lambda: a disc for Euler, a taller oval for Heun and a larger lobed region for RK4, all lying mostly left of the imaginary axis](../../assets/figures/w07/d5-regions.svg)

*Figure 7.10. The regions $\lvert R(z)\rvert<1$. A step is stable when $z=h\lambda$ lies inside the region of the method.*

### 4. A pure rotation

> **Proposition 7.49 (Euler on a rotation).** Let $\omega\neq0$ and $x'=\omega Jx$ with $J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$. The exact solutions keep $\lVert x(t)\rVert$ constant. Euler's method gives, for every $h>0$,
>
> $$\lVert x_{n+1}\rVert=\sqrt{1+h^2\omega^2}\;\lVert x_n\rVert.$$

*Proof.* $Jx=(-x_2,x_1)^\top$ is perpendicular to $x$ and has the same length. So $\dfrac d{dt}\lVert x\rVert^2=2\omega\,x\cdot Jx=0$. Euler's step $x_{n+1}=x_n+h\omega Jx_n$ adds two perpendicular vectors of lengths $\lVert x_n\rVert$ and $h\lvert\omega\rvert\lVert x_n\rVert$; apply Pythagoras. $\square$

The picture says why. Each step goes along the tangent to the circle, and the tangent leaves the circle outwards. In the language of Theorem 7.48, the eigenvalues $\pm i\omega$ have real part $0$, so no step is stable, and $\lvert1\pm ih\omega\rvert=\sqrt{1+h^2\omega^2}$. For $\omega=3$ and $h=0.05$ the growth is about $1.0112$ per step and about $2.55$ over the $84$ steps of two turns (Figure 7.9, right). A smaller $h$ reduces the growth over a turn but never removes it.

### 5. Check it by computer

```python
import numpy as np

def euler(f, x, h): return x + h * f(x)
def heun(f, x, h): return x + h / 2 * (f(x) + f(x + h * f(x)))

for method in (euler, heun):
    errors = []
    for n in (20, 40, 80):
        x = 1.0
        for _ in range(n):
            x = method(lambda u: -u**2, x, 1 / n)
        errors.append(abs(x - 0.5))
    print(np.array(errors[:-1]) / np.array(errors[1:]))    # near 2, then near 4
```

## Today's work

<!-- plan:start -->
**Watch:** W07V9 and the W07V11 segment. **Read:** W07R9. Practice: Practice Problems 3 (Euler) with solutions.

**Task.** (a) For $x'=-2x$, $x(0)=1$, take one Euler step of size $h=0.1$ and compare with the exact $e^{-0.2}$. (b) One step of the improved Euler (RK2, Heun) method with the same $h$: predict $\tilde x=0.8$, then average the slopes. Compare its error with Euler's. (c) For $x'=-5x$ find the Euler multiplier $1-5h$ for $h=0.2$, $0.3$, $0.5$. For which $h$ is the method stable? (d) For the rotation $x'=\begin{bmatrix}0&1\\-1&0\end{bmatrix}x$ the Euler multiplier has eigenvalues $1\pm ih$. Find the growth per step and the growth over about $63$ steps of size $0.1$ (one revolution).

**Check.** (a) Euler gives $0.8$; exact $0.8187$; error $0.0187$. (b) Heun gives $1+0.05(-2-1.6)=0.82$; error $0.0013$. (c) Multipliers $0$, $-0.5$, $-1.5$. Stable when $|1-5h|<1$, that is $0<h<0.4$. (d) Growth $\sqrt{1+h^2}=1.00499$ per step and about $1.37$ over $63$ steps: forward Euler spirals outward for every $h$, even though the true solution is a pure rotation.

**Keep:** The four results and the rule "a step size can be stable for one equation and unstable for another".
<!-- plan:end -->


## Practice with solutions

Work each problem on paper before opening the solution.

**A1 (routine).** For $x'=x^2$, $x(0)=1$, take one Euler step and one Heun step with $h=0.25$. The exact value is $x(0.25)=\tfrac43$.

<details markdown="1">

<summary>Solution</summary>

Euler: $x_1=1+0.25\cdot1=1.25$, error $0.083$. Heun: $\tilde x=1.25$, the slopes are $1$ and $1.5625$ with average $1.28125$, so $x_1=1+0.25\cdot1.28125\approx1.3203$, error $0.013$.

</details>

**A2 (routine).** For $x'=-12x$ give the Euler factor for $h=0.05$, $0.125$ and $0.25$, and the range of stable steps.

<details markdown="1">

<summary>Solution</summary>

$R=1-12h$ is $0.4$, $-0.5$ and $-2$. The first decays smoothly, the second decays with alternating sign, the third grows. Stable steps: $0 < h<\tfrac16$.

</details>

**B1 (standard).** Show that for real $z$ Heun is stable exactly when $-2 < z<0$. Then test $h=0.15$ and $h=0.25$ for $x'=-12x$.

<details markdown="1">

<summary>Solution</summary>

$R=1+z+\tfrac12z^2=\tfrac12\bigl((z+1)^2+1\bigr)>0$, so only $R<1$ matters: $z+\tfrac12z^2=\tfrac12z(z+2)<0$, that is $-2 < z<0$. For $h=0.15$, $z=-1.8$ and $R=0.82$: stable. For $h=0.25$, $z=-3$ and $R=2.5$: unstable.

</details>

**C1 (stretch).** Write $x''+2x'+25x=0$ as a system and find all steps for which Euler is stable.

<details markdown="1">

<summary>Solution</summary>

The matrix $\begin{pmatrix}0&1\\-25&-2\end{pmatrix}$ has $\lambda=-1\pm i\sqrt{24}$, with $\lvert\lambda\rvert^2=25$. By Theorem 7.48, $0 < h<\dfrac{2}{25}=0.08$. Check $h=0.05$: $\lvert1+h\lambda\rvert^2=1-0.1+0.0625=0.9625<1$.

</details>

**D1 (find the error).** A student says: "Euler blows up on $x'=5Jx$ with $h=0.5$, so I will use $h=0.001$, and then it is stable."

<details markdown="1">

<summary>Solution</summary>

By Proposition 7.49 the length is multiplied by $\sqrt{1+25h^2}>1$ at every step, for every $h>0$. With $h=0.001$ one turn takes about $1257$ steps and enlarges the circle by only about $1.016$, so a short run looks fine. Over $100$ turns the factor is about $4.8$.

</details>

**E1 (transfer: choosing a step from a bound).** For $x'=-x$, $x(0)=1$, how many Euler steps up to $t=1$ guarantee, by Corollary 7.45(i), an error of at most $0.001$? Compare with the actual error.

<details markdown="1">

<summary>Solution</summary>

Here $L=1$ and $M=1$, so the bound is $\tfrac h2(e-1)\le0.001$, giving $h\le0.001164$ and therefore $860$ steps. The actual error is $\lvert(1-\tfrac1{860})^{860}-e^{-1}\rvert\approx0.000214$. The bound is safe but more than four times too large.

</details>

## Common mistakes

- **Confusing accuracy with stability.** A step can be stable and inaccurate. Check both: is $\lvert R(h\lambda)\rvert<1$, and is the error small?
- **Using only the real part of a complex $\lambda$.** Compute the modulus $\lvert1+h\lambda\rvert$.
- **Writing the stable range as $h<1/\lvert\lambda\rvert$, or including the endpoint.** For real $\lambda<0$ it is $h<2/\lvert\lambda\rvert$; at the endpoint the values only alternate.
- **Using only the end slope in Heun.** $x_n+hf(\tilde x)$ is another method. On $x'=\lambda x$ its factor is $1+z+z^2$, which misses $\tfrac12z^2$.
- **Carrying a step size from one equation to another.** A step can be stable for one equation and unstable for the next.

## Why it matters

A simulator advances the motion of a robot in steps, and a step that is too long can make a damped joint appear to explode (Sim, Rob). A controller runs at a fixed period set by its hardware, which limits the fastest dynamics that a simple step rule can follow (Ctrl, HW). Gradient descent is Euler's method on the gradient flow, with the learning rate as step size, which Week 11 turns into a limit on the learning rate (Train). Sampling from a diffusion model can be done by integrating a differential equation in steps, and fewer steps mean more error (Inf).

## Self-test

1. By what does one Euler step multiply $x$ for $x'=\lambda x$?
2. What are the global orders of Euler, Heun and RK4, and what happens to Heun's error when $h$ is halved?
3. What is the largest $h$ below which Euler is stable for $x'=-100x$?
4. Is there an $h>0$ for which Euler is stable on $\lambda=3i$?
5. For $x'=g(t)$, which quadrature rule is Heun's method?

<details markdown="1">

<summary>Answers</summary>

1. $1+h\lambda$.
2. $1$, $2$ and $4$. Heun's error falls to about a quarter.
3. $0.02$.
4. No: $\lvert1+3ih\rvert=\sqrt{1+9h^2}>1$.
5. The trapezoid rule.

</details>

## Teacher's notes

<details markdown="1">

<summary>Teacher's notes</summary>

**Emphasise.** Two different questions: how close is a step (order), and do the errors die out (stability)? Say that the second is Day 4's test applied to the number $R(h\lambda)$.

**Board plan (about 30 minutes).** Draw a solution curve and one Euler tangent step, then Heun's two slopes on the same picture. Work Worked example 1 with a calculator. Then write $x_{n+1}=(1+h\lambda)x_n$ and draw the disc. Finish with the circle and its tangent for Proposition 7.49.

**Ask.** Why does halving $h$ not halve the error exactly? Which step is stable for $\lambda=-8$ and which of those gives a sensible picture? Why can a smaller step never cure the rotation?

**Spot the misconception.** Students who think a stable step is an accurate one, and students who test a complex rate with its real part only. Worked example 4 settles the second.

**If time is short.** State Proposition 7.43(i), Theorem 7.44 and Corollary 7.45, prove only the factor of Euler, and keep Theorem 7.48 and Proposition 7.49. RK4 can be a single slide; the Task does not use it.

</details>

## Go further

- Backward Euler is $x_{n+1}=x_n+hf(x_{n+1})$. Find its factor and its stability region, then watch the optional W07V12 for what it does to a rotation.
- For $z=iy$ show that Heun has $\lvert R\rvert^2=1+\tfrac14y^4$ and RK4 has $\lvert R\rvert^2=1-\tfrac1{72}y^6+\tfrac1{576}y^8$. What does each do to a rotation?
- The optional notes "Errors in Euler's Method", listed with W07R9, give a second look at the error of Euler's method.
