# Day 4: Numerical Integration

**Today's question.** When an integral has no formula, how do you compute it from function values, and how does the error shrink when you use more points?

**By the end of today you can:**

- apply the left-rectangle, midpoint, trapezoid and Simpson rules to an integral from a table of function values;
- derive the trapezoid error $-\dfrac{(b-a)h^2}{12}f''(c)$ for one panel by integration by parts, and explain where Simpson's weights $1,4,1$ come from;
- estimate the order $p$ in "error $\propto h^p$" from two runs with step $h$ and $h/2$;
- choose the number of panels for a required accuracy from the error bound;
- recognise the point where rounding, not the rule, limits the accuracy.

**You need.** The definite integral as an area, and $\int_a^b f=F(b)-F(a)$ from school calculus. Taylor polynomials, the Lagrange form of the remainder and the error bound (Days 2 and 3, Theorem 4.15 and Corollary 4.16). The idea that an error is proportional to a power of a small step (Week 4, Day 1).

## Study notes

### 1. Why compute an integral numerically

Many integrals have no antiderivative in closed form. The function $e^{-x^2}$ is the standard example: its integral over $[0,1]$ has no elementary formula, yet it is needed constantly (Day 2 computed it from a series). Even when a formula exists, the integrand is often known only at sample points. A **quadrature rule** replaces $\int_a^bf(x)\,dx$ by a weighted sum of values of $f$.

Divide $[a,b]$ into $n$ equal panels of width $h=(b-a)/n$, with nodes $x_i=a+ih$, and write $f_i=f(x_i)$.

### 2. The rules

Four rules are standard. Each replaces $f$ on a panel, or on a pair of panels, by something whose integral is easy.

> **Definition 4.21 (Four quadrature rules).** Let $f$ be defined on $[a,b]$, let $n\ge1$, $h=(b-a)/n$, $x_i=a+ih$ and $f_i=f(x_i)$. The composite rules with $n$ panels are the *left-rectangle rule* $L_n$, the *midpoint rule* $M_n$, the *trapezoid rule* $T_n$ and, for even $n$, *Simpson's rule* $S_n$:
>
> $$L_n=h\sum_{i=0}^{n-1}f_i,\qquad M_n=h\sum_{i=0}^{n-1}f\bigl(x_i+\tfrac h2\bigr),\qquad T_n=h\Bigl(\tfrac12f_0+f_1+\cdots+f_{n-1}+\tfrac12f_n\Bigr),$$
>
> $$S_n=\frac h3\bigl(f_0+4f_1+2f_2+4f_3+\cdots+2f_{n-2}+4f_{n-1}+f_n\bigr).$$

**Left rectangles** take the height of $f$ at the left end of each panel, and the **midpoint rule** the height at the middle.

**Trapezoid rule.** Replace $f$ on each panel by the straight line through its end points. The area of one trapezoid is $\tfrac h2(f_i+f_{i+1})$. In the sum, interior values are counted twice, once by each neighbouring panel, and the two ends once, which gives the weights $\tfrac12,1,\dots,1,\tfrac12$.

**Simpson's rule.** Replace $f$ on each *pair* of panels by the parabola through its three nodes.

