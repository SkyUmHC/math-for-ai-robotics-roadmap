# Day 1: Vectors, the Dot Product, and Norms

**Today's question.** How do you measure the length of a vector, the agreement between two vectors, and the angle between them, and why are there several different ways to measure length?

**By the end of today you can:**

- compute the dot product of two vectors and use it to test perpendicularity and to find the angle with $\cos\theta=\dfrac{u\cdot v}{\lVert u\rVert\lVert v\rVert}$;
- compute the $\ell_0$ count and the $\ell_1$, $\ell_2$ and $\ell_\infty$ norms of a vector, and order them by size;
- prove the Cauchy-Schwarz inequality from the fact that a squared length is never negative, and say when it is an equality;
- check the three norm axioms for $\ell_1$ and show, with one scaling, that the $\ell_0$ count fails one of them;
- explain from the shape of the unit balls why the $\ell_1$ norm favours vectors with many zeros.

**You need.** School algebra, the Pythagorean theorem, and from Week 1 the cosine on the unit circle (Day 2) and sum notation $\sum$ (Day 4).

## Study notes

### 1. Vectors and what you can do with them

A vector in $\mathbb{R}^n$ is a list of $n$ real numbers, written as a column:
$$u=\begin{pmatrix}u_1\\u_2\\\vdots\\u_n\end{pmatrix}.$$
In this course every vector is a column unless it is transposed: $u^\top$ is the same list written as a row. A vector can be read as a point, as an arrow from the origin to that point, or as a row of a data table (a word embedding with $768$ numbers is a point of $\mathbb{R}^{768}$). The arrow picture is the best one for geometry and the list picture is the best one for computing, and you will move between them all week.

Two operations are defined entry by entry: $u+v$ adds corresponding entries and $c\,u$ multiplies every entry by the number $c$. A *linear combination* is a sum of scaled vectors. For $a=(2,-1,3)^\top$ and $b=(1,4,0)^\top$,
$$2a-3b=(4-3,\;-2-12,\;6-0)^\top=(1,-14,6)^\top.$$
Nearly everything in linear algebra is built from linear combinations.

### 2. The dot product

> **Definition 2.1 (Dot product).** For $u,v\in\mathbb{R}^n$, the dot product (or inner product) of $u$ and $v$ is the real number
>
> $$u\cdot v=u^\top v=\sum_{i=1}^{n}u_iv_i=u_1v_1+u_2v_2+\dots+u_nv_n.$$

Multiply entry by entry, then add. For $u=(2,1,3)^\top$ and $v=(1,-2,4)^\top$:
$$u\cdot v=2\cdot1+1\cdot(-2)+3\cdot4=12.$$

> **Proposition 2.2 (Properties of the dot product).** For all $u,v,w\in\mathbb{R}^n$ and $c\in\mathbb{R}$:
>
> (a) symmetry, $u\cdot v=v\cdot u$;
>
> (b) linearity in each slot, $(cu+w)\cdot v=c\,(u\cdot v)+w\cdot v$;
>
> (c) positive definiteness, $u\cdot u\ge0$, with $u\cdot u=0$ if and only if $u=0$.

*Proof.* (a) $u_iv_i=v_iu_i$ for each $i$. (b) $\sum_i(cu_i+w_i)v_i=c\sum_iu_iv_i+\sum_iw_iv_i$. (c) $u\cdot u=\sum_iu_i^2$ is a sum of squares of real numbers, so it is $\ge0$, and it is $0$ only if every $u_i=0$. $\square$

*Meaning.* The product $u_iv_i$ is large and positive when the two entries agree in sign and size, and negative when they disagree. So $u\cdot v$ is a score of agreement. When the two vectors are, say, a query and a key, that score is exactly what an attention layer computes; when they are two embeddings, it is one way to rank how alike they are.

### 3. Length and distance

By Pythagoras the length of $u=(u_1,u_2)$ in the plane is $\sqrt{u_1^2+u_2^2}$, and applying the theorem twice gives the same pattern in $\mathbb{R}^3$. The definition copies this pattern into every dimension.

