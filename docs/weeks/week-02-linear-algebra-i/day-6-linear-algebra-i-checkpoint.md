# Day 6: Linear Algebra I Checkpoint

**Purpose.** Check, on paper and without notes, that you can do the four core skills of Week 2: compute norms, solve a system by elimination, count the operations of a matrix product, and find the rank and null space of a matrix. A failed part is information, not a verdict: it names the day to redo.

**Rules.**

1. Closed notes, no web and no machine help except a calculator for arithmetic (square roots, products).
2. Write every step. An answer with no working earns at most half the marks of its part.
3. Give exact values where the numbers are exact, and a decimal only when asked or when a square root is not simplified.
4. Allow about 60 minutes for the four parts. Mark yourself afterwards with the scheme below, correct every failed part, and name the step where each error started.

**You need.** Days 1 to 5 of this week. The cumulative review and the bridge problem also use Week 1: sum notation, functions and inverses, logarithms, the unit circle, complex numbers and sets.

## The week on one page

Copy this onto a card. It is the whole week.

**Vectors and norms (Day 1).** A vector is a column of $n$ numbers. Dot product $u\cdot v=u^\top v=\sum u_iv_i$; $u\cdot u=\lVert u\rVert^2$; $u\cdot v=\lVert u\rVert\lVert v\rVert\cos\theta$, so $\cos\theta=\dfrac{u\cdot v}{\lVert u\rVert\lVert v\rVert}$ and $u\perp v$ exactly when $u\cdot v=0$. Cauchy-Schwarz: $\lvert u\cdot v\rvert\le\lVert u\rVert\lVert v\rVert$, with equality for parallel vectors; its proof is that $\lVert u-tv\rVert^2\ge0$ for every $t$. Norms: $\lVert x\rVert_1=\sum\lvert x_i\rvert$, $\lVert x\rVert_2=\sqrt{\sum x_i^2}$, $\lVert x\rVert_\infty=\max\lvert x_i\rvert$, and always $\lVert x\rVert_\infty\le\lVert x\rVert_2\le\lVert x\rVert_1$. A norm is positive, satisfies $\lVert cx\rVert=\lvert c\rvert\lVert x\rVert$, and obeys the triangle inequality. The $\ell_0$ count of nonzero entries is not a norm, because $\lVert2x\rVert_0=\lVert x\rVert_0$. The $\ell_1$ ball is a diamond with corners on the axes, which is why $\ell_1$ favours zeros.

**Matrices as maps (Day 2).** $Ax=x_1a_1+\dots+x_na_n$, a combination of the columns; also entry $i$ is row $i$ dotted with $x$. The columns of $A$ are the images of $e_1,\dots,e_n$. Rotation: columns $(\cos\theta,\sin\theta)^\top$ and $(-\sin\theta,\cos\theta)^\top$. For $2\times2$: $\det\begin{pmatrix}a&b\\c&d\end{pmatrix}=ad-bc$, the signed factor by which areas change; $\det=0$ means the columns are parallel and the plane is flattened. Row picture: each equation is a line (plane) and the solution is the crossing point. Column picture: the weights that combine the columns into $b$.

**Elimination (Day 3).** Subtract multiples of rows (the multiplier is the entry divided by the pivot); exchange rows if a pivot is $0$; back-substitute; check in the original equations. Row operations do not change the solution set. Each step is a left multiplication by an elementary matrix, and $A=LU$ with the multipliers in $L$. $n$ pivots give one solution; a row $0=0$ gives free variables; a row $0=c$ with $c\neq0$ gives no solution.

**Products and counts (Day 4).** $(AB)_{ij}=\sum_ka_{ik}b_{kj}$; also $AB=\sum_k(\text{column }k\text{ of }A)(\text{row }k\text{ of }B)$. Associative, not commutative. Operations: $Ax$ costs about $2mn$; $AB$ costs about $2mnp$. Group a product ending in a vector from the vector side. Attention: $(QK^\top)V$ costs $4N^2d$ and $Q(K^\top V)$ costs $4Nd^2$, a ratio of $N/d$. Blocks: $\begin{pmatrix}A_1&A_2\end{pmatrix}\binom{B_1}{B_2}=A_1B_1+A_2B_2$.

