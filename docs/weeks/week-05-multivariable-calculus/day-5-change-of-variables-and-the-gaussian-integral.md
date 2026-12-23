# Day 5: Change of Variables and the Gaussian Integral

**Today's question.** When you describe a region in new coordinates, how do areas and integrals change, and how does that turn $\int_{-\infty}^{\infty}e^{-x^2}dx$, whose integrand has no elementary antiderivative, into an exact number?

**By the end of today you can:**

- compute the Jacobian determinant $\partial(x,y)/\partial(u,v)$ of a change of variables, and use $\dfrac{\partial(x,y)}{\partial(u,v)}\cdot\dfrac{\partial(u,v)}{\partial(x,y)}=1$ when the new variables are given in terms of the old;
- explain why a linear map multiplies every area by $\lvert\det M\rvert$, and use it to find the area of a parallelogram or an ellipse;
- evaluate a double integral after a change of variables with $dA_{xy}=\lvert\partial(x,y)/\partial(u,v)\rvert\,du\,dv$, and recognise $r\,dr\,d\theta$ as the polar case;
- prove $\int_{-\infty}^{\infty}e^{-x^2}dx=\sqrt\pi$, including the step that replaces squares by disks;
- rescale the result to $\int_{-\infty}^{\infty}e^{-c(x-\mu)^2}dx=\sqrt{\pi/c}$ and find the constant that turns a Gaussian into a probability density.

**You need.** The determinant of a $2\times2$ matrix and the area of the parallelogram spanned by its columns (Week 2, Day 2: Matrices as Maps and the Row and Column Pictures). The Jacobian matrix, its determinant as an area factor, and the chain rule (Day 2). Double integrals, Fubini's theorem and polar coordinates (Day 4). Substitution in a one-variable definite integral.

## Study notes

### 1. New coordinates for a region

Day 4 integrated over a disk by describing it in polar coordinates, where it becomes a rectangle, and paid for this with the factor $r$ in $dA=r\,dr\,d\theta$. Today the idea becomes general. Describe the region with new variables $(u,v)$ in which it is simple, and pay with a factor that measures how the map from $(u,v)$ to $(x,y)$ stretches area. Day 2 already named that factor: the determinant of the Jacobian.

> **Definition 5.29 (Change of variables; Jacobian determinant).** Let $W$ be a bounded region in the $(u,v)$ plane. A change of variables on $W$ is a map $T(u,v)=\bigl(x(u,v),\,y(u,v)\bigr)$ that is $C^1$ on an open set containing $W$ and one-to-one on the interior of $W$ (the points of $W$ not on its boundary). Its image $D=T(W)$ is a region in the $(x,y)$ plane. The Jacobian determinant of $T$ is
>
> $$\frac{\partial(x,y)}{\partial(u,v)}=\det J_T=\det\begin{pmatrix}x_u&x_v\\y_u&y_v\end{pmatrix}=x_u\,y_v-x_v\,y_u.$$

Polar coordinates are the example you know. The map $T(r,\theta)=(r\cos\theta,\,r\sin\theta)$ on $W=[0,R]\times[0,2\pi]$ is one-to-one on the interior $0<r<R$, $0<\theta<2\pi$; on the boundary it glues the edge $\theta=0$ to the edge $\theta=2\pi$ and squeezes the edge $r=0$ to one point. Its Jacobian determinant is $r$ (Day 4).

### 2. Linear maps multiply area by $\lvert\det M\rvert$

The simplest change of variables is linear, with a possible shift: $T(w)=Mw+c$ for a $2\times2$ matrix $M$. Week 2, Day 2 proved that $M$ sends the unit square to the parallelogram spanned by its columns, whose area is $\lvert\det M\rvert$. An integral needs more than one square: it needs every region.

> **Proposition 5.30 (Linear maps scale area by $\lvert\det M\rvert$).** Let $M$ be a real $2\times2$ matrix, $c\in\mathbb{R}^2$ and $T(w)=Mw+c$. If $W$ is a bounded region bounded by finitely many graphs of continuous functions, then the area of $T(W)$ is $\lvert\det M\rvert$ times the area of $W$.

*Proof.* Start with a rectangle $Q$ with a corner at $w_0$ and sides $p$ and $q$ along the axes: its points are $w_0+se_1+te_2$ with $0\le s\le p$ and $0\le t\le q$. Their images are the points $Mw_0+c+s\,Me_1+t\,Me_2$, a parallelogram with sides $p\,Me_1$ and $q\,Me_2$. A shift does not change area, so by the determinant-and-area result of Week 2, Day 2, its area is $\lvert\det(p\,Me_1,\;q\,Me_2)\rvert=pq\,\lvert\det M\rvert$, because multiplying a column by a number multiplies the determinant by that number.