> **Definition 2.3 (Euclidean norm, distance, unit vector).** For $u\in\mathbb{R}^n$, the Euclidean norm, or $\ell_2$ norm, is
>
> $$\lVert u\rVert_2=\sqrt{u\cdot u}=\sqrt{u_1^2+\dots+u_n^2}.$$
>
> The distance between $u,v\in\mathbb{R}^n$ is $\lVert u-v\rVert_2$. A vector with $\lVert u\rVert_2=1$ is a unit vector.

Write $\lVert u\rVert$ for $\lVert u\rVert_2$ when no other norm is in play. The square root exists because $u\cdot u\ge0$ (Proposition 2.2). For $u=(2,1,3)^\top$: $\lVert u\rVert^2=14$ and $\lVert u\rVert=\sqrt{14}\approx3.742$. With $v=(1,-2,4)^\top$, $u-v=(1,3,-1)^\top$, so the distance from $u$ to $v$ is $\sqrt{11}\approx3.317$. Dividing a nonzero vector by its length gives a unit vector, $u/\lVert u\rVert$, which keeps the direction and discards the size; this step is called *normalisation*.

### 4. The angle between two vectors

> **Proposition 2.4 (Dot product and angle).** Let $u,v$ be nonzero vectors of $\mathbb{R}^2$ or $\mathbb{R}^3$, drawn from the origin, and let $\theta\in[0,\pi]$ be the angle between them. Then
>
> $$u\cdot v=\lVert u\rVert\,\lVert v\rVert\cos\theta,\qquad \cos\theta=\frac{u\cdot v}{\lVert u\rVert\lVert v\rVert}.$$

*Proof.* The three points $0$, $u$, $v$ form a triangle with sides $\lVert u\rVert$, $\lVert v\rVert$ and $\lVert u-v\rVert$ (if $u$ and $v$ are parallel the triangle is flat and the same formula holds with $\cos\theta=\pm1$). The law of cosines (Pythagoras corrected by the cosine from Week 1, Day 2) gives
$$\lVert u-v\rVert^2=\lVert u\rVert^2+\lVert v\rVert^2-2\lVert u\rVert\lVert v\rVert\cos\theta.$$
Expanding the left side with Proposition 2.2 gives a second expression,
$$\lVert u-v\rVert^2=(u-v)\cdot(u-v)=\lVert u\rVert^2-2\,u\cdot v+\lVert v\rVert^2.$$
Comparing the two, the squared lengths cancel and $u\cdot v=\lVert u\rVert\lVert v\rVert\cos\theta$ remains. $\square$

So the sign of $u\cdot v$ is the sign of $\cos\theta$: positive for an acute angle, zero for a right angle, negative for an obtuse one. In particular $u\perp v$ exactly when $u\cdot v=0$, so $(1,2,-1)^\top$ and $(3,-1,1)^\top$ are perpendicular because $3-2-1=0$.

**Worked example 1.** Let $u=(1,2,2)^\top$ and $v=(2,3,6)^\top$. Then $u\cdot v=2+6+12=20$, $\lVert u\rVert=\sqrt{9}=3$ and $\lVert v\rVert=\sqrt{49}=7$. So $\cos\theta=\dfrac{20}{21}\approx0.952$ and $\theta\approx17.8^\circ$. The two vectors point almost the same way, as the numbers suggest.

**Worked example 2 (similarity).** A query is $q=(3,4)^\top$. Two candidates are $x_1=(10,0)^\top$ and $x_2=(2,3)^\top$. The dot products are $q\cdot x_1=30$ and $q\cdot x_2=18$, so the raw dot product prefers $x_1$. The cosines are $\dfrac{30}{5\cdot10}=0.6$ and $\dfrac{18}{5\sqrt{13}}\approx0.998$, so by angle $x_2$ is far closer. The dot product rewards length as well as direction; the cosine ignores length. Which to use is a modelling choice, and similarity search systems often normalise their vectors so that the two agree.

### 5. The Cauchy-Schwarz inequality

Proposition 2.4 suggests $\lvert u\cdot v\rvert\le\lVert u\rVert\lVert v\rVert$, because $\lvert\cos\theta\rvert\le1$. That argument is only valid where an angle can be drawn, so here is a proof that needs no angle and works in every dimension.

