# Day 2: Matrices as Maps and the Row and Column Pictures

**Today's question.** What does a matrix do to a vector, and how do you see that action both as a set of dot products and as a combination of columns?

**By the end of today you can:**

- compute $Ax$ two ways, by rows (dot products) and by columns (a linear combination of the columns), and check one against the other;
- read off from the columns of a matrix where the basis vectors $e_1,e_2$ go, and build the matrix of a rotation, a scaling or a shear;
- compute a $2\times2$ determinant and say what it does to areas and orientation;
- draw the row picture and the column picture of a $2\times2$ system and read off the solution from each;
- explain what has happened to the pictures when the determinant is zero.

**You need.** The dot product (Week 2, Day 1) and, from Week 1, the sine and cosine on the unit circle (Day 2).

## Study notes

### 1. A matrix is a machine

An $m\times n$ matrix $A$ is a rectangular table of real numbers $a_{ij}$ with $m$ rows and $n$ columns; $a_{ij}$ sits in row $i$ and column $j$. Its real job is to act: it takes a vector $x\in\mathbb{R}^n$ and produces a vector $Ax\in\mathbb{R}^m$. A layer of a neural network, a change of coordinates and a rotation of a robot arm are all matrices acting on vectors. Write $a_1,\dots,a_n\in\mathbb{R}^m$ for the columns of $A$ and $r_1^\top,\dots,r_m^\top$ for its rows, with $r_i\in\mathbb{R}^n$.

> **Definition 2.12 (Matrix-vector product).** For an $m\times n$ matrix $A=(a_{ij})$ and $x\in\mathbb{R}^n$, the product $Ax\in\mathbb{R}^m$ has entries
>
> $$(Ax)_i=\sum_{j=1}^{n}a_{ij}x_j,\qquad i=1,\dots,m.$$

The product is defined only when the number of entries of $x$ equals the number of columns of $A$. The single formula can be read in two ways.

> **Proposition 2.13 (Row picture and column picture).** For an $m\times n$ matrix $A$ with rows $r_i^\top$ and columns $a_j$, and $x\in\mathbb{R}^n$:
>
> (a) by rows, $(Ax)_i=r_i\cdot x$ for each $i$;
>
> (b) by columns, $Ax=x_1a_1+x_2a_2+\dots+x_na_n$.

*Proof.* (a) Row $i$ of $A$ is $(a_{i1},\dots,a_{in})$, and its dot product with $x$ is $\sum_ja_{ij}x_j$. (b) Entry $i$ of $\sum_jx_ja_j$ is $\sum_jx_ja_{ij}$, the same sum. $\square$

The proof says that the two ways of computing $Ax$ are the same arithmetic, reorganised. Take
$$A=\begin{pmatrix}1&-1\\2&1\\0&3\end{pmatrix},\qquad x=\begin{pmatrix}4\\-2\end{pmatrix}.$$

*By rows.* Entry $i$ of $Ax$ is the dot product of row $i$ with $x$:
$$Ax=\begin{pmatrix}1\cdot4+(-1)(-2)\\2\cdot4+1\cdot(-2)\\0\cdot4+3\cdot(-2)\end{pmatrix}=\begin{pmatrix}6\\6\\-6\end{pmatrix}.$$

*By columns.* $Ax$ is the combination of the columns of $A$ with the entries of $x$ as the weights:
$$Ax=x_1a_1+x_2a_2=4\begin{pmatrix}1\\2\\0\end{pmatrix}-2\begin{pmatrix}-1\\1\\3\end{pmatrix}=\begin{pmatrix}4+2\\8-2\\0-6\end{pmatrix}=\begin{pmatrix}6\\6\\-6\end{pmatrix}.$$

The two results agree, as Proposition 2.13 says they must: the first entry $1\cdot4+(-1)(-2)$ in the row view is the sum of the first entries of $4a_1$ and $-2a_2$ in the column view. Use one as a check on the other. The column view is the one to hold on to, because it says that **$Ax$ is always a linear combination of the columns of $A$**, and so everything $A$ can produce lies in the span of its columns (Day 5).

