# Day 2: Derivatives with Respect to a Matrix

**Today's question.** A loss is a single number that depends on a whole matrix of weights. What does "the derivative with respect to a matrix" mean, what shape does it have, and how do you find it without writing out every entry?

**By the end of today you can:**

- compute the Frobenius inner product $\langle A,B\rangle=\operatorname{tr}(A^\top B)=\sum_{ij}A_{ij}B_{ij}$ and use it to define the gradient $\nabla_Wf$ by $f(W+dW)\approx f(W)+\langle\nabla_Wf,dW\rangle$;
- explain why $\nabla_Wf$ has the same shape as $W$;
- find gradients such as $\nabla_W(u^\top Wv)$, $\nabla_W\lVert Wx-y\rVert^2$ and $\nabla_W\lVert W-C\rVert_F^2$ by writing the first-order change and reading off the matrix that sits against $dW$;
- use the shape of a result to detect a transposition error;
- check a matrix gradient entry by entry with finite differences.

**You need.** Vector gradients, the perturbation method and finite differences (Day 1 of this week: Vector Derivatives and the Jacobian). The dot product, the norm and the Cauchy-Schwarz inequality (Week 2, Day 1: Vectors, the Dot Product, and Norms). Matrix products and the outer product $uv^\top$ (Week 2, Day 4: Matrix Multiplication and Operation Counts). Rank (Week 2, Day 5: Subspaces, Rank, and the Four Fundamental Subspaces). The Frobenius norm (Week 3, Day 5: The SVD, Low-Rank Approximation, and Conditioning).

## Study notes

### 1. The problem

The parameters of a layer are a matrix $W$ with $m$ rows and $n$ columns, and the loss $f(W)$ is a single number. There are $mn$ partial derivatives $\partial f/\partial W_{ij}$. The only decision is how to arrange them. This course arranges them in an $m\times n$ array, the same shape as $W$:
$$(\nabla_Wf)_{ij}=\frac{\partial f}{\partial W_{ij}}.$$
This is the *shape rule*, and it makes the gradient step $W\leftarrow W-\eta\,\nabla_Wf$ legitimate: you can only subtract matrices of equal shape. The rest of today is about finding $\nabla_Wf$ quickly. Writing out $mn$ scalar derivatives and reassembling them is correct but slow, and it hides structure.

### 2. The Frobenius inner product

> **Definition 6.9 (Trace and Frobenius inner product).** The trace of a square matrix $M$ is the sum of its diagonal entries, $\operatorname{tr}M=\sum_iM_{ii}$. For $A,B\in\mathbb{R}^{m\times n}$ the Frobenius inner product is
>
> $$\langle A,B\rangle=\sum_{i=1}^m\sum_{j=1}^nA_{ij}B_{ij}.$$
>
> Its norm $\lVert A\rVert_F=\sqrt{\langle A,A\rangle}$ is the Frobenius norm of Week 3, Day 5.

It is the dot product of the two matrices flattened into long vectors. So it is symmetric, $\langle A,B\rangle=\langle B,A\rangle$, and linear in each argument, and the Cauchy-Schwarz inequality gives $\lvert\langle A,B\rangle\rvert\le\lVert A\rVert_F\lVert B\rVert_F$.

> **Proposition 6.10 (Trace identities).** (i) For $A,B\in\mathbb{R}^{m\times n}$, $\langle A,B\rangle=\operatorname{tr}(A^\top B)$. (ii) For a square matrix $M$, $\operatorname{tr}(M^\top)=\operatorname{tr}M$. (iii) For $P\in\mathbb{R}^{m\times n}$ and $Q\in\mathbb{R}^{n\times m}$, $\operatorname{tr}(PQ)=\operatorname{tr}(QP)$.

*Proof.* (i) The $(j,j)$ entry of $A^\top B$ is $\sum_iA_{ij}B_{ij}$ (column $j$ of $A$ dotted with column $j$ of $B$), and adding over $j$ gives the double sum. (ii) Transposing leaves the diagonal entries where they are. (iii) $\operatorname{tr}(PQ)=\sum_i\sum_kP_{ik}Q_{ki}$ and $\operatorname{tr}(QP)=\sum_k\sum_iQ_{ki}P_{ik}$: the same terms added in another order. $\square$