> **Theorem 2.5 (Cauchy-Schwarz inequality).** For all $u,v\in\mathbb{R}^n$,
>
> $$\lvert u\cdot v\rvert\le\lVert u\rVert\,\lVert v\rVert,$$
>
> with equality exactly when one vector is a multiple of the other.

*Proof.* If $v=0$ both sides are $0$ and $v=0\cdot u$, so take $v\neq0$. For any real number $t$, a squared length is not negative:
$$0\le\lVert u-tv\rVert^2=\lVert u\rVert^2-2t\,(u\cdot v)+t^2\lVert v\rVert^2.$$
This is a quadratic in $t$ with positive leading coefficient that is never below zero, so it cannot have two different real roots, and its discriminant must be at most zero:
$$4(u\cdot v)^2-4\lVert u\rVert^2\lVert v\rVert^2\le0.$$
Rearranging and taking square roots gives the inequality. Equality means the discriminant is zero, so the quadratic has a root $t_0$ with $\lVert u-t_0v\rVert=0$, that is $u=t_0v$. Conversely, if $u=t_0v$ then $\lvert u\cdot v\rvert=\lvert t_0\rvert\lVert v\rVert^2=\lVert u\rVert\lVert v\rVert$. $\square$

For worked example 1, $20\le21$, close to equality, as the small angle suggested. For $u=(1,2,2)^\top$ and $2u$: $u\cdot2u=18=3\cdot6$, equality.

> **Corollary 2.6 (Triangle inequality).** For all $u,v\in\mathbb{R}^n$, $\lVert u+v\rVert\le\lVert u\rVert+\lVert v\rVert$.

*Proof.* By Proposition 2.2 and Theorem 2.5, $\lVert u+v\rVert^2=\lVert u\rVert^2+2\,u\cdot v+\lVert v\rVert^2\le\lVert u\rVert^2+2\lVert u\rVert\lVert v\rVert+\lVert v\rVert^2=(\lVert u\rVert+\lVert v\rVert)^2$. Both sides are non-negative, so take square roots. $\square$

Check with the same vectors: $u+v=(3,5,8)^\top$, $\lVert u+v\rVert=\sqrt{98}\approx9.899\le3+7=10$.

Theorem 2.5 is what lets the angle formula be used as a definition in $\mathbb{R}^n$, where nothing can be drawn: for nonzero vectors the quotient below always lies in $[-1,1]$, so it is the cosine of exactly one angle in $[0,\pi]$.

> **Definition 2.7 (Angle and orthogonality in $\mathbb{R}^n$).** For nonzero $u,v\in\mathbb{R}^n$, the angle between them is the unique $\theta\in[0,\pi]$ with
>
> $$\cos\theta=\frac{u\cdot v}{\lVert u\rVert\,\lVert v\rVert}.$$
>
> Vectors $u,v\in\mathbb{R}^n$ (zero allowed) are orthogonal, written $u\perp v$, when $u\cdot v=0$.

The quantity $\cos\theta$ is called the *cosine similarity* of $u$ and $v$.

### 6. Norms: what counts as a length

Length can be measured in more than one way. What every sensible measure shares is fixed by three axioms.

> **Definition 2.8 (Norm).** A norm on $\mathbb{R}^n$ is a function $x\mapsto\lVert x\rVert$ from $\mathbb{R}^n$ to $\mathbb{R}$ such that for all $x,y\in\mathbb{R}^n$ and $c\in\mathbb{R}$:
>
> (N1) positivity, $\lVert x\rVert\ge0$, and $\lVert x\rVert=0$ only when $x=0$;
>
> (N2) homogeneity, $\lVert c\,x\rVert=\lvert c\rvert\,\lVert x\rVert$;
>
> (N3) triangle inequality, $\lVert x+y\rVert\le\lVert x\rVert+\lVert y\rVert$.

The Euclidean norm satisfies all three: (N1) is Proposition 2.2(c), (N2) is $\sqrt{c^2\,x\cdot x}=\lvert c\rvert\lVert x\rVert$, and (N3) is Corollary 2.6. Three more measures are in daily use.

> **Definition 2.9 ($\ell_1$ norm, $\ell_\infty$ norm, $\ell_0$ count).** For $x\in\mathbb{R}^n$,
>
> $$\lVert x\rVert_1=\sum_{i=1}^n\lvert x_i\rvert,\qquad \lVert x\rVert_\infty=\max_{1\le i\le n}\lvert x_i\rvert,\qquad \lVert x\rVert_0=\#\{i:x_i\neq0\}.$$