### 2. Linearity

> **Definition 2.14 (Linear map).** A map $T:\mathbb{R}^n\to\mathbb{R}^m$ is linear if for all $x,y\in\mathbb{R}^n$ and all $c\in\mathbb{R}$,
>
> $$T(x+y)=T(x)+T(y),\qquad T(cx)=c\,T(x).$$

In words: the image of a sum is the sum of the images, and doubling the input doubles the output. Every matrix gives a linear map: by Proposition 2.13(b), $A(x+y)=\sum(x_j+y_j)a_j=\sum x_ja_j+\sum y_ja_j=Ax+Ay$, and $A(cx)=c\,(Ax)$ by the same idea. Consequences: $A0=0$, lines through the origin go to lines through the origin (or to the point $0$), and a grid of equally spaced parallel lines goes to a grid of equally spaced parallel lines (or collapses).

### 3. The columns are the images of the basis vectors

Let $e_j$ be the vector with $1$ in position $j$ and zeros elsewhere; $e_1,\dots,e_n$ are the *standard basis vectors* of $\mathbb{R}^n$. Then $Ae_j=a_j$: *the $j$th column of $A$ is where $e_j$ goes.* This works backwards too.

> **Theorem 2.15 (Matrices are the linear maps).** Every $m\times n$ matrix $A$ defines a linear map $x\mapsto Ax$ from $\mathbb{R}^n$ to $\mathbb{R}^m$. Conversely, for every linear map $T:\mathbb{R}^n\to\mathbb{R}^m$ there is exactly one $m\times n$ matrix $A$ with $T(x)=Ax$ for all $x$, namely the matrix with columns $a_j=T(e_j)$.

*Proof.* The first part was shown in Section 2. For the converse, write $x=\sum_jx_je_j$. Linearity gives
$$T(x)=\sum_jx_j\,T(e_j)=\sum_jx_ja_j=Ax$$
by Proposition 2.13(b). If also $T(x)=Bx$ for all $x$, then the $j$th column of $B$ is $Be_j=T(e_j)=a_j$ for every $j$, so $B=A$. $\square$

A linear map is completely known once you know what it does to the standard basis.

**Worked example 1 (a rotation).** Rotate the plane counterclockwise by the angle $\theta$. Then $e_1=(1,0)^\top$ goes to the point of the unit circle at angle $\theta$, namely $(\cos\theta,\sin\theta)^\top$. The vector $e_2$ sits $90^\circ$ ahead of $e_1$, so it goes to the point at angle $\theta+90^\circ$, which is $(-\sin\theta,\cos\theta)^\top$ (Week 1, Day 2). So
$$R_\theta=\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix}.$$
For $\theta=60^\circ$: $R=\begin{pmatrix}1/2&-\sqrt3/2\\\sqrt3/2&1/2\end{pmatrix}$, and $R(2,0)^\top=(1,\sqrt3)^\top$. The length is unchanged: $\sqrt{1+3}=2$. A rotation moves vectors without stretching them.

**Worked example 2 (images of the basis).** Suppose a linear map sends $e_1\mapsto(2,1)^\top$ and $e_2\mapsto(-1,3)^\top$. Then its matrix is $\begin{pmatrix}2&-1\\1&3\end{pmatrix}$ and, for $x=(3,-2)^\top$, $Ax=3(2,1)^\top-2(-1,3)^\top=(8,-3)^\top$.

Other maps you will meet: a scaling $\mathrm{diag}(2,3)$ stretches the axes by $2$ and $3$; a reflection in the horizontal axis is $\mathrm{diag}(1,-1)$; a shear $\begin{pmatrix}1&1\\0&1\end{pmatrix}$ keeps $e_1$ fixed and sends $e_2$ to $(1,1)^\top$, sliding the plane sideways.