If $\det M=0$, the columns of $M$ are parallel, $T$ sends the whole plane into a line, and $T(W)$ has area $0$, as claimed. If $\det M\neq0$, then $M$ is invertible and $T$ is one-to-one. Cover a square that contains $W$ with a grid of squares of side $h$. Apply Definition 5.24 to $f=1$ on $W$, choosing each sample point outside $W$ whenever the square allows it: the Riemann sum is then the total area $s_h$ of the grid squares contained in $W$. Choosing the sample points inside $W$ whenever possible gives the total area $S_h$ of the squares that meet $W$. Both sums tend to the area of $W$ as $h\to0$. The images of the squares contained in $W$ are parallelograms inside $T(W)$ that overlap only along edges, with total area $\lvert\det M\rvert\,s_h$; the images of the squares that meet $W$ cover $T(W)$, with total area $\lvert\det M\rvert\,S_h$. So
$$\lvert\det M\rvert\,s_h\le\text{area of }T(W)\le\lvert\det M\rvert\,S_h,$$
and letting $h\to0$ gives the result. $\square$

The sign of $\det M$ records whether $T$ reverses orientation (Week 2, Day 2). Area ignores orientation, hence the absolute value.

**Worked example 1 (a parallelogram).** Let $D$ be the parallelogram bounded by the lines $x+2y=0$, $x+2y=4$, $x-y=0$ and $x-y=3$. In the variables $u=x+2y$, $v=x-y$ it is the rectangle $0\le u\le4$, $0\le v\le3$ (Figure 5.9). The new variables are given in terms of the old, so solve for $x$ and $y$: $u+2v=3x$ and $u-v=3y$. So
$$T(u,v)=\Bigl(\frac{u+2v}3,\;\frac{u-v}3\Bigr),\qquad \frac{\partial(x,y)}{\partial(u,v)}=\det\begin{pmatrix}\tfrac13&\tfrac23\\\tfrac13&-\tfrac13\end{pmatrix}=-\tfrac19-\tfrac29=-\tfrac13.$$
By Proposition 5.30 the area of $D$ is $\tfrac13\cdot4\cdot3=4$.

*Check.* The corners of $D$ are the images of the corners of the rectangle: $T(0,0)=(0,0)$, $T(4,0)=(\tfrac43,\tfrac43)$, $T(0,3)=(2,-1)$ and $T(4,3)=(\tfrac{10}3,\tfrac13)$. The sides from the origin are $(\tfrac43,\tfrac43)^\top$ and $(2,-1)^\top$, and $\det\begin{pmatrix}4/3&2\\4/3&-1\end{pmatrix}=-\tfrac43-\tfrac83=-4$, so the area is $4$, as found.

![Left, a rectangle in the u-v plane divided into twelve unit squares with one square shaded; right, its image in the x-y plane, a slanted parallelogram divided into twelve smaller parallelograms by two families of parallel lines, with the image of the shaded square shaded and labelled one third](../../assets/figures/w05/d5-linear-map.svg)

*Figure 5.9. The change of variables $u=x+2y$, $v=x-y$. The rectangle $[0,4]\times[0,3]$ of the $(u,v)$ plane corresponds to the parallelogram $D$, and the grid lines of constant $u$ and constant $v$ to two families of parallel lines in $D$. Each cell of area $1$ on the left corresponds to a cell of area $\tfrac13=\lvert\partial(x,y)/\partial(u,v)\rvert$ on the right.*

### 3. The change-of-variables formula

For a map that is not linear, the image of a small rectangle is not a parallelogram, but it is close to one. Near a point $(u_0,v_0)$ the linearisation of Day 2 gives $T(u_0+s,v_0+t)\approx T(u_0,v_0)+J_T(u_0,v_0)\,(s,t)^\top$. So a rectangle with sides $\Delta u$ and $\Delta v$ is sent approximately to the parallelogram with sides $\Delta u$ times the first column of $J_T$ and $\Delta v$ times the second, whose area is $\lvert\det J_T\rvert\,\Delta u\,\Delta v$ by Proposition 5.30. Figure 5.4 of Day 2 shows such a cell next to its parallelogram. Adding $f$ times these areas over a grid gives a Riemann sum in the variables $(u,v)$.

> **Theorem 5.31 (Change of variables in a double integral).** Let $T:W\to D$ be a change of variables as in Definition 5.29, where $W$ and $D=T(W)$ are regions bounded by finitely many graphs of continuous functions, and let $f$ be continuous on $D$. Then
>
> $$\iint_Df(x,y)\,dx\,dy=\iint_Wf\bigl(x(u,v),\,y(u,v)\bigr)\,\Bigl\lvert\frac{\partial(x,y)}{\partial(u,v)}\Bigr\rvert\,du\,dv.$$

