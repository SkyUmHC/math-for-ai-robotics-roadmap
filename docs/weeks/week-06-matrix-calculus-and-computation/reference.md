# Week 6 reference sheet

This sheet collects the notation, definitions, results and formulas of Week 6 in one place, with the numbering used in the day pages. It adds no new mathematics: every item is taught in the lesson named next to it, and proved there.

## Notation

| Symbol | Meaning | First used |
|---|---|---|
| $J_f(a)$, $J$ | Jacobian, $m\times n$ for $f:\mathbb{R}^n\to\mathbb{R}^m$ | Day 1 |
| $\nabla f(a)$ | Gradient of a scalar function, a column | Day 1 |
| $h$, $E(h)$ | A small step in the input and the error of the linear approximation | Day 1 |
| $e_k$, $e_j$ | A standard basis vector | Day 1 |
| $\delta$ | The step of a central difference (on Day 5, $\delta_{ij}$ is $1$ if $i=j$ and $0$ otherwise) | Day 1 |
| $\lVert A\rVert_2$ | Spectral norm | Day 1 |
| $\operatorname{diag}(v)$ | Diagonal matrix with the entries of $v$ | Day 1 |
| $\operatorname{tr}M$, $\langle A,B\rangle$, $\lVert A\rVert_F$ | Trace, Frobenius inner product and Frobenius norm | Day 2 |
| $\nabla_Wf$ | Gradient with respect to a matrix, the shape of $W$ | Day 2 |
| $dW$, $E_{ij}$ | A small change of $W$; the matrix with a single $1$ in position $(i,j)$ | Day 2 |
| $s_k$, $\varphi_k$, $p$, $N$ | Nodes, rules, number of inputs and number of nodes of a graph | Day 3 |
| $\bar s$ | Adjoint of the node $s$: the derivative of the output with respect to it | Day 3 |
| $\sigma(z)$, $\operatorname{relu}(z)$ | Logistic function and rectified linear unit | Day 3 |
| $X$, $W$, $Y=XW$ | Batch of inputs ($n\times d$), weights ($d\times m$), outputs ($n\times m$) | Day 4 |
| $\ell$, $L$ | Loss as a function of the outputs; the value of the loss | Day 4 |
| $G=\nabla_Y\ell(Y)$ | Upstream gradient, the shape of $Y$ (in Theorem 6.13, $G$ is any candidate gradient) | Day 4 |
| $H$, $A$, $[H>0]$, $\odot$ | Hidden values, their ReLU, the mask of positive entries, entrywise product | Day 4 |
| $b$, $\mathbf 1$ | Bias vector; vector of ones | Day 4 |
| $p=\operatorname{softmax}(x)$, $\operatorname{lse}(x)$ | Softmax and log-sum-exp (here $p$ is not the number of inputs of a graph) | Day 5 |
| $m$, $d$, $m_j$, $d_j$ | Maximum and shifted sum, also after $j$ entries | Day 5 |
| $S$, $Z$, $q$, $\hat r$ | Scale, zero-point, stored integer and dequantized value | Day 5 |
| $q_{\min}$, $q_{\max}$ | Smallest and largest allowed integers | Day 5 |
| $g_{\text{ST}}$ | Straight-through estimator of a derivative | Day 5 |

**Two letters change their meaning.** On Day 4, $d$ is the input width of a layer and $m$ the output width. On Day 5, $d$ is the shifted sum $\sum_je^{x_j-m}$ and $m$ is the maximum. $S$ is used only for the quantizer scale.

## Definitions