### 4. The determinant of a $2\times2$ matrix: area scaling

The map $A=\begin{pmatrix}a&b\\c&d\end{pmatrix}$ sends the unit square, with sides $e_1,e_2$, to the parallelogram with sides $a_1=(a,c)^\top$ and $a_2=(b,d)^\top$. How large is its area?

> **Definition 2.16 (Determinant of a $2\times2$ matrix).** For $A=\begin{pmatrix}a&b\\c&d\end{pmatrix}$ with real entries, $\det A=ad-bc$.

The determinant is the product of the main diagonal minus the product of the other diagonal. Its meaning is geometric.

> **Proposition 2.17 (Determinant and area).** The parallelogram spanned by the columns $a_1=(a,c)^\top$ and $a_2=(b,d)^\top$ of a real $2\times2$ matrix $A$ has area $\lvert\det A\rvert$.

*Proof.* If $a_1=0$ the parallelogram is flat and $\det A=0$, so let $a_1\neq0$. Area is base times height. Take $a_1$ as the base, of length $\lVert a_1\rVert$. A vector perpendicular to $a_1$ is $n=(-c,a)^\top$, with $a_1\cdot n=-ac+ca=0$ and $\lVert n\rVert=\lVert a_1\rVert$. The height is the length of the component of $a_2$ along the unit vector $n/\lVert n\rVert$, that is $\lvert a_2\cdot n\rvert/\lVert a_1\rVert$. Therefore
$$\text{area}=\lVert a_1\rVert\cdot\frac{\lvert a_2\cdot n\rvert}{\lVert a_1\rVert}=\lvert ad-bc\rvert,$$
because $a_2\cdot n=-bc+da$. $\square$

So $\lvert\det A\rvert$ is the factor by which the map multiplies the area of the unit square, and in fact of every region (every region is made of small squares that are all scaled alike; this is stated here, not proved). The sign tells whether the map keeps the *orientation* (counterclockwise stays counterclockwise, $\det>0$) or flips it like a mirror ($\det<0$).

**Worked example 3.** For $B=\begin{pmatrix}1&1\\-1&2\end{pmatrix}$: $B e_1=(1,-1)^\top$, $Be_2=(1,2)^\top$, and $\det B=1\cdot2-1\cdot(-1)=3$. The unit square becomes a parallelogram of area $3$ (Figure 2.3). Checks on other maps: a rotation has $\det=\cos^2\theta+\sin^2\theta=1$ (area kept); $\mathrm{diag}(2,3)$ has $\det=6$; the shear has $\det=1$; $\mathrm{diag}(1,-1)$ has $\det=-1$ (area kept, orientation flipped).

![The unit square with sides e1 and e2 on the left, and on the right its image under a matrix, a parallelogram with sides (1,-1) and (1,2) and area 3](../../assets/figures/w02/d2-unit-square.svg)

*Figure 2.3. A matrix acts on the whole plane. Its columns are the images of $e_1$ and $e_2$, and the determinant, here $3$, is the factor by which areas grow.*

If $\det A=0$ then $a_1$ and $a_2$ are parallel and the parallelogram collapses to a segment: the map squashes the plane onto a line and cannot be undone, since many vectors land on the same point. For example $\begin{pmatrix}1&2\\2&4\end{pmatrix}$ has $\det=4-4=0$, and its second column is twice its first.

> **Proposition 2.18 (Inverse of a $2\times2$ matrix).** Let $A=\begin{pmatrix}a&b\\c&d\end{pmatrix}$ be real. If $\det A\neq0$, the matrix
>
> $$A^{-1}=\frac{1}{ad-bc}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}$$
>
> satisfies $AA^{-1}=A^{-1}A=I$, and $Ax=b$ has exactly one solution $x=A^{-1}b$ for every $b\in\mathbb{R}^2$. If $\det A=0$ and $A\neq0$, there is a nonzero $x$ with $Ax=0$, so the map $x\mapsto Ax$ sends two different inputs ($x$ and $0$) to the same output and cannot be undone.

