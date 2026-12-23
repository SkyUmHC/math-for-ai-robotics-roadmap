# Day 2: Taylor Series for $e^x$, $\sin x$, $\cos x$

**Today's question.** Day 1 matched a function's value, slope and curvature at one point. What happens if you match every derivative, and which functions can you then write as a polynomial that never stops?

**By the end of today you can:**

- build the Taylor polynomial $T_n(x)=\sum_{k=0}^{n}\dfrac{f^{(k)}(a)}{k!}(x-a)^k$ of a function from its derivatives, and explain why the factor $k!$ appears;
- use a repeating pattern of derivatives to write a whole series, as in the worked cases $e^x$, $\sinh x$ and $\cosh x$;
- obtain new series by substitution (for example $x\to-x^2$) and by term-by-term differentiation and integration;
- use the first few terms to estimate a value, and see from the terms whether the series can be trusted at that $x$;
- recall that powers of $i$ repeat with period $4$, which is the key to the link between $e^{ix}$ and trigonometry.

**You need.** The linear and quadratic approximation, with the pattern "value, slope, half the curvature" and the definition of the derivative (Day 1). The geometric series and the convergence of a series through its partial sums (Week 1, Day 4: Sums, Products, Geometric Series, and Number Bases). Complex numbers and powers of $i$ (Week 1, Day 5: Complex Numbers). Sine and cosine (Week 1, Day 2: Trigonometry on the Unit Circle).

## Study notes

### 1. From a parabola to a polynomial of any degree

On Day 1 the approximation $f(a)+f'(a)h+\tfrac12f''(a)h^2$ was built so that it agrees with $f$ in value, first derivative and second derivative at $a$. Nothing stops us asking for more. Look for a polynomial $p(h)=c_0+c_1h+c_2h^2+c_3h^3+\cdots+c_nh^n$ in the step $h=x-a$ whose first $n$ derivatives at $h=0$ match those of $f(a+h)$.

**Why the coefficients are $f^{(k)}(a)/k!$.** Differentiate $p$ repeatedly and set $h=0$:
$$p(0)=c_0,\qquad p'(0)=c_1,\qquad p''(0)=2c_2,\qquad p'''(0)=3\cdot2\,c_3,\qquad p^{(k)}(0)=k!\,c_k.$$
Each differentiation brings down one more power, so the $k$-th derivative of $c_kh^k$ is $c_k\cdot k(k-1)\cdots1=k!\,c_k$, while the lower powers have been differentiated away and the higher powers still contain a factor $h$. Matching $p^{(k)}(0)=f^{(k)}(a)$ forces $c_k=f^{(k)}(a)/k!$. This explains the $\tfrac12$ of Day 1 ($k=2$, $2!=2$).

> **Definition 4.7 (Taylor polynomial and Taylor series).** Let $n\ge0$ and let $f$ be $n$ times differentiable at $a$. The *Taylor polynomial of degree $n$* of $f$ about $a$ is
>
> $$T_n(x)=\sum_{k=0}^{n}\frac{f^{(k)}(a)}{k!}\,(x-a)^k,$$
>
> with $0!=1$ and $f^{(0)}=f$. If $f$ has derivatives of every order at $a$, the infinite series $\sum_{k=0}^{\infty}\frac{f^{(k)}(a)}{k!}(x-a)^k$ is the *Taylor series* of $f$ about $a$, and it *converges to $f$ at $x$* if $T_n(x)\to f(x)$ as $n\to\infty$. For $a=0$ they are also called the *Maclaurin* polynomial and series.

> **Proposition 4.8 (The Taylor polynomial matches $n$ derivatives).** Let $f$ be $n$ times differentiable at $a$. Then $T_n$ is the only polynomial $p$ of degree at most $n$ with $p^{(k)}(a)=f^{(k)}(a)$ for $k=0,1,\dots,n$.

