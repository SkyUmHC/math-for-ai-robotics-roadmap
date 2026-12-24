# Day 5: Lagrange Multipliers and KKT Conditions

**Today's question.** When the variables must obey an equation or an inequality, the best point usually does not have a zero gradient: what replaces $\nabla f=0$?

**By the end of today you can:**

- solve a problem with an equality constraint by a multiplier and check the answer by substitution;
- say what the multiplier measures when the constraint is moved;
- write the KKT conditions and solve a small inequality-constrained problem case by case;
- take projected-gradient steps onto an interval or a box and recognise when they have stopped.

**You need.** The gradient, level curves and the chain rule (Week 5, Day 2). Projection onto a line (Week 3, Day 1) and the complement of the column space (Week 3, Day 2). Convex functions, the tests for convexity and the step-size range of gradient descent (Day 1). The penalties of Day 4.

## Study notes

### 1. A minimum with a nonzero gradient

Minimise $f(x)=x$ subject to $x\ge1$. The answer is $x=1$, where $f'=1$. The derivative says "move left", and the constraint forbids it. At a constrained minimum, every direction that would lower $f$ leads out of the allowed set.

> **Definition 11.36 (Constrained problem).** Let $f,g_1,\dots,g_m,h_1,\dots,h_p$ be real functions on $\mathbb{R}^n$. For the problem *minimise $f(x)$ subject to $g_i(x)\le0$ and $h_j(x)=0$*, the **feasible set** $C$ consists of all $x$ that satisfy every constraint. A point $x^*\in C$ is a **local minimiser** if $f(x^*)\le f(x)$ for all $x\in C$ in some ball around $x^*$, and a **global minimiser** if this holds for all $x\in C$.

### 2. One equality constraint

Picture walking along the curve $h=0$ in the plane. As long as your path crosses the level curves of $f$, you can still go down. At the best point the level curve of $f$ only touches the path. Each gradient is perpendicular to its own level curve (Week 5, Day 2), so there the two gradients lie on one line (Figure 11.9).

> **Theorem 11.37 (Lagrange multiplier).** Let $f$ and $h$ have continuous partial derivatives on $\mathbb{R}^n$, let $x^*$ be a local minimiser or maximiser of $f$ on the set $h(x)=0$, and let $\nabla h(x^*)\neq0$. Then there is a number $\lambda$ with
>
> $$\nabla f(x^*)=\lambda\,\nabla h(x^*),\qquad h(x^*)=0.$$

*Proof.* Take any $v$ with $\nabla h(x^*)^\top v=0$. There is a differentiable path $x(t)$ inside $h=0$ with $x(0)=x^*$ and $x'(0)=v$. For a linear constraint $h(x)=a^\top x-c$ it is the line $x^*+tv$. For a curved constraint its existence is the implicit function theorem, stated here without proof (the geometric picture is that of W11V5). Now $f(x(t))$ has a local extremum at $t=0$, so by the chain rule $\nabla f(x^*)^\top v=0$. Choose $v=\nabla f(x^*)-\lambda\nabla h(x^*)$, where $\lambda$ makes $\lambda\nabla h(x^*)$ the projection of $\nabla f(x^*)$ onto the line of $\nabla h(x^*)$ (Week 3, Day 1). Then $v$ is perpendicular to $\nabla h(x^*)$, so

$$0=\nabla f(x^*)^\top v=\bigl(v+\lambda\nabla h(x^*)\bigr)^\top v=\lVert v\rVert^2.$$

Hence $v=0$. $\square$

The number $\lambda$ is the **Lagrange multiplier**. The equations say that all partial derivatives of the **Lagrangian** $L(x,\lambda)=f(x)-\lambda h(x)$ vanish: $n+1$ equations for $n+1$ unknowns. The sign of $\lambda$ is free. With several linear constraints $Ax=c$ the same idea gives $\nabla f(x^*)=A^\top\lambda$, with one multiplier per row: $\nabla f$ is perpendicular to the null space of $A$, so it lies in the column space of $A^\top$ (Week 3, Day 2).

