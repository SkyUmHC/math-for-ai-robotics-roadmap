# Day 1: Vector Derivatives and the Jacobian

**Today's question.** When a function of a vector changes by a small step, what is the shape of its derivative, and how do you compute it for the functions that appear in machine learning?

**By the end of today you can:**

- write the derivative of a map $f:\mathbb{R}^n\to\mathbb{R}^m$ as the $m\times n$ Jacobian $J$ with $f(x+h)\approx f(x)+Jh$, and the gradient of a scalar function as a column;
- derive $\nabla(a^\top x)=a$, $J(Ax)=A$ and $\nabla(x^\top Ax)=(A+A^\top)x$, and explain why the last one equals $2Ax$ for every $x$ only when $A$ is symmetric;
- compute the Jacobian of a small vector function entry by entry and use it to predict a change in the output;
- check any derivative with central differences and read the result;
- use shapes to catch a derivative that has been transposed.

**You need.** Derivative as a linear approximation (Week 4, Day 1: Derivative as Linear and Quadratic Approximation) and Taylor's theorem with the Lagrange remainder (Week 4, Day 3: Taylor Remainder and Error Bounds). Partial derivatives, the gradient, the Jacobian and the chain rule (Week 5, Day 1: Partial Derivatives and the Tangent-Plane Approximation, and Day 2: The Chain Rule, the Gradient, and the Jacobian). Matrix-vector products by rows and by columns (Week 2, Day 2: Matrices as Maps and the Row and Column Pictures).

## Study notes

### 1. A derivative is a linear map

For a function of one variable, $f(x+h)\approx f(x)+f'(x)\,h$: near $x$ the function behaves like a straight line, and $f'(x)$ is the slope. For a function of several variables the same idea holds with one change. The slope becomes a *linear map* that takes the step $h$ (a vector) to the change in the output.

> **Definition 6.1 (Derivative of a vector function; Jacobian).** Let $U\subseteq\mathbb{R}^n$ be open, $f:U\to\mathbb{R}^m$ and $a\in U$, and suppose that every partial derivative $\partial f_i/\partial x_j$ exists at $a$. The Jacobian of $f$ at $a$ is the $m\times n$ matrix $J_f(a)$ with entries
>
> $$\bigl(J_f(a)\bigr)_{ij}=\frac{\partial f_i}{\partial x_j}(a).$$
>
> The function $f$ is differentiable at $a$ if the error $E(h)=f(a+h)-f(a)-J_f(a)\,h$ satisfies $\lVert E(h)\rVert/\lVert h\rVert\to0$ as $h\to0$. The derivative of $f$ at $a$ is then the linear map $h\mapsto J_f(a)\,h$.

This is the Jacobian of Week 5, Day 2, in the letters used this week. For $J_f(a)\,h$ to be an $m$-vector when $h$ is an $n$-vector, $J_f$ must be $m\times n$. That is the whole argument for the shape: **the Jacobian is $m\times n$, outputs down the rows, inputs across the columns.** Row $i$ is the gradient of output $f_i$, written as a row. Column $j$ says how every output responds when only $x_j$ moves, because $J e_j$ is column $j$.

In practice you often do not start from the partial derivatives. You expand $f(a+h)$, keep the part that is linear in $h$, and read the matrix off. The next result says that this is allowed.

> **Proposition 6.2 (The linear part is the derivative).** Let $U\subseteq\mathbb{R}^n$ be open, $f:U\to\mathbb{R}^m$ and $a\in U$. Suppose that $M$ is an $m\times n$ matrix and that $f(a+h)=f(a)+Mh+E(h)$ with $\lVert E(h)\rVert/\lVert h\rVert\to0$ as $h\to0$. Then $f$ is differentiable at $a$ and $J_f(a)=M$.

