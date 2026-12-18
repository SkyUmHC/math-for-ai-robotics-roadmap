# Day 2: Least Squares as Projection

**Today's question.** When $Ax=b$ has no solution, which $\hat{x}$ makes $A\hat{x}$ as close to $b$ as possible, and why is the answer a projection onto the column space of $A$?

**By the end of today you can:**

- set up $A$ and $b$ for a straight-line fit, and for a model such as $y=C+Dt^2$ that is linear in its unknowns;
- derive the normal equations $A^\top A\hat{x}=A^\top b$ from the single condition that the error is perpendicular to every column of $A$;
- solve them for $\hat{x}$, then compute the projection $p=A\hat{x}$ and the error $e=b-p$, and check $A^\top e=0$;
- state when $A^\top A$ is invertible and write the projection matrix $P=A(A^\top A)^{-1}A^\top$;
- explain why the residuals of a line fit sum to zero and why the fitted line passes through the point of means.

**You need.** Day 1 (projection onto a line, the error is perpendicular). Week 2, Day 2 (a matrix times a vector is a combination of the columns) and Day 5 (column space, rank, null space; independent columns mean a trivial null space). Week 2, Day 3 (solving a small system by elimination) and Day 4 (transposes and products).

## Study notes

### 1. The problem

Measurements never agree exactly. Suppose you measure a quantity four times and want to fit a straight line to the readings. A line has two unknowns and each reading gives one equation, so there are more equations than unknowns and, almost always, no exact solution.

Write the system as $Ax=b$ with $A$ an $m\times n$ matrix and $m>n$. By Week 2, Day 2, $Ax=x_1a_1+\dots+x_na_n$ is a combination of the columns of $A$, so $Ax=b$ is solvable exactly when $b$ lies in the column space $C(A)$. When it does not, we settle for the best approximation: choose $\hat{x}$ so that the *sum of the squared errors*
$$\lVert b-Ax\rVert^2=(b_1-(Ax)_1)^2+\dots+(b_m-(Ax)_m)^2$$
is as small as possible. This is the **least squares** problem. Squares are used because they are smooth, because large errors are punished more than small ones, and above all because Pythagoras works for them: that is what makes the solution a projection. (Week 10 gives a statistical reason.)

> **Definition 3.6 (Least-squares solution).** Let $A\in\mathbb{R}^{m\times n}$ and $b\in\mathbb{R}^m$. A vector $\hat{x}\in\mathbb{R}^n$ is a least-squares solution of $Ax=b$ if $\lVert b-A\hat{x}\rVert\le\lVert b-Ax\rVert$ for every $x\in\mathbb{R}^n$. The vector $p=A\hat{x}$ is the fitted vector and $e=b-A\hat{x}$ is the residual (or error).

### 2. A line fit as $Ax=b$

To fit $y=C+Dt$ to points $(t_i,y_i)$, ask that $C+Dt_i=y_i$ for every $i$. The unknowns are $C$ and $D$. The first column of $A$ is all ones (the coefficient of $C$) and the second holds the $t_i$ (the coefficient of $D$). Take the points $(0,1)$, $(1,3)$, $(2,4)$, $(3,8)$:
$$A=\begin{pmatrix}1&0\\1&1\\1&2\\1&3\end{pmatrix},\qquad b=\begin{pmatrix}1\\3\\4\\8\end{pmatrix}.$$
No line passes through all four points: the slope from the first point to the second is $2$, from the second to the third it is $1$. So $b\notin C(A)$.

### 3. The normal equations

Replace the line of Day 1 by the subspace $C(A)$. Every point of $C(A)$ has the form $Ax$. Let $p=A\hat{x}$ be the point of $C(A)$ closest to $b$ and $e=b-p$ the error. The picture of Day 1 carries over: the error stands at a right angle to the subspace. Figure 3.2 shows the same fit in the $(t,y)$ plane, where the errors are the vertical segments.

![Four data points, the least-squares line with its vertical errors, and a competing line that has a larger sum of squared errors](../../assets/figures/w03/d2-least-squares.svg)

