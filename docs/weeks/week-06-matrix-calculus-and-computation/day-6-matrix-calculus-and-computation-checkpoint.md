# Day 6: Matrix Calculus and Computation Checkpoint

**Purpose.** Show, on paper and without notes, that you can differentiate a quadratic form, run a reverse pass on a small graph, compute a log-sum-exp that cannot overflow, and quantize a number and state its error. Week 10 uses the softmax and the log-sum-exp again, and Week 11 starts from the gradients of this week, so a gap found today is cheapest to repair today.

**Rules.** Closed notes and no new video. Work the four parts of the Task in about 60 minutes, then mark yourself against the scheme below (or have a teacher do it) in about 15 minutes. Show every step: a correct number with no working earns at most half the marks. Before you move on, run the check that belongs to each part (does a finite difference agree, have you followed every arrow out of each node, does the log-sum-exp lie between $\max x$ and $\max x+\ln n$, is the error at most $S/2$). The bridge problem and the cumulative review are done afterwards, with notes allowed.

**You need.** Everything from Days 1 to 5 of this week. For the bridge problem and the review: Week 1 (exponentials and logarithms), Week 2 (matrix products, operation counts and rank), Week 3 (least squares), Week 4 (Taylor remainder, floating point and rounding) and Week 5 (the gradient, the Jacobian and the Hessian).

## The week on one page

Copy this onto a card.

**Jacobian and gradient.** For $f:\mathbb{R}^n\to\mathbb{R}^m$ the Jacobian $J$ is $m\times n$, with $f(x+h)\approx f(x)+Jh$. The gradient of a scalar function is a column, the transpose of its $1\times n$ Jacobian. To find a derivative, expand, keep the part that is linear in the step and read off what multiplies it.

**Vector rules.** $\nabla(a^\top x)=a$, $J(Ax+b)=A$, $\nabla(x^\top Ax)=(A+A^\top)x$, which is $2Ax$ only for symmetric $A$. An elementwise map has a diagonal Jacobian.

**Finite differences.** $\bigl(f(x+\delta e_k)-f(x-\delta e_k)\bigr)/(2\delta)$ estimates $\partial f/\partial x_k$ with an error of order $\delta^2$. It is exact for a quadratic, apart from rounding.

**Matrix gradients.** $\langle A,B\rangle=\operatorname{tr}(A^\top B)=\sum_{ij}A_{ij}B_{ij}$. The gradient $\nabla_Wf$ has the shape of $W$ and satisfies $f(W+dW)\approx f(W)+\langle\nabla_Wf,dW\rangle$. Examples: $\nabla_W(u^\top Wv)=uv^\top$, $\nabla_W\lVert Wx-y\rVert^2=2(Wx-y)x^\top$, $\nabla_W\lVert W-C\rVert_F^2=2(W-C)$, $\nabla_W\operatorname{tr}(AW)=A^\top$.

**Reverse pass.** Compute and store every value forwards. Set $\bar f=1$. Going backwards, each node's adjoint is the sum over its children of (child's adjoint) times (local derivative). Each use of a value adds one term. For a scalar loss this order is much cheaper than the forward order.

**Linear layer.** $Y=XW$ with $G=\partial L/\partial Y$: $\partial L/\partial W=X^\top G$ and $\partial L/\partial X=GW^\top$. A bias gets the column sums of $G$. A ReLU passes the adjoint where its input is positive and blocks it where its input is negative. With squared loss and one output this is $2X^\top(Xw-y)$.

**Stable softmax.** With $m=\max_ix_i$ and $d=\sum_je^{x_j-m}$: $p_i=e^{x_i-m}/d$ and $\operatorname{lse}(x)=m+\ln d$, with $\max x\le\operatorname{lse}(x)\le\max x+\ln n$. Streaming: $d\leftarrow d\,e^{m_{\text{old}}-m_{\text{new}}}+e^{x-m_{\text{new}}}$. Also $\nabla\operatorname{lse}(x)=p$.

**Quantization.** $q=\operatorname{round}(r/S)+Z$, clipped to the allowed integers, and $\hat r=S(q-Z)$. Without clipping $\lvert r-\hat r\rvert\le S/2$. The rounding step has derivative $0$ wherever it has one; the straight-through estimator treats it as $1$. It is biased but useful.