*Proof.* Take $h=te_j$ with $t\neq0$ small, where $e_j$ is the $j$-th standard basis vector. Then
$$\frac{f(a+te_j)-f(a)}{t}=Me_j+\frac{E(te_j)}{t}.$$
The last term has length $\lVert E(te_j)\rVert/\lVert te_j\rVert$, which tends to $0$ as $t\to0$. So every partial derivative with respect to $x_j$ exists, and together they form $Me_j$, column $j$ of $M$. Hence $M=J_f(a)$, and the error of Definition 6.1 is the given $E$. $\square$

### 2. Gradients are columns

When $m=1$ the function is scalar-valued, and its Jacobian is a single row.

> **Definition 6.3 (Gradient as a column).** Let $U\subseteq\mathbb{R}^n$ be open and let $f:U\to\mathbb{R}$ have all partial derivatives at $a\in U$. The gradient of $f$ at $a$ is the $1\times n$ Jacobian written as a column,
>
> $$\nabla f(a)=J_f(a)^\top\in\mathbb{R}^n,\qquad\text{so that}\qquad f(a+h)=f(a)+\nabla f(a)^\top h+E(h).$$

This course always writes the gradient as a column, so that a gradient step $x\leftarrow x-\eta\nabla f(x)$ adds vectors of the same shape. Some sources (including some of the notes for this week) write the derivative of a scalar as a row. When you switch source, transpose until it matches this convention. By Proposition 6.2, if you can write $f(a+h)=f(a)+g^\top h+E(h)$ with a small error $E$, then $\nabla f(a)=g$.

### 3. Linear functions

> **Proposition 6.4 (Derivatives of affine functions).** Let $a\in\mathbb{R}^n$, $c\in\mathbb{R}$, $A\in\mathbb{R}^{m\times n}$ and $b\in\mathbb{R}^m$. At every $x\in\mathbb{R}^n$, the gradient of $a^\top x+c$ is $a$, and the Jacobian of $Ax+b$ is $A$.

*Proof.* $A(x+h)+b=(Ax+b)+Ah$ exactly, so Proposition 6.2 applies with $M=A$ and $E=0$. The first statement is the case $m=1$, $A=a^\top$, followed by the transpose of Definition 6.3. $\square$

In components the same facts read as follows. In $a^\top x=\sum_i a_ix_i$, differentiating with respect to $x_k$ kills every term except $a_kx_k$. Component $i$ of $Ax$ is $\sum_j A_{ij}x_j$, so its derivative with respect to $x_j$ is $A_{ij}$. These are the vector versions of $(ax)'=a$. The other rules of matrix calculus are built from them and the chain rule.

### 4. The quadratic form $x^\top Ax$

> **Theorem 6.5 (Gradient of a quadratic form).** Let $A$ be any real $n\times n$ matrix and $f(x)=x^\top Ax$. Then $f$ is differentiable at every $x\in\mathbb{R}^n$ and
>
> $$\nabla f(x)=(A+A^\top)\,x.$$

*Proof.* Expand $f(x+h)=x^\top Ax+h^\top Ax+x^\top Ah+h^\top Ah$. The term $x^\top Ah$ is a number, so it equals its transpose $h^\top A^\top x$. Therefore
$$f(x+h)=f(x)+\bigl[(A+A^\top)x\bigr]^\top h+h^\top Ah.$$
By the Cauchy-Schwarz inequality and $\lVert Ah\rVert\le\lVert A\rVert_2\lVert h\rVert$ (the spectral norm of Week 3, Day 5), $\lvert h^\top Ah\rvert\le\lVert A\rVert_2\lVert h\rVert^2$, which is small compared with $\lVert h\rVert$. Now apply Proposition 6.2 in the form of Definition 6.3. $\square$

That is the perturbation method that Day 2 relies on: expand, keep the linear part, read it off. You can also see the formula in components. In $f=\sum_i\sum_j A_{ij}x_ix_j$ the index $k$ can be the first index ($i=k$) or the second ($j=k$), so
$$\frac{\partial f}{\partial x_k}=\sum_j A_{kj}x_j+\sum_i A_{ik}x_i=(Ax)_k+(A^\top x)_k.$$
(The single term $A_{kk}x_k^2$ is counted once in each sum, which gives the $2A_{kk}x_k$ that $x_k^2$ should produce.)