**Subspaces (Day 5).** A subspace contains $0$ and is closed under sums and scalar multiples. $C(A)$ is the span of the columns; $Ax=b$ is solvable exactly when $b\in C(A)$. $N(A)=\{x:Ax=0\}$. Rank $r$ is the number of pivots. Dimensions for an $m\times n$ matrix: $C(A)$ has $r$, $N(A)$ has $n-r$, row space $r$, $N(A^\top)$ has $m-r$. Row space $\perp N(A)$ and $C(A)\perp N(A^\top)$. Always check a null-space vector with $A\,n=0$. All solutions are $x_p+x_n$.

## Today's work

<!-- plan:start -->
Closed notes. No new video. Repair path: if (a) fails, redo Day 1; (b), Day 3; (c), Day 4; (d), Day 5; then retry a different problem of the same type.

**Task.** (a) For $w=(1,-2,2)$ find the $\ell_1$, $\ell_2$, and $\ell_\infty$ norms. (b) Solve $x+y=3$, $2x-y=0$ by elimination. (c) How many operations does a matrix-vector product cost for a $50\times200$ matrix? (d) Find the rank of $\begin{pmatrix}1&2\\2&4\\3&6\end{pmatrix}$ and the dimension of its null space.

**Check.** (a) $5$, $3$, $2$. (b) $(x,y)=(1,2)$. (c) $2\cdot50\cdot200=20{,}000$. (d) Rank $1$; null space dimension $2-1=1$.

**Keep:** Corrected answers, with the failed step named.

---
<!-- plan:end -->

## Marking scheme and worked solutions

The checkpoint is out of $20$ marks. A part is **secure** when you score at least $75\%$ of its marks (that is $3$ of $4$ in part (a), $4$ of $5$ in parts (b) and (c), $5$ of $6$ in part (d)). Move on when the total is at least $16$ and every part is secure; otherwise follow the repair paths.

**(a) Norms of $w=(1,-2,2)$. 4 marks.** One mark for $\ell_1$, two for $\ell_2$ (one for the sum of squares, one for the root), one for $\ell_\infty$.

<details markdown="1">
<summary>Worked solution to (a)</summary>

$\lVert w\rVert_1=1+2+2=5$. $\lVert w\rVert_2=\sqrt{1+4+4}=\sqrt9=3$. $\lVert w\rVert_\infty=\max\{1,2,2\}=2$. Order check: $2\le3\le5$. Common losses: forgetting the absolute value of $-2$ in $\ell_1$ (giving $1$), or leaving the $\ell_2$ answer as $9$.

</details>

**(b) Solve $x+y=3$, $2x-y=0$. 5 marks.** Two for the multiplier and the row operation, one for back-substitution, one for the solution, one for the check in both equations.

<details markdown="1">
<summary>Worked solution to (b)</summary>

The pivot is $1$ and the multiplier is $\ell_{21}=2/1=2$. Row 2 minus $2\times$ row 1: $(2-2,\,-1-2\mid0-6)=(0,-3\mid-6)$. The pivots are $1$ and $-3$. Back-substitution: $-3y=-6$ gives $y=2$; then $x+2=3$ gives $x=1$. Check in the original equations: $1+2=3$ and $2\cdot1-2=0$. The solution is $(x,y)=(1,2)$. Common loss: subtracting from the left side only, so that the right side is $0$ instead of $-6$.

</details>

**(c) Cost of a matrix-vector product for a $50\times200$ matrix. 5 marks.** Two for identifying $m=50$ and $n=200$ and the rule $2mn$, one for the arithmetic, two for the reason (each of the $m$ entries is a dot product of length $n$ costing about $2n$).

<details markdown="1">
<summary>Worked solution to (c)</summary>

The product has $m=50$ output entries. Each is a dot product of a row of length $n=200$ with the vector: $200$ multiplications and $199$ additions, about $2\cdot200=400$ operations. So the cost is about $50\cdot400=2mn=2\cdot50\cdot200=20{,}000$. The exact count is $50\cdot399=19{,}950$; either is accepted if the rule is stated. Common loss: adding, $50+200$ or $2(50+200)$.

</details>

**(d) Rank and null space of $\begin{pmatrix}1&2\\2&4\\3&6\end{pmatrix}$. 6 marks.** Two for the row reduction, one for the rank, two for the dimension of the null space with a reason, one for a basis vector that is checked.

<details markdown="1">
<summary>Worked solution to (d)</summary>