Theorem 5.31 is stated without proof. W05R4 presents it with the Jacobian determinant as the area factor. The argument above, a sum over small cells that are nearly parallelograms, is the reason for the factor; turning "nearly" into a limit needs a bound on the linearisation error that holds uniformly over the whole region, and that belongs to a course in analysis. In short,
$$\boxed{\,dA_{xy}=\Bigl\lvert\frac{\partial(x,y)}{\partial(u,v)}\Bigr\rvert\,du\,dv\,}$$
For polar coordinates the factor is $r$, and Theorem 5.31 gives Theorem 5.28 of Day 4. For a linear map and $f=1$ it is Proposition 5.30.

In Worked example 1 the new variables were given in terms of the old, and $x,y$ had to be solved for. That step can be skipped.

> **Proposition 5.32 (Jacobian determinant of the inverse map).** Let $T$ map an open set $O$ of the $(u,v)$ plane one-to-one onto an open set of the $(x,y)$ plane, and suppose that $T$ and its inverse $S:(x,y)\mapsto(u,v)$ are both $C^1$. Then at corresponding points
>
> $$\frac{\partial(x,y)}{\partial(u,v)}\cdot\frac{\partial(u,v)}{\partial(x,y)}=1.$$

*Proof.* $S(T(u,v))=(u,v)$ on $O$. The identity map has Jacobian $I$, so the chain rule (Theorem 5.13) gives $J_S\bigl(T(u,v)\bigr)\,J_T(u,v)=I$. For $2\times2$ matrices $\det(PQ)=\det P\,\det Q$, as you can check by multiplying out both sides; so $\det J_S\cdot\det J_T=\det I=1$. $\square$

In Worked example 1, $\dfrac{\partial(u,v)}{\partial(x,y)}=\det\begin{pmatrix}1&2\\1&-1\end{pmatrix}=-3$ comes straight from $u=x+2y$, $v=x-y$, and Proposition 5.32 gives $\dfrac{\partial(x,y)}{\partial(u,v)}=-\tfrac13$ at once. So $dA_{xy}=\tfrac13\,du\,dv$, and for example
$$\iint_D(x+2y)(x-y)\,dA=\int_0^3\!\!\int_0^4uv\cdot\tfrac13\,du\,dv=\tfrac13\cdot8\cdot\tfrac92=12.$$

**Worked example 2 (an ellipse, then polar coordinates).** Let $E$ be the ellipse $\dfrac{x^2}{25}+\dfrac{y^2}{4}\le1$. The map $x=5s$, $y=2t$ sends the unit disk $s^2+t^2\le1$ onto $E$, with $\dfrac{\partial(x,y)}{\partial(s,t)}=\det\begin{pmatrix}5&0\\0&2\end{pmatrix}=10$. So the area of $E$ is $10$ times the area $\pi$ of the unit disk: $10\pi\approx31.42$. An integral works the same way, and the disk then calls for polar coordinates $s=\rho\cos\theta$, $t=\rho\sin\theta$:
$$\iint_E\Bigl(\frac{x^2}{25}+\frac{y^2}{4}\Bigr)dA=\iint_{s^2+t^2\le1}(s^2+t^2)\cdot10\,ds\,dt=10\int_0^{2\pi}\!\!\int_0^1\rho^2\cdot\rho\,d\rho\,d\theta=10\cdot2\pi\cdot\tfrac14=5\pi\approx15.71.$$
*Check.* The integrand lies between $0$ and $1$ on $E$, so the integral must lie between $0$ and the area $10\pi$, and it does. The two changes of variables together form the single map $(\rho,\theta)\mapsto(5\rho\cos\theta,\,2\rho\sin\theta)$, whose Jacobian determinant is $10\rho$, the product of the two factors.

### 4. Integrals over the whole plane

The Gaussian integral runs over the whole line, so an integral over an unbounded region needs a meaning. For the functions of today, which are never negative, the definition is simple.

> **Definition 5.33 (Improper integrals of nonnegative functions).** Let $f\ge0$ be continuous on $\mathbb{R}$. If $\int_{-a}^{a}f(x)\,dx$ has a finite limit as $a\to\infty$, the integral $\int_{-\infty}^{\infty}f(x)\,dx$ converges and equals that limit. Let $g\ge0$ be continuous on $\mathbb{R}^2$. If $\iint_{[-a,a]^2}g\,dA$ has a finite limit as $a\to\infty$, the integral $\iint_{\mathbb{R}^2}g\,dA$ converges and equals that limit.

Because $f\ge0$, the choice of symmetric intervals does not matter. An interval $[p,q]$ with $p\le0\le q$ lies between $[-a,a]$ and $[-b,b]$, where $a=\min(-p,q)$ and $b=\max(-p,q)$, so its integral is squeezed between theirs, and any intervals that grow to cover the line give the same limit. The same squeeze lets you replace squares by disks, which is what polar coordinates need.

