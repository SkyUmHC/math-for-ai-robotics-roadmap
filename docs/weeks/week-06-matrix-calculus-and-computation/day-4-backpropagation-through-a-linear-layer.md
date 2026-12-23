# Day 4: Backpropagation Through a Linear Layer

**Today's question.** Given the gradient of the loss with respect to a layer's output, what are the gradients with respect to the layer's input and its weights, and how do they fit together across several layers?

**By the end of today you can:**

- derive $\partial L/\partial W=X^\top G$ and $\partial L/\partial X=GW^\top$ for $Y=XW$, where $G=\partial L/\partial Y$, by the perturbation method of Day 2;
- recover the formulas from shapes alone, and give the shape of each gradient for a given $n$, $d$, $m$;
- run a full forward and backward pass through a two-layer network with a ReLU by hand, and check it numerically;
- add a bias and find its gradient as a column sum;
- show that a linear layer with squared loss reproduces the Week 5 gradient $2A^\top(Ax-b)$ and its normal equations.

**You need.** Matrix gradients, the inner product $\langle A,B\rangle=\operatorname{tr}(A^\top B)$ and reading off a gradient (Day 2 of this week: Derivatives with Respect to a Matrix). The reverse pass and adjoints (Day 3 of this week: Chain Rule on a Computational Graph). Matrix products, their shapes and counts (Week 2, Day 4: Matrix Multiplication and Operation Counts). The normal equations (Week 3, Day 2: Least Squares as Projection). The gradient of $\lVert Ax-b\rVert^2$ (Week 5, Day 3: The Hessian, Second-Order Taylor, and Least Squares).

## Study notes

### 1. The setting

> **Definition 6.27 (Linear layer and upstream gradient).** A linear layer with weight matrix $W\in\mathbb{R}^{d\times m}$ maps a batch $X\in\mathbb{R}^{n\times d}$, with one example in each row, to
>
> $$Y=XW\in\mathbb{R}^{n\times m},\qquad Y_{ik}=\sum_{j=1}^dX_{ij}W_{jk}.$$
>
> If the layer sits inside a computation that ends in a scalar loss $L=\ell(Y)$, the upstream gradient is the matrix $G=\nabla_Y\ell(Y)\in\mathbb{R}^{n\times m}$, with $G_{ik}=\partial L/\partial Y_{ik}$.

Row $i$ of $Y$ is the output for example $i$. The matrix $G$ is the adjoint $\bar Y$ of Day 3, with the shape of $Y$. The job of the layer in the backward pass is to turn $G$ into $\partial L/\partial W$ (to update the weights) and $\partial L/\partial X$ (to hand to the layer before it). Here $\partial L/\partial W$ means the matrix gradient $\nabla_WL$ of Day 2.

### 2. Derivation by entries

By the chain rule, $W_{jk}$ affects $L$ only through the entries $Y_{ik}$ in column $k$ of $Y$, one for each example $i$, and $\partial Y_{ik}/\partial W_{jk}=X_{ij}$. Hence
$$\frac{\partial L}{\partial W_{jk}}=\sum_{i}G_{ik}X_{ij}=(X^\top G)_{jk}.$$
Similarly $X_{ij}$ affects row $i$ of $Y$ only, through every $Y_{ik}$, with $\partial Y_{ik}/\partial X_{ij}=W_{jk}$:
$$\frac{\partial L}{\partial X_{ij}}=\sum_kG_{ik}W_{jk}=(GW^\top)_{ij}.$$

### 3. The two formulas, by the inner product

> **Theorem 6.28 (Backward pass of a linear layer).** Let $\ell$ be a real function on an open set of $\mathbb{R}^{n\times m}$ that is differentiable at $Y=XW$, let $L=\ell(XW)$, and let $G=\nabla_Y\ell(XW)$. Then $L$ is differentiable in $W$ (with $X$ fixed) and in $X$ (with $W$ fixed), and
>
> $$\frac{\partial L}{\partial W}=X^\top G\in\mathbb{R}^{d\times m},\qquad\frac{\partial L}{\partial X}=G\,W^\top\in\mathbb{R}^{n\times d}.$$