*Proof.* Multiplying out, $\begin{pmatrix}a&b\\c&d\end{pmatrix}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}=\begin{pmatrix}ad-bc&0\\0&ad-bc\end{pmatrix}$, and the same holds with the factors in the other order; divide by $ad-bc$. Then $x=A^{-1}b$ solves $Ax=b$, and any solution satisfies $x=A^{-1}(Ax)=A^{-1}b$. If $ad-bc=0$, direct substitution gives $A(d,-c)^\top=(ad-bc,\,cd-dc)^\top=0$ and $A(-b,a)^\top=(-ab+ba,\,-cb+da)^\top=0$; since $A\neq0$, at least one of $(d,-c)^\top$ and $(-b,a)^\top$ is nonzero. $\square$

(Here $AA^{-1}$ is a product of two matrices; Day 4 defines it in general, and for now each column of $AA^{-1}$ is $A$ times the corresponding column of $A^{-1}$.) Check with $B$: $B^{-1}=\tfrac13\begin{pmatrix}2&-1\\1&1\end{pmatrix}$, and $BB^{-1}=\tfrac13\begin{pmatrix}3&0\\0&3\end{pmatrix}=I$. Inverses in general are left to Week 3; today you need only this $2\times2$ case.

### 5. Solving $Ax=b$: the row picture and the column picture

Solving $Ax=b$ asks for the input $x$ that the map sends to $b$. Take
$$x-y=-1,\qquad 2x+y=7,\qquad\text{that is}\quad S=\begin{pmatrix}1&-1\\2&1\end{pmatrix},\; b=\begin{pmatrix}-1\\7\end{pmatrix}.$$

**The row picture.** Each equation is a line in the $(x,y)$-plane: $y=x+1$ and $y=7-2x$. A solution lies on both lines, so it is the point where they cross, here $(2,3)$. Check: $2-3=-1$ and $4+3=7$. With three unknowns each equation is a plane, and the solution is where three planes meet.

**The column picture.** Write the system as $x\,a_1+y\,a_2=b$:
$$x\begin{pmatrix}1\\2\end{pmatrix}+y\begin{pmatrix}-1\\1\end{pmatrix}=\begin{pmatrix}-1\\7\end{pmatrix}.$$
The question is now: how much of each column do you need to reach $b$? The answer $x=2$, $y=3$ is the same: $2(1,2)^\top+3(-1,1)^\top=(2-3,\,4+3)^\top=(-1,7)^\top$. Figure 2.4 draws both pictures.

![Left, the lines x minus y equals minus 1 and 2x plus y equals 7 crossing at the point (2,3). Right, two copies of the columns, 2 times (1,2) followed by 3 times (-1,1), forming a path from the origin to the vector (-1,7)](../../assets/figures/w02/d2-row-column.svg)

*Figure 2.4. The same system $x-y=-1$, $2x+y=7$. Left: the row picture, two lines meeting at $(2,3)$. Right: the column picture, $b$ reached as $2a_1+3a_2$.*

Because $\det S=1\cdot1-(-1)\cdot2=3\ne0$, Proposition 2.18 says the solution is unique and $x=S^{-1}b=\tfrac13\begin{pmatrix}1&1\\-2&1\end{pmatrix}\begin{pmatrix}-1\\7\end{pmatrix}=\begin{pmatrix}2\\3\end{pmatrix}$, the same answer. For a $2\times2$ system the row picture is easier to draw, and the column picture is the better model for what $A$ can reach.

**When the columns are parallel.** Take $\begin{pmatrix}1&2\\2&4\end{pmatrix}x=b$. Both columns lie along the same line, so every combination $x_1a_1+x_2a_2$ lies on that line through $(1,2)^\top$. If $b=(3,6)^\top$ is on the line, there are infinitely many solutions (the row picture shows two equations that describe the same line). If $b=(3,5)^\top$ is off the line, there is no solution (the row picture shows two parallel lines). A determinant of zero is exactly the situation in which one of these two things happens. Day 3 finds out which, by elimination, and Day 5 describes the line as the *column space*.