- **Definition 6.1 (Derivative of a vector function; Jacobian)**, Day 1: $U\subseteq\mathbb{R}^n$ open, $f:U\to\mathbb{R}^m$, $a\in U$, all partial derivatives existing at $a$; $\bigl(J_f(a)\bigr)_{ij}=\partial f_i/\partial x_j(a)$. $f$ is differentiable at $a$ if $E(h)=f(a+h)-f(a)-J_f(a)h$ satisfies $\lVert E(h)\rVert/\lVert h\rVert\to0$.
- **Definition 6.3 (Gradient as a column)**, Day 1: for scalar $f$, $\nabla f(a)=J_f(a)^\top$.
- **Definition 6.9 (Trace and Frobenius inner product)**, Day 2: $\operatorname{tr}M=\sum_iM_{ii}$ for square $M$; for $A,B\in\mathbb{R}^{m\times n}$, $\langle A,B\rangle=\sum_{ij}A_{ij}B_{ij}$ and $\lVert A\rVert_F=\sqrt{\langle A,A\rangle}$.
- **Definition 6.12 (Gradient with respect to a matrix)**, Day 2: $U\subseteq\mathbb{R}^{m\times n}$ open; $\nabla_Wf$ is the $m\times n$ matrix of the partial derivatives, and $f$ is differentiable at $W$ if $f(W+dW)=f(W)+\langle\nabla_Wf,dW\rangle+E(dW)$ with $\lvert E(dW)\rvert/\lVert dW\rVert_F\to0$.
- **Definition 6.18 (Computational graph)**, Day 3: nodes $s_1,\dots,s_N$, the first $p$ the inputs, each later node computed by a rule from earlier nodes (its parents); the last node is the output.
- **Definition 6.19 (Adjoint)**, Day 3: the derivative of the output with respect to the value of a node, when every later node is recomputed; for an input it is the ordinary partial derivative.
- **Definition 6.22 (Logistic function and ReLU)**, Day 3: $\sigma(z)=1/(1+e^{-z})$ and $\operatorname{relu}(z)=\max(0,z)$, applied entry by entry to vectors and matrices.
- **Definition 6.27 (Linear layer and upstream gradient)**, Day 4: $Y=XW$ with $X\in\mathbb{R}^{n\times d}$ (one example per row) and $W\in\mathbb{R}^{d\times m}$; if $L=\ell(Y)$ is a scalar loss, $G=\nabla_Y\ell(Y)\in\mathbb{R}^{n\times m}$.
- **Definition 6.33 (Softmax and log-sum-exp)**, Day 5: $p_i=e^{x_i}/\sum_je^{x_j}$ and $\operatorname{lse}(x)=\ln\sum_je^{x_j}$.
- **Definition 6.38 (Streaming summary)**, Day 5: after $j$ entries, $m_j=\max(x_1,\dots,x_j)$ and $d_j=\sum_{i\le j}e^{x_i-m_j}$, with $m_0=-\infty$, $d_0=0$ and $e^{-\infty}$ read as $0$.
- **Definition 6.41 (Affine quantizer)**, Day 5: scale $S>0$, integer zero-point $Z$, allowed integers from $q_{\min}$ to $q_{\max}$; $q$ is $\operatorname{round}(r/S)+Z$ clipped to that range and $\hat r=S(q-Z)$.
- **Definition 6.43 (Straight-through estimator)**, Day 5: for $y=S\operatorname{round}(w/S)$ and a loss $L$ differentiable at $y$, $g_{\text{ST}}(w)=L'(y)$.

## Results