*Proof.* Differentiability of $\ell$ means $\ell(Y+dY)=\ell(Y)+\langle G,dY\rangle+E(dY)$ with $E(dY)/\lVert dY\rVert_F\to0$ and $E(0)=0$. Perturb $W$ with $X$ fixed. Then $dY=X\,dW$ exactly, and by Proposition 6.10
$$\langle G,X\,dW\rangle=\operatorname{tr}(G^\top X\,dW)=\operatorname{tr}\big((X^\top G)^\top dW\big)=\langle X^\top G,\,dW\rangle.$$
The remainder is $E(X\,dW)$. By Lemma 6.11, $\lVert X\,dW\rVert_F\le\lVert X\rVert_F\lVert dW\rVert_F$, so $E(X\,dW)/\lVert dW\rVert_F\to0$. Theorem 6.13 gives $\partial L/\partial W=X^\top G$. Now perturb $X$ with $W$ fixed, so that $dY=dX\,W$. The cyclic property of the trace gives
$$\langle G,dX\,W\rangle=\operatorname{tr}(G^\top dX\,W)=\operatorname{tr}(W\,G^\top dX)=\operatorname{tr}\big((GW^\top)^\top dX\big)=\langle GW^\top,\,dX\rangle,$$
and the remainder is small for the same reason. So $\partial L/\partial X=GW^\top$. $\square$

$$\boxed{\frac{\partial L}{\partial W}=X^\top G\ \ (d\times m),\qquad\frac{\partial L}{\partial X}=G\,W^\top\ \ (n\times d).}$$

### 4. Shapes as the memory aid

You do not need to memorise which factor goes where. $\partial L/\partial W$ must be $d\times m$, and the available pieces are $X$ ($n\times d$), $G$ ($n\times m$) and their transposes. When $n$, $d$ and $m$ are all different, the only product of two of these that is $d\times m$ is $X^\top G$. In the same way, an $n\times d$ result from $G$ ($n\times m$) and $W$ ($d\times m$) forces $GW^\top$. Shapes are a memory aid and a test, not a proof.

> **Proposition 6.29 (Cost of the backward pass).** With the schoolbook product, each of $X^\top G$ and $GW^\top$ costs $ndm$ multiplications, the same as the forward product $XW$. Computing both therefore costs twice as much as the forward product.

*Proof.* A product of an $a\times b$ and a $b\times c$ matrix costs $abc$ (Week 2, Day 4). So $XW$ costs $ndm$, $X^\top G$ (shapes $d\times n$ and $n\times m$) costs $dnm$, and $GW^\top$ (shapes $n\times m$ and $m\times d$) costs $nmd$. $\square$

For $n=5$, $d=4$, $m=3$: $\partial L/\partial X$ is $5\times4$, $\partial L/\partial W$ is $4\times3$, and each takes $60$ multiplications.

### 5. Worked example: one layer

Let $X=\begin{pmatrix}1&2&0\\-1&1&3\end{pmatrix}$ ($n=2$, $d=3$), $W=\begin{pmatrix}1&-1\\0&2\\2&1\end{pmatrix}$ ($m=2$), and the loss $L=\tfrac12\lVert Y-T\rVert_F^2$ with $T=\begin{pmatrix}0&2\\4&6\end{pmatrix}$.

Forward: $Y=XW=\begin{pmatrix}1&3\\5&6\end{pmatrix}$ and, by Proposition 6.16, $G=Y-T=\begin{pmatrix}1&1\\1&0\end{pmatrix}$. So $L=\tfrac12(1+1+1+0)=1.5$.

Backward:
$$\frac{\partial L}{\partial W}=X^\top G=\begin{pmatrix}1&-1\\2&1\\0&3\end{pmatrix}\begin{pmatrix}1&1\\1&0\end{pmatrix}=\begin{pmatrix}0&1\\3&2\\3&0\end{pmatrix},\qquad\frac{\partial L}{\partial X}=GW^\top=\begin{pmatrix}1&1\\1&0\end{pmatrix}\begin{pmatrix}1&0&2\\-1&2&1\end{pmatrix}=\begin{pmatrix}0&2&3\\1&0&2\end{pmatrix}.$$
Shapes: $3\times2$ and $2\times3$, as required. The checks that catch a slip are the shapes and one entry by hand: $\partial L/\partial W_{11}=\sum_iG_{i1}X_{i1}=1\cdot1+1\cdot(-1)=0$.