*Figure 3.2. The least-squares line for the data of Section 2. The vertical segments are the entries of $e$. The dashed competitor $y=1+2t$ has a larger sum of squares.*

"At a right angle to the subspace" needs a name.

> **Definition 3.7 (Orthogonal complement).** Let $W$ be a subspace of $\mathbb{R}^m$. Its orthogonal complement is $W^\perp=\{y\in\mathbb{R}^m:y\cdot w=0\text{ for all }w\in W\}$. It is again a subspace of $\mathbb{R}^m$.

> **Lemma 3.8 (The complement of the column space).** For every $A\in\mathbb{R}^{m\times n}$, $C(A)^\perp=N(A^\top)$: a vector $y\in\mathbb{R}^m$ is perpendicular to every vector of $C(A)$ if and only if $A^\top y=0$.

*Proof.* The vectors of $C(A)$ are the combinations $x_1a_1+\dots+x_na_n$ of the columns. If $y$ is perpendicular to each column, then $y\cdot(x_1a_1+\dots+x_na_n)=x_1\,y\cdot a_1+\dots+x_n\,y\cdot a_n=0$, so $y$ is perpendicular to every combination; conversely each column is itself in $C(A)$. The $i$th entry of $A^\top y$ is $a_i\cdot y$, so "perpendicular to every column" is $A^\top y=0$. $\square$

So the left null space of Week 2, Day 5 is exactly the set of directions perpendicular to the column space.

> **Theorem 3.9 (Normal equations).** Let $A\in\mathbb{R}^{m\times n}$ and $b\in\mathbb{R}^m$. Suppose $\hat{x}$ satisfies the normal equations
>
> $$A^\top A\,\hat{x}=A^\top b,$$
>
> or equivalently $e=b-A\hat{x}\in C(A)^\perp$. Then $\lVert b-Ax\rVert^2=\lVert e\rVert^2+\lVert A(\hat{x}-x)\rVert^2$ for every $x\in\mathbb{R}^n$. Hence $\hat{x}$ is a least-squares solution, a vector $x$ is another least-squares solution if and only if $Ax=A\hat{x}$, and every least-squares solution satisfies the normal equations.

*Proof.* The normal equations say $A^\top(b-A\hat{x})=0$, which by Lemma 3.8 is $e\in C(A)^\perp$. For any $x$, write $b-Ax=e+A(\hat{x}-x)$. The second piece lies in $C(A)$, so it is perpendicular to $e$, and Pythagoras gives
$$\lVert b-Ax\rVert^2=\lVert e\rVert^2+\lVert A(\hat{x}-x)\rVert^2\;\ge\;\lVert e\rVert^2.$$
Equality holds exactly when $A(\hat{x}-x)=0$, that is, $Ax=A\hat{x}$; and then $A^\top Ax=A^\top A\hat{x}=A^\top b$. $\square$

This is Day 1 with a subspace in place of a line. In a box:
$$\boxed{\,A^\top A\,\hat{x}=A^\top b\,}$$
These are the **normal equations**; "normal" means perpendicular. The entry $(i,j)$ of $A^\top A$ is $a_i\cdot a_j$ and the $i$th entry of $A^\top b$ is $a_i\cdot b$, so row $i$ says $a_i\cdot(b-A\hat{x})=0$. (Calculus gives the same equations: expand $\lVert b-Ax\rVert^2=b^\top b-2x^\top A^\top b+x^\top A^\top Ax$ and set its gradient to zero. Week 5 proves the gradient formula; the Pythagoras argument above already proves everything we need.)

### 4. When can you solve them?

Theorem 3.9 says what a solution of the normal equations does; it remains to see that one exists, and when it is unique.

> **Lemma 3.10 (Same null space).** For every $A\in\mathbb{R}^{m\times n}$, $N(A^\top A)=N(A)$.

*Proof.* If $Ax=0$ then $A^\top Ax=0$. Conversely, if $A^\top Ax=0$, multiply by $x^\top$: $0=x^\top A^\top Ax=(Ax)^\top(Ax)=\lVert Ax\rVert^2$, so $Ax=0$. $\square$

