# Week 7 reference sheet

This sheet collects the notation, definitions, results and formulas of Week 7 in one place, with the numbering used in the day pages. It adds no new mathematics: every item is taught in the lesson named next to it, and proved there unless the entry says otherwise.

## Notation

| Symbol | Meaning | First used |
|---|---|---|
| $x(t)$, $x'$, $x''$ | Unknown function of time and its derivatives | Day 1 |
| $x_0$, $v_0$ | Initial value and initial velocity | Day 1 |
| $x^*$ | Equilibrium of $x'=f(x)$, or fixed point of a recurrence | Days 1 and 4 |
| $r$, $r_1$, $r_2$ | Characteristic roots | Day 1 |
| $\alpha\pm i\beta$ | A complex pair: growth rate $\alpha$, angular frequency $\beta$ | Day 1 |
| $u=(x,v)^\top$, $M$ | State vector and companion matrix | Day 1 |
| $\lambda_i$, $v_i$, $c_i$ | Eigenvalues, eigenvectors and the coefficients of the start | Day 2 |
| $\tau$, $\Delta$ | Trace and determinant of a $2\times2$ matrix | Day 2 |
| $e^{At}$ | Matrix exponential | Day 3 |
| $S$, $\Lambda$, $N$ | Eigenvector matrix, diagonal matrix of eigenvalues, nilpotent matrix | Day 3 |
| $\lVert M\rVert_F$ | Frobenius norm | Day 3 |
| $x_k$, $A^k$ | State after $k$ steps and matrix power | Day 4 |
| $h$, $t_n=nh$, $x_n$ | Step size, time levels and computed values | Day 5 |
| $\Phi_h(y)$ | One step of size $h$ of a method, started at $y$ | Day 5 |
| $z=h\lambda$, $R(z)$ | Scaled rate and amplification factor | Day 5 |

## Definitions