**Example.** For $A=\begin{pmatrix}1&2\\3&4\end{pmatrix}$ and $B=\begin{pmatrix}0&1\\-1&2\end{pmatrix}$ the entrywise sum is $0+2-3+8=7$. By the trace, $A^\top B=\begin{pmatrix}-3&7\\-4&10\end{pmatrix}$ with trace $-3+10=7$. The two agree.

One inequality will show that the terms thrown away are small.

> **Lemma 6.11 (Size of a product).** For $A\in\mathbb{R}^{m\times p}$ and $B\in\mathbb{R}^{p\times n}$, $\lVert AB\rVert_F\le\lVert A\rVert_F\lVert B\rVert_F$.

*Proof.* Entry $(i,k)$ of $AB$ is the dot product of row $i$ of $A$ with column $k$ of $B$. By the Cauchy-Schwarz inequality its square is at most the squared length of that row times the squared length of that column. Summed over $i$ and $k$, the right side factorises into (sum of the squared row lengths of $A$) times (sum of the squared column lengths of $B$), which is $\lVert A\rVert_F^2\lVert B\rVert_F^2$. $\square$

### 3. The gradient through the first-order change

> **Definition 6.12 (Gradient with respect to a matrix).** Let $f$ be a real function on an open set $U\subseteq\mathbb{R}^{m\times n}$ (open as a set of vectors with $mn$ entries), and let $W\in U$ be a point where all partial derivatives exist. The gradient $\nabla_Wf(W)$ is the $m\times n$ matrix with entries $\partial f/\partial W_{ij}$. The function $f$ is differentiable at $W$ if
>
> $$f(W+dW)=f(W)+\langle\nabla_Wf(W),\,dW\rangle+E(dW),\qquad\frac{\lvert E(dW)\rvert}{\lVert dW\rVert_F}\to0\ \text{ as }dW\to0.$$

This is Day 1's definition for the vector of all $mn$ entries of $W$, folded back into a matrix. The gradient has the shape of $W$: the inner product with $dW$ only makes sense for a matrix of that shape, and $dW$ is shaped like $W$.

> **Theorem 6.13 (Reading off the gradient).** Let $f$ be a real function on an open set $U\subseteq\mathbb{R}^{m\times n}$ and $W\in U$. Suppose that $G\in\mathbb{R}^{m\times n}$ satisfies $f(W+dW)=f(W)+\langle G,dW\rangle+E(dW)$ with $\lvert E(dW)\rvert/\lVert dW\rVert_F\to0$ as $dW\to0$. Then $f$ is differentiable at $W$ and $\nabla_Wf(W)=G$.

*Proof.* Take $dW=\varepsilon E_{ij}$, where $E_{ij}$ has a $1$ in position $(i,j)$ and zeros elsewhere, with $\varepsilon\neq0$ small. Then $\langle G,\varepsilon E_{ij}\rangle=\varepsilon G_{ij}$ and $\lVert\varepsilon E_{ij}\rVert_F=\lvert\varepsilon\rvert$, so
$$\frac{f(W+\varepsilon E_{ij})-f(W)}{\varepsilon}=G_{ij}+\frac{E(\varepsilon E_{ij})}{\varepsilon}\to G_{ij}.$$
So $\partial f/\partial W_{ij}=G_{ij}$, and the error of Definition 6.12 is the given $E$. $\square$

So the method is: perturb $W$ by $dW$, expand to first order, and rewrite the change as $\operatorname{tr}(G^\top dW)=\langle G,dW\rangle$. Whatever sits in the position of $G$ is the gradient. Proposition 6.10 is what lets you move factors around.

### 4. Four gradients

> **Proposition 6.14 (Gradient of a bilinear form).** For $u\in\mathbb{R}^m$, $v\in\mathbb{R}^n$ and $W\in\mathbb{R}^{m\times n}$,
>
> $$\nabla_W(u^\top Wv)=uv^\top.$$

