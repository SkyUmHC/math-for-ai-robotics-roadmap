# Day 3: Gram-Schmidt and the QR Factorisation

**Today's question.** How do you replace the columns of a matrix by perpendicular unit vectors that span the same space, and what does that do to the matrix and to least squares?

**By the end of today you can:**

- apply Gram-Schmidt: subtract from each vector its projections onto the earlier $q$'s, then normalise;
- write $A=QR$, reading $R$ from the dot products $r_{ij}=q_i\cdot a_j$, and explain why $R$ is upper triangular with a positive diagonal;
- check $Q^\top Q=I$ and $QR=A$ on a worked example;
- solve a least-squares problem by $R\hat{x}=Q^\top b$ and compare it with the normal equations;
- recognise a zero remainder in Gram-Schmidt as a sign that the columns are dependent.

**You need.** Day 1 (projection onto a line) and Day 2 (least squares, $A^\top A$). Week 2, Day 1 (dot product, norm, unit vectors), Day 3 (back substitution for a triangular system) and Day 4 (matrix products).

## Study notes

### 1. Why perpendicular unit vectors are worth having

> **Definition 3.14 (Orthonormal set, orthogonal matrix).** Vectors $q_1,\dots,q_n\in\mathbb{R}^m$ are orthonormal if $q_i\cdot q_j=0$ for $i\neq j$ and $q_i\cdot q_i=1$. A matrix $Q\in\mathbb{R}^{m\times n}$ has orthonormal columns if its columns are orthonormal. A square matrix with orthonormal columns is called an orthogonal matrix.

Entry $(i,j)$ of $Q^\top Q$ is $q_i\cdot q_j$, so orthonormal columns mean exactly $Q^\top Q=I$. Three things become easy.

> **Proposition 3.15 (Orthonormal columns).** Let $Q\in\mathbb{R}^{m\times n}$ have orthonormal columns $q_1,\dots,q_n$. Then:
>
> (i) $Q^\top Q=I_n$, and the columns are linearly independent;
>
> (ii) if $b=c_1q_1+\dots+c_nq_n$, then $c_j=q_j\cdot b$ for each $j$;
>
> (iii) $\lVert Qx\rVert=\lVert x\rVert$ and $(Qx)\cdot(Qy)=x\cdot y$ for all $x,y\in\mathbb{R}^n$;
>
> (iv) the least-squares solution of $Qx=b$ is $\hat{x}=Q^\top b$, and the projection matrix onto $C(Q)$ is $QQ^\top$;
>
> (v) if $m=n$, then $Q^{-1}=Q^\top$, so also $QQ^\top=I$.

*Proof.* (i) is the remark above; if $Qx=0$ then $x=Q^\top Qx=0$. (ii) Take the dot product of $b$ with $q_j$: all terms vanish except $c_j\,q_j\cdot q_j=c_j$. (iii) $(Qx)\cdot(Qy)=x^\top Q^\top Qy=x^\top y$; take $y=x$ for the length. (iv) With $A=Q$ the normal equations read $Q^\top Q\hat{x}=Q^\top b$, that is $\hat{x}=Q^\top b$, and $P=Q(Q^\top Q)^{-1}Q^\top=QQ^\top$ (Proposition 3.13). (v) By (i) a square $Q$ has independent columns, so it is invertible; multiply $Q^\top Q=I$ on the right by $Q^{-1}$. $\square$

So coordinates are dot products, with no system to solve; lengths and angles are kept; and projecting onto the span is the sum of the Day 1 projections onto each $q_j$, since $QQ^\top b=\sum_j(q_j\cdot b)\,q_j$. Given an arbitrary independent set $a_1,\dots,a_n$, Gram-Schmidt builds such a $Q$ with the same span.

### 2. The recipe

