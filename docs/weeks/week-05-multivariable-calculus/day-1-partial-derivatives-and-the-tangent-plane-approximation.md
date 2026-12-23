# Day 1: Partial Derivatives and the Tangent-Plane Approximation

**Today's question.** If a quantity depends on two inputs and you nudge both of them a little, by about how much does it change, and which nudges change it least?

**By the end of today you can:**

- compute $f_x$ and $f_y$ by holding the other variable fixed, and read each as the slope of a slice of the surface;
- write the tangent-plane approximation $L(x,y)=f(a,b)+f_x(a,b)(x-a)+f_y(a,b)(y-b)$ and use it to estimate a value;
- measure the error of the estimate and show on paper that halving the step cuts the error to about a quarter;
- find the directions of movement in which the first-order estimate does not change, and say why they are perpendicular to the vector $(f_x,f_y)$;
- use $\Delta f\approx f_x\,\Delta x+f_y\,\Delta y$ to see how small errors in two inputs combine.

**You need.** The derivative as a slope and as the best linear approximation, $f(a+h)\approx f(a)+f'(a)\,h$ (Week 4, Day 1: Derivative as Linear and Quadratic Approximation). The mean value theorem, $g(a+h)-g(a)=g'(a+\theta h)\,h$ for some $\theta\in(0,1)$, which is the lowest case of Taylor's theorem with the Lagrange remainder (Week 4, Day 3: Taylor Remainder and Error Bounds). The dot product (Week 2, Day 1: Vectors, the Dot Product, and Norms).

## Study notes

### 1. From one input to two

In Week 4 you replaced a curve by its tangent line near a point. A function of two inputs, $z=f(x,y)$, is a surface: above each point $(x,y)$ of the plane sits a height $z$. Near a point of a smooth surface you expect a flat tangent *plane* to do the same job as the tangent line. Today builds that plane. The only new difficulty is that there are now many directions to move in, and the derivative has to say something about each of them.

The trick that keeps the work simple is to move in one direction at a time. Freeze $y$ at a number and the surface is cut by a vertical wall into a curve $z=f(x,y_0)$ of one variable. Freeze $x$ and you get a second curve $z=f(x_0,y)$. Figure 5.1 shows both curves for one surface, with their tangent lines at the point where the two walls meet.

![Two panels showing the slice curves of the surface at y equal to 1 and x equal to 1, each with its tangent line at the common point, with slopes minus 2 and minus 1](../../assets/figures/w05/d1-slices.svg)

*Figure 5.1. The surface $z=4-x^2-y^2/2$ cut by the walls $y=1$ and $x=1$. The slope of the left tangent line is $f_x=-2$ and the slope of the right one is $f_y=-1$ at the point $(1,1)$.*

### 2. Partial derivatives

The **partial derivative** of $f$ with respect to $x$ at $(a,b)$ is the ordinary derivative of the slice $x\mapsto f(x,b)$. To take that limit, $f$ must be defined at $(a+h,b)$ for every small $h$, positive or negative, which is why the domain is taken to be open.

> **Definition 5.1 (Partial derivatives).** Let $U\subseteq\mathbb{R}^2$ be an open set, meaning that every point of $U$ is the centre of some disc of positive radius that lies inside $U$. Let $f:U\to\mathbb{R}$ and $(a,b)\in U$. The partial derivatives of $f$ at $(a,b)$ are
>
> $$f_x(a,b)=\lim_{h\to0}\frac{f(a+h,b)-f(a,b)}{h},\qquad f_y(a,b)=\lim_{k\to0}\frac{f(a,b+k)-f(a,b)}{k},$$
>
> whenever these limits exist. The second partial derivatives are the partial derivatives of $f_x$ and $f_y$: $f_{xx}=(f_x)_x$, $f_{xy}=(f_x)_y$, $f_{yx}=(f_y)_x$ and $f_{yy}=(f_y)_y$. The function $f$ is $C^1$ on $U$ if $f_x$ and $f_y$ exist and are continuous at every point of $U$, and $C^2$ on $U$ if, in addition, all four second partial derivatives exist and are continuous on $U$. For a function on an open set of $\mathbb{R}^n$ (every point the centre of a ball inside the set), the partial derivative $\partial f/\partial x_i$ is defined in the same way, by moving only the $i$-th coordinate.