**How the pieces connect.** Days 1 and 2 say what a derivative is and what shape it has. Days 3 and 4 chain derivatives backwards through a computation. Day 5 keeps the same calculations safe on a machine with finite range and finite precision.

## Today's work

<!-- plan:start -->
Closed notes. No new video. Repair path: if (a) fails, redo Day 1; (b), Day 3; (c), Day 5; (d), Day 5; then retry a different problem of the same type.

**Task.** (a) Find $\nabla(x^\top Ax)$ for $A=\begin{pmatrix}2&1\\0&1\end{pmatrix}$ at $x=(1,2)^\top$. (b) For $f(x,y)=x^2y$ at $(2,3)$ run the reverse pass on $a=x^2$, $f=ay$ and give both partial derivatives. (c) Compute $\mathrm{lse}(1000,1000)$. (d) Quantize $r=0.37$ with $S=0.05$, $Z=10$ and give the dequantized value and the error.

**Check.** (a) $(A+A^\top)x=\begin{pmatrix}4&1\\1&2\end{pmatrix}\begin{pmatrix}1\\2\end{pmatrix}=(6,5)^\top$. (b) $\partial f/\partial y=a=4$ and $\partial f/\partial x=y\cdot2x=12$. (c) $1000+\ln2\approx1000.6931$. (d) $q=\mathrm{round}(7.4)+10=17$, $\hat r=0.35$, error $0.02\le0.025$.

**Keep:** Corrected answers, with the failed step named.

---
<!-- plan:end -->

## Marking scheme and worked solutions

The Task is worth $20$ marks. A part is **secure** if you earn at least three quarters of its marks. A final answer without working earns at most half of a part.

| Part | Marks | Where the marks are |
|---|---|---|
| (a) quadratic form | 4 | the matrix $A+A^\top$ (1), the gradient formula (1), the value as a column (1), a check by finite differences or by expanding (1) |
| (b) reverse pass | 8 | forward values (1), the seed and the two adjoints of the product node (2), $\partial f/\partial x$ through $a$ (2), $\partial f/\partial y$ stated as an answer (1), the graph with its arrows (1), a check by direct differentiation (1) |
| (c) log-sum-exp | 4 | the maximum and the shifted exponents (1), the sum of the shifted exponentials (1), the maximum added back (1), the check against the two bounds (1) |
| (d) quantization | 4 | $r/S$ and $q$ (1), $\hat r$ (1), the error (1), the comparison with $S/2$ (1) |

<details markdown="1">
<summary>Worked solution (a)</summary>

By Theorem 6.5, $\nabla(x^\top Ax)=(A+A^\top)x$. Here

$$A+A^\top=\begin{pmatrix}2&1\\0&1\end{pmatrix}+\begin{pmatrix}2&0\\1&1\end{pmatrix}=\begin{pmatrix}4&1\\1&2\end{pmatrix},\qquad\nabla f(1,2)=\begin{pmatrix}4&1\\1&2\end{pmatrix}\begin{pmatrix}1\\2\end{pmatrix}=\begin{pmatrix}6\\5\end{pmatrix}.$$

Check by expanding: $f=2x_1^2+x_1x_2+x_2^2$, so $\partial f/\partial x_1=4x_1+x_2=6$ and $\partial f/\partial x_2=x_1+2x_2=5$. A central difference with the large step $\tfrac12$ is exact for a quadratic: $f(1.5,2)-f(0.5,2)=11.5-5.5=6$ and $f(1,2.5)-f(1,1.5)=10.75-5.75=5$, each divided by $2\cdot\tfrac12=1$.

The matrix is not symmetric, so $2Ax=(8,4)^\top$ is wrong (Corollary 6.6).

</details>

<details markdown="1">
<summary>Worked solution (b)</summary>

The nodes are the inputs $x$ and $y$, then $a=x^2$ and $f=ay$. The arrows run from $x$ to $a$, from $a$ to $f$ and from $y$ to $f$.

Forward: $a=4$, $f=4\cdot3=12$.

Reverse: $\bar f=1$. The product node sends each parent the adjoint times the other parent: $\bar a=\bar f\,y=3$ and $\bar y=\bar f\,a=4$. Then $\bar x=\bar a\cdot2x=3\cdot4=12$.

So $\partial f/\partial x=12$ and $\partial f/\partial y=4$. Every node has one outgoing arrow, so no adjoint is a sum of two terms here.