> **Theorem 3.11 (Existence and uniqueness of least-squares solutions).** Let $A\in\mathbb{R}^{m\times n}$ and $b\in\mathbb{R}^m$.
>
> (i) The normal equations have at least one solution. So a least-squares solution exists, and the fitted vector $p=A\hat{x}$ is the same for all of them.
>
> (ii) If the columns of $A$ are linearly independent, the symmetric $n\times n$ matrix $A^\top A$ is invertible and the least-squares solution is unique: $\hat{x}=(A^\top A)^{-1}A^\top b$.

*Proof.* (ii) Independent columns mean $N(A)=\{0\}$, so $N(A^\top A)=\{0\}$ by Lemma 3.10. A square matrix with trivial null space is invertible (Week 2, Day 5). (i) By Lemma 3.10 and the dimension count of Week 2, Day 5, $\operatorname{rank}(A^\top A)=n-\dim N(A^\top A)=n-\dim N(A)=\operatorname{rank}A$, and $\operatorname{rank}A=\operatorname{rank}A^\top$ (row rank equals column rank). Each column of $A^\top A$ is $A^\top$ times a column of $A$, so $C(A^\top A)\subseteq C(A^\top)$. A subspace contained in another of the same dimension equals it, so $C(A^\top A)=C(A^\top)$. Since $A^\top b\in C(A^\top)$, the normal equations are solvable. The statement about $p$ is Theorem 3.9. $\square$

With independent columns,
$$\hat{x}=(A^\top A)^{-1}A^\top b,\qquad p=A(A^\top A)^{-1}A^\top b=Pb,\qquad P=A(A^\top A)^{-1}A^\top.$$
If the columns are dependent, $A^\top A$ is singular and there are infinitely many $\hat{x}$, all giving the same $p$ (Practice C1).

### 5. Worked example 1: the four points

Using the dot products of the columns: $a_1\cdot a_1=4$, $a_1\cdot a_2=0+1+2+3=6$, $a_2\cdot a_2=0+1+4+9=14$, $a_1\cdot b=1+3+4+8=16$, $a_2\cdot b=0+3+8+24=35$. So
$$A^\top A=\begin{pmatrix}4&6\\6&14\end{pmatrix},\qquad A^\top b=\begin{pmatrix}16\\35\end{pmatrix}.$$
Solve $4C+6D=16$, $6C+14D=35$ by elimination: subtract $\tfrac32$ times the first from the second to get $5D=11$, so $D=\tfrac{11}{5}$, and then $C=\tfrac{16-6\cdot 11/5}{4}=\tfrac{7}{10}$. The line is $y=0.7+2.2\,t$.

Then $p=A\hat{x}=(0.7,\,2.9,\,5.1,\,7.3)^\top$ and $e=b-p=(0.3,\,0.1,\,-1.1,\,0.7)^\top$.

**Checks.** $A^\top e$ has two entries. The first is the sum of the entries of $e$: $0.3+0.1-1.1+0.7=0$. The second is $t\cdot e=0+0.1-2.2+2.1=0$. Pythagoras: $\lVert b\rVert^2=90$ and $\lVert p\rVert^2+\lVert e\rVert^2=88.2+1.8=90$. The competing line $y=1+2t$ has errors $(0,0,-1,1)$ and sum of squares $2>1.8$, as Figure 3.2 shows.

### 6. Two consequences worth knowing

> **Corollary 3.12 (Fits with a constant term).** Let $A\in\mathbb{R}^{m\times n}$ have a column of ones, and let $e$ be the residual of a least-squares solution. Then the entries of $e$ sum to zero. For the line fit $y=C+Dt$ to points $(t_i,y_i)$, $i=1,\dots,m$, the fitted line passes through the point of means: $\hat{C}+\hat{D}\,\bar{t}=\bar{y}$, where $\bar{t}=\frac1m\sum t_i$ and $\bar{y}=\frac1m\sum y_i$.

