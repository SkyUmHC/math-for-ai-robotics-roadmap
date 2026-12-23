# Day 2: The Chain Rule, the Gradient, and the Jacobian

**Today's question.** In which direction does a function of many variables increase fastest, how fast, and how do rates of change combine when one function feeds into another?

**By the end of today you can:**

- assemble the gradient $\nabla f$ as a column vector and use it to write $f(a+\delta)\approx f(a)+\nabla f(a)^\top\delta$;
- compute a directional derivative as $\nabla f\cdot u$ for a unit vector $u$, and name the direction and size of the steepest rate of increase;
- explain why $\nabla f$ is perpendicular to the level curve through the point, and write the tangent line to that level curve;
- apply the chain rule along a path, $\dfrac{d}{dt}f(x(t),y(t))=\nabla f\cdot x'(t)$, and check it by substitution;
- build the Jacobian matrix of a map $F:\mathbb{R}^n\to\mathbb{R}^m$, state the chain rule as a product of Jacobians with the right shapes, and read $\det J$ as a local area-scaling factor.

**You need.** Differentiability, the tangent-plane approximation and the vector $(f_x,f_y)$ (Day 1). The dot product, $a\cdot b=\lVert a\rVert\lVert b\rVert\cos\theta$ and the Cauchy-Schwarz inequality (Week 2, Day 1: Vectors, the Dot Product, and Norms). Matrices as linear maps (Week 2, Day 2: Matrices as Maps and the Row and Column Pictures) and the shape rule for matrix products (Week 2, Day 4: Matrix Multiplication and Operation Counts).

## Study notes

### 1. The gradient

Day 1 found the tangent plane $L=f(a,b)+f_x\Delta x+f_y\Delta y$. The last two terms are a dot product. Collect the partial derivatives into one **column vector**, the **gradient**.

> **Definition 5.6 (Gradient; differentiability in $n$ variables).** Let $U\subseteq\mathbb{R}^n$ be open, $f:U\to\mathbb{R}$ and $a\in U$, and suppose that all partial derivatives of $f$ exist at $a$. The gradient of $f$ at $a$ is the column vector
>
> $$\nabla f(a)=\begin{pmatrix}\partial f/\partial x_1(a)\\\vdots\\\partial f/\partial x_n(a)\end{pmatrix}\in\mathbb{R}^n;\qquad\text{for two variables }\nabla f=\begin{pmatrix}f_x\\f_y\end{pmatrix}.$$
>
> The function $f$ is differentiable at $a$ if the error $E(\delta)=f(a+\delta)-f(a)-\nabla f(a)^\top\delta$ satisfies $E(\delta)/\lVert\delta\rVert\to0$ as $\delta\to0$.

For $n=2$ this is Definition 5.3, with the coefficients that Proposition 5.4 showed to be the only possible ones. Theorem 5.5 holds in $n$ variables with the same proof: change one coordinate at a time, which gives $n$ brackets instead of two, and apply the mean value theorem to each. So **a function with continuous partial derivatives on an open set is differentiable at every point of it**, and that covers every function in this week.

The gradient has the same shape as the input $x$ (resource W05R1 states this convention). The approximation becomes
$$f(a+\delta)\approx f(a)+\nabla f(a)^\top\delta,$$
which is Week 4's $f(a+h)\approx f(a)+f'(a)h$ with the product $f'h$ replaced by a dot product. For $f(x,y)=x^2+4y^2$ at $(2,1)$: $f=8$ and $\nabla f=(2x,\,8y)^\top=(4,8)^\top$.

### 2. The directional derivative

Partial derivatives measure the rate of change along the two axes. To measure it along any direction, move along a **unit** vector, so that the step length measures distance.

> **Definition 5.7 (Directional derivative).** Let $U\subseteq\mathbb{R}^n$ be open, $f:U\to\mathbb{R}$, $a\in U$, and let $u\in\mathbb{R}^n$ be a unit vector, $\lVert u\rVert=1$. The directional derivative of $f$ at $a$ in the direction $u$ is
>
> $$D_uf(a)=\lim_{h\to0}\frac{f(a+hu)-f(a)}{h},$$
>
> when the limit exists.

The partial derivatives are the special cases $u=(1,0)^\top$ and $u=(0,1)^\top$. Use the linearisation with step $\delta=hu$ and the formula appears; the proof makes the "approximately" precise.

> **Theorem 5.8 (Directional derivative from the gradient).** Let $U\subseteq\mathbb{R}^n$ be open and let $f:U\to\mathbb{R}$ be differentiable at $a\in U$. Then for every unit vector $u$ the directional derivative exists and
>
> $$D_uf(a)=\nabla f(a)\cdot u.$$