*Proof.* Every polynomial of degree at most $n$ can be written as $p(x)=\sum_{k=0}^{n}c_k(x-a)^k$: substitute $x=a+(x-a)$ and multiply out. By the computation above, $p^{(k)}(a)=k!\,c_k$. So the $n+1$ conditions hold exactly when $c_k=f^{(k)}(a)/k!$ for every $k$, and these are the coefficients of $T_n$. $\square$

Whether the series actually equals $f$, and how far a truncation is from $f$, is the subject of Day 3. Today the aim is to build series and to use them.

### 2. The exponential: every derivative is the same

For $f(x)=e^x$ every derivative is $e^x$, and at $a=0$ every one equals $1$. So $c_k=1/k!$, and the Taylor series of $e^x$ about $0$ is
$$1+x+\frac{x^2}{2!}+\frac{x^3}{3!}+\cdots=\sum_{k=0}^{\infty}\frac{x^k}{k!}.$$
Day 3 proves that its sum is $e^x$ for every real $x$. At $x=1$ the first terms add to $1+1+0.5+0.1667+0.0417+0.0083=2.7167$, already close to $e=2.7183$.

A useful consequence: if you differentiate this series term by term, $\dfrac{d}{dx}\dfrac{x^k}{k!}=\dfrac{x^{k-1}}{(k-1)!}$, and you get the same series again. The series reproduces $(e^x)'=e^x$ term by term.

### 3. A repeating pattern: $\sinh x$ and $\cosh x$

Many functions have derivatives that cycle. The hyperbolic functions $\sinh x=\tfrac12(e^x-e^{-x})$ and $\cosh x=\tfrac12(e^x+e^{-x})$ satisfy $(\sinh x)'=\cosh x$ and $(\cosh x)'=\sinh x$, with $\sinh0=0$ and $\cosh0=1$. For $\sinh$ the successive derivatives at $0$ are
$$\sinh0=0,\ \cosh0=1,\ \sinh0=0,\ \cosh0=1,\ \dots$$
so the coefficients are $0,1,0,1,\dots$ divided by $k!$. Only odd powers survive in the series of $\sinh$, and only even powers in that of $\cosh$:
$$\sinh x=x+\frac{x^3}{3!}+\frac{x^5}{5!}+\cdots,\qquad\cosh x=1+\frac{x^2}{2!}+\frac{x^4}{4!}+\cdots.$$
(The equality signs hold for every $x$, because each series is half the sum or difference of the series of $e^x$ and $e^{-x}$, which Day 3 shows converge to $e^x$ and $e^{-x}$.)
The method for any function whose derivatives repeat is: list the derivatives at the base point, find the period, divide by $k!$. The Task asks you to apply exactly this to $\sin x$ and $\cos x$. Their derivatives also repeat, with period $4$ instead of $2$, and the signs matter.

**Worked example 1.** Estimate $\sinh0.4$ with the terms through $x^5$:
$$0.4+\frac{0.4^3}{6}+\frac{0.4^5}{120}=0.4+0.0106667+0.0000853=0.410752.$$
The true value is $0.4107523$. The error is $3\times10^{-7}$, about the size of the next term, $0.4^7/7!=3.3\times10^{-7}$. When the terms shrink quickly, the first omitted term is a good guide to the error. Day 3 turns this into a proof.

### 4. A series that does not always work: $\ln(1+x)$

For $f(x)=\ln(1+x)$ at $0$: $f'=\tfrac1{1+x}$, $f''=-\tfrac1{(1+x)^2}$, $f'''=\tfrac2{(1+x)^3}$, $f^{(4)}=-\tfrac6{(1+x)^4}$. At $0$ these are $0,1,-1,2,-6$, and dividing by $k!$ gives $0,1,-\tfrac12,\tfrac13,-\tfrac14$, so the Taylor series is
$$x-\frac{x^2}{2}+\frac{x^3}{3}-\frac{x^4}{4}+\cdots.$$
Compare the geometric series of Week 1 (Day 4: Sums, Products, Geometric Series, and Number Bases), $\dfrac1{1-x}=1+x+x^2+\cdots$, which is also a Taylor series and converges only for $\lvert x\rvert<1$. The four series so far are worth recording.