*Proof.* By Theorem 3.9, $A^\top e=0$. The entry of $A^\top e$ that belongs to the column of ones is $\mathbf{1}\cdot e=\sum_i e_i$, so it is zero. For the line fit, that entry of the normal equations reads $m\hat{C}+(\sum t_i)\hat{D}=\sum y_i$; divide by $m$. $\square$

In Example 1, $\bar{t}=\tfrac32$, $\bar{y}=4$, and $0.7+2.2\cdot1.5=4$.

### 7. Worked example 2: not a line

Let $A=\begin{pmatrix}1&0\\0&1\\1&1\end{pmatrix}$ and $b=(1,2,0)^\top$. The first two rows force $x_1=1$, $x_2=2$, and then the third row reads $3=0$, so there is no exact solution. Here $A^\top A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$ and $A^\top b=(1,2)^\top$. The equations $2x_1+x_2=1$, $x_1+2x_2=2$ give $x_2=1-2x_1$, then $x_1+2-4x_1=2$, so $\hat{x}=(0,1)^\top$. Then $p=A\hat{x}=(0,1,1)^\top$ and $e=(1,1,-1)^\top$, and $A^\top e=(1+0-1,\;0+1-1)^\top=(0,0)^\top$. The point $p$ is the point of the plane spanned by the two columns that lies nearest to $b$.

### 8. The projection matrix

Since $p=Pb$ with $P=A(A^\top A)^{-1}A^\top$, projection onto a column space is again a matrix, and it has the properties of Proposition 3.4.

> **Proposition 3.13 (Projection matrix onto a column space).** Let $A\in\mathbb{R}^{m\times n}$ have independent columns and $P=A(A^\top A)^{-1}A^\top$. Then $Pb$ is the fitted vector $p$ for every $b\in\mathbb{R}^m$, $P^\top=P$ and $P^2=P$; moreover $Pb=b$ for $b\in C(A)$, $Pb=0$ for $b\in C(A)^\perp$, and $\operatorname{rank}P=\operatorname{tr}P=n$.

*Proof.* $Pb=A\hat{x}$ by Theorem 3.11. The inverse of a symmetric matrix is symmetric, since $\big((A^\top A)^{-1}\big)^\top=\big((A^\top A)^\top\big)^{-1}=(A^\top A)^{-1}$; so $P^\top=P$. Next
$$P^2=A(A^\top A)^{-1}(A^\top A)(A^\top A)^{-1}A^\top=P.$$
For $b=Ax$, $Pb=A(A^\top A)^{-1}(A^\top A)x=Ax=b$; for $b\in C(A)^\perp$, $A^\top b=0$ by Lemma 3.8, so $Pb=0$. Every column of $P$ lies in $C(A)$ and $PA=A$, so $C(P)=C(A)$ and $\operatorname{rank}P=n$. For the trace use $\operatorname{tr}(XY)=\operatorname{tr}(YX)$ for $X$ of size $m\times n$ and $Y$ of size $n\times m$ (both equal $\sum_{i,j}x_{ij}y_{ji}$): $\operatorname{tr}P=\operatorname{tr}\big((A^\top A)^{-1}A^\top A\big)=\operatorname{tr}I_n=n$. $\square$

So projecting twice is projecting once. For Example 2, $(A^\top A)^{-1}=\tfrac13\begin{pmatrix}2&-1\\-1&2\end{pmatrix}$ and
$$P=\frac13\begin{pmatrix}2&-1&1\\-1&2&1\\1&1&2\end{pmatrix},\qquad Pb=(0,1,1)^\top=p,\qquad \operatorname{tr}P=2.$$
The matrix $I-P$ gives the error: $(I-P)b=(1,1,-1)^\top=e$. With one column, $A=a$, everything reduces to Day 1. You rarely form $(A^\top A)^{-1}$ on a computer; Day 3 gives a better route.

### 9. Check it by computer