> **Lemma 5.34 (Squares and disks give the same limit).** Let $g\ge0$ be continuous on $\mathbb{R}^2$ and let $D_\rho$ be the disk $x^2+y^2\le\rho^2$. Then $\iint_{\mathbb{R}^2}g\,dA$ converges exactly when $\iint_{D_\rho}g\,dA$ has a finite limit as $\rho\to\infty$, and then the two limits are equal.

*Proof.* Write $S(a)=\iint_{[-a,a]^2}g\,dA$ and $C(\rho)=\iint_{D_\rho}g\,dA$. The disk of radius $a$ lies inside the square $[-a,a]^2$, and the square lies inside the disk of radius $a\sqrt2$, because its corners are at distance $a\sqrt2$ from the origin. Since $g\ge0$, a larger region gives a larger integral (Day 4), so
$$C(a)\le S(a)\le C(a\sqrt2)\qquad\text{for every }a>0.$$
If $C(\rho)\to L$, both bounds tend to $L$, so $S(a)\to L$. If $S(a)\to L$, then, since $S$ increases, $C(\rho)\le S(\rho)\le L$ and $C(\rho)\ge S(\rho/\sqrt2)$, which tends to $L$; so $C(\rho)\to L$. $\square$

### 5. The Gaussian integral

The function $e^{-x^2}$ has no antiderivative made of elementary functions (Week 4, Day 2 integrated it by a series for that reason), so the fundamental theorem of calculus cannot be used directly. The trick is to square the integral. In two variables $e^{-x^2}e^{-y^2}=e^{-(x^2+y^2)}=e^{-r^2}$ depends only on $r$, and the factor $r$ that polar coordinates bring makes $r\,e^{-r^2}$ easy to integrate: it is the derivative of $-\tfrac12e^{-r^2}$.

> **Theorem 5.35 (The Gaussian integral).** The improper integral $\int_{-\infty}^{\infty}e^{-x^2}\,dx$ converges, and
>
> $$\int_{-\infty}^{\infty}e^{-x^2}\,dx=\sqrt\pi.$$

*Proof.* For $a>0$ let $I(a)=\int_{-a}^{a}e^{-x^2}dx$, which is positive.

*Step 1: the square.* On the square $[-a,a]^2$ the integrand $e^{-(x^2+y^2)}=e^{-x^2}e^{-y^2}$ is a product, so Fubini's theorem (Theorem 5.25) gives
$$S(a)=\iint_{[-a,a]^2}e^{-(x^2+y^2)}\,dA=\int_{-a}^{a}e^{-x^2}\Bigl(\int_{-a}^{a}e^{-y^2}dy\Bigr)dx=I(a)\cdot I(a)=I(a)^2.$$

*Step 2: the disk.* In polar coordinates (Theorem 5.28) the disk $D_\rho$ is $0\le r\le\rho$, $0\le\theta\le2\pi$, and
$$C(\rho)=\iint_{D_\rho}e^{-(x^2+y^2)}\,dA=\int_0^{2\pi}\!\!\int_0^{\rho}e^{-r^2}\,r\,dr\,d\theta=2\pi\Bigl[-\tfrac12e^{-r^2}\Bigr]_0^{\rho}=\pi\bigl(1-e^{-\rho^2}\bigr).$$

*Step 3: the squeeze.* By the inclusions in the proof of Lemma 5.34, $C(a)\le S(a)\le C(a\sqrt2)$, that is,
$$\pi\bigl(1-e^{-a^2}\bigr)\le I(a)^2\le\pi\bigl(1-e^{-2a^2}\bigr).$$
Both bounds tend to $\pi$ as $a\to\infty$, so $I(a)^2\to\pi$. Since $I(a)>0$ and the square root is continuous, $I(a)\to\sqrt\pi$. By Definition 5.33 the integral converges and equals $\sqrt\pi$. $\square$

Figure 5.10 shows the three regions and the three functions of $a$. At $a=1$ the squeeze reads $1.986\le2.231\le2.716$, and at $a=2$ it reads $3.084\le3.112\le3.141$: the middle value is pinned between two numbers that both approach $\pi$. Step 1 needs the square, because Fubini's theorem splits a product only over a rectangle; Step 2 needs the disk, because polar coordinates describe a disk with constant limits. Lemma 5.34 is what lets one proof use both. Read with Definition 5.33, the same three steps also show that $\iint_{\mathbb{R}^2}e^{-(x^2+y^2)}dA$ converges and equals $\pi$.

![Left, a unit disk inside the square from minus one to one inside a dashed disk of radius root two, drawn over circular level curves of a bell-shaped function; right, three increasing curves against a, the square's value between the two disks' values, all levelling off at pi](../../assets/figures/w05/d5-gaussian-squeeze.svg)