> **Corollary 6.6 (When $2Ax$ is right).** The identity $\nabla(x^\top Ax)=2Ax$ holds for every $x\in\mathbb{R}^n$ exactly when $A$ is symmetric, $A=A^\top$.

*Proof.* By Theorem 6.5 the identity says $(A+A^\top)x=2Ax$, that is $(A^\top-A)x=0$, for every $x$. Taking $x=e_j$ shows that every column of $A^\top-A$ is zero. Conversely, if $A=A^\top$ then $A^\top-A=0$. $\square$

For symmetric $A$, $2Ax$ is the vector version of $(ax^2)'=2ax$. For a matrix that is not symmetric it is **wrong** in general: only the symmetric part $\tfrac12(A+A^\top)$ of $A$ matters to the quadratic form.

**Example 1.** Let $A=\begin{pmatrix}3&-1\\4&2\end{pmatrix}$ and $x=(2,-1)^\top$. Expanding, $f=3x_1^2+3x_1x_2+2x_2^2$ (the cross terms $-x_1x_2$ and $4x_2x_1$ combine), so $\nabla f=(6x_1+3x_2,\;3x_1+4x_2)^\top=(9,2)^\top$. The formula gives $A+A^\top=\begin{pmatrix}6&3\\3&4\end{pmatrix}$ and $(A+A^\top)x=(12-3,\;6-4)^\top=(9,2)^\top$, the same. The tempting wrong answer $2Ax=(14,12)^\top$ disagrees.

### 5. A Jacobian entry by entry

Take $f:\mathbb{R}^2\to\mathbb{R}^3$ with $f(x)=(x_1^2,\;x_1x_2^2,\;x_2^3-x_1)^\top$. Three outputs and two inputs, so $J$ is $3\times2$:
$$J(x)=\begin{pmatrix}2x_1&0\\x_2^2&2x_1x_2\\-1&3x_2^2\end{pmatrix}.$$
At $x_0=(2,1)^\top$ this is $J=\begin{pmatrix}4&0\\1&4\\-1&3\end{pmatrix}$ and $f(x_0)=(4,2,-1)^\top$.

Use it to predict $f(2.1,\,0.9)$, a step $h=(0.1,-0.1)^\top$ away. Then $Jh=(0.4,\;0.1-0.4,\;-0.1-0.3)^\top=(0.4,-0.3,-0.4)^\top$, so $f(x_0+h)\approx(4.4,\;1.7,\;-1.4)^\top$. The exact value is $(4.41,\;1.701,\;-1.371)^\top$. The errors are between $0.001$ and $0.03$, the size of $\lVert h\rVert^2=0.02$, as they should be. Column 1 of $J$ is the response to moving $x_1$ alone, and column 2 the response to moving $x_2$ alone.

Figure 6.1 shows the same idea for a map $g$ from the plane to the plane. A small square with a corner at $x_0$ is carried to a slightly curved patch. The approximation $g(x_0)+Jh$ turns the square into a parallelogram (here again a square, turned and stretched) that follows the patch closely near that corner. Here $J=\begin{pmatrix}1&1\\-1&1\end{pmatrix}$ and $\lvert\det J\rvert=2$ is the factor by which small areas near $x_0$ grow (Week 5, Day 2 reads $\det J$ in this way).

![A square grid with one corner at a marked point on the left, and on the right the curved image of that grid in teal with the straight grid given by the Jacobian in dashed orange, which agrees with the image near the common corner](../../assets/figures/w06/d1-jacobian.svg)

*Figure 6.1. A map $g(x)=(x_1+\tfrac12x_2^2,\;x_2-\tfrac12x_1^2)$ near $x_0=(1,1)^\top$. Teal: the image of a square grid of side $0.6$. Orange dashed: the same grid under the approximation $g(x_0)+Jh$ with $J=\begin{pmatrix}1&1\\-1&1\end{pmatrix}$. The two agree to first order and drift apart as the step grows.*

### 6. Checking a derivative by finite differences