```python
import numpy as np

X = np.array([[1., 2., 0.], [-1., 1., 3.]]); W = np.array([[1., -1.], [0., 2.], [2., 1.]])
T = np.array([[0., 2.], [4., 6.]])
L = lambda X, W: 0.5 * np.sum((X @ W - T)**2)
G = X @ W - T                                    # dL/dY
dW, dX = X.T @ G, G @ W.T                        # the two formulas
def fd(F, A, d=1e-6):
    g = np.zeros_like(A)
    for i in np.ndindex(A.shape):
        E = np.zeros_like(A); E[i] = d; g[i] = (F(A + E) - F(A - E)) / (2 * d)
    return g
print(np.abs(dW - fd(lambda V: L(X, V), W)).max())    # tiny: rounding only
print(np.abs(dX - fd(lambda V: L(V, W), X)).max())
```

### 6. A bias

> **Proposition 6.30 (Bias gradient).** Let $Y=XW+\mathbf 1b^\top$ with $b\in\mathbb{R}^m$ and $\mathbf 1\in\mathbb{R}^n$ the vector of ones, let $L=\ell(Y)$ with $\ell$ differentiable at $Y$, and let $G=\nabla_Y\ell(Y)$. Then $\partial L/\partial b=G^\top\mathbf 1$, the vector of **column sums** of $G$, while $\partial L/\partial W=X^\top G$ and $\partial L/\partial X=GW^\top$ as before.

*Proof.* Perturbing $b$ gives $dY=\mathbf 1\,db^\top$ exactly, and by Proposition 6.10
$$\langle G,\mathbf 1\,db^\top\rangle=\operatorname{tr}(G^\top\mathbf 1\,db^\top)=db^\top(G^\top\mathbf 1).$$
The remainder is small because $\lVert\mathbf 1\,db^\top\rVert_F=\sqrt n\,\lVert db\rVert$, so Proposition 6.2 gives the gradient in $b$. Adding $\mathbf 1b^\top$ does not change how $Y$ responds to $dW$ or to $dX$, so the proof of Theorem 6.28 applies unchanged. $\square$

Every example contributes to the bias gradient, which is why it is a sum over the batch. In the example of section 5, $G^\top\mathbf 1=(2,1)^\top$.

### 7. Several layers: a two-layer network

Stack two linear layers with a ReLU between them. The backward pass reverses the forward pass, applying the rules of Day 3 and today in turn (Figure 6.5).

> **Proposition 6.31 (Backward pass of a two-layer network).** Let $X\in\mathbb{R}^{n\times d}$, $W_1\in\mathbb{R}^{d\times h}$, $W_2\in\mathbb{R}^{h\times m}$, $T\in\mathbb{R}^{n\times m}$ and
>
> $$H=XW_1,\qquad A=\operatorname{relu}(H),\qquad Y=AW_2,\qquad L=\tfrac12\lVert Y-T\rVert_F^2.$$
>
> Suppose that no entry of $H$ is zero. Let $\odot$ multiply entry by entry and let $[H>0]$ be the matrix with $1$ where $H$ is positive and $0$ elsewhere. Then
>
> $$\bar Y=Y-T,\quad\bar W_2=A^\top\bar Y,\quad\bar A=\bar YW_2^\top,\quad\bar H=\bar A\odot[H>0],\quad\bar W_1=X^\top\bar H,\quad\bar X=\bar HW_1^\top.$$

*Proof.* $\bar Y=Y-T$ by Proposition 6.16. Theorem 6.28, applied to the layer $Y=AW_2$, gives $\bar W_2$ and $\bar A$. No entry of $H$ is zero, so by Proposition 6.23 the ReLU is differentiable at every entry with slope $1$ or $0$, and Proposition 6.25 gives $\bar H$. Theorem 6.28, applied to the layer $H=XW_1$ with upstream gradient $\bar H$, gives $\bar W_1$ and $\bar X$. $\square$

Every adjoint has the shape of the forward quantity it belongs to.