- **Definition 7.1 (Ordinary differential equation, initial-value problem)**, Day 1: an equation relating $x(t)$ to its derivatives; its order is that of the highest derivative. An initial-value problem fixes $x(0)$, and also $x'(0)$ for order two. It is autonomous when $t$ appears only through $x$ and its derivatives.
- **Definition 7.4 (Time constant, halving time, doubling time)**, Day 1: for $x'=ax$ with real $a\neq0$ and $x_0\neq0$: time constant $1/\lvert a\rvert$; halving time $\ln2/\lvert a\rvert$ if $a < 0$; doubling time $\ln2/a$ if $a > 0$.
- **Definition 7.6 (Equilibrium, stable, unstable)**, Day 1: $x^*$ with $f(x^*)=0$. Stable: for every $r > 0$ there is $\delta > 0$ such that each solution starting within $\delta$ exists for all $t\ge0$, stays within $r$ and tends to $x^*$. Unstable: some fixed distance is reached by solutions starting as close to $x^*$ as you like.
- **Definition 7.9 (Characteristic equation, damping)**, Day 1: for real $b,c$, the equation $r^2+br+c=0$. When $b,c > 0$: overdamped if $b^2 > 4c$, critically damped if $b^2=4c$, underdamped if $b^2 < 4c$.
- **Definition 7.11 (State form, companion matrix)**, Day 1: $u=(x,x')^\top$ and $u'=Mu$ with $M=\begin{pmatrix}0&1\\-c&-b\end{pmatrix}$.
- **Definition 7.13 (Linear system, stable system)**, Day 2: $x'=Ax$ with $A$ of size $n\times n$. Stable if every solution tends to $0$.
- **Definition 7.15 (Node, saddle)**, Day 2: real $2\times2$ $A$ with real eigenvalues. Node: both nonzero with the same sign. Saddle: opposite signs.
- **Definition 7.17 (Spiral, centre)**, Day 2: eigenvalues $\alpha\pm i\beta$ with $\beta\neq0$. Spiral if $\alpha\neq0$, centre if $\alpha=0$.
- **Definition 7.22 (Matrix exponential)**, Day 3: $e^{At}=\sum_{k=0}^{\infty}t^kA^k/k!$, taken entry by entry.
- **Definition 7.28 (Defective matrix, nilpotent matrix)**, Day 3: defective means not diagonalisable; $N$ is nilpotent if $N^m=0$ for some positive integer $m$.
- **Definition 7.32 (Linear difference equation, stability)**, Day 4: $x_{k+1}=Ax_k$ from $x_0$. Stable if every orbit tends to $0$.
- **Definition 7.37 (Affine recurrence, fixed point)**, Day 4: $x_{k+1}=Ax_k+b$; a fixed point satisfies $x^*=Ax^*+b$.
- **Definition 7.40 (Euler's method)**, Day 5: $x_{n+1}=x_n+hf(x_n)$.
- **Definition 7.41 (Improved Euler and classical Runge-Kutta)**, Day 5: Heun (RK2) predicts $\tilde x=x_n+hf(x_n)$ and takes $x_{n+1}=x_n+\tfrac h2\bigl(f(x_n)+f(\tilde x)\bigr)$. RK4 uses $k_1=f(x_n)$, $k_2=f(x_n+\tfrac h2k_1)$, $k_3=f(x_n+\tfrac h2k_2)$, $k_4=f(x_n+hk_3)$ and $x_{n+1}=x_n+\tfrac h6(k_1+2k_2+2k_3+k_4)$.
- **Definition 7.42 (Local error, global error, order)**, Day 5: local error $x(t+h)-\Phi_h(x(t))$; global error $x(t_n)-x_n$; order $p$ if, for smooth $f$, the global error at a fixed time is at most a constant times $h^p$ for small $h$.
- **Definition 7.46 (Amplification factor, stable step)**, Day 5: on $x'=\lambda x$ a method gives $x_{n+1}=R(h\lambda)x_n$. The step is stable if $x_n\to0$ for every $x_0$.

## Results

- **Theorem 7.2 (Existence and uniqueness for $x'=f(x)$)**, Day 1 (stated without proof). $f'$ continuous on an open interval $J$, $x_0\in J$: a solution exists on some interval about $0$, two solutions agree where both are defined, and a solution staying in a closed bounded interval inside $J$ continues to all $t\ge0$. *Use:* solutions cannot cross an equilibrium.
- **Theorem 7.3 (The equation $x'=ax$)**, Day 1. $a$, $x_0$ real or complex: the only solution is $x_0e^{at}$, for all $t$. *Use:* every linear solution comes from this one.
- **Corollary 7.5 (A constant push)**, Day 1. Real $a\neq0$, $b$: the only solution of $x'=ax+b$ is $x^*+(x_0-x^*)e^{at}$ with $x^*=-b/a$. *Use:* approach to a set value.
- **Proposition 7.7 (Solutions of $x'=f(x)$ move one way)**, Day 1. $f$ as in Theorem 7.2: a non-constant solution never equals an equilibrium and is strictly monotone; if it stays in a closed bounded interval inside $J$ for $t\ge0$, it tends to an equilibrium. *Use:* the phase line.
- **Theorem 7.8 (The slope test)**, Day 1. $f'$ continuous, $f(x^*)=0$: $f'(x^*) < 0$ gives stable, $f'(x^*) > 0$ gives unstable. *Use:* classify without solving.
- **Theorem 7.10 (Solutions of the second-order equation)**, Day 1. Real $b,c,x_0,v_0$: exactly one solution. Real different roots: $C_1e^{r_1t}+C_2e^{r_2t}$. Repeated root: $(C_1+C_2t)e^{rt}$. Roots $\alpha\pm i\beta$: $e^{\alpha t}(C_1\cos\beta t+C_2\sin\beta t)$. *Use:* solve damped motion.
- **Proposition 7.12 (Companion matrix)**, Day 1. $x$ solves the equation exactly when $u=(x,x')^\top$ solves $u'=Mu$; $\det(M-\lambda I)=\lambda^2+b\lambda+c$; eigenvectors are multiples of $(1,\lambda)^\top$. *Use:* one method for all orders.
- **Theorem 7.14 (Solution by eigenvectors)**, Day 2. $n$ independent eigenvectors: the only solution of $x'=Ax$, $x(0)=x_0$, is $\sum c_ie^{\lambda_it}v_i$ with $\sum c_iv_i=x_0$. *Use:* uncouples the system.
- **Proposition 7.16 (Real solutions from complex ones)**, Day 2. $A$ real: real and imaginary parts of a complex solution are solutions. For $2\times2$ with eigenvector $a+ib$ for $\alpha+i\beta$, $\beta\neq0$: $a,b$ are independent and every real solution is $c_1u+c_2w$, $u=e^{\alpha t}(\cos\beta t\,a-\sin\beta t\,b)$, $w=e^{\alpha t}(\sin\beta t\,a+\cos\beta t\,b)$. *Use:* real answers for oscillating systems.
- **Proposition 7.18 (A repeated eigenvalue)**, Day 2. $2\times2$ with both eigenvalues $\lambda$: $(A-\lambda I)^2=0$ and the only solution is $e^{\lambda t}\bigl(x_0+t(A-\lambda I)x_0\bigr)$. *Use:* the case with a missing eigenvector.
- **Theorem 7.19 (Eigenvalue test for two equations)**, Day 2. Real $2\times2$: stable if and only if both eigenvalues have negative real part.
- **Theorem 7.20 (Trace-determinant test)**, Day 2. Real $2\times2$: stable if and only if $\tau < 0$ and $\Delta > 0$. *Use:* no eigenvalues needed.
- **Proposition 7.21 (Reading the type from trace and determinant)**, Day 2. $\Delta < 0$: saddle. $\Delta > 0$, $\tau^2\ge4\Delta$: node. $\tau^2 < 4\Delta$: spiral, or centre if $\tau=0$. $\Delta=0$: a zero eigenvalue, not stable. The sign of $\tau$ separates stable from unstable nodes and spirals.
- **Proposition 7.23 (The series converges)**, Day 3. Every entry of the series of $e^{At}$ converges absolutely.
- **Theorem 7.24 (Derivative of the exponential)**, Day 3. $e^{A\cdot0}=I$ and $\tfrac{d}{dt}e^{At}=Ae^{At}=e^{At}A$.
- **Theorem 7.25 (The solution of $u'=Au$)**, Day 3. The only solution with $u(0)=u_0$ is $e^{At}u_0$.
- **Corollary 7.26 (Rules for $e^{At}$)**, Day 3. Inverse $e^{-At}$; $e^{A(s+t)}=e^{As}e^{At}$; $e^{(A+B)t}=e^{At}e^{Bt}$ if $AB=BA$.
- **Theorem 7.27 (Exponential of a diagonalisable matrix)**, Day 3. $A=S\Lambda S^{-1}$: $e^{At}=Se^{\Lambda t}S^{-1}$ with $e^{\Lambda t}=\operatorname{diag}(e^{\lambda_it})$.
- **Proposition 7.29 (Exponential with a nilpotent part)**, Day 3. $N^m=0$: the series of $e^{Nt}$ ends at the power $m-1$. $A=\lambda I+N$: $e^{At}=e^{\lambda t}e^{Nt}$. *Use:* defective matrices.
- **Theorem 7.30 (Stability of $u'=Au$)**, Day 3. $A$ real. (i) Stable implies every $\operatorname{Re}\lambda < 0$. (ii) The converse holds if $A$ is diagonalisable or $2\times2$. (iii) It holds for every square matrix (stated without proof).
- **Proposition 7.31 (The slowest mode dominates)**, Day 3. $A$ diagonalisable, $\lambda_1$ real and above every other real part: $e^{-\lambda_1t}u(t)\to c_1v_1$.
- **Theorem 7.33 (Solution by powers and eigenvectors)**, Day 4. $x_k=A^kx_0$; with independent eigenvectors, $x_k=\sum c_i\lambda_i^kv_i$.
- **Theorem 7.34 (Stability of $x_{k+1}=Ax_k$)**, Day 4. $A$ real. (i) Stable implies every $\lvert\lambda\rvert < 1$. (ii) The converse holds if $A$ is diagonalisable or $2\times2$. (iii) It holds for every square matrix (stated without proof).
- **Proposition 7.35 (Second-order recurrence)**, Day 4. $x_{k+1}=px_k+qx_{k-1}$, $q\neq0$: matrix $\begin{pmatrix}p&q\\1&0\end{pmatrix}$, equation $r^2-pr-q=0$; solutions $C_1r_1^k+C_2r_2^k$, or $(C_1+C_2k)r^k$ for a repeated root.
- **Proposition 7.36 (Long-run ratio)**, Day 4. Real roots with $\lvert r_1\rvert > \lvert r_2\rvert$ and $C_1\neq0$: $x_{k+1}/x_k\to r_1$.
- **Theorem 7.38 (Affine recurrence)**, Day 4. If $1$ is not an eigenvalue: one fixed point $(I-A)^{-1}b$; $x_k=x^*+A^k(x_0-x^*)$; convergence from every start exactly when $x_{k+1}=Ax_k$ is stable.
- **Proposition 7.39 (Sampling)**, Day 4. $h > 0$: the samples $u(kh)$ of $u'=Au$ obey $x_{k+1}=e^{Ah}x_k$; an eigenvalue $\lambda$ becomes $e^{\lambda h}$, of size $e^{h\operatorname{Re}\lambda}$.
- **Proposition 7.43 (Local errors of Euler and Heun)**, Day 5. Scalar $x'=f(x)$, $f$ twice continuously differentiable, $[t,t+h]$ inside $[0,T]$: Euler's local error is $\tfrac12h^2x''(c)$; with $f'$, $f''$ bounded, Heun's is at most $Ch^3$.
- **Theorem 7.44 (From local error to global error)**, Day 5. If for $0 < h\le h_0$ the step satisfies $\lvert\Phi_h(y)-\Phi_h(z)\rvert\le(1+hK)\lvert y-z\rvert$ for all $y,z$, with $K > 0$, the local error is at most $Ch^{p+1}$ and $x_0=x(0)$, then for $t_n\le T$ the global error is at most $\dfrac{Ch^p}{K}\bigl(e^{Kt_n}-1\bigr)$.
- **Corollary 7.45 (Orders of Euler, Heun and RK4)**, Day 5. (i) $\lvert f'\rvert\le L$, $L > 0$, $\lvert x''\rvert\le M$ on $[0,T]$: Euler's error is at most $\dfrac{Mh}{2L}(e^{Lt_n}-1)$. (ii) Under Proposition 7.43(ii), Heun has order $2$. (iii) For smooth $f$, RK4 has local error of size $h^5$ and order $4$ (stated without proof).
- **Proposition 7.47 (The three factors)**, Day 5. Euler $1+z$; Heun $1+z+\tfrac12z^2$; RK4 $1+z+\tfrac12z^2+\tfrac16z^3+\tfrac1{24}z^4$.
- **Theorem 7.48 (Stability of the step)**, Day 5. Stable exactly when $\lvert R(h\lambda)\rvert < 1$. Euler with $\lambda=\alpha+i\beta$: exactly when $\alpha < 0$ and $h < -2\alpha/(\alpha^2+\beta^2)$. For $x'=Ax$ with $A$ real and diagonalisable, every eigenvalue must pass.
- **Proposition 7.49 (Euler on a rotation)**, Day 5. $x'=\omega Jx$ with $\omega\neq0$ and $J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$: exact lengths are constant, and Euler multiplies the length by $\sqrt{1+h^2\omega^2}$ at every step.

## Formulas and identities

**The two tests.**

| | $x'=Ax$ | $x_{k+1}=Ax_k$ |
|---|---|---|
| Solution | $e^{At}x_0$ | $A^kx_0$ |
| Mode of an eigenpair | $e^{\lambda t}v$ | $\lambda^kv$ |
| Stable when every eigenvalue has | $\operatorname{Re}\lambda < 0$ | $\lvert\lambda\rvert < 1$ |

**Trace and determinant.**
$$\lambda=\frac{\tau\pm\sqrt{\tau^2-4\Delta}}{2},\qquad\lambda_1+\lambda_2=\tau,\qquad\lambda_1\lambda_2=\Delta.$$

**Exponentials of special matrices.**
$$e^{\operatorname{diag}(a,b)\,t}=\operatorname{diag}(e^{at},e^{bt}),\qquad e^{Nt}=I+Nt\ \ (N^2=0),\qquad \exp\left(t\begin{pmatrix}\alpha&-\beta\\\beta&\alpha\end{pmatrix}\right)=e^{\alpha t}\begin{pmatrix}\cos\beta t&-\sin\beta t\\\sin\beta t&\cos\beta t\end{pmatrix}.$$

**Recurrences.**
$$x_k=a^kx_0,\qquad x_k=x^*+a^k(x_0-x^*)\ \text{ with }x^*=\frac{b}{1-a}\ \text{ for }x_{k+1}=ax_k+b,\ a\neq1.$$

**Stable steps for real $\lambda < 0$.** Euler and Heun: $0 < h < 2/\lvert\lambda\rvert$. RK4: up to about $2.785/\lvert\lambda\rvert$.

**From a second-order equation.** $x''+bx'+cx=0$ has $\tau=-b$ and $\Delta=c$, so it is stable exactly when $b > 0$ and $c > 0$.

## Common pitfalls

- **Wrong:** "$f(x^*)=0$ and $f$ changes sign, so $x^*$ is stable." **Right:** the direction of the change matters: $f' < 0$ is stable, $f' > 0$ unstable (Theorem 7.8).
- **Wrong:** "if $f'(x^*)=0$ the equilibrium is stable." **Right:** the test is silent: $x'=-x^3$ and $x'=x^3$ differ (Theorem 7.8 does not apply).
- **Wrong:** "a repeated root gives $Ae^{rt}+Be^{rt}$." **Right:** $(A+Bt)e^{rt}$ (Theorem 7.10).
- **Wrong:** "$\tau < 0$, so the system is stable." **Right:** also $\Delta > 0$ (Theorem 7.20).
- **Wrong:** "a centre is stable." **Right:** its solutions stay bounded but do not tend to $0$ (Definition 7.13).
- **Wrong:** "$e^{At}$ has entries $e^{a_{ij}t}$." **Right:** only the diagonal of a diagonal matrix behaves so; at $t=0$ you must get $I$ (Definition 7.22).
- **Wrong:** "$e^{(A+B)t}=e^{At}e^{Bt}$." **Right:** this needs $AB=BA$ (Corollary 7.26).
- **Wrong:** "negative eigenvalues make $x_{k+1}=Ax_k$ stable." **Right:** the sizes must be below $1$ (Theorem 7.34).
- **Wrong:** "every entry of $A$ is below $1$, so the powers die." **Right:** the eigenvalues decide (Theorem 7.34).
- **Wrong:** "Euler is stable for $h < 1/\lvert\lambda\rvert$ only." **Right:** $h < 2/\lvert\lambda\rvert$; above $1/\lvert\lambda\rvert$ the values alternate while decaying (Theorem 7.48).
- **Wrong:** "a stable step is an accurate step." **Right:** check the error separately (Definition 7.42).
- **Wrong:** "a smaller step makes Euler stable on a rotation." **Right:** no step does (Proposition 7.49).
