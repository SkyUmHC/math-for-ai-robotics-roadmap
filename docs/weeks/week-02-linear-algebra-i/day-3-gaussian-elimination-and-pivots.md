# Day 3: Gaussian Elimination and Pivots

**Today's question.** How do you solve a system of linear equations in a fixed number of mechanical steps, and what tells you in advance whether it has one solution, none or many?

**By the end of today you can:**

- reduce a system to upper-triangular form with row operations and solve it by back-substitution, listing the pivots and multipliers;
- check a solution in every original equation;
- write the elimination steps as elementary matrices and as a factorisation $A=LU$, and say why the multipliers sit unmixed in $L$;
- handle a zero pivot with a row exchange, and recognise when no exchange can help;
- read the number of pivots and the last rows of the reduced system to decide between one solution, no solution and infinitely many.

**You need.** Matrix-vector products and the row picture of a system (Week 2, Day 2). Sums and the idea of an equation as a condition (Week 1).

## Study notes

### 1. The idea

You solved two equations in two unknowns at school by subtracting a multiple of one equation from the other to remove a variable. **Gaussian elimination** is the same move made systematically, so that it works for any number of equations and can be programmed. First make the system *triangular*: below the first unknown's first appearance, every equation is free of it, and so on down. Then solve from the bottom up.

> **Definition 2.19 (Elementary row operations).** The elementary row operations on a system of linear equations, or on its matrix of coefficients together with the right-hand side, are:
>
> (R1) replace row $i$ by row $i$ minus $\ell$ times row $j$, for some $j\neq i$ and some number $\ell$;
>
> (R2) exchange two rows;
>
> (R3) multiply a row by a number $c\neq0$.
>
> Two systems are equivalent if they have the same set of solutions.

Why does subtracting equations not change the answer? That is the content of the next lemma.

> **Lemma 2.20 (Row operations preserve solutions).** Each elementary row operation turns a system into an equivalent system, and each can be undone by another elementary row operation.

*Proof.* Call the equations $E_1,E_2,\dots$. For (R1), replace $E_i$ by $E_i-\ell E_j$. Any $x$ that satisfies both $E_j$ and $E_i$ satisfies $E_i-\ell E_j$, and the other equations are untouched. Conversely any $x$ that satisfies $E_j$ and $E_i-\ell E_j$ satisfies $E_i$ (add $\ell E_j$ back), so the two systems have the same solutions; adding $\ell E_j$ back is the (R1) operation with $-\ell$, which undoes the step. An exchange (R2) lists the same equations in another order and is undone by exchanging again. Scaling (R3) by $c\neq0$ is undone by scaling by $1/c$, and $cE_i$ holds exactly when $E_i$ holds. $\square$

Elimination uses these three operations to reach a system you can read, knowing that the solution set never changes.

### 2. The method, on an example

Solve
$$2x+y+z=5,\qquad 4x+3y+3z=13,\qquad 8x+7y+9z=31.$$
Work on the **augmented matrix**, the coefficient matrix with the right-hand side added as a last column:
$$\left(\begin{array}{ccc|c}2&1&1&5\\4&3&3&13\\8&7&9&31\end{array}\right).$$

> **Definition 2.21 (Pivot, multiplier, upper-triangular matrix).** A square matrix $U$ is upper triangular if $u_{ij}=0$ whenever $i>j$, and lower triangular if $u_{ij}=0$ whenever $i<j$. Gaussian elimination without row exchanges on an $n\times n$ matrix runs for $j=1,\dots,n-1$: the entry in position $(j,j)$ of the current matrix is the $j$th pivot, and for each $i>j$ the multiplier is
>
> $$\ell_{ij}=\frac{\text{entry }(i,j)\text{ of the current matrix}}{\text{pivot }j},$$
>
> after which row $i$ is replaced by row $i$ minus $\ell_{ij}$ times row $j$ (an operation (R1)). The final entry $(n,n)$ is the $n$th pivot. The method requires every pivot to be nonzero.