*Proof.* The function is linear in $W$, so its change is $u^\top dW\,v$ exactly. That is a number, so it equals its own trace, and Proposition 6.10(iii) moves $dW$ to the end:
$$u^\top dW\,v=\operatorname{tr}(u^\top dW\,v)=\operatorname{tr}(v\,u^\top dW)=\operatorname{tr}\big((uv^\top)^\top dW\big)=\langle uv^\top,dW\rangle.$$
Apply Theorem 6.13 with $E=0$. $\square$

The shape is $m\times n$, as it must be. A direct check: $u^\top Wv=\sum_{ij}u_iW_{ij}v_j$, whose derivative in $W_{ij}$ is $u_iv_j$. **Example 1.** For $u=(1,2)^\top$ and $v=(3,-1,0)^\top$ the gradient is $\begin{pmatrix}3&-1&0\\6&-2&0\end{pmatrix}$.

> **Proposition 6.15 (Gradient of a squared error).** For $x\in\mathbb{R}^n$, $y\in\mathbb{R}^m$ and $W\in\mathbb{R}^{m\times n}$,
>
> $$\nabla_W\lVert Wx-y\rVert^2=2(Wx-y)\,x^\top,$$
>
> a matrix of rank at most one.

*Proof.* Let $r=Wx-y$, the residual. Then $\lVert r+dW\,x\rVert^2=\lVert r\rVert^2+2r^\top dW\,x+\lVert dW\,x\rVert^2$. The middle term is a bilinear form in $dW$ with $u=2r$ and $v=x$, so it equals $\langle 2rx^\top,dW\rangle$. The last term is at most $\lVert dW\rVert_F^2\lVert x\rVert^2$ by Lemma 6.11, so it is small compared with $\lVert dW\rVert_F$. Theorem 6.13 gives the gradient. Every column of $2rx^\top$ is a multiple of $r$, so the rank is at most one. $\square$

**Example 2.** For $W=\begin{pmatrix}2&1\\0&3\end{pmatrix}$, $x=(1,-1)^\top$, $y=(0,2)^\top$: $Wx=(1,-3)^\top$, $r=(1,-5)^\top$, $f=26$, and
$$\nabla_Wf=2\begin{pmatrix}1\\-5\end{pmatrix}\begin{pmatrix}1&-1\end{pmatrix}=\begin{pmatrix}2&-2\\-10&10\end{pmatrix}.$$

Figure 6.2 draws the structure for a $3\times4$ matrix: a gradient of this form is a column times a row, so every row is a multiple of $x^\top$. Its rank is exactly one unless $r=0$ or $x=0$. So the gradient for one training example is cheap to store (two vectors), and a sum over examples becomes a matrix product.

![Three small coloured grids showing a column of three numbers, a row of four numbers, and their three by four outer product in which every row is a multiple of the row vector](../../assets/figures/w06/d2-outer-product.svg)

*Figure 6.2. The outer product $r\,x^\top$ for $r=(2,-1,3)^\top$ and $x=(1,0,-2,1)^\top$. Row $i$ of the product is $r_i$ times $x^\top$, so the third column, which is $-2r$, and the second column, which is zero, follow at once.*

> **Proposition 6.16 (Gradient of a squared distance).** For $C,W\in\mathbb{R}^{m\times n}$,
>
> $$\nabla_W\lVert W-C\rVert_F^2=2(W-C).$$

*Proof.* Because the inner product is symmetric and linear in each argument, $\lVert W+dW-C\rVert_F^2=\lVert W-C\rVert_F^2+2\langle W-C,\,dW\rangle+\lVert dW\rVert_F^2$, and the last term divided by $\lVert dW\rVert_F$ tends to $0$. Apply Theorem 6.13. $\square$

This is the pattern of $(g^2)'=2gg'$. **Example 3.** For $W=\begin{pmatrix}1&2\\0&1\end{pmatrix}$ and $C=\begin{pmatrix}0&1\\2&1\end{pmatrix}$: $W-C=\begin{pmatrix}1&1\\-2&0\end{pmatrix}$, $f=1+1+4+0=6$, and $\nabla_Wf=\begin{pmatrix}2&2\\-4&0\end{pmatrix}$. You can apply the same pattern to a squared norm with no shift.