```python
import numpy as np

t = np.array([0.0, 1.0, 2.0, 3.0])
y = np.array([1.0, 3.0, 4.0, 8.0])
A = np.column_stack([np.ones_like(t), t])      # columns: ones and t

x = np.linalg.solve(A.T @ A, A.T @ y)          # the normal equations
e = y - A @ x
print(x, e)
print(A.T @ e)                                 # zero up to rounding
print(np.linalg.lstsq(A, y, rcond=None)[0])    # library routine, same x
```

### 10. Two cautions

"Linear" in "linear least squares" refers to the unknowns, not to the curve: $y=C+Dt^2$ is a curve, but it is linear in $C$ and $D$, so it is still an $Ax=b$ problem (Practice A2). And forming $A^\top A$ makes the problem more sensitive to rounding; Day 5 measures by how much, and Day 3 shows how to avoid it.

## Today's work

<!-- plan:start -->
**Watch:** W03V3 and W03V4. **Read:** W03R2. Practice: 18.06SC session 2.3 problems and solutions.

**Task.** Fit a line $y=C+Dt$ to the points $(0,6)$, $(1,0)$, $(2,0)$. (a) Write $A$ and $b$. (b) Form $A^\top A$ and $A^\top b$ and solve the normal equations. (c) Find the projection $p=A\hat x$ and the error $e=b-p$, and check $A^\top e=0$.

**Check.** (a) $A=\begin{pmatrix}1&0\\1&1\\1&2\end{pmatrix}$, $b=(6,0,0)^\top$. (b) $A^\top A=\begin{pmatrix}3&3\\3&5\end{pmatrix}$, $A^\top b=(6,0)^\top$, so $\hat x=(5,-3)^\top$ and the line is $y=5-3t$. (c) $p=(5,2,-1)^\top$, $e=(1,-2,1)^\top$, and $A^\top e=(1-2+1,\;-2+2)^\top=(0,0)^\top$.

**Keep:** The normal equations $A^\top A\hat x=A^\top b$ and the check $A^\top e=0$.
<!-- plan:end -->


## Practice with solutions

Work each problem on paper before opening the solution.

**A1 (routine).** Fit $y=C+Dt$ to the points $(1,2)$, $(2,3)$, $(3,7)$. Give $\hat{x}$, $p$ and $e$, and check $A^\top e=0$.

<details markdown="1">
<summary>Solution</summary>

$A=\begin{pmatrix}1&1\\1&2\\1&3\end{pmatrix}$, $b=(2,3,7)^\top$. Then $A^\top A=\begin{pmatrix}3&6\\6&14\end{pmatrix}$ and $A^\top b=(12,29)^\top$. Eliminating: $3C+6D=12$ and $6C+14D=29$; subtract twice the first from the second to get $2D=5$, so $D=\tfrac52$ and $C=\tfrac{12-15}{3}=-1$. So $\hat{x}=(-1,\tfrac52)^\top$, $p=(\tfrac32,4,\tfrac{13}{2})^\top$ and $e=(\tfrac12,-1,\tfrac12)^\top$. Check: the entries of $e$ sum to $0$, and $t\cdot e=\tfrac12-2+\tfrac32=0$.

</details>

**A2 (routine: a curve that is linear in its unknowns).** Fit $y=C+Dt^2$ to $(-1,4)$, $(0,1)$, $(1,2)$. Give $\hat{x}$ and $e$. Why is the fitted value at $t=-1$ equal to the one at $t=1$, and what is it?

<details markdown="1">
<summary>Solution</summary>

The columns are $(1,1,1)^\top$ and $(t^2)=(1,0,1)^\top$, so $A=\begin{pmatrix}1&1\\1&0\\1&1\end{pmatrix}$ and $b=(4,1,2)^\top$. Then $A^\top A=\begin{pmatrix}3&2\\2&2\end{pmatrix}$, $A^\top b=(7,6)^\top$, and the equations $3C+2D=7$, $2C+2D=6$ give $C=1$, $D=2$. The fit is $y=1+2t^2$, $p=(3,1,3)^\top$, $e=(1,0,-1)^\top$. Check: $A^\top e=(1+0-1,\;1+0-1)^\top=(0,0)^\top$. The model depends on $t$ only through $t^2$, and $t=\pm1$ give the same $t^2$, so it cannot tell the two points apart; the best it can do is their average, $\tfrac{4+2}{2}=3$.