Check: $f=x^2y$ has $\partial f/\partial x=2xy=12$ and $\partial f/\partial y=x^2=4$.

</details>

<details markdown="1">
<summary>Worked solution (c)</summary>

The maximum is $m=1000$, so the shifted vector is $(0,0)$ and $d=e^0+e^0=2$. By Theorem 6.36,

$$\operatorname{lse}(1000,1000)=1000+\ln2\approx1000.6931.$$

Check: $1000\le1000.6931\le1000+\ln2$. The upper bound is reached because the two entries are equal. The softmax is $(\tfrac12,\tfrac12)$.

The direct formula fails in double precision: $e^x$ overflows above $x\approx709.78$, so $e^{1000}$ is returned as infinity and so is the result.

</details>

<details markdown="1">
<summary>Worked solution (d)</summary>

$r/S=0.37/0.05=7.4$, which rounds to $7$. So $q=7+10=17$ and

$$\hat r=S\,(q-Z)=0.05\cdot7=0.35,\qquad\lvert r-\hat r\rvert=0.02.$$

The bound is $S/2=0.025$, and $0.02\le0.025$. The Task gives no limits for $q$, so nothing is clipped and Theorem 6.42 applies. With limits, check first that $17$ is an allowed integer; in $8$ bits unsigned, $0$ to $255$, it is.

</details>

## Repair paths

| Part | Day to redo | What to review |
|---|---|---|
| (a) quadratic form | Day 1 | The expansion of $f(x+h)$, the matrix $A+A^\top$ and the check by central differences |
| (b) reverse pass | Day 3 | The seed $\bar f=1$, the product rule for adjoints, the order of the pass and the count of outgoing arrows |
| (c) log-sum-exp | Day 5 | The shift by the maximum, adding it back and the bounds on the result |
| (d) quantization | Day 5 | The definition of the affine quantizer, the role of $Z$ and the bound $S/2$ |

After the repair, retry a different problem of the same type and mark it the same way. For example: (a) $A=\begin{pmatrix}1&3\\1&2\end{pmatrix}$ at $(2,1)^\top$; (b) $f(x,y)=xy^2$ at $(3,2)$ with $b=y^2$ and $f=xb$; (c) $\operatorname{lse}(500,500,500)$; (d) $r=-0.23$ with $S=0.05$ and $Z=10$.

<details markdown="1">
<summary>Answers to the retry problems</summary>

(a) $(8,12)^\top$. (b) $\partial f/\partial x=4$ and $\partial f/\partial y=12$. (c) $500+\ln3\approx501.0986$. (d) $q=5$, $\hat r=-0.25$, error $0.02$.

</details>

## Bridge problem

This problem needs Weeks 3, 4 and 5 as well as this week. Notes are allowed. Let

$$X=\begin{pmatrix}1&1\\1&2\\1&3\end{pmatrix},\qquad y=\begin{pmatrix}1\\2\\2\end{pmatrix},\qquad L(w)=\lVert Xw-y\rVert^2,\quad w\in\mathbb{R}^2.$$

1. Treat $Xw$ as a linear layer with one output. At $w=0$ find $L$, the upstream gradient $G$ and $\partial L/\partial w$. Compare with the Week 5 gradient.
2. Solve $\partial L/\partial w=0$ for $w^\star$. Check that the residual is perpendicular to both columns of $X$ (Week 3, Day 2) and find $L(w^\star)$.
3. Each weight is now stored with $S=0.25$ and $Z=0$. Find the stored weights $\hat w$. Without recomputing the loss from the data, find how much $L$ rises (Week 5, Day 3).
4. Now take $w=(0,400)^\top$ and read the three outputs $z=Xw$ as scores for a softmax. What does the naive formula give in double precision? Compute $\operatorname{softmax}(z)$ and $\operatorname{lse}(z)$ by shifting, and say which quantities are lost to underflow or rounding (Week 4, Day 5) and why that does no harm.
5. Find the gradient of $\operatorname{lse}(Xw)$ with respect to $w$ at $w=(0,400)^\top$.

<details markdown="1">
<summary>Solution</summary>