> **Proposition 6.17 (Gradient of a trace).** For $A\in\mathbb{R}^{n\times m}$ and $W\in\mathbb{R}^{m\times n}$,
>
> $$\nabla_W\operatorname{tr}(AW)=A^\top.$$

*Proof.* The change is $\operatorname{tr}(A\,dW)=\operatorname{tr}\big((A^\top)^\top dW\big)=\langle A^\top,dW\rangle$ exactly. Apply Theorem 6.13. $\square$

The shape check is immediate: $A$ is $n\times m$ (so that $AW$ is square), and $A^\top$ is $m\times n$, like $W$. **Example 4.** For $A=\begin{pmatrix}1&0&2\\3&1&-1\end{pmatrix}$ (so $W$ is $3\times2$) the gradient is $A^\top=\begin{pmatrix}1&3\\0&1\\2&-1\end{pmatrix}$.

### 5. Reading the answer off: a summary

| $f(W)$ | $\nabla_Wf$ | Shape | Result |
|---|---|---|---|
| $u^\top Wv$ | $uv^\top$ | $m\times n$ | Proposition 6.14 |
| $\lVert Wx-y\rVert^2$ | $2(Wx-y)x^\top$ | $m\times n$ | Proposition 6.15 |
| $\lVert W-C\rVert_F^2$ | $2(W-C)$ | $m\times n$ | Proposition 6.16 |
| $\operatorname{tr}(AW)$ | $A^\top$ | $m\times n$ | Proposition 6.17 |

The shape rule is also a proof-reader. If you wrote $2\,x\,(Wx-y)^\top$ for the second row, it would be $n\times m$ and could not be subtracted from $W$ unless $m=n$. Notice the trap in that last clause: for a square $W$ the shapes agree and the shape test cannot save you, so also check one entry.

### 6. Where the full Jacobian went

For a scalar $f$ of a matrix, the Jacobian in the sense of Day 1 would be a row with $mn$ entries, $\operatorname{vec}(\nabla_Wf)^\top$, where $\operatorname{vec}$ stacks the entries of a matrix into one vector. The matrix layout is the same information folded back into the shape of $W$. For a *matrix-valued* function such as $Y=XW$ the complete derivative would be a four-index array. You will not form it. Day 4 shows that you never need to: it is enough to push the gradient of the loss with respect to $Y$ back through the layer.

### 7. Checking by finite differences

To test a matrix gradient, perturb one entry at a time, which is Day 1's check applied to each entry:

```python
import numpy as np

W = np.array([[2., 1.], [0., 3.]]); x = np.array([1., -1.]); y = np.array([0., 2.])
f = lambda W: np.sum((W @ x - y)**2)
G = np.zeros_like(W)
for i in range(2):
    for j in range(2):
        E = np.zeros_like(W); E[i, j] = 1e-6
        G[i, j] = (f(W + E) - f(W - E)) / 2e-6
print(G)                                   # entrywise estimate
print(2 * np.outer(W @ x - y, x))          # the formula 2 r x^T
```

The two printed matrices should agree to about six digits or better. This costs $2mn$ evaluations of $f$, which is why nobody trains a network this way, and why the formula is worth having.

### 8. A note on layouts

Some sources define $\partial f/\partial W$ as the transpose of the matrix used here (an $n\times m$ array), because they keep derivatives in a "numerator layout". Always read the definition before copying a formula. The rule used in this course never changes: the gradient has the shape of the variable.

## Today's work

<!-- plan:start -->
**Watch:** W06V3. **Read:** W06R2. Practice: 18.S096 Problem Set 1, Problem 2 (remaining parts).

**Task.** (a) State the Frobenius inner product $\langle A,B\rangle$ and use it to explain why the gradient with respect to a matrix $W$ has the shape of $W$. (b) For $f(W)=\|Wx-y\|^2$ the gradient is $2(Wx-y)x^\top$. Evaluate it for $W=I$, $x=(1,2)^\top$, $y=0$. (c) Find $\nabla_W\|W\|_F^2$. (d) Check (b) numerically by finite differences, or write the numbers you would check.