*Proof.* For small $h\neq0$ put $\delta=hu$ in Definition 5.6: $f(a+hu)-f(a)=h\,\nabla f(a)\cdot u+E(hu)$. Divide by $h$:
$$\frac{f(a+hu)-f(a)}{h}=\nabla f(a)\cdot u+\frac{E(hu)}{h}.$$
Since $\lVert hu\rVert=\lvert h\rvert$, the last term has absolute value $\lvert E(hu)\rvert/\lVert hu\rVert$, which tends to $0$ as $h\to0$. $\square$

**Example.** For $f=x^2+4y^2$ at $(2,1)$ take $u=\tfrac15(-4,3)^\top$. It has length $\tfrac15\sqrt{16+9}=1$. Then $D_uf=\tfrac15\bigl(4(-4)+8(3)\bigr)=\tfrac85=1.6$. Moving a short distance $0.01$ in this direction raises $f$ by about $0.016$.

A vector that is not a unit vector gives the wrong answer. Dot with $(-4,3)^\top$ directly and you get $8$, five times too big. Always normalise.

### 3. The chain rule along a path

Let a point move along a curve $x(t),y(t)$ and let $f$ be measured along it. In a short time $\Delta t$ the point moves by $\Delta x\approx x'\Delta t$ and $\Delta y\approx y'\Delta t$, and by Day 1 the function changes by $\Delta f\approx f_x\Delta x+f_y\Delta y$. Divide by $\Delta t$ and you expect the rate along the path to be $f_x\,x'+f_y\,y'$.

> **Theorem 5.9 (Chain rule along a path).** Let $U\subseteq\mathbb{R}^n$ be open, let $x:I\to U$ be a path on an open interval $I$ whose components are differentiable at $t_0\in I$, with velocity $x'(t_0)$, and let $f:U\to\mathbb{R}$ be differentiable at $x(t_0)$. Then $t\mapsto f(x(t))$ is differentiable at $t_0$ and
>
> $$\frac{d}{dt}f(x(t))\Big|_{t=t_0}=\nabla f(x(t_0))\cdot x'(t_0).$$

*Proof.* Write $a=x(t_0)$ and, for small $h\neq0$, $\Delta=x(t_0+h)-a$. Definition 5.6 gives $f(x(t_0+h))-f(a)=\nabla f(a)\cdot\Delta+E(\Delta)$, so
$$\frac{f(x(t_0+h))-f(a)}{h}=\nabla f(a)\cdot\frac{\Delta}{h}+\frac{E(\Delta)}{h}.$$
As $h\to0$, $\Delta/h\to x'(t_0)$, so the first term tends to $\nabla f(a)\cdot x'(t_0)$. Also $\Delta\to0$. If $\Delta=0$ then $E(\Delta)=0$; otherwise
$$\frac{\lvert E(\Delta)\rvert}{\lvert h\rvert}=\frac{\lvert E(\Delta)\rvert}{\lVert\Delta\rVert}\cdot\frac{\lVert\Delta\rVert}{\lvert h\rvert},$$
where the first factor tends to $0$ and the second to $\lVert x'(t_0)\rVert$. So the second term tends to $0$. $\square$