**Worked example 1.** Minimise $x^2+4y^2$ subject to $x+2y=6$. The equations are $2x=\lambda$, $8y=2\lambda$ and $x+2y=6$. So $x=\lambda/2$, $y=\lambda/4$, and the constraint gives $\lambda=6$: the point is $(3,1.5)$ with value $18$.

*Check by substitution.* With $x=6-2y$ the function is $8y^2-24y+36$, whose derivative $16y-24$ vanishes at $y=1.5$.

*Contrast.* The point $(5,0.5)$ is also feasible, with value $26$, but $\nabla f=(10,4)^\top$ is not a multiple of $(1,2)^\top$. Its rate of change along the line direction $(-2,1)^\top$ is $-16$, so you can still go down.

![Elliptical level curves of x squared plus four y squared and the line x plus 2y equals 6. At the point 3, 1.5 one ellipse touches the line and the gradient is perpendicular to the line. At the point 5, 0.5 an ellipse crosses the line and the gradient is tilted.](../../assets/figures/w11/d5-tangent.svg)

*Figure 11.9. At $(5,0.5)$ the level curve crosses the constraint, so there is a way down along the line. At $(3,1.5)$ it touches, and $\nabla f=6\,\nabla h$.*

**Worked example 2 (candidates, not answers).** Find the extremes of $3x+4y$ on the circle $x^2+y^2=25$. The condition $(3,4)=\lambda(2x,2y)$ gives $x=\tfrac{3}{2\lambda}$, $y=\tfrac{2}{\lambda}$, and the circle gives $\lambda=\pm\tfrac12$. The two candidates are $(3,4)$ with value $25$ and $(-3,-4)$ with value $-25$. The method returns maximum and minimum alike, so compare the values. The Cauchy-Schwarz inequality (Week 3, Day 1) confirms $\lvert3x+4y\rvert\le25$.

The condition $\nabla h\neq0$ matters. To minimise $x$ subject to $x^2=0$, the only feasible point is $0$, where $\nabla f=1$ and $\nabla h=0$: no $\lambda$ exists.

### 3. What the multiplier tells you

> **Proposition 11.38 (The multiplier is a price).** Let $f$ and $h$ be as in Theorem 11.37. For $c$ in an open interval let $x(c)$ be a minimiser of $f$ subject to $h(x)=c$, with multiplier $\lambda(c)$, and suppose that $x(c)$ is differentiable in $c$. Then the minimum value $p(c)=f(x(c))$ has $p'(c)=\lambda(c)$.

*Proof.* By the chain rule and Theorem 11.37,

$$p'(c)=\nabla f(x(c))^\top x'(c)=\lambda\,\nabla h(x(c))^\top x'(c)=\lambda\,\frac{d}{dc}h(x(c))=\lambda,$$

since $h(x(c))=c$. $\square$

In Worked example 1 with right side $c$ you get $x=c/2$, $y=c/4$ and $p(c)=c^2/2$, so $p'(6)=6=\lambda$. Raising the right side from $6$ to $6.1$ raises the minimum by about $0.6$ (exactly, from $18$ to $18.605$).

> **Proposition 11.39 (A penalty is a constraint in disguise).** Let $\lambda\ge0$ and let $w^*$ minimise $f(w)+\lambda R(w)$ over all $w$. Then $w^*$ minimises $f(w)$ subject to $R(w)\le R(w^*)$.

*Proof.* If $R(w)\le R(w^*)$, then $f(w)\ge f(w^*)+\lambda R(w^*)-\lambda R(w)\ge f(w^*)$. $\square$

So each penalised answer of Day 4 also solves a problem restricted to a ball ($\ell_2$) or a diamond ($\ell_1$), and the penalty strength plays the part of a multiplier. The corners of the diamond are where the exact zeros sit (Week 2, Day 1).

### 4. Inequalities: the KKT conditions