</details>

**B1 (standard: orthogonal columns).** Let $A=\begin{pmatrix}1&1\\1&-1\\1&0\end{pmatrix}$ and $b=(3,1,5)^\top$. Show that the columns are perpendicular, solve the normal equations, and compare each coordinate of $\hat{x}$ with the Day 1 formula applied to one column at a time.

<details markdown="1">
<summary>Solution</summary>

$a_1\cdot a_2=1-1+0=0$, so $A^\top A=\operatorname{diag}(3,2)$. With $A^\top b=(9,2)^\top$ the equations decouple: $\hat{x}=(3,1)^\top$. Day 1 gives $\tfrac{a_1\cdot b}{a_1\cdot a_1}=\tfrac93=3$ and $\tfrac{a_2\cdot b}{a_2\cdot a_2}=\tfrac22=1$, the same. Then $p=(4,2,3)^\top$, $e=(-1,-1,2)^\top$ and $A^\top e=(0,0)^\top$. When the columns are perpendicular, least squares is a sum of separate line projections. Day 3 manufactures such columns on purpose.

</details>

**C1 (stretch: dependent columns).** Let $A=\begin{pmatrix}1&2\\2&4\\3&6\end{pmatrix}$ and $b=(1,0,2)^\top$. Show that $A^\top A$ is singular, describe all solutions of the normal equations, and find $p$.

<details markdown="1">
<summary>Solution</summary>

The second column is twice the first. $A^\top A=\begin{pmatrix}14&28\\28&56\end{pmatrix}$ has determinant $14\cdot56-28^2=0$. With $A^\top b=(7,14)^\top$ both equations say $x_1+2x_2=\tfrac12$, so every point of that line, for example $(\tfrac12,0)^\top$ or $(0,\tfrac14)^\top$, solves them. Every such $\hat{x}$ gives $A\hat{x}=\tfrac12(1,2,3)^\top=p$, which is the Day 1 projection of $b$ onto the single line through $(1,2,3)^\top$ ($a\cdot b=7$, $a\cdot a=14$). The error is $e=(\tfrac12,-1,\tfrac12)^\top$. The projection is unique; the coefficients are not, because the columns do not determine them separately.

</details>

**D1 (find the error).** A student writes: "$A^\top A\hat{x}=A^\top b$. Cancel $A^\top$ from both sides, so $A\hat{x}=b$ and $\hat{x}=A^{-1}b$." Explain what is wrong, using Worked example 2.

<details markdown="1">
<summary>Solution</summary>

$A^\top$ cannot be cancelled: it is a $2\times3$ matrix, not an invertible one, and many vectors are sent to the same $A^\top v$. Also $A$ is $3\times2$, so $A^{-1}$ does not exist. In Example 2, $\hat{x}=(0,1)^\top$ satisfies the normal equations, but $A\hat{x}=(0,1,1)^\top\neq b=(1,2,0)^\top$. The normal equations hold because $A^\top(b-A\hat{x})=0$, not because $b-A\hat{x}=0$.

</details>

**E1 (transfer: the point of means).** For the data of A1, find $\bar{t}$ and $\bar{y}$ and check that the fitted line passes through $(\bar{t},\bar{y})$. Then say which normal equation this comes from.

<details markdown="1">
<summary>Solution</summary>

$\bar{t}=2$ and $\bar{y}=\tfrac{2+3+7}{3}=4$. The line $y=-1+\tfrac52t$ gives $-1+5=4$ at $t=2$. It comes from the first normal equation, $3C+6D=12$, which is $C+2D=4$ after dividing by $3$: it is the statement that the residuals sum to zero.

</details>

## Common mistakes