*Step 1.* The first **pivot** is the entry $2$ at the top left. It is used to clear the entries below it. The **multiplier** is the entry to clear divided by the pivot: $\ell_{21}=4/2=2$ and $\ell_{31}=8/2=4$. Subtract $2\times$ row 1 from row 2, and $4\times$ row 1 from row 3:
$$\left(\begin{array}{ccc|c}2&1&1&5\\0&1&1&3\\0&3&5&11\end{array}\right).$$
*Step 2.* The second pivot is the $1$ in position $(2,2)$. The multiplier is $\ell_{32}=3/1=3$. Subtract $3\times$ row 2 from row 3:
$$\left(\begin{array}{ccc|c}2&1&1&5\\0&1&1&3\\0&0&2&2\end{array}\right).$$
The pivots are $2,1,2$, all nonzero, so the system is triangular. *Back-substitution* solves from the bottom: $2z=2$ gives $z=1$; then $y+z=3$ gives $y=2$; then $2x+y+z=5$ gives $x=\frac{5-2-1}{2}=1$.

**Always check in the original equations**, because a slip in the middle can still produce numbers: $2+2+1=5$, $4+6+3=13$, $8+14+9=31$. All three hold, so $(x,y,z)=(1,2,1)$.

### 3. Elimination is matrix multiplication

Each step is a left multiplication by a matrix. To subtract $2\times$ row 1 from row 2, multiply by
$$E_{21}=\begin{pmatrix}1&0&0\\-2&1&0\\0&0&1\end{pmatrix}.$$

> **Proposition 2.22 (Elimination matrices).** For $i\neq j$ and a number $\ell$, let $E_{ij}$ be the $n\times n$ identity matrix with the entry $-\ell$ placed in position $(i,j)$. For every $n\times p$ matrix $A$, the product $E_{ij}A$ is $A$ with row $i$ replaced by row $i$ minus $\ell$ times row $j$. The matrix $E_{ij}^{-1}$, the identity with $+\ell$ in position $(i,j)$, undoes it: $E_{ij}^{-1}E_{ij}=E_{ij}E_{ij}^{-1}=I$.

*Proof.* Row $k$ of a product $EA$ is the combination of the rows of $A$ with weights taken from row $k$ of $E$ (this is the column rule of Day 2 turned on its side; Day 4 proves it as Proposition 2.30). Row $i$ of $E_{ij}$ has $1$ in position $i$, $-\ell$ in position $j$ and zeros elsewhere, so row $i$ of $E_{ij}A$ is $(\text{row }i)-\ell\,(\text{row }j)$. Every other row $k$ of $E_{ij}$ is $e_k^\top$, so row $k$ is unchanged. Applying the first statement to $E_{ij}^{-1}$ in place of $A$, the product $E_{ij}E_{ij}^{-1}$ subtracts $\ell$ times row $j$ of $E_{ij}^{-1}$, which is $e_j^\top$ because $i\neq j$, from its row $i$, $e_i^\top+\ell e_j^\top$. The result is $e_i^\top$, so the product is $I$; the other order is the same computation with $-\ell$ in place of $\ell$. $\square$

For $E_{21}$: row 2 is $(-2,1,0)$, so row 2 of $E_{21}A$ is $-2\,(\text{row 1})+1\,(\text{row 2})$. Rows 1 and 3 have weights $(1,0,0)$ and $(0,0,1)$ and are unchanged. Similarly $E_{31}$ has $-4$ in position $(3,1)$ and $E_{32}$ has $-3$ in position $(3,2)$. The three steps give
$$E_{32}E_{31}E_{21}\,A=U,\qquad U=\begin{pmatrix}2&1&1\\0&1&1\\0&0&2\end{pmatrix},$$
an upper-triangular matrix. Multiplying out the three matrices gives $E=E_{32}E_{31}E_{21}=\begin{pmatrix}1&0&0\\-2&1&0\\2&-3&1\end{pmatrix}$. The multipliers have been *mixed*: the entry $2$ in the corner is $-4+(-3)(-2)$, not a multiplier you can read off.