![A row of boxes for X, H, A, Y and L joined by arrows to the right, and below them a row of boxes carrying the adjoints with arrows to the left and the formulas for the weight gradients dropping from the boxes](../../assets/figures/w06/d4-layer-flow.svg)

*Figure 6.5. The forward pass of a two-layer network (top, navy) and the backward pass (bottom, orange). The weight gradients $\bar W_1=X^\top\bar H$ and $\bar W_2=A^\top\bar Y$ (red) are read off as the adjoints pass.*

**Example.** Let $X=\begin{pmatrix}1&2\\-1&1\end{pmatrix}$, $W_1=\begin{pmatrix}2&-1&1\\1&1&-1\end{pmatrix}$, $W_2=\begin{pmatrix}1\\-1\\2\end{pmatrix}$ and $T=\begin{pmatrix}0\\-1\end{pmatrix}$.

Forward: $H=\begin{pmatrix}4&1&-1\\-1&2&-2\end{pmatrix}$, so $A=\begin{pmatrix}4&1&0\\0&2&0\end{pmatrix}$ and $Y=AW_2=\begin{pmatrix}3\\-2\end{pmatrix}$. The residual is $Y-T=\begin{pmatrix}3\\-1\end{pmatrix}$ and $L=\tfrac12(9+1)=5$.

Backward: $\bar Y=\begin{pmatrix}3\\-1\end{pmatrix}$. Then
$$\bar W_2=A^\top\bar Y=\begin{pmatrix}12\\1\\0\end{pmatrix},\qquad\bar A=\bar YW_2^\top=\begin{pmatrix}3&-3&6\\-1&1&-2\end{pmatrix}.$$
The mask $[H>0]=\begin{pmatrix}1&1&0\\0&1&0\end{pmatrix}$ gives $\bar H=\begin{pmatrix}3&-3&0\\0&1&0\end{pmatrix}$. Finally
$$\bar W_1=X^\top\bar H=\begin{pmatrix}3&-4&0\\6&-5&0\end{pmatrix},\qquad\bar X=\bar HW_1^\top=\begin{pmatrix}9&0\\-1&1\end{pmatrix}.$$
The third hidden unit is off for both examples, so the third column of $\bar W_1$ and the third entry of $\bar W_2$ are zero: that unit has no gradient on this batch. A central difference with step $10^{-6}$ confirms that $L$ changes at the rate $3$ when $(W_1)_{11}$ is perturbed.

### 8. The connection to Week 5

> **Corollary 6.32 (A linear layer with squared loss is least squares).** Let $m=1$, so that the weights are a vector $w\in\mathbb{R}^d$, let $y\in\mathbb{R}^n$ and $L=\lVert Xw-y\rVert^2$. Then $\partial L/\partial w=2X^\top(Xw-y)$, and it vanishes exactly when $X^\top Xw=X^\top y$.

*Proof.* Here $Y=Xw$ and $G=2(Xw-y)$ by Proposition 6.16. Theorem 6.28 gives $\partial L/\partial w=X^\top G=2X^\top(Xw-y)$, which is zero exactly when $X^\top Xw=X^\top y$. $\square$

This is the Week 5 gradient $\nabla\lVert Ax-b\rVert^2=2A^\top(Ax-b)$ with $A=X$ and $b=y$, and the equations are the normal equations of Week 3.

**Example.** Let $X=\begin{pmatrix}1&1\\1&-1\\0&1\end{pmatrix}$, $y=(2,2,3)^\top$ and $w=(1,2)^\top$. Then $Xw=(3,-1,2)^\top$, $r=(1,-3,-1)^\top$ and $X^\top r=(-2,3)^\top$, so the gradient is $(-4,6)^\top$. At $w^\star=(2,1)^\top$ the residual is $(1,-1,-2)^\top$ and $X^\top r=(0,0)^\top$: the residual is perpendicular to the columns of $X$, which is Week 3's picture again.

### 9. What the backward pass needs from the forward pass

Computing $\bar W=X^\top G$ needs the forward input $X$; computing $\bar X=GW^\top$ needs $W$; computing $\bar H$ needs the mask $[H>0]$. The backward pass can run only if these forward quantities were kept (or are computed again). That is the memory cost of training mentioned on Day 3.