- **Writing $A$ with the wrong columns.** For $y=C+Dt$ the first column is all ones and the second holds the $t$ values. Notice it when $A^\top A$ does not have the number of points in its top-left corner.
- **Skipping $A^\top e=0$.** The check takes a minute and catches almost every arithmetic slip. If the residuals do not sum to zero for a line fit, something above is wrong.
- **Cancelling $A^\top$ or inverting a non-square $A$.** $A^{-1}$ exists only for square invertible matrices. Notice it when a "solution" satisfies $A\hat{x}=b$ although the system was said to have none.
- **Confusing $p$ and $\hat{x}$.** $\hat{x}$ holds the coefficients ($C$ and $D$); $p=A\hat{x}$ holds the fitted values, one per data point. They have different lengths.
- **Measuring perpendicular distance.** Least squares in this lesson minimises vertical errors, the entries of $e$.

## Why it matters

Fitting a line or a calibration curve to noisy sensor readings is a least-squares problem (Rob), and linear regression is the same computation with more columns (Train). The error being perpendicular to the columns is the fact that Week 5 rediscovers as a gradient equal to zero, and the recursive version of the same fit, updated one measurement at a time, becomes the Kalman filter in Week 12 (Rob).

## Self-test

1. If $A$ is $10\times3$ with independent columns, what are the shapes of $A^\top A$, $A^\top b$ and $P$?
2. Say in words what $A^\top e=0$ means.
3. If $b$ already lies in $C(A)$, what are $p$ and $e$?
4. Why is $A^\top A$ invertible when the columns of $A$ are independent?
5. For a line fit with a column of ones, what do the residuals sum to, and why?
6. What are the rank and trace of $P$ when $A$ has $4$ independent columns in $\mathbb{R}^9$?

<details markdown="1">
<summary>Answers</summary>

1. $A^\top A$ is $3\times3$, $A^\top b$ is $3\times1$, $P$ is $10\times10$.
2. The error is perpendicular to every column of $A$, hence to the whole column space.
3. $p=b$ and $e=0$; $\hat{x}$ is an exact solution.
4. If $A^\top Ax=0$ then $\lVert Ax\rVert^2=x^\top A^\top Ax=0$, so $Ax=0$, so $x=0$ by independence. A square matrix with trivial null space is invertible.
5. Zero. The first entry of $A^\top e=0$ is the sum of the entries of $e$, because the first column is all ones.
6. Rank $4$ and trace $4$.

</details>

## Teacher's notes

<details markdown="1">
<summary>Teacher's notes</summary>

**Emphasise.** The whole day is Day 1 with the word "line" replaced by "column space". Students who keep that sentence in mind do not need to memorise the normal equations: they derive them from "the error is perpendicular to every column". Say aloud that $A^\top e=0$ is $n$ dot-product conditions, one per column.

**Board plan (about 25 minutes around the Read block).** Draw Figure 3.2 by hand with four points and vertical segments. Then draw the plane picture (a tilted plane through the origin, $b$ above it, $p$ below, $e$ vertical) and write "$e\perp$ plane" under it. Derive the normal equations from that picture, not from calculus. Finish with the two-line proof that $A^\top A$ is invertible.

**Ask.** Before computing, ask for the sign of the residuals of a line fit to three points that lie nearly on a line but with a bump in the middle. Ask what $A^\top A$ looks like when the columns are perpendicular. Ask why the residuals must sum to zero.

**Spot the misconception.** Students who write a $2\times2$ matrix for the line fit with the wrong top-left entry have not understood that the first column is ones. Students who report $\hat{x}$ as "the fitted line values" confuse $\hat{x}$ with $p$. Ask them to state the length of each vector.

**If time is short.** Do A1, B1 and D1 in class. Leave A2, C1 and E1 for Day 7. Do not skip the check $A^\top e=0$; it is the Keep item.

</details>

## Go further

- Show that for a line fit the slope is $\hat{D}=\dfrac{\sum(t_i-\bar{t})(y_i-\bar{y})}{\sum(t_i-\bar{t})^2}$. Test it on the data of Section 2, where it should give $\tfrac{11}{5}$.
- Fit $y=C+Dt+Et^2$ through four points and check that $A^\top A$ is $3\times3$. How many points make an exact fit possible for sure?
- Resource W03V4 is a short recitation on the same idea; use it to compare your derivation with Strang's.
