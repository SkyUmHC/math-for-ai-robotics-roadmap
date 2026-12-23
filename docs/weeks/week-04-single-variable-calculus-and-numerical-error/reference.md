# Week 4 reference sheet

This sheet collects the notation, definitions, results and formulas of Week 4 in one place, with the numbering used in the day pages. It adds no new mathematics: every item is taught and, where possible, proved in the lesson named next to it. Where an item here is shortened, the full statement in the lesson is the one to use.

## Notation

| Symbol | Meaning | First used |
|---|---|---|
| $f'$, $f''$, $f^{(k)}$ | First, second and $k$-th derivative, with $f^{(0)}=f$ | Day 1 |
| $a$, $h=x-a$ | Base point and step from it | Day 1 |
| $L(h)$, $r(h)$ | Linear approximation and its error | Day 1 |
| $Q(h)$ | Quadratic approximation | Day 1 |
| $T_n(x)$ | Taylor polynomial of degree $n$ (on Day 4 also the trapezoid rule with $n$ panels) | Day 2 |
| $\rho$ | Radius of an interval of convergence (Day 2); bound on the error in a function value (Day 5) | Day 2 |
| $R_n(x)$ | Taylor remainder $f(x)-T_n(x)$ | Day 3 |
| $M$ | Bound for $\lvert f^{(n+1)}\rvert$ between $a$ and $x$ | Day 3 |
| $c$ | An unknown point inside the interval | Day 3 |
| $n$, $h$, $x_i$, $f_i$ | Number of panels, their width $(b-a)/n$, the nodes and the values there | Day 4 |
| $L_n$, $M_n$, $T_n$, $S_n$ | Left-rectangle, midpoint, trapezoid and Simpson rules | Day 4 |
| $I$ | The exact integral $\int_a^bf$ | Day 4 |
| $E(h)$, $p$ | Error with step $h$, and the order of a method | Day 4 |
| $p$, $e$, $e_{\min}$, $e_{\max}$ | Precision in bits, exponent and its limits | Day 5 |
| $\epsilon$, $u$ | Machine epsilon $2^{1-p}$ and unit roundoff $2^{-p}$ | Day 5 |
| $\mathrm{fl}(x)$, $\delta$ | Rounded value of $x$ and its relative error | Day 5 |
| $M_2$, $M_3$, $M_4$ | Bounds for the second, third and fourth derivative | Day 4 |
| $h^*$ | The step that minimises an error bound | Day 5 |
| $x_{\max}$, $x_{\min}$ | Largest number and smallest positive normalised number | Day 5 |

## Definitions

- **Definition 4.1 (Derivative)**, Day 1: $f'(a)=\lim_{h\to0}\dfrac{f(a+h)-f(a)}h$ when this limit exists, for $f$ defined on an open interval containing $a$.
- **Definition 4.2 (Linear approximation)**, Day 1: for $f$ differentiable at $a$, $L(h)=f(a)+f'(a)h$, with error $r(h)=f(a+h)-L(h)$.
- **Definition 4.4 (Quadratic approximation)**, Day 1: for $f$ twice differentiable at $a$, $Q(h)=f(a)+f'(a)h+\tfrac12f''(a)h^2$.
- **Definition 4.7 (Taylor polynomial and Taylor series)**, Day 2: for $f$ $n$ times differentiable at $a$, $T_n(x)=\sum_{k=0}^{n}\dfrac{f^{(k)}(a)}{k!}(x-a)^k$. With derivatives of every order, the infinite sum is the Taylor series; about $a=0$ it is the Maclaurin series. It converges to $f$ at $x$ if $T_n(x)\to f(x)$.
- **Definition 4.13 (Taylor remainder)**, Day 3: $R_n(x)=f(x)-T_n(x)$, for $f$ $n$ times differentiable at $a$.
- **Definition 4.21 (Four quadrature rules)**, Day 4: with $n\ge1$ panels of width $h$, the left-rectangle rule $L_n$, the midpoint rule $M_n$, the trapezoid rule $T_n$ and, for even $n$, Simpson's rule $S_n$ (formulas below).
- **Definition 4.27 (Normalised binary floating-point numbers)**, Day 5: $\pm(1.b_1\ldots b_{p-1})_2\times2^e$ with $b_i\in\{0,1\}$ and $e_{\min}\le e\le e_{\max}$, where $p\ge2$. The system $F$ is these numbers together with $0$.
- **Definition 4.28 (Machine epsilon and unit roundoff)**, Day 5: $\epsilon=2^{1-p}$ is the distance from $1$ to the next larger number; $u=2^{-p}=\epsilon/2$.
- **Definition 4.31 (Rounding to nearest, ties to even)**, Day 5: for $\lvert x\rvert\le x_{\max}$, $\mathrm{fl}(x)$ is the nearest floating-point number; at a tie, the one whose last significand bit is $0$.
- **Definition 4.33 (Correctly rounded arithmetic)**, Day 5: for floating-point $a,b$ and $\circ\in\{+,-,\times,\div\}$ (with $b\neq0$ for division), the computed result is $\mathrm{fl}(a\circ b)$.

