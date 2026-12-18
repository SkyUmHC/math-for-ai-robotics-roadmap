# Day 4: Matrix Multiplication and Operation Counts

**Today's question.** What does a matrix product do, how many arithmetic operations does it cost, and how can the order in which you group a product change that cost by a factor of hundreds?

**By the end of today you can:**

- multiply two matrices by entries, by columns, by rows and as a sum of outer products, and say which view helps when;
- count the operations of a matrix-vector product ($2mn$) and a matrix-matrix product ($2mnp$) from the shapes alone;
- prove that matrix multiplication is associative and show with numbers that it is not commutative;
- choose the cheaper grouping of a product of three factors and give the cost of both, including the attention reordering $(QK^\top)V=Q(K^\top V)$;
- multiply block matrices and say how a large layer is split across devices.

**You need.** The column picture of $Ax$ (Week 2, Day 2), elimination steps as matrices (Day 3), and double sums with their order of summation swapped (Week 1, Day 4).

## Study notes

### 1. What an operation is, and what a product costs

> **Definition 2.28 (Matrix product).** Let $A=(a_{ik})$ be $m\times n$ and $B=(b_{kj})$ be $n\times p$. Their product $AB$ is the $m\times p$ matrix with entries
>
> $$(AB)_{ij}=\sum_{k=1}^{n}a_{ik}b_{kj},\qquad 1\le i\le m,\ 1\le j\le p.$$
>
> The product is defined only when the inner sizes agree: the number of columns of $A$ equals the number of rows of $B$.

The result has the outer sizes $m\times p$. A vector $x\in\mathbb{R}^n$ is an $n\times1$ matrix, and then $AB$ with $B=x$ is the matrix-vector product of Definition 2.12.

To compare two ways of computing the same thing without running either, count operations. Count one **operation** for each addition, subtraction, multiplication or division of two real numbers. This is the convention of VMLS (W02R4), where an operation is called a *flop* (floating-point operation).

> **Proposition 2.29 (Operation counts of products).** Computed directly from the definitions:
>
> (a) a dot product of two vectors of length $n\ge1$ costs $2n-1$ operations;
>
> (b) $Ax$ with $A$ of size $m\times n$ costs $m(2n-1)$ operations, about $2mn$;
>
> (c) $AB$ with $A$ of size $m\times n$ and $B$ of size $n\times p$ costs $mp(2n-1)$ operations, about $2mnp$.

*Proof.* (a) There are $n$ products $u_iv_i$ and $n-1$ additions to combine them. (b) $Ax$ has $m$ entries, each one a dot product of length $n$ (Proposition 2.13(a)). (c) $AB$ has $mp$ entries, each a dot product of length $n$. $\square$

The approximations drop the lower-order term: $2mnp-mp$ is close to $2mnp$ when $n$ is large. For a $30\times40$ matrix the exact count of $Ax$ is $30\cdot79=2370$ and the rule gives $2400$. For $A$ of size $30\times40$ and $B$ of size $40\times10$ the rule gives $2\cdot30\cdot40\cdot10=24{,}000$ (exact: $300\cdot79=23{,}700$). The cost of a product is about twice the product of the three sizes, and with $p=1$ rule (c) becomes rule (b).

### 2. Four ways to see $AB$

The single formula of Definition 2.28 can be organised in four ways.

> **Proposition 2.30 (Four views of the matrix product).** Let $A$ be $m\times n$ with columns $a_1,\dots,a_n$ and rows $\alpha_1^\top,\dots,\alpha_m^\top$, and let $B$ be $n\times p$ with columns $b_1,\dots,b_p$ and rows $\beta_1^\top,\dots,\beta_n^\top$. Then:
>
> (a) entry by entry, $(AB)_{ij}=\alpha_i\cdot b_j$;
>
> (b) by columns, column $j$ of $AB$ is $Ab_j$;
>
> (c) by rows, row $i$ of $AB$ is $\alpha_i^\top B=\sum_k a_{ik}\beta_k^\top$, a combination of the rows of $B$;
>
> (d) by outer products, $AB=\sum_{k=1}^{n}a_k\beta_k^\top$.