- **Proposition 6.2 (The linear part is the derivative)**, Day 1. $U$ open, $a\in U$, $M$ an $m\times n$ matrix with $f(a+h)=f(a)+Mh+E(h)$ and $\lVert E(h)\rVert/\lVert h\rVert\to0$: $f$ is differentiable at $a$ and $J_f(a)=M$. *Use:* expand and read off.
- **Proposition 6.4 (Derivatives of affine functions)**, Day 1. $\nabla(a^\top x+c)=a$ and $J(Ax+b)=A$ at every $x$. *Use:* the basic rules.
- **Theorem 6.5 (Gradient of a quadratic form)**, Day 1. Any real $n\times n$ matrix $A$: $x^\top Ax$ is differentiable everywhere with $\nabla(x^\top Ax)=(A+A^\top)x$. *Use:* quadratic losses.
- **Corollary 6.6 (When $2Ax$ is right)**, Day 1. $\nabla(x^\top Ax)=2Ax$ for every $x$ exactly when $A=A^\top$. *Use:* a warning.
- **Proposition 6.7 (Error of the central difference)**, Day 1. $\varphi(t)=f(x+te_k)$ three times continuously differentiable on an open interval containing $[-\delta,\delta]$, $\delta>0$, $\lvert\varphi'''\rvert\le M$ there: the central difference differs from $\varphi'(0)$ by at most $M\delta^2/6$, and is exact for polynomials of degree at most two. *Use:* checking derivatives.
- **Proposition 6.8 (Jacobian of an elementwise map)**, Day 1. $\phi$ differentiable at $u_1,\dots,u_n$: $J=\operatorname{diag}\bigl(\phi'(u_1),\dots,\phi'(u_n)\bigr)$. *Use:* activations.
- **Proposition 6.10 (Trace identities)**, Day 2. $\langle A,B\rangle=\operatorname{tr}(A^\top B)$; $\operatorname{tr}(M^\top)=\operatorname{tr}M$; $\operatorname{tr}(PQ)=\operatorname{tr}(QP)$ for $P$ of size $m\times n$ and $Q$ of size $n\times m$. *Use:* move factors inside an inner product.
- **Lemma 6.11 (Size of a product)**, Day 2. $A\in\mathbb{R}^{m\times p}$, $B\in\mathbb{R}^{p\times n}$: $\lVert AB\rVert_F\le\lVert A\rVert_F\lVert B\rVert_F$. *Use:* show that a remainder is small.
- **Theorem 6.13 (Reading off the gradient)**, Day 2. $U\subseteq\mathbb{R}^{m\times n}$ open, $f(W+dW)=f(W)+\langle G,dW\rangle+E(dW)$ with $\lvert E(dW)\rvert/\lVert dW\rVert_F\to0$: $f$ is differentiable at $W$ and $\nabla_Wf=G$. *Use:* the method of the week.
- **Proposition 6.14 (Gradient of a bilinear form)**, Day 2. $u\in\mathbb{R}^m$, $v\in\mathbb{R}^n$: $\nabla_W(u^\top Wv)=uv^\top$.
- **Proposition 6.15 (Gradient of a squared error)**, Day 2. $\nabla_W\lVert Wx-y\rVert^2=2(Wx-y)x^\top$, of rank at most one.
- **Proposition 6.16 (Gradient of a squared distance)**, Day 2. $C,W$ of the same size: $\nabla_W\lVert W-C\rVert_F^2=2(W-C)$.
- **Proposition 6.17 (Gradient of a trace)**, Day 2. $A\in\mathbb{R}^{n\times m}$, $W\in\mathbb{R}^{m\times n}$: $\nabla_W\operatorname{tr}(AW)=A^\top$.
- **Theorem 6.20 (Correctness of the reverse pass)**, Day 3. Every rule defined on an open set containing the forward values of its parents and differentiable there: $\bar s_N=1$ and $\bar s_j=\sum\bar s_c\,\partial\varphi_c/\partial s_j$ over the children $c$ of $j$; an empty sum is $0$.
- **Corollary 6.21 (One backward sweep)**, Day 3. Same hypotheses: visiting the nodes in the order $N,\dots,1$ gives the derivative with respect to every input, using each arrow once.
- **Proposition 6.23 (Derivatives of the logistic function and the ReLU)**, Day 3. $\sigma'=\sigma(1-\sigma)$; $\operatorname{relu}'$ is $1$ for $z>0$ and $0$ for $z<0$, and the ReLU is not differentiable at $0$.
- **Proposition 6.24 (Adjoint rules for common nodes)**, Day 3. A sum sends $\bar c$ to both parents; a product $c=ab$ of two different nodes sends $\bar c\,b$ to $a$ and $\bar c\,a$ to $b$; a function $c=\phi(a)$, differentiable at $a$, sends $\bar c\,\phi'(a)$.
- **Proposition 6.25 (Vector-Jacobian product)**, Day 3. $g$ differentiable at $x$, $\ell$ differentiable at $g(x)$, $\bar y=\nabla\ell(g(x))$: $\bar x=J_g(x)^\top\bar y$; for an elementwise map $\bar x_i=\bar y_i\,\phi'(x_i)$.
- **Proposition 6.26 (Cost of the two orders)**, Day 3. $J_1,\dots,J_K$ of size $n\times n$ and $r$ a $1\times n$ row: from the left, $rJ_K\cdots J_1$ costs $Kn^2$ multiplications; forming the matrix product first costs $(K-1)n^3+n^2$.
- **Theorem 6.28 (Backward pass of a linear layer)**, Day 4. $\ell$ differentiable at $Y=XW$, $L=\ell(XW)$: $\partial L/\partial W=X^\top G$ and $\partial L/\partial X=GW^\top$.
- **Proposition 6.29 (Cost of the backward pass)**, Day 4. With the schoolbook product, $XW$, $X^\top G$ and $GW^\top$ each cost $ndm$ multiplications.
- **Proposition 6.30 (Bias gradient)**, Day 4. $Y=XW+\mathbf 1b^\top$, $\ell$ differentiable at $Y$: $\partial L/\partial b=G^\top\mathbf 1$, the column sums of $G$; the other two formulas are unchanged.
- **Proposition 6.31 (Backward pass of a two-layer network)**, Day 4. $H=XW_1$, $A=\operatorname{relu}(H)$, $Y=AW_2$, $L=\tfrac12\lVert Y-T\rVert_F^2$, no entry of $H$ zero: $\bar Y=Y-T$, $\bar W_2=A^\top\bar Y$, $\bar A=\bar YW_2^\top$, $\bar H=\bar A\odot[H>0]$, $\bar W_1=X^\top\bar H$, $\bar X=\bar HW_1^\top$.
- **Corollary 6.32 (A linear layer with squared loss is least squares)**, Day 4. $m=1$, $L=\lVert Xw-y\rVert^2$: $\partial L/\partial w=2X^\top(Xw-y)$, zero exactly when $X^\top Xw=X^\top y$.
- **Proposition 6.34 (Shift invariance)**, Day 5. $\operatorname{softmax}(x+c\mathbf 1)=\operatorname{softmax}(x)$, $\operatorname{lse}(x+c\mathbf 1)=\operatorname{lse}(x)+c$, and two softmaxes are equal exactly when the inputs differ by a multiple of $\mathbf 1$.
- **Proposition 6.35 (Where the exponential overflows)**, Day 5. $x_{\max}$ the largest finite number of a format: the exact value $e^x$ exceeds $x_{\max}$ exactly when $x>\ln x_{\max}$.
- **Theorem 6.36 (Shifting by the maximum)**, Day 5. $m=\max_ix_i$, $d=\sum_je^{x_j-m}$: $\operatorname{softmax}(x)_i=e^{x_i-m}/d$, $\operatorname{lse}(x)=m+\ln d$, $1\le d\le n$ and $\max x\le\operatorname{lse}(x)\le\max x+\ln n$.
- **Theorem 6.37 (Derivatives of lse and softmax)**, Day 5. $\nabla\operatorname{lse}(x)=p$ and $J_{\operatorname{softmax}}(x)=\operatorname{diag}(p)-pp^\top$, symmetric with zero row sums.
- **Theorem 6.39 (Streaming update)**, Day 5. $m_j=\max(m_{j-1},x_j)$ and $d_j=d_{j-1}e^{m_{j-1}-m_j}+e^{x_j-m_j}$; at the end $\operatorname{softmax}(x)_i=e^{x_i-m_n}/d_n$ and $\operatorname{lse}(x)=m_n+\ln d_n$.
- **Proposition 6.40 (Merging two blocks)**, Day 5. Summaries $(m_A,d_A)$, $(m_B,d_B)$: together $m=\max(m_A,m_B)$ and $d=d_Ae^{m_A-m}+d_Be^{m_B-m}$.
- **Theorem 6.42 (Rounding error of the affine quantizer)**, Day 5, in exact arithmetic. Without clipping, $\lvert r-\hat r\rvert\le S/2$; the bound holds exactly for $r$ in $\bigl[S(q_{\min}-Z-\tfrac12),\;S(q_{\max}-Z+\tfrac12)\bigr]$.
- **Proposition 6.44 (The straight-through estimator is not the derivative)**, Day 5. $F(w)=L\bigl(S\operatorname{round}(w/S)\bigr)$: $F'(w)=0$ wherever $w/S$ is not halfway between two integers.

## Formulas and identities

**Linear approximation.**
$$f(a+h)\approx f(a)+J_f(a)\,h,\qquad f(a+h)\approx f(a)+\nabla f(a)^\top h,\qquad f(W+dW)\approx f(W)+\langle\nabla_Wf,dW\rangle.$$

**Vector derivatives.**
$$\nabla(a^\top x)=a,\qquad J(Ax+b)=A,\qquad\nabla(x^\top Ax)=(A+A^\top)x,\qquad J_{f\circ g}(x)=J_f(g(x))\,J_g(x).$$

**Matrix derivatives.**
$$\nabla_W(u^\top Wv)=uv^\top,\quad\nabla_W\lVert Wx-y\rVert^2=2(Wx-y)x^\top,\quad\nabla_W\lVert W-C\rVert_F^2=2(W-C),\quad\nabla_W\operatorname{tr}(AW)=A^\top.$$

**Central difference.**
$$\frac{\partial f}{\partial x_k}(x)\approx\frac{f(x+\delta e_k)-f(x-\delta e_k)}{2\delta}.$$

**Reverse pass.**
$$\bar f=1,\qquad\bar s=\sum_{c\ \text{a child of}\ s}\bar c\,\frac{\partial c}{\partial s},\qquad\bar x=J_g(x)^\top\bar y.$$

**Linear layer.**
$$\frac{\partial L}{\partial W}=X^\top G,\qquad\frac{\partial L}{\partial X}=GW^\top,\qquad\frac{\partial L}{\partial b}=G^\top\mathbf 1.$$

**Softmax and log-sum-exp.**
$$p_i=\frac{e^{x_i-m}}{\sum_je^{x_j-m}},\qquad\operatorname{lse}(x)=m+\ln\sum_je^{x_j-m},\qquad m=\max_ix_i,\qquad\ln p_i=x_i-\operatorname{lse}(x).$$
In double precision $e^x$ overflows above $x\approx709.78$, in single precision above $88.72$ and in half precision above $11.09$.

**Quantization.**
$$q=\operatorname{round}(r/S)+Z,\qquad\hat r=S(q-Z),\qquad\lvert r-\hat r\rvert\le\frac S2\ \text{ without clipping},\qquad S=\frac{\beta-\alpha}{2^b-1}\ \text{ for a range }[\alpha,\beta]\text{ in }b\text{ bits}.$$

## Common pitfalls

- **Wrong:** "the Jacobian of $f:\mathbb{R}^n\to\mathbb{R}^m$ is $n\times m$." **Right:** it is $m\times n$, so that $Jh$ is defined (Definition 6.1).
- **Wrong:** "$\nabla(x^\top Ax)=2Ax$." **Right:** it is $(A+A^\top)x$, equal to $2Ax$ for every $x$ only for symmetric $A$ (Theorem 6.5, Corollary 6.6).
- **Wrong:** "a central difference is more accurate the smaller the step." **Right:** below a certain size rounding error dominates; near arguments of size $1$, steps around $10^{-6}$ work well in double precision (Day 1, section 6).
- **Wrong:** "$\nabla_W\lVert Wx-y\rVert^2=2x(Wx-y)^\top$." **Right:** it is $2(Wx-y)x^\top$, which has the shape of $W$ (Proposition 6.15).
- **Wrong:** "if $df=\operatorname{tr}(M\,dW)$ then $\nabla_Wf=M$." **Right:** $\nabla_Wf=M^\top$, because $\langle G,dW\rangle=\operatorname{tr}(G^\top dW)$ (Proposition 6.10).
- **Wrong:** "the adjoint of a node used twice is the contribution of the last use." **Right:** the contributions of all uses are added (Theorem 6.20).
- **Wrong:** "for $c=ab$, $\bar a=\bar c\,a$." **Right:** $\bar a=\bar c\,b$: each parent gets the other factor (Proposition 6.24).
- **Wrong:** "$\partial L/\partial X=W^\top G$." **Right:** $\partial L/\partial X=GW^\top$, of size $n\times d$ (Theorem 6.28).
- **Wrong:** "the bias gradient is one row of $G$." **Right:** it is the sum of all rows (Proposition 6.30).
- **Wrong:** "any shift makes the softmax safe." **Right:** every shift gives the same exact value, but only the maximum keeps all exponents at most $0$ (Theorem 6.36).
- **Wrong:** "$\operatorname{lse}(x)=\ln\sum_je^{x_j-m}$." **Right:** $\operatorname{lse}(x)=m+\ln\sum_je^{x_j-m}$; a result below $\max x$ is impossible.
- **Wrong:** "when the maximum grows, just add the new term to $d$." **Right:** first multiply the old sum by $e^{m_{\text{old}}-m_{\text{new}}}$ (Theorem 6.39).
- **Wrong:** "the quantization error is always at most $S/2$." **Right:** only when nothing is clipped (Theorem 6.42).
- **Wrong:** "the derivative of $S\operatorname{round}(w/S)$ is $1$." **Right:** it is $0$ wherever it exists; the straight-through estimator replaces it by $1$ on purpose and is biased (Proposition 6.44).
