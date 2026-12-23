# Day 4: Double Integrals and Polar Coordinates

**Today's question.** How do you add up a quantity spread over a region of the plane, and why does a disk need a different small piece of area from a square?

**By the end of today you can:**

- compute a double integral over a rectangle as an iterated integral and choose the order that is easier;
- set up the limits for a non-rectangular region by slicing it, and reverse the order of integration when one order has no formula;
- derive $dA=r\,dr\,d\theta$ from the area of a small polar cell;
- convert a disk, annulus or sector, and an integrand containing $x^2+y^2$, to polar coordinates and evaluate;
- check a result against an area, a volume or a symmetry argument.

**You need.** The definite integral as a limit of sums (Week 4, Day 4: Numerical Integration) and single-variable antiderivatives. The unit circle, $\cos^2\theta+\sin^2\theta=1$ (Week 1, Day 2: Trigonometry on the Unit Circle). The Jacobian determinant (Day 2).

## Study notes

### 1. The integral as a sum over a region

Let $f(x,y)\ge0$ be a height above the rectangle $R=[a,b]\times[c,d]$. Cut $R$ into small rectangles of area $\Delta A=\Delta x\,\Delta y$ and over each build a thin box with the height of $f$ at a sample point. The total volume of the boxes is the sum $\sum f(x_i,y_j)\,\Delta A$, and the **double integral** is its limit as the boxes shrink:
$$\iint_Rf\,dA=\lim\sum f(x_i,y_j)\,\Delta x\,\Delta y.$$
It is the volume under the surface (or, if $f$ takes both signs, the signed volume). With $f=1$ it is the area of $R$.

> **Definition 5.24 (Double integral).** Let $f$ be a bounded function on the rectangle $R=[a,b]\times[c,d]$. Divide $[a,b]$ into $m$ equal pieces of width $\Delta x$ and $[c,d]$ into $n$ equal pieces of width $\Delta y$, and choose a sample point $(x_{ij}^*,y_{ij}^*)$ in each of the $mn$ small rectangles. If the Riemann sums $\sum_{i,j}f(x_{ij}^*,y_{ij}^*)\,\Delta x\,\Delta y$ tend to one and the same number as $m,n\to\infty$, whatever sample points are chosen, then $f$ is integrable on $R$ and that number is the double integral $\iint_Rf\,dA$. For a bounded region $D$ inside $R$, let $\tilde f$ equal $f$ on $D$ and $0$ outside $D$, and define $\iint_Df\,dA=\iint_R\tilde f\,dA$. The area of $D$ is $\iint_D1\,dA$.

A continuous function on a closed rectangle is integrable, and so is a continuous function on a region bounded by finitely many graphs of continuous functions, such as every region in this week. Both facts are stated without proof; they belong to a course in analysis. Two properties follow straight from the sums: the integral is linear, and $f\le g$ on $D$ gives $\iint_Df\,dA\le\iint_Dg\,dA$. In particular, for $f\ge0$ an integral over a larger region is at least as large, because the extended function $\tilde f$ can only grow. Resource W05V8 covers the iterated form below with examples; the table lists a recitation on regions of integration as optional.

### 2. Iterated integrals

To evaluate the limit, slice the solid. At each $x$ the slice is a flat shape whose area is a one-variable integral, $A(x)=\int_c^df(x,y)\,dy$, and adding up the slices gives the volume:
$$\iint_Rf\,dA=\int_a^b\!\left(\int_c^df(x,y)\,dy\right)dx.$$
Slicing the other way should give the same volume. Fubini's theorem says both orders give the double integral of Definition 5.24.

