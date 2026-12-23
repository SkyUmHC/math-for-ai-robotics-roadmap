# Day 3: Taylor Remainder and Error Bounds

**Today's question.** A Taylor polynomial stops after $n$ terms. How far can the polynomial be from the function, and how many terms do you need for a required accuracy?

**By the end of today you can:**

- state the Taylor remainder $R_n(x)=f(x)-T_n(x)$ in integral form and in Lagrange form, and the bound $\lvert R_n(x)\rvert\le\dfrac{M\lvert x-a\rvert^{n+1}}{(n+1)!}$;
- follow the two proofs of Taylor's theorem, by repeated integration by parts and by Rolle's theorem;
- choose the constant $M$ correctly, as a bound for $\lvert f^{(n+1)}\rvert$ on the whole interval between $a$ and $x$;
- find the degree needed for a given accuracy, and compare the guaranteed bound with the actual error;
- use the bound to show that the Taylor series of $e^x$, $\sin x$ and $\cos x$ equal the functions for every $x$.

**You need.** Taylor polynomials, the three series and Lemma 4.11 (Day 2). Linear and quadratic approximation and the idea that an error has a size and a power of $h$ (Day 1). The fundamental theorem of calculus, integration by parts and Rolle's theorem from school calculus, stated below as they are used. Complex numbers and Euler's formula (Week 1, Day 5: Complex Numbers).

## Study notes

### 1. What is being asked

Write $T_n$ for the degree-$n$ Taylor polynomial of $f$ about $a$ (Definition 4.7).

> **Definition 4.13 (Taylor remainder).** Let $f$ be $n$ times differentiable at $a$, with Taylor polynomial $T_n$ about $a$. The *remainder* of order $n$ is
>
> $$R_n(x)=f(x)-T_n(x),$$
>
> the error made when $f(x)$ is replaced by $T_n(x)$.

On Days 1 and 2 you saw errors that looked like "the next term". Today that observation becomes a theorem with a guarantee: a number that the error cannot exceed, computed without knowing the error itself.

The proofs use three tools from school calculus, used here without proof. The fundamental theorem of calculus: $f(x)-f(a)=\int_a^xf'(t)\,dt$ when $f'$ is continuous. Integration by parts: $\int_a^xu\,v'\,dt=\bigl[uv\bigr]_a^x-\int_a^xu'v\,dt$. Rolle's theorem: if $g$ is continuous on $[p,q]$, differentiable on $(p,q)$ and $g(p)=g(q)$, then $g'(c)=0$ for some $c$ in $(p,q)$; a smooth curve that starts and ends at the same height has a horizontal tangent somewhere in between.

### 2. The remainder as an integral