**Check.** (a) $\langle A,B\rangle=\mathrm{tr}(A^\top B)=\sum_{ij}A_{ij}B_{ij}$; the first-order change in $f$ is $\langle\nabla f,\delta W\rangle$, which needs $\nabla f$ to be shaped like $W$. (b) $Wx-y=(1,2)^\top$, so the gradient is $2\begin{pmatrix}1\\2\end{pmatrix}(1\ \ 2)=\begin{pmatrix}2&4\\4&8\end{pmatrix}$. (c) $2W$. (d) A finite-difference estimate of each entry gives the same four numbers.

**Keep:** The inner product $\mathrm{tr}(A^\top B)$ and the shape rule.
<!-- plan:end -->

## Practice with solutions

Work each problem on paper before opening the solution.

**A1 (routine).** Find $\nabla_W(u^\top Wv)$ for $u=(2,-1)^\top$ and $v=(1,0,3)^\top$. What is its shape?

<details markdown="1">
<summary>Solution</summary>

$W$ is $2\times3$ and the gradient is $uv^\top$ (Proposition 6.14):
$$\begin{pmatrix}2\\-1\end{pmatrix}\begin{pmatrix}1&0&3\end{pmatrix}=\begin{pmatrix}2&0&6\\-1&0&-3\end{pmatrix}.$$
It is $2\times3$, the shape of $W$. The zero column appears because $v_2=0$: the second column of $W$ does not influence $u^\top Wv$.

</details>

**A2 (routine).** Let $A=\begin{pmatrix}2&1\\0&-1\\1&3\end{pmatrix}$ and let $W$ be $2\times3$. Find $\nabla_W\operatorname{tr}(AW)$.

<details markdown="1">
<summary>Solution</summary>

By Proposition 6.17 the gradient is $A^\top=\begin{pmatrix}2&0&1\\1&-1&3\end{pmatrix}$, which is $2\times3$ like $W$. Check one entry: $\operatorname{tr}(AW)=\sum_{i,k}A_{ik}W_{ki}$, so $\partial/\partial W_{12}=A_{21}=0$, the $(1,2)$ entry of $A^\top$.

</details>

**B1 (standard).** For $W=\begin{pmatrix}1&2\\0&1\\3&0\end{pmatrix}$, $x=(2,1)^\top$ and $y=(1,1,4)^\top$, find $\nabla_W\lVert Wx-y\rVert^2$. Then say which entry you would perturb to check the bottom-left value and what the central difference must give.

<details markdown="1">
<summary>Solution</summary>

$Wx=(4,1,6)^\top$, so $r=(3,0,2)^\top$ and $f=9+0+4=13$. The gradient is
$$2\,rx^\top=2\begin{pmatrix}3\\0\\2\end{pmatrix}\begin{pmatrix}2&1\end{pmatrix}=\begin{pmatrix}12&6\\0&0\\8&4\end{pmatrix}.$$
The bottom-left value $8$ is $\partial f/\partial W_{31}$. Perturb $W_{31}$ by $\pm\delta$: residual entry $r_3$ changes by $\pm\delta x_1=\pm2\delta$, so $f=9+0+(2\pm2\delta)^2$ and the central difference is $\dfrac{(2+2\delta)^2-(2-2\delta)^2}{2\delta}=8$, for every $\delta\neq0$ because $f$ is quadratic. The row of zeros comes from $r_2=0$: that output is already right.

</details>

**C1 (stretch).** Let $W$ be $2\times3$, let $A$ be a fixed $3\times3$ matrix and let $f(W)=\operatorname{tr}(W^\top WA)$. Show that $\nabla_Wf=W(A+A^\top)$ and evaluate it for $W=\begin{pmatrix}1&0&2\\-1&1&3\end{pmatrix}$ and $A=\begin{pmatrix}1&2&0\\0&1&1\\1&0&2\end{pmatrix}$.

<details markdown="1">
<summary>Solution</summary>