> **Theorem 5.25 (Fubini's theorem).** (i) If $f$ is continuous on $R=[a,b]\times[c,d]$, then
>
> $$\iint_Rf\,dA=\int_a^b\!\Bigl(\int_c^df(x,y)\,dy\Bigr)dx=\int_c^d\!\Bigl(\int_a^bf(x,y)\,dx\Bigr)dy.$$
>
> (ii) If $g_1\le g_2$ are continuous on $[a,b]$, $D=\{(x,y):a\le x\le b,\ g_1(x)\le y\le g_2(x)\}$ and $f$ is continuous on $D$, then
>
> $$\iint_Df\,dA=\int_a^b\!\int_{g_1(x)}^{g_2(x)}f(x,y)\,dy\,dx,$$
>
> and the same holds with the roles of $x$ and $y$ exchanged.

Theorem 5.25 is stated without proof. Its proof needs the theory of the Riemann integral in two variables and is not in this week's resources; W05V8 works examples of both parts. Work from the inside out. In the inner integral the outer variable is a constant.

**Example 1.** $\displaystyle\iint_{[0,2]\times[0,3]}xy^2\,dA=\int_0^2\!\int_0^3xy^2\,dy\,dx$. Inner: $x\left[\tfrac{y^3}3\right]_0^3=9x$. Outer: $\int_0^29x\,dx=9\cdot2=18$. When $f$ is a product $g(x)h(y)$ on a rectangle the integral is the product $\int g\cdot\int h=2\cdot9$, a quick check.

**Example 2: choose the order.** $\displaystyle\iint_{[0,1]^2}x\,e^{xy}\,dA$. Integrate in $y$ first: $\int_0^1xe^{xy}\,dy=\bigl[e^{xy}\bigr]_{y=0}^{y=1}=e^x-1$, because $x$ is constant and $\frac{d}{dy}e^{xy}=xe^{xy}$. Then $\int_0^1(e^x-1)\,dx=e-2\approx0.718$. In the other order the inner integral $\int xe^{xy}\,dx$ needs integration by parts. Look at both orders before you start.

### 3. Other regions: slice the region first

For a region that is not a rectangle, let the inner limits depend on the outer variable, as in Theorem 5.25(ii). **Rule: sketch the region. The outer variable runs between its extreme values; for each fixed value of it, the inner variable runs between the two boundary curves.**

**Example 3.** $\displaystyle\iint_Txy\,dA$ over the triangle $T$ with $0\le y\le x\le1$. For fixed $x$, $y$ runs from $0$ to $x$:
$$\int_0^1\!\int_0^xxy\,dy\,dx=\int_0^1x\cdot\frac{x^2}2\,dx=\int_0^1\frac{x^3}2\,dx=\frac18.$$

**Example 4: reversing the order.** Evaluate $\displaystyle\int_0^1\!\int_x^1e^{y^2}\,dy\,dx$. The inner integral has no elementary formula. Sketch the region: $0\le x\le1$ and $x\le y\le1$ is the triangle with corners $(0,0)$, $(0,1)$, $(1,1)$. Slice it the other way, with $y$ outer from $0$ to $1$ and $x$ from $0$ to $y$ (Figure 5.7):
$$\int_0^1\!\int_0^ye^{y^2}\,dx\,dy=\int_0^1ye^{y^2}\,dy=\Bigl[\tfrac12e^{y^2}\Bigr]_0^1=\frac{e-1}2\approx0.859.$$
The inner integral is now over $x$ with $e^{y^2}$ constant, and the extra factor $y$ is exactly what makes the outer integral possible.

![Two copies of a right triangle with corners at the origin, at the top left and at the top right; the left copy is cut into vertical strips running from the diagonal up to the top edge and the right copy into horizontal strips running from the left edge to the diagonal](../../assets/figures/w05/d4-regions.svg)

*Figure 5.7. The triangle $0\le x\le y\le1$ sliced in the two possible orders. Slices at fixed $x$ (left) lead to the inner integral $\int_x^1e^{y^2}dy$, which has no formula; slices at fixed $y$ (right) lead to $\int_0^ye^{y^2}dx=ye^{y^2}$.*

### 4. Polar coordinates and the area element

A point of the plane can be given by its distance $r\ge0$ from the origin and the angle $\theta$ from the positive $x$ axis.

> **Definition 5.26 (Polar coordinates; polar rectangle).** Numbers $r\ge0$ and $\theta$ are polar coordinates of the point $(x,y)$ if $x=r\cos\theta$ and $y=r\sin\theta$. Then $r=\sqrt{x^2+y^2}$, and for $(x,y)\neq(0,0)$ the angle $\theta$ is unique in $[0,2\pi)$. A polar rectangle is the set of points with polar coordinates $r_1\le r\le r_2$ and $\theta_1\le\theta\le\theta_2$, where $0\le r_1\le r_2$ and $0\le\theta_2-\theta_1\le2\pi$.

A disk of radius $R$ is the polar rectangle $0\le r\le R$, $0\le\theta\le2\pi$; an integrand with $x^2+y^2=r^2$ becomes a function of $r$ alone. That is why polar coordinates are the tool for round regions.

But the small cells are not squares, and area must be recomputed.

> **Proposition 5.27 (Area of a polar rectangle).** The polar rectangle with $0\le r_1\le r_2$ and $0\le\theta_2-\theta_1\le2\pi$ has area
>
> $$\tfrac12(r_2^2-r_1^2)\,\Delta\theta=\bar r\,\Delta r\,\Delta\theta,\qquad\Delta r=r_2-r_1,\quad\Delta\theta=\theta_2-\theta_1,\quad\bar r=\tfrac12(r_1+r_2).$$

*Proof.* A sector of radius $\rho$ and angle $\Delta\theta$ is the fraction $\Delta\theta/(2\pi)$ of a disk of area $\pi\rho^2$, so its area is $\tfrac12\rho^2\Delta\theta$. The polar rectangle is the sector of radius $r_2$ with the sector of radius $r_1$ removed, so its area is $\tfrac12(r_2^2-r_1^2)\Delta\theta=\tfrac12(r_1+r_2)(r_2-r_1)\Delta\theta$. $\square$

Here $\bar r$ is the mean radius of the cell. Cut a region into small polar rectangles: each has area exactly $\bar r\,\Delta r\,\Delta\theta$, so a sum of $f$ times area over the cells, with $f$ sampled at the mean radius, is at the same time a sum over small pieces of the region and a Riemann sum, in the variables $r$ and $\theta$, for the integral of $f(r\cos\theta,r\sin\theta)\,r$. In the limit of small cells, $\bar r\to r$ and $dA=r\,dr\,d\theta$.

> **Theorem 5.28 (Double integrals in polar coordinates).** Let $0\le\theta_2-\theta_1\le2\pi$, let $h_1\le h_2$ be continuous functions on $[\theta_1,\theta_2]$ with $h_1\ge0$, let $D$ be the region of points with polar coordinates $\theta_1\le\theta\le\theta_2$, $h_1(\theta)\le r\le h_2(\theta)$, and let $f$ be continuous on $D$. Then
>
> $$\iint_Df\,dA=\int_{\theta_1}^{\theta_2}\!\int_{h_1(\theta)}^{h_2(\theta)}f(r\cos\theta,\,r\sin\theta)\;r\,dr\,d\theta.$$

Theorem 5.28 is stated with the reason above rather than a full proof: showing that sums over polar rectangles converge to the integral of Definition 5.24, which uses ordinary rectangles, needs more theory. W05R4 treats $dA=r\,dr\,d\theta$ and the Jacobian determinant, and Day 5 shows that the theorem is a special case of the change-of-variables formula. In short:
$$\boxed{\,dA=r\,dr\,d\theta\,}$$
Figure 5.8 shows two cells with the same $\Delta r$ and $\Delta\theta$: the outer one covers more than twice the area of the inner one, in proportion to $\bar r$. The extra factor $r$ is the arc length $r\,d\theta$ of a step in the angle: a step $d\theta$ is a long move far from the origin and a short one near it. It is the Jacobian determinant of Day 2 again: the polar map has Jacobian columns $(\cos\theta,\sin\theta)^\top$ and $(-r\sin\theta,\,r\cos\theta)^\top$, whose determinant is $r\cos^2\theta+r\sin^2\theta=r$.

![A quarter-plane polar grid with two shaded cells of equal radial width and equal angular width, a small orange one near the origin and a larger teal one farther out, labelled with their areas 0.192 and 0.416](../../assets/figures/w05/d4-polar-cell.svg)

*Figure 5.8. Two polar cells with $\Delta r=0.4$ and $\Delta\theta=0.4$. By the formula $\bar r\,\Delta r\,\Delta\theta$ their areas are $1.2\cdot0.16=0.192$ and $2.6\cdot0.16=0.416$.*

**Example 5: a paraboloid cap.** The surface $z=4-x^2-y^2$ lies above the disk $x^2+y^2\le4$ (where $z\ge0$). Its volume is
$$\iint(4-x^2-y^2)\,dA=\int_0^{2\pi}\!\int_0^2(4-r^2)\,r\,dr\,d\theta=2\pi\left[2r^2-\tfrac{r^4}4\right]_0^2=2\pi\,(8-4)=8\pi\approx25.13.$$
The $\theta$ integral just gives $2\pi$ because nothing depends on $\theta$. *Check:* a cylinder of the same base and height $4$ has volume $16\pi$, and the cap holds half of it, which is what a paraboloid should do.

**Example 6: a sector.** $\iint xy\,dA$ over the quarter disk $x,y\ge0$, $x^2+y^2\le4$. In polar form $xy=r^2\cos\theta\sin\theta$, with $0\le r\le2$ and $0\le\theta\le\pi/2$:
$$\int_0^{\pi/2}\!\cos\theta\sin\theta\,d\theta\int_0^2r^2\cdot r\,dr=\tfrac12\cdot4=2.$$
Here $\int_0^{\pi/2}\sin\theta\cos\theta\,d\theta=\bigl[\tfrac12\sin^2\theta\bigr]_0^{\pi/2}=\tfrac12$ and $\int_0^2r^3dr=4$. The $r$ from $dA$ is what turns $r^2$ into $r^3$.

**Example 7: an annulus.** For the ring $1\le r\le3$, $\iint\dfrac{dA}{x^2+y^2}=\int_0^{2\pi}\!\int_1^3\dfrac1{r^2}\,r\,dr\,d\theta=2\pi\ln3\approx6.90$. The factor $r$ cancels one power of $r$ and leaves a logarithm (natural, as always in this course).

**What goes wrong without $r$.** If you integrate $\iint(4-r^2)\,dr\,d\theta$ over the same disk, you get $2\pi(8-\tfrac83)=\tfrac{32\pi}3\approx33.5$, not $8\pi\approx25.1$. The wrong answer is too big because it counts the area near the origin, where cells are small, as if it were as large as the area far out.

### 5. Check it by computer

```python
import numpy as np

def mid(n, a, b):                          # midpoints of n equal cells on [a, b]
    return a + (np.arange(n) + 0.5) * (b - a) / n
for n in (2, 4, 8):
    X, Y = np.meshgrid(mid(n, 0, 1), mid(n, 0, 1))
    print(n, (X**2 + Y**2).sum() / n**2)               # tends to 2/3
n = 400
Rr, T = np.meshgrid(mid(n, 0, 2), mid(n, 0, 2 * np.pi))
cell = (2 / n) * (2 * np.pi / n)
print(((4 - Rr**2) * Rr).sum() * cell, 8 * np.pi)      # with the factor r
print((4 - Rr**2).sum() * cell, 32 * np.pi / 3)        # without it: wrong
```

The midpoint sums for $\iint_{[0,1]^2}(x^2+y^2)\,dA=\tfrac23$ approach it as the grid refines. In polar coordinates the sum with the factor $r$ reproduces $8\pi$ and the sum without it reproduces the wrong value $32\pi/3$.

## Today's work

<!-- plan:start -->
**Watch:** W05V8 and W05V9. **Read:** W05R4 (section 1) and the Session 50 reading. Practice: Problem Set 7 problems on double integrals and polar coordinates.

**Task.** (a) Compute $\iint_{[0,1]^2}(x+y)\,dA$. (b) Find the area of the disk of radius $2$ in polar coordinates. (c) Compute $\iint_{x^2+y^2\le1}(x^2+y^2)\,dA$ and explain the role of the factor $r$ in $dA=r\,dr\,d\theta$.

**Check.** (a) $\int_0^1\!\int_0^1(x+y)\,dy\,dx=\tfrac12+\tfrac12=1$. (b) $\int_0^{2\pi}\!\int_0^2r\,dr\,d\theta=2\pi\cdot2=4\pi\approx12.566$. (c) $\int_0^{2\pi}\!\int_0^1r^2\cdot r\,dr\,d\theta=2\pi\cdot\tfrac14=\tfrac\pi2\approx1.571$. The factor $r$ is the Jacobian determinant from Day 2: a small step $d\theta$ covers arc length $r\,d\theta$.

**Keep:** The conversion rule $dA=r\,dr\,d\theta$ and the integration limits for a disk.
<!-- plan:end -->


## Practice with solutions

Work each problem on paper before opening the solution.

**A1 (routine).** Compute $\displaystyle\iint_{[1,3]\times[0,2]}(x^2+y)\,dA$.

<details markdown="1">
<summary>Solution</summary>

Integrate term by term over the rectangle, remembering the other variable's interval length. $\int_1^3x^2dx\cdot2=\tfrac{26}3\cdot2=\tfrac{52}3$ and $\int_0^2y\,dy\cdot2=2\cdot2=4$. The total is $\tfrac{52}3+4=\tfrac{64}3\approx21.33$.

</details>

**A2 (routine).** Compute $\iint y\,dA$ over the region $0\le x\le2$, $0\le y\le x^2$.

<details markdown="1">
<summary>Solution</summary>

For fixed $x$, $y$ runs from $0$ to $x^2$: $\int_0^2\!\int_0^{x^2}y\,dy\,dx=\int_0^2\frac{x^4}2\,dx=\frac12\cdot\frac{32}5=\frac{16}5=3.2$.

</details>

**B1 (standard).** Evaluate $\displaystyle\int_0^2\!\int_{y/2}^1e^{x^2}\,dx\,dy$ by reversing the order.

<details markdown="1">
<summary>Solution</summary>

The region is $0\le y\le2$, $y/2\le x\le1$, the triangle with corners $(0,0)$, $(1,0)$ and $(1,2)$. Sliced the other way, for each $x$ from $0$ to $1$ the variable $y$ runs from $0$ to $2x$, since $x\ge y/2$ means $y\le2x$. So the integral is $\int_0^1\!\int_0^{2x}e^{x^2}\,dy\,dx=\int_0^12x\,e^{x^2}\,dx=\bigl[e^{x^2}\bigr]_0^1=e-1\approx1.718$.

</details>

**B2 (standard, polar).** Compute $\displaystyle\iint_{1\le x^2+y^2\le9}\frac{dA}{x^2+y^2}$ and check that it is positive and smaller than the area of the ring times the largest value of the integrand.

<details markdown="1">
<summary>Solution</summary>

In polar form the integral is $\int_0^{2\pi}\!\int_1^3\frac1{r^2}\,r\,dr\,d\theta=2\pi\ln3\approx6.903$. The ring has area $\pi(9-1)=8\pi\approx25.1$ and the integrand is at most $1$ (at $r=1$), so the integral must be below $25.1$, and it is. It is also above $8\pi/9\approx2.79$, the area times the smallest value $\tfrac19$.

</details>

**C1 (stretch: the cardioid).** The curve $r=1+\cos\theta$, $0\le\theta\le2\pi$, bounds a heart-shaped region. Find its area as $\iint dA$ in polar coordinates.

<details markdown="1">
<summary>Solution</summary>

For each $\theta$, $r$ runs from $0$ to $1+\cos\theta$. Area $=\int_0^{2\pi}\!\int_0^{1+\cos\theta}r\,dr\,d\theta=\int_0^{2\pi}\tfrac12(1+\cos\theta)^2d\theta$. Expand: $(1+\cos\theta)^2=1+2\cos\theta+\cos^2\theta$, and over a full period $\int1=2\pi$, $\int2\cos\theta=0$, $\int\cos^2\theta=\pi$. So the area is $\tfrac12(2\pi+\pi)=\tfrac{3\pi}2\approx4.712$.

</details>

**D1 (find the error).** A student finds the area of the sector $0\le r\le3$, $0\le\theta\le\pi/3$ as $\int_0^{\pi/3}\!\int_0^3dr\,d\theta=3\cdot\tfrac\pi3=\pi$. Find the mistake without redoing the integral, and give the correct area.

<details markdown="1">
<summary>Solution</summary>

The sector is one sixth of the disk of radius $3$, whose area is $9\pi$, so the area should be $\tfrac{9\pi}6=\tfrac{3\pi}2\approx4.712$. The student left out the factor $r$ of $dA=r\,dr\,d\theta$. Correct: $\int_0^{\pi/3}\!\int_0^3r\,dr\,d\theta=\tfrac\pi3\cdot\tfrac92=\tfrac{3\pi}2$.

</details>

**E1 (transfer: the mean of $x^2$ on a disk).** A point is chosen with equal chance anywhere on the disk $x^2+y^2\le4$. Its average $x^2$ is $\dfrac{1}{\text{area}}\iint x^2\,dA$. Find it.

<details markdown="1">
<summary>Solution</summary>

$\iint x^2dA=\int_0^{2\pi}\!\int_0^2r^2\cos^2\theta\,r\,dr\,d\theta=\int_0^{2\pi}\cos^2\theta\,d\theta\cdot\int_0^2r^3dr=\pi\cdot4=4\pi$. The area is $4\pi$, so the mean of $x^2$ is $1$. By symmetry the mean of $y^2$ is also $1$, and the mean of $x^2+y^2$ is $2$, which agrees with $\iint r^2\,dA/(4\pi)=2\pi\cdot4/(4\pi)=2$.

</details>

## Common mistakes

- **Forgetting the factor $r$.** Writing $dA=dr\,d\theta$ treats polar cells as unit squares. A sign that this happened: a result that depends too little on the radius, or an area that is not $\pi R^2$ for a disk. Always check with the area of a disk.
- **Wrong order of limits.** In an iterated integral the inner limits may depend on the outer variable, but the outer limits must be constants. If a variable appears in the limits of its own integral, something is wrong.
- **Not sketching the region.** The limits come from the picture. A student who writes limits from the formula alone often swaps inner and outer variables after reversing the order.
- **Using polar limits for a disk not centred at the origin.** The simple limits $0\le r\le R$ need the centre at the origin.
- **Treating a non-product integrand as a product.** $\iint(x+y)\,dA$ over a rectangle is not $\int x\,dx\cdot\int y\,dy$. Only a product $g(x)h(y)$ splits.

## Why it matters

A double integral is how a quantity spread over a region is added up: the probability that two measurements fall in a region is an integral of their joint density over it (Inf, Sim), and the total mass or the second moment of a plate is an integral of a density (Rob, Sim). Polar coordinates matter because many densities and regions are round: the next day uses them to evaluate $\int e^{-x^2}dx$, which fixes the constant of the normal density that appears in the statistics weeks (Train, Inf). The factor $r$ is also the first example of the Jacobian determinant acting as an area-scaling factor.

## Self-test

1. Compute $\displaystyle\iint_{[0,1]\times[0,2]}6x^2y\,dA$.
2. Give the limits for the triangle with corners $(0,0)$, $(2,0)$, $(2,2)$ in both orders.
3. What are the polar limits for the upper half of the disk of radius $3$?
4. What is $dA$ in polar coordinates, and what does the factor $r$ stand for?
5. Find the area of the sector $0\le r\le2$, $0\le\theta\le\pi/2$ by integration.

<details markdown="1">
<summary>Answers</summary>

1. $6\cdot\tfrac13\cdot\int_0^2y\,dy=6\cdot\tfrac13\cdot2=4$.
2. The triangle is $0\le y\le x\le2$. With $x$ outer: $0\le x\le2$ and $0\le y\le x$. With $y$ outer: $0\le y\le2$ and $y\le x\le2$.
3. $0\le r\le3$ and $0\le\theta\le\pi$.
4. $dA=r\,dr\,d\theta$. The factor $r$ is the length $r\,d\theta$ of the arc swept by a small angle $d\theta$ at radius $r$, and the Jacobian determinant of the polar map.
5. $\int_0^{\pi/2}\!\int_0^2r\,dr\,d\theta=\tfrac\pi2\cdot2=\pi$, a quarter of the disk of area $4\pi$.

</details>

## Teacher's notes

<details markdown="1">
<summary>Teacher's notes</summary>

**Emphasise.** A double integral is slicing: two single integrals, inside out. Then the one new idea of the day: small cells in polar coordinates are not squares, and the correct area is $\bar r\,\Delta r\,\Delta\theta$. Derive it from two sectors, as in Proposition 5.27; the derivation takes two lines and removes the need to memorise the factor. Say plainly which results are proved today (Proposition 5.27) and which are stated (Theorems 5.25 and 5.28), and why: the proofs need the theory of the integral, not new ideas about it.

**Board plan (about 30 minutes of the Open and Read blocks).** Sketch the triangle of Figure 5.7 and do both orders for Example 3. Then draw the two polar cells of Figure 5.8 and compute their areas by $\tfrac12(r_2^2-r_1^2)\Delta\theta$. End with the disk of radius $R$: $\int_0^{2\pi}\!\int_0^Rr\,dr\,d\theta=\pi R^2$.

**Ask.** "Which variable must have constant limits?" "If I forget $r$, what area do I get for a disk of radius $3$?" (It is $6\pi$ instead of $9\pi$; avoid radius $2$, where the two happen to coincide.) Ask for the sign and rough size of an integral before computing it.

**Spot the misconception.** A student whose disk area is not $\pi R^2$ forgot $r$. A student with $y$ in the limits of an outer integral confused the order. Ask for a sketch.

**If time is short.** Do A2, B1, B2 and D1 in class. Leave the cardioid and the mean over a disk for later. Do not skip Example 1 or Example 5: Fubini's theorem for a product on a rectangle and an integrand that depends only on $r$ are the two halves of Day 5's proof of the Gaussian integral.

</details>

## Go further

- Verify with the polar area element that the area of the annulus $r_1\le r\le r_2$ is $\pi(r_2^2-r_1^2)$, and that the volume of a ball of radius $R$ is $\tfrac43\pi R^3$ by doubling the volume under the hemisphere $z=\sqrt{R^2-r^2}$.
- Use Theorem 5.25(i) to show that for continuous $g$ on $[a,b]$ and $h$ on $[c,d]$, $\iint_{[a,b]\times[c,d]}g(x)h(y)\,dA=\int_a^bg(x)\,dx\cdot\int_c^dh(y)\,dy$. Day 5 uses this with $g=h=e^{-x^2}$.
- Compare the midpoint sum of section 5 on a $4\times4$ grid with the exact $\tfrac23$. How does the error behave when the number of cells in each direction doubles? Relate this to the error behaviour of the midpoint rule in Week 4.