Now invert. Each $E^{-1}$ simply adds back what $E$ subtracted (Proposition 2.22): it has $+2$, $+4$, $+3$ in place of $-2$, $-4$, $-3$. From $EA=U$ we get $A=E^{-1}U=E_{21}^{-1}E_{31}^{-1}E_{32}^{-1}U$, and in *this* order the product does not mix the multipliers:
$$L=E_{21}^{-1}E_{31}^{-1}E_{32}^{-1}=\begin{pmatrix}1&0&0\\2&1&0\\4&3&1\end{pmatrix},\qquad A=LU.$$
The entry $(i,j)$ of $L$ below the diagonal is the multiplier $\ell_{ij}$ used to clear that position. Check it by multiplying: row 3 of $LU$ is $4(2,1,1)+3(0,1,1)+1(0,0,2)=(8,7,9)$, the third row of $A$. This is true for every size.

> **Theorem 2.23 ($LU$ factorisation).** Let $A$ be an $n\times n$ matrix on which Gaussian elimination runs without row exchanges and with all $n$ pivots nonzero. Let $U$ be the upper-triangular matrix it produces and let $L$ be the lower-triangular matrix with $1$ on the diagonal and the multiplier $\ell_{ij}$ in each position $(i,j)$ with $i>j$. Then
>
> $$A=LU,$$
>
> and the diagonal entries of $U$ are the pivots.

*Proof.* Write $u_k^\top$ for row $k$ of $U$. When row $j$ is used as the pivot row, at step $j$, it has already received all its updates (those came from rows $1,\dots,j-1$ at earlier steps), so it equals $u_j^\top$. Row $i$ of $A$ is changed only by subtracting $\ell_{ij}u_j^\top$ at each step $j<i$, after which it is $u_i^\top$. So
$$u_i^\top=(\text{row }i\text{ of }A)-\sum_{j<i}\ell_{ij}u_j^\top,\qquad\text{that is}\qquad\text{row }i\text{ of }A=\sum_{j<i}\ell_{ij}u_j^\top+1\cdot u_i^\top.$$
The right side is the combination of the rows of $U$ with weights from row $i$ of $L$, which is row $i$ of $LU$. The diagonal entry $u_{jj}$ is the $(j,j)$ entry at the moment it serves as pivot, since row $j$ never changes after that. $\square$

The factorisation $A=LU$ is the elimination of Section 2, written down once. It pays off when you must solve for many right-hand sides: factor once, and each new $b$ needs only a forward substitution for $Ly=b$ and a back-substitution for $Ux=y$. Here $y=(5,3,2)^\top$, the right-hand column after elimination.

![Three panels of two lines each: two lines crossing at one point, two parallel lines that never meet, and two lines lying on top of each other](../../assets/figures/w02/d3-three-cases.svg)

*Figure 2.5. The three outcomes of elimination for two equations in two unknowns: a unique solution (one pivot in each column), no solution (an equation $0=c$ with $c\ne0$), and infinitely many solutions (an equation $0=0$ and a column without a pivot).*

### 4. When a pivot is zero

Elimination divides by pivots, so a pivot must not be zero. There are two cases.

*A row exchange repairs it.* Solve $2y+z=4$, $x+y+z=4$, $2x+3y+z=7$. The first equation has no $x$, so the first pivot position holds $0$. Exchange the first two equations:
$$\left(\begin{array}{ccc|c}1&1&1&4\\0&2&1&4\\2&3&1&7\end{array}\right)\;\xrightarrow{R_3-2R_1}\;\left(\begin{array}{ccc|c}1&1&1&4\\0&2&1&4\\0&1&-1&-1\end{array}\right)\;\xrightarrow{R_3-\frac12R_2}\;\left(\begin{array}{ccc|c}1&1&1&4\\0&2&1&4\\0&0&-\frac32&-3\end{array}\right).$$
The pivots are $1$, $2$ and $-\frac32$, and back-substitution gives $z=2$, $y=1$, $x=1$. In matrix form the exchange is multiplication by a *permutation matrix* $P$, the identity with its rows reordered; here $P$ swaps rows 1 and 2.