Other notations are $\dfrac{\partial f}{\partial x}$ and $\dfrac{\partial f}{\partial y}$. In practice you do not use the limit. **Treat the other variable as a constant and differentiate as in Week 4.** All the rules (sum, product, chain) work unchanged, because each partial derivative is an ordinary derivative of a function of one variable.

**Example.** Let $f(x,y)=x\,e^{xy}$. For $f_x$ the product rule applies, with $y$ a constant inside $e^{xy}$:
$$f_x=e^{xy}+x\cdot y\,e^{xy}=(1+xy)\,e^{xy}.$$
For $f_y$ the factor $x$ is a constant and the exponent $xy$ has derivative $x$ with respect to $y$:
$$f_y=x\cdot x\,e^{xy}=x^2e^{xy}.$$
At $(1,0)$ these are $f(1,0)=1$, $f_x=1$ and $f_y=1$.

You can also differentiate twice. For this $f$,
$$f_{xy}=\frac{\partial}{\partial y}\bigl[(1+xy)e^{xy}\bigr]=x(2+xy)e^{xy},\qquad f_{yx}=\frac{\partial}{\partial x}\bigl[x^2e^{xy}\bigr]=x(2+xy)e^{xy}.$$
The two mixed partials agree. This is not luck.

> **Theorem 5.2 (Equality of mixed partial derivatives).** Let $U\subseteq\mathbb{R}^2$ be open and let $f$ be $C^2$ on $U$. Then $f_{xy}=f_{yx}$ at every point of $U$.