### 6. Check it by computer

```python
import numpy as np

A = np.array([[1.0, -1.0], [2.0, 1.0], [0.0, 3.0]])
x = np.array([4.0, -2.0])
by_rows = np.array([A[i] @ x for i in range(3)])
by_columns = x[0] * A[:, 0] + x[1] * A[:, 1]
print(by_rows, by_columns, A @ x)           # all three: 6, 6, -6

B = np.array([[1.0, 1.0], [-1.0, 2.0]])
print(np.linalg.det(B), np.linalg.inv(B) * 3)   # 3.0 and [[2, -1], [1, 1]]
```

## Today's work

<!-- plan:start -->
**Watch:** W02V3 and W02V4 (W02V5 optional). **Read:** W02R2. Practice: 18.06SC session 1.1 problems and solutions.

**Task.** Let $A=\begin{pmatrix}2&0\\1&1\end{pmatrix}$. (a) Compute $Ax$ for $x=(1,2)^\top$ as a combination of the columns of $A$. (b) Where do $e_1=(1,0)^\top$ and $e_2=(0,1)^\top$ go under $x\mapsto Ax$? (c) Find $\det A$ and say what it does to areas. (d) Draw the row picture of $2x=2$, $x+y=3$ and read off the solution.

**Check.** (a) $1\cdot(2,1)^\top+2\cdot(0,1)^\top=(2,3)^\top$. (b) $e_1\mapsto(2,1)^\top$ and $e_2\mapsto(0,1)^\top$, the columns of $A$. (c) $\det A=2$; areas double. (d) The lines $x=1$ and $x+y=3$ cross at $(1,2)$.

**Keep:** The statement "the columns of $A$ are where the basis vectors go".
<!-- plan:end -->

## Practice with solutions

Work each problem on paper before opening the solution.

**A1 (routine).** Let $A=\begin{pmatrix}2&-1&0\\1&3&1\end{pmatrix}$ and $x=(1,-2,4)^\top$. Compute $Ax$ by rows and by columns.

<details markdown="1">
<summary>Solution</summary>

By rows: $2\cdot1+(-1)(-2)+0\cdot4=4$ and $1\cdot1+3(-2)+1\cdot4=-1$. By columns: $1\cdot(2,1)^\top-2\cdot(-1,3)^\top+4\cdot(0,1)^\top=(2+2+0,\;1-6+4)^\top=(4,-1)^\top$. The two agree. The matrix is $2\times3$ and $x\in\mathbb{R}^3$, so the output is in $\mathbb{R}^2$.

</details>

**A2 (routine).** Write the matrix that rotates the plane by $45^\circ$ counterclockwise. Apply it to $(\sqrt2,0)^\top$ and check that the length is unchanged.

<details markdown="1">
<summary>Solution</summary>

$R=\begin{pmatrix}\cos45^\circ&-\sin45^\circ\\\sin45^\circ&\cos45^\circ\end{pmatrix}=\tfrac{1}{\sqrt2}\begin{pmatrix}1&-1\\1&1\end{pmatrix}$. Then $R(\sqrt2,0)^\top=(1,1)^\top$. Lengths: $\sqrt2$ before and $\sqrt{1+1}=\sqrt2$ after. Also $\det R=\tfrac12+\tfrac12=1$.

</details>

**B1 (standard).** (i) Find the area of the parallelogram with sides $(3,1)^\top$ and $(1,2)^\top$ and of the triangle with vertices $0$, $(3,1)^\top$, $(1,2)^\top$. (ii) Is $\begin{pmatrix}2&4\\1&2\end{pmatrix}$ invertible? Describe what it does to the plane.

<details markdown="1">
<summary>Solution</summary>