1. At $w=0$ the output is $0$, so $L=\lVert y\rVert^2=1+4+4=9$. The loss is $\lVert Y-y\rVert^2$ with $Y=Xw$, so $G=2(Y-y)=(-2,-4,-4)^\top$. By Theorem 6.28, $\partial L/\partial w=X^\top G=(-10,-22)^\top$. The Week 5 formula $2X^\top(Xw-y)=-2X^\top y=(-10,-22)^\top$ is the same (Corollary 6.32).
2. The normal equations are $X^\top Xw=X^\top y$ with $X^\top X=\begin{pmatrix}3&6\\6&14\end{pmatrix}$ and $X^\top y=(5,11)^\top$. They give $w^\star=\bigl(\tfrac23,\tfrac12\bigr)^\top$. The residual is $Xw^\star-y=\bigl(\tfrac16,-\tfrac13,\tfrac16\bigr)^\top$. Against the first column: $\tfrac16-\tfrac13+\tfrac16=0$. Against the second: $\tfrac16-\tfrac23+\tfrac12=0$. So $L(w^\star)=\tfrac1{36}+\tfrac4{36}+\tfrac1{36}=\tfrac16$.
3. $w^\star/S=\bigl(\tfrac83,2\bigr)$, which rounds to $(3,2)$, so $\hat w=(0.75,0.5)^\top$ and $\delta=\hat w-w^\star=\bigl(\tfrac1{12},0\bigr)^\top$. Both entries are within $S/2=0.125$. The expansion about a minimum is exact and has no linear term: $L(\hat w)=L(w^\star)+\lVert X\delta\rVert^2$. Here $X\delta=\tfrac1{12}(1,1,1)^\top$, so the rise is $\tfrac3{144}=\tfrac1{48}$ and $L(\hat w)=\tfrac16+\tfrac1{48}=\tfrac3{16}=0.1875$.
4. $z=(400,800,1200)^\top$. In double precision $e^{400}$ is finite, but $e^{800}$ and $e^{1200}$ overflow, so the sum is infinite. The naive formula returns $0$ for the first entry and nan (infinity divided by infinity) for the other two. Shift by $m=1200$: the exponents are $(-800,-400,0)$. Then $e^{-800}$ underflows to $0$, $e^{-400}\approx1.9\times10^{-174}$ is stored but is far below the unit roundoff $2^{-53}$, so $d=1+e^{-400}+e^{-800}$ is computed as $1$. So $p\approx(0,\;1.9\times10^{-174},\;1)$ and $\operatorname{lse}(z)=1200$. No harm is done: what was lost is negligible next to the term $1$. The true value of $\operatorname{lse}(z)$ exceeds $1200$ by about $1.9\times10^{-174}$, while neighbouring doubles near $1200$ are $2^{-42}\approx2.3\times10^{-13}$ apart.
5. $\nabla_z\operatorname{lse}=p$ (Theorem 6.37), and $z=Xw$ has Jacobian $X$. By the vector-Jacobian product (Proposition 6.25) the gradient is $X^\top p\approx(1,3)^\top$: the third row of $X$, because the third score takes almost all the weight.

</details>

## Cumulative review

Questions from Weeks 1 to 5. Work them with notes if you need to.

**R1 (Week 1, Day 1: Functions, Inverses, Exponentials, and Logarithms).** The logistic function is $\sigma(z)=1/(1+e^{-z})$. Find the inverse function, and the $z$ with $\sigma(z)=0.8$.

<details markdown="1">
<summary>Solution</summary>

Put $s=\sigma(z)$. Then $1+e^{-z}=1/s$, so $e^{-z}=(1-s)/s$ and $z=\ln\dfrac{s}{1-s}$, for $0 < s < 1$. At $s=0.8$: $z=\ln4\approx1.3863$.

</details>

**R2 (Week 2, Day 4: Matrix Multiplication and Operation Counts).** For $X$ of size $100\times50$, $W$ of size $50\times20$ and a vector $v$ with $20$ entries, count the multiplications in $(XW)v$ and in $X(Wv)$.

<details markdown="1">
<summary>Solution</summary>

$(XW)v$: $100\cdot50\cdot20=100\,000$ and then $100\cdot20=2000$, so $102\,000$. $X(Wv)$: $50\cdot20=1000$ and then $100\cdot50=5000$, so $6000$. Starting from the vector end is $17$ times cheaper. The reverse pass uses the same idea.

</details>

**R3 (Week 2, Day 5: Subspaces, Rank, and the Four Fundamental Subspaces).** Find the rank of $G=\begin{pmatrix}1&2\\2&4\\3&6\end{pmatrix}$, a basis of its column space and a basis of its null space. Write $G$ as an outer product.