> **Proposition 4.9 (Four Maclaurin series).** The Taylor series about $0$ of $e^x$, $\sinh x$, $\cosh x$ and $\ln(1+x)$ are
>
> $$\sum_{k=0}^{\infty}\frac{x^k}{k!},\qquad\sum_{k=0}^{\infty}\frac{x^{2k+1}}{(2k+1)!},\qquad\sum_{k=0}^{\infty}\frac{x^{2k}}{(2k)!},\qquad\sum_{k=1}^{\infty}\frac{(-1)^{k+1}x^k}{k}.$$

*Proof.* The first three are Sections 2 and 3: every derivative of $e^x$ equals $1$ at $0$; $\sinh'=\cosh$ and $\cosh'=\sinh$, so the derivatives of $\sinh$ at $0$ run $0,1,0,1,\dots$ and those of $\cosh$ run $1,0,1,0,\dots$. For $f(x)=\ln(1+x)$ we show $f^{(k)}(x)=(-1)^{k-1}(k-1)!\,(1+x)^{-k}$ for $k\ge1$ by induction. For $k=1$ this is $f'=(1+x)^{-1}$. Differentiating the formula for $k$ gives $(-1)^{k-1}(k-1)!\cdot(-k)(1+x)^{-k-1}=(-1)^{k}k!\,(1+x)^{-(k+1)}$, the formula for $k+1$. Hence $f^{(k)}(0)/k!=(-1)^{k-1}/k$, and $f(0)=0$. $\square$

**Worked example 2.** With four terms at $x=-0.1$: $-0.1-0.005-0.000333-0.000025=-0.1053583$. The true value of $\ln0.9$ is $-0.1053605$, an error of $2.2\times10^{-6}$.

At $x=1.5$ the same series fails. The partial sums are $1.5,\ 0.375,\ 1.5,\ 0.234,\ 1.753,\ -0.145,\ 2.296,\ -0.908$: they swing wider rather than settling, and $\ln2.5=0.916$ is not approached. The reason is a general fact.

> **Lemma 4.10 (The terms of a convergent series tend to zero).** If the series $\sum_{k=0}^{\infty}a_k$ converges, then $a_k\to0$. Equivalently, a series whose terms do not tend to $0$ diverges.

*Proof.* Let $S_N=\sum_{k=0}^{N-1}a_k$ be the partial sums (Week 1, Day 4), with limit $S$. Then $a_N=S_{N+1}-S_N\to S-S=0$. $\square$

For $\lvert x\rvert>1$ the ratio of the sizes of consecutive terms of the $\ln(1+x)$ series is $\dfrac{\lvert x\rvert^{k+1}/(k+1)}{\lvert x\rvert^{k}/k}=\lvert x\rvert\,\dfrac{k}{k+1}$, which exceeds $1$ once $k>1/(\lvert x\rvert-1)$ (for $x=1.5$, from $k=3$ on). From then on each term is larger than the one before, so the terms do not tend to $0$, and by Lemma 4.10 the series diverges. **A Taylor series may converge only for $x$ near the base point.** The three series of this week are the happy case: they converge for every $x$, as the next section begins to show.

### 5. How far does a polynomial follow the function, and why the terms shrink

Figure 4.3 shows the Taylor polynomials of one function about $0$ of degrees $1,3,5,7,9$ against the function itself. Each extra term widens the interval over which the polynomial is indistinguishable from the function, but every polynomial eventually peels away and runs off to infinity, because a nonconstant polynomial is unbounded. The polynomial is a *local* tool whose useful region grows with the degree.

![A sine curve over the interval from minus 7 to 7 together with Taylor polynomials of degrees 1, 3, 5, 7 and 9 about zero; each polynomial follows the curve near zero and then bends away, and the higher the degree the wider the region where it follows](../../assets/figures/w04/d2-sin-polys.svg)

*Figure 4.3. A function and its Taylor polynomials of degree $1,3,5,7,9$ about $0$. The region of agreement widens with the degree.*