Here the **outer product** of a column $u\in\mathbb{R}^m$ and a row $v^\top$ with $v\in\mathbb{R}^n$ is the $m\times n$ matrix $uv^\top$ with entries $u_iv_j$.

*Proof.* Each statement is the definition $(AB)_{ij}=\sum_ka_{ik}b_{kj}$ read differently. (a) The sum is row $i$ of $A$ dotted with column $j$ of $B$. (b) Entry $i$ of $Ab_j$ is $\sum_ka_{ik}b_{kj}$. (c) Entry $j$ of $\sum_ka_{ik}\beta_k^\top$ is $\sum_ka_{ik}b_{kj}$. (d) The $(i,j)$ entry of $a_k\beta_k^\top$ is $a_{ik}b_{kj}$, and summing over $k$ gives the definition. $\square$

Take
$$A=\begin{pmatrix}1&2\\3&4\end{pmatrix},\qquad B=\begin{pmatrix}0&1\\5&2\end{pmatrix}.$$
The four views compute $AB$ as follows.

1. **Entry by entry.** $(AB)_{11}=1\cdot0+2\cdot5=10$, $(AB)_{12}=1+4=5$, $(AB)_{21}=0+20=20$, $(AB)_{22}=3+8=11$.
2. **By columns.** Each column of $AB$ is a matrix-vector product: $A\binom{0}{5}=\binom{10}{20}$ and $A\binom{1}{2}=\binom{5}{11}$.
3. **By rows.** Row $i$ of $AB$ is row $i$ of $A$ times $B$. This is why Day 3's $E_{21}A$ subtracts rows: row 2 of $E_{21}$, which is $(-2,1,0)$, gives the weights of a combination of the rows of $A$ (Proposition 2.22).
4. **As a sum of outer products.** (Column $1$ of $A$)(row $1$ of $B$) plus (column $2$ of $A$)(row $2$ of $B$):
$$\begin{pmatrix}1\\3\end{pmatrix}\begin{pmatrix}0&1\end{pmatrix}+\begin{pmatrix}2\\4\end{pmatrix}\begin{pmatrix}5&2\end{pmatrix}=\begin{pmatrix}0&1\\0&3\end{pmatrix}+\begin{pmatrix}10&4\\20&8\end{pmatrix}=\begin{pmatrix}10&5\\20&11\end{pmatrix}.$$

The four views give the same matrix; use whichever fits the question. Entry by entry is for computing. The column view says every column of $AB$ lies in the span of the columns of $A$. The outer-product view builds a matrix from rank-one pieces (a rank-one matrix has every column a multiple of one vector; see Day 5), and Week 3 uses it for projections and for the SVD. A matrix $uv^\top$ applied to $x$ is $u\,(v^\top x)$: a dot product, then a scaling. That costs about $2n+m$ operations, not $2mn$.

### 3. Two rules for products

> **Theorem 2.31 (Associativity; failure of commutativity).** Let $A$ be $m\times n$, $B$ be $n\times p$ and $C$ be $p\times q$. Then
>
> $$(AB)C=A(BC).$$
>
> Matrix multiplication is not commutative: there are square matrices with $AB\neq BA$.

*Proof.* The proof is the swap of two finite sums from Week 1, Day 4:
$$\big((AB)C\big)_{il}=\sum_{j=1}^{p}\Big(\sum_{k=1}^{n}a_{ik}b_{kj}\Big)c_{jl}=\sum_{k=1}^{n}a_{ik}\Big(\sum_{j=1}^{p}b_{kj}c_{jl}\Big)=\big(A(BC)\big)_{il}.$$
For non-commutativity one example suffices: with $A$ and $B$ above, $BA=\begin{pmatrix}0&1\\5&2\end{pmatrix}\begin{pmatrix}1&2\\3&4\end{pmatrix}=\begin{pmatrix}3&4\\11&18\end{pmatrix}\neq AB$. $\square$

For non-square matrices one of $AB$ and $BA$ may not even exist. Associativity means the answer does not depend on where you put the brackets, so $ABC$ may be written without them. **The cost may depend on the brackets**, and this is the main lesson of the day.