In two variables:
$$\boxed{\,\frac{d}{dt}f(x(t),y(t))=f_x\,x'(t)+f_y\,y'(t)=\nabla f\cdot x'(t)\,}$$
The rate along the path is the gradient dotted with the velocity. **Example.** Let $f=x^2y$ and let $x=2t$, $y=1/t$. At $t=2$ the point is $(4,\tfrac12)$, the velocity is $(2,-\tfrac14)$ and $\nabla f=(2xy,\,x^2)=(4,16)$. So $\dfrac{df}{dt}=4(2)+16\left(-\tfrac14\right)=4$. *Check by substitution:* $f=(2t)^2/t=4t$, whose derivative is $4$ for every $t$. The two routes agree.

### 4. The steepest direction and the level curves

Among all unit directions, which one makes $D_uf=\nabla f\cdot u$ largest? The Cauchy-Schwarz inequality answers it.

> **Corollary 5.10 (Steepest ascent).** Let $f$ be differentiable at $a$ with $\nabla f(a)\neq0$. For every unit vector $u$,
>
> $$-\lVert\nabla f(a)\rVert\le D_uf(a)\le\lVert\nabla f(a)\rVert.$$
>
> The upper bound is attained exactly for $u=\nabla f(a)/\lVert\nabla f(a)\rVert$ and the lower bound exactly for $u=-\nabla f(a)/\lVert\nabla f(a)\rVert$. Moreover $D_uf(a)=0$ exactly when $u$ is perpendicular to $\nabla f(a)$.

*Proof.* By Theorem 5.8 and the Cauchy-Schwarz inequality (Week 2, Day 1), $\lvert D_uf(a)\rvert=\lvert\nabla f(a)\cdot u\rvert\le\lVert\nabla f(a)\rVert\,\lVert u\rVert=\lVert\nabla f(a)\rVert$, with equality exactly when $u$ is a multiple of $\nabla f(a)$. The only unit vectors that are multiples of $\nabla f(a)$ are $\pm\nabla f(a)/\lVert\nabla f(a)\rVert$; the plus sign gives $D_uf(a)=\lVert\nabla f(a)\rVert$ and the minus sign gives $-\lVert\nabla f(a)\rVert$. The last statement is $\nabla f(a)\cdot u=0$. $\square$

In words, with $\theta$ the angle between $u$ and $\nabla f$, so that $D_uf=\lVert\nabla f\rVert\cos\theta$:

- **the gradient points in the direction of steepest increase, and its length is the steepest rate**;
- the opposite direction is the steepest decrease, at rate $-\lVert\nabla f\rVert$;
- the directions perpendicular to $\nabla f$ give no first-order change.

The last case is Day 1, section 7, in the new language. Those no-change directions are tangent to a **level curve** $\{f=c\}$.

> **Proposition 5.11 (The gradient is perpendicular to level curves).** Let $f$ be differentiable at every point of an open set $U\subseteq\mathbb{R}^n$, and let $x:I\to U$ be a differentiable path on an open interval $I$ that stays on one level set: $f(x(t))=c$ for all $t\in I$. Then $\nabla f(x(t))\cdot x'(t)=0$ for every $t\in I$.

*Proof.* The function $t\mapsto f(x(t))$ is constant, so its derivative is $0$. By Theorem 5.9 that derivative is $\nabla f(x(t))\cdot x'(t)$. $\square$

So **the gradient is perpendicular to the level curve** through each point. Figure 5.3 shows this for $f=x^2+4y^2$, whose level curves are ellipses. The arrows cross every ellipse at right angles and are longer where the ellipses are closer together, where $f$ rises faster.

![Level curves of a function shown as nested ellipses, with arrows at many points pointing away from the centre and crossing the ellipses at right angles; one highlighted point has its gradient and a unit direction u drawn](../../assets/figures/w05/d2-gradient-contours.svg)

*Figure 5.3. Level curves of $f=x^2+4y^2$ and the gradient field. At $(2,1)$ the gradient is $(4,8)^\top$, perpendicular to the ellipse through that point. The shorter arrow is the unit direction $u=\tfrac15(-4,3)^\top$ of the worked example.*

**Tangent line to a level curve.** At $(2,1)$ the level curve is $x^2+4y^2=8$ and $\nabla f=(4,8)^\top$. Every point $(x,y)$ on the tangent line satisfies $\nabla f\cdot(x-2,\,y-1)=0$, that is $4(x-2)+8(y-1)=0$, or $x+2y=4$. The point $(2,1)$ satisfies it, and so does $(4,0)$.

**Three variables.** For $f(x,y,z)=xyz$ at $(1,2,3)$ the gradient is $(yz,\,xz,\,xy)^\top=(6,3,2)^\top$ and $\lVert\nabla f\rVert=\sqrt{36+9+4}=7$. The steepest direction is $\tfrac17(6,3,2)^\top$ at rate $7$. In the unit direction $u=\tfrac17(2,3,6)^\top$ the rate is $\tfrac17(12+9+12)=\tfrac{33}7\approx4.71$, less than $7$ as Corollary 5.10 requires.

### 5. The Jacobian

Now let the output also have several components: $F:\mathbb{R}^n\to\mathbb{R}^m$, $F=(F_1,\dots,F_m)$. Linearise each component with its own gradient and stack the results.

> **Definition 5.12 (Jacobian matrix; differentiable map).** Let $U\subseteq\mathbb{R}^n$ be open and $F=(F_1,\dots,F_m)^\top:U\to\mathbb{R}^m$, and suppose all partial derivatives of every component exist at $a\in U$. The Jacobian matrix of $F$ at $a$ is the $m\times n$ matrix $J_F(a)$ with entries
>
> $$\bigl(J_F(a)\bigr)_{ij}=\frac{\partial F_i}{\partial x_j}(a);$$
>
> its $i$-th row is $\nabla F_i(a)^\top$. The map $F$ is differentiable at $a$ if the error $E(\delta)=F(a+\delta)-F(a)-J_F(a)\,\delta$ satisfies $\lVert E(\delta)\rVert/\lVert\delta\rVert\to0$ as $\delta\to0$. Comparing components, this holds exactly when every $F_i$ is differentiable at $a$.

Written out,
$$J_F=\begin{pmatrix}\partial F_1/\partial x_1&\cdots&\partial F_1/\partial x_n\\\vdots&&\vdots\\\partial F_m/\partial x_1&\cdots&\partial F_m/\partial x_n\end{pmatrix},\qquad F(a+\delta)\approx F(a)+J_F(a)\,\delta.$$
For a scalar function ($m=1$) the Jacobian is one row, $(\nabla f)^\top$. Entry $(i,j)$ answers: how fast does output $i$ respond to input $j$?

**Example.** Let $F(s,t)=(s^2-t^2,\;2st)$. Then
$$J_F=\begin{pmatrix}2s&-2t\\2t&2s\end{pmatrix},\qquad J_F(1,1)=\begin{pmatrix}2&-2\\2&2\end{pmatrix}.$$
Figure 5.4 shows this map. A small square at $(1,1)$ goes to a slightly curved cell, which the matrix $J_F(1,1)$ predicts as a parallelogram: the first column $(2,2)^\top$ is where the step $(1,0)$ goes, the second column $(-2,2)^\top$ is where $(0,1)$ goes.

![Left, a grid in the s-t plane with a small square marked at the point (1,1); right, the curved image grid under the squaring map with the image of the square and a dashed parallelogram that nearly coincides with it](../../assets/figures/w05/d2-jacobian-map.svg)

*Figure 5.4. The map $F(s,t)=(s^2-t^2,2st)$ sends the square $[1,1.4]^2$ (left, orange) to a curved cell (right, orange). The dashed parallelogram is the image predicted by $J_F(1,1)$. The smaller the square, the better the match.*

### 6. The chain rule as a product of matrices

If $G$ is applied after $F$, then near $a$ the linearisations compose:
$$G\bigl(F(a+\delta)\bigr)\approx G\bigl(F(a)+J_F\delta\bigr)\approx G(F(a))+J_G\,J_F\,\delta.$$
The matrix multiplying $\delta$ should be the Jacobian of the composite. It is.

> **Theorem 5.13 (Chain rule).** Let $U\subseteq\mathbb{R}^n$ and $V\subseteq\mathbb{R}^m$ be open, let $F:U\to\mathbb{R}^m$ with $F(U)\subseteq V$, and let $G:V\to\mathbb{R}^p$. If $F$ is differentiable at $a\in U$ and $G$ is differentiable at $F(a)$, then $G\circ F$ is differentiable at $a$ and
>
> $$J_{G\circ F}(a)=J_G\bigl(F(a)\bigr)\;J_F(a).$$

*Proof.* First a fact about matrices. If $K$ has rows $k_1^\top,\dots,k_m^\top$, the Cauchy-Schwarz inequality gives $\lVert Kv\rVert^2=\sum_i(k_i\cdot v)^2\le\sum_i\lVert k_i\rVert^2\,\lVert v\rVert^2$, so $\lVert Kv\rVert\le c_K\lVert v\rVert$ for every $v$, where $c_K$ is the square root of the sum of the squares of the entries of $K$. Now write $b=F(a)$, $M=J_F(a)$, $N=J_G(b)$, and $\varepsilon=F(a+\delta)-b=M\delta+E_F(\delta)$. Then
$$G(F(a+\delta))-G(b)=N\varepsilon+E_G(\varepsilon)=NM\,\delta+R(\delta),\qquad R(\delta)=N\,E_F(\delta)+E_G(\varepsilon).$$
The first part of $R$ satisfies $\lVert NE_F(\delta)\rVert\le c_N\lVert E_F(\delta)\rVert$, which is small compared with $\lVert\delta\rVert$. For the second, $\lVert\varepsilon\rVert\le c_M\lVert\delta\rVert+\lVert E_F(\delta)\rVert\le(c_M+1)\lVert\delta\rVert$ once $\delta$ is small, so $\varepsilon\to0$, and when $\varepsilon\neq0$
$$\frac{\lVert E_G(\varepsilon)\rVert}{\lVert\delta\rVert}\le\frac{\lVert E_G(\varepsilon)\rVert}{\lVert\varepsilon\rVert}\,(c_M+1)\to0,$$
while $E_G(\varepsilon)=0$ when $\varepsilon=0$. So $\lVert R(\delta)\rVert/\lVert\delta\rVert\to0$. Finally, the argument of Proposition 5.4, with $\delta=he_j$ and one component at a time, shows that a matrix with this property is the matrix of partial derivatives; so $NM=J_{G\circ F}(a)$ and $G\circ F$ is differentiable at $a$. $\square$

$$\boxed{\,J_{G\circ F}(a)=J_G\bigl(F(a)\bigr)\;J_F(a)\,}$$
The Jacobian of $G$ is evaluated at the *image point* $F(a)$, and the order of the factors matches the order of the maps, with the later map on the left. The shapes confirm it: if $F:\mathbb{R}^n\to\mathbb{R}^m$ and $G:\mathbb{R}^m\to\mathbb{R}^p$, then $J_G$ is $p\times m$, $J_F$ is $m\times n$ and the product is $p\times n$. Theorem 5.9 is the case $n=p=1$, and the one-variable rule $(g\circ f)'=g'f'$ is the case $n=m=p=1$.

**Example.** Take $F$ as above and $G(x,y)=(xy,\;x+y)$, so $J_G=\begin{pmatrix}y&x\\1&1\end{pmatrix}$. At $(s,t)=(1,1)$: $F=(0,2)$, so $J_G(0,2)=\begin{pmatrix}2&0\\1&1\end{pmatrix}$ and
$$J_{G\circ F}(1,1)=\begin{pmatrix}2&0\\1&1\end{pmatrix}\begin{pmatrix}2&-2\\2&2\end{pmatrix}=\begin{pmatrix}4&-4\\4&0\end{pmatrix}.$$
*Check by substitution.* $G(F(s,t))=\bigl(2s^3t-2st^3,\;s^2-t^2+2st\bigr)$. Its partial derivatives at $(1,1)$ are $(6s^2t-2t^3,\;2s^3-6st^2)=(4,-4)$ and $(2s+2t,\;-2t+2s)=(4,0)$, the two rows above.

For a scalar function composed with a map, the rule is usually written for gradients.

> **Corollary 5.14 (Gradient of a composite).** Let $U\subseteq\mathbb{R}^n$ and $V\subseteq\mathbb{R}^m$ be open, let $F:U\to\mathbb{R}^m$ with $F(U)\subseteq V$ be differentiable at $a$, and let $f:V\to\mathbb{R}$ be differentiable at $F(a)$. Then
>
> $$\nabla(f\circ F)(a)=J_F(a)^\top\,\nabla f\bigl(F(a)\bigr).$$

*Proof.* The Jacobian of a scalar function is the row $(\nabla f)^\top$, so Theorem 5.13 gives $\nabla(f\circ F)(a)^\top=\nabla f(F(a))^\top J_F(a)$. Transpose both sides. $\square$

With $f=x^2+y^2$ and the same $F$ at $(1,1)$: $\nabla f(0,2)=(0,4)^\top$, so $\nabla(f\circ F)=\begin{pmatrix}2&2\\-2&2\end{pmatrix}\begin{pmatrix}0\\4\end{pmatrix}=\begin{pmatrix}8\\8\end{pmatrix}$. Substitution agrees: $f(F(s,t))=(s^2+t^2)^2$ has $\partial_s=4s(s^2+t^2)=8$ at $(1,1)$. The transposed form, "multiply the gradient by $J^\top$", is the form Week 6 uses for backpropagation.

### 7. The determinant of the Jacobian

For a square Jacobian, $\det J$ measures how the map stretches area near the point. The reason is the picture in Figure 5.4: a small square of side $h$ is sent approximately to the parallelogram spanned by the columns of $J$ times $h$, and by the determinant-and-area result of Week 2, Day 2, that parallelogram has area $\lvert\det J\rvert\,h^2$. Day 5 makes this the change-of-variables formula. For the map above $\det J_F=4s^2+4t^2=8$ at $(1,1)$. A square of side $0.1$ (area $0.01$) is therefore sent to a cell of area about $0.08$. Its exact area, computed from its curved boundary, is $0.0883$; for side $0.05$ the prediction is $0.02$ and the exact area is $0.0210$. The ratio of exact to predicted area tends to $1$ as the cell shrinks.

If $\det J=0$ the matrix is not invertible: it flattens the plane onto a line, and some direction of input motion produces no output motion. A map whose Jacobian is singular at a point loses a degree of freedom there. Practice problem E1 finds where a two-link robot arm does so.

### 8. Check it by computer

```python
import numpy as np

F = lambda s, t: np.array([s**2 - t**2, 2 * s * t])
G = lambda x, y: np.array([x * y, x + y])
def jac(H, p, h=1e-6):                       # central-difference Jacobian
    p = np.array(p, float)
    cols = [(H(*(p + h * e)) - H(*(p - h * e))) / (2 * h) for e in np.eye(len(p))]
    return np.array(cols).T

p = (1.0, 1.0)
JF, JG = jac(F, p), jac(G, F(*p))
Jc = jac(lambda s, t: G(*F(s, t)), p)
print(np.round(JF, 4)); print(np.round(JG @ JF, 4))
print(np.allclose(Jc, JG @ JF, atol=1e-6))   # chain rule: True
```

The printed matrices are $J_F(1,1)$ and the product $J_GJ_F$; the last line confirms that differentiating the composite directly gives the same matrix.

## Today's work

<!-- plan:start -->
**Watch:** W05V3, W05V4, and W05V5. **Read:** W05R1 and the first page of W05E1. Practice: Session 32 problems; 18.S096 Problem Set 1, Problem 0.

**Task.** (a) For $f(x,y)=x^2+xy$ find $\nabla f$ at $(1,2)$. (b) Find the directional derivative of $f$ at $(1,2)$ along $(3,4)/5$ and the largest rate of increase at that point. (c) With $x=t$, $y=t^2$, find $\frac{d}{dt}f(x(t),y(t))$ at $t=1$ by substitution and by the chain rule. (d) For the polar map $(r,\theta)\mapsto(r\cos\theta,\,r\sin\theta)$ write the Jacobian matrix and its determinant.

**Check.** (a) $\nabla f=(2x+y,\,x)=(4,1)^\top$. (b) $(4\cdot3+1\cdot4)/5=3.2$; the maximum is $|\nabla f|=\sqrt{17}\approx4.123$. (c) $f=t^2+t^3$, so the derivative is $2t+3t^2=5$ at $t=1$; by the chain rule $(2x+y)\cdot1+x\cdot2t=3+2=5$. (d) $J=\begin{pmatrix}\cos\theta&-r\sin\theta\\\sin\theta&r\cos\theta\end{pmatrix}$ with $\det J=r$.

**Keep:** The chain rule written as a product of Jacobians and the determinant $r$ for polar coordinates, which returns in Day 4.
<!-- plan:end -->


## Practice with solutions

Work each problem on paper before opening the solution.

**A1 (routine).** For $f(x,y)=x^3-3xy+y^2$ at $(1,2)$ find $\nabla f$, the directional derivative along $\tfrac1{\sqrt2}(1,1)^\top$, and the direction and size of the steepest increase.

<details markdown="1">
<summary>Solution</summary>

$\nabla f=(3x^2-3y,\;-3x+2y)^\top=(-3,\,1)^\top$ at $(1,2)$. The unit vector $u=\tfrac1{\sqrt2}(1,1)^\top$ gives $D_uf=\tfrac1{\sqrt2}(-3+1)=-\sqrt2\approx-1.414$: $f$ decreases in that direction. The steepest increase is along $\tfrac1{\sqrt{10}}(-3,1)^\top$ at rate $\lVert\nabla f\rVert=\sqrt{10}\approx3.162$.

</details>

**A2 (routine).** Let $f(x,y)=xy^2$ and let a point move on the unit circle, $x=\cos t$, $y=\sin t$. Find $\dfrac{df}{dt}$ at $t=\pi/6$ by the chain rule, and check it by substituting first.

<details markdown="1">
<summary>Solution</summary>

$\nabla f=(y^2,\,2xy)$ and the velocity is $(-\sin t,\,\cos t)$. So $\dfrac{df}{dt}=-y^2\sin t+2xy\cos t=-\sin^3t+2\cos^2t\sin t$. At $t=\pi/6$, $\sin t=\tfrac12$ and $\cos^2t=\tfrac34$, giving $-\tfrac18+2\cdot\tfrac34\cdot\tfrac12=\tfrac58$. By substitution, $f=\cos t\,\sin^2t$ and its derivative is $-\sin^3t+2\cos^2t\sin t$, the same expression.

</details>

**B1 (standard).** Let $F(u,v)=(e^u\cos v,\;e^u\sin v)$ and $f(x,y)=xy$. Find $J_F$ and $\det J_F$. Then use $\nabla(f\circ F)=J_F^\top\nabla f$ to find $\partial_u(f\circ F)$ and $\partial_v(f\circ F)$, and check by substituting $F$ into $f$.

<details markdown="1">
<summary>Solution</summary>

$J_F=\begin{pmatrix}e^u\cos v&-e^u\sin v\\e^u\sin v&e^u\cos v\end{pmatrix}$ and $\det J_F=e^{2u}(\cos^2v+\sin^2v)=e^{2u}$. With $\nabla f=(y,x)^\top=e^u(\sin v,\cos v)^\top$:
$$J_F^\top\nabla f=e^{2u}\begin{pmatrix}\cos v\sin v+\sin v\cos v\\-\sin^2v+\cos^2v\end{pmatrix}=e^{2u}\begin{pmatrix}\sin2v\\\cos2v\end{pmatrix}.$$
Substitution: $f(F)=e^{2u}\sin v\cos v=\tfrac12e^{2u}\sin2v$, with $\partial_u=e^{2u}\sin2v$ and $\partial_v=e^{2u}\cos2v$. They agree.

</details>

**C1 (stretch: one downhill step).** For $f=x^2+4y^2$ start at $(2,1)$ and move to $(2,1)-0.05\,\nabla f$. (i) Find the new point and the true change in $f$. (ii) Predict the change from the first-order formula $\nabla f\cdot\delta$. (iii) Compare.

<details markdown="1">
<summary>Solution</summary>

(i) $\nabla f=(4,8)$, so $\delta=-0.05(4,8)=(-0.2,-0.4)$ and the new point is $(1.8,0.6)$. Then $f=3.24+1.44=4.68$, a change of $4.68-8=-3.32$. (ii) First order: $\nabla f\cdot\delta=-0.05\lVert\nabla f\rVert^2=-0.05\cdot80=-4$. (iii) The prediction is too low by $0.68$. The step was long and $f$ curves upward along it; the leftover $0.68$ is the second-order term that Day 3 computes exactly.

</details>

**D1 (find the error).** A student computes the directional derivative of $f=x^2+4y^2$ at $(2,1)$ along $v=(3,4)$ as $\nabla f\cdot v=4(3)+8(4)=44$, and concludes that $f$ rises at $44$ per unit distance. Why is this impossible, and what is the correct value?

<details markdown="1">
<summary>Solution</summary>

No directional derivative can exceed $\lVert\nabla f\rVert=\sqrt{80}\approx8.94$, and $44$ is far above it. The vector $v=(3,4)$ has length $5$, not $1$. The correct unit vector is $u=\tfrac15(3,4)$, giving $D_uf=44/5=8.8$, which is below $8.94$ as required.

</details>

**E1 (transfer: a two-link arm).** A planar arm with link lengths $2$ and $1$ has hand position $x=2\cos\theta_1+\cos(\theta_1+\theta_2)$, $y=2\sin\theta_1+\sin(\theta_1+\theta_2)$. Find the Jacobian of $(x,y)$ with respect to $(\theta_1,\theta_2)$, show $\det J=2\sin\theta_2$, and say what happens at $\theta_2=0$.

<details markdown="1">
<summary>Solution</summary>

$J=\begin{pmatrix}-2\sin\theta_1-\sin(\theta_1+\theta_2)&-\sin(\theta_1+\theta_2)\\2\cos\theta_1+\cos(\theta_1+\theta_2)&\cos(\theta_1+\theta_2)\end{pmatrix}$. Writing $\phi=\theta_1+\theta_2$, the determinant is $(-2\sin\theta_1-\sin\phi)\cos\phi+\sin\phi\,(2\cos\theta_1+\cos\phi)=2\bigl(\sin\phi\cos\theta_1-\cos\phi\sin\theta_1\bigr)=2\sin(\phi-\theta_1)=2\sin\theta_2$. At $\theta_2=0$ the determinant is $0$: the arm is stretched straight, the first column of $J$ is $3$ times the second, and the hand cannot move along the arm however the joints turn. At $\theta_2=\pi/2$ the determinant is $2$, the largest possible.

</details>

## Common mistakes

- **Using a vector that is not a unit vector.** $D_uf=\nabla f\cdot u$ needs $\lVert u\rVert=1$. A sign that this happened: a rate larger than $\lVert\nabla f\rVert$. Normalise first.
- **Multiplying Jacobians in the wrong order.** The later map goes on the left: $J_{G\circ F}=J_G J_F$. Check the shapes: the inner dimensions must match.
- **Evaluating $J_G$ at the input point instead of the image point.** In $J_G(F(a))$ the argument of $J_G$ is $F(a)$.
- **Mixing rows and columns.** The gradient is a column; the Jacobian of a scalar function is the row $(\nabla f)^\top$. Check that a product has the shape you expect before multiplying.
- **Treating the gradient as a point in the plane.** $\nabla f(a)$ is a direction attached to $a$, perpendicular to the level curve there, not a location.

## Why it matters

Training a model moves its parameters against the gradient of the loss, because the gradient is the direction of steepest increase (Train). The map from a robot's joint angles to the position of its hand has a Jacobian, and its determinant says where the arm loses a direction of motion (Rob, Ctrl). A deep network is a composition of simple maps, so the chain rule as a product of Jacobians is exactly how its derivative is built, layer by layer; Week 6 turns this into backpropagation (Train). The order in which the Jacobian product is multiplied also decides how much arithmetic it costs, which links back to Week 2, Day 4.

## Self-test

1. If $F:\mathbb{R}^3\to\mathbb{R}^2$, what is the shape of $J_F$?
2. At a point $\nabla f=(5,12)^\top$. What are the largest directional derivative and the direction that achieves it? Give one direction in which $D_uf=0$.
3. A path has velocity $(2,-1)$ at a point where $\nabla f=(3,4)^\top$. How fast does $f$ change along the path?
4. $F:\mathbb{R}^2\to\mathbb{R}^3$ and $G:\mathbb{R}^3\to\mathbb{R}$. What is the shape of $J_{G\circ F}$, and which two matrices are multiplied, in which order?
5. What does $\det J=0$ at a point say about the map near that point?

<details markdown="1">
<summary>Answers</summary>

1. $2\times3$ (two outputs, three inputs).
2. The largest value is $13$, in the direction $\tfrac1{13}(5,12)^\top$. One zero direction is $\tfrac1{13}(12,-5)^\top$.
3. $\nabla f\cdot x'=3(2)+4(-1)=2$.
4. $1\times2$. It is $J_G\,J_F$ with $J_G$ of shape $1\times3$ on the left and $J_F$ of shape $3\times2$ on the right.
5. Near that point the map squashes area to zero to first order: the Jacobian is not invertible and some direction of input motion produces no output motion.

</details>

## Teacher's notes

<details markdown="1">
<summary>Teacher's notes</summary>

**Emphasise.** One idea runs through the whole day: the derivative is the best linear map near a point, and everything else (gradient, directional derivative, chain rule) is bookkeeping for that linear map. The chain rule is "compose the linear maps", and composing linear maps is matrix multiplication. The proofs are short once Definition 5.6 is on the board: Theorem 5.8 puts $\delta=hu$ into it, Corollary 5.10 is the Cauchy-Schwarz inequality, and Theorem 5.13 is two error terms that are each small compared with the step.

**Board plan (about 30 minutes of the Open and Read blocks).** Draw Figure 5.3 by hand: ellipses, one point, the gradient arrow crossing at a right angle. Write $D_uf=\lVert\nabla f\rVert\cos\theta$ beside it and let the class read off the three cases. Then write $G\circ F$ with the two linearisations composed and read off $J_GJ_F$. Keep the shapes visible: write $p\times m$, $m\times n$ under the matrices.

**Ask.** "Which way is downhill, and why is that not just $-x$?" "If two maps are applied in the order $F$ then $G$, which Jacobian is on the left, and how would a shape mismatch tell you if you got it wrong?" Ask students to predict the sign of a directional derivative from Figure 5.3 before computing it.

**Spot the misconception.** A student who reports a directional derivative above $\lVert\nabla f\rVert$ has not normalised. A student who puts $J_F$ on the left has composed backwards; have them state the shapes. A student who evaluates $J_G$ at $a$ rather than $F(a)$ gets numbers that fail the substitution check.

**If time is short.** Do sections 1 to 4 and 6; leave the determinant discussion for Day 4, where the polar factor $r$ appears. Do A1, B1 and D1 in class and set C1 and E1 as follow-up. The first page of W05E1 is an optional companion for E1.

</details>

## Go further

- Show that for $f(x)=\tfrac12x^\top Mx$ with $M$ symmetric the gradient is $Mx$, by checking the case $M=\begin{pmatrix}a&b\\b&c\end{pmatrix}$ componentwise. (Week 6 proves it in general.)
- The directional derivative $D_uf=\nabla f\cdot u$ is a linear function of $u$. Use it to show that the unit vector minimising $D_uf$ is $-\nabla f/\lVert\nabla f\rVert$.
- Compute $J_{F\circ G}$ for the maps of section 6 in the other order, at a point of your choice. Is it equal to $J_{G\circ F}$ at the same input? Explain what this says about the order of composition.