<details markdown="1">
<summary>Solution</summary>

The second column is twice the first, so the rank is $1$. The column space has basis $(1,2,3)^\top$. $Gv=0$ means $v_1+2v_2=0$, so the null space has basis $(-2,1)^\top$. And $G=(1,2,3)^\top(1,2)$, a column times a row, like the gradient of one training example.

</details>

**R4 (Week 3, Day 2: Least Squares as Projection).** Find the number $c$ closest in the least-squares sense to the data $1,2,6$, using the normal equations, and check the residual.

<details markdown="1">
<summary>Solution</summary>

The matrix is the column $a=(1,1,1)^\top$ and $b=(1,2,6)^\top$. The normal equation $a^\top a\,c=a^\top b$ is $3c=9$, so $c=3$, the mean. The residual $b-ca=(-2,-1,3)^\top$ is perpendicular to $a$: its entries sum to $0$.

</details>

**R5 (Week 4, Day 3: Taylor Remainder and Error Bounds).** Bound the error of $e^x\approx1+x+\tfrac12x^2$ at $x=0.5$, and compare with the actual error. Use $e^{0.5}\approx1.648721$.

<details markdown="1">
<summary>Solution</summary>

The remainder is $e^t x^3/6$ for some $t$ between $0$ and $0.5$, so it is at most $e^{0.5}\cdot0.125/6\approx0.0343$. The estimate is $1.625$, so the actual error is $0.0237$, inside the bound.

</details>

**R6 (Week 4, Day 5: Floating Point, Rounding, and Cancellation).** Why does $\ln(1+e^{-40})$ come out as exactly $0$ in double precision, and how can you get an accurate value?

<details markdown="1">
<summary>Solution</summary>

$t=e^{-40}\approx4.25\times10^{-18}$ is smaller than the unit roundoff $2^{-53}\approx1.11\times10^{-16}$, so $1+t$ rounds to $1$ and the logarithm is $0$. The linear approximation $\ln(1+t)\approx t$ (Week 4, Day 1) has an error of about $t^2/2$, which is negligible here, so the value is $4.25\times10^{-18}$ to full accuracy.

</details>

**R7 (Week 5, Day 3: The Hessian, Second-Order Taylor, and Least Squares).** Classify the critical point of $f(x,y)=x^2+4xy+y^2$ at the origin.

<details markdown="1">
<summary>Solution</summary>

$H=\begin{pmatrix}2&4\\4&2\end{pmatrix}$, with eigenvalues $6$ and $-2$. They have opposite signs, so the origin is a saddle. Note that $H$ is the matrix $A+A^\top$ of Day 1 for $A=\begin{pmatrix}1&2\\2&1\end{pmatrix}$.

</details>

## Reflection

Write a few sentences for each.

1. Which of the four parts was slowest, and at which step did you first hesitate? Which check did you actually run?
2. Explain to someone who has not taken the course why the backward pass goes from the output to the inputs. Use no formula.
3. Name one place this week where a wrong method gives a right answer, and say how you would still catch it.

## Teacher's notes

<details markdown="1">
<summary>Teacher's notes</summary>

**Marking.** Mark against the scheme and record which parts are secure for each student. To pass, a student needs at least $15$ of the $20$ marks and no part below half. Mark the written steps, not only the answers: in (c) a student who believes that $\operatorname{lse}(x)=\max x+\ln n$ for every $x$ gets the right number, because the two entries are equal.

**Common failures.** In (a), writing $2Ax=(8,4)^\top$. In (b), stopping at $\bar a=3$ and reporting it as $\partial f/\partial x$, or passing the adjoint through a product without the other factor. In (c), answering $\ln2$ because the maximum was not added back. In (d), forgetting $Z$ and reporting $\hat r=Sq=0.85$, or comparing the error with $S$ instead of $S/2$.

**Bridge and review.** The bridge problem tests the two links of the week: the backward pass gives the Week 5 gradient, and Week 4 explains why the softmax is shifted. If more than a third of the class cannot do steps 1 and 2, go back over Day 4, section 8 before Week 7. Step 4 is worth doing aloud even if the class is short of time.

**If time is short.** Mark (a) to (d) in class and set the bridge problem and the review as homework.

</details>