Perturb: $f(W+dW)-f(W)=\operatorname{tr}(dW^\top WA)+\operatorname{tr}(W^\top dW\,A)+\operatorname{tr}(dW^\top dW\,A)$. The last term is $\langle dW,dW\,A\rangle$, at most $\lVert A\rVert_F\lVert dW\rVert_F^2$ in size by Lemma 6.11, so it is the small remainder.

First term: $\operatorname{tr}(dW^\top WA)=\langle dW,WA\rangle$, by Proposition 6.10(i).

Second term: $\operatorname{tr}(W^\top dW\,A)=\operatorname{tr}(A\,W^\top dW)=\langle (AW^\top)^\top,dW\rangle=\langle WA^\top,dW\rangle$.

Adding, $\nabla_Wf=WA+WA^\top=W(A+A^\top)$ by Theorem 6.13, of shape $2\times3$. Numerically, $A+A^\top=\begin{pmatrix}2&2&1\\2&2&1\\1&1&4\end{pmatrix}$ and
$$W(A+A^\top)=\begin{pmatrix}4&4&9\\3&3&12\end{pmatrix}.$$
The value itself is $f(W)=29$ for these matrices. Compare with Day 1: this is the matrix form of $(A+A^\top)x$, applied to each row of $W$.

</details>

**D1 (find the error).** A student has $W=\begin{pmatrix}1&0&1\\0&2&1\end{pmatrix}$, $x=(2,-1,1)^\top$, $y=(1,0)^\top$ and writes $\nabla_W\lVert Wx-y\rVert^2=2\,x\,(Wx-y)^\top$. Find the error by looking at shapes, and give the correct gradient.

<details markdown="1">
<summary>Solution</summary>

$x$ is $3\times1$ and $(Wx-y)^\top$ is $1\times2$, so the student's matrix is $3\times2$ while $W$ is $2\times3$. The gradient must be shaped like $W$. The student wrote the transpose of the right answer. Here $Wx=(3,-1)^\top$, $r=(2,-1)^\top$ and the correct gradient is
$$2\,rx^\top=\begin{pmatrix}8&-4&4\\-4&2&-2\end{pmatrix}.$$

</details>

**E1 (transfer: two training examples).** A model uses $W=\begin{pmatrix}1&0\\0&2\end{pmatrix}$ and two examples, $x^{(1)}=(1,1)^\top$ with target $y^{(1)}=(0,1)^\top$, and $x^{(2)}=(2,0)^\top$ with target $y^{(2)}=(1,0)^\top$. The loss is $f(W)=\sum_k\lVert Wx^{(k)}-y^{(k)}\rVert^2$. Find $\nabla_Wf$.

<details markdown="1">
<summary>Solution</summary>

The loss is a sum, and the gradient of a sum is the sum of the gradients, each $2\,r^{(k)}x^{(k)\top}$. Example 1: $Wx^{(1)}=(1,2)^\top$, $r^{(1)}=(1,1)^\top$, term $2\begin{pmatrix}1&1\\1&1\end{pmatrix}$. Example 2: $Wx^{(2)}=(2,0)^\top$, $r^{(2)}=(1,0)^\top$, term $2\begin{pmatrix}2&0\\0&0\end{pmatrix}$. Adding,
$$\nabla_Wf=2\begin{pmatrix}3&1\\1&1\end{pmatrix}=\begin{pmatrix}6&2\\2&2\end{pmatrix}.$$
This sum of outer products is the matrix product $2R^\top X$, where the rows of $R$ are the residuals and the rows of $X$ are the inputs. Day 4 uses exactly this form.

</details>

## Common mistakes

- **Giving the gradient the shape of the transpose.** For $\lVert Wx-y\rVert^2$, writing $2x(Wx-y)^\top$. Notice that the result cannot be subtracted from $W$ unless $W$ is square. Test with a non-square $W$.
- **Commuting matrices inside a trace.** Proposition 6.10(iii) lets you swap two factors inside a trace, $\operatorname{tr}(PQ)=\operatorname{tr}(QP)$. It does not say $PQ=QP$: the two products can even have different sizes.
- **Dropping the factor $2$** in a squared norm, or applying it twice. Check by differentiating one entry by hand, or by a central difference.
- **Reading off a gradient from a trace that is not in the form $\operatorname{tr}(G^\top dW)$.** If you end with $\operatorname{tr}(M\,dW)$, the gradient is $M^\top$, not $M$.
- **Confusing the layouts of different sources.** If a result in a source is the transpose of yours, check whether that source defines the derivative as an $n\times m$ array.