> **Theorem 2.24 ($PA=LU$).** For every $n\times n$ matrix $A$ there is a permutation matrix $P$ such that
>
> $$PA=LU,$$
>
> with $L$ lower triangular with $1$ on the diagonal and $U$ upper triangular. (Stated without proof.)

The permutation records the row exchanges, done in advance, so that elimination on $PA$ needs none.

*No exchange helps.* Consider
$$x+y+z=3,\qquad 2x+2y+3z=8,\qquad 3x+3y+4z=b_3.$$
Subtract $2R_1$ and $3R_1$. Rows 2 and 3 become $(0,0,1\mid2)$ and $(0,0,1\mid b_3-9)$. The second pivot position holds $0$ and the entry below it holds $0$ as well, so there is nothing to exchange with. Move on to the next column: the pivot for row 2 is the $1$ in column 3. Subtract row 2 from row 3: the last row is $(0,0,0\mid b_3-11)$.

- If $b_3=11$, the last equation is $0=0$. There are only two equations of substance for three unknowns, and $y$ is *free*: set $y=t$, then $z=2$ and $x=1-t$. The solutions are $(1-t,\,t,\,2)$, a whole line. Check $t=0$: $(1,0,2)$ gives $3$, $8$, $11$.
- If $b_3=12$, the last equation is $0=1$. It cannot hold, so there is no solution.

The general shape that elimination with skipped columns produces has a name.

> **Definition 2.25 (Echelon form, pivot columns, free columns).** A matrix is in (row) echelon form if every zero row lies below every nonzero row, and the first nonzero entry of each nonzero row lies strictly to the right of the first nonzero entry of the row above. These first nonzero entries are the pivots. A column that contains a pivot is a pivot column; every other column is a free column, and its variable is a free variable.

Elimination with row exchanges, moving to the next column whenever a column has no nonzero entry at or below the current row, brings every matrix to echelon form. In the example above the pivot columns are columns 1 and 3 and the free column is column 2. This split is the key to Day 5.

### 5. What the pivots tell you

> **Theorem 2.26 (Pivots decide the number of solutions).** Let $A$ be $n\times n$ and reduce it to echelon form by elimination with row exchanges.
>
> (a) If there are $n$ pivots, then $Ax=b$ has exactly one solution for every $b\in\mathbb{R}^n$.
>
> (b) If there are fewer than $n$ pivots, then $Ax=b$ has no solution for some $b$, and infinitely many solutions for every other $b$.
>
> In case (b), which case occurs for a given $b$ is read from the zero rows: no solution exactly when some zero row has a nonzero right-hand side $c$, an equation $0=c$.

*Proof.* By Lemma 2.20 the reduced system has the same solutions as $Ax=b$. (a) With $n$ pivots in $n$ columns, every column is a pivot column and the echelon form is upper triangular with nonzero diagonal. Back-substitution then determines $x_n$, then $x_{n-1}$, and so on, each uniquely, whatever the right-hand side. (b) With $r<n$ pivots, the last $n-r$ rows of the echelon form are zero. If one of them has right-hand side $c\neq0$, it reads $0=c$ and there is no solution. Otherwise there are $n-r\ge1$ free variables; each can be set to any value and back-substitution then fixes the pivot variables, which gives infinitely many solutions. A $b$ with no solution exists: start from the reduced system with right-hand side $e_n$ (last row $0=1$) and undo the row operations (Lemma 2.20) to obtain the $b$ that leads to it. $\square$

So for square $A$ the existence of a solution for every $b$ and its uniqueness come together. A square matrix with $n$ nonzero pivots is called *invertible* or *nonsingular*; Week 3 constructs its inverse. A square matrix with fewer than $n$ pivots is *singular*.