Subtract $2R_1$ and $3R_1$: rows $2$ and $3$ become $(0,0)$. The reduced form is $\begin{pmatrix}1&2\\0&0\\0&0\end{pmatrix}$, with one pivot, so the rank is $1$. The matrix has $n=2$ columns, so $\dim N(A)=n-r=2-1=1$: one free column. The free variable $x_2=1$ gives $x_1=-2$, so a basis is $(-2,1)^\top$. Check: $A(-2,1)^\top=(-2+2,\,-4+4,\,-6+6)^\top=0$. The column space is the line through $(1,2,3)^\top$ and the left null space has dimension $3-1=2$. Common loss: giving the rank as $3$ (the number of rows) or the null space dimension as $2$.

</details>

## Repair paths

| Part | If it failed, redo | What to review |
|---|---|---|
| (a) norms | Day 1 | The four definitions, the absolute values in $\ell_1$, the square root in $\ell_2$, and the order $\ell_\infty\le\ell_2\le\ell_1$. Redo A1 and Self-test 3 of Day 1 |
| (b) elimination | Day 3 | The multiplier as entry over pivot, the operation on the whole row including the right side, back-substitution, and the check in the original equations. Redo A1 and D1 of Day 3 |
| (c) operation count | Day 4 | The three sizes in $2mn$ and $2mnp$, and why each output entry is a dot product. Redo A1 and D1 of Day 4 |
| (d) rank and null space | Day 5 | Rank as the number of pivots, $\dim N(A)=n-r$, the special solution and the check $An=0$. Redo A2 and D1 of Day 5 |

After repairing, retry a different problem of the same type, for example a new norm question, a new $2\times2$ or $3\times3$ system, or a new rank computation. A part is repaired when the retry is correct without hints.

## Bridge problem

This problem needs Week 1: sum notation, the swap of a double sum, and the formula $1+2+\dots+n=\tfrac{n(n+1)}{2}$.

Let $A$ be an $m\times n$ matrix with entries $a_{ij}$ and let $\mathbf{1}$ be the vector of $m$ ones.

1. Write entry $i$ of $Ax$ with $\sum$ notation, and write $\mathbf{1}^\top(Ax)$, the sum of all entries of $Ax$, as a double sum.
2. Swap the order of summation to show $\mathbf{1}^\top(Ax)=(A^\top\mathbf{1})^\top x$, and say in words what $A^\top\mathbf{1}$ contains. Check it for $A=\begin{pmatrix}2&1&0\\1&3&1\end{pmatrix}$ and $x=(1,2,3)^\top$.
3. A lower-triangular $n\times n$ system $Ly=b$ is solved by forward substitution: row $i$ needs $i-1$ multiplications, $i-1$ additions and one division. Use Week 1's formula to show the total is $n^2$ operations, and find the total for $n=60$. How does it compare with the cost of a full $60\times60$ matrix-vector product?

<details markdown="1">
<summary>Full solution</summary>

1. $(Ax)_i=\sum_{j=1}^{n}a_{ij}x_j$, so $\mathbf{1}^\top(Ax)=\sum_{i=1}^{m}\sum_{j=1}^{n}a_{ij}x_j$.
2. Swapping the order of the finite sums gives $\sum_{j=1}^{n}\Big(\sum_{i=1}^{m}a_{ij}\Big)x_j$. The inner sum is the sum of column $j$ of $A$, which is entry $j$ of $A^\top\mathbf{1}$. So the double sum is $(A^\top\mathbf{1})^\top x$: the sum of the output entries equals the dot product of the column sums with $x$. Numerical check: $Ax=(2+2+0,\;1+6+3)^\top=(4,10)^\top$, sum $14$. The column sums are $(3,4,1)$, and $3\cdot1+4\cdot2+1\cdot3=14$.
3. Row $i$ costs $(i-1)+(i-1)+1=2i-1$ operations. The total is $\sum_{i=1}^{n}(2i-1)=2\cdot\dfrac{n(n+1)}{2}-n=n^2+n-n=n^2$. For $n=60$ it is $3600$. A full matrix-vector product costs about $2n^2=7200$, so the triangular solve costs about half as much, because only the entries on and below the diagonal are used.

</details>

## Cumulative review

These questions come from Week 1. Work each one before opening the solution.

**R1 (functions and inverses).** Let $f(x)=3x-5$. Find $f^{-1}$ and verify that $f^{-1}(f(x))=x$.

<details markdown="1">
<summary>Solution</summary>

Set $y=3x-5$ and solve for $x$: $x=\dfrac{y+5}{3}$, so $f^{-1}(y)=\dfrac{y+5}{3}$. Check: $f^{-1}(f(x))=\dfrac{(3x-5)+5}{3}=x$.