> **Theorem 4.14 (Taylor's theorem with integral remainder).** Let $n\ge0$ and let $f$ be $n+1$ times differentiable on an open interval $I$ containing $a$, with $f^{(n+1)}$ continuous on $I$. Then for every $x\in I$,
>
> $$R_n(x)=\int_a^x\frac{f^{(n+1)}(t)}{n!}\,(x-t)^n\,dt.$$

*Proof.* Induction on $n$. For $n=0$, $R_0(x)=f(x)-f(a)=\int_a^xf'(t)\,dt$ by the fundamental theorem. Now let $n\ge1$ and suppose the formula holds for $n-1$ (its hypotheses hold, since $f^{(n)}$ is differentiable and so continuous):
$$R_{n-1}(x)=\int_a^x\frac{f^{(n)}(t)}{(n-1)!}(x-t)^{n-1}dt.$$
Integrate by parts with $u=f^{(n)}(t)$ and $v=-\dfrac{(x-t)^n}{n!}$, so that $v'=\dfrac{(x-t)^{n-1}}{(n-1)!}$:
$$R_{n-1}(x)=\Bigl[-f^{(n)}(t)\frac{(x-t)^n}{n!}\Bigr]_a^x+\int_a^x\frac{f^{(n+1)}(t)}{n!}(x-t)^ndt=\frac{f^{(n)}(a)}{n!}(x-a)^n+\int_a^x\frac{f^{(n+1)}(t)}{n!}(x-t)^ndt.$$
The boundary term is zero at $t=x$ and equals $+f^{(n)}(a)(x-a)^n/n!$ at $t=a$, which is exactly the Taylor term of degree $n$. Since $R_{n-1}=f-T_{n-1}$ and $T_n=T_{n-1}+\frac{f^{(n)}(a)}{n!}(x-a)^n$, moving that term to the left gives $R_n(x)=\int_a^x\frac{f^{(n+1)}(t)}{n!}(x-t)^n\,dt$. $\square$

This repeated integration by parts is the argument of resource W04V5.

### 3. The Lagrange form and the bound

> **Theorem 4.15 (Taylor's theorem with Lagrange remainder).** Let $n\ge0$ and let $f$ be $n+1$ times differentiable on an open interval $I$ containing $a$ and $x$, with $x\neq a$. Then there is a number $c$ strictly between $a$ and $x$ with
>
> $$R_n(x)=\frac{f^{(n+1)}(c)}{(n+1)!}\,(x-a)^{n+1}.$$

*Proof.* Let $K$ be the number with $R_n(x)=K\dfrac{(x-a)^{n+1}}{(n+1)!}$ (it exists because $x\neq a$), and for $t\in I$ put
$$\varphi(t)=f(x)-\sum_{k=0}^{n}\frac{f^{(k)}(t)}{k!}(x-t)^k-K\frac{(x-t)^{n+1}}{(n+1)!}.$$
Then $\varphi(a)=R_n(x)-R_n(x)=0$ and $\varphi(x)=f(x)-f(x)=0$, and $\varphi$ is differentiable on $I$ because $f,f',\dots,f^{(n)}$ are. By the product rule, the $k$-th term of the sum has derivative $\frac{f^{(k+1)}(t)}{k!}(x-t)^k-\frac{f^{(k)}(t)}{(k-1)!}(x-t)^{k-1}$ (only the first part when $k=0$). Added over $k=0,\dots,n$, these telescope to $\frac{f^{(n+1)}(t)}{n!}(x-t)^n$, so
$$\varphi'(t)=\bigl(K-f^{(n+1)}(t)\bigr)\frac{(x-t)^n}{n!}.$$
Rolle's theorem gives a $c$ strictly between $a$ and $x$ with $\varphi'(c)=0$. Since $c\neq x$, $(x-c)^n\neq0$, so $K=f^{(n+1)}(c)$. $\square$

The Lagrange form looks like the next Taylor term, with the derivative evaluated at an unknown point $c$ instead of $a$. For $n=0$ it is the mean value theorem, $f(x)-f(a)=f'(c)(x-a)$: somewhere between $a$ and $x$ the slope equals the average slope. Because $c$ is unknown, we bound the derivative.

> **Corollary 4.16 (Lagrange error bound).** Let $f$ be $n+1$ times differentiable on an open interval containing $a$ and $x$, and let $M$ be a number with $\lvert f^{(n+1)}(t)\rvert\le M$ for every $t$ between $a$ and $x$. Then
>
> $$\lvert R_n(x)\rvert\le\frac{M\,\lvert x-a\rvert^{n+1}}{(n+1)!}.$$

*Proof.* For $x=a$ both sides are $0$. Otherwise take $c$ from Theorem 4.15. It lies between $a$ and $x$, so $\lvert f^{(n+1)}(c)\rvert\le M$. $\square$

When $f^{(n+1)}$ is continuous, the integral form gives the same bound without Rolle's theorem. For $x>a$,
$$\lvert R_n(x)\rvert\le M\int_a^x\frac{(x-t)^n}{n!}dt=M\,\frac{(x-a)^{n+1}}{(n+1)!},$$
and for $x<a$ reverse the limits. This shows where the $(n+1)!$ comes from: it is the integral of $(x-t)^n/n!$.

### 4. How to choose $M$

$M$ is not "the derivative at $a$". It must bound $\lvert f^{(n+1)}(t)\rvert$ for **every $t$ between $a$ and $x$**, because $c$ could be anywhere there. For $f=e^x$ on $[0,2]$, $f^{(n+1)}(t)=e^t$ and the largest value is $e^2$, so $M=e^2$. For $\sin$ and $\cos$, every derivative is $\pm\sin$ or $\pm\cos$, so $M=1$ always. For $e^x$ on $[-1,0]$ the largest value of $e^t$ is $e^0=1$, so $M=1$ works. The smaller the valid $M$ you can justify, the sharper the bound.

A second trick: the Taylor polynomials of $\sin x$ and $\cos x$ at $0$ have *zero* coefficients on alternate powers, so $T_n=T_{n+1}$ for half the values of $n$. For such an $n$ the remainders $R_n$ and $R_{n+1}$ are the same function, so you may use the bound for $n+1$, which is smaller.

### 5. Worked examples

**Worked example 1 (cosine, and the free extra degree).** Estimate $\cos0.8$ with $T_4(x)=1-\tfrac{x^2}2+\tfrac{x^4}{24}$, and bound the error.
$T_4(0.8)=1-0.32+0.0170667=0.697067$. The true value is $0.696707$, so the actual error is $-3.60\times10^{-4}$.
With $n=4$ and $M=1$ the bound is $0.8^5/5!=2.73\times10^{-3}$, which is a factor $7.6$ too generous. But $T_4=T_5$ for cosine (the $x^5$ coefficient is zero), so use $n=5$: $0.8^6/6!=3.64\times10^{-4}$. This is within $1.2\%$ of the actual error. The guarantee can be nearly sharp.

**Worked example 2 (how many terms).** For which degree $n$ is the polynomial of $e^x$ within $10^{-5}$ of $e^x$ for *all* $x$ in $[0,2]$? Here $M=e^2=7.389$ and $\lvert x-a\rvert\le2$, so we need $e^2\,\dfrac{2^{n+1}}{(n+1)!}\le10^{-5}$:

| degree $n$ | 10 | 11 | 12 | 13 |
|---|---|---|---|---|
| bound | 3.8e-04 | 6.3e-05 | 9.7e-06 | 1.4e-06 |

The first $n$ that passes is $12$. The actual error at $x=2$ for $n=12$ is $1.5\times10^{-6}$, about $6$ times smaller than the guarantee: this time the bound is cautious, because $M=e^2$ is the worst case over the interval and the real $c$ is smaller.

### 6. How the error behaves with the step

> **Corollary 4.17 (The remainder is of order $h^{n+1}$).** Let $f$ be $n+1$ times differentiable on an open interval $I$ containing $a$, with $f^{(n+1)}$ continuous at $a$. Then
>
> $$\frac{R_n(a+h)}{h^{n+1}}\longrightarrow\frac{f^{(n+1)}(a)}{(n+1)!}\qquad\text{as }h\to0.$$

*Proof.* For small $h\neq0$, Theorem 4.15 with $x=a+h$ gives $R_n(a+h)/h^{n+1}=f^{(n+1)}(c_h)/(n+1)!$ for some $c_h$ between $a$ and $a+h$. As $h\to0$, $c_h\to a$, and by continuity $f^{(n+1)}(c_h)\to f^{(n+1)}(a)$. $\square$

So $R_n(a+h)\approx\dfrac{f^{(n+1)}(a)}{(n+1)!}\,h^{n+1}$ for small $h$. This is the power law seen on Day 1, and with $n=1$ and $n=2$ it proves Proposition 4.5: the degree-$n$ error is proportional to $h^{n+1}$, which plots as a straight line of slope $n+1$ on logarithmic axes. Figure 4.5 (left) shows it for $e^h$ and $n=1,\dots,4$. The right panel shows Example 2 as a picture: bound and actual error against the degree $n$ at $x=2$, with the target $10^{-5}$.

![Left: remainders of the Taylor polynomials of e to the h for degrees 1 to 4 on logarithmic axes, four straight lines of increasing steepness. Right: for e to the x at x equals 2, a dashed bound and a solid actual error against the degree, both falling steeply and crossing the level 10 to the minus 5 near degree 12](../../assets/figures/w04/d3-error-laws.svg)

*Figure 4.5. Left: the remainder of the degree-$n$ polynomial of $e^h$ against $h$; the slopes are $n+1$. Right: bound and actual error of the polynomial of $e^x$ at $x=2$ against the degree.*

### 7. The three series equal their functions

> **Theorem 4.18 (The series of $e^x$, $\sin x$ and $\cos x$ converge everywhere).** For every real $x$,
>
> $$e^x=\sum_{k=0}^{\infty}\frac{x^k}{k!},\qquad\sin x=\sum_{k=0}^{\infty}\frac{(-1)^kx^{2k+1}}{(2k+1)!},\qquad\cos x=\sum_{k=0}^{\infty}\frac{(-1)^kx^{2k}}{(2k)!};$$
>
> that is, the Taylor polynomials of each function about $0$ converge to it at every $x$.

*Proof.* The derivatives of $\sin$ run $\sin,\cos,-\sin,-\cos$ and then repeat, with values $0,1,0,-1$ at $0$; dividing by $k!$ gives the series shown, and for $\cos$ the cycle is shifted by one (part (a) of the Day 2 Task). Every derivative of $\sin$ and $\cos$ is $\pm\sin$ or $\pm\cos$, so $M=1$ works on every interval and Corollary 4.16 gives $\lvert R_n(x)\rvert\le\lvert x\rvert^{n+1}/(n+1)!$. For $e^x$, every derivative $e^t$ with $t$ between $0$ and $x$ is at most $e^{\lvert x\rvert}$, so $\lvert R_n(x)\rvert\le e^{\lvert x\rvert}\lvert x\rvert^{n+1}/(n+1)!$. In both cases the right side tends to $0$ as $n\to\infty$ by Lemma 4.11, so $T_n(x)\to f(x)$. $\square$

This closes the gap left open on Day 2. It also justifies the substitutions made there: since $e^y=\sum_ky^k/k!$ for every real $y$, putting $y=-x^2$ gives the series of $e^{-x^2}$ at every $x$.

**The integral of $e^{-x^2}$, checked.** Day 2 integrated that series term by term, relying on Theorem 4.12, which was stated without proof. The bound proves the result directly. For $y=-x^2$ with $0\le x\le1$, every $e^t$ with $t$ between $y$ and $0$ is at most $1$, so $M=1$ and the series stopped after the term $y^n/n!$ has error at most $\lvert y\rvert^{n+1}/(n+1)!=x^{2n+2}/(n+1)!$. Integrating over $[0,1]$,
$$\Bigl\lvert\int_0^1e^{-x^2}dx-\sum_{k=0}^{n}\frac{(-1)^k}{k!\,(2k+1)}\Bigr\rvert\le\int_0^1\frac{x^{2n+2}}{(n+1)!}\,dx=\frac1{(n+1)!\,(2n+3)}.$$
For the twelve terms of Day 2 ($n=11$) the bound is $1/(12!\cdot25)\approx8.4\times10^{-11}$, so the value $0.746824$ is correct in every digit shown.

The same theorem settles the complex substitution of Day 2. A sequence of complex numbers converges when its real parts and its imaginary parts converge.

> **Corollary 4.19 (Euler's formula from the series).** For every real $x$, the partial sums $\sum_{k=0}^{N}\dfrac{(ix)^k}{k!}$ converge to $\cos x+i\sin x$ as $N\to\infty$.

*Proof.* The powers $i^k$ cycle through $1,i,-1,-i$, so $(ix)^{2m}=(-1)^mx^{2m}$ is real and $(ix)^{2m+1}=i\,(-1)^mx^{2m+1}$ is imaginary. Hence the real part of the partial sum through degree $N$ is the Taylor polynomial of degree $N$ of $\cos$ at $x$, and its imaginary part is that of $\sin$. By Theorem 4.18 they converge to $\cos x$ and $\sin x$. $\square$

Week 1, Day 5 (Complex Numbers) defined $e^{i\theta}=\cos\theta+i\sin\theta$ and used the series only as a consistency check. Corollary 4.19 completes that check: the exponential series, evaluated at $i\theta$, converges to exactly that number.

### 8. Two practical remarks

**Alternating series.** When the terms alternate in sign and shrink in size, the first omitted term bounds the error.

> **Proposition 4.20 (Alternating series estimate).** Let $b_0\ge b_1\ge b_2\ge\dots\ge0$ and suppose the series $\sum_{k=0}^{\infty}(-1)^kb_k$ converges, with sum $S$. Let $s_N=\sum_{k=0}^{N}(-1)^kb_k$. Then for every $N$, $S$ lies between $s_N$ and $s_{N+1}$, so
>
> $$\lvert S-s_N\rvert\le b_{N+1}.$$

*Proof.* $s_{2m+2}-s_{2m}=-b_{2m+1}+b_{2m+2}\le0$, so the partial sums with even index decrease. A decreasing sequence that converges to $S$ never goes below $S$ (if $s_{2m}<S$, every later even sum would stay below $s_{2m}$ and could not approach $S$), so $S\le s_{2m}$ for every $m$. In the same way $s_{2m+3}-s_{2m+1}=b_{2m+2}-b_{2m+3}\ge0$, so the odd-index sums increase and $S\ge s_{2m+1}$. Of $s_N$ and $s_{N+1}$ one has even and one odd index, so $S$ lies between them, and $\lvert S-s_N\rvert\le\lvert s_{N+1}-s_N\rvert=b_{N+1}$. $\square$

For $0<x\le1$ the terms of the sine and cosine series decrease in size, and Theorem 4.18 says the series converge, so the error of a truncation is at most the first omitted term. That explains Example 1: the sharp bound $3.64\times10^{-4}$ was exactly the first omitted term, $0.8^6/6!$. This estimate is often sharper than the Lagrange bound, and it is the rule used in Day 2 (E1).

**Why libraries shrink the interval first.** The bound grows with $\lvert x-a\rvert^{n+1}$, so a polynomial is cheap only on a small interval. A library can write $e^x=2^k\,e^r$ with $\lvert r\rvert\le\tfrac12\ln2=0.3466$ (using base-2 logarithms from Week 1) and apply the polynomial only to $r$. On that interval $M=e^{0.3466}=1.414$, and the degree-$5$ polynomial has bound $3.4\times10^{-6}$, the degree-$7$ polynomial $7.3\times10^{-9}$. The $2^k$ costs only a change of exponent.

### 9. Check it by computer

```python
import numpy as np
from math import factorial

x = 0.8
T4 = 1 - x**2 / 2 + x**4 / 24
actual = abs(np.cos(x) - T4)
bound = x**6 / factorial(6)         # n = 5: the degree-5 polynomial equals T4
print(actual, bound, bound / actual)
```

The ratio printed is just above $1$: the bound is nearly sharp.

## Today's work

<!-- plan:start -->
**Watch:** W04V5. **Read:** W04R2 and W04R3. Practice: the cubic example in W04R2.

**Task.** (a) State the Lagrange bound $|R_n(x)|\le\frac{M|x-a|^{n+1}}{(n+1)!}$ where $M$ bounds $|f^{(n+1)}|$. (b) For $e^x$ at $x=1$ with the degree-$5$ polynomial, find the bound (use $M=e$) and the actual error. (c) What is the smallest odd degree for which the bound for $\sin1$ is below $10^{-6}$? Use $M=1$. (d) A hardware exercise: replace $e^x$ on $[0,0.5]$ by $1+x+\tfrac{x^2}2$. Bound the error with $M=e^{0.5}$ and compare it with the actual error at $x=0.5$.

**Check.** (b) Bound $e/720\approx0.003775$; actual error $e-\sum_{k=0}^{5}1/k!\approx0.001615$, so the bound holds and is within a factor of $2.4$. (c) Degree $7$ has bound $1/9!\approx2.8\times10^{-6}$ (the degree-$8$ polynomial equals the degree-$7$ one), which is too large; degree $9$ has bound $1/10!\approx2.8\times10^{-7}$, so the answer is $9$. (d) Bound $e^{0.5}(0.5)^3/6\approx0.0343$; actual error $e^{0.5}-1.625\approx0.0237$.

**Keep:** The bound formula and the three numbers in (b) and (d).
<!-- plan:end -->

## Practice with solutions

Work each problem on paper before opening the solution.

**A1 (routine).** Bound the error of $T_3(x)=x-\tfrac{x^3}6$ as an approximation of $\sin x$ at $x=0.3$, using $M=1$ and the extra degree. Compare with the actual error.

<details markdown="1">

<summary>Solution</summary>

$T_3=T_4$ for sine, so take $n=4$: the bound is $0.3^5/5!=2.025\times10^{-5}$. The estimate is $0.3-0.0045=0.2955$ and $\sin0.3=0.295520$, so the actual error is $2.02\times10^{-5}$, almost equal to the bound.

</details>

**A2 (routine).** Bound the error of the degree-$4$ polynomial of $e^x$ on $[-\tfrac12,\tfrac12]$ with a valid $M$, and compare with the actual error at $x=\tfrac12$.

<details markdown="1">

<summary>Solution</summary>

On the interval $e^t\le e^{1/2}=1.6487$, so $M=e^{1/2}$ and the bound is $e^{1/2}(0.5)^5/5!=4.29\times10^{-4}$. At $x=0.5$ the polynomial is $1+0.5+0.125+0.020833+0.0026042=1.648438$ and $e^{0.5}=1.648721$, so the actual error is $2.84\times10^{-4}$, within the bound.

</details>

**B1 (standard).** How many terms of the cosine series are needed so that the polynomial is within $10^{-5}$ of $\cos x$ for every $x$ in $[-1,1]$? Give the smallest even degree.

<details markdown="1">

<summary>Solution</summary>

With $M=1$ and $\lvert x\rvert\le1$ the bound for degree $n$ is $1/(n+1)!$. Degree $6$ gives $1/7!=2.0\times10^{-4}$, too big, but $T_6=T_7$ so try $n=7$: $1/8!=2.5\times10^{-5}$, still too big. Degree $8$ gives $1/9!=2.8\times10^{-6}$, which passes. The smallest degree is $8$.

</details>

**C1 (stretch: a bound from the formula for $f^{(5)}$).** For $f(x)=\ln(1+x)$ the fifth derivative is $f^{(5)}(t)=\dfrac{24}{(1+t)^5}$. Find $M$ on $[0,0.1]$, bound the error of the degree-$4$ polynomial at $x=0.1$, and compare with the actual error.

<details markdown="1">

<summary>Solution</summary>

On $[0,0.1]$, $(1+t)^{-5}$ is largest at $t=0$, so $M=24$. The bound is $24\cdot(0.1)^5/120=2.0\times10^{-6}$. The polynomial gives $0.1-0.005+0.000333-0.000025=0.095308$ and $\ln1.1=0.095310$, so the actual error is $1.85\times10^{-6}$, inside the bound.

</details>

**D1 (find the error).** A student bounds the error of $1+x+\tfrac{x^2}2$ for $e^x$ at $x=1$ as follows: "$M$ is the third derivative at $0$, which is $1$, so the error is at most $1\cdot1^3/3!=\tfrac16$." Show that this is wrong and give the correct bound.

<details markdown="1">

<summary>Solution</summary>

The actual error is $e-2.5=0.2183$, which exceeds $\tfrac16=0.1667$, so the bound is false. The slip: $M$ must bound $e^t$ on all of $[0,1]$, not at $t=0$. The largest value is $e$, so $M=e$ and the bound is $e/6=0.4530$, which holds.

</details>

**E1 (transfer: truncation against rounding).** How many terms of the exponential series are needed so that, for $x\in[0,1]$, the truncation error is below the unit roundoff $u=2^{-53}\approx1.1\times10^{-16}$? Use $M=e$.

<details markdown="1">

<summary>Solution</summary>

Need $e/(n+1)!<1.1\times10^{-16}$. For $n=17$: $e/18!=4.2\times10^{-16}$, too big. For $n=18$: $e/19!=2.2\times10^{-17}$, which passes. So degree $18$. Adding more terms than that cannot improve a double-precision result, because rounding errors of size $u$ are already present. Day 5 returns to this.

</details>

## Common mistakes

- **Taking $M$ at the base point.** $M$ bounds the derivative on the whole interval. A sign of this slip: the "bound" is smaller than the actual error you can check by calculator.
- **Mixing up $n$ and $n+1$.** The degree is $n$; the bound uses derivative $n+1$ and the power $\lvert x-a\rvert^{n+1}$ and the factorial $(n+1)!$. Write all three with the same $n+1$.
- **Missing the free degree for sine and cosine.** When the $x^{n+1}$ coefficient is zero you may use the bound for $n+1$. Missing this overstates the guarantee by the factor $(n+2)/\lvert x-a\rvert$.
- **Treating the bound as the error.** The bound is a guarantee, not an estimate. It can be sharp (Example 1) or cautious (Example 2).
- **Forgetting the absolute value of $x-a$.** For $x<a$ the power $(x-a)^{n+1}$ can be negative; the bound uses $\lvert x-a\rvert$.

## Why it matters

Replacing a function by a polynomial is useful only when you know the error: the bound tells a chip designer how many terms an approximation of $e^x$ needs for a required number of correct bits, and the range-reduction step keeps the interval small (HW, Inf). A simulation that advances by a step $h$ with a method whose error is $\propto h^{n+1}$ per step can pick $h$ from a tolerance (Sim). The same bound-with-a-guarantee pattern returns for integration on Day 4.

## Self-test

1. What does $M$ bound, and over what set?
2. For $e^x$ about $0$, what is the Lagrange bound on $R_3(1)$ with $M=e$?
3. By what factor does the bound for the degree-$n$ polynomial change if $\lvert x-a\rvert$ is halved?
4. Why can you use $n=5$ instead of $n=4$ for the cosine polynomial $T_4$?
5. State the Lagrange form of the remainder for $n=0$ and say what theorem it is.

<details markdown="1">

<summary>Answers</summary>

1. $\lvert f^{(n+1)}(t)\rvert$, for all $t$ between $a$ and $x$.
2. $e/4!=0.1133$.
3. It is divided by $2^{n+1}$.
4. The coefficient of $x^5$ is zero, so $T_4=T_5$ and the remainder is the same; the bound for $n=5$ is smaller.
5. $f(x)-f(a)=f'(c)(x-a)$ for some $c$ between $a$ and $x$: the mean value theorem.

</details>

## Teacher's notes

<details markdown="1">

<summary>Teacher's notes</summary>

**Emphasise.** The remainder is "the next term, with the derivative taken at an unknown point". Everything else is bookkeeping: choose $M$, choose $n$, check the powers. Insist that students say in words what $M$ bounds. The proof is short enough to do in full, and it shows where the $(n+1)!$ comes from: it is the integral of $(x-t)^n/n!$.

**Board plan (about 30 minutes).** Write $R_n=f-T_n$. Do $n=0$ from the fundamental theorem, then one integration by parts to get $n=1$, and say that the pattern repeats. Then state the Lagrange form, sketch the function $\varphi$ of its proof and say which theorem finishes it (Rolle), and derive the bound. Work Example 1 with a calculator: the nearly sharp bound surprises students. End with Theorem 4.18, which needs only the bound and Lemma 4.11.

**Ask.** Which $M$ is valid for $\sin x$ on any interval? Is the bound for $e^x$ on $[-1,0]$ better with $M=e^{0}$ or $M=e$? What happens to the guarantee if $n$ increases by one?

**Spot the misconception.** Students who compute $M=f^{(n+1)}(a)$ find a bound that sometimes fails; make them test it against an actual error (D1). Students who confuse $n$ and $n+1$ get bounds that are off by a factor of $n+2$ over $\lvert x-a\rvert$.

**If time is short.** State Theorems 4.14 and 4.15 without proof, give the bound and spend the time on Examples 1 and 2 and on D1 and B1. The proofs, Corollary 4.19 and Proposition 4.20 can be set as reading.

</details>

## Go further

- Prove that for $x>0$ the remainder of $\ln(1+x)$ after $n$ terms satisfies $\lvert R_n(x)\rvert\le x^{n+1}/(n+1)$, and show that for $x>1$ the bound does not shrink as $n$ grows, which is why it says nothing about the series there.
- Use the Lagrange form with $n=1$ to show that a function with $f''\ge0$ lies above its tangent line (Day 1).
- Read the cubic example in W04R2, which carries a built-in check, and redo it with your own cubic.