### 4. The grouping changes the cost

> **Proposition 2.32 (Cost of the two groupings of $ABx$).** Let $A$ be $m\times n$, $B$ be $n\times p$ and $x\in\mathbb{R}^p$. Counting with the approximate rules of Proposition 2.29, computing $(AB)x$ costs $2mnp+2mp$ operations and computing $A(Bx)$ costs $2np+2mn$. Both give the same vector by Theorem 2.31.

*Proof.* $(AB)x$: first $AB$, costing $2mnp$, then an $m\times p$ matrix times a vector, costing $2mp$. $A(Bx)$: first $Bx$, costing $2np$, then the $m\times n$ matrix $A$ times the result, costing $2mn$. $\square$

**Worked example 1.** Let $A$ and $B$ both be $300\times300$ and $x\in\mathbb{R}^{300}$. Then
$$(AB)x:\; 2\cdot300^3+2\cdot300^2=54{,}000{,}000+180{,}000=54{,}180{,}000,\qquad A(Bx):\; 2\cdot2\cdot300^2=360{,}000.$$
The ratio is $150.5$. Both groupings give the same vector, but the second does it with a small fraction of the work, because it never forms an $n\times n$ matrix. The gap grows in proportion to $n$.

**The rule of thumb.** If a product ends in a vector, apply the matrices to the vector one at a time from the vector's side. For square $n\times n$ matrices, forming a matrix-matrix product costs $n$ times as much as a matrix-vector product, so avoid it unless you will reuse the result many times.

### 5. A short example: reordering attention

Let $Q,K,V$ each be $N\times d$ ($N$ is the number of tokens, $d$ the width of a head). The product $(QK^\top)V$ goes in two steps. $QK^\top$ has shape $(N\times d)(d\times N)=N\times N$ and costs $2N^2d$; times $V$, an $(N\times N)(N\times d)$ product, costs $2N^2d$ more. Total $4N^2d$. By associativity $(QK^\top)V=Q(K^\top V)$. Group it the other way: $K^\top V$ is $(d\times N)(N\times d)=d\times d$ and costs $2d^2N$; then $Q$ times it, $(N\times d)(d\times d)$, costs $2Nd^2$. Total $4Nd^2$. The ratio is
$$\frac{4N^2d}{4Nd^2}=\frac{N}{d}.$$
With $N=2000$ tokens and $d=40$: $4N^2d=640{,}000{,}000$ against $4Nd^2=12{,}800{,}000$, a ratio of $50$. The $N\times N$ matrix of $4$ million entries is also never formed; the $d\times d$ matrix has $1600$.

![A log-log plot of operation count against the number of tokens N for d equal to 40: the curve 4N squared d rises steeply, the curve 4N d squared rises slowly, they cross at N equal to d, and at N equal to 2000 the gap is a factor of 50](../../assets/figures/w02/d4-cost-curves.svg)

*Figure 2.6. The two groupings of the attention product, with $d=40$. They cost the same only at $N=d$; at $N=2000$ the second grouping is $50$ times cheaper.*

One warning. Ordinary attention does not compute $(QK^\top)V$. Something is applied to the scores between the two multiplications, and the Task asks you to name it and say why it prevents the regrouping. The reordering is the arithmetic behind "linear attention" papers (W02E3), which change that step so that the regrouping is allowed. Here it is only a clean example of counting.

### 6. Block multiplication

Partition matrices into blocks whose sizes fit, and multiply the blocks as if they were numbers.

> **Proposition 2.33 (Block multiplication).** Let $A$ be $m\times n$ and $B$ be $n\times p$, and let $n=n_1+n_2$. Split $A=\begin{pmatrix}A_1&A_2\end{pmatrix}$ into its first $n_1$ and last $n_2$ columns, and $B=\begin{pmatrix}B_1\\B_2\end{pmatrix}$ into its first $n_1$ and last $n_2$ rows. Then
>
> $$AB=A_1B_1+A_2B_2.$$
>
> Likewise, splitting the rows of $A$ as $A=\begin{pmatrix}A_1\\A_2\end{pmatrix}$ gives $AB=\begin{pmatrix}A_1B\\A_2B\end{pmatrix}$.