Why do the three series of this week keep improving at every $x$? Look at the size of consecutive terms of the exponential series. The ratio of the term of order $k+1$ to the term of order $k$ is
$$\frac{\lvert x\rvert^{k+1}/(k+1)!}{\lvert x\rvert^{k}/k!}=\frac{\lvert x\rvert}{k+1}.$$
For any fixed $x$ this ratio tends to $0$.

> **Lemma 4.11 (Factorials beat powers).** Let $x$ be real and let $K$ be a whole number with $K\ge2\lvert x\rvert$. Then
>
> $$\frac{\lvert x\rvert^k}{k!}\le\Bigl(\frac12\Bigr)^{k-K}\frac{\lvert x\rvert^K}{K!}\qquad\text{for every }k\ge K,$$
>
> and in particular $\lvert x\rvert^k/k!\to0$ as $k\to\infty$.

*Proof.* For $j\ge K$ the ratio of the term of order $j+1$ to the term of order $j$ is $\lvert x\rvert/(j+1)\le\lvert x\rvert/(K+1)<\tfrac12$, because $2\lvert x\rvert\le K<K+1$. Multiplying these ratios for $j=K,\dots,k-1$ gives the inequality, and its right side tends to $0$ because $(\tfrac12)^{k}\to0$. $\square$

So once $k$ passes $2\lvert x\rvert$ each term is less than half the one before, and since the ratio $\lvert x\rvert/(k+1)$ eventually drops below any positive number, the terms vanish faster than any geometric sequence. The sine and cosine series are built from the same factorial terms, so they behave the same way. Figure 4.4 shows this for $x=1,5,10$: the terms first grow (for $x=10$ they reach about $2.8\times10^{3}$ at $k=10$), then collapse.

![The size of the term x to the power k over k factorial plotted against k on a logarithmic vertical axis for x equal to 1, 5 and 10; each curve rises to a peak near k equal to x and then falls steeply](../../assets/figures/w04/d2-terms.svg)

*Figure 4.4. The terms $x^k/k!$ of the exponential series for $x=1,5,10$. The peak sits near $k=x$, after which the terms fall faster than any geometric series.*

Showing that the sum of the series *equals* $e^x$ is a separate matter. It needs a bound on what is left after $n$ terms, the Taylor remainder of Day 3, and Day 3 finishes the proof with Lemma 4.11. Until then, the series values you compute are checked against the true function.

### 6. New series from old ones

**Substitution.** Replace $x$ in a known series by another expression. Day 3 shows that $e^y=\sum_ky^k/k!$ for every real $y$, so putting $y=-x^2$ is allowed and gives
$$e^{-x^2}=1-x^2+\frac{x^4}{2!}-\frac{x^6}{3!}+\cdots.$$
Note that $(x^2)^2=x^4$ and the factorial stays $2!$: only the *power* is substituted, the denominators are those of the original series. At $x=0.5$ the first four terms give $1-0.25+0.03125-0.002604=0.778646$, against the true value $0.778801$.

Substituting $x\to cx$ works the same way (for example $e^{3x}$ has terms $(3x)^k/k!$). Substituting a complex number is also allowed, provided the series converges there, and for the exponential it does. For that you need the powers of $i$:
$$i^0=1,\quad i^1=i,\quad i^2=-1,\quad i^3=-i,\quad i^4=1,\quad i^5=i,\ \dots$$
The cycle has period $4$. Which terms of the series end up real and which imaginary is the content of part (c) of the Task.

**Term-by-term calculus.** Within the region where a series converges you may differentiate or integrate it term by term.

> **Theorem 4.12 (Term-by-term differentiation and integration).** Suppose the series $F(x)=\sum_{k=0}^{\infty}c_k(x-a)^k$ converges for every $x$ with $\lvert x-a\rvert<\rho$, where $\rho>0$, or for every real $x$. Then on that interval $F$ is differentiable, and
>
> $$F'(x)=\sum_{k=1}^{\infty}k\,c_k(x-a)^{k-1},\qquad\int_a^xF(t)\,dt=\sum_{k=0}^{\infty}\frac{c_k}{k+1}(x-a)^{k+1},$$
>
> both series converging there.