The $\ell_1$ norm adds absolute values (the walking distance in a city of square blocks, also called the *Manhattan* or *taxicab* norm). The $\ell_\infty$ norm, the *maximum norm*, is the largest single entry in absolute value. The $\ell_0$ count is the number of nonzero entries, also called the *support size* of $x$.

> **Proposition 2.10 (Which of these are norms).** $\lVert\cdot\rVert_1$ and $\lVert\cdot\rVert_\infty$ are norms on $\mathbb{R}^n$. For $n\ge1$, the $\ell_0$ count is not a norm: it satisfies (N1) and (N3) but not (N2).

*Proof.* For $\ell_1$, (N1) and (N2) are immediate from $\lvert cx_i\rvert=\lvert c\rvert\lvert x_i\rvert$. For (N3), $\lvert x_i+y_i\rvert\le\lvert x_i\rvert+\lvert y_i\rvert$ for each entry, and adding over $i$ gives the claim. For $\ell_\infty$ the same entry-wise inequality gives $\lvert x_i+y_i\rvert\le\lVert x\rVert_\infty+\lVert y\rVert_\infty$ for every $i$, so the largest left side obeys it too. For $\ell_0$: a sum can be nonzero only where at least one summand is, which gives (N3), and (N1) is clear. Now take any $x\neq0$ and $c=2$. Then $2x$ has the same nonzero entries as $x$, so $\lVert2x\rVert_0=\lVert x\rVert_0$, while (N2) demands $2\lVert x\rVert_0\neq\lVert x\rVert_0$. $\square$

The name "$\ell_0$ norm" is common, but it is a count. It still matters: the number of nonzero weights in a pruned network is its $\ell_0$ count.

**Worked example 3.** Let $z=(-2,0,5,0,-1,4)^\top$. Then $\lVert z\rVert_0=4$, $\lVert z\rVert_1=2+5+1+4=12$, $\lVert z\rVert_2=\sqrt{4+25+1+16}=\sqrt{46}\approx6.782$ and $\lVert z\rVert_\infty=5$. Notice $\lVert z\rVert_\infty\le\lVert z\rVert_2\le\lVert z\rVert_1$. This is no accident.

> **Proposition 2.11 (Comparison of norms).** For every $x\in\mathbb{R}^n$,
>
> $$\lVert x\rVert_\infty\le\lVert x\rVert_2\le\lVert x\rVert_1\le\sqrt{\lVert x\rVert_0}\,\lVert x\rVert_2\le\sqrt n\,\lVert x\rVert_2.$$

*Proof.* The first inequality holds because the largest entry squared is one of the non-negative terms of $\sum x_i^2$. The second holds because $(\sum\lvert x_i\rvert)^2=\sum x_i^2+(\text{cross terms}\ge0)\ge\sum x_i^2$. For the third, let $s$ be the vector with $s_i=1$ where $x_i\neq0$ and $s_i=0$ elsewhere, and let $a$ be the vector of absolute values $\lvert x_i\rvert$. Then $\lVert x\rVert_1=a\cdot s\le\lVert a\rVert_2\lVert s\rVert_2=\lVert x\rVert_2\sqrt{\lVert x\rVert_0}$ by Theorem 2.5. The last holds because $\lVert x\rVert_0\le n$. $\square$

For $z$: $12\le\sqrt4\cdot6.782=13.56$.

### 7. The shape of the unit balls

The *unit ball* of a norm is the set of vectors of norm at most $1$. Figure 2.1 draws the four in the plane.

![Four panels showing the points of the plane with l0 count one or less (the two axes), the l1 unit ball (a diamond), the l2 unit ball (a disc) and the l-infinity unit ball (a square)](../../assets/figures/w02/d1-norm-balls.svg)

*Figure 2.1. The unit balls of the $\ell_0$ count, $\ell_1$, $\ell_2$ and $\ell_\infty$ in the plane. The $\ell_1$ ball has its corners on the axes.*