Every formula in this week should be tested numerically before you trust it. The standard test is the central difference along one coordinate.

> **Proposition 6.7 (Error of the central difference).** Let $\varphi(t)=f(x+te_k)$ be three times continuously differentiable on an open interval containing $[-\delta,\delta]$, with $\delta>0$ and $\lvert\varphi'''\rvert\le M$ on $[-\delta,\delta]$. Then
>
> $$\Bigl\lvert\frac{\varphi(\delta)-\varphi(-\delta)}{2\delta}-\varphi'(0)\Bigr\rvert\le\frac{M\delta^2}{6},\qquad\varphi'(0)=\frac{\partial f}{\partial x_k}(x).$$
>
> In particular the central difference is exact when $\varphi$ is a polynomial of degree at most two.

*Proof.* Taylor's theorem with the Lagrange remainder (Week 4, Day 3) gives a number $s_1$ in $(0,\delta)$ and a number $s_2$ in $(-\delta,0)$ with
$$\varphi(\delta)=\varphi(0)+\varphi'(0)\,\delta+\tfrac12\varphi''(0)\,\delta^2+\tfrac16\varphi'''(s_1)\,\delta^3,$$
$$\varphi(-\delta)=\varphi(0)-\varphi'(0)\,\delta+\tfrac12\varphi''(0)\,\delta^2-\tfrac16\varphi'''(s_2)\,\delta^3.$$
Subtract: the even terms cancel. Dividing by $2\delta$ leaves $\varphi'(0)+\tfrac1{12}\bigl(\varphi'''(s_1)+\varphi'''(s_2)\bigr)\delta^2$, and the last term has absolute value at most $M\delta^2/6$. A polynomial of degree at most two has $\varphi'''=0$. $\square$

In floating point the error does not keep shrinking as $\delta\to0$, because subtracting two nearly equal numbers loses digits (Week 4, Day 5). When the arguments and values are of size about $1$, steps near $10^{-6}$ are a good compromise in double precision. Loop over $k$ and you get the Jacobian column by column:

```python
import numpy as np

def f(x):                                   # R^2 -> R^3
    return np.array([x[0]**2, x[0]*x[1]**2, x[1]**3 - x[0]])

def jacobian_fd(f, x, d=1e-6):
    cols = []
    for k in range(len(x)):
        e = np.zeros(len(x)); e[k] = d
        cols.append((f(x + e) - f(x - e)) / (2*d))   # column k of J
    return np.column_stack(cols)

print(jacobian_fd(f, np.array([2.0, 1.0])))   # rows (4,0), (1,4), (-1,3)
```

For a quadratic function such as $x^\top Ax$ the central difference is exact for every $\delta$ apart from rounding, by Proposition 6.7. That makes quadratics a clean test bed.

### 7. The chain rule and shapes as a safety net

Shape errors are the commonest mistake in matrix calculus, and they are free to catch. $\nabla f$ for $x\in\mathbb{R}^n$ must have $n$ entries. $J$ for $f:\mathbb{R}^n\to\mathbb{R}^m$ must be $m\times n$. The chain rule of Week 5, Day 2, says that if $g:\mathbb{R}^n\to\mathbb{R}^p$ is differentiable at $x$ and $f:\mathbb{R}^p\to\mathbb{R}^m$ is differentiable at $g(x)$, then
$$J_{f\circ g}(x)=J_f\big(g(x)\big)\,J_g(x),\qquad(m\times p)(p\times n)=m\times n.$$
The shapes force the order of the factors. Day 3 turns this rule into an algorithm.

One kind of map appears so often that it has its own rule: apply a function of one variable to each entry of a vector.

> **Proposition 6.8 (Jacobian of an elementwise map).** Let $\phi$ be a function of one variable that is differentiable at each of the numbers $u_1,\dots,u_n$, and let $F(u)=\bigl(\phi(u_1),\dots,\phi(u_n)\bigr)^\top$. Then $F$ is differentiable at $u$ and $J_F(u)=\operatorname{diag}\bigl(\phi'(u_1),\dots,\phi'(u_n)\bigr)$.

