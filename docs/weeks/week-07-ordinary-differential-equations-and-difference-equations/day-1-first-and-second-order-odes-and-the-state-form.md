# Day 1: First- and Second-Order ODEs and the State Form

**Today's question.** A quantity changes at a rate that depends on its own value or on its own motion: how do you find where it goes, and how do you turn any such equation into the single form $x'=Ax$ that the rest of the week uses?

**By the end of today you can:**

- solve $x'=ax$ with an initial value, and read off a doubling time, a halving time or a time constant from $a$;
- find the equilibria of $x'=f(x)$ and decide the stability of each from the sign of $f'$ there, with a reason;
- solve $x''+bx'+cx=0$ from the characteristic equation in all three cases (two real roots, a repeated root, a complex pair) and describe the motion;
- rewrite a second-order equation as a first-order system for $(x,v)$ and show that the eigenvalues of the system matrix are the characteristic roots.

**You need.** The exponential and the natural logarithm (Week 1, Day 1). Euler's formula $e^{i\theta}=\cos\theta+i\sin\theta$ and the roots of a quadratic (Week 1, Day 5). The derivative of $e^{at}$ and the chain and product rules (Week 4, Day 1), and the mean value theorem, which is the simplest case of Taylor's theorem (Week 4, Day 3). Eigenvalues as roots of $\det(A-\lambda I)=0$ (Week 3, Day 4).

## Study notes

### 1. What an ordinary differential equation is

> **Definition 7.1 (Ordinary differential equation, initial-value problem).** An ordinary differential equation (ODE) relates an unknown function $x(t)$ of one variable to its derivatives. Its *order* is the order of the highest derivative in it. A *solution* on an interval of times is a function that has these derivatives and satisfies the equation at every $t$ of the interval. An *initial-value problem* also fixes the start: $x(0)=x_0$ for order one, and $x(0)=x_0$, $x'(0)=v_0$ for order two. The ODE is *autonomous* when $t$ appears only through $x$ and its derivatives.

This day treats first order, $x'=f(x)$, and second order, $x''+bx'+cx=0$. Both are autonomous: the rule for change depends only on the current state. That is the model for anything that updates itself.

Is there a solution, and only one? For the equations of this week the answer is yes.