> **Proposition 2.27 (Determinant from the pivots).** If elimination on an $n\times n$ matrix $A$ uses $s$ row exchanges and only operations (R1) and (R2), and ends with an upper-triangular $U$, then $\det A=(-1)^s\,u_{11}u_{22}\cdots u_{nn}$. When $A$ has $n$ pivots these diagonal entries are the pivots; otherwise one of them is $0$ and $\det A=0$. (Stated without proof; the determinant of an $n\times n$ matrix is defined in Week 3.)

In the example of Section 2: $2\cdot1\cdot2=4=\det A$, and a zero pivot means a zero determinant, which matches Day 2's picture of columns that collapse. For a $2\times2$ matrix with $a\neq0$ you can check it against Definition 2.16: the pivots are $a$ and $d-\frac{c}{a}b$, and their product is $ad-bc$.

### 6. Check it by computer

```python
import numpy as np

A = np.array([[2.0, 1, 1], [4, 3, 3], [8, 7, 9]])
b = np.array([5.0, 13, 31])
n = 3
L, U = np.eye(n), A.copy()
for j in range(n - 1):                      # for each pivot column
    for i in range(j + 1, n):
        L[i, j] = U[i, j] / U[j, j]         # the multiplier
        U[i] -= L[i, j] * U[j]              # row operation
print(L, U, sep="\n")
print(np.allclose(L @ U, A), np.linalg.solve(A, b))   # True, [1. 2. 1.]
```

The loop is the whole algorithm: it stores each multiplier in $L$ and leaves $U$ behind. Real libraries add row exchanges and take care about rounding (Week 3).

## Today's work

<!-- plan:start -->
**Watch:** W02V6 and W02V7. **Read:** W02R3. Practice: 18.06SC session 1.2 problems and solutions; Paul's augmented-matrix problems.

**Task.** Solve by elimination and back-substitution
$$x+2y+z=2,\qquad 3x+8y+z=12,\qquad 4y+z=2.$$
(a) Write the row operations and the pivots. (b) Give the solution and check it in all three equations. (c) Write the elimination steps as multiplication by a lower-triangular matrix.

**Check.** (a) Subtract $3\times$ row 1 from row 2, then $2\times$ row 2 from row 3; the pivots are $1$, $2$, $5$. (b) $(x,y,z)=(2,1,-2)$: $2+2-2=2$, $6+8-2=12$, $4-2=2$. (c) $L=\begin{pmatrix}1&0&0\\3&1&0\\0&2&1\end{pmatrix}$ and the upper-triangular result is $U=\begin{pmatrix}1&2&1\\0&2&-2\\0&0&5\end{pmatrix}$, with $LU$ equal to the original matrix.

**Keep:** The pivot list and the statement "row operations are left multiplications".
<!-- plan:end -->

## Practice with solutions

Work each problem on paper before opening the solution.

**A1 (routine).** Solve $2x+3y=8$, $4x+5y=14$ by elimination. Give the multiplier and the pivots, and check.

<details markdown="1">
<summary>Solution</summary>

The multiplier is $\ell_{21}=4/2=2$. Row 2 minus $2\times$ row 1 gives $-y=-2$. The pivots are $2$ and $-1$. So $y=2$ and $2x+6=8$ gives $x=1$. Check: $2+6=8$ and $4+10=14$.

</details>

**A2 (routine).** Solve $x+y+z=6$, $2x+3y+z=11$, $x+2y+4z=17$. Write $L$ and $U$ and verify that $LU$ reproduces the matrix of coefficients.

<details markdown="1">
<summary>Solution</summary>

$R_2-2R_1$: $(0,1,-1\mid-1)$. $R_3-R_1$: $(0,1,3\mid11)$. Then $R_3-R_2$: $(0,0,4\mid12)$. Pivots $1,1,4$. Back-substitution: $z=3$, $y=-1+3=2$, $x=6-2-3=1$. Check: $1+2+3=6$, $2+6+3=11$, $1+4+12=17$. The multipliers are $\ell_{21}=2$, $\ell_{31}=1$, $\ell_{32}=1$, so $L=\begin{pmatrix}1&0&0\\2&1&0\\1&1&1\end{pmatrix}$ and $U=\begin{pmatrix}1&1&1\\0&1&-1\\0&0&4\end{pmatrix}$. Row 3 of $LU$: $1(1,1,1)+1(0,1,-1)+1(0,0,4)=(1,2,4)$, which is row 3 of the matrix.