*Proof.* In $(AB)_{ij}=\sum_{k=1}^na_{ik}b_{kj}$ separate the terms with $k\le n_1$, which form $(A_1B_1)_{ij}$, from those with $k>n_1$, which form $(A_2B_2)_{ij}$. For the row split, row $i$ of $AB$ depends only on row $i$ of $A$ (Proposition 2.30(c)). $\square$

Applying the proposition again inside each block gives the general rule: any partition works as long as the columns of $A$ and the rows of $B$ are cut at the same places. Example, with $A=\begin{pmatrix}1&0&2&1\\0&1&1&3\end{pmatrix}$ and $B=\begin{pmatrix}1&2\\0&1\\3&0\\1&1\end{pmatrix}$ split into $2\times2$ blocks:
$$A_1=\begin{pmatrix}1&0\\0&1\end{pmatrix},\;A_2=\begin{pmatrix}2&1\\1&3\end{pmatrix},\;B_1=\begin{pmatrix}1&2\\0&1\end{pmatrix},\;B_2=\begin{pmatrix}3&0\\1&1\end{pmatrix},$$
$$A_1B_1=\begin{pmatrix}1&2\\0&1\end{pmatrix},\quad A_2B_2=\begin{pmatrix}7&1\\6&3\end{pmatrix},\quad AB=\begin{pmatrix}8&3\\6&4\end{pmatrix}.$$
Check one entry directly: $(AB)_{11}=1\cdot1+0+2\cdot3+1\cdot1=8$.

Blocks are how a layer that is too large for one device is split. Let $W$ be the weight matrix and $x$ the input. Cut $W$ into *row blocks*, $W=\binom{W_1}{W_2}$. Then $Wx=\binom{W_1x}{W_2x}$, each device computes its own half of the output and no sums cross devices. Cut $W$ into *column blocks* and $x$ to match, $Wx=W_1x_1+W_2x_2$. Each device computes a partial result and the partial results must then be added. Figure 2.7 shows both. The count of operations is the same in each case; what differs is what must be sent between the devices (W02E4 uses this idea on a transformer layer).

![Two diagrams of a weight matrix split in two: on the left into top and bottom row blocks whose outputs are stacked, on the right into left and right column blocks whose outputs are added](../../assets/figures/w02/d4-blocks.svg)

*Figure 2.7. Two ways to split $Wx$ across two devices. Row blocks produce separate pieces of the output; column blocks produce partial sums that must be added.*

### 7. Operations are not the whole story

A matrix-vector product with an $m\times n$ matrix does $2mn$ operations on $mn$ stored numbers: about $2$ operations for each number read. A product of two $n\times n$ matrices does $2n^3$ operations on $3n^2$ numbers: about $\tfrac{2n}{3}$ operations per number, $667$ for $n=1000$. When each stored number is used only twice, the time is set by how fast the numbers can be fetched, not by arithmetic. This is the mathematical reason that generating text one token at a time, which is a matrix-vector product with the whole weight matrix, is limited by memory rather than by arithmetic (VMLS p. 123).

### 8. One more count: elimination

Day 3's elimination on an $n\times n$ matrix clears column $k$ with $n-k$ row updates, each about $2(n-k)$ operations, so the total is about $\sum_k2(n-k)^2\approx\tfrac23n^3$. The exact count is a short sum.

> **Proposition 2.34 (Cost of elimination).** Gaussian elimination without row exchanges on an $n\times n$ matrix with nonzero pivots, applied to the matrix alone (no right-hand side), costs exactly
>
> $$\sum_{j=1}^{n-1}j(2j+1)=\frac{(n-1)\,n\,(4n+1)}{6}\approx\frac23n^3$$
>
> operations, counting the division that forms each multiplier. Each triangular solve ($Ly=b$ or $Ux=y$) then costs about $n^2$ operations.