This theorem is stated without proof. Its proof needs uniform convergence, which belongs to a first course in analysis and is not in this week's resources. For the series used this week the conclusions can also be checked directly from the remainder bound, and Day 3 does so for the integral below. Integrating the series for $e^{-x^2}$ over $[0,1]$ term by term uses $\int_0^1x^{2k}dx=\tfrac1{2k+1}$:
$$\int_0^1e^{-x^2}dx=\sum_{k=0}^{\infty}\frac{(-1)^k}{k!\,(2k+1)}=1-\frac13+\frac1{10}-\frac1{42}+\cdots.$$
There is no elementary antiderivative of $e^{-x^2}$, yet the series gives the integral to any accuracy: the first five terms give $0.74749$ and twelve give $0.746824$. Week 5 shows that $\int_{-\infty}^{\infty}e^{-x^2}dx=\sqrt\pi$.

### 7. Taylor series about another point

The formula allows any base point $a$. For $e^x$ about $a=1$ all derivatives equal $e$, so
$$e^x=e\Bigl(1+(x-1)+\frac{(x-1)^2}{2!}+\cdots\Bigr).$$
This is the same as $e^x=e^1\cdot e^{x-1}$ with the $x\to x-1$ substitution. Choose the base point close to the $x$ you need: the terms are powers of $x-a$, so the closer you are, the faster they shrink.

### 8. Check it by computer

```python
import numpy as np
from math import factorial

x = 0.4
terms = [x**(2*k + 1) / factorial(2*k + 1) for k in range(4)]
print(np.cumsum(terms))             # partial sums of the sinh series
print(np.sinh(x))                   # the library value, for comparison

g = sum((-1)**k / (factorial(k) * (2*k + 1)) for k in range(12))
print(g)                            # series for the integral of exp(-x^2) over [0, 1]
```

The partial sums approach the library value from below, and the last line prints $0.746824$ to six digits.

## Today's work

<!-- plan:start -->
**Watch:** W04V3 (clips 1-3) and W04V4 (clips 1 and 3); W04V9 optional. **Read:** the session 98 worked example "Proving that the Taylor Series of a Function is Equal to the Function". Practice: the session 98 problem and solution PDFs.

**Task.** (a) Write the Taylor series of $e^x$, $\sin x$, and $\cos x$ about $0$ through the terms of degree $5$. (b) Use three terms of the sine series to estimate $\sin0.5$ and compare with $0.4794255$. (c) Replace $x$ by $ix$ in the series for $e^x$ and group the real and imaginary parts; which series do you get? (d) Differentiate the sine series term by term and say what you obtain.

**Check.** (a) $e^x=1+x+\tfrac{x^2}2+\tfrac{x^3}6+\tfrac{x^4}{24}+\tfrac{x^5}{120}$; $\sin x=x-\tfrac{x^3}6+\tfrac{x^5}{120}$; $\cos x=1-\tfrac{x^2}2+\tfrac{x^4}{24}$. (b) $0.5-0.020833+0.000260=0.479427$, within $2\times10^{-6}$ of the true value. (c) Powers of $i$ cycle through $1,i,-1,-i$, so the real part is the cosine series and the imaginary part is the sine series: $e^{ix}=\cos x+i\sin x$. (d) $1-\tfrac{x^2}2+\tfrac{x^4}{24}-\cdots$, the cosine series.

**Keep:** The three series and the line "$e^{ix}$ splits into cosine and $i$ times sine", which Week 1 used without proof.
<!-- plan:end -->

## Practice with solutions

Work each problem on paper before opening the solution.

**A1 (routine).** Write the Taylor polynomial of $\cosh x$ at $0$ through degree $4$, and use it to estimate $\cosh0.6$. Compare with $1.185465$.

<details markdown="1">

<summary>Solution</summary>