*Figure 5.10. Left: the disk of radius $a$, the square $[-a,a]^2$ and the disk of radius $a\sqrt2$, drawn for $a=1$ over level curves of $e^{-(x^2+y^2)}$. Right: the integrals of $e^{-(x^2+y^2)}$ over the three regions as functions of $a$. The square's value $I(a)^2$ is squeezed between the values for the two disks, and all three tend to $\pi$.*

### 6. Rescaling, and probability densities

A substitution in one variable carries Theorem 5.35 to every Gaussian bump.

> **Corollary 5.36 (Rescaled Gaussian integral).** For every $c>0$ and every real $\mu$,
>
> $$\int_{-\infty}^{\infty}e^{-c(x-\mu)^2}\,dx=\sqrt{\frac{\pi}{c}}.$$

*Proof.* For $a>0$ substitute $u=\sqrt c\,(x-\mu)$, so that $dx=du/\sqrt c$:
$$\int_{\mu-a}^{\mu+a}e^{-c(x-\mu)^2}dx=\frac1{\sqrt c}\int_{-a\sqrt c}^{a\sqrt c}e^{-u^2}du=\frac{I(a\sqrt c)}{\sqrt c}\longrightarrow\frac{\sqrt\pi}{\sqrt c}$$
as $a\to\infty$, by Theorem 5.35. The integrand is nonnegative, so intervals centred at $\mu$ give the same limit as intervals centred at $0$ (section 4). $\square$

A smaller $c$ makes the bump wider, and the area grows like $1/\sqrt c$: that is the check to make on every rescaling.

> **Definition 5.37 (Probability density).** A probability density on $\mathbb{R}$ is a continuous function $p\ge0$ with $\int_{-\infty}^{\infty}p(x)\,dx=1$.

Dividing a nonnegative function by its total integral turns it into a density. By Corollary 5.36, $\sqrt{c/\pi}\;e^{-c(x-\mu)^2}$ is a probability density for every $c>0$ and every $\mu$; this is where the constant in front of the normal density comes from.

**Worked example 3.** (i) $\int_{-\infty}^{\infty}e^{-4x^2}dx=\sqrt{\pi/4}=\tfrac12\sqrt\pi\approx0.8862$. The bump $e^{-4x^2}$ is half as wide as $e^{-x^2}$ (it falls to $e^{-1}$ at $x=\pm\tfrac12$ instead of $\pm1$), and its area is half as large. (ii) To turn $e^{-(x-1)^2/18}$ into a density, read off $c=\tfrac1{18}$ and $\mu=1$. The integral is $\sqrt{18\pi}\approx7.520$, so
$$p(x)=\frac1{\sqrt{18\pi}}\,e^{-(x-1)^2/18}$$
is a probability density, with constant $\approx0.1330$. The method is always the same: write the exponent as $-c(x-\mu)^2$, read off $c$, and divide by $\sqrt{\pi/c}$.

### 7. Check it by computer

```python
import numpy as np

def mid(a, b, n):                                  # midpoints of n equal cells on [a, b]
    return a + (np.arange(n) + 0.5) * (b - a) / n
for a in (1.0, 2.0, 6.0):                          # the squeeze of Theorem 5.35
    I = np.exp(-mid(-a, a, 200000)**2).sum() * 2 * a / 200000
    print(a, np.pi * (1 - np.exp(-a**2)), I**2, np.pi * (1 - np.exp(-2 * a**2)))
U, V = np.meshgrid(mid(0, 4, 400), mid(0, 3, 300))
print((U * V / 3).sum() * (4 / 400) * (3 / 300))    # worked example 1: 12
x = mid(-8, 8, 400000)
print(np.exp(-4 * x**2).sum() * 16 / 400000, np.sqrt(np.pi) / 2)   # worked example 3 (i)
```

The first three lines show the squeeze of Theorem 5.35 for $a=1$, $2$ and $6$: the middle number, $I(a)^2$ computed by the midpoint rule of Week 4, lies between the other two, and at $a=6$ all three equal $\pi$ up to rounding error. The last two lines reproduce the value $12$ of Worked example 1 and the value $\tfrac12\sqrt\pi$ of Worked example 3.

## Today's work

<!-- plan:start -->
**Watch:** W05V10 and W05V11. **Read:** W05R4 and W05R5. Practice: Session 53 and 54 problems and solutions.

**Task.** (a) For the substitution $u=x+y$, $v=x-y$ find $\left|\frac{\partial(u,v)}{\partial(x,y)}\right|$ and say how $dA_{xy}$ and $du\,dv$ relate. (b) Find the area of the ellipse $x^2/4+y^2/9\le1$ with $x=2s$, $y=3t$. (c) Let $I=\int_{-\infty}^{\infty}e^{-x^2}dx$. Compute $I^2=\iint e^{-(x^2+y^2)}dA$ in polar coordinates and deduce $I$. (d) Deduce $\int e^{-x^2/2}dx$ and the constant that makes $e^{-x^2/2}$ a probability density.