*Proof.* At step $k$ there are $j=n-k$ rows below the pivot. For each of them, forming the multiplier is $1$ division, and updating the $j$ entries to the right of the pivot column costs $j$ multiplications and $j$ subtractions (the entry in the pivot column is set to $0$ without arithmetic). So step $k$ costs $j(2j+1)$. Summing over $j=1,\dots,n-1$ and using $\sum_{j=1}^{N}j^2=\tfrac{N(N+1)(2N+1)}{6}$ and $\sum_{j=1}^{N}j=\tfrac{N(N+1)}{2}$ with $N=n-1$ gives $\tfrac{(n-1)n(2n-1)}{3}+\tfrac{(n-1)n}{2}=\tfrac{(n-1)n(4n+1)}{6}$. For the triangular solve $Ux=y$, row $i$ from the bottom needs $i-1$ multiplications, $i-1$ subtractions and one division, $2i-1$ in all, and $\sum_{i=1}^n(2i-1)=n^2$; for $Ly=b$ the diagonal is $1$ and the count is $n^2-n$. $\square$

That is one third of the cost of a single matrix-matrix product $2n^3$. Once $A=LU$ is known, each new right-hand side costs only two triangular solves, about $2n^2$ operations, which is far cheaper. For $n=3$ the exact elimination count is $\tfrac{2\cdot3\cdot13}{6}=13$.

### 9. Check it by computer

```python
import numpy as np

rng = np.random.default_rng(0)
N, d = 200, 8
Q, K, V = (rng.standard_normal((N, d)) for _ in range(3))
left = (Q @ K.T) @ V
right = Q @ (K.T @ V)
print(np.allclose(left, right))                 # True: same matrix, different cost
print(4 * N**2 * d, 4 * N * d**2, N // d)       # 1280000 51200 25
```

## Today's work

<!-- plan:start -->
**Watch:** W02V8 and W02V9. **Read:** W02R4. Practice: 18.06SC session 1.3 problems and solutions; derive the counts by hand.

**Task.** (a) How many operations does $Ax$ cost for a $100\times50$ matrix $A$? How many does $AB$ cost for $B$ of size $50\times20$? (b) For $1000\times1000$ matrices $A$, $B$ and a vector $x\in\mathbb R^{1000}$, compare the cost of $(AB)x$ with $A(Bx)$. (c) For $N\times d$ matrices $Q$, $K$, $V$ with $N=4096$ and $d=64$, compare the cost of $(QK^\top)V$ with $Q(K^\top V)$, using $4N^2d$ and $4Nd^2$. (d) Why does the reordering in (c) not apply to ordinary attention? One sentence.

**Check.** (a) $2\cdot100\cdot50=10{,}000$ and $2\cdot100\cdot50\cdot20=200{,}000$. (b) $(AB)x$: $2\cdot10^9+2\cdot10^6\approx2.0\times10^9$; $A(Bx)$: $2\cdot2\cdot10^6=4\times10^6$; the ratio is about $500$. (c) $4N^2d=4{,}294{,}967{,}296$ against $4Nd^2=67{,}108{,}864$; the ratio is $N/d=64$. (d) A softmax is applied to $QK^\top$ before multiplying by $V$, and a softmax is not linear, so the product cannot be regrouped.

**Keep:** The rules $2mn$ and $2mnp$ and the ratio $N/d$.
<!-- plan:end -->

## Practice with solutions

Work each problem on paper before opening the solution.

**A1 (routine).** Give the operation count of $Ax$ for $A$ of size $60\times25$, and of $AB$ for $B$ of size $25\times8$.

<details markdown="1">
<summary>Solution</summary>

$2mn=2\cdot60\cdot25=3000$ and $2mnp=2\cdot60\cdot25\cdot8=24{,}000$. The result of the second is $60\times8$, so it has $480$ entries, each costing about $2\cdot25=50$: $24{,}000$ again.

</details>

**A2 (routine).** Multiply $A=\begin{pmatrix}2&0\\1&3\end{pmatrix}$ by $B=\begin{pmatrix}1&4\\2&-1\end{pmatrix}$ entry by entry, then as a sum of two outer products, and compare.

<details markdown="1">
<summary>Solution</summary>