$\cosh x\approx1+\dfrac{x^2}{2}+\dfrac{x^4}{24}$. At $x=0.6$: $1+0.18+\dfrac{0.1296}{24}=1+0.18+0.0054=1.1854$. The error is $6.5\times10^{-5}$, close to the next term, $0.6^6/720=6.5\times10^{-5}$.

</details>

**A2 (routine).** Use the exponential series to write $e^{-x^2/2}$ through $x^6$ and estimate its value at $x=1$.

<details markdown="1">

<summary>Solution</summary>

Substitute $x\to-x^2/2$ in $1+x+\tfrac{x^2}{2}+\tfrac{x^3}{6}$. The terms are $1$, $-\tfrac{x^2}{2}$, $\tfrac12\bigl(\tfrac{x^2}2\bigr)^2=\tfrac{x^4}{8}$ and $-\tfrac16\bigl(\tfrac{x^2}2\bigr)^3=-\tfrac{x^6}{48}$. At $x=1$: $1-0.5+0.125-0.020833=0.604167$. The true value is $e^{-1/2}=0.606531$.

</details>

**B1 (standard).** Use the series of $\ln(1+x)$ through $x^4$ to estimate $\ln0.9$. Would you use the same series, with $x=3$, to estimate $\ln4$? Why not?

<details markdown="1">

<summary>Solution</summary>

$x=-0.1$ gives $-0.1-\tfrac{0.01}{2}-\tfrac{0.001}{3}-\tfrac{0.0001}{4}=-0.1053583$, against the true $-0.1053605$. For $x=3$ the terms $3^k/k$ grow, so the series diverges; Example 2 showed the same behaviour at $x=1.5$. Expand about a base point nearer to $4$ instead.

</details>

**C1 (stretch: another base point).** Write the Taylor polynomial of $e^x$ about $a=1$ through degree $3$ and estimate $e^{1.2}$.

<details markdown="1">

<summary>Solution</summary>

All derivatives at $1$ equal $e$, so $T_3(x)=e\bigl(1+h+\tfrac{h^2}{2}+\tfrac{h^3}{6}\bigr)$ with $h=x-1$. For $h=0.2$: $e\,(1+0.2+0.02+0.001333)=e\times1.221333=3.31993$. The true value is $3.320117$. The error is $1.9\times10^{-4}$, about the next term $e\,h^4/24=1.8\times10^{-4}$.

</details>

**D1 (find the error).** A student writes the Taylor series of $\cosh x$ as $1+\tfrac{x^2}{2}+\tfrac{x^4}{4}+\cdots$, "because the fourth derivative is $1$". Find the slip by evaluating at $x=1$, then correct it.

<details markdown="1">

<summary>Solution</summary>

At $x=1$ the student's three terms give $1+0.5+0.25=1.75$, but $\cosh1=1.5431$, and the next terms are positive, so the series would exceed $1.75$: impossible. The slip is the missing factorial: the coefficient is $f^{(4)}(0)/4!=\tfrac1{24}$, not $\tfrac14$. With the correct term, $1+0.5+0.041667=1.5417$.

</details>

**E1 (transfer: an integral from a series).** Use the first five terms of the series in Section 6 to estimate $\int_0^1e^{-x^2}dx$, and give the error.

<details markdown="1">

<summary>Solution</summary>

$1-\tfrac13+\tfrac1{10}-\tfrac1{42}+\tfrac1{216}=0.74749$. The true value is $0.746824$, so the estimate is too high by $6.6\times10^{-4}$. The next term is $-\tfrac1{1320}=-7.6\times10^{-4}$, which would overshoot downward: for alternating series with shrinking terms the error is at most the first omitted term (Day 3, Proposition 4.20).

</details>

## Common mistakes