The $\ell_1$ ball is a diamond whose corners lie on the axes. Now ask for the point of a line with the smallest norm. For the line $x+2y=4$, the point of smallest $\ell_2$ norm is $(0.8,\,1.6)$, which has two nonzero entries. The smallest $\ell_1$ norm is at the corner $(0,2)$, with norm $2$ against $2.4$ for $(0.8,1.6)$, and it has one nonzero entry. Growing a diamond until it first touches the line, it touches at a corner, and a corner is a point with zeros (Figure 2.2). That is why $\ell_1$ is the standard convex stand-in for the $\ell_0$ count when you want a sparse answer. This is stated here, not proved; Week 11 returns to it.

![A line crossing the first quadrant with a growing diamond touching it at the point (0,2) on the vertical axis and a growing circle touching it at (0.8,1.6)](../../assets/figures/w02/d1-sparse.svg)

*Figure 2.2. On the line $x+2y=4$ the smallest $\ell_1$ ball touches at the sparse corner $(0,2)$; the smallest $\ell_2$ ball touches at $(0.8,1.6)$.*

### 8. Check it by computer

```python
import numpy as np

z = np.array([-2.0, 0, 5, 0, -1, 4])
print(np.count_nonzero(z), np.linalg.norm(z, 1),
      np.linalg.norm(z), np.linalg.norm(z, np.inf))   # 4, 12, sqrt(46), 5

q = np.array([3.0, 4.0])
X = np.array([[10.0, 0.0], [2.0, 3.0]])               # one candidate per row
dots = X @ q
cosines = dots / (np.linalg.norm(X, axis=1) * np.linalg.norm(q))
print(dots, cosines)                                  # 30, 18 and 0.6, 0.998
```

The same two lines, a matrix times a vector and a division by norms, score a million candidates at once. Day 2 explains why the product `X @ q` is a matrix acting on a vector.

## Today's work

<!-- plan:start -->
**Watch:** W02V2 (and W02V1 if time allows; the two total about 63 min). **Read:** W02R1. Practice: Paul's dot-product problems with solutions.

**Task.** Let $u=(3,-4,0,2)$ and $v=(1,2,-1,0)$. (a) Find the $\ell_0$ count, $\ell_1$, $\ell_2$, and $\ell_\infty$ norms of $u$. (b) Find $u\cdot v$ and the cosine of the angle between $u$ and $v$. (c) Check the Cauchy-Schwarz inequality $|u\cdot v|\le\|u\|_2\|v\|_2$ for these vectors. (d) Why is the $\ell_0$ count not a norm? (Hint: scale $u$ by $2$.)

**Check.** (a) $3$ nonzero entries, $\ell_1=9$, $\ell_2=\sqrt{29}\approx5.385$, $\ell_\infty=4$. (b) $u\cdot v=3-8+0+0=-5$; $\|v\|_2=\sqrt6\approx2.449$; cosine $\frac{-5}{\sqrt{29}\sqrt6}\approx-0.379$. (c) $5\le5.385\cdot2.449\approx13.19$. (d) A norm must satisfy $\|2u\|=2\|u\|$, but the nonzero count of $2u$ is still $3$.

**Keep:** The four norm values and the cosine formula $\cos\theta=\frac{u\cdot v}{\|u\|\|v\|}$.
<!-- plan:end -->

## Practice with solutions

Work each problem on paper before opening the solution.

**A1 (routine).** For $p=(3,-1,0,-2,0,2)^\top$ find $\lVert p\rVert_0$, $\lVert p\rVert_1$, $\lVert p\rVert_2$ and $\lVert p\rVert_\infty$.

<details markdown="1">
<summary>Solution</summary>

Nonzero entries: $3,-1,-2,2$, so $\lVert p\rVert_0=4$. Absolute values add to $3+1+2+2=8$. Squares add to $9+1+4+4=18$, so $\lVert p\rVert_2=\sqrt{18}=3\sqrt2\approx4.243$. The largest absolute entry is $3$. Order check: $3\le4.243\le8$.

</details>

**A2 (routine).** Find $a\cdot b$, the cosine of the angle and the angle for $a=(1,-1,2)^\top$ and $b=(2,0,1)^\top$. Confirm the Cauchy-Schwarz inequality.

<details markdown="1">
<summary>Solution</summary>