*Proof.* Output $i$ is $\phi(u_i)$, which depends on $u_i$ only, so $\partial F_i/\partial u_j$ is $\phi'(u_i)$ when $j=i$ and $0$ otherwise. Component $i$ of the error is $\phi(u_i+h_i)-\phi(u_i)-\phi'(u_i)h_i$. It is $0$ when $h_i=0$, and divided by $\lvert h_i\rvert$ it tends to $0$ as $h_i\to0$. Since $\lvert h_i\rvert\le\lVert h\rVert$, divided by $\lVert h\rVert$ it also tends to $0$. $\square$

## Today's work

<!-- plan:start -->
**Watch:** W06V1 and W06V2. **Read:** W06R1 (sections 1.1-1.3). Practice: 18.S096 Problem Set 1, Problem 2.

**Task.** (a) State $\nabla(a^\top x)$ and the Jacobian of $x\mapsto Ax$. (b) For $A=\begin{pmatrix}1&2\\0&3\end{pmatrix}$ find $\nabla(x^\top Ax)$ at $x=(1,1)^\top$ and check it by finite differences. (c) For $g(x)=(x_1x_2,\;x_1+x_2^2)^\top$ find the Jacobian at $(1,2)^\top$. (d) State the shape of the Jacobian of a map from $\mathbb R^n$ to $\mathbb R^m$.

**Check.** (a) $a$ and $A$. (b) $(A+A^\top)x=\begin{pmatrix}2&2\\2&6\end{pmatrix}\begin{pmatrix}1\\1\end{pmatrix}=(4,8)^\top$; central differences with step $10^{-6}$ give the same values. (c) $J=\begin{pmatrix}x_2&x_1\\1&2x_2\end{pmatrix}=\begin{pmatrix}2&1\\1&4\end{pmatrix}$. (d) $m\times n$.

**Keep:** The rules in (a) and (b) and the convention "gradient is a column; Jacobian is $m\times n$".
<!-- plan:end -->

## Practice with solutions

Work each problem on paper before opening the solution.

**A1 (routine).** Find the Jacobian of $f(x)=(x_1x_2x_3,\;x_1^2+x_3)^\top$ at $x=(1,2,3)^\top$. What is its shape?

<details markdown="1">
<summary>Solution</summary>

Two outputs, three inputs, so $J$ is $2\times3$:
$$J=\begin{pmatrix}x_2x_3&x_1x_3&x_1x_2\\2x_1&0&1\end{pmatrix}=\begin{pmatrix}6&3&2\\2&0&1\end{pmatrix}\quad\text{at }(1,2,3)^\top.$$
Row 1 is the gradient of $x_1x_2x_3$ and row 2 the gradient of $x_1^2+x_3$.

</details>

**A2 (routine).** Use the quadratic-form rule with $A=I$ to find $\nabla\lVert x-c\rVert^2$, and evaluate it for $x=(3,1)^\top$ and $c=(1,-2)^\top$.

<details markdown="1">
<summary>Solution</summary>

Expand $\lVert x-c\rVert^2=x^\top x-2c^\top x+c^\top c$. The first term has gradient $(I+I^\top)x=2x$ (Theorem 6.5), the other two have gradient $-2c$ (Proposition 6.4). So $\nabla=2(x-c)$. At the given point, $2\big((3,1)-(1,-2)\big)=2(2,3)=(4,6)^\top$.

</details>

**B1 (standard).** Let $A=\begin{pmatrix}0&2\\-1&1\end{pmatrix}$ and $f(x)=x^\top Ax$. Find $\nabla f(1,3)$. Then write the two central differences with step $\delta=\tfrac12$ that check it, and say why such a large step is allowed.

<details markdown="1">
<summary>Solution</summary>