Start with $q_1=a_1/\lVert a_1\rVert$. For $a_2$, remove the part that points along $q_1$ (Day 1: the projection is $(q_1\cdot a_2)\,q_1$, since $q_1$ has length $1$), and normalise what is left:
$$a_2'=a_2-(q_1\cdot a_2)\,q_1,\qquad q_2=\frac{a_2'}{\lVert a_2'\rVert}.$$
Figure 3.3 shows it in the plane. In general, for $k=1,\dots,n$:
$$a_k'=a_k-\sum_{j<k}(q_j\cdot a_k)\,q_j,\qquad q_k=\frac{a_k'}{\lVert a_k'\rVert}.$$
In words: subtract the projection onto the earlier $q$'s, then normalise.

![Two vectors a1 and a2 in the plane, the unit vector q1 along a1, the part of a2 along q1, the perpendicular remainder drawn dashed, and the unit vector q2 along that remainder](../../assets/figures/w03/d3-gram-schmidt.svg)

*Figure 3.3. Gram-Schmidt on $a_1=(3,1)^\top$ and $a_2=(1,2)^\top$. The dashed remainder $a_2'$ is perpendicular to $q_1$; scaling it to length $1$ gives $q_2$.*

> **Theorem 3.16 (Gram-Schmidt).** Let $a_1,\dots,a_n\in\mathbb{R}^m$ be linearly independent. Then every remainder $a_k'$ of the recipe is nonzero, the vectors $q_1,\dots,q_n$ are orthonormal, and for each $k=1,\dots,n$,
>
> $$\operatorname{span}\{q_1,\dots,q_k\}=\operatorname{span}\{a_1,\dots,a_k\}.$$

*Proof.* Induction on $k$. For $k=1$, $a_1\neq0$ (an independent set contains no zero vector), so $q_1=a_1/\lVert a_1\rVert$ is a unit vector spanning the same line. Suppose the statement holds for $k-1$. For $i<k$,
$$q_i\cdot a_k'=q_i\cdot a_k-\sum_{j<k}(q_j\cdot a_k)\,(q_i\cdot q_j)=q_i\cdot a_k-q_i\cdot a_k=0,$$
because only the term $j=i$ survives. So $a_k'$ is perpendicular to all earlier $q$'s. If $a_k'$ were zero, $a_k$ would lie in $\operatorname{span}\{q_1,\dots,q_{k-1}\}=\operatorname{span}\{a_1,\dots,a_{k-1}\}$, contradicting independence; so $q_k=a_k'/\lVert a_k'\rVert$ is a unit vector perpendicular to $q_1,\dots,q_{k-1}$. Finally $q_k$ is a combination of $a_k$ and $q_1,\dots,q_{k-1}$, and $a_k=a_k'+\sum_{j<k}(q_j\cdot a_k)q_j$ is a combination of $q_1,\dots,q_k$, so the two spans agree. $\square$

### 3. Worked example A (rational numbers)

Let $a_1=(1,2,2)^\top$ and $a_2=(3,3,0)^\top$.

1. $\lVert a_1\rVert=3$, so $q_1=\tfrac13(1,2,2)^\top$.
2. $q_1\cdot a_2=\tfrac{3+6+0}{3}=3$, and $a_2'=a_2-3q_1=(3,3,0)^\top-(1,2,2)^\top=(2,1,-2)^\top$.
3. $\lVert a_2'\rVert=\sqrt{4+1+4}=3$, so $q_2=\tfrac13(2,1,-2)^\top$.

Check: $q_1\cdot q_2=\tfrac{2+2-4}{9}=0$, and both have length $1$.

### 4. Worked example B (with square roots)

Take $a_1=(3,1)^\top$ and $a_2=(1,2)^\top$, the vectors of Figure 3.3. Then $\lVert a_1\rVert=\sqrt{10}$ and $q_1=\tfrac1{\sqrt{10}}(3,1)^\top$. Next $q_1\cdot a_2=\tfrac{5}{\sqrt{10}}$, so the projection is $\tfrac5{\sqrt{10}}\cdot\tfrac1{\sqrt{10}}(3,1)^\top=\tfrac12(3,1)^\top=(\tfrac32,\tfrac12)^\top$ and
$$a_2'=(1,2)^\top-(\tfrac32,\tfrac12)^\top=(-\tfrac12,\tfrac32)^\top,\qquad \lVert a_2'\rVert=\sqrt{\tfrac14+\tfrac94}=\sqrt{\tfrac52}=\tfrac{\sqrt{10}}{2}.$$
So $q_2=\tfrac{1}{\sqrt{10}}(-1,3)^\top$. Check: $q_1\cdot q_2=\tfrac{-3+3}{10}=0$. Keep fractions and square roots exact until the end; rounding early spoils the perpendicularity check.

### 5. The factorisation $A=QR$

Rearrange the recipe. Since $a_k=a_k'+\sum_{j<k}(q_j\cdot a_k)q_j$ and $a_k'=\lVert a_k'\rVert\,q_k$,
$$a_k=r_{1k}q_1+\dots+r_{k-1,k}q_{k-1}+r_{kk}q_k,\qquad r_{jk}=q_j\cdot a_k\ (j<k),\quad r_{kk}=\lVert a_k'\rVert>0.$$
Each $a_k$ uses only $q_1,\dots,q_k$, so as a matrix equation $A=QR$ with $R$ **upper triangular**: the entries below the diagonal are zero.

> **Theorem 3.17 (QR factorisation).** Let $A\in\mathbb{R}^{m\times n}$ have linearly independent columns $a_1,\dots,a_n$. Then
>
> $$A=QR,$$
>
> where $Q\in\mathbb{R}^{m\times n}$ has orthonormal columns with $C(Q)=C(A)$, and $R\in\mathbb{R}^{n\times n}$ is upper triangular with positive diagonal entries. The entries are $r_{ij}=q_i\cdot a_j$ for $i\le j$, so $R=Q^\top A$, and $R$ is invertible.

*Proof.* Take $q_1,\dots,q_n$ from Theorem 3.16 and $R$ from the display above; column $k$ of $QR$ is $\sum_{j\le k}r_{jk}q_j=a_k$, so $A=QR$, and $C(Q)=C(A)$ is the case $k=n$ of Theorem 3.16. Multiplying $A=QR$ on the left by $Q^\top$ gives $Q^\top A=R$, that is $r_{ij}=q_i\cdot a_j$ for every $i,j$; for $i>j$ this is zero because $a_j$ lies in the span of $q_1,\dots,q_j$. An upper triangular matrix with nonzero diagonal entries has $n$ pivots, so back substitution solves $Rx=c$ for every $c$ (Week 2, Day 3) and $R$ is invertible. $\square$

Example A gives $R=\begin{pmatrix}q_1\cdot a_1&q_1\cdot a_2\\0&q_2\cdot a_2\end{pmatrix}=\begin{pmatrix}3&3\\0&3\end{pmatrix}$. Multiply to check: the first column of $QR$ is $3q_1=(1,2,2)^\top=a_1$; the second is $3q_1+3q_2=(1,2,2)^\top+(2,1,-2)^\top=(3,3,0)^\top=a_2$.

Example B gives $R=\begin{pmatrix}\sqrt{10}&\tfrac{\sqrt{10}}{2}\\0&\tfrac{\sqrt{10}}{2}\end{pmatrix}$. The product $r_{11}r_{22}=5$ equals the area of the parallelogram spanned by $a_1,a_2$: the base is $\lVert a_1\rVert$ and the height is $\lVert a_2'\rVert$, the length of the part of $a_2$ perpendicular to $a_1$ (Practice E1).

Adding a third vector $a_3=(0,0,3)^\top$ to Example A: $q_1\cdot a_3=2$ and $q_2\cdot a_3=-2$, so $a_3'=a_3-2q_1+2q_2=\left(\tfrac23,-\tfrac23,\tfrac13\right)^\top$, which has length $1$. Then $q_3=a_3'$ and
$$R=\begin{pmatrix}3&3&2\\0&3&-2\\0&0&1\end{pmatrix}.$$
Now $Q$ is square, $3\times3$, with $Q^\top Q=I$: it is an **orthogonal matrix** (Definition 3.14), so $Q^{-1}=Q^\top$ and $QQ^\top=I$ as well (Proposition 3.15(v)), and it preserves lengths and dot products. For the two-column $Q$ of Example A and $x=(1,2)^\top$: $Qx=\tfrac13(5,4,-2)^\top$ and $\lVert Qx\rVert^2=\tfrac{45}{9}=5=\lVert x\rVert^2$.

### 6. Least squares through $QR$

> **Corollary 3.18 (Least squares by QR).** Let $A\in\mathbb{R}^{m\times n}$ have independent columns and $A=QR$ as in Theorem 3.17, and let $b\in\mathbb{R}^m$. Then $A^\top A=R^\top R$, the least-squares solution is the unique solution of the triangular system
>
> $$R\,\hat{x}=Q^\top b,$$
>
> and the fitted vector is $p=A\hat{x}=QQ^\top b$.

*Proof.* Substitute $A=QR$ into the normal equations. $A^\top A=R^\top Q^\top QR=R^\top R$ and $A^\top b=R^\top Q^\top b$, so they read $R^\top R\,\hat{x}=R^\top Q^\top b$. The matrix $R^\top$ is invertible because $R$ is, so this is equivalent to $R\hat{x}=Q^\top b$. Then $p=QR\hat{x}=QQ^\top b$. $\square$

The system $R\hat{x}=Q^\top b$ is triangular: solve it by back substitution (Week 2, Day 3).

**Example C.** Use $A=\begin{pmatrix}1&3\\2&3\\2&0\end{pmatrix}$ (the columns of Example A) and $b=(3,0,6)^\top$. Then $Q^\top b=(q_1\cdot b,\;q_2\cdot b)=(5,-2)^\top$. Solve $\begin{pmatrix}3&3\\0&3\end{pmatrix}\hat{x}=\begin{pmatrix}5\\-2\end{pmatrix}$: the last row gives $\hat{x}_2=-\tfrac23$, and then $3\hat{x}_1-2=5$ gives $\hat{x}_1=\tfrac73$. The projection is $p=5q_1-2q_2=\left(\tfrac13,\tfrac83,\tfrac{14}{3}\right)^\top$ and $e=b-p=\left(\tfrac83,-\tfrac83,\tfrac43\right)^\top$. Check: $a_1\cdot e=\tfrac{8-16+8}{3}=0$ and $a_2\cdot e=\tfrac{24-24+0}{3}=0$. The normal equations agree: $A^\top A=\begin{pmatrix}9&9\\9&18\end{pmatrix}$, $A^\top b=(15,9)^\top$, and $\hat{x}=(\tfrac73,-\tfrac23)^\top$ solves them.

Why bother? Forming $A^\top A$ squares the sensitivity of the problem to rounding (Day 5 shows this), while $R$ has the same sensitivity as $A$. Library least-squares routines use $QR$ for that reason. (Classical Gram-Schmidt as written here can itself lose orthogonality in floating point. A reordering called modified Gram-Schmidt, which computes each $r_{ij}$ from the partly reduced vector instead of from $a_j$, is more accurate; libraries use Householder reflections, which are outside this course. The mathematics of $A=QR$ is the same, and the week's computational lab measures the difference.)

**Cost.** Count the arithmetic in the recipe for an $m\times n$ matrix. For each pair $i<j$ there is one dot product ($m$ multiplications and $m-1$ additions) and one subtraction of a multiple of $q_i$ ($2m$ operations): $4m-1$ in all. Each column also needs a norm ($2m$ operations, counting the square root as one) and $m$ divisions. With $\tfrac{n(n-1)}{2}$ pairs the total is
$$(4m-1)\,\frac{n(n-1)}{2}+3mn\;\approx\;2mn^2\quad\text{for large }n.$$

### 7. When the remainder is zero

If $a_k$ lies in the span of the earlier vectors, then $a_k'=0$ and there is nothing to normalise.

> **Proposition 3.19 (Gram-Schmidt detects dependence).** Let $a_1,\dots,a_n\in\mathbb{R}^m$ be any vectors, and run the recipe with this change: when a remainder $a_k'$ is zero, produce no $q$ and go on (the sum in $a_k'$ runs over the $q$'s produced so far). Then $a_k'=0$ exactly when $a_k\in\operatorname{span}\{a_1,\dots,a_{k-1}\}$, and the number of $q$'s produced is the rank of $A=[a_1\ \cdots\ a_n]$.

*Proof.* As in Theorem 3.16, the $q$'s produced before step $k$ are orthonormal and their span is $\operatorname{span}\{a_1,\dots,a_{k-1}\}$. If $a_k$ lies in that span, Proposition 3.15(ii) gives $a_k=\sum_j(q_j\cdot a_k)q_j$, so $a_k'=0$; conversely, if $a_k'=0$ then $a_k=\sum_j(q_j\cdot a_k)q_j$ lies in the span. At the end the $q$'s are orthonormal, hence independent (Proposition 3.15(i)), and span $C(A)$, so they form a basis of $C(A)$ and their number is $\operatorname{rank}A$. $\square$

Practice C1 is an example.

### 8. Check it by computer

```python
import numpy as np

def gram_schmidt(A):
    m, n = A.shape
    Q, R = np.zeros((m, n)), np.zeros((n, n))
    for j in range(n):
        v = A[:, j].copy()
        for i in range(j):
            R[i, j] = Q[:, i] @ A[:, j]
            v -= R[i, j] * Q[:, i]
        R[j, j] = np.linalg.norm(v)
        Q[:, j] = v / R[j, j]
    return Q, R

Q, R = gram_schmidt(np.array([[1.0, 3.0], [2.0, 3.0], [2.0, 0.0]]))
print(R)
print(np.allclose(Q.T @ Q, np.eye(2)))
```

The printed $R$ is $\begin{pmatrix}3&3\\0&3\end{pmatrix}$. The library call `np.linalg.qr` returns the same factors up to the signs of the columns of $Q$ and the rows of $R$.

## Today's work

<!-- plan:start -->
**Watch:** W03V5 and W03V6. **Read:** W03R3. Practice: 18.06SC session 2.4 problems and solutions.

**Task.** Let $a_1=(1,1,0)^\top$ and $a_2=(1,0,1)^\top$. (a) Apply Gram-Schmidt to get orthonormal $q_1$, $q_2$. (b) Find the upper-triangular $R$ with $A=QR$. (c) Check $q_1\cdot q_2=0$.

**Check.** (a) $q_1=\frac1{\sqrt2}(1,1,0)^\top$. Subtracting $(q_1\cdot a_2)q_1=\frac12(1,1,0)^\top$ from $a_2$ leaves $(\tfrac12,-\tfrac12,1)^\top$ of length $\sqrt{1.5}$, so $q_2=\frac{1}{\sqrt{1.5}}(\tfrac12,-\tfrac12,1)^\top$. (b) $R=\begin{pmatrix}\sqrt2&\frac1{\sqrt2}\\0&\sqrt{1.5}\end{pmatrix}\approx\begin{pmatrix}1.414&0.707\\0&1.225\end{pmatrix}$. (c) $\tfrac12-\tfrac12+0=0$ up to the common factor.

**Keep:** The recipe "subtract the projection onto earlier $q$'s, then normalise" and the shape of $R$.
<!-- plan:end -->


## Practice with solutions

Work each problem on paper before opening the solution.

**A1 (routine).** Apply Gram-Schmidt to $a_1=(1,1,1,1)^\top$ and $a_2=(1,2,3,4)^\top$. Give $q_1$, $q_2$ and $R$, and check $q_1\cdot q_2=0$.

<details markdown="1">
<summary>Solution</summary>

$\lVert a_1\rVert=2$, so $q_1=\tfrac12(1,1,1,1)^\top$ and $r_{11}=2$. Then $r_{12}=q_1\cdot a_2=\tfrac{10}{2}=5$ and $a_2'=a_2-5q_1=\left(-\tfrac32,-\tfrac12,\tfrac12,\tfrac32\right)^\top$, with $\lVert a_2'\rVert^2=\tfrac94+\tfrac14+\tfrac14+\tfrac94=5$. So $r_{22}=\sqrt5$ and $q_2=\tfrac{1}{2\sqrt5}(-3,-1,1,3)^\top$. $R=\begin{pmatrix}2&5\\0&\sqrt5\end{pmatrix}$. Check: $q_1\cdot q_2=\tfrac{-3-1+1+3}{4\sqrt5}=0$.

</details>

**A2 (routine: read off $R$).** Let $Q=\tfrac13\begin{pmatrix}2&1\\2&-2\\1&2\end{pmatrix}$ and $A=\begin{pmatrix}2&5\\2&2\\1&4\end{pmatrix}$. Check that $Q$ has orthonormal columns, compute $R=Q^\top A$, and verify $QR=A$.

<details markdown="1">
<summary>Solution</summary>

The columns have length $\tfrac{\sqrt{4+4+1}}{3}=1$ and $\tfrac{\sqrt{1+4+4}}{3}=1$, and their dot product is $\tfrac{2-4+2}{9}=0$. The entries of $R$: $q_1\cdot a_1=\tfrac{4+4+1}{3}=3$, $q_1\cdot a_2=\tfrac{10+4+4}{3}=6$, $q_2\cdot a_1=\tfrac{2-4+2}{3}=0$, $q_2\cdot a_2=\tfrac{5-4+8}{3}=3$. So $R=\begin{pmatrix}3&6\\0&3\end{pmatrix}$, which is upper triangular with positive diagonal. Check: the second column of $QR$ is $6q_1+3q_2=\tfrac13(12+3,\;12-6,\;6+6)^\top=(5,2,4)^\top=a_2$, and the first is $3q_1=(2,2,1)^\top=a_1$.

</details>

**B1 (standard: least squares by $QR$).** Use the $Q$ and $R$ of A1 to fit a line $y=C+Dt$ at $t=1,2,3,4$ to $y=(2,3,5,6)^\top$. Confirm with the normal equations.

<details markdown="1">
<summary>Solution</summary>

Here $A=[a_1\ a_2]$ has columns ones and $t$. $q_1\cdot b=\tfrac{16}{2}=8$ and $q_2\cdot b=\tfrac{-6-3+5+18}{2\sqrt5}=\tfrac{7}{\sqrt5}$. Solve $R\hat{x}=Q^\top b$: $\sqrt5\,\hat{x}_2=\tfrac7{\sqrt5}$ gives $\hat{x}_2=\tfrac75$, and $2\hat{x}_1+5\cdot\tfrac75=8$ gives $\hat{x}_1=\tfrac12$. The line is $y=\tfrac12+\tfrac75t$. Normal equations: $A^\top A=\begin{pmatrix}4&10\\10&30\end{pmatrix}$, $A^\top b=(16,47)^\top$; then $4C+10D=16$ and $10C+30D=47$ give $D=\tfrac{47\cdot4-160}{4\cdot30-100}=\tfrac{28}{20}=\tfrac75$ and $C=\tfrac12$, the same.

</details>

**C1 (stretch: dependent vectors).** Run Gram-Schmidt on $a_1=(1,0,1)^\top$, $a_2=(0,1,1)^\top$, $a_3=(1,1,2)^\top$. What happens at the third step, and why?

<details markdown="1">
<summary>Solution</summary>

$q_1=\tfrac1{\sqrt2}(1,0,1)^\top$. $q_1\cdot a_2=\tfrac1{\sqrt2}$, so $a_2'=(0,1,1)^\top-\tfrac12(1,0,1)^\top=\left(-\tfrac12,1,\tfrac12\right)^\top$ with $\lVert a_2'\rVert^2=\tfrac32$; $q_2=a_2'/\sqrt{3/2}$. For $a_3$: $q_1\cdot a_3=\tfrac3{\sqrt2}$ and $q_2\cdot a_3=\tfrac{3/2}{\sqrt{3/2}}=\sqrt{\tfrac32}$. So $a_3'=(1,1,2)^\top-\tfrac32(1,0,1)^\top-\left(-\tfrac12,1,\tfrac12\right)^\top=(0,0,0)^\top$. The remainder is zero because $a_3=a_1+a_2$ lies in the span of the first two vectors. Only two nonzero remainders appeared, so the matrix has rank $2$.

</details>

**D1 (find the error).** A student orthogonalises $a_1=(1,1)^\top$ and $a_2=(1,0)^\top$ by writing $a_2'=a_2-(a_1\cdot a_2)\,a_1=(0,-1)^\top$. Show that this is wrong and give the correct $a_2'$.

<details markdown="1">
<summary>Solution</summary>

Check perpendicularity: $a_1\cdot a_2'=-1\neq0$. The formula $(q\cdot a_2)\,q$ is a projection only when $q$ has length $1$. With $a_1$ unnormalised the projection is $\dfrac{a_1\cdot a_2}{a_1\cdot a_1}a_1=\tfrac12(1,1)^\top$, so $a_2'=(1,0)^\top-\tfrac12(1,1)^\top=\left(\tfrac12,-\tfrac12\right)^\top$, and $a_1\cdot a_2'=0$. Either normalise first or divide by $a_1\cdot a_1$.

</details>

**E1 (transfer: area).** For $a_1=(4,3)^\top$ and $a_2=(1,7)^\top$, find $R$ by Gram-Schmidt and show that $r_{11}r_{22}=\lvert\det[a_1\ a_2]\rvert$, where $\det\begin{pmatrix}a&b\\c&d\end{pmatrix}=ad-bc$.

<details markdown="1">
<summary>Solution</summary>

$\lVert a_1\rVert=5$, $q_1=\tfrac15(4,3)^\top$, $r_{12}=q_1\cdot a_2=\tfrac{4+21}{5}=5$. Then $a_2'=(1,7)^\top-5q_1=(1,7)^\top-(4,3)^\top=(-3,4)^\top$, which is perpendicular to $a_1$ ($-12+12=0$) and has length $5$. So $R=\begin{pmatrix}5&5\\0&5\end{pmatrix}$ and $r_{11}r_{22}=25$. The matrix with columns $a_1,a_2$ is $\begin{pmatrix}4&1\\3&7\end{pmatrix}$ with determinant $28-3=25$. The area of the parallelogram is base times height: $\lVert a_1\rVert\cdot\lVert a_2'\rVert=5\cdot5$.

</details>

## Common mistakes

- **Subtracting the projection without normalising $q_1$ first.** The projection $(q\cdot a)\,q$ needs $\lVert q\rVert=1$. Notice it when the new vector is not perpendicular to the old one, so always run the dot-product check.
- **Forgetting to normalise at the end of a step.** The vector $a_k'$ is perpendicular but not of length $1$. Notice it when $Q^\top Q$ has diagonal entries other than $1$.
- **Subtracting projections onto the $a$'s instead of the $q$'s.** The $a$'s are not perpendicular to each other, so the subtracted pieces overlap. Use the finished $q$'s.
- **Putting entries in $R$ below the diagonal, or a negative diagonal.** The diagonal entries are lengths and are positive; below the diagonal everything is zero.
- **Rounding too early.** Decimal approximations of $\tfrac1{\sqrt2}$ make $q_1\cdot q_2$ come out near zero rather than equal to it. Keep exact forms in hand calculations.

## Why it matters

Library routines solve least-squares problems through a QR factorisation because it avoids the rounding trouble of $A^\top A$ (Train, Sim). The idea "subtract what is already explained, keep the rest" returns in Week 17 as projection onto an orthonormal family of sines and cosines, and orthogonal matrices are the rotations and reflections of Week 16 (Rob).

## Self-test

1. What does $Q^\top Q=I$ say about the columns of $Q$?
2. Why is $R$ upper triangular?
3. If $Q$ is square with orthonormal columns, what is $Q^{-1}$?
4. In $A=QR$, how do you compute $r_{23}$?
5. What does it mean if $a_k'=0$ in the recipe?
6. Why does $R\hat{x}=Q^\top b$ replace the normal equations?

<details markdown="1">
<summary>Answers</summary>

1. They are perpendicular to each other and each has length $1$.
2. The vector $a_k$ is built only from $q_1,\dots,q_k$, so it has no component along $q_{k+1},\dots$; the entries below the diagonal are zero.
3. $Q^{-1}=Q^\top$.
4. $r_{23}=q_2\cdot a_3$.
5. $a_k$ lies in the span of $a_1,\dots,a_{k-1}$: the columns are dependent.
6. Because $A^\top A=R^\top R$ and $A^\top b=R^\top Q^\top b$; cancelling the invertible $R^\top$ leaves $R\hat{x}=Q^\top b$, a triangular system.

</details>

## Teacher's notes

<details markdown="1">
<summary>Teacher's notes</summary>

**Emphasise.** Gram-Schmidt is Day 1 repeated: each step projects onto what has been built so far and keeps the perpendicular remainder. Draw Figure 3.3 and ask students to name every vector in terms of Day 1. The matrix statement $A=QR$ is a bookkeeping device: $R$ stores the dot products that were computed anyway.

**Board plan (about 25 minutes around the Read block).** Run Example A on the board with fractions only. Fill in $R$ as the numbers appear, so students see that it costs nothing extra. Then write $A^\top A=R^\top R$ and cancel to get $R\hat{x}=Q^\top b$.

**Ask.** What is $Q^\top Q$ when $Q$ is $5\times3$? What is $QQ^\top$, and why is it not $I$? (It is the projection onto the column space.) What would $r_{22}=0$ tell you?

**Spot the misconception.** A student whose $q_2$ is not perpendicular to $q_1$ has almost always forgotten to normalise $q_1$ first or has projected onto $a_1$ with the wrong denominator. Ask for the dot-product check before they go on. Students who put $R$ lower triangular have the indices of $r_{jk}$ reversed.

**If time is short.** Do Examples A and C in class, and A2, B1 and D1. Leave C1 and E1 for Day 7. Do not cut the least-squares application; it connects Day 3 to Day 2.

</details>

## Go further

- Show that the product of two orthogonal matrices is orthogonal, and that the columns of an orthogonal matrix are an orthonormal basis of $\mathbb{R}^n$.
- Show that $QQ^\top$ is the projection matrix onto the column space of $Q$ when $Q$ is $m\times n$ with $m>n$: it is symmetric, and $(QQ^\top)^2=QQ^\top$.
- Resource W03R3 notes that the section on orthogonal sets does not contain the factorisation $A=QR$; compare the statement above with Lecture 17 (W03V5).