$a\cdot b=2+0+2=4$, $\lVert a\rVert=\sqrt6$ and $\lVert b\rVert=\sqrt5$, so $\cos\theta=\dfrac{4}{\sqrt{30}}\approx0.730$ and $\theta\approx43.1^\circ$ (acute, as $a\cdot b>0$). Cauchy-Schwarz: $4\le\sqrt{30}\approx5.477$.

</details>

**B1 (standard).** (i) Find $t$ so that $(t,2,-1)^\top$ is perpendicular to $(3,1,5)^\top$. (ii) Find the unit vector in the direction of $(2,-3,6)^\top$ and check its length.

<details markdown="1">
<summary>Solution</summary>

(i) The dot product must vanish: $3t+2-5=0$, so $t=1$. Check: $(1,2,-1)\cdot(3,1,5)=3+2-5=0$. (ii) $\lVert(2,-3,6)\rVert=\sqrt{4+9+36}=7$, so the unit vector is $\left(\tfrac27,-\tfrac37,\tfrac67\right)^\top$. Its squared length is $\tfrac{4+9+36}{49}=1$.

</details>

**C1 (stretch: cosine and distance).** For unit vectors $u,v$ show that $\lVert u-v\rVert^2=2-2\cos\theta$. Verify it for $u=(0.6,0.8)^\top$ and $v=(1,0)^\top$, and say what it implies for ranking by cosine versus ranking by distance.

<details markdown="1">
<summary>Solution</summary>

From Section 4, $\lVert u-v\rVert^2=\lVert u\rVert^2+\lVert v\rVert^2-2\,u\cdot v=1+1-2\cos\theta$. For the example, $u\cdot v=0.6=\cos\theta$, so the formula gives $2-1.2=0.8$. Directly, $u-v=(-0.4,0.8)^\top$ and $0.16+0.64=0.8$. So for unit vectors a larger cosine means a smaller distance: the two rankings agree exactly.

</details>

**D1 (find the error).** A student computes the cosine between $u=(3,4)^\top$ and $v=(5,12)^\top$ as $\dfrac{u\cdot v}{\lVert u\rVert+\lVert v\rVert}=\dfrac{63}{18}=3.5$. Find the mistake from the answer alone, then correct it.

<details markdown="1">
<summary>Solution</summary>

A cosine lies in $[-1,1]$, so $3.5$ is impossible. The denominator must be the product $\lVert u\rVert\lVert v\rVert$, not the sum. With $\lVert u\rVert=5$ and $\lVert v\rVert=13$: $\cos\theta=\dfrac{63}{65}\approx0.969$.

</details>

**E1 (transfer: scores and ranking).** A query is $q=(1,0,2)^\top$ and three keys are $k_1=(2,1,0)^\top$, $k_2=(0,3,1)^\top$, $k_3=(1,1,1)^\top$. Rank the keys by dot product with $q$, then by cosine. Do the rankings agree?

<details markdown="1">
<summary>Solution</summary>

Dot products: $q\cdot k_1=2$, $q\cdot k_2=2$, $q\cdot k_3=3$. The dot product ranks $k_3$ first and ties $k_1$ with $k_2$. With $\lVert q\rVert=\sqrt5$ and $\lVert k_1\rVert=\sqrt5$, $\lVert k_2\rVert=\sqrt{10}$, $\lVert k_3\rVert=\sqrt3$: cosines are $0.4$, $\tfrac{2}{\sqrt{50}}\approx0.283$ and $\tfrac{3}{\sqrt{15}}\approx0.775$. Cosine ranks $k_3$, $k_1$, $k_2$. The top key is the same, but the cosine breaks the tie because $k_2$ is longer without pointing more nearly toward $q$.

</details>

## Common mistakes

- **Adding the norms instead of multiplying them in the cosine.** The denominator is $\lVert u\rVert\lVert v\rVert$. A sign of the slip: a cosine outside $[-1,1]$.
- **Forgetting the square root in the $\ell_2$ norm.** $u\cdot u$ is the squared length. A sign: the "length" of $(3,4)$ comes out as $25$ instead of $5$.
- **Calling the $\ell_0$ count a norm.** It is not, because scaling does not scale it. Test any proposed norm with $\lVert2x\rVert=2\lVert x\rVert$ before using it.
- **Using Cauchy-Schwarz as an equality.** It is an inequality; equality needs parallel vectors. A sign: you wrote $=$ where the two sides are $20$ and $21$.
- **Taking the absolute value too late.** $\lvert u\cdot v\rvert$ is the absolute value of the whole sum, not the sum of absolute values; the second is a different and larger quantity.