(i) The determinant of $\begin{pmatrix}3&1\\1&2\end{pmatrix}$ is $6-1=5$, so the parallelogram has area $5$ and the triangle, half of it, has area $\tfrac52$. (ii) $\det=4-4=0$, so it is not invertible. The second column is twice the first, so the map sends the whole plane onto the line through $(2,1)^\top$.

</details>

**B2 (standard).** Solve $x+2y=5$, $3x-y=1$. Draw or describe the row picture and write the column picture. Confirm with the inverse formula.

<details markdown="1">
<summary>Solution</summary>

Row picture: the lines $y=\tfrac{5-x}{2}$ and $y=3x-1$ cross at $(1,2)$ (check: $1+4=5$, $3-2=1$). Column picture: $1\cdot(1,3)^\top+2\cdot(2,-1)^\top=(1+4,\,3-2)^\top=(5,1)^\top$. Inverse: $\det\begin{pmatrix}1&2\\3&-1\end{pmatrix}=-1-6=-7$, so $A^{-1}=\tfrac{1}{-7}\begin{pmatrix}-1&-2\\-3&1\end{pmatrix}$ and $A^{-1}(5,1)^\top=-\tfrac17(-7,-14)^\top=(1,2)^\top$.

</details>

**C1 (stretch: a map given on other vectors).** A linear map $T$ satisfies $T(1,1)^\top=(3,2)^\top$ and $T(1,-1)^\top=(1,4)^\top$. Find the matrix of $T$.

<details markdown="1">
<summary>Solution</summary>

Write the basis vectors using the two known inputs: $e_1=\tfrac12[(1,1)^\top+(1,-1)^\top]$ and $e_2=\tfrac12[(1,1)^\top-(1,-1)^\top]$. By linearity $Te_1=\tfrac12[(3,2)^\top+(1,4)^\top]=(2,3)^\top$ and $Te_2=\tfrac12[(3,2)^\top-(1,4)^\top]=(1,-1)^\top$. So the matrix is $\begin{pmatrix}2&1\\3&-1\end{pmatrix}$. Check: its action on $(1,1)^\top$ is $(3,2)^\top$ and on $(1,-1)^\top$ is $(1,4)^\top$.

</details>

**D1 (find the error).** A student computes $Ax$ for $A=\begin{pmatrix}1&2\\3&4\end{pmatrix}$, $x=(5,6)^\top$ as $(1\cdot5+3\cdot6,\;2\cdot5+4\cdot6)^\top=(23,34)^\top$. Find a test that exposes the error without redoing the product, and give the correct answer.

<details markdown="1">
<summary>Solution</summary>

Test with $x=e_1=(1,0)^\top$: $Ae_1$ must be the first column $(1,3)^\top$. The student's rule gives $(1\cdot1,\,2\cdot1)=(1,2)^\top$, which is the first *row*. The student used the columns as rows (that is $A^\top x$). Correct: $Ax=(1\cdot5+2\cdot6,\;3\cdot5+4\cdot6)^\top=(17,39)^\top$.

</details>

**E1 (transfer: scoring many items at once).** Three items have two-number embeddings, stored as the rows of $X=\begin{pmatrix}1&2\\3&0\\-1&1\end{pmatrix}$, and a query is $q=(2,1)^\top$. Compute all three dot-product scores with one product and read the result in the column picture.

<details markdown="1">
<summary>Solution</summary>

$Xq=(1\cdot2+2\cdot1,\;3\cdot2+0,\;-1\cdot2+1\cdot1)^\top=(4,6,-1)^\top$: each entry is one row's dot product with $q$. Column picture: $2\cdot(1,3,-1)^\top+1\cdot(2,0,1)^\top=(4,6,-1)^\top$, the same. A single matrix-vector product scores every item.

</details>

## Common mistakes