Take one constraint $g(x)\le0$. If $g(x^*)<0$ at a minimiser, the constraint is slack: small moves stay feasible, so $\nabla f=0$. If $g(x^*)=0$, it presses: $f$ must not decrease towards the inside, so $-\nabla f$ points outwards, along $\nabla g$. That is $\nabla f+\mu\nabla g=0$ with $\mu\ge0$. One set of conditions covers both cases.

> **Definition 11.40 (KKT conditions).** For the problem of Definition 11.36 with differentiable functions, a point $x$ and numbers $\mu_1,\dots,\mu_m$ and $\nu_1,\dots,\nu_p$ satisfy the **Karush-Kuhn-Tucker (KKT) conditions** if
>
> - *stationarity:* $\nabla f(x)+\sum_i\mu_i\nabla g_i(x)+\sum_j\nu_j\nabla h_j(x)=0$;
> - *feasibility:* $g_i(x)\le0$ and $h_j(x)=0$;
> - *sign condition:* $\mu_i\ge0$;
> - *complementary slackness:* $\mu_i\,g_i(x)=0$.
>
> The constraint $g_i$ is **active** at $x$ if $g_i(x)=0$.

Complementary slackness says that a slack constraint has multiplier zero. All terms now stand on one side, as in W11R2 and W11R4, so an equality multiplier $\nu$ here is $-\lambda$ of Section 2.

> **Theorem 11.41 (KKT is necessary on a box).** Let $f$ have continuous partial derivatives and let $x^*$ be a local minimiser of $f$ on the box $l_j\le x_j\le u_j$, where $l_j<u_j$. Then for every $j$, the partial derivative $\partial_jf(x^*)$ is zero if $l_j<x_j^*<u_j$, at least zero if $x_j^*=l_j$, and at most zero if $x_j^*=u_j$. Consequently the KKT conditions hold.

*Proof.* Move only coordinate $j$. If both directions are allowed, the derivative of this one-variable function at a minimum is zero. At a lower bound only increases are allowed, and the difference quotients are at least zero; at an upper bound they are at most zero. For the constraint $x_j-u_j\le0$ take $\mu=\max(-\partial_jf,0)$, and for $l_j-x_j\le0$ take $\mu=\max(\partial_jf,0)$. Stationarity holds, both are nonnegative, and each is nonzero only at an active bound. $\square$