## Why it matters

A score $q^\top k$ is the dot product inside every attention layer (Inf), and the cosine of the angle between two embedding vectors is how many search systems rank near neighbours (DB, Inf). The $\ell_1$ norm is the convex substitute for the $\ell_0$ count that is used to push weights toward zero when pruning a network (Train, Inf), and a distance threshold on sensor readings is a norm in use (Rob). Choosing between $\ell_2$ and $\ell_\infty$ decides whether one large error or the total error matters (Ctrl).

## Self-test

1. Compute $u\cdot v$ for $u=(1,-3,2)^\top$ and $v=(4,1,-2)^\top$. Is the angle acute, right or obtuse?
2. Which norm rule does the $\ell_0$ count break, and which scaling shows it?
3. Order $\lVert x\rVert_1$, $\lVert x\rVert_2$, $\lVert x\rVert_\infty$ for $x=(3,-4)^\top$ and state the general pattern.
4. What is the cosine of the angle between $u$ and $-u$? Between $u$ and $5u$?
5. When is $\lvert u\cdot v\rvert=\lVert u\rVert\lVert v\rVert$?

<details markdown="1">
<summary>Answers</summary>

1. $4-3-4=-3$. Negative, so the angle is obtuse.
2. Homogeneity: $\lVert2x\rVert_0=\lVert x\rVert_0\neq2\lVert x\rVert_0$ for $x\neq0$.
3. $\lVert x\rVert_1=7$, $\lVert x\rVert_2=5$, $\lVert x\rVert_\infty=4$, so $\lVert x\rVert_\infty\le\lVert x\rVert_2\le\lVert x\rVert_1$ always.
4. $-1$ and $+1$. The cosine depends only on direction.
5. Exactly when one vector is a multiple of the other (or one is zero).

</details>

## Teacher's notes

<details markdown="1">
<summary>Teacher's notes</summary>

**Emphasise.** The proof of Cauchy-Schwarz uses only "a squared length is not negative", and it works in any dimension. Students who see it as a trick to remember rather than a one-line argument will not trust the cosine formula in $\mathbb{R}^{768}$, where no angle can be drawn. Say plainly that the angle is *defined* by the formula in high dimensions.

**Board plan (about 25 minutes).** Draw the triangle $0,u,v$ and derive $u\cdot v=\lVert u\rVert\lVert v\rVert\cos\theta$ from the two expansions of $\lVert u-v\rVert^2$. Then draw the quadratic in $t$ and mark its discriminant. Finish with the four unit balls side by side and grow the diamond against a line.

**Ask.** Before computing, ask for the sign of $u\cdot v$ from a sketch. Ask which of $\ell_1,\ell_2,\ell_\infty$ is the largest for $(1,1,1,1)$ and why (they are $4,2,1$). Ask what $\lVert x\rVert_0$ would have to do for $\lVert2x\rVert$ to be $2\lVert x\rVert$.

**Spot the misconception.** A student who writes $\lVert u\rVert=u_1+u_2+\dots$ has the $\ell_1$ norm in mind without absolute values. A cosine outside $[-1,1]$ means a sum was used where a product belongs.

**If time is short.** Keep Sections 2 to 4 and the $\ell_0$ counterexample. Leave the sparsity picture and C1 for the weekend; they return in Week 11.

</details>

## Go further

- For each inequality of Proposition 2.11, find exactly when equality holds. (For $\lVert x\rVert_1\le\sqrt n\,\lVert x\rVert_2$, use the equality case of Theorem 2.5 with the vector of ones.)
- Draw the set $\{x:\lVert x\rVert_p=1\}$ in the plane for $p=\tfrac12$, $1$, $2$ and $4$, using the formula $\left(\sum\lvert x_i\rvert^p\right)^{1/p}$. For which $p$ does the set stop being convex? Compare with W02V2.
- Read VMLS exercise 3.5 (W02R1) and say which parts you can now solve.