> **Theorem 7.2 (Existence and uniqueness for $x'=f(x)$).** Let $f$ have a continuous derivative on an open interval $J$, and let $x_0\in J$. The problem $x'=f(x)$, $x(0)=x_0$, has a solution on some interval of times around $0$, and two solutions of it agree wherever both are defined. A solution that stays in a closed bounded interval inside $J$ for as long as it exists can be continued to all $t\ge0$.

This theorem is stated without proof. The proof belongs to a first course on differential equations and is not in this week's resources. For the linear equations of this week you prove existence and uniqueness yourself (Theorem 7.3 today, Theorem 7.25 on Day 3).

### 2. The first-order linear equation $x'=ax$

Guess a function whose derivative is a constant multiple of itself: $x=Ce^{at}$ works, and $x(0)=x_0$ fixes $C=x_0$. The case of a complex $a=\alpha+i\beta$ is needed below, where $e^{at}=e^{\alpha t}(\cos\beta t+i\sin\beta t)$ and a complex function is differentiated part by part.

> **Theorem 7.3 (The equation $x'=ax$).** Let $a$ and $x_0$ be real or complex numbers. The problem $x'=ax$, $x(0)=x_0$, has exactly one solution, $x(t)=x_0e^{at}$, and it is defined for all $t$.

*Proof.* For real $a$ the chain rule gives $(e^{at})'=ae^{at}$. For $a=\alpha+i\beta$ the product rule gives
$$\bigl(e^{at}\bigr)'=e^{\alpha t}\bigl[\alpha\cos\beta t-\beta\sin\beta t+i(\alpha\sin\beta t+\beta\cos\beta t)\bigr]=(\alpha+i\beta)\,e^{at}.$$
So $x_0e^{at}$ solves the problem. For uniqueness, let $x$ be any solution and put $y=x\,e^{-at}$. Then $y'=x'e^{-at}-ax\,e^{-at}=(x'-ax)\,e^{-at}=0$, so $y$ is constant, $y(t)=y(0)=x_0$, and therefore $x=x_0e^{at}$. $\square$

For real $a$ and $x_0\neq0$ the sign of $a$ decides everything: for $a<0$ the solution decays to $0$, for $a>0$ it grows without bound, and for $a=0$ it stays put.

> **Definition 7.4 (Time constant, halving time, doubling time).** For $x'=ax$ with real $a\neq0$ and $x_0\neq0$, the *time constant* is $1/\lvert a\rvert$, the time in which $\lvert x\rvert$ changes by a factor $e$. If $a<0$, the *halving time* $\ln2/\lvert a\rvert$ is the time in which $\lvert x\rvert$ halves. If $a>0$, the *doubling time* $\ln2/a$ is the time in which $\lvert x\rvert$ doubles.

The formulas follow from $x(t+T)=e^{aT}x(t)$: solve $e^{aT}=\tfrac12$ or $e^{aT}=2$. The answer does not depend on the time $t$ at which you start the clock.

**Worked example 1.** Solve $x'=-0.5\,x$, $x(0)=8$. Here $a=-0.5$, so $x=8e^{-0.5t}$. The time constant is $2$ and the halving time is $\dfrac{\ln2}{0.5}=2\ln2\approx1.386$. Check: $8e^{-0.5\cdot1.386}=8\cdot\tfrac12=4$. For growth, $x'=0.4x$ doubles every $\dfrac{\ln2}{0.4}\approx1.733$ time units.

> **Corollary 7.5 (A constant push).** Let $a\neq0$ and $b$ be real, and put $x^*=-b/a$. The only solution of $x'=ax+b$, $x(0)=x_0$, is
>
> $$x(t)=x^*+(x_0-x^*)\,e^{at}.$$

*Proof.* Put $y=x-x^*$. Since $ax^*+b=0$, $y'=x'=a(y+x^*)+b=ay$. Theorem 7.3 gives the only such $y$, namely $(x_0-x^*)e^{at}$. $\square$

**Worked example 2.** Solve $x'=-2x+6$, $x(0)=0$. The state stops changing at $x^*=3$, so $x=3+(0-3)e^{-2t}=3\,(1-e^{-2t})$. Check by differentiating: $x'=6e^{-2t}$, and $-2x+6=-6+6e^{-2t}+6=6e^{-2t}$. The value climbs to $3$ and the gap closes at rate $2$.

### 3. Autonomous equations $x'=f(x)$ and the sign of the slope

Most equations have no convenient closed form, yet their long-run behaviour can be read from the graph of $f$.

> **Definition 7.6 (Equilibrium, stable, unstable).** A number $x^*$ with $f(x^*)=0$ is an *equilibrium* of $x'=f(x)$, and the constant $x(t)=x^*$ is then a solution. It is *stable* if for every $r>0$ there is $\delta>0$ such that each solution with $\lvert x(0)-x^*\rvert<\delta$ exists for all $t\ge0$, keeps $\lvert x(t)-x^*\rvert < r$, and tends to $x^*$. It is *unstable* if there is a fixed $r>0$ such that some solutions starting as close to $x^*$ as you like reach the distance $r$ from $x^*$.

In short, after a small disturbance a stable equilibrium pulls you back. (Many books call this *asymptotically* stable.)

> **Proposition 7.7 (Solutions of $x'=f(x)$ move one way).** Let $f$ be as in Theorem 7.2 and let $x(t)$ be a solution that is not constant. Then $x(t)$ never equals an equilibrium, and $x$ is either strictly increasing or strictly decreasing. If moreover $x$ stays in a closed bounded interval inside $J$ for all $t\ge0$, it tends to an equilibrium.

*Proof.* If $x(t_1)=x^*$ with $f(x^*)=0$, then $x$ and the constant $x^*$ are two solutions with the same value at time $t_1$, so by Theorem 7.2 they are equal, which is excluded. Hence $f(x(t))\neq0$. A continuous function that is never zero keeps one sign (intermediate value theorem), so $x'=f(x)$ keeps one sign. A monotone bounded function has a limit $L$ (a property of the real numbers, used without proof), and then $x'(t)\to f(L)$. If $f(L)\neq0$, $x'$ would stay away from $0$ and $x$ would pass every bound. So $f(L)=0$. $\square$

> **Theorem 7.8 (The slope test).** Let $f$ have a continuous derivative on an open interval $J$, and let $x^*\in J$ be an equilibrium.
>
> (i) If $f'(x^*)<0$, then $x^*$ is stable.
>
> (ii) If $f'(x^*)>0$, then $x^*$ is unstable.

*Proof.* Write $y=x-x^*$. By the mean value theorem $f(x)=f(x)-f(x^*)=f'(c)\,y$ for some $c$ between $x^*$ and $x$, so
$$(y^2)'=2y\,f(x)=2f'(c)\,y^2.$$
(i) Since $f'$ is continuous, there are $r_0>0$ and $m>0$ with $f'\le-m$ on $[x^*-r_0,x^*+r_0]$. While $\lvert y\rvert\le r_0$ we have $(y^2)'\le-2my^2$, so $(y^2e^{2mt})'\le0$ and $\lvert y(t)\rvert\le\lvert y(0)\rvert\,e^{-mt}$. A solution with $\lvert y(0)\rvert < r_0$ therefore never reaches the distance $r_0$. By Theorem 7.2 it exists for all $t\ge0$, and the bound shows that it stays near $x^*$ and tends to it.

(ii) Now take $f'\ge m>0$ on $[x^*-r_0,x^*+r_0]$. While $\lvert y\rvert\le r_0$ the same steps give $\lvert y(t)\rvert\ge\lvert y(0)\rvert\,e^{mt}$. If $y(0)\neq0$, the right side passes $r_0$ in finite time, so the solution cannot stay within $r_0$, however close it started. $\square$

The proof shows the meaning of the number $f'(x^*)$: near $x^*$ the disturbance obeys $y'\approx f'(x^*)\,y$, the equation of Section 2, so $f'(x^*)$ is its growth rate. The test is local, and when $f'(x^*)=0$ it says nothing: $x'=-x^3$ and $x'=x^3$ both have $f'(0)=0$, yet $0$ is stable for the first and unstable for the second. In that case look at the sign of $f$ on each side.

**Worked example 3.** Take $x'=x(2-x)(x+1)=-x^3+x^2+2x$. The equilibria are the roots of $f$: $-1$, $0$ and $2$. The slope is $f'(x)=-3x^2+2x+2$, so
$$f'(-1)=-3,\qquad f'(0)=2,\qquad f'(2)=-6.$$
Hence $-1$ and $2$ are stable and $0$ is unstable. Check the signs: for $0 < x<2$ we have $f>0$, so $x$ rises to $2$; for $x>2$, $f<0$, so $x$ falls to $2$; for $-1 < x<0$, $f<0$, so $x$ falls to $-1$; for $x<-1$, $f>0$, so $x$ rises to $-1$. The unstable point $0$ is a dividing line: a start just above it goes to $2$, a start just below it to $-1$. Figure 7.1 shows the sign of $f$ with arrows (left) and solution curves computed numerically (right).

![Left: the graph of f(x)=x(2-x)(x+1) with its three zeros marked and arrows showing the direction of motion between them. Right: solution curves of x'=f(x) that approach the levels minus one and two and leave the level zero](../../assets/figures/w07/d1-phase-line.svg)

*Figure 7.1. The graph of $f$ summarises $x'=f(x)$. Filled dots are stable equilibria, the open dot is unstable. The curves on the right start at different values and are computed numerically.*

### 4. Second-order equations $x''+bx'+cx=0$

A mass on a spring with friction obeys an equation of this type: $x$ is the displacement, $b$ comes from friction and $c$ from the spring. Try $x=e^{rt}$. Then $x'=re^{rt}$ and $x''=r^2e^{rt}$, and the equation becomes $(r^2+br+c)\,e^{rt}=0$. Since $e^{rt}\neq0$, the guess works exactly when $r^2+br+c=0$.

> **Definition 7.9 (Characteristic equation, damping).** For real $b,c$, the *characteristic equation* of $x''+bx'+cx=0$ is $r^2+br+c=0$, and its roots $r_1,r_2$ are the *characteristic roots*. When $b>0$ and $c>0$ the motion is *overdamped* if $b^2>4c$, *critically damped* if $b^2=4c$, and *underdamped* if $b^2<4c$.

> **Theorem 7.10 (Solutions of the second-order equation).** Let $b,c,x_0,v_0$ be real. The problem $x''+bx'+cx=0$, $x(0)=x_0$, $x'(0)=v_0$, has exactly one solution. With constants $C_1,C_2$ fixed by the two initial values, it is
>
> (i) $x=C_1e^{r_1t}+C_2e^{r_2t}$ if the characteristic roots are real and different;
>
> (ii) $x=(C_1+C_2t)\,e^{rt}$ if the root $r$ is repeated;
>
> (iii) $x=e^{\alpha t}(C_1\cos\beta t+C_2\sin\beta t)$ if the roots are $\alpha\pm i\beta$ with $\beta\neq0$.

*Proof.* Since $r_1+r_2=-b$ and $r_1r_2=c$, the function $w=x'-r_2x$ satisfies $w'-r_1w=x''+bx'+cx$. So $x$ solves the equation with these initial values exactly when $w'=r_1w$ with $w(0)=v_0-r_2x_0$, that is (Theorem 7.3) when $x'-r_2x=w(0)\,e^{r_1t}$, and $x(0)=x_0$. Multiply by $e^{-r_2t}$:
$$\bigl(x\,e^{-r_2t}\bigr)'=w(0)\,e^{(r_1-r_2)t}.$$
Integrating from the start gives one function and only one. If $r_1\neq r_2$, then $x\,e^{-r_2t}$ is a constant plus a multiple of $e^{(r_1-r_2)t}$, so $x$ combines $e^{r_1t}$ and $e^{r_2t}$. If $r_1=r_2=r$, the right side is the constant $w(0)$, so $x\,e^{-rt}=x_0+w(0)\,t$. In case (iii) the solution is real: its complex conjugate solves the same problem with the same real data, so they are equal. The real part of a complex combination of $e^{\alpha t}(\cos\beta t\pm i\sin\beta t)$ is a combination of $e^{\alpha t}\cos\beta t$ and $e^{\alpha t}\sin\beta t$. $\square$

So the repeated root brings the solution $te^{rt}$ out of the integration. In case (iii), $x(0)=C_1$ and $x'(0)=\alpha C_1+\beta C_2$. The factor $e^{\alpha t}$ is an *envelope*; inside it the motion is a sinusoid of angular frequency $\beta$, which repeats its sign pattern every $2\pi/\beta$.

**Worked example 4 (overdamped).** Solve $x''+7x'+10x=0$, $x(0)=1$, $x'(0)=0$. The equation $r^2+7r+10=(r+2)(r+5)=0$ gives $r=-2,-5$. Then $x=C_1e^{-2t}+C_2e^{-5t}$ with $C_1+C_2=1$ and $-2C_1-5C_2=0$, so $C_1=\tfrac53$ and $C_2=-\tfrac23$:
$$x(t)=\tfrac53e^{-2t}-\tfrac23e^{-5t}.$$
Check: $x(0)=1$ and $x'(0)=-\tfrac{10}3+\tfrac{10}3=0$. The slow root $-2$ dominates for large $t$.

**Worked example 5 (underdamped).** Solve $x''+4x'+13x=0$, $x(0)=1$, $x'(0)=0$. The roots are $r=\dfrac{-4\pm\sqrt{16-52}}{2}=-2\pm3i$, so $\alpha=-2$, $\beta=3$. Then $C_1=1$, and $-2+3C_2=0$ gives $C_2=\tfrac23$:
$$x(t)=e^{-2t}\left(\cos3t+\tfrac23\sin3t\right).$$
The motion oscillates with period $\tfrac{2\pi}3\approx2.09$ inside the envelope $\tfrac{\sqrt{13}}3e^{-2t}$, because $C_1\cos\beta t+C_2\sin\beta t$ has amplitude $\sqrt{C_1^2+C_2^2}$. With no friction ($b=0$) and $c=\omega^2>0$ the envelope is flat: $x''+\omega^2x=0$ has solutions $C_1\cos\omega t+C_2\sin\omega t$.

**Worked example 6 (critical damping).** Solve $x''+6x'+9x=0$, $x(0)=1$, $x'(0)=0$. Here $r^2+6r+9=(r+3)^2$, so $r=-3$ twice. Then $C_1=1$ and $x'(0)=C_2-3C_1=0$ gives $C_2=3$, so $x=(1+3t)e^{-3t}$. For a fixed $c>0$, the choice $b=2\sqrt c$ gives the fastest decay rate, $\sqrt c$, of any $b\ge0$. Figure 7.2 compares the three cases.

![Left: three solutions of second-order equations with the same start, one overdamped, one critically damped and one underdamped, with a dotted decaying envelope around the oscillating one. Right: the same three motions drawn as curves in the plane of displacement and velocity](../../assets/figures/w07/d1-second-order.svg)

*Figure 7.2. Three damping cases from $x(0)=1$, $x'(0)=0$. Only the underdamped solution crosses zero. In the $(x,v)$ plane (right) its curve winds into the origin, which previews the spirals of Day 2.*

### 5. The state form

Let $v=x'$. Then $x'=v$ and $v'=x''=-cx-bv$, two first-order equations for the pair $(x,v)$.

> **Definition 7.11 (State form, companion matrix).** For $x''+bx'+cx=0$ the vector $u=(x,v)^\top$ with $v=x'$ is the *state*, and the *state form* is $u'=Mu$ with the *companion matrix*
>
> $$M=\begin{pmatrix}0&1\\-c&-b\end{pmatrix}.$$

> **Proposition 7.12 (Companion matrix).** (i) $x$ solves $x''+bx'+cx=0$ exactly when $u=(x,x')^\top$ solves $u'=Mu$. (ii) $\det(M-\lambda I)=\lambda^2+b\lambda+c$, so the eigenvalues of $M$ are the characteristic roots. (iii) The eigenvectors for $\lambda$ are the nonzero multiples of $(1,\lambda)^\top$, so a repeated root gives only one eigenvector direction.

*Proof.* (i) The first row of $u'=Mu$ says that the second entry of $u$ is the derivative of the first, and the second row is then $x''=-cx-bx'$. (ii) $\det\begin{pmatrix}-\lambda&1\\-c&-b-\lambda\end{pmatrix}=\lambda(\lambda+b)+c$. (iii) The first row of $(M-\lambda I)w=0$ forces $w_2=\lambda w_1$; the second row then reads $-(\lambda^2+b\lambda+c)\,w_1=0$, which holds. $\square$

For Example 4, $M=\begin{pmatrix}0&1\\-10&-7\end{pmatrix}$ has trace $-7$ and determinant $10$, so the eigenvalues solve $\lambda^2+7\lambda+10=0$: $-2$ and $-5$, with eigenvectors $(1,-2)^\top$ and $(1,-5)^\top$. Check one: $M(1,-2)^\top=(-2,-10+14)^\top=(-2,4)^\top=-2\,(1,-2)^\top$.

The same step works for any order. The third-order equation $x'''+6x''+11x'+6x=0$ becomes $u'=Mu$ with $u=(x,x',x'')^\top$ and $M=\begin{pmatrix}0&1&0\\0&0&1\\-6&-11&-6\end{pmatrix}$, whose characteristic polynomial is $\lambda^3+6\lambda^2+11\lambda+6=(\lambda+1)(\lambda+2)(\lambda+3)$.

One method then covers everything. A pendulum with small swings, a circuit or a robot joint becomes $u'=Mu$, and Days 2 and 3 solve and classify that equation through the eigenvalues of $M$. The numerical methods of Day 5 are also written for first-order systems.

### 6. Check it by computer

```python
import sympy as sp

t = sp.symbols('t')
x = sp.exp(-2*t) * (sp.cos(3*t) + sp.Rational(2, 3) * sp.sin(3*t))
print(sp.simplify(x.diff(t, 2) + 4*x.diff(t) + 13*x))   # 0: it solves the equation
print(x.subs(t, 0), x.diff(t).subs(t, 0))               # 1 0: it meets the start
```

```python
import numpy as np

b, c = 4.0, 13.0
M = np.array([[0.0, 1.0], [-c, -b]])       # companion matrix of x'' + b x' + c x = 0
print(np.linalg.eigvals(M))                # -2 + 3i and -2 - 3i
print(np.roots([1, b, c]))                 # the characteristic roots: the same pair
```

## Today's work

<!-- plan:start -->
**Watch:** W07V1-V4 (about 50 minutes in total). **Read:** W07R1-R3. Practice: Practice Problems 10 with solutions.

**Task.** (a) Solve $x'=-3x$, $x(0)=2$, and find the time for $x$ to halve. (b) For $x'=x(1-x)$ find the equilibria and decide the stability of each from the sign of the slope of the right-hand side there. (c) Solve $x''+3x'+2x=0$ from its characteristic equation, then write it as a first-order system for $(x,v)$ with $v=x'$ and find the eigenvalues of the system matrix. (d) For $x''+2x'+5x=0$ find the roots and describe the motion.

**Check.** (a) $x=2e^{-3t}$, halving time $\frac{\ln2}{3}\approx0.231$. (b) Equilibria $0$ (slope $+1$, unstable) and $1$ (slope $-1$, stable). (c) Roots $-1,-2$. The system matrix is $\begin{bmatrix}0&1\\-2&-3\end{bmatrix}$, with the same eigenvalues $-1$ and $-2$. (d) Roots $-1\pm2i$: oscillation of angular frequency $2$ under a decaying envelope $e^{-t}$.

**Keep:** The four solutions and the sentence "the system matrix's eigenvalues are the characteristic roots".
<!-- plan:end -->


## Practice with solutions

Work each problem on paper before opening the solution.

**A1 (routine).** Solve $x'=0.6x$, $x(0)=5$. How long does $x$ take to triple?

<details markdown="1">

<summary>Solution</summary>

$x=5e^{0.6t}$. Tripling means $e^{0.6t}=3$, so $t=\dfrac{\ln3}{0.6}\approx1.831$. Check: $5e^{0.6\cdot1.831}=5\cdot3=15$.

</details>

**A2 (routine).** Solve $x''+5x'+6x=0$, $x(0)=0$, $x'(0)=1$.

<details markdown="1">

<summary>Solution</summary>

$r^2+5r+6=(r+2)(r+3)$, so $r=-2,-3$ and $x=C_1e^{-2t}+C_2e^{-3t}$. From $x(0)=0$, $C_2=-C_1$. From $x'(0)=-2C_1-3C_2=C_1=1$. Hence $x=e^{-2t}-e^{-3t}$. Check: $x'(0)=-2+3=1$. The solution starts at $0$, rises to one maximum, then decays.

</details>

**B1 (standard).** For $x'=6x-x^2-8$ find the equilibria and classify each by the sign of $f'$. What happens to the solution that starts at $x(0)=3$, and to the one that starts at $x(0)=1$?

<details markdown="1">

<summary>Solution</summary>

$f(x)=-(x-2)(x-4)$, so the equilibria are $2$ and $4$. The slope is $f'(x)=6-2x$: $f'(2)=2>0$ (unstable) and $f'(4)=-2<0$ (stable). For $2 < x<4$, $f>0$, so the solution from $3$ rises to $4$. For $x<2$, $f<0$, so the solution from $1$ decreases. It cannot level off, because there is no equilibrium below $2$, and in fact it reaches $-\infty$ in finite time: separating variables gives the time $\tfrac12\ln3\approx0.549$. A solution need not exist for all $t$.

</details>

**C1 (stretch).** For $x''+bx'+16x=0$ (i) find $b>0$ so that the motion is critically damped, and (ii) for $b=2$ give the roots, the angular frequency and the decay rate of the envelope.

<details markdown="1">

<summary>Solution</summary>

(i) A repeated root needs $b^2-4\cdot16=0$, so $b=8$, with root $-4$. (ii) For $b=2$: $r=\dfrac{-2\pm\sqrt{4-64}}2=-1\pm i\sqrt{15}$. The angular frequency is $\sqrt{15}\approx3.873$ and the envelope is $e^{-t}$. Check with the companion matrix: trace $-2$ and determinant $16$ give $\lambda^2+2\lambda+16=0$, the same equation.

</details>

**D1 (find the error).** A student solves $x''+4x'+4x=0$, $x(0)=1$, $x'(0)=0$. They find the double root $r=-2$, write $x=Ae^{-2t}+Be^{-2t}$, and say "the initial conditions cannot be satisfied". What went wrong, and what is the correct solution?

<details markdown="1">

<summary>Solution</summary>

$Ae^{-2t}+Be^{-2t}=(A+B)e^{-2t}$ is one function with one free constant, so it cannot meet two conditions. For a repeated root the second solution is $te^{-2t}$ (Theorem 7.10). So $x=(A+Bt)e^{-2t}$, with $A=1$ and $x'(0)=B-2A=0$, giving $B=2$ and $x=(1+2t)e^{-2t}$.

</details>

**E1 (transfer: Newton's law of cooling).** A drink at $90$ degrees is left in a room at $20$ degrees. Its temperature obeys $T'=-k(T-20)$. After $10$ minutes it is at $60$. Find $k$ and the time at which it reaches $30$.

<details markdown="1">

<summary>Solution</summary>

This is Corollary 7.5 with $x^*=20$. Put $y=T-20$. Then $y'=-ky$, so $y=70e^{-kt}$. At $t=10$: $40=70e^{-10k}$, so $k=\dfrac{\ln(7/4)}{10}\approx0.0560$ per minute. Reaching $30$ means $y=10$: $10=70e^{-kt}$, so $t=\dfrac{\ln7}{k}\approx34.8$ minutes.

</details>

## Common mistakes

- **Using the sign of $f$ instead of the sign of $f'$ to classify an equilibrium.** $f(x^*)=0$ by definition; stability depends on the slope. Notice it by comparing $f(x)=-x$ and $f(x)=x$: both vanish at $0$.
- **Writing two copies of the same exponential for a repeated root.** If your general solution has only one free constant, you have lost a solution.
- **Forgetting the second initial condition.** A second-order equation needs $x(0)$ and $x'(0)$. When you differentiate $e^{\alpha t}\cos\beta t$, the product rule brings in $\alpha C_1+\beta C_2$.
- **Taking $f'(x^*)=0$ to mean stable.** The test is silent there. Look at the sign of $f$ on both sides.
- **Writing the companion matrix in the wrong order.** The first row is $(0,1)$ because $x'=v$, and the second row is $(-c,-b)$. A quick check: the trace is $-b$ and the determinant is $c$.

## Why it matters

A time constant or a halving time is how engineers describe a decaying quantity, from a cooling processor (Sim) to the settling of a filtered sensor reading (Rob). A damped second-order equation is the standard model of a mass on a spring, a joint under a proportional-derivative controller, or a vibrating sensor mount (Ctrl, Rob); whether it oscillates depends on the sign of $b^2-4c$. The state form is how such systems are written for a simulator or a controller, and the same trick, stacking the past into a state vector, returns for difference equations on Day 4.

## Self-test

1. For $x'=ax$, what are the time constant and the halving time when $a=-4$?
2. If $f(x)=x(x-3)$, which equilibrium is stable?
3. A second-order equation has characteristic roots $-1\pm5i$. What are the frequency and the envelope of the motion?
4. What is the system matrix of $x''+2x'+10x=0$, and what are its trace and determinant?
5. Why does a repeated root produce the solution $te^{rt}$ and not just another $e^{rt}$?

<details markdown="1">

<summary>Answers</summary>

1. Time constant $\tfrac14$; halving time $\dfrac{\ln2}{4}\approx0.173$.
2. $f'(x)=2x-3$, so $f'(0)=-3<0$ is stable and $f'(3)=3>0$ is unstable.
3. Angular frequency $5$ (period $\tfrac{2\pi}5$), envelope $e^{-t}$.
4. $M=\begin{pmatrix}0&1\\-10&-2\end{pmatrix}$, trace $-2$, determinant $10$; the eigenvalues are $-1\pm3i$.
5. In the proof of Theorem 7.10 the two exponents merge, and integrating a constant produces the factor $t$. The function $te^{rt}$ is not a multiple of $e^{rt}$, so it can carry the second initial condition.

</details>

## Teacher's notes

<details markdown="1">

<summary>Teacher's notes</summary>

**Emphasise.** One idea runs through the whole day: guess $e^{rt}$ and the calculus turns into algebra. The same move gives the scalar solution, the characteristic equation and, on Day 2, the eigenvector equation $Av=\lambda v$. Say that the day ends with the state form so that the rest of the week needs only one kind of equation.

**Board plan (about 25 minutes).** Draw the graph of $f$ for Worked example 3 first and put arrows on the $x$-axis before any algebra; students can then predict the stability of each equilibrium, and the slope test is the algebraic version of what they see. Then derive $r^2+br+c=0$ and tabulate the three cases with one example each. End with the companion matrix and its determinant.

**Ask.** What does the slope of $f$ at an equilibrium mean as a growth rate? What does a negative discriminant mean physically (the spring wins over the friction, so it oscillates)? Which of the three cases cross zero from a start at rest?

**Spot the misconception.** Students who write two constants in front of the same exponential for a repeated root, or who classify stability by the sign of $f$, show it on the first practice problems. Walk the room during A2 and D1.

**If time is short.** State Theorems 7.8 and 7.10 and set their proofs as reading. Do Sections 2, 3 and 5 and give the repeated root as a hint (the second solution is $te^{rt}$). Leave E1 and the third-order example to Day 7.

</details>

## Go further

- Solve $x'=x(3-x)$ by separating variables, $\dfrac{dx}{x(3-x)}=dt$ with partial fractions, and compare the closed form with what the sign of the slope predicts. (The solution is a logistic curve.)
- Show that if $x$ solves $x''+bx'+cx=0$ with $b>0$ and $c>0$, then the quantity $E=\tfrac12x'^2+\tfrac12cx^2$ never increases: compute $E'=-b\,x'^2$.
- Resources W07V4 (underdamping) and W07R3 (the companion matrix) give a second account of Sections 4 and 5.