- **Forgetting the factorial.** The coefficient is $f^{(k)}(a)/k!$, not $f^{(k)}(a)$. Test by evaluating at a small $x$ and comparing with the function.
- **Substituting into the power but not the argument.** For $e^{-x^2}$ the factorial denominators stay those of $e^x$; only $x$ is replaced. $e^{-x^2}$ has $x^4/2!$, not $x^4/4!$.
- **Dropping signs in an alternating pattern.** If derivatives at $0$ run $+,+,-,-$ the coefficients must show the same pattern. A quick test is the sign of the first omitted term against the true error.
- **Assuming every series converges everywhere.** The series for $\ln(1+x)$ does not. For $e^x$, $\sin x$ and $\cos x$ it does, because $\lvert x\rvert^k/k!\to0$.
- **Expanding about the wrong point.** If $x$ is far from $a$ the terms $(x-a)^k$ are large and many are needed. Move the base point.

## Why it matters

A library function such as `exp` is, at heart, a polynomial in a small variable plus a rescaling (Inf, HW). Small-angle formulas such as $\sin x\approx x$ and $\cos x\approx1-x^2/2$ are the first Taylor terms and are used in linearised models of arms and pendulums (Rob, Ctrl). The series of $e^{-x^2/2}$ is the bell-shaped curve of the Gaussian that appears throughout probability (Train). The link $e^{ix}=\cos x+i\sin x$ that you derive today is what turns rotation into complex multiplication in later weeks (Rob).

## Self-test

1. What is the coefficient of $x^3$ in the Taylor series of $f$ at $0$, in terms of $f$?
2. What is the series of $e^{2x}$ through $x^3$?
3. Why does the series $1+x+x^2+\cdots$ not give a good estimate of $\tfrac1{1-x}$ at $x=2$?
4. What are $i^6$ and $i^{11}$?
5. Differentiate the series $1+x+\tfrac{x^2}2+\tfrac{x^3}6+\cdots$ term by term. What do you obtain?

<details markdown="1">

<summary>Answers</summary>

1. $f'''(0)/3!=f'''(0)/6$.
2. $1+2x+2x^2+\tfrac43x^3$, from $\tfrac{(2x)^k}{k!}$.
3. At $x=2$ the terms $2^k$ grow, so the series diverges; $\tfrac1{1-2}=-1$ is not approached.
4. $i^6=i^2=-1$ and $i^{11}=i^3=-i$ (reduce the exponent modulo $4$).
5. $1+x+\tfrac{x^2}2+\cdots$ again: the exponential series, since $(e^x)'=e^x$.

</details>

## Teacher's notes

<details markdown="1">

<summary>Teacher's notes</summary>

**Emphasise.** The $k!$ is not arbitrary: it is the price of differentiating $k$ times. Students who see the derivation never forget the factorial. Keep the distinction between "the series exists" and "the series equals the function and converges at this $x$"; Section 4 is there to make that real.

**Board plan (about 30 minutes).** Derive $c_k=f^{(k)}(0)/k!$ on the board. Do $e^x$ in one line. Then do $\sinh$ with the class, writing the derivative cycle $0,1,0,1$ in a row, so that the pattern for $\sin$ and $\cos$ in the Task is a small step. Put Figures 4.3 and 4.4 on screen when you discuss convergence.

**Ask.** What is the coefficient pattern if the derivatives at $0$ run $0,1,0,-1$? (Do not name the function; let them find it in the Task.) Which of $x=1$ and $x=10$ needs more terms for the same accuracy, and why?

**Spot the misconception.** Students who write $e^{-x^2}=1-x^2+\tfrac{x^4}{4!}-\cdots$ have substituted into the denominator. Ask them to evaluate at $x=0.5$ and compare with a calculator.

**If time is short.** Do A1, B1 and D1. Leave the term-by-term integral (E1) and the other base point (C1) for the evening.

</details>

## Go further

- Show that $\cosh x$ is the even part of the exponential series and $\sinh x$ the odd part. Why does this explain that only even powers appear in $\cosh$?
- Multiply the series of $e^x$ and $e^{-x}$ through $x^4$ and show that the product is $1+O(x^6)$, as it must be since $e^xe^{-x}=1$.
- Resource W04V9 gives a geometric picture of Taylor series; watch it after the Task if you have time.