## Results

- **Theorem 4.3 (The tangent line is the best linear approximation)**, Day 1. $f$ defined near $a$. If $f$ is differentiable at $a$ then $r(h)/h\to0$; conversely, if $f(a+h)=f(a)+mh+s(h)$ with $s(h)/h\to0$, then $f$ is differentiable at $a$ and $f'(a)=m$. *Use:* what "best" means.
- **Proposition 4.5 (How fast the errors vanish)**, Day 1. If $f$ is twice differentiable near $a$ with $f''$ continuous at $a$, then $(f(a+h)-L(h))/h^2\to\tfrac12f''(a)$; with three derivatives and $f'''$ continuous at $a$, $(f(a+h)-Q(h))/h^3\to\tfrac16f'''(a)$. If $f''(a)>0$ the graph lies above the tangent near $a$; if $f''(a)<0$, below. *Use:* sizes and signs of errors.
- **Theorem 4.6 (Chain rule)**, Day 1. $g$ differentiable at $x$, $f$ defined near $g(x)$ and differentiable there: $(f\circ g)'(x)=f'(g(x))\,g'(x)$. *Use:* gains multiply.
- **Proposition 4.8 (The Taylor polynomial matches $n$ derivatives)**, Day 2. $T_n$ is the only polynomial of degree at most $n$ with $p^{(k)}(a)=f^{(k)}(a)$ for $k=0,\dots,n$. *Use:* where $k!$ comes from.
- **Proposition 4.9 (Four Maclaurin series)**, Day 2. The Taylor series about $0$ of $e^x$, $\sinh x$, $\cosh x$ and $\ln(1+x)$ are $\sum_{k\ge0}x^k/k!$, $\sum_{k\ge0}x^{2k+1}/(2k+1)!$, $\sum_{k\ge0}x^{2k}/(2k)!$ and $\sum_{k\ge1}(-1)^{k+1}x^k/k$. *Use:* starting points for substitution.
- **Lemma 4.10 (The terms of a convergent series tend to zero)**, Day 2. If $\sum a_k$ converges then $a_k\to0$. *Use:* show that a series diverges.
- **Lemma 4.11 (Factorials beat powers)**, Day 2. For a whole number $K\ge2\lvert x\rvert$ and $k\ge K$: $\dfrac{\lvert x\rvert^k}{k!}\le\Bigl(\dfrac12\Bigr)^{k-K}\dfrac{\lvert x\rvert^K}{K!}$, so $\lvert x\rvert^k/k!\to0$. *Use:* remainders tend to zero.
- **Theorem 4.12 (Term-by-term differentiation and integration)**, Day 2, stated without proof. A power series that converges for $\lvert x-a\rvert<\rho$ with $\rho>0$ (or for all $x$) may be differentiated, and integrated from $a$, term by term there. *Use:* new series from old.
- **Theorem 4.14 (Taylor's theorem with integral remainder)**, Day 3. $f$ $n+1$ times differentiable on an open interval containing $a$, $f^{(n+1)}$ continuous: $R_n(x)=\displaystyle\int_a^x\frac{f^{(n+1)}(t)}{n!}(x-t)^n\,dt$. *Use:* an exact formula for the error.
- **Theorem 4.15 (Taylor's theorem with Lagrange remainder)**, Day 3. $f$ $n+1$ times differentiable on an open interval containing $a$ and $x\neq a$: $R_n(x)=\dfrac{f^{(n+1)}(c)}{(n+1)!}(x-a)^{n+1}$ for some $c$ strictly between $a$ and $x$. *Use:* the next term, at an unknown point.
- **Corollary 4.16 (Lagrange error bound)**, Day 3. With $\lvert f^{(n+1)}(t)\rvert\le M$ for every $t$ between $a$ and $x$: $\lvert R_n(x)\rvert\le\dfrac{M\lvert x-a\rvert^{n+1}}{(n+1)!}$. *Use:* guarantee an accuracy.
- **Corollary 4.17 (The remainder is of order $h^{n+1}$)**, Day 3. $f^{(n+1)}$ continuous at $a$: $R_n(a+h)/h^{n+1}\to f^{(n+1)}(a)/(n+1)!$. *Use:* straight lines on logarithmic axes.
- **Theorem 4.18 (The series of $e^x$, $\sin x$ and $\cos x$ converge everywhere)**, Day 3. Each Taylor series about $0$ converges to its function at every real $x$. *Use:* these series may be used for any $x$.
- **Corollary 4.19 (Euler's formula from the series)**, Day 3. The partial sums of $\sum(ix)^k/k!$ converge to $\cos x+i\sin x$. *Use:* completes Week 1, Day 5.
- **Proposition 4.20 (Alternating series estimate)**, Day 3. If $b_0\ge b_1\ge\dots\ge0$ and $\sum(-1)^kb_k$ converges to $S$, then $S$ lies between consecutive partial sums, and $\lvert S-s_N\rvert\le b_{N+1}$. *Use:* a quick, often sharp, error bound.
- **Proposition 4.22 (Simpson's weights and exactness)**, Day 4. The parabola through $(-h,f_0)$, $(0,f_1)$, $(h,f_2)$ has integral $\tfrac h3(f_0+4f_1+f_2)$. Midpoint and trapezoid are exact up to degree $1$, Simpson up to degree $3$. *Use:* check a rule on powers of $x$.
- **Theorem 4.23 (Error of the trapezoid rule)**, Day 4. $f$ twice differentiable on an open interval containing $[a,b]$ with $f''$ continuous: $I-T_n=-\dfrac{(b-a)h^2}{12}f''(c)$ for some $c\in[a,b]$. If $f''\ge0$ then $T_n\ge I$. *Use:* choose $n$; predict the sign.
- **Proposition 4.24 (Error of the midpoint and left-rectangle rules)**, Day 4. Same hypothesis: $I-M_n=\dfrac{(b-a)h^2}{24}f''(c)$ and $\lvert I-L_n\rvert\le\dfrac{(b-a)h}2\max\lvert f'\rvert$. *Use:* compare rules.
- **Theorem 4.25 (Error of Simpson's rule)**, Day 4. $f$ four times differentiable on an open interval containing $[a,b]$ with $f^{(4)}$ continuous, $n$ even, $M_4=\max_{[a,b]}\lvert f^{(4)}\rvert$. (i), proved: $\lvert I-S_n\rvert\le\dfrac{(b-a)h^4}{45}M_4$. (ii), stated without proof: $I-S_n=-\dfrac{(b-a)h^4}{180}f^{(4)}(c)$. *Use:* fourth-order accuracy.
- **Proposition 4.26 (Reading the order from two runs)**, Day 4. If $E(h)/h^p\to C\neq0$ with $p>0$, then $E(h)/E(h/2)\to2^p$. *Use:* test a code without knowing the constant.
- **Proposition 4.29 (Spacing of floating-point numbers)**, Day 5. In $[2^e,2^{e+1})$ the numbers are $\epsilon\,2^e$ apart; near $x$ the spacing $s$ satisfies $u\lvert x\rvert<s\le\epsilon\lvert x\rvert$. *Use:* see when a small addend is lost.
- **Proposition 4.30 (Fractions with a finite binary expansion)**, Day 5. $m/n$ in lowest terms has a finite binary expansion if and only if $n$ is a power of $2$. *Use:* $0.1$ is not stored exactly.
- **Theorem 4.32 (Relative rounding error)**, Day 5. For $2^{e_{\min}}\le\lvert x\rvert\le x_{\max}$: $\mathrm{fl}(x)=x(1+\delta)$ with $\lvert\delta\rvert\le u$. *Use:* model storage.
- **Corollary 4.34 (Standard model of floating-point arithmetic)**, Day 5. With correctly rounded arithmetic, $\mathrm{fl}(a\circ b)=(a\circ b)(1+\delta)$, $\lvert\delta\rvert\le u$, when $a\circ b$ is in that range. *Use:* model each operation.
- **Theorem 4.35 (Relative error of a difference)**, Day 5. $a\neq b$, each known with relative error at most $\eta$: the relative error of $a-b$ is at most $\eta\,(\lvert a\rvert+\lvert b\rvert)/\lvert a-b\rvert$. If only $b$ carries an error, the factor is $\lvert b\rvert/\lvert a-b\rvert$. *Use:* detect cancellation.
- **Theorem 4.36 (Error of a computed forward difference)**, Day 5. $h>0$, $f$ twice differentiable on an open interval containing $[x,x+h]$, $\lvert f''\rvert\le M_2$ on $[x,x+h]$, values of $f$ known to within $\rho$: the error is at most $\dfrac{M_2h}2+\dfrac{2\rho}h$, smallest at $h^*=2\sqrt{\rho/M_2}$, where it is $2\sqrt{M_2\rho}$. *Use:* choose a step.
- **Proposition 4.37 (Range of a floating-point system)**, Day 5. $x_{\max}=(2-\epsilon)\,2^{e_{\max}}$ and $x_{\min}=2^{e_{\min}}$. *Use:* predict overflow and underflow.

## Formulas and identities

**Derivatives used this week.** $(x^p)'=px^{p-1}$, $(e^x)'=e^x$, $(\ln x)'=1/x$, $(\sin x)'=\cos x$, $(\cos x)'=-\sin x$, $(\tanh x)'=1-\tanh^2x$.

**Approximation.**
$$f(a+h)\approx f(a)+f'(a)h+\tfrac12f''(a)h^2,\qquad T_n(x)=\sum_{k=0}^{n}\frac{f^{(k)}(a)}{k!}(x-a)^k.$$

**Series, for every real $x$.**
$$e^x=\sum_{k=0}^{\infty}\frac{x^k}{k!},\qquad\sin x=\sum_{k=0}^{\infty}\frac{(-1)^kx^{2k+1}}{(2k+1)!},\qquad\cos x=\sum_{k=0}^{\infty}\frac{(-1)^kx^{2k}}{(2k)!},\qquad e^{ix}=\cos x+i\sin x.$$
The series $\ln(1+x)=x-\dfrac{x^2}2+\dfrac{x^3}3-\cdots$ is for $x$ near $0$; it diverges for $\lvert x\rvert>1$.

**Remainder.**
$$R_n(x)=\int_a^x\frac{f^{(n+1)}(t)}{n!}(x-t)^n\,dt=\frac{f^{(n+1)}(c)}{(n+1)!}(x-a)^{n+1},\qquad\lvert R_n(x)\rvert\le\frac{M\lvert x-a\rvert^{n+1}}{(n+1)!}.$$

**Quadrature**, with $h=(b-a)/n$:
$$L_n=h\sum_{i=0}^{n-1}f_i,\qquad M_n=h\sum_{i=0}^{n-1}f\bigl(x_i+\tfrac h2\bigr),\qquad T_n=h\Bigl(\tfrac12f_0+f_1+\cdots+f_{n-1}+\tfrac12f_n\Bigr),$$
$$S_n=\frac h3\bigl(f_0+4f_1+2f_2+4f_3+\cdots+4f_{n-1}+f_n\bigr).$$
The rules are linked by
$$T_{2n}=\tfrac12(T_n+M_n),\qquad S_{2n}=\tfrac13(T_n+2M_n)=\tfrac13(4T_{2n}-T_n),\qquad p\approx\log_2\frac{E(h)}{E(h/2)}.$$

**Floating point.**
$$\mathrm{fl}(x)=x(1+\delta),\quad\lvert\delta\rvert\le u,\qquad\kappa=\frac{\lvert a\rvert+\lvert b\rvert}{\lvert a-b\rvert},\qquad x_{\max}=(2-\epsilon)\,2^{e_{\max}},\qquad x_{\min}=2^{e_{\min}}.$$

| format | $p$ | $u$ | largest number | smallest positive normalised |
|---|---|---|---|---|
| half | 11 | $4.88\times10^{-4}$ | $65504$ | $6.10\times10^{-5}$ |
| single | 24 | $5.96\times10^{-8}$ | $3.40\times10^{38}$ | $1.18\times10^{-38}$ |
| double | 53 | $1.11\times10^{-16}$ | $1.80\times10^{308}$ | $2.23\times10^{-308}$ |

**Finite differences.** The forward difference has error at most $\tfrac12M_2h+2\rho/h$. The central difference $(f(x+h)-f(x-h))/(2h)$ has error at most $\tfrac16M_3h^2+\rho/h$ (Day 5, problem C1). For functions of moderate size in double precision the best forward step is about $10^{-8}$. You will see this written as $\sqrt u\approx1.1\times10^{-8}$ and as $\sqrt\epsilon\approx1.5\times10^{-8}$: the two differ by the factor $\sqrt2$ and state the same order of magnitude.

**Rewriting to avoid cancellation.**
$$1-\cos x=2\sin^2\frac x2,\qquad\sqrt{x+1}-\sqrt x=\frac1{\sqrt{x+1}+\sqrt x},\qquad\frac{b-d}2=\frac{b^2-d^2}{2(b+d)}.$$

## Common pitfalls

- **Wrong:** "$f(a+h)\approx f(a)+f'(a)\,x$." **Right:** the step is $h=x-a$, the distance from the base point (Definition 4.2).
- **Wrong:** "the coefficient of $x^k$ is $f^{(k)}(0)$." **Right:** it is $f^{(k)}(0)/k!$ (Proposition 4.8).
- **Wrong:** "a function with a Taylor series equals that series everywhere." **Right:** $\ln(1+x)$ has a series that diverges for $\lvert x\rvert>1$; convergence to the function needs the remainder to tend to $0$ (Definition 4.7).
- **Wrong:** "$M$ is $\lvert f^{(n+1)}(a)\rvert$." **Right:** $M$ must bound the derivative at every point between $a$ and $x$ (Corollary 4.16).
- **Wrong:** "the Lagrange bound is the error." **Right:** it is a guarantee; the actual error can be much smaller.
- **Wrong:** "$T_n$ always means a Taylor polynomial." **Right:** on Day 4 and on this sheet's quadrature lines it is the trapezoid rule; read the context.
- **Wrong:** "Simpson's rule works with any number of panels." **Right:** $n$ must be even, since each parabola covers two panels (Definition 4.21).
- **Wrong:** "$\epsilon$ is the largest relative rounding error." **Right:** that is $u=\epsilon/2$ in this course; other sources use the name differently (Definition 4.28).
- **Wrong:** "if both numbers are accurate to $u$, so is their difference." **Right:** the relative error can be multiplied by $\kappa$, which is huge for nearly equal numbers (Theorem 4.35).
- **Wrong:** "the smaller $h$, the better the finite difference." **Right:** below the best step the rounding term $2\rho/h$ dominates (Theorem 4.36).
- **Wrong:** "a number exactly halfway between two neighbours rounds up." **Right:** it goes to the neighbour whose last bit is $0$: in double precision $1+3u$ rounds up to $1+2\epsilon$, while in the toy system $1.125$ rounds down to $1$ (Definition 4.31).