By entries: $AB=\begin{pmatrix}2&8\\7&1\end{pmatrix}$ (for instance $(AB)_{21}=1\cdot1+3\cdot2=7$). Outer products: $\binom21\begin{pmatrix}1&4\end{pmatrix}=\begin{pmatrix}2&8\\1&4\end{pmatrix}$ and $\binom03\begin{pmatrix}2&-1\end{pmatrix}=\begin{pmatrix}0&0\\6&-3\end{pmatrix}$. The sum is $\begin{pmatrix}2&8\\7&1\end{pmatrix}$, the same.

</details>

**B1 (standard).** $A$ is $500\times200$, $B$ is $200\times500$ and $x\in\mathbb{R}^{500}$. Find the cost of $(AB)x$ and of $A(Bx)$, and the ratio.

<details markdown="1">
<summary>Solution</summary>

$(AB)x$: forming $AB$ costs $2\cdot500\cdot200\cdot500=100{,}000{,}000$; applying it costs $2\cdot500\cdot500=500{,}000$; total $100{,}500{,}000$. $A(Bx)$: $Bx$ costs $2\cdot200\cdot500=200{,}000$ and $A(Bx)$ costs $2\cdot500\cdot200=200{,}000$; total $400{,}000$. The ratio is $251.25$. Both are the same vector.

</details>

**C1 (stretch: a low-rank layer).** A $400\times400$ weight matrix is stored as $W=UV$ with $U$ of size $400\times5$ and $V$ of size $5\times400$. Compare the cost of computing $Wx$ as $U(Vx)$ with the cost of the full product by $W$, and with the cost of first forming $UV$.

<details markdown="1">
<summary>Solution</summary>

Full matrix-vector product: $2\cdot400\cdot400=320{,}000$. As $U(Vx)$: $Vx$ costs $2\cdot5\cdot400=4000$ and $U(Vx)$ costs $2\cdot400\cdot5=4000$, so $8000$, a factor of $40$ cheaper. Forming $UV$ first costs $2\cdot400\cdot5\cdot400=1{,}600{,}000$, five times *more* than one full matrix-vector product, so you should never form it for a single vector. In general the factored cost is $2r(m+n)$ against $2mn$.

</details>

**D1 (find the error).** A student says: "$A$ is $30\times40$ and $B$ is $40\times10$, so $AB$ costs $2\cdot30\cdot40+2\cdot40\cdot10=3200$ operations." Find the error without a new calculation of the whole product, and correct it.

<details markdown="1">
<summary>Solution</summary>

The student added the costs of a matrix-vector product with $A$ and one with $B$. But $AB$ has $30\cdot10=300$ entries, and each is a dot product of length $40$, costing about $80$. So the cost is $300\cdot80=24{,}000=2\cdot30\cdot40\cdot10$: the three sizes are multiplied, not added. A quick test of any count: $3200$ is about $11$ operations per entry of the result, but each entry needs $40$ multiplications on its own.

</details>

**E1 (transfer: splitting a layer).** Let $W=\begin{pmatrix}1&2&0&-1\\0&1&3&2\end{pmatrix}$ and $x=(1,2,-1,3)^\top$. Compute $Wx$ by splitting $W$ into two $2\times2$ column blocks and $x$ into two halves. What must the two devices exchange?

<details markdown="1">
<summary>Solution</summary>

$W_1=\begin{pmatrix}1&2\\0&1\end{pmatrix}$, $x_1=(1,2)^\top$, $W_1x_1=(5,2)^\top$. $W_2=\begin{pmatrix}0&-1\\3&2\end{pmatrix}$, $x_2=(-1,3)^\top$, $W_2x_2=(-3,3)^\top$. Sum: $(2,5)^\top$. Direct check: $1+4+0-3=2$ and $0+2-3+6=5$. The devices must add their partial result vectors, $2$ numbers each here.

</details>

## Common mistakes

- **Adding sizes instead of multiplying them.** A matrix-matrix product costs about $2mnp$, the product of the three sizes. A sign: a count that is smaller than the number of entries times the length of each dot product.
- **Assuming $AB=BA$.** Test with a two-by-two example before cancelling or swapping.
- **Mismatched inner sizes.** The number of columns of $A$ must equal the number of rows of $B$. A sign: you cannot line up a row of $A$ with a column of $B$.
- **Grouping by habit.** Reading $ABx$ left to right forms $AB$ first. Check which grouping reaches a vector sooner.
- **Splitting blocks at different places.** The columns of $A$ and the rows of $B$ must be cut at the same positions, or the block products have the wrong shapes.