## Why it matters

Training a network means moving each weight matrix against the gradient of the loss, so the gradient must have the shape of the weights (Train). For a single linear layer with squared error, one example gives a gradient of rank at most one, and $k$ examples one of rank at most $k$, so a small batch moves a large weight matrix in only a few directions (Train). Counting the entries of a gradient is part of estimating the memory that training needs (HW).

## Self-test

1. For $A=\begin{pmatrix}1&0\\2&3\end{pmatrix}$ and $B=\begin{pmatrix}2&1\\0&-1\end{pmatrix}$, what is $\langle A,B\rangle$?
2. What shape does $\nabla_Wf$ have if $W$ is $5\times3$?
3. If $df=\operatorname{tr}(M\,dW)$, what is $\nabla_Wf$?
4. What is $\nabla_W(u^\top Wv)$ if $u=e_2$ and $v=e_1$ in a $3\times3$ problem?
5. Why does a gradient of the form $2rx^\top$ have rank at most one?

<details markdown="1">
<summary>Answers</summary>

1. $1\cdot2+0\cdot1+2\cdot0+3\cdot(-1)=-1$.
2. $5\times3$.
3. $M^\top$, because $\operatorname{tr}(M\,dW)=\operatorname{tr}((M^\top)^\top dW)=\langle M^\top,dW\rangle$.
4. The matrix with a single $1$ in row $2$, column $1$ and zeros elsewhere.
5. Every row is a multiple of $x^\top$, so the rows span at most a one-dimensional space.

</details>

## Teacher's notes

<details markdown="1">
<summary>Teacher's notes</summary>

**Emphasise.** Two sentences: "the gradient lives in the same space as the variable" and "perturb, expand to first order, read off what multiplies $dW$ inside an inner product". Students who keep both can differentiate almost any expression this week without memorising a table. Theorem 6.13 is the licence for the second sentence, and its proof is Day 1's one-coordinate argument.

**Board plan (about 25 minutes).** Write $\langle A,B\rangle$ in both forms and compute the numerical example. Derive Proposition 6.14 in full, with the cyclic step circled. Then do Proposition 6.15 as "6.14 with $u=2r$". Draw Figure 6.2 as a column times a row.

**Ask.** "Why must the gradient have the shape of $W$?" (We subtract it from $W$; the inner product needs matching shapes.) "What would go wrong if you used the entry-by-entry method on a $1000\times1000$ matrix?" (A million derivatives, no structure.)

**Spot the misconception.** Walk the room during the Task. A gradient written as $x\,r^\top$ is the transpose error; ask the student for the shape of $W$ and the shape of their answer. Remind them that square examples hide the error.

**If time is short.** Skip the proof of Lemma 6.11. Do A1, B1 and D1 in class. Leave C1 for the following day; it is a stretch and the trace manipulation is worth a second sitting.

</details>

## Go further

- Write out both sums in Proposition 6.10(iii) for a $2\times3$ matrix $P$ and a $3\times2$ matrix $Q$, and explain why $PQ$ and $QP$ have different sizes although their traces agree.
- Find $\nabla_W\lVert XW-Y\rVert_F^2$ for $X$ of size $n\times d$, $W$ of size $d\times m$ and $Y$ of size $n\times m$ by the perturbation method, and check that its shape is $d\times m$. This is Day 4's result.
- Let $g$ be a differentiable real function on $\mathbb{R}^m$ and $f(W)=g(Wx)$. Use the chain rule of Week 5, Day 2, on one entry $W_{ij}$ to show that $\nabla_Wf=\nabla g(Wx)\,x^\top$. Which of today's results are special cases?