$A+A^\top=\begin{pmatrix}0&1\\1&2\end{pmatrix}$, so $\nabla f=(3,7)^\top$ at $(1,3)^\top$. Expanding, $f=2x_1x_2-x_2x_1+x_2^2=x_1x_2+x_2^2$. Central differences with $\delta=\tfrac12$: $\dfrac{f(1.5,3)-f(0.5,3)}{1}=\dfrac{13.5-10.5}{1}=3$ and $\dfrac{f(1,3.5)-f(1,2.5)}{1}=\dfrac{15.75-8.75}{1}=7$. They match. A large step is allowed because $f$ is quadratic along each coordinate line, so Proposition 6.7 applies with $M=0$: there is no truncation error.

</details>

**C1 (stretch: a layer with an activation).** Let $A=\begin{pmatrix}1&-1\\2&0\end{pmatrix}$ and $f(x)=\tanh(Ax)$, with $\tanh$ applied to each entry. Show that $J_f(x)=\operatorname{diag}\big(1-\tanh^2(Ax)\big)A$ and evaluate it at $x=(0.5,0.5)^\top$.

<details markdown="1">
<summary>Solution</summary>

Write $f=\sigma\circ g$ with $g(x)=Ax$, $J_g=A$ (Proposition 6.4), and $\sigma$ the entrywise $\tanh$. By Proposition 6.8, $J_\sigma=\operatorname{diag}(\tanh'(u_i))$ with $\tanh'=1-\tanh^2$. The chain rule (shapes $2\times2$ times $2\times2$) gives $J_f=J_\sigma(Ax)\,A$.

At $x=(0.5,0.5)^\top$: $Ax=(0,1)^\top$. Then $1-\tanh^2(0)=1$ and $1-\tanh^2(1)\approx0.41997$. Multiplying the diagonal matrix by $A$ scales row $i$ of $A$ by the $i$-th diagonal entry:
$$J_f\approx\begin{pmatrix}1&-1\\0.83995&0\end{pmatrix}.$$

</details>

**D1 (find the error).** A student writes: "for $A=\begin{pmatrix}0&2\\-1&1\end{pmatrix}$ the gradient of $x^\top Ax$ is $2Ax$, so at $(1,3)^\top$ it is $(12,4)^\top$." Find a quick test that exposes the error, and give the correct gradient.

<details markdown="1">
<summary>Solution</summary>

Since $x^\top Ax=x_1x_2+x_2^2$ for this $A$ (see B1), $\partial f/\partial x_1=x_2=3$, not $12$. A central difference in $x_1$ gives the same $3$. The student used $2Ax$, which by Corollary 6.6 needs a symmetric $A$. The correct gradient is $(A+A^\top)x=(3,7)^\top$.

</details>

**E1 (transfer: the gradient of a least-squares residual).** Let $A=\begin{pmatrix}2&0\\1&1\\0&3\end{pmatrix}$, $b=(1,2,3)^\top$, $r(x)=Ax-b$ and $f(x)=r^\top r$. Treat $f$ as the composition $x\mapsto r\mapsto r^\top r$. Find $\nabla f$ at $x=(1,2)^\top$ from the Jacobians of the two steps.

<details markdown="1">
<summary>Solution</summary>

The first step has Jacobian $A$ ($3\times2$). The second step $r\mapsto r^\top r$ has gradient $2r$ (Theorem 6.5 with $A=I$), so its Jacobian is the row $2r^\top$ ($1\times3$). The chain rule gives $J_f=2r^\top A$ ($1\times2$), and the gradient is its transpose, $\nabla f=2A^\top r$. At $x=(1,2)^\top$: $Ax=(2,3,6)^\top$, so $r=(1,1,3)^\top$ and $A^\top r=(2+1,\;0+1+9)^\top=(3,10)^\top$. Hence $\nabla f=(6,20)^\top$. This is the Week 5 formula $2A^\top(Ax-b)$, now seen as a product of two Jacobians.

</details>

## Common mistakes

- **Transposing the Jacobian.** Writing an $n\times m$ matrix for a map from $\mathbb{R}^n$ to $\mathbb{R}^m$. Check that $Jh$ is defined: the number of columns of $J$ must equal the number of inputs.
- **Using $2Ax$ for a non-symmetric $A$.** Test the formula on a $2\times2$ example with finite differences, or expand $x^\top Ax$ by hand. The correct gradient is $(A+A^\top)x$.
- **Mixing rows and columns for gradients.** A gradient here is a column. If a source gives a row, transpose it before using it in a gradient step.
- **Trusting a finite difference with a tiny step.** A step of $10^{-14}$ gives a worse answer than $10^{-6}$ because of cancellation. Use the difference as a check, not as a proof.
- **Differentiating in the wrong variable.** In $f(x)=Ax$ the derivative is with respect to $x$, and $A$ is a constant. Day 2 reverses the roles.

## Why it matters

A neural-network layer is a function of a vector, and its Jacobian says how a small change in the input moves the output; the Jacobian with respect to the parameters is the information training needs (Train). A robot arm has a Jacobian that maps joint speeds to hand speed, so the same matrix shape appears when a controller turns a desired hand motion into joint commands (Rob, Ctrl). The finite-difference check you used today is a standard way to test a hand-derived gradient.

## Self-test

1. What is the shape of the Jacobian of $f:\mathbb{R}^5\to\mathbb{R}^3$? What is the shape of the gradient of $g:\mathbb{R}^4\to\mathbb{R}$?
2. What are $\nabla(c^\top x)$ and $J(Bx)$ for a constant vector $c$ and a constant matrix $B$?
3. For which matrices $A$ is $\nabla(x^\top Ax)=2Ax$ for every $x$?
4. If $J_f$ is $3\times2$ and $J_g$ is $2\times4$, what is the shape of $J_{f\circ g}$ and in which order are the factors multiplied?
5. Why does a central difference of $x^\top Ax$ with a large step still give the exact gradient?

<details markdown="1">
<summary>Answers</summary>

1. $3\times5$; the gradient is a column with $4$ entries.
2. $c$ and $B$.
3. Symmetric matrices, $A=A^\top$ (Corollary 6.6).
4. $3\times4$; the factors are multiplied as $J_fJ_g$, the outer function first on the left.
5. The function is quadratic, so its third derivatives vanish and the central difference has no truncation error.

</details>

## Teacher's notes

<details markdown="1">
<summary>Teacher's notes</summary>

**Emphasise.** The shape argument: $Jh$ must be an $m$-vector when $h$ is an $n$-vector. Students who get this once rarely transpose a Jacobian again. The gradient-as-column convention is a choice; say that it is a choice and that sources differ. Say once why "read off the linear part" is legitimate (Proposition 6.2), because Day 2 and Day 4 use it throughout.

**Board plan (about 25 minutes).** Draw Figure 6.1 by hand as a square becoming a parallelogram. Write $f(x+h)\approx f(x)+Jh$ under it. Then derive $\nabla(x^\top Ax)$ both ways: by expanding $f(x+h)$, and by components. Leave the non-symmetric example on the board for the whole session.

**Ask.** "What are the dimensions of $J$ and how do you know?" Ask what happens to $x^\top Ax$ if you replace $A$ by $A^\top$ (nothing: the value is the same), and then ask what the gradient formula says about that.

**Spot the misconception.** Students who write $2Ax$ without comment have only seen symmetric examples. Hand them a non-symmetric $A$ and ask for a finite-difference check.

**If time is short.** State Proposition 6.7 without its proof. Do A1, B1 and D1 in class. E1 previews Day 4 and can be set as reading.

</details>

## Go further

- Show that replacing $A$ by its symmetric part $\tfrac12(A+A^\top)$ does not change the value of $x^\top Ax$ for any $x$, and recover Theorem 6.5 from Corollary 6.6.
- Find the Jacobian of $x\mapsto x/\lVert x\rVert$ at a nonzero $x$. Check that it has the form $\frac1{\lVert x\rVert}\big(I-\hat x\hat x^\top\big)$ with $\hat x=x/\lVert x\rVert$ and explain, using Week 3, Day 1, what the projection matrix is doing.
- Compute the Jacobian of the map $x\mapsto Ax$ followed by an entrywise square, and compare its shape with the result in C1.