## Today's work

<!-- plan:start -->
**Watch:** W06V5 (first about 60 minutes). **Read:** W06R4. Practice: check against 18.S096 Problem Set 2's finite-difference gradient test.

**Task.** Let $X=\begin{pmatrix}1&0\\1&1\\1&2\end{pmatrix}$, $y=(6,0,0)^\top$, $w=(1,1)^\top$ and $L=\|Xw-y\|^2$. (a) Find the residual $r=Xw-y$ and the gradient $2X^\top r$. (b) For a layer $Y=XW$ with $X\in\mathbb R^{n\times d}$ and $W\in\mathbb R^{d\times m}$, state $\partial L/\partial X$ and $\partial L/\partial W$ and give their shapes for $n=4$, $d=3$, $m=2$. (c) Explain in one sentence why (a) is the same formula as Week 5's $\nabla\|Ax-b\|^2$.

**Check.** (a) $r=(-5,2,3)^\top$ and $2X^\top r=(0,16)^\top$ (a finite-difference check agrees). (b) $\partial L/\partial X=(\partial L/\partial Y)W^\top$ with shape $4\times3$, and $\partial L/\partial W=X^\top(\partial L/\partial Y)$ with shape $3\times2$. (c) A linear layer with squared loss is least squares with $A=X$, $b=y$.

**Keep:** The two formulas in (b) with their shapes.
<!-- plan:end -->

## Practice with solutions

Work each problem on paper before opening the solution.

**A1 (routine).** For $Y=XW$ with $X\in\mathbb{R}^{7\times3}$ and $W\in\mathbb{R}^{3\times5}$, give the shapes of $G$, $\partial L/\partial X$ and $\partial L/\partial W$, and the number of multiplications in each of the two backward products.

<details markdown="1">
<summary>Solution</summary>

$Y$ is $7\times5$, so $G$ is $7\times5$. $\partial L/\partial X=GW^\top$ is $7\times3$ and costs $7\cdot5\cdot3=105$ multiplications. $\partial L/\partial W=X^\top G$ is $3\times5$ and also costs $3\cdot7\cdot5=105$. The forward product costs $7\cdot3\cdot5=105$ too, so the backward pass costs twice the forward pass, as Proposition 6.29 says.

</details>

**A2 (routine).** Given $X=\begin{pmatrix}1&2\\3&0\end{pmatrix}$, $W=\begin{pmatrix}2&1\\0&-1\end{pmatrix}$ and an upstream gradient $G=\begin{pmatrix}1&0\\-1&2\end{pmatrix}$, compute $\partial L/\partial W$ and $\partial L/\partial X$.

<details markdown="1">
<summary>Solution</summary>

$X^\top=\begin{pmatrix}1&3\\2&0\end{pmatrix}$, so $\partial L/\partial W=X^\top G=\begin{pmatrix}1-3&0+6\\2&0\end{pmatrix}=\begin{pmatrix}-2&6\\2&0\end{pmatrix}$. $W^\top=\begin{pmatrix}2&0\\1&-1\end{pmatrix}$, so $\partial L/\partial X=GW^\top=\begin{pmatrix}2&0\\-2+2&-2\end{pmatrix}=\begin{pmatrix}2&0\\0&-2\end{pmatrix}$.

</details>

**B1 (standard).** Let $L=\lVert XW-T\rVert_F^2$ (no factor $\tfrac12$) with $X=\begin{pmatrix}1&0\\2&1\end{pmatrix}$, $W=\begin{pmatrix}1&-1\\0&2\end{pmatrix}$ and $T=\begin{pmatrix}1&0\\1&3\end{pmatrix}$. Find $L$, $\partial L/\partial W$ and $\partial L/\partial X$.

<details markdown="1">
<summary>Solution</summary>