*Proof.* Fix $(a,b)\in U$ and take nonzero $h,k$ so small that the rectangle with opposite corners $(a,b)$ and $(a+h,b+k)$ lies in a disc around $(a,b)$ inside $U$. Let
$$\Delta=f(a+h,b+k)-f(a+h,b)-f(a,b+k)+f(a,b).$$
With $g(x)=f(x,b+k)-f(x,b)$ we have $\Delta=g(a+h)-g(a)$, and the mean value theorem gives $\Delta=g'(a+\theta h)\,h=\bigl[f_x(a+\theta h,b+k)-f_x(a+\theta h,b)\bigr]h$ for some $\theta\in(0,1)$. The mean value theorem applied to $y\mapsto f_x(a+\theta h,y)$ turns the bracket into $f_{xy}(a+\theta h,\,b+\theta'k)\,k$ for some $\theta'\in(0,1)$, so $\Delta=f_{xy}(a+\theta h,\,b+\theta'k)\,hk$. Now group the four terms of $\Delta$ the other way: with $\tilde g(y)=f(a+h,y)-f(a,y)$ we have $\Delta=\tilde g(b+k)-\tilde g(b)$, and the same two steps give $\Delta=f_{yx}(a+\varphi h,\,b+\varphi'k)\,hk$ with $\varphi,\varphi'\in(0,1)$. Divide both expressions by $hk$ and let $h,k\to0$. Both evaluation points tend to $(a,b)$, and $f_{xy}$, $f_{yx}$ are continuous there, so $f_{xy}(a,b)=f_{yx}(a,b)$. $\square$

The continuity of the second partial derivatives is used in the last step, and without it the conclusion can fail. Day 3 uses Theorem 5.2 to make the Hessian symmetric.

### 3. The tangent plane

A plane through the point $(a,b,f(a,b))$ has the form $z=f(a,b)+p\,(x-a)+q\,(y-b)$. Set $y=b$ and the plane becomes a line of slope $p$ in the wall $y=b$; set $x=a$ and it becomes a line of slope $q$ in the wall $x=a$. For the plane to touch the surface along both slices it must contain both tangent lines, so $p=f_x(a,b)$ and $q=f_y(a,b)$. "Touch" needs a precise meaning: the gap between surface and plane must be small *compared with the length of the step*, not just small.

> **Definition 5.3 (Differentiability and the tangent plane).** Let $U\subseteq\mathbb{R}^2$ be open, $f:U\to\mathbb{R}$ and $(a,b)\in U$. The function $f$ is differentiable at $(a,b)$ if there are numbers $p,q$ such that the error
>
> $$E(h,k)=f(a+h,b+k)-f(a,b)-p\,h-q\,k$$
>
> satisfies $E(h,k)/\sqrt{h^2+k^2}\to0$ as $(h,k)\to(0,0)$. The plane $z=f(a,b)+p\,(x-a)+q\,(y-b)$ is then the tangent plane of the graph at $(a,b,f(a,b))$, and $L(x,y)=f(a,b)+p\,(x-a)+q\,(y-b)$ is the tangent-plane approximation, or linearisation, of $f$ at $(a,b)$.

> **Proposition 5.4 (The tangent plane uses the partial derivatives).** If $f$ is differentiable at $(a,b)$ with numbers $p,q$ as in Definition 5.3, then $f_x(a,b)$ and $f_y(a,b)$ exist, $p=f_x(a,b)$ and $q=f_y(a,b)$. In particular the tangent plane is unique.

*Proof.* Take $k=0$ and $h\neq0$. Then
$$\frac{f(a+h,b)-f(a,b)}{h}-p=\frac{E(h,0)}{h},$$
and $\lvert E(h,0)/h\rvert=\lvert E(h,0)\rvert/\sqrt{h^2+0^2}\to0$ as $h\to0$. So the difference quotient tends to $p$, which says $f_x(a,b)=p$. Taking $h=0$ and letting $k\to0$ gives $f_y(a,b)=q$ in the same way. $\square$

So, whenever $f$ is differentiable, its **tangent-plane approximation** is
$$\boxed{\,f(x,y)\approx L(x,y)=f(a,b)+f_x(a,b)\,(x-a)+f_y(a,b)\,(y-b)\,}$$
Write $\Delta x=x-a$ and $\Delta y=y-b$ for the step. Then the same statement reads
$$\Delta f\approx f_x\,\Delta x+f_y\,\Delta y:$$
*the change in $f$ is the change along $x$ plus the change along $y$, each priced at its own slope.* With one variable this is $\Delta f\approx f'\,\Delta x$. Notice that the constant term $f(a,b)$ is part of $L$; leaving it out is the commonest slip.

### 4. Worked example: a surface and its plane

Take $f(x,y)=4-x^2-\tfrac12y^2$ at $(1,1)$ (the surface in Figures 5.1 and 5.2).

1. $f(1,1)=4-1-\tfrac12=\tfrac52$. 
2. $f_x=-2x=-2$ and $f_y=-y=-1$ at $(1,1)$.
3. $L(x,y)=\tfrac52-2(x-1)-(y-1)$.

Estimate $f(1.2,0.9)$: $L=\tfrac52-2(0.2)-(-0.1)=2.2$. The exact value is $4-1.44-0.405=2.155$, so the error is $L-f=0.045$. Now halve the step to $(1.1,0.95)$: $L=2.5-0.2+0.05=2.35$, exact $f=4-1.21-0.45125=2.33875$, error $0.01125$. Half the step, a quarter of the error: $0.045/0.01125=4$. The sign matters too. The surface is a dome that bends away below its plane, so $L$ is above $f$ in every direction. Figure 5.2 shows this.

![A dome-shaped surface with a small flat orange tangent plane resting on it at a marked point and lying above the surface elsewhere](../../assets/figures/w05/d1-tangent-plane.svg)

*Figure 5.2. The dome $z=4-x^2-y^2/2$ and its tangent plane at $(1,1)$. The plane touches the dome at the marked point and lies above it everywhere else.*

### 5. Worked example: when the surface is a cone

Let $f(x,y)=\sqrt{x^2+y^2}$, the distance from the origin, at $(3,4)$. Then $f(3,4)=5$ and
$$f_x=\frac{x}{\sqrt{x^2+y^2}}=\frac35,\qquad f_y=\frac{y}{\sqrt{x^2+y^2}}=\frac45.$$
So $L(x,y)=5+\tfrac35(x-3)+\tfrac45(y-4)$. Estimate $f(3.1,3.9)$: $L=5+0.06-0.08=4.98$. The exact value is $\sqrt{24.82}\approx4.98197$, so the error is about $0.00197$. Halving the step to $(3.05,3.95)$ leaves an error near $0.00049$, again a quarter.

*Check.* Moving away from the origin along the ray changes the distance at rate $1$, and $\bigl(\tfrac35,\tfrac45\bigr)$ has length $1$. The numbers are consistent with the picture.

### 6. Why it works, and how good it is

Proposition 5.4 says what the tangent plane must be *if* $f$ is differentiable. It does not say that $f$ is differentiable, and partial derivatives alone do not guarantee it. Take $f(x,y)=\dfrac{xy}{x^2+y^2}$ with $f(0,0)=0$. On both axes $f=0$, so $f_x(0,0)=f_y(0,0)=0$; but on the line $y=x$ the value is $\tfrac12$ however close you come to the origin, so no plane through $(0,0,0)$ can fit the surface there. The theorem below gives a condition that is easy to check and holds for every function used this week.

> **Theorem 5.5 (Continuous partial derivatives give differentiability).** Let $U\subseteq\mathbb{R}^2$ be open and $(a,b)\in U$. Suppose that $f_x$ and $f_y$ exist at every point of $U$ and are continuous at $(a,b)$. Then $f$ is differentiable at $(a,b)$, and its tangent-plane approximation is $L(x,y)=f(a,b)+f_x(a,b)(x-a)+f_y(a,b)(y-b)$. In particular a $C^1$ function on $U$ is differentiable at every point of $U$.

*Proof.* Choose a disc of radius $\rho$ about $(a,b)$ inside $U$ and a step $(h,k)$ of length less than $\rho$. Change one variable at a time, first $x$ and then $y$:
$$f(a+h,b+k)-f(a,b)=\bigl[f(a+h,b+k)-f(a,b+k)\bigr]+\bigl[f(a,b+k)-f(a,b)\bigr].$$
The first bracket is a change of the one-variable function $x\mapsto f(x,b+k)$, so by the mean value theorem it equals $f_x(a+\theta h,\,b+k)\,h$ for some $\theta\in(0,1)$. The mean value theorem for $y\mapsto f(a,y)$ turns the second bracket into $f_y(a,\,b+\theta'k)\,k$ for some $\theta'\in(0,1)$. (All the points used lie in the disc.) So the error of Definition 5.3, with $p=f_x(a,b)$ and $q=f_y(a,b)$, is
$$E(h,k)=\bigl[f_x(a+\theta h,b+k)-f_x(a,b)\bigr]h+\bigl[f_y(a,b+\theta'k)-f_y(a,b)\bigr]k.$$
Since $\lvert h\rvert$ and $\lvert k\rvert$ are at most $\sqrt{h^2+k^2}$,
$$\frac{\lvert E(h,k)\rvert}{\sqrt{h^2+k^2}}\le\bigl\lvert f_x(a+\theta h,b+k)-f_x(a,b)\bigr\rvert+\bigl\lvert f_y(a,b+\theta'k)-f_y(a,b)\bigr\rvert.$$
As $(h,k)\to(0,0)$ both evaluation points tend to $(a,b)$, so by continuity both terms on the right tend to $0$. $\square$

In words: the change of $f$ is $f_x h+f_y k$ plus a leftover that is small *compared with the size of the step*. That is what "the tangent plane approximates $f$" means. Every function used this week has continuous partial derivatives wherever it is used, so Theorem 5.5 applies throughout.

How small is the leftover? Theorem 5.5 only says it is small compared with the step. The examples show more: it is **second order**, since halving the step quarters the error. For functions with continuous second partial derivatives, Day 3 identifies the missing term exactly (Theorem 5.16). For now, treat the tangent plane as accurate to about the square of the step.

### 7. Steps along which nothing changes

The estimate $L$ does not move when $f_x\,\Delta x+f_y\,\Delta y=0$. In the cone example this is $\tfrac35\Delta x+\tfrac45\Delta y=0$, satisfied by $(\Delta x,\Delta y)=(4,-3)$ and its multiples. As a dot product, $(\tfrac35,\tfrac45)\cdot(4,-3)=0$: the step is **perpendicular** to the vector $(f_x,f_y)$. Try the step $0.02\,(4,-3)=(0.08,-0.06)$: $L=5+0.048-0.048=5$ exactly, while the true value is $\sqrt{25.01}\approx5.001$. The estimate predicts no first-order change, and the real change is only $0.001$, which is second order. Sliding along such a direction is walking along a level curve of $f$; Day 2 makes this precise.

### 8. Small errors in two inputs

If a rectangle is measured as $5$ by $8$ with each side possibly $0.1$ too long, its area $A=xy$ has $A_x=y=8$ and $A_y=x=5$, so $\Delta A\approx 8(0.1)+5(0.1)=1.3$. The exact change is $5.1\cdot8.1-40=1.31$. The missing $0.01$ is the product $\Delta x\,\Delta y$, a second-order term the tangent plane ignores. This is how tolerances combine: each input's error is multiplied by the sensitivity $f_x$ or $f_y$ of the output to that input, and the products add.

### 9. Check it by computer

```python
import numpy as np

f = lambda x, y: np.hypot(x, y)            # distance from the origin
a, b = 3.0, 4.0
fx, fy = a / f(a, b), b / f(a, b)          # 3/5 and 4/5
for s in (1.0, 0.5, 0.25):
    dx, dy = 0.1 * s, -0.1 * s
    L = f(a, b) + fx * dx + fy * dy
    print(s, L, f(a + dx, b + dy), abs(L - f(a + dx, b + dy)))
h = 1e-6
print((f(a + h, b) - f(a - h, b)) / (2 * h), fx)   # central difference for f_x
```

The three errors fall by a factor close to $4$ each time the step is halved, and the central difference reproduces $f_x=0.6$.

## Today's work

<!-- plan:start -->
**Watch:** W05V1 and W05V2. **Read:** the Session 26 and 27 reading PDFs (page counts not verified). Practice: Session 26 problems and solutions.

**Task.** Let $f(x,y)=x^2y+3y$. (a) Find $f_x$ and $f_y$. (b) Write the tangent-plane approximation at $(1,2)$. (c) Use it to estimate $f(1.1,1.9)$ and compare with the exact value. (d) What happens to the estimate if $x$ and $y$ move in a direction along which $f$ does not change to first order?

**Check.** (a) $f_x=2xy$, $f_y=x^2+3$. (b) $f(1,2)=8$, $f_x=4$, $f_y=4$, so $f\approx8+4(x-1)+4(y-2)$. (c) $8+0.4-0.4=8.0$; the exact value is $1.21\cdot1.9+5.7=7.999$, error $0.001$. (d) The estimate stays at $8$; such a direction is perpendicular to the gradient $(4,4)$, for example $(1,-1)$.

**Keep:** The tangent-plane formula and the sentence "partial derivatives are the slopes along the axes".
<!-- plan:end -->


## Practice with solutions

Work each problem on paper before opening the solution.

**A1 (routine).** Let $f(x,y)=x^3y-2xy^2+y$. Find $f_x$ and $f_y$, write the tangent-plane approximation at $(2,1)$, and estimate $f(2.1,0.9)$. Compare with the exact value.

<details markdown="1">
<summary>Solution</summary>

$f_x=3x^2y-2y^2$ and $f_y=x^3-4xy+1$. At $(2,1)$: $f=8-4+1=5$, $f_x=12-2=10$, $f_y=8-8+1=1$. So $L=5+10(x-2)+(y-1)$ and $L(2.1,0.9)=5+1-0.1=5.9$. Exact: $9.261(0.9)-2(2.1)(0.81)+0.9=8.3349-3.402+0.9=5.8329$. The error is $0.0671$, larger than in the lessons because the slope $f_x=10$ is steep and the step $0.1$ is not tiny.

</details>

**A2 (routine).** For $f(x,y)=\ln(x^2+y^2)$ find $f_x$ and $f_y$ at $(1,2)$ and estimate $f(1.1,1.9)$. Compare with $\ln4.82\approx1.57277$.

<details markdown="1">
<summary>Solution</summary>

$f_x=\dfrac{2x}{x^2+y^2}=\tfrac25$ and $f_y=\dfrac{2y}{x^2+y^2}=\tfrac45$ at $(1,2)$, and $f(1,2)=\ln5\approx1.60944$. Then $L(1.1,1.9)=\ln5+\tfrac25(0.1)+\tfrac45(-0.1)=\ln5-0.04\approx1.56944$. The error is $L-f\approx-0.00333$.

</details>

**B1 (standard).** A cylinder has volume $V=\pi r^2h$. The radius is $3$ and the height is $10$. If $r$ grows by $1\%$ and $h$ shrinks by $2\%$, estimate the relative change $\Delta V/V$ with the tangent plane, and compare with the exact relative change.

<details markdown="1">
<summary>Solution</summary>

$V_r=2\pi rh$ and $V_h=\pi r^2$, so $\Delta V\approx2\pi rh\,\Delta r+\pi r^2\,\Delta h$. Divide by $V=\pi r^2h$: $\dfrac{\Delta V}{V}\approx2\dfrac{\Delta r}{r}+\dfrac{\Delta h}{h}=2(0.01)+(-0.02)=0$. To first order the volume does not change. Exactly, $V_{\text{new}}/V=1.01^2\cdot0.98=0.999698$, a change of $-0.0302\%$. The gap is the second-order effect.

</details>

**C1 (stretch: a direction with no first-order change).** For $f(x,y)=x^2y$ at $(1,3)$, find a direction $(\Delta x,\Delta y)$ along which the tangent-plane estimate does not change. For the steps $t(\Delta x,\Delta y)$ with $t=0.1$ and $t=0.01$, compute the true change of $f$ and describe how it depends on $t$.

<details markdown="1">
<summary>Solution</summary>

$f_x=2xy=6$ and $f_y=x^2=1$ at $(1,3)$. The condition $6\,\Delta x+\Delta y=0$ gives $(\Delta x,\Delta y)=(1,-6)$. The true change is $f(1+t,3-6t)-3=(1+t)^2(3-6t)-3=-9t^2-6t^3$. For $t=0.1$ this is $-0.096$ and for $t=0.01$ it is $-0.000906$. Reducing $t$ by a factor $10$ reduces the change by about $100$: the change is proportional to $t^2$, so it is second order.

</details>

**D1 (find the error).** A student approximates $f(x,y)=x^2+y^2$ near $(1,2)$ and writes "$f(1.1,2.1)\approx2(0.1)+4(0.1)=0.6$." The exact value is $5.62$. What went wrong, and what is the correct estimate?

<details markdown="1">
<summary>Solution</summary>

The student computed only the change $\Delta f\approx f_x\Delta x+f_y\Delta y$ and forgot the starting value $f(1,2)=5$. The tangent-plane approximation is $L=f(1,2)+f_x\Delta x+f_y\Delta y=5+0.6=5.6$, which is off by $0.02$ from the exact $5.62$. A quick sanity check would have caught it: $f$ is near $5$ close to $(1,2)$, not near $0.6$.

</details>

**E1 (transfer: resistors in parallel).** Two resistors in parallel have resistance $R=\dfrac{R_1R_2}{R_1+R_2}$. At $R_1=2$ and $R_2=3$ find $R$, $\partial R/\partial R_1$ and $\partial R/\partial R_2$, and estimate $R$ when the values become $2.1$ and $2.9$.

<details markdown="1">
<summary>Solution</summary>

$R=\tfrac65=1.2$. By the quotient rule, $\dfrac{\partial R}{\partial R_1}=\dfrac{R_2(R_1+R_2)-R_1R_2}{(R_1+R_2)^2}=\dfrac{R_2^2}{(R_1+R_2)^2}=\dfrac9{25}=0.36$, and by symmetry $\dfrac{\partial R}{\partial R_2}=\dfrac{R_1^2}{(R_1+R_2)^2}=\dfrac4{25}=0.16$. Then $R\approx1.2+0.36(0.1)+0.16(-0.1)=1.22$. The exact value is $\tfrac{6.09}{5}=1.218$.

</details>

## Common mistakes

- **Leaving out $f(a,b)$.** The tangent plane starts at the height of the surface. A sign that this happened: an estimate of $0.6$ for a function that is about $5$ nearby. Always ask whether the answer is close to $f(a,b)$.
- **Evaluating the partials at the wrong point.** $f_x$ and $f_y$ in $L$ are numbers, evaluated at $(a,b)$, not at the target point $(x,y)$.
- **Differentiating the other variable too.** In $f_x$ the variable $y$ is a constant. If an $x$ appears in the answer that should have vanished, or a factor of $y$ is missing after the product rule, recheck which variable moves.
- **Expecting the estimate to be exact.** $L$ is exact only for a plane. The error is about the square of the step; test by halving the step.
- **Confusing a zero partial with a flat surface.** $f_x=0$ says the slice in the $x$ direction is level at that point, not that the surface is level in every direction.

## Why it matters

Training a model means changing many parameters at once, and the first thing to know is how the loss responds to a small change in each of them separately: those responses are the partial derivatives (Train). A robot arm's hand position responds to each joint angle in the same way, and the response to two joints moving together is the sum of the two separate responses to first order (Rob, Ctrl). Tolerance calculations in hardware and simulation use $\Delta f\approx f_x\Delta x+f_y\Delta y$ to see which input error matters most (HW, Sim). Day 2 packs all the partials into one vector, the gradient.

## Self-test

1. For $f(x,y)=x^2y^3$, what are $f_x$ and $f_y$ at $(2,1)$, and what is $L$?
2. A student's tangent-plane estimate is $0.9$ and the function is close to $7$ near the point. What probably went wrong?
3. The error of an estimate with step $0.2$ is $0.08$. About what error do you expect with step $0.05$?
4. At a point where $f_x=3$ and $f_y=-1$, find a step direction along which the first-order change is zero.
5. Do $f_{xy}$ and $f_{yx}$ agree for $f(x,y)=x^2y^3$? Compute both.

<details markdown="1">
<summary>Answers</summary>

1. $f_x=2xy^3=4$ and $f_y=3x^2y^2=12$ at $(2,1)$, with $f(2,1)=4$. So $L=4+4(x-2)+12(y-1)$.
2. The constant $f(a,b)\approx7$ was left out, so only the change was reported.
3. The step is four times smaller, so the error is about sixteen times smaller: $0.08/16=0.005$.
4. $3\,\Delta x-\Delta y=0$, so $(\Delta x,\Delta y)=(1,3)$.
5. $f_{xy}=\partial_y(2xy^3)=6xy^2$ and $f_{yx}=\partial_x(3x^2y^2)=6xy^2$. They agree.

</details>

## Teacher's notes

<details markdown="1">
<summary>Teacher's notes</summary>

**Emphasise.** The partial derivative is a one-variable derivative of a slice, nothing more. Students who see it that way do not need new rules. Then make the tangent plane the sum of two one-variable linearisations, and keep the constant term in view. The formal point of the day is that differentiability means the error is small compared with the step (Definition 5.3), and that continuous partial derivatives guarantee it (Theorem 5.5); the proof is the mean value theorem used once per variable.

**Board plan (about 25 minutes of the Open and Read blocks).** Draw Figure 5.1 by hand: the wall $y=1$, the curve, the tangent line, then the same for $x=1$. Write $f_x$ and $f_y$ under the two pictures. Then write $L$ and substitute the numbers of the worked example in section 4. Finish by doing the step-halving test for the cone and writing the ratio $4$ on the board.

**Ask.** Before any algebra: "If $f_x=0$ at a point, what can you say about $f$ along the $x$ axis, and what can you not say?" Ask for the sign of the error before computing it, using the picture of the dome.

**Spot the misconception.** Walk the room during the Task. A student whose estimate is far from $f(a,b)$ has dropped the constant. A student who writes $\Delta x$ with the wrong sign has confused the target point with the base point. Ask them to substitute $(x,y)=(a,b)$ into $L$ and see what comes out.

**If time is short.** State Theorems 5.2 and 5.5 and skip their proofs, but show the example $xy/(x^2+y^2)$ so that the hypothesis of Theorem 5.5 has a reason. Do A1, B1 and D1 in class and set C1 and E1 for the next day. Keep section 7: Day 2 depends on it.

</details>

## Go further

- Show that the tangent plane to $z=f(x,y)$ at $(a,b,f(a,b))$ is perpendicular to the vector $(f_x,f_y,-1)$, by checking that every step within the plane has zero dot product with it.
- Theorem 5.2 needs continuous second partial derivatives. For $f(x,y)=\dfrac{xy(x^2-y^2)}{x^2+y^2}$ with $f(0,0)=0$, use Definition 5.1 to find $f_x(0,y)=-y$ and $f_y(x,0)=x$, and deduce $f_{xy}(0,0)=-1$ while $f_{yx}(0,0)=1$.
- Extend the approximation to three inputs: for $f(x,y,z)=xyz$ at $(1,2,3)$ write $f\approx f(1,2,3)+f_x\Delta x+f_y\Delta y+f_z\Delta z$ and estimate $f(1.1,1.9,3.1)$. The exact value is $6.479$.