> **Proposition 4.22 (Simpson's weights and exactness).** (i) Let $h>0$ and let $f_0,f_1,f_2$ be numbers. Exactly one polynomial $p$ of degree at most $2$ has $p(-h)=f_0$, $p(0)=f_1$ and $p(h)=f_2$, and
>
> $$\int_{-h}^{h}p(x)\,dx=\frac h3\,(f_0+4f_1+f_2).$$
>
> (ii) The midpoint and trapezoid rules give the exact integral of every polynomial of degree at most $1$, and Simpson's rule that of every polynomial of degree at most $3$.

*Proof.* (i) A polynomial of degree at most $2$ with $p(0)=f_1$ has the form $p(x)=f_1+\alpha x+\beta x^2$. The conditions at $\mp h$ read $f_1-\alpha h+\beta h^2=f_0$ and $f_1+\alpha h+\beta h^2=f_2$. Adding and subtracting them gives the unique solution $\beta=\dfrac{f_0-2f_1+f_2}{2h^2}$ and $\alpha=\dfrac{f_2-f_0}{2h}$. Since $\int_{-h}^{h}\alpha x\,dx=0$,
$$\int_{-h}^{h}p=2hf_1+\frac{2h^3}{3}\beta=2hf_1+\frac h3\,(f_0-2f_1+f_2)=\frac h3\,(f_0+4f_1+f_2).$$
(ii) Each rule is a sum over panels (pairs of panels for Simpson), and both the rule and the integral are linear in $f$, so it suffices to check one panel and one power at a time, after shifting the variable so that the panel is $[-\tfrac h2,\tfrac h2]$ (the pair is $[-h,h]$ for Simpson); shifting does not raise the degree. For $f=c+dx$ the chord is the line itself, so the trapezoid rule is exact, and the midpoint rule gives $h\,f(0)=hc=\int_{-h/2}^{h/2}(c+dx)\,dx$. For Simpson, a polynomial of degree at most $2$ is its own interpolating parabola, so (i) gives its exact integral, and for $x^3$ both $\int_{-h}^{h}x^3dx$ and $\tfrac h3\bigl((-h)^3+0+h^3\bigr)$ are $0$. $\square$

Adding the pairs of panels gives $S_n$. The weights alternate $4,2,4,2,\dots$ between the end weights $1$. Their sum is $3n$, so that $\tfrac h3\cdot3n=b-a$: the rule integrates the constant $1$ exactly, and that is a quick check on a hand calculation.

![Two panels showing the graph of sine on the interval from 0 to pi. On the left two straight-line segments through three points form a triangle that lies below the curve. On the right one parabola through the same three points follows the curve closely](../../assets/figures/w04/d4-rules.svg)

*Figure 4.6. The trapezoid rule and Simpson's rule with $n=2$ on $\sin x$ over $[0,\pi]$. The trapezoid rule fills straight tops, Simpson's rule one parabola.*

### 3. Where the errors come from

The proofs below use two facts about a function that is continuous on a closed interval, from school calculus and used without proof: it has a smallest value and a largest value there (the extreme value theorem), and it takes every value in between (the intermediate value theorem). Write $I=\int_a^bf$.

**Trapezoid, one panel.** Let $T=\tfrac h2(f(a)+f(b))$ with $h=b-a$. Put $g(x)=\tfrac12(x-a)(b-x)$. Then $g\ge0$ on $[a,b]$, $g(a)=g(b)=0$, $g''=-1$, and $g'(a)=\tfrac h2$, $g'(b)=-\tfrac h2$. Integrate $\int_a^b g\,f''$ by parts twice:
$$\int_a^bg\,f''=\bigl[g\,f'\bigr]_a^b-\int_a^bg'f'=-\bigl[g'f\bigr]_a^b+\int_a^bg''f=\tfrac h2\bigl(f(a)+f(b)\bigr)-\int_a^bf=T-I.$$
The first bracket vanishes because $g(a)=g(b)=0$. Hence $I-T=-\int_a^bg\,f''$, where $g\ge0$ and $\int_a^bg=\dfrac{h^3}{12}$.

> **Theorem 4.23 (Error of the trapezoid rule).** Let $f$ be twice differentiable on an open interval containing $[a,b]$, with $f''$ continuous, let $n\ge1$, $h=(b-a)/n$ and $I=\int_a^bf$. Then
>
> $$I-T_n=-\frac{(b-a)\,h^2}{12}\,f''(c)\quad\text{for some }c\in[a,b],\qquad\text{so}\qquad\lvert I-T_n\rvert\le\frac{(b-a)\,h^2}{12}\max_{[a,b]}\lvert f''\rvert.$$
>
> If $f''\ge0$ on $[a,b]$, then $T_n\ge I$.

*Proof.* On the panel $[x_i,x_{i+1}]$ put $g_i(x)=\tfrac12(x-x_i)(x_{i+1}-x)$. The one-panel computation gives $\int_{x_i}^{x_{i+1}}f-\tfrac h2(f_i+f_{i+1})=-\int_{x_i}^{x_{i+1}}g_if''$, and adding over the panels, $T_n-I=\sum_i\int_{x_i}^{x_{i+1}}g_i\,f''$. Let $m_2$ and $M_2$ be the smallest and largest values of $f''$ on $[a,b]$. Since $g_i\ge0$ and $\int g_i=\tfrac{h^3}{12}$, each integral lies between $m_2\tfrac{h^3}{12}$ and $M_2\tfrac{h^3}{12}$. So $T_n-I$ lies between $m_2\,n\tfrac{h^3}{12}$ and $M_2\,n\tfrac{h^3}{12}$, where $n\tfrac{h^3}{12}=\tfrac{(b-a)h^2}{12}$. By the intermediate value theorem, $(T_n-I)\big/\tfrac{(b-a)h^2}{12}=f''(c)$ for some $c\in[a,b]$. The bound follows, and if $f''\ge0$ every integral $\int g_if''$ is at least $0$. $\square$

Halving $h$ divides the error bound by $4$: the trapezoid error is $O(h^2)$. If $f''>0$ (convex $f$), the trapezoids overestimate: the chords lie above the graph.

> **Proposition 4.24 (Error of the midpoint and left-rectangle rules).** Let $f$ be as in Theorem 4.23. Then
>
> $$I-M_n=\frac{(b-a)\,h^2}{24}\,f''(c)\ \text{ for some }c\in[a,b],\qquad\lvert I-L_n\rvert\le\frac{(b-a)\,h}{2}\max_{[a,b]}\lvert f'\rvert.$$

*Proof.* Midpoint: on a panel with midpoint $\xi=x_i+\tfrac h2$, Theorem 4.15 with $n=1$ gives $f(x)=f(\xi)+f'(\xi)(x-\xi)+\tfrac12f''(c_x)(x-\xi)^2$ with $c_x$ in the panel. The middle term integrates to $0$ over the panel, so $\int_{x_i}^{x_{i+1}}f-hf(\xi)=\int_{x_i}^{x_{i+1}}\tfrac12f''(c_x)(x-\xi)^2dx$; the integrand equals $f(x)-f(\xi)-f'(\xi)(x-\xi)$, which is continuous. It lies between $\tfrac12m_2(x-\xi)^2$ and $\tfrac12M_2(x-\xi)^2$, and $\int_{x_i}^{x_{i+1}}\tfrac12(x-\xi)^2dx=\tfrac{h^3}{24}$. Add over the panels and finish as in Theorem 4.23. Left rectangles: by the mean value theorem (Theorem 4.15 with $n=0$), $\lvert f(x)-f_i\rvert\le M_1(x-x_i)$ on the panel, where $M_1=\max\lvert f'\rvert$. Integrating gives at most $M_1\tfrac{h^2}2$ per panel, and $n\tfrac{h^2}2=\tfrac{(b-a)h}2$. $\square$

So the midpoint error is about half the trapezoid error, with the opposite sign: for a convex $f$ the midpoint rule underestimates. The left-rectangle error is only first order. Each panel misses a thin triangle of area about $\tfrac12h\cdot hf'$, and the sum of $hf'$ over the panels is about $f(b)-f(a)$, so $I-L_n\approx\tfrac h2\bigl(f(b)-f(a)\bigr)$.

**Simpson.** By Proposition 4.22 the rule integrates every cubic exactly. For the first function it misses, $x^4$, the integral over $[-h,h]$ is $\dfrac{2h^5}{5}$ and the rule gives $\dfrac h3(h^4+0+h^4)=\dfrac{2h^5}{3}$, so $I-S=-\dfrac{4h^5}{15}=-\dfrac{h^5}{90}\cdot f^{(4)}$, because $f^{(4)}=24$ for $x^4$. For a general $f$, Taylor's theorem about the middle node splits $f$ into a cubic, which the rule integrates exactly, and a remainder, which sets the error.

> **Theorem 4.25 (Error of Simpson's rule).** Let $f$ be four times differentiable on an open interval containing $[a,b]$, with $f^{(4)}$ continuous, let $n$ be even, $h=(b-a)/n$ and $M_4=\max_{[a,b]}\lvert f^{(4)}\rvert$.
>
> (i) $\lvert I-S_n\rvert\le\dfrac{(b-a)\,h^4}{45}\,M_4$.
>
> (ii) More precisely, $I-S_n=-\dfrac{(b-a)\,h^4}{180}\,f^{(4)}(c)$ for some $c\in[a,b]$.

*Proof of (i).* Take one pair of panels with middle node $\xi$, and let $P$ be the Taylor polynomial of degree $3$ of $f$ about $\xi$. By Corollary 4.16, $f=P+R$ with $\lvert R(x)\rvert\le\tfrac{M_4}{24}(x-\xi)^4$, and $R(\xi)=0$. Simpson's rule is exact for the cubic $P$, so its error on the pair is the error for $R$, namely $\int_{\xi-h}^{\xi+h}R-\tfrac h3\bigl(R(\xi-h)+R(\xi+h)\bigr)$. Its size is at most
$$\frac{M_4}{24}\cdot\frac{2h^5}{5}+\frac h3\cdot2\cdot\frac{M_4h^4}{24}=\frac{M_4h^5}{60}+\frac{M_4h^5}{36}=\frac{2M_4h^5}{45}.$$
There are $\tfrac n2$ pairs, and $\tfrac n2\cdot\tfrac{2h^5}{45}=\tfrac{(b-a)h^4}{45}$. $\square$

Part (ii) is stated without proof here; its proof needs a sharper argument, outlined in Go further. The proven bound (i) has the same power $h^4$ and a constant four times larger, and the $x^4$ example shows that the constant $\tfrac1{180}$ in (ii) cannot be improved. Either way the error is $O(h^4)$: halving $h$ divides it by about $16$.

### 4. Reading the order from data

> **Proposition 4.26 (Reading the order from two runs).** Suppose the error $E(h)$ of a method with step $h$ satisfies $E(h)/h^p\to C$ as $h\to0$, for some $p>0$ and $C\neq0$. Then
>
> $$\frac{E(h)}{E(h/2)}\to2^p,\qquad\text{so}\qquad\log_2\frac{E(h)}{E(h/2)}\to p.$$

*Proof.* $\dfrac{E(h)}{E(h/2)}=\dfrac{E(h)/h^p}{E(h/2)/(h/2)^p}\cdot\dfrac{h^p}{(h/2)^p}$. The fraction tends to $C/C=1$, and the last factor is $2^p$. $\square$

The constant $C$ cancels, which is why this works without knowing the error formula; $p$ is called the *order* of the method. For the trapezoid rule, the proof of Theorem 4.23 applied panel by panel gives $E(h)/h^2\to-\tfrac1{12}\bigl(f'(b)-f'(a)\bigr)$ (a Riemann sum for $\int_a^bf''$; stated here), so $p=2$ whenever $f'(b)\neq f'(a)$. The table shows $\int_0^1e^x\,dx=e-1$ computed four ways; entries are absolute errors.

| panels | left | midpoint | trapezoid | Simpson |
|---|---|---|---|---|
| 2 | 3.94e-01 | 1.78e-02 | 3.56e-02 | 5.79e-04 |
| 4 | 2.06e-01 | 4.47e-03 | 8.94e-03 | 3.70e-05 |
| 8 | 1.05e-01 | 1.12e-03 | 2.24e-03 | 2.33e-06 |
| 16 | 5.31e-02 | 2.80e-04 | 5.59e-04 | 1.46e-07 |

Between $n=8$ and $n=16$ the ratios are $1.98$ for the left rule, $4.00$ for the midpoint and trapezoid rules, and $16.0$ for Simpson, so $p\approx1$, $2$, $2$ and $4$. The trapezoid error is twice the midpoint error, as Theorem 4.23 and Proposition 4.24 predict. Figure 4.7 shows the same data against $h$ on logarithmic axes.

![Absolute error of four quadrature rules for the integral of e to the x on the interval from 0 to 1, against the step h on logarithmic axes. Left rectangles follow slope 1, midpoint and trapezoid follow slope 2 with the midpoint below the trapezoid, and Simpson follows slope 4 until its error reaches the rounding floor of a few times 1e-16](../../assets/figures/w04/d4-convergence.svg)

*Figure 4.7. Error against step for $\int_0^1e^x\,dx$. The slopes are $1,2,2,4$. Simpson's line stops where it meets the rounding floor of a few times $10^{-16}$.*

### 5. Worked examples

**Worked example 1 ($\int_0^\pi\sin x\,dx=2$, four panels).** $h=\pi/4$ and the values are $0,\ \tfrac{\sqrt2}2,\ 1,\ \tfrac{\sqrt2}2,\ 0$.
Trapezoid: $T_4=\dfrac\pi4\bigl(0+0.7071+1+0.7071+0\bigr)=\dfrac\pi4(1+\sqrt2)=1.8961$. The error is $0.1039$.
Simpson: $S_4=\dfrac{\pi}{12}\bigl(0+4(0.7071)+2(1)+4(0.7071)+0\bigr)=2.0046$. The error is $-0.0046$ (Simpson is slightly high).
Check of the weights: $1+4+2+4+1=12=3n$. Check of the sign: $\sin$ is concave on $[0,\pi]$, so $f''<0$ and the trapezoid rule must underestimate, as it did.
Check of the bound: $\max\lvert f''\rvert=1$, so $\lvert I-T_4\rvert\le\pi\,(\pi/4)^2/12=0.1615$, and the error $0.1039$ is below it.

**Worked example 2 (how many panels).** For $\int_0^1e^x\,dx$ we want an error below $10^{-4}$. On $[0,1]$, $\max f''=\max f^{(4)}=e$. Trapezoid: $\dfrac{1\cdot h^2}{12}e\le10^{-4}$ gives $h\le0.021$, so $n\ge47.6$ and the bound asks for $n=48$. Simpson, with Theorem 4.25(ii): $\dfrac{h^4}{180}e\le10^{-4}$ gives $h\le0.285$, so $n\ge3.5$, and since $n$ must be even, $n=4$. The proven constant of Theorem 4.25(i) asks for $\dfrac{h^4}{45}e\le10^{-4}$, so $n\ge4.96$ and $n=6$: a safe answer for a little more work. The actual errors are $6.2\times10^{-5}$ for $T_{48}$ and $3.7\times10^{-5}$ for $S_4$. For the same accuracy the trapezoid rule needs $49$ function values and Simpson's rule only $5$.

**Worked example 3 (exactness).** Simpson with $n=2$ on $\int_0^2x^3dx=4$: $h=1$, $S_2=\tfrac13(0+4\cdot1+8)=4$. Exact, as Proposition 4.22 predicts. The trapezoid rule with $n=2$ gives $1\cdot(0+1+4)=5$, with error $-1$; the bound is $2\cdot1\cdot12/12=2$.

**A link between the rules.** Halving the step gives $T_{2n}=\tfrac12(T_n+M_n)$, because the nodes of $T_{2n}$ are those of $T_n$ together with the midpoints. Also $S_{2n}=\tfrac13(T_n+2M_n)$ (C1 proves this for one pair of panels), and together $S_{2n}=\dfrac{4T_{2n}-T_n}{3}$. For the sine example, $\dfrac{4(1.8961)-1.5708}{3}=2.0046=S_4$, where $T_2=\tfrac\pi2$. Simpson's rule is a weighted combination of two trapezoid results that cancels the $h^2$ term of the error.

### 6. The floor

In Figure 4.7 the Simpson error reaches $6.7\times10^{-16}$ at $h\approx5\times10^{-4}$ and the line stops. For smaller $h$ the computed sum is correct to within rounding, and the error is either a few times $10^{-16}$ or exactly zero, which a logarithmic axis cannot show. The rule is no longer the limit; the arithmetic is. Day 5 explains the size of that floor. The error formulas also assume a smooth integrand: for $\int_0^1\sqrt x\,dx$, where $f''$ is unbounded at $0$, the trapezoid error falls more slowly than $h^2$.

### 7. Check it by computer

```python
import numpy as np

def trap(f, a, b, n):
    x = np.linspace(a, b, n + 1); y = f(x); h = (b - a) / n
    return h * (y.sum() - (y[0] + y[-1]) / 2)

def simpson(f, a, b, n):
    x = np.linspace(a, b, n + 1); y = f(x); h = (b - a) / n
    return h / 3 * (y[0] + y[-1] + 4 * y[1:-1:2].sum() + 2 * y[2:-1:2].sum())

ex = np.e - 1
for n in (4, 8, 16):
    print(n, abs(trap(np.exp, 0, 1, n) - ex), abs(simpson(np.exp, 0, 1, n) - ex))
```

Each time $n$ doubles, the first error column falls by a factor of about $4$ and the second by about $16$.

### 8. Example: a PID controller

A controller watches an error $e(t)$, the difference between where a robot joint should be and where it is (Ctrl). A PID controller builds its command $u$ from three terms: one proportional to the error, one to its integral and one to its derivative.

$$u(t)=K_p\,e(t)+K_i\int_0^te(s)\,ds+K_d\,e'(t).$$

The constants $K_p$, $K_i$ and $K_d$ are called the gains. A computer has only samples of $e$, so it uses the trapezoid rule for the integral and a difference quotient for the derivative.

**Worked example 4 (one PID step).** Take $K_p=2$, $K_i=1$, $K_d=0.5$, a step $h=0.1$ and the errors $e_0=1.0$, $e_1=0.8$, $e_2=0.5$ at the times $0$, $0.1$ and $0.2$.
Proportional term: $K_pe_2=1.0$.
Integral term: $T_2=\tfrac h2(e_0+2e_1+e_2)=0.155$, so the term is $K_iT_2=0.155$.
Derivative term: $(e_2-e_1)/h=-3$, so the term is $K_d(-3)=-1.5$.
Command: $u=1.0+0.155-1.5=-0.345$.

The error is still positive, yet the command is negative. The error is falling fast, so the derivative term brakes before the target is reached. Whether the controlled system settles is a question about differential equations, which Week 7 takes up.

## Today's work

<!-- plan:start -->
**Watch:** W04V6 (clips 2-4) and W04V7 (clips 1-2). **Read:** W04R4 (section 6.2). Practice: the worked examples attached to sessions 63 and 64.

**Task.** (a) Estimate $\int_0^1x^2\,dx=\tfrac13$ by the trapezoid rule with $n=2$ and $n=4$ and find the errors. (b) What does the error ratio tell you about how the error depends on the step $h$? (c) Apply Simpson's rule with $n=2$ to the same integral. (d) Estimate $\ln2=\int_1^2\frac{dx}x$ by the trapezoid and Simpson rules with $n=2$ and give the errors.

**Check.** (a) $T_2=0.375$ (error $0.0417=\tfrac1{24}$) and $T_4=0.34375$ (error $0.0104=\tfrac1{96}$). (b) Halving $h$ divides the error by $4$, so the trapezoid error behaves like $h^2$. (c) $\tfrac{0.5}{3}(0+4\cdot0.25+1)=\tfrac13$, exact for a quadratic. (d) Trapezoid $0.7083$ (error $0.0152$); Simpson $0.6944$ (error $0.0013$); $\ln2=0.6931$.

**Keep:** The error-ratio argument "error $\propto h^p$" and which rule has $p=2$ and which $p=4$.
<!-- plan:end -->

## Practice with solutions

Work each problem on paper before opening the solution.

**A1 (routine).** Estimate $\int_1^3x^2\,dx$ by the trapezoid rule with $n=4$. Compare with the exact value $\tfrac{26}3$ and with the error formula.

<details markdown="1">

<summary>Solution</summary>

$h=0.5$, nodes $1,1.5,2,2.5,3$ with values $1,2.25,4,6.25,9$. $T_4=0.5\,(0.5+2.25+4+6.25+4.5)=0.5\times17.5=8.75$. The exact value is $8.6667$, so $T_4$ is too large by $\tfrac1{12}=0.0833$. The formula gives $\dfrac{(b-a)h^2}{12}f''=\dfrac{2\cdot0.25\cdot2}{12}=\tfrac1{12}$, exact because $f''=2$ is constant.

</details>

**A2 (routine).** Estimate $\pi=\int_0^1\dfrac{4}{1+x^2}dx$ by Simpson's rule with $n=4$ and give the error.

<details markdown="1">

<summary>Solution</summary>

$h=0.25$ and the values at $0,0.25,0.5,0.75,1$ are $4,\ 3.764706,\ 3.2,\ 2.56,\ 2$. Then $S_4=\dfrac{0.25}{3}\bigl(4+4(3.764706)+2(3.2)+4(2.56)+2\bigr)=\dfrac{37.698824}{12}=3.141569$. The error is $\pi-S_4=2.4\times10^{-5}$.

</details>

**B1 (standard).** Using the error bounds, find the number of panels needed so that the trapezoid rule and Simpson's rule each give $\int_0^1e^x\,dx$ with error below $10^{-4}$.

<details markdown="1">

<summary>Solution</summary>

Trapezoid: $\dfrac{e\,h^2}{12}\le10^{-4}$ gives $h^2\le4.41\times10^{-4}$, $h\le0.0210$, so $n\ge47.6$, so $n=48$. Simpson: $\dfrac{e\,h^4}{180}\le10^{-4}$ gives $h^4\le6.62\times10^{-3}$, $h\le0.285$, so $n\ge3.5$; $n$ must be even, so $n=4$. Check against the table of Section 4: $S_4$ has error $3.7\times10^{-5}$, below the target.

</details>

**C1 (stretch: Simpson from two simpler rules).** On one pair of panels, with $M$ the midpoint estimate and $T$ the trapezoid estimate for the whole interval of width $b-a$, show $S=\tfrac13(T+2M)$. Check with $f=e^x$ on $[0,1]$.

<details markdown="1">

<summary>Solution</summary>

With $m=\tfrac{a+b}2$: $T=\tfrac{b-a}2(f(a)+f(b))$ and $M=(b-a)f(m)$. Then $\tfrac13(T+2M)=\tfrac{b-a}{3}\bigl[\tfrac12(f(a)+f(b))+2f(m)\bigr]=\tfrac{b-a}{6}\bigl[f(a)+4f(m)+f(b)\bigr]$, which is Simpson's rule on $[a,b]$ (here $h=\tfrac{b-a}2$, so $\tfrac h3=\tfrac{b-a}6$). For $e^x$: $T=\tfrac12(1+e)=1.859141$, $M=e^{1/2}=1.648721$, so $S=\tfrac13(1.859141+3.297443)=1.718861$. The true value is $1.718282$, an error of $-5.8\times10^{-4}$, the entry in the table for $n=2$.

</details>

**D1 (find the error).** A student applies Simpson's rule with $n=4$ to $\int_0^1g$ and uses the weights $1,2,4,2,1$ (times $h/3$). Find the error without knowing $g$.

<details markdown="1">

<summary>Solution</summary>

Apply the rule to $g=1$, whose integral is $1$. The weights sum to $10$, so the rule gives $\tfrac{h}{3}\cdot10=\tfrac{0.25}{3}\cdot10=0.833$, not $1$. A correct rule must reproduce a constant, which needs the weights to sum to $3n=12$. The correct weights are $1,4,2,4,1$ (sum $12$): the odd-numbered nodes get $4$ and the interior even-numbered node gets $2$.

</details>

**E1 (transfer: check Day 2).** Estimate $\int_0^1e^{-x^2}dx$ by Simpson's rule with $n=4$ and compare with the series value $0.746824$ from Day 2.

<details markdown="1">

<summary>Solution</summary>

$h=0.25$; $f=e^{-x^2}$ takes the values $1,\ 0.939413,\ 0.778801,\ 0.569783,\ 0.367879$. Then $S_4=\dfrac{0.25}3\bigl(1+4(0.939413)+2(0.778801)+4(0.569783)+0.367879\bigr)=0.746855$. This differs from the series value $0.746824$ by $3.1\times10^{-5}$, of the size expected from Simpson with four panels. Two independent methods agree, which is a good check on both.

</details>

## Common mistakes

- **Odd $n$ in Simpson's rule.** The rule works on pairs of panels, so $n$ must be even. A sign of the slip: the weights cannot alternate $4,2,\dots,4$.
- **Wrong end weights in the trapezoid rule.** The end values have weight $\tfrac12$ (times $h$), the interior values weight $1$. Check with $f=1$: the result must be $b-a$.
- **Using $h$ where the number of panels is meant.** $h=(b-a)/n$. An error of this kind gives results off by a large factor; compare the answer with a rough area.
- **Believing the error bound is the error.** The bound uses $\max\lvert f''\rvert$ or $\max\lvert f^{(4)}\rvert$, so it can be cautious. Use the ratio method to see the actual behaviour.
- **Expecting the error to keep falling forever.** Near $10^{-15}$ in double precision, rounding sets the limit (Day 5).

## Why it matters

Integrals appear wherever a continuous quantity is accumulated: expected values and normalising constants in probability (Train, Inf), distance travelled from a recorded speed (Rob), and the update of a state over a time step in a simulator, where the step size controls an error that falls like a power of $h$ (Sim, Ctrl). The ratio method on Day 4 is also how one checks that a numerical code is implemented correctly: if halving $h$ does not divide the error by $2^p$, the code or the smoothness assumption is wrong.

## Self-test

1. For $n$ panels on $[a,b]$, what is $h$, and what weights does the trapezoid rule give to $f_0$ and $f_1$?
2. If halving $h$ changes an error from $3.2\times10^{-3}$ to $2.0\times10^{-4}$, what is $p$?
3. Which rule is exact for every cubic?
4. For a convex function, does the trapezoid rule overestimate or underestimate the integral?
5. For Simpson's rule, why must $n$ be even?

<details markdown="1">

<summary>Answers</summary>

1. $h=(b-a)/n$; weight $\tfrac h2$ for $f_0$ and $h$ for $f_1$.
2. The ratio is $16$, so $p=4$.
3. Simpson's rule.
4. Overestimate: the chords lie above the graph.
5. It fits a parabola to each pair of panels, so the panels must come in pairs.

</details>

## Teacher's notes

<details markdown="1">

<summary>Teacher's notes</summary>

**Emphasise.** The error ratio. Students can do the quadrature by hand but forget the reason for the exercise, which is how the error depends on $h$. After every computation ask for the ratio of two errors and then for $p$. The same technique reappears on Day 5 and in Week 7.

**Board plan (about 30 minutes).** Draw Figure 4.6 on the board: straight tops against a parabola. Derive the trapezoid weights from the picture. Then show the one-panel error: $g(x)=\tfrac12(x-a)(b-x)$ and two integrations by parts. Students rarely see this and it makes the $h^3/12$ concrete. State the Simpson weights and verify with $f=1$.

**Ask.** Why is the trapezoid rule exact for a straight line? Which rule would you use for $\int_0^1\sqrt x\,dx$, and what do you expect from the ratio?

**Spot the misconception.** Students who write end weights $1$ in the trapezoid rule get an answer that is too large by $\tfrac h2(f_0+f_n)$. The $f=1$ check catches it. Students who think more points always mean a smaller error should look at the smallest steps in Figure 4.7.

**If time is short.** Do A1, B1 and D1. Present the error derivation as a demonstration and leave C1 and E1 for later.

</details>

## Go further

- Prove Theorem 4.25(ii) on one pair of panels $[-h,h]$. Let $p$ be the cubic with $p(\pm h)=f(\pm h)$, $p(0)=f(0)$ and $p'(0)=f'(0)$. Using Rolle's theorem repeatedly, as in the proof of Theorem 4.15, show that $f(x)-p(x)=\tfrac1{24}f^{(4)}(\xi)\,x^2(x^2-h^2)$ for some $\xi$ in $(-h,h)$. Simpson's rule is exact for $p$ and agrees with $f$ at the nodes, so its error is $\int_{-h}^{h}(f-p)$. Since $x^2(x^2-h^2)\le0$ there, finish as in the proof of Theorem 4.23 to get $-\tfrac{h^5}{90}f^{(4)}(c)$.
- Explain why the right-rectangle estimate of $\int_0^1e^x\,dx$ has the same absolute error pattern as the left rule but the opposite sign.
- Resource W04R4 treats the same rules on $\int x^2$; compare its error constants with the ones derived here.