$XW=\begin{pmatrix}1&-1\\2&0\end{pmatrix}$ and $XW-T=\begin{pmatrix}0&-1\\1&-3\end{pmatrix}$, so $L=0+1+1+9=11$. Without the $\tfrac12$, $G=2(XW-T)=\begin{pmatrix}0&-2\\2&-6\end{pmatrix}$. Then $\partial L/\partial W=X^\top G=\begin{pmatrix}1&2\\0&1\end{pmatrix}G=\begin{pmatrix}4&-14\\2&-6\end{pmatrix}$ and $\partial L/\partial X=GW^\top=G\begin{pmatrix}1&0\\-1&2\end{pmatrix}=\begin{pmatrix}2&-4\\8&-12\end{pmatrix}$. Take care with the factor $2$: it enters through $G$ and nowhere else.

</details>

**C1 (stretch: two linear layers).** Let $Y=XW_1W_2$ with $X\in\mathbb{R}^{n\times d}$, $W_1\in\mathbb{R}^{d\times h}$, $W_2\in\mathbb{R}^{h\times m}$, and $G=\partial L/\partial Y$. Derive $\partial L/\partial W_2$ and $\partial L/\partial W_1$ and give their shapes for $n=6$, $d=4$, $h=5$, $m=2$. Then evaluate them for $X=(1\ \ 2)$, $W_1=\begin{pmatrix}1&0&-1\\2&1&0\end{pmatrix}$, $W_2=\begin{pmatrix}1\\-1\\2\end{pmatrix}$ and $L=(Y-3)^2$.

<details markdown="1">
<summary>Solution</summary>

Let $H=XW_1$, so $Y=HW_2$. Theorem 6.28 for the layer with input $H$ gives $\partial L/\partial W_2=H^\top G$ ($h\times m$) and $\partial L/\partial H=GW_2^\top$ ($n\times h$). The theorem again, for $H=XW_1$, gives $\partial L/\partial W_1=X^\top(GW_2^\top)$ ($d\times h$). For $n=6$, $d=4$, $h=5$, $m=2$: $5\times2$ and $4\times5$.

Numerically: $H=XW_1=(5,\;2,\;-1)$, $Y=5-2-2=1$, $L=(1-3)^2=4$, and $G=2(Y-3)=-4$ (a $1\times1$ matrix). Then $\partial L/\partial W_2=H^\top G=\begin{pmatrix}-20\\-8\\4\end{pmatrix}$ and $\partial L/\partial W_1=X^\top GW_2^\top=-4\begin{pmatrix}1\\2\end{pmatrix}(1\ \ -1\ \ 2)=\begin{pmatrix}-4&4&-8\\-8&8&-16\end{pmatrix}$.

</details>

**D1 (find the error).** A student writes $\partial L/\partial X=W^\top G$ for $Y=XW$ with $n=3$, $d=2$, $m=4$. Use shapes to show that it is wrong and give the right expression.

<details markdown="1">
<summary>Solution</summary>

$W^\top$ is $4\times2$ and $G$ is $3\times4$, so $W^\top G$ is not even defined (the inner sizes $2$ and $3$ differ). The gradient must be $3\times2$ like $X$. The right expression is $GW^\top$: $(3\times4)(4\times2)=3\times2$. When all the sizes are equal the wrong expression can be multiplied out but gives wrong values in general, so also test one entry: $\partial L/\partial X_{ij}=\sum_kG_{ik}W_{jk}$.

</details>

**E1 (transfer: a bias).** A layer $Y=XW+\mathbf 1b^\top$ with $n=3$ has upstream gradient $G=\begin{pmatrix}1&-2\\0&3\\2&1\end{pmatrix}$. Find $\partial L/\partial b$. Then show that appending a column of ones to $X$ and a row $b^\top$ to $W$ gives the same layer, and say where $\partial L/\partial b$ appears in the new weight gradient.

<details markdown="1">
<summary>Solution</summary>

By Proposition 6.30, $\partial L/\partial b=G^\top\mathbf 1=(1+0+2,\;-2+3+1)^\top=(3,2)^\top$. With $\tilde X=(X\ \ \mathbf 1)$ and $\tilde W=\begin{pmatrix}W\\b^\top\end{pmatrix}$, $\tilde X\tilde W=XW+\mathbf 1b^\top$. The weight gradient is $\tilde X^\top G=\begin{pmatrix}X^\top G\\\mathbf 1^\top G\end{pmatrix}$, and its last row is $\mathbf 1^\top G=(G^\top\mathbf 1)^\top$, the bias gradient. A bias is a weight on a constant input of $1$.