</details>

**B1 (standard).** Solve $3y+z=7$, $x+y+z=4$, $x+2y+3z=9$. The first equation has no $x$. List the exchange, the multipliers, the pivots and the solution, and check.

<details markdown="1">
<summary>Solution</summary>

Exchange rows 1 and 2: $(1,1,1\mid4)$, $(0,3,1\mid7)$, $(1,2,3\mid9)$. Subtract row 1 from row 3: $(0,1,2\mid5)$. The multiplier for row 3 against the second pivot $3$ is $\tfrac13$: $R_3-\tfrac13R_2=(0,0,\tfrac53\mid5-\tfrac73)=(0,0,\tfrac53\mid\tfrac83)$. The pivots are $1$, $3$, $\tfrac53$. Then $z=\tfrac85$, $y=\tfrac{7-8/5}{3}=\tfrac95$, $x=4-\tfrac95-\tfrac85=\tfrac35$. Check in the original: $3\cdot\tfrac95+\tfrac85=7$, $\tfrac35+\tfrac95+\tfrac85=4$, $\tfrac35+\tfrac{18}5+\tfrac{24}5=9$.

</details>

**C1 (stretch: a parameter).** For which $k$ does elimination on $\begin{pmatrix}1&2\\3&k\end{pmatrix}x=b$ fail to produce two pivots? For that $k$ find which $b=(b_1,b_2)^\top$ give a solution, and describe the solutions for $b=(1,3)^\top$.

<details markdown="1">
<summary>Solution</summary>

$R_2-3R_1$ gives $(0,k-6\mid b_2-3b_1)$, so the second pivot is $k-6$ and it vanishes for $k=6$. Then the last equation is $0=b_2-3b_1$, so a solution exists exactly when $b_2=3b_1$ (the right-hand side lies along the column $(1,3)^\top$). For $b=(1,3)^\top$ this holds and $x+2y=1$ is the only condition, so the solutions are $(1-2t,\,t)^\top$, a line.

</details>

**D1 (find the error).** A student eliminates $x+2y=5$, $3x+4y=11$ as follows: "$R_2-3R_1$: $(0,-2\mid11-5)=(0,-2\mid6)$, so $y=-3$ and $x=11$." Find the mistake by substituting, then correct it.

<details markdown="1">
<summary>Solution</summary>

Substituting into the second original equation: $3\cdot11+4(-3)=21\neq11$. The student subtracted $3R_1$ from the left side of row 2 but only $1R_1$ from the right side. The whole row, including the right-hand side, is multiplied by $3$: $11-15=-4$. Then $-2y=-4$, $y=2$ and $x=5-4=1$. Check: $1+4=5$, $3+8=11$.

</details>

**E1 (transfer: reuse of a factorisation).** The matrix $A=\begin{pmatrix}2&1\\6&5\end{pmatrix}$ factors as $LU$ with $L=\begin{pmatrix}1&0\\3&1\end{pmatrix}$ and $U=\begin{pmatrix}2&1\\0&2\end{pmatrix}$. Use it to solve $Ax=b$ for $b=(3,13)^\top$ and for $b=(1,3)^\top$ without eliminating again.

<details markdown="1">
<summary>Solution</summary>

First check $LU$: row 2 is $3(2,1)+(0,2)=(6,5)$. For $b=(3,13)^\top$: $Ly=b$ gives $y_1=3$, $y_2=13-9=4$; then $Ux=y$ gives $x_2=2$ and $2x_1+2=3$, so $x=(\tfrac12,2)^\top$. For $b=(1,3)^\top$: $y=(1,0)^\top$, $x_2=0$, $x_1=\tfrac12$, so $x=(\tfrac12,0)^\top$. Check the second: $6\cdot\tfrac12=3$.