**Check.** (a) $\det\begin{pmatrix}1&1\\1&-1\end{pmatrix}=-2$, so the absolute value is $2$ and $dA_{xy}=\tfrac12\,du\,dv$. (b) The Jacobian is $6$ and the unit disk has area $\pi$, so the area is $6\pi\approx18.85$. (c) $I^2=\int_0^{2\pi}\!\int_0^\infty e^{-r^2}r\,dr\,d\theta=2\pi\cdot\tfrac12=\pi$, so $I=\sqrt\pi\approx1.7725$. (d) With $x=\sqrt2\,u$ the integral is $\sqrt2\sqrt\pi=\sqrt{2\pi}\approx2.5066$, so the density is $\frac1{\sqrt{2\pi}}e^{-x^2/2}$ with constant $\approx0.3989$.

**Keep:** The polar-coordinates trick for $I^2$ and the density constant $\frac1{\sqrt{2\pi}}$.
<!-- plan:end -->


## Practice with solutions

Work each problem on paper before opening the solution.

**A1 (routine).** The map $x=3u-v$, $y=u+2v$ sends the $(u,v)$ plane to the $(x,y)$ plane. Find $\partial(x,y)/\partial(u,v)$, and the areas of the images of the unit square $[0,1]^2$ and of the disk $u^2+v^2\le4$.

<details markdown="1">
<summary>Solution</summary>

$\dfrac{\partial(x,y)}{\partial(u,v)}=\det\begin{pmatrix}3&-1\\1&2\end{pmatrix}=6+1=7$. The unit square goes to the parallelogram with sides $(3,1)^\top$ and $(-1,2)^\top$, of area $7$. The disk has area $4\pi$, so by Proposition 5.30 its image, an ellipse, has area $28\pi\approx87.96$.

</details>

**A2 (routine: new variables given in terms of the old).** Let $u=2x-y$ and $v=x+3y$. Find $\partial(u,v)/\partial(x,y)$ and $\partial(x,y)/\partial(u,v)$, say how $dA_{xy}$ and $du\,dv$ are related, and find the area of the region $0\le2x-y\le7$, $0\le x+3y\le2$.

<details markdown="1">
<summary>Solution</summary>

$\dfrac{\partial(u,v)}{\partial(x,y)}=\det\begin{pmatrix}2&-1\\1&3\end{pmatrix}=6+1=7$, so by Proposition 5.32 $\dfrac{\partial(x,y)}{\partial(u,v)}=\tfrac17$ and $dA_{xy}=\tfrac17\,du\,dv$. The region is the rectangle $0\le u\le7$, $0\le v\le2$, of area $14$ in the $(u,v)$ plane, so its area in the $(x,y)$ plane is $\tfrac{14}7=2$. Check by solving: $x=\tfrac17(3u+v)$ and $y=\tfrac17(2v-u)$, and $\det\begin{pmatrix}3/7&1/7\\-1/7&2/7\end{pmatrix}=\tfrac6{49}+\tfrac1{49}=\tfrac17$.

</details>

**B1 (standard).** Compute $\iint_Ex^2\,dA$ over the ellipse $E$: $\dfrac{x^2}9+y^2\le1$.

<details markdown="1">
<summary>Solution</summary>

The map $x=3s$, $y=t$ sends the unit disk onto $E$ with Jacobian determinant $3$. So $\iint_Ex^2\,dA=\iint_{s^2+t^2\le1}9s^2\cdot3\,ds\,dt=27\iint_{s^2+t^2\le1}s^2\,ds\,dt$. In polar coordinates $\iint s^2=\int_0^{2\pi}\cos^2\theta\,d\theta\int_0^1\rho^3\,d\rho=\pi\cdot\tfrac14$, so the answer is $\tfrac{27\pi}4\approx21.21$. Check: $x^2\le9$ on $E$ and the area of $E$ is $3\pi$, so the integral must be below $27\pi$; it is a quarter of that bound.

</details>

**C1 (stretch: a curved region).** Let $D$ be the region of the first quadrant between the hyperbolas $xy=1$ and $xy=4$ and between the lines $y=x$ and $y=3x$. Use $u=xy$, $v=y/x$ to find its area.

<details markdown="1">
<summary>Solution</summary>