> **Theorem 11.42 (KKT is necessary under Slater's condition).** Let $f$ and $g_i$ be convex and differentiable and $h_j$ affine, and suppose that some feasible point has $g_i(x)<0$ for every $i$. Then every minimiser satisfies the KKT conditions with suitable multipliers.

This is stated without proof; see W11R2 (section 5.5). Some such condition is needed: for minimising $x$ subject to $x^2\le0$, stationarity at $0$ reads $1+\mu\cdot0=0$, which is impossible.

> **Theorem 11.43 (KKT is sufficient for convex problems).** Let $f$ and $g_i$ be convex and differentiable and $h_j$ affine. If $x^*$, $\mu$ and $\nu$ satisfy the KKT conditions, then $x^*$ is a global minimiser.

*Proof.* Keep $\mu,\nu$ fixed and put $L(x)=f(x)+\sum_i\mu_ig_i(x)+\sum_j\nu_jh_j(x)$. Because $\mu_i\ge0$ and the $h_j$ are affine, $L$ is convex, so $L(x)\ge L(x^*)+\nabla L(x^*)^\top(x-x^*)$ (Day 1, tests for convexity; that step needs only differentiability). Stationarity says $\nabla L(x^*)=0$, so $x^*$ minimises $L$ over all $x$. For feasible $x$,

$$f(x)\ge f(x)+\sum_i\mu_ig_i(x)+\sum_j\nu_jh_j(x)=L(x)\ge L(x^*)=f(x^*).$$

The last equality uses complementary slackness and $h_j(x^*)=0$. $\square$

**Solving by hand.** Guess which inequalities are active. Set the other multipliers to zero, turn the active constraints into equations, and solve. Keep a solution only if it is feasible and every $\mu_i\ge0$.

**Worked example 3.** Minimise $\tfrac12\bigl[(x-3)^2+(y-2)^2\bigr]$ subject to $g_1=x+y-3\le0$ and $g_2=x-2.5\le0$. Stationarity reads $x-3+\mu_1+\mu_2=0$ and $y-2+\mu_1=0$. There are four cases.

| active | point | $\mu_1,\mu_2$ | verdict |
|---|---|---|---|
| none | $(3,2)$ | $0,0$ | infeasible: $x+y=5$ |
| $g_2$ | $(2.5,2)$ | $0,0.5$ | infeasible: $x+y=4.5$ |
| $g_1$ | $(2,1)$ | $1,0$ | feasible, signs correct |
| both | $(2.5,0.5)$ | $1.5,-1$ | feasible, but $\mu_2$ is negative |

The minimiser is $(2,1)$ with value $1$, and Theorem 11.43 makes it global. The last row shows what a negative multiplier means: holding $g_2$ active is the wrong choice, because $f$ falls when you leave that wall towards the inside, from $1.25$ at $(2.5,0.5)$ to $1$ at $(2,1)$.

If the first constraint is $x+y\le c$ with $c$ near $3$, the minimum is $(5-c)^2/4$, with derivative $-1=-\mu_1$ at $c=3$. Relaxing an active inequality lowers the minimum at the rate $\mu$.

### 5. Projected gradient

KKT describes the answer. Projected gradient finds it: take a gradient step, then return to the nearest feasible point.

> **Definition 11.44 (Projection and projected-gradient step).** A set $C\subseteq\mathbb{R}^n$ is **convex** if it contains the segment between any two of its points. For a nonempty closed convex $C$, the **projection** $P_C(y)$ is the point of $C$ nearest to $y$. The **projected-gradient step** with step size $\eta>0$ is
>
> $$x_{k+1}=P_C\bigl(x_k-\eta\,\nabla f(x_k)\bigr).$$

A nearest point exists because $C$ is closed (a fact of analysis, stated without proof; on a box the formula below gives it directly).

> **Theorem 11.45 (Projection).** Let $C$ be nonempty, closed and convex, and $z\in C$. Then $z=P_C(y)$ exactly when $(y-z)^\top(x-z)\le0$ for all $x\in C$, and the nearest point is unique. On a box, $P_C(y)$ clips each coordinate: $z_j=\min\bigl(\max(y_j,l_j),u_j\bigr)$.

*Proof.* Let $z$ be nearest and $x\in C$. The points $z+t(x-z)$ with $0\le t\le1$ lie in $C$, so $\lVert y-z-t(x-z)\rVert^2\ge\lVert y-z\rVert^2$, that is $-2t\,(y-z)^\top(x-z)+t^2\lVert x-z\rVert^2\ge0$. Divide by $t$ and let $t\to0$. Conversely, if the inequality holds, then

$$\lVert y-x\rVert^2=\lVert y-z\rVert^2+\lVert x-z\rVert^2-2(y-z)^\top(x-z)\ge\lVert y-z\rVert^2,$$

with equality only for $x=z$. On a box, $\lVert y-x\rVert^2$ is a sum of terms $(y_j-x_j)^2$, each minimised on its own. $\square$

> **Theorem 11.46 (Where projected gradient stops).** Let $C$ be nonempty, closed and convex, $f$ convex and differentiable, and $\eta>0$. Then $x^*$ minimises $f$ on $C$ exactly when $x^*=P_C\bigl(x^*-\eta\nabla f(x^*)\bigr)$.

*Proof.* By Theorem 11.45, the fixed-point equation means that $x^*\in C$ and $\nabla f(x^*)^\top(x-x^*)\ge0$ for all $x\in C$. If this holds, the tangent-plane inequality for convex functions (Day 1) gives $f(x)\ge f(x^*)+\nabla f(x^*)^\top(x-x^*)\ge f(x^*)$. Conversely, if $x^*$ minimises $f$ on $C$, then $f\bigl(x^*+t(x-x^*)\bigr)$ for $0\le t\le1$ is smallest at $t=0$, so its derivative there, $\nabla f(x^*)^\top(x-x^*)$, is at least zero. $\square$

For a quadratic with positive definite Hessian, step sizes in Day 1's range $0<\eta<2/\lambda_{\max}$ still converge (the first item of Go further proves it). The pattern, a gradient step followed by a simple correction, is that of ISTA on Day 4.

**Worked example 4.** Take $f(w)=\tfrac12w^\top Hw-b^\top w$ with $H=\begin{pmatrix}2&1\\1&2\end{pmatrix}$ and $b=(4.2,2.4)^\top$, on the square $[0,1]^2$. The unconstrained minimiser is $(2,0.2)$. Use $\eta=\tfrac13$ and start at $(0,0)$.

| $k$ | $\nabla f(w_k)$ | $w_k-\eta\nabla f(w_k)$ | $w_{k+1}$ after clipping |
|---|---|---|---|
| $0$ | $(-4.2,-2.4)$ | $(1.4,\,0.8)$ | $(1,\,0.8)$ |
| $1$ | $(-1.4,0.2)$ | $(1.467,\,0.733)$ | $(1,\,0.733)$ |
| $2$ | $(-1.467,0.067)$ | $(1.489,\,0.711)$ | $(1,\,0.711)$ |

The second coordinate closes in on $0.7$, its error divided by $3$ at each step. At $(1,0.7)$ the gradient is $(-1.5,0)^\top$: the first coordinate sits at its upper bound with $\mu=1.5\ge0$, and the second is free with derivative zero. So KKT holds.

Now compare: clipping the *unconstrained minimiser* gives $(1,0.2)$, with $f=-3.44$, worse than $f=-3.69$ at $(1,0.7)$. The variables are coupled through $H$, so when one is held at its bound the best value of the other moves (Figure 11.10).

![Contour ellipses of a quadratic whose centre lies to the right of a unit square. A projected-gradient path goes from the origin to the right edge of the square and along it to the point 1, 0.7, where a contour touches the edge. The clipped centre, at 1, 0.2, lies on a higher contour.](../../assets/figures/w11/d5-projected.svg)

*Figure 11.10. Worked example 4. Dashed grey segments are gradient steps that leave the square, dotted segments return to the nearest point, and solid arrows are the iterates. The answer is where a level curve (solid) touches the edge, not the clipped centre.*

### 6. Check it by computer

```python
import numpy as np

# Worked example 1: the multiplier equations as one linear system in (x, y, lambda)
K = np.array([[2.0, 0.0, -1.0], [0.0, 8.0, -2.0], [1.0, 2.0, 0.0]])
print(np.linalg.solve(K, [0.0, 0.0, 6.0]))        # 3, 1.5, 6
H, b = np.array([[2.0, 1.0], [1.0, 2.0]]), np.array([4.2, 2.4])
w = np.zeros(2)
for k in range(30):
    w = np.clip(w - (H @ w - b) / 3, 0, 1)        # projected gradient
print(w, np.round(H @ w - b, 9))                  # (1, 0.7) and (-1.5, 0)
```

## Today's work

<!-- plan:start -->
**Watch:** W11V5. **Read:** W11R2 (section 5.5) and the KKT slides of W11R4; optionally W11V7 for at most 60 minutes.

**Task.** (a) Minimise $x^2+y^2$ subject to $x+y=1$ with a multiplier, and check the answer by substituting the constraint. (b) Minimise $\frac12(w-2)^2$ subject to $0\le w\le\frac12$ using KKT conditions: find the minimiser, which constraint is active, and the multiplier, and verify the sign condition. (c) For $f(w)=\frac12(w-2)^2+\frac12w^2$ find the unconstrained minimiser, then take one projected-gradient step from $w_0=0.4$ with step size $\frac12$ onto $[0,\frac12]$.

**Check.** (a) $x=y=\frac12$, value $\frac12$, multiplier $1$. (b) $w=\frac12$ with the upper constraint active; stationarity $(w-2)+\mu=0$ gives $\mu=\frac32\ge0$. (c) The unconstrained minimiser is $1$. The gradient at $0.4$ is $-1.2$, so the step lands at $1.0$ and projection gives $0.5$, the constrained minimiser.

**Keep:** The multiplier solution, the KKT sign check, and the projected step.
<!-- plan:end -->

## Practice with solutions

Work each problem on paper before opening the solution.

**A1 (routine).** Minimise $2x^2+y^2$ subject to $x+y=6$.

<details markdown="1">

<summary>Solution</summary>

$(4x,2y)=\lambda(1,1)$ gives $x=\lambda/4$, $y=\lambda/2$. The constraint reads $\tfrac34\lambda=6$, so $\lambda=8$, the point is $(2,4)$ and the value is $24$. Check: with $y=6-x$ the derivative $4x-2(6-x)$ vanishes at $x=2$.

</details>

**A2 (routine).** Minimise $(w-5)^2$ on $[1,3]$ by projected gradient from $w_0=1.5$ with $\eta=\tfrac14$. Take two steps and give the multiplier.

<details markdown="1">

<summary>Solution</summary>

At $1.5$ the derivative is $-7$, so the step reaches $3.25$ and projection gives $3$. At $3$ the derivative is $-4$, the step reaches $4$ and projection gives $3$ again: a fixed point. With $g=w-3\le0$, stationarity $-4+\mu=0$ gives $\mu=4\ge0$.

</details>

**B1 (standard).** Minimise $x^2+y^2$ subject to $x+2y\ge5$. Then say at what rate the minimum changes as the $5$ is raised.

<details markdown="1">

<summary>Solution</summary>

Write $g=5-x-2y\le0$. Stationarity is $(2x-\mu,\,2y-2\mu)=0$. If $\mu=0$ the point is $(0,0)$, which is infeasible. So $g=0$: $x=\mu/2$, $y=\mu$ and $\tfrac52\mu=5$, giving $\mu=2$, the point $(1,2)$ and the value $5$. With $c$ in place of $5$ the minimum is $c^2/5$, whose derivative at $c=5$ is $2=\mu$. Raising $c$ tightens the constraint, so the minimum goes up.

</details>

**C1 (stretch: projection onto a disc).** Let $\lVert z\rVert>r>0$. Use KKT to minimise $\tfrac12\lVert w-z\rVert^2$ subject to $\lVert w\rVert^2-r^2\le0$, and evaluate for $z=(3,4)$, $r=2$.

<details markdown="1">

<summary>Solution</summary>

Stationarity is $w-z+2\mu w=0$, so $w=z/(1+2\mu)$. With $\mu=0$ you get $w=z$, which is infeasible. So the constraint is active: $\lVert z\rVert/(1+2\mu)=r$, hence $\mu=\tfrac12(\lVert z\rVert/r-1)>0$ and $w=rz/\lVert z\rVert$. The problem is convex, so this is the global minimiser. For $z=(3,4)$: $w=(1.2,1.6)$ and $\mu=0.75$.

</details>

**D1 (find the error).** To minimise $\tfrac12(w-5)^2$ subject to $w\le8$, a student solves $(w-5)+\mu=0$ with $w=8$, gets $\mu=-3$, and reports $w=8$. What is wrong?

<details markdown="1">

<summary>Solution</summary>

A negative multiplier rejects the case. Try the inactive case: $\mu=0$, $w=5$, which is feasible. The value there is $0$, against $4.5$ at $w=8$.

</details>

**E1 (transfer: combining two measurements).** Two independent unbiased measurements of one number have variances $1$ and $3$. The estimate $ax_1+bx_2$ is unbiased when $a+b=1$. Find the weights with the smallest variance.

<details markdown="1">

<summary>Solution</summary>

By independence the variance is $a^2+3b^2$. The condition $(2a,6b)=\lambda(1,1)$ gives $a=\lambda/2$, $b=\lambda/6$, and $a+b=1$ gives $\lambda=1.5$. So $a=\tfrac34$, $b=\tfrac14$, with variance $\tfrac34$, smaller than either measurement alone. The weights are proportional to one over the variances.

</details>

## Common mistakes

- **Keeping a negative $\mu$.** For a minimisation with $g\le0$, a negative value means that the guess about the active set was wrong.
- **Flipping an inequality without flipping its sign.** Rewrite $x\ge1$ as $1-x\le0$ before you differentiate.
- **Taking a multiplier solution to be the minimum.** Without convexity it is a candidate only, and may be a maximum or neither. Compare values.
- **Forgetting that the method needs $\nabla h\neq0$.** Check the points where the gradient of the constraint vanishes separately.
- **Clipping the unconstrained minimiser.** Clip each gradient step instead. The two agree for special problems such as $\tfrac12\lVert w-z\rVert^2$ on a box, not in general.

## Why it matters

A motor torque or joint limit is an inequality constraint, and its multiplier says how much better a controller could do if the limit were relaxed (Ctrl, Rob). Keeping weights in a range, or counts nonnegative, can be done by projecting after each gradient step (Train). A contact force that is nonnegative and vanishes when bodies are apart is complementary slackness (Sim). Memory and latency budgets are constraints of the same kind (HW, DB).

## Self-test

1. State the multiplier condition for one equality constraint and its assumption on $h$.
2. Minimise $x^2+3y^2$ subject to $x-y=4$. What is $\lambda$?
3. Which KKT condition forces $\mu=0$ for a constraint that is not active?
4. Project $(3,-2,0.5)$ onto the box $[-1,1]^3$.
5. For minimising $(w+3)^2$ subject to $w\ge0$, find the minimiser and the multiplier.
6. Why is a KKT point of a convex problem a global minimiser?

<details markdown="1">

<summary>Answers</summary>

1. $\nabla f=\lambda\nabla h$ together with $h=0$, assuming $\nabla h\neq0$ at the point.
2. The point is $(3,-1)$ and $\lambda=6$.
3. Complementary slackness, $\mu g=0$.
4. $(1,-1,0.5)$.
5. $w=0$. With $g=-w$, $6-\mu=0$ gives $\mu=6$.
6. It minimises the convex Lagrangian, which is never above $f$ on the feasible set and equals $f$ at the point.

</details>

## Teacher's notes

<details markdown="1">

<summary>Teacher's notes</summary>

**Emphasise.** One picture carries the day: at a constrained minimum, the direction that lowers $f$ is blocked. For an equality it is blocked on both sides, so the multiplier has either sign. For an inequality it is blocked on one side only, so $\mu\ge0$.

**Board plan (about 30 minutes).** Draw Figure 11.9 and ask where to stand on the line. Derive $\nabla f=\lambda\nabla h$ and solve Worked example 1. Then draw one half-plane, mark a minimiser inside and one on the edge, and write the four KKT conditions beside them. Do the table of Worked example 3 row by row.

**Ask.** What would a multiplier of zero mean for an equality constraint? Which case of the table would you try first, and why? After one clipped step, how do you know whether to stop?

**Spot the misconception.** Students who accept any solution of the stationarity equations, whatever its sign or feasibility. Ask them to check all four conditions aloud. A student who answers Worked example 4 with $(1,0.2)$ is clipping the wrong thing.

**If time is short.** State Theorems 11.42, 11.43 and 11.45 and leave the proofs as reading. Keep the multiplier, the case table and one projected step.

</details>

## Go further

- Add the inequalities of Theorem 11.45 for two points $a,b$ to show that $\lVert P_C(a)-P_C(b)\rVert\le\lVert a-b\rVert$. Deduce that on a quadratic each projected step shrinks the distance to $x^*$ at least by Day 1's factor.
- For $z=(3,1)$ and $\lambda=1.2$ find $w^*=S_\lambda(z)$ and use Proposition 11.39 to name the diamond-constrained problem that $w^*$ solves. Sketch the circle that touches the diamond at its corner.
- Read the KKT part of W11R2 (section 5.5) and find where it uses Slater's condition. The optional lecture W11V7 covers the same material.