</details>

## Common mistakes

- **Changing only the left side.** Every row operation is applied to the whole row, including the right-hand side. A sign of this slip: the solution fails in the original equations.
- **Dividing by the wrong number for the multiplier.** The multiplier is the entry to remove divided by the pivot above it. A sign: the entry you meant to clear is not zero afterwards.
- **Skipping the check.** Substitute the answer into all the original equations, not the reduced ones. Only this catches a slip made early.
- **Giving up at a zero pivot.** First look below for a nonzero entry and exchange rows. Only if every entry below is zero, move to the next column.
- **Mixing the order in $L$.** The multipliers sit directly in $L$ only when the inverses are multiplied in the order $E_{21}^{-1}E_{31}^{-1}E_{32}^{-1}$. A sign: $LU$ does not reproduce $A$.

## Why it matters

Solving a linear system is the basic operation behind fitting a model, computing a robot's controller gains and advancing an implicit simulation by one step (Train, Ctrl, Sim). In practice the factorisation $A=LU$ is computed once and reused for many right-hand sides, which is cheaper than eliminating again each time. A pivot that is very small compared with the entries below it makes rounding errors large, which is why numerical libraries exchange rows even when the pivot is not zero (Week 3 returns to this). A system with a missing pivot is the signal that an inverse does not exist, which matters for any calibration step that solves for parameters (Rob).

## Self-test

1. Why does replacing $E_2$ by $E_2-\ell E_1$ leave the solutions unchanged?
2. For $\begin{pmatrix}1&1\\1&1\end{pmatrix}x=b$, how many pivots are there after elimination, and what is the last row of the reduced system?
3. What are the entries of $L$ below the diagonal?
4. A reduced system ends with the row $(0,0,0\mid2)$. What does that say?
5. What do you do when the pivot position holds $0$ and a lower row has a nonzero entry in that column?

<details markdown="1">
<summary>Answers</summary>

1. The step can be undone by adding $\ell E_1$ back, so any solution of the old system solves the new one and conversely.
2. One pivot. The last row is $(0,0\mid b_2-b_1)$.
3. The multipliers $\ell_{ij}$ used to clear the entry in row $i$, column $j$.
4. The equation $0=2$ cannot hold, so the system has no solution.
5. Exchange the two rows, then continue.

</details>

## Teacher's notes

<details markdown="1">
<summary>Teacher's notes</summary>

**Emphasise.** Elimination is reversible, which is why it is safe, and the method never needs anything but "subtract a multiple of one row from another". The three outcomes (one, none, many) are visible in the pivots, and they connect to Day 2's pictures of crossing, parallel and coinciding lines.

**Board plan (about 30 minutes).** Do the $3\times3$ example of Section 2 in full on the board, circling each pivot and writing each multiplier beside its row. Then write $E_{21}$ and show the row-2 weights $(-2,1,0)$. Draw Figure 2.5 and attach a row of the reduced system to each panel. Do the singular example last, with $b_3=11$ and $b_3=12$ side by side.

**Ask.** Ask what the next step is before each operation, so students rehearse the algorithm. Ask whether swapping the order of two elimination steps could change the answer (it changes $E$ but not the solution). Ask why $U$ must be checked by substituting into the original system.

**Spot the misconception.** Watch for the operation applied only to the coefficients. Ask a student whose answer fails the check to find the first row where the right-hand side no longer matches.

**If time is short.** Do Section 2, the pivot summary in Section 5 and A1; read Section 3 aloud as a story and set the $LU$ check (A2, E1) for homework.

</details>

## Go further

- Eliminate on $\begin{pmatrix}1&2&0\\2&5&1\\0&3&4\end{pmatrix}$ without a right-hand side, write the multipliers into $L$ and check that $LU$ equals the matrix.
- Show that $E_{21}^{-1}$ is $E_{21}$ with the sign of the multiplier changed, by multiplying them.
- Compare the pivots of a matrix with its determinant for three matrices of your own, using W02V6 as a guide to the method.