In the new variables $D$ is the rectangle $1\le u\le4$, $1\le v\le3$. The map $(x,y)\mapsto(u,v)$ is one-to-one on the open first quadrant, with inverse $x=\sqrt{u/v}$, $y=\sqrt{uv}$, and both are $C^1$ there. Compute
$$\frac{\partial(u,v)}{\partial(x,y)}=\det\begin{pmatrix}y&x\\-y/x^2&1/x\end{pmatrix}=\frac yx+\frac yx=2v,$$
so by Proposition 5.32 $dA_{xy}=\dfrac{du\,dv}{2v}$. The area is $\int_1^4\!\int_1^3\frac1{2v}\,dv\,du=3\cdot\tfrac12\ln3=\tfrac32\ln3\approx1.648$. Check with the inverse: $x_u=\frac1{2\sqrt{uv}}$, $x_v=-\frac{\sqrt u}{2v^{3/2}}$, $y_u=\frac{\sqrt v}{2\sqrt u}$, $y_v=\frac{\sqrt u}{2\sqrt v}$, and $x_uy_v-x_vy_u=\frac1{4v}+\frac1{4v}=\frac1{2v}$.

</details>

**D1 (transfer: a Gaussian in the plane).** (i) Compute $\iint_{\mathbb{R}^2}e^{-(x^2+4y^2)}\,dA$. (ii) The function $p(x,y)=\tfrac1\pi e^{-(x^2+y^2)}$ has integral $1$ over the plane, so it is a probability density on the plane. Find the probability $\iint_{D_1}p\,dA$ that a point drawn from it lands in the unit disk $D_1$.

<details markdown="1">
<summary>Solution</summary>

(i) On the square $[-a,a]^2$ the integrand is the product $e^{-x^2}e^{-4y^2}$, so Fubini's theorem gives $\int_{-a}^ae^{-x^2}dx\cdot\int_{-a}^ae^{-4y^2}dy$. As $a\to\infty$ the factors tend to $\sqrt\pi$ (Theorem 5.35) and $\sqrt{\pi/4}$ (Corollary 5.36), so the integral is $\sqrt\pi\cdot\tfrac12\sqrt\pi=\tfrac\pi2\approx1.571$. (ii) Step 2 of the proof of Theorem 5.35 with $\rho=1$ gives $\iint_{D_1}e^{-(x^2+y^2)}dA=\pi(1-e^{-1})$, so the probability is $1-e^{-1}\approx0.632$. For the disk of radius $\rho$ it is $1-e^{-\rho^2}$.

</details>

**E1 (find the error).** A student computes $\int_{-\infty}^{\infty}e^{-9x^2}dx$ and writes: "Put $u=3x$. Then $\int e^{-9x^2}dx=\int e^{-u^2}\,3\,du=3\sqrt\pi$." Show that the answer is impossible without redoing the calculation, then correct it.

<details markdown="1">
<summary>Solution</summary>

For every $x$, $e^{-9x^2}\le e^{-x^2}$, so the integral can be at most $\sqrt\pi$; the student's answer is three times $\sqrt\pi$. The slip is in $dx$: from $u=3x$, $du=3\,dx$, so $dx=\tfrac13du$, not $3\,du$. Correct: $\tfrac13\int e^{-u^2}du=\tfrac13\sqrt\pi\approx0.5908$, which agrees with Corollary 5.36 for $c=9$: $\sqrt{\pi/9}$.

</details>

## Common mistakes

- **Using the Jacobian of the wrong map.** The formula needs $\partial(x,y)/\partial(u,v)$, for the map from the new variables to the old. If $u$ and $v$ are given in terms of $x$ and $y$, the determinant you can write down is $\partial(u,v)/\partial(x,y)$, and you must take its reciprocal (Proposition 5.32). A sign that this happened: an area much larger or smaller than the region's bounding box allows.
- **Dropping the absolute value.** A negative Jacobian determinant only means the map reverses orientation. Area, and $dA$, use $\lvert\det\rvert$; a negative area is the signal.
- **Changing the integrand but not the region.** After the substitution the limits must describe the region in the new variables. Sketch it in both planes and check a corner or two.
- **Losing a factor when two changes are combined.** The ellipse-then-polar map of Worked example 2 has factor $10\rho$, not $10$ or $\rho$ alone. Check by computing the area of the region first.
- **Reporting $I^2$ instead of $I$.** The polar computation gives $\pi$ for the double integral; the one-variable integral is its square root. A quick check: $e^{-x^2}\le1$ on $[-1,1]$ and $e^{-x^2}\le e^{-\lvert x\rvert}$ outside it, so the integral is at most $2+2e^{-1}<3$, and $\pi$ is too large.
- **Substituting without changing $dx$.** With $u=\sqrt c\,x$, $dx=du/\sqrt c$. Check: a larger $c$ gives a narrower bump and a smaller integral.

## Why it matters

The normal density, with the constant that Corollary 5.36 supplies, is the standard model for measurement noise and for errors in estimates, and probabilities under it are integrals of exactly this kind (Inf, Train). When a random point is moved by a map, its density changes by the Jacobian determinant of the map; generative models that turn simple noise into data rely on this (Train). Polar coordinates turn two independent Gaussian numbers into a radius and an angle, and running that idea backwards is a standard way to generate normal samples in simulation (Sim). The area of an uncertainty ellipse around a robot's estimated position is $\pi$ times the product of its semi-axes, by the linear case of today's formula (Rob).