</details>

## Common mistakes

- **Writing the products in the wrong order.** $X^\top G$ versus $GX^\top$. Check the shape of the result against the shape of the quantity you are differentiating.
- **Forgetting the mask of the ReLU.** The adjoint $\bar A$ passes to $\bar H$ only where $H>0$. Without the mask, units that were off will wrongly receive gradient.
- **Dropping or doubling the factor $2$ from a squared loss.** It belongs in $G=\partial L/\partial Y$. With $L=\tfrac12\lVert Y-T\rVert_F^2$ there is no $2$; without the $\tfrac12$ there is.
- **Forgetting to sum a bias over the batch.** The bias gradient is the sum of the rows of $G$, not one row.
- **Reusing forward values that were overwritten.** $\bar W=X^\top G$ needs the original $X$, not a later value. Keep what the backward pass needs.

## Why it matters

Training a network is this computation repeated layer by layer: each layer receives $G$, returns $\partial L/\partial W$ for the update and $\partial L/\partial X$ for the layer before (Train). The backward pass of a linear layer is two matrix products of the same size as the forward product, so for such layers a training step costs about three times as many multiplications as a forward pass, a figure that hardware planning uses (HW, Train). The check against the least-squares gradient shows that familiar linear algebra sits inside every layer (Train).

## Self-test

1. For $Y=XW$ with $X\in\mathbb{R}^{n\times d}$ and $W\in\mathbb{R}^{d\times m}$, state $\partial L/\partial W$ and $\partial L/\partial X$.
2. Which forward quantity does $\partial L/\partial W$ need, and which does $\partial L/\partial X$ need?
3. How is the bias gradient computed from $G$?
4. For $m=1$ and $L=\lVert Xw-y\rVert^2$, what is $\partial L/\partial w$?
5. A ReLU unit has $H<0$ for every example in a batch. What are the gradients of its weights on that batch?

<details markdown="1">
<summary>Answers</summary>

1. $\partial L/\partial W=X^\top G$ and $\partial L/\partial X=GW^\top$.
2. $\partial L/\partial W$ needs $X$; $\partial L/\partial X$ needs $W$.
3. Sum the rows of $G$: $G^\top\mathbf 1$.
4. $2X^\top(Xw-y)$.
5. Zero, both for the incoming weights (the mask blocks the adjoint) and for the outgoing weights (the unit's output is $0$ for every example).

</details>

## Teacher's notes

<details markdown="1">
<summary>Teacher's notes</summary>

**Emphasise.** The two formulas are derived, not memorised, and the shapes help you recall them. The connection to Week 5 closes a loop: students have met $2A^\top(Ax-b)$ before and now see it come out of a layer.

**Board plan (about 25 minutes).** Write $Y_{ik}=\sum_jX_{ij}W_{jk}$ and derive $\partial L/\partial W_{jk}$ by entries first, because it is concrete. Then do the inner-product proof of Theorem 6.28 in two lines. Draw Figure 6.5 and fill the backward row from right to left on the numerical example.

**Ask.** "Which of $X$ and $W$ does each gradient need?" "What would the shape of $\partial L/\partial X$ be if you wrote $W^\top G$?" "Where did the $2$ go?"

**Spot the misconception.** A student who gets the right shapes but wrong numbers has usually mishandled $G$ for the loss. Ask them to write $G$ separately and check one entry of the final answer by entries (section 2).

**If time is short.** Do A2, B1 and D1, and the Week 5 connection. The two-layer example can be shown on the board rather than done by every student. C1 can be left for the following day.

</details>

## Go further

- Derive the backward pass of $Y=XW$ when the loss is the mean over the $n$ examples of a per-example loss, so that $G$ carries a factor $1/n$. What changes in $\partial L/\partial b$?
- Replace the ReLU in the two-layer network by $\tanh$ and write the backward formula for $\bar H$ in terms of $A$, using $\tanh'=1-\tanh^2$.
- Show that $\partial L/\partial W=\sum_ix_i\,g_i^\top$, where $x_i^\top$ and $g_i^\top$ are row $i$ of $X$ and of $G$, and connect it with the rank-one gradient of Day 2.