## Why it matters

Multiplying in the right order is the whole content of the linear-attention idea: the same output at cost $4Nd^2$ instead of $4N^2d$ (Inf). A layer stored as two thin factors turns $2mn$ operations into $2r(m+n)$ and is the arithmetic behind low-rank adaptation of large models (Train, Inf, Week 3). A weight matrix too large for one accelerator is cut into blocks so that each device holds a piece (HW). Matrix-vector products, which dominate generating one token at a time, read each weight about once and do two operations with it, which is why that step is limited by memory traffic rather than arithmetic (Inf, HW). Counting operations before coding is how you decide whether a design is possible.

## Self-test

1. How many operations does $Ax$ cost for $A$ of size $m\times n$? And $AB$ for $B$ of size $n\times p$?
2. $A$ is $3\times4$ and $B$ is $4\times2$. What is the shape of $AB$, and what is the cost?
3. Which law lets you compute $(QK^\top)V$ as $Q(K^\top V)$, and what do you gain when $N\gg d$?
4. Give two matrices with $AB\neq BA$.
5. For $W=\begin{pmatrix}W_1&W_2\end{pmatrix}$ and $x=\binom{x_1}{x_2}$, what is $Wx$?

<details markdown="1">
<summary>Answers</summary>

1. About $2mn$ and about $2mnp$.
2. $3\times2$, with cost $2\cdot3\cdot4\cdot2=48$.
3. Associativity of matrix multiplication; the cost drops from $4N^2d$ to $4Nd^2$, a factor $N/d$.
4. For example $\begin{pmatrix}1&2\\3&4\end{pmatrix}$ and $\begin{pmatrix}0&1\\5&2\end{pmatrix}$: $AB=\begin{pmatrix}10&5\\20&11\end{pmatrix}$ and $BA=\begin{pmatrix}3&4\\11&18\end{pmatrix}$.
5. $Wx=W_1x_1+W_2x_2$.

</details>

## Teacher's notes

<details markdown="1">
<summary>Teacher's notes</summary>

**Emphasise.** The three sizes in $2mnp$ and the habit of writing shapes under each factor before multiplying. Then say that associativity is a proof and a licence: the licence is what lets you change the cost without changing the answer.

**Board plan (about 30 minutes).** Write the shapes under $ABx$ and cost both groupings with small numbers. Draw $QK^\top$ as a tall box times a wide box giving a large square, and $K^\top V$ as a small square. Prove associativity by swapping the two sums. Finish with the block split of $Wx$ on two devices, one drawing for rows and one for columns.

**Ask.** Before computing, ask which grouping reaches a vector sooner. Ask what the ratio $N/d$ means for a context of $100{,}000$ tokens and width $128$. Ask what would change in the cost if $B$ were $n\times1$.

**Spot the misconception.** Students who add sizes get counts far too small; ask them to count the number of entries of the result and the cost of one entry. Students who treat the cost as the whole story should be asked what limits a matrix-vector product (memory).

**If time is short.** Keep Sections 1, 4 and 5 and the block formula. Leave the four views, elimination count and operations per number for the weekend; the outer-product view is needed again in Week 3 Day 1, so do not drop it permanently.

</details>

## Go further

- Show that for an outer product $uv^\top$ with $u\in\mathbb{R}^m$, $v\in\mathbb{R}^n$, the matrix-vector cost with $x$ is $2n+m$ when grouped as $u(v^\top x)$. Compare with $2mn$ for $m=n=500$.
- Compute $\operatorname{tr}(AB)$ and $\operatorname{tr}(BA)$ for the matrices of Section 2. What do you notice, and why does a double sum explain it?
- Read the block-multiplication part of W02V8 and write the block formula for $A=\begin{pmatrix}A_{11}&A_{12}\\A_{21}&A_{22}\end{pmatrix}$ times a similarly split $B$.