## Self-test

1. If $x=4u+v$ and $y=2u+3v$, what is $\lvert\partial(x,y)/\partial(u,v)\rvert$, and what is the area of the image of a region of area $2$?
2. If $\partial(u,v)/\partial(x,y)=5$ at every point, how are $dA_{xy}$ and $du\,dv$ related?
3. Why does the proof of Theorem 5.35 use both a square and two disks?
4. What is $\int_{-\infty}^{\infty}e^{-x^2/16}dx$?
5. Why is $\int_0^{\rho}e^{-r^2}r\,dr$ easy when $\int_0^{\rho}e^{-r^2}dr$ is not?
6. Write down a probability density proportional to $e^{-5(x+2)^2}$.

<details markdown="1">
<summary>Answers</summary>

1. $\det\begin{pmatrix}4&1\\2&3\end{pmatrix}=10$; the image has area $20$.
2. $dA_{xy}=\tfrac15\,du\,dv$, by Proposition 5.32.
3. Fubini's theorem turns the integral over the square into $I(a)^2$, and polar coordinates evaluate the integral over a disk. Because the integrand is positive, the square's value lies between the values for the disks of radius $a$ and $a\sqrt2$ (Lemma 5.34).
4. $c=\tfrac1{16}$, so the integral is $\sqrt{16\pi}=4\sqrt\pi\approx7.090$.
5. Because $r$ is, up to the factor $2$, the derivative of $r^2$: the substitution $w=r^2$ turns it into $\tfrac12\int_0^{\rho^2}e^{-w}dw=\tfrac12(1-e^{-\rho^2})$.
6. $\sqrt{5/\pi}\;e^{-5(x+2)^2}$, by Corollary 5.36 with $c=5$, $\mu=-2$.

</details>

## Teacher's notes

<details markdown="1">
<summary>Teacher's notes</summary>

**Emphasise.** One idea carries the day: a change of variables multiplies small areas by $\lvert\det J\rvert$. For linear maps this is proved (Proposition 5.30) from Week 2's parallelogram; for curved maps it is the same picture cell by cell (Theorem 5.31, stated without proof). Then the Gaussian integral. Its three steps, the square by Fubini, the disk by polar coordinates and the squeeze between them, are the whole proof, and students should be able to reproduce them without notes.

**Board plan (about 30 minutes of the Open and Read blocks).** Draw Figure 5.9: the rectangle in the $(u,v)$ plane, the parallelogram in the $(x,y)$ plane, one cell on each side with its area. Write $\partial(u,v)/\partial(x,y)=-3$ and its reciprocal. Then write the three steps of Theorem 5.35 in three columns under a sketch of the disk, the square and the larger disk, and finish with the chain of inequalities.

**Ask.** "If I give you $u$ and $v$ in terms of $x$ and $y$, which determinant do you compute, and what do you do with it?" "Why not use polar coordinates on the square directly?" "The integrand $e^{-9x^2}$ is below $e^{-x^2}$ everywhere. What does that say about the two integrals before any calculation?"

**Spot the misconception.** A student whose area is larger than the region's bounding box has used the wrong Jacobian. A student who answers $\pi$ for $\int e^{-x^2}dx$ has stopped at $I^2$. A student who writes a multiple of $\sqrt\pi$ larger than $\sqrt\pi$ for $\int e^{-9x^2}dx$ has the substitution upside down; ask for the comparison with $e^{-x^2}$.

**If time is short.** Do sections 2, 3 and 5 in full; state Lemma 5.34 with its picture and skip its proof; do A2, D1 and E1 in class and set B1 and C1 for later. Do not skip the proof of Theorem 5.35: the Task asks for it.

</details>

## Go further

- Prove $\det(PQ)=\det P\,\det Q$ for $2\times2$ matrices by multiplying out, and deduce with the chain rule that the Jacobian determinant of a composite map is the product of the Jacobian determinants. Check it on Worked example 2, where $10$ times $\rho$ gives $10\rho$.
- Use Theorem 5.35 and integration by parts, with $x$ and $x\,e^{-x^2}$ as the two factors, to show $\int_{-\infty}^{\infty}x^2e^{-x^2}dx=\tfrac12\sqrt\pi$.
- The lower bound in Step 3 also says how fast $I(a)$ approaches $\sqrt\pi$. Use $\sqrt{1-t}\ge1-t$ for $0\le t\le1$ to show $\sqrt\pi-I(a)\le\sqrt\pi\,e^{-a^2}$, and deduce that the two tails beyond $\pm3$ together contribute less than $0.00022$.