- **Using rows as columns, or the reverse.** $Ax$ combines the *columns* of $A$. A test: $Ae_1$ must equal the first column.
- **Mixing up the shapes.** An $m\times n$ matrix needs $x\in\mathbb{R}^n$ and gives a vector in $\mathbb{R}^m$. If the number of entries of $x$ does not match the number of columns, the product is not defined.
- **A determinant with a sign slip.** $\det=ad-bc$, product of the main diagonal minus product of the other. Check on $I$ (should be $1$) and on a matrix with a repeated column (should be $0$).
- **Treating a negative determinant as a negative area.** Area is $\lvert\det\rvert$; the sign records a reflection.
- **Reading the row picture's intersection as the column picture's.** The point $(2,3)$ in the row picture is the pair of weights in the column picture, not a point of the same plane as $b$.

## Why it matters

A neural-network layer $y=Wx$ is a matrix acting on a vector, and scoring many items against a query is one matrix-vector product (Train, Inf, DB). A rotation matrix moves a point of a robot's body into the world frame, and its columns are the new axes (Rob). A determinant of zero means the map loses information, which is why such a linear map cannot be undone (Sim, Ctrl). The column picture is also the picture to hold when you ask what outputs a layer can produce, which is the first step toward rank (Day 5).

## Self-test

1. For a $4\times3$ matrix $A$, what is the size of the input $x$ and of the output $Ax$?
2. A linear map sends $e_1$ to $(0,1)^\top$ and $e_2$ to $(-1,0)^\top$. Write its matrix and say what it does.
3. Find $\det\begin{pmatrix}2&0\\0&3\end{pmatrix}$ and $\det\begin{pmatrix}2&4\\1&2\end{pmatrix}$ and say what each does to areas.
4. If the columns of a $2\times2$ matrix are parallel, how many solutions can $Ax=b$ have?
5. In the row picture of three equations in three unknowns, what is each equation and what is the solution?

<details markdown="1">
<summary>Answers</summary>

1. $x\in\mathbb{R}^3$ and $Ax\in\mathbb{R}^4$.
2. $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$, a counterclockwise rotation by $90^\circ$.
3. $6$ (areas are multiplied by $6$) and $0$ (the plane is flattened onto a line, area $0$).
4. None or infinitely many, never exactly one.
5. Each equation is a plane; the solution is the point where all three planes meet.

</details>

## Teacher's notes

<details markdown="1">
<summary>Teacher's notes</summary>

**Emphasise.** The sentence "the columns are where the basis vectors go" is the thread of the whole week: it gives the column picture, the matrix of a rotation, the determinant as area, and in Day 5 the column space. Ask students to say it before they compute anything with a matrix.

**Board plan (about 25 minutes).** Draw the plane with $e_1,e_2$ and the unit square. Choose a matrix, draw where the columns go, and shade the parallelogram. Beside it write $Ax$ in row form and in column form and match the entries. Then draw Figure 2.4 by hand for a different system and mark the weights $x,y$ along the columns.

**Ask.** Ask what happens to $(1,1)^\top$ under the shear before computing. Ask for a $2\times2$ matrix that maps the whole plane onto a line, and what its determinant must be. Ask which picture, row or column, shows that a system has no solution.

**Spot the misconception.** A student whose $Ae_1$ is a row of $A$ has the transposed rule. A student who thinks $\det<0$ is impossible for an area has not separated area from orientation. Walk the room while students do part (a) of the Task and ask them to say the column rule aloud.

**If time is short.** Keep Sections 1, 3 and 5; teach the determinant as "area scale" and give the formula without the derivation; set B1 and C1 for the weekend.

</details>

## Go further

- Prove that for $2\times2$ matrices $\det(AB)=\det A\,\det B$ by multiplying out, and say what it means for areas.
- A shear $\begin{pmatrix}1&k\\0&1\end{pmatrix}$ has $\det=1$ for every $k$. Draw the image of the unit square for $k=2$ and check that the area is still $1$ by base times height.
- Watch W02V4 after today's work and restate its picture of a matrix as a transformation of the grid in the language of columns and the determinant.