</details>

**R2 (logarithms).** An algorithm costs $2n^3$ operations. By what factor does the cost grow when $n$ doubles? Use logarithms to find the $n$ at which the cost reaches $2\times10^{12}$.

<details markdown="1">
<summary>Solution</summary>

$2(2n)^3=8\cdot2n^3$, a factor of $8$. For $2n^3=2\times10^{12}$ we need $n^3=10^{12}$, so $3\log_{10}n=12$, $\log_{10}n=4$ and $n=10^4$. With natural logarithms, $\ln n=\tfrac13\ln10^{12}=4\ln10$, the same.

</details>

**R3 (the unit circle).** Where does $(1,0)^\top$ go under a counterclockwise rotation by $120^\circ$? What is its dot product with $(1,0)^\top$, and what does it equal?

<details markdown="1">
<summary>Solution</summary>

The image is the point of the unit circle at angle $120^\circ=\tfrac{2\pi}{3}$, namely $(\cos120^\circ,\sin120^\circ)^\top=\left(-\tfrac12,\tfrac{\sqrt3}{2}\right)^\top$. The dot product with $(1,0)^\top$ is $-\tfrac12=\cos120^\circ$, as it must be for two unit vectors with that angle between them.

</details>

**R4 (sums and series).** Evaluate $\sum_{i=1}^{4}\sum_{j=1}^{3}(i+j)$ and $\sum_{k=0}^{9}2^k$.

<details markdown="1">
<summary>Solution</summary>

$\sum_{i}\sum_{j}(i+j)=3\sum_{i=1}^4i+4\sum_{j=1}^3j=3\cdot10+4\cdot6=54$ (each $i$ appears $3$ times and each $j$ appears $4$ times). The geometric sum is $\dfrac{2^{10}-1}{2-1}=1023$.

</details>

**R5 (complex numbers).** Compute $(1+2i)(3-i)$ and verify that its modulus is the product of the moduli.

<details markdown="1">
<summary>Solution</summary>

$(1+2i)(3-i)=3-i+6i-2i^2=3+5i+2=5+5i$. Moduli: $\lvert1+2i\rvert=\sqrt5$, $\lvert3-i\rvert=\sqrt{10}$, and $\lvert5+5i\rvert=\sqrt{50}=5\sqrt2=\sqrt5\sqrt{10}$.

</details>

**R6 (sets).** Let $S=\{(x,y):x+y=0\}$ and $T=\{(x,y):x-y=0\}$. Describe $S\cap T$. Is $S\cup T$ closed under addition?

<details markdown="1">
<summary>Solution</summary>

A point in both satisfies $x+y=0$ and $x-y=0$, so $x=y=0$: $S\cap T=\{(0,0)\}$. The union is not closed under addition: $(1,-1)\in S$ and $(1,1)\in T$, but their sum $(2,0)$ satisfies neither equation. (Each of $S$ and $T$ alone is a subspace; the union is not.)

</details>

## Reflection

1. Which of the four checkpoint parts took you longest, and which step of it did you hesitate over? Write the rule that would have removed the hesitation.
2. Pick one object from this week (the dot product, a pivot, a product, a null space) and explain in three sentences what it does, to someone who knows only school mathematics.
3. Name one place where this week's mathematics showed up in a machine learning or robotics example, and say what the cost or the rank told you there.

## Teacher's notes

<details markdown="1">
<summary>Teacher's notes</summary>

**Emphasise.** The checkpoint measures four separate skills and names a day to redo for each. Return papers with the failed step circled, not just a mark. Students should leave knowing which sentence of the one-page card they will rewrite.

**Marking.** Mark each part against the scheme before adding. Parts (b) and (d) carry the most method marks; a correct final answer with no working scores at most half. The commonest losses are listed under each worked solution; add them as codes ($\ell_1$ sign, right-side slip, sum for product, rows for pivots) so that class patterns are visible.

**Ask.** After marking, ask each student to state the failed step in one sentence ("I subtracted the multiple from the left side only"). Ask the class which of the four parts would be affected if Week 3 went ahead with that gap: projection needs norms and dot products, least squares needs elimination and rank.

**Bridge and review.** The bridge problem is the one place where Week 1 is tested inside Week 2. Students who struggle with the double-sum swap should redo Week 1 Day 4 before Week 3 Day 1, where sums become dot products.

**If time is short.** Run parts (a) to (d) in $45$ minutes and set the bridge problem and review as take-home; collect them at the next session.

</details>
