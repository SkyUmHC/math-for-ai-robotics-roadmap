# Day 1: Orthogonal Projection

**Today's question.** Given a vector $b$ and a line through the origin, which point of the line is closest to $b$, and how do you compute it?

**By the end of today you can:**

- compute the orthogonal projection of a vector onto a line with $p=\dfrac{a^\top b}{a^\top a}\,a$;
- show that the error $e=b-p$ is perpendicular to the line, and use that fact to prove $p$ is the closest point;
- build the projection matrix $P=\dfrac{aa^\top}{a^\top a}$ and explain, from its meaning, why $P^2=P$ and $P^\top=P$;
- use $\lVert b\rVert^2=\lVert p\rVert^2+\lVert e\rVert^2$ to check an answer and to see that a projection is never longer than $b$;
- explain why this one-dimensional case is the building block of least squares (Day 2).

**You need.** The dot product, the norm, and the identity $a\cdot b=\lVert a\rVert\lVert b\rVert\cos\theta$ (Week 2, Day 1). Matrix-vector products, and the outer product $aa^\top$ as a matrix (Week 2, Days 2 and 4).

## Study notes

### 1. The problem

Fix a nonzero vector $a$. The set of all multiples $\{x\,a : x\in\mathbb{R}\}$ is a line through the origin. Given another vector $b$, we want the multiple $p=\hat{x}\,a$ that is *closest* to $b$ in the ordinary distance $\lVert b-p\rVert$.

Think of $b$ as a point in the air and the line as the ground: $p$ is the point of the ground directly below $b$, as if the sun stood overhead. The segment from $p$ up to $b$ is the *error* $e=b-p$. Figure 3.1 shows the picture in the plane. The claim to prove is the one the picture suggests: the closest point is the one where $e$ meets the line at a right angle.

![The vector b, the line through a, the projection p on the line, and the error e from p to b drawn at a right angle to the line](../../assets/figures/w03/d1-projection.svg)

*Figure 3.1. The projection $p$ of $b$ onto the line through $a$. The error $e=b-p$ is perpendicular to $a$.*

The set of all vectors perpendicular to the line is its **orthogonal complement**. The picture suggests the following definition, which uses perpendicularity rather than distance.

> **Definition 3.1 (Orthogonal projection onto a line).** Let $a\in\mathbb{R}^n$ with $a\neq0$, and let $L=\{x\,a:x\in\mathbb{R}\}$ be the line spanned by $a$. Its orthogonal complement is $L^\perp=\{y\in\mathbb{R}^n:a\cdot y=0\}$. The orthogonal projection of $b\in\mathbb{R}^n$ onto $L$ is a point $p\in L$ whose error $e=b-p$ lies in $L^\perp$, that is, $a\cdot e=0$.

### 2. Deriving the formula

**By calculus.** Every point of the line is $x\,a$ for some number $x$. The squared distance from $b$ is
$$f(x)=\lVert b-xa\rVert^2=(b-xa)\cdot(b-xa)=b\cdot b-2x\,(a\cdot b)+x^2\,(a\cdot a).$$
This is a quadratic in $x$ with positive leading coefficient $a\cdot a>0$ (because $a\neq 0$), so it has exactly one minimum, where $f'(x)=0$:
$$f'(x)=-2\,(a\cdot b)+2x\,(a\cdot a)=0\quad\Longrightarrow\quad \hat{x}=\frac{a\cdot b}{a\cdot a}=\frac{a^\top b}{a^\top a}.$$

**By geometry.** Notice that $f'(x)=-2\,a\cdot(b-xa)$. So $f'(\hat{x})=0$ says exactly $a\cdot(b-\hat{x}a)=0$, that is, $a\cdot e=0$. The calculus condition and the picture agree: *the error is perpendicular to $a$*. The theorem below states both facts together and proves them without calculus.

> **Theorem 3.2 (Projection onto a line).** Let $a,b\in\mathbb{R}^n$ with $a\neq0$. The orthogonal projection of $b$ onto the line $L$ spanned by $a$ exists, is unique, and is
>
> $$p=\hat{x}\,a,\qquad \hat{x}=\frac{a^\top b}{a^\top a}.$$
>
> Moreover $p$ is the unique point of $L$ closest to $b$: for every $t\in\mathbb{R}$, $\lVert b-ta\rVert^2=\lVert e\rVert^2+(\hat{x}-t)^2\lVert a\rVert^2$, where $e=b-p$.

*Proof.* A point $x\,a$ of $L$ is the projection exactly when $a\cdot(b-xa)=a\cdot b-x\,(a\cdot a)=0$. Since $a\cdot a>0$, this linear equation in $x$ has the single solution $x=\hat{x}$, which gives existence and uniqueness. For the distance, take any point $t\,a$ of the line and write $b-ta=e+(\hat{x}-t)\,a$. The two pieces are perpendicular ($e\cdot a=0$), so Pythagoras applies:
$$\lVert b-ta\rVert^2=\lVert e\rVert^2+(\hat{x}-t)^2\lVert a\rVert^2\;\ge\;\lVert e\rVert^2,$$
with equality only when $t=\hat{x}$, because $\lVert a\rVert>0$. Every other point of the line is strictly farther away. $\square$

The result in one line:
$$\boxed{\,p=\frac{a^\top b}{a^\top a}\,a,\qquad e=b-p,\qquad a^\top e=0\,}$$

### 3. Worked example in three dimensions

Project $b=(1,4,1)^\top$ onto the line through $a=(2,1,2)^\top$.

1. $a\cdot b=2\cdot1+1\cdot4+2\cdot1=8$ and $a\cdot a=4+1+4=9$, so $\hat{x}=\tfrac89$.
2. $p=\tfrac89(2,1,2)^\top=\left(\tfrac{16}{9},\tfrac89,\tfrac{16}{9}\right)^\top$.
3. $e=b-p=\left(-\tfrac79,\tfrac{28}{9},-\tfrac79\right)^\top$.

Check the two facts that must hold. Perpendicular: $a\cdot e=\tfrac{-14+28-14}{9}=0$. Lengths: $\lVert b\rVert^2=18$, $\lVert p\rVert^2=\tfrac{64}{9}$, $\lVert e\rVert^2=\tfrac{98}{9}$, and $\tfrac{64}{9}+\tfrac{98}{9}=\tfrac{162}{9}=18$. Both checks cost less than the calculation and catch almost every arithmetic slip, so make them a habit.

### 4. Worked example: the line only matters, not the length of $a$

Project $b=(5,1)^\top$ onto the line through $a=(1,1)^\top$. Here $a\cdot b=6$ and $a\cdot a=2$, so $\hat{x}=3$ and $p=(3,3)^\top$, $e=(2,-2)^\top$.

Now use $a'=(2,2)^\top$, which spans the same line. Then $a'\cdot b=12$, $a'\cdot a'=8$, $\hat{x}'=\tfrac32$ and $p=\tfrac32(2,2)^\top=(3,3)^\top$. The coefficient changed but the projection did not. In the formula, $a$ appears twice in the numerator and twice in the denominator, so any rescaling of $a$ cancels. The projection depends on the *line*, not on which vector you chose to describe it.

When the coefficient is negative the projection points the other way. For $b=(-2,1)^\top$ and $a=(1,0)^\top$: $\hat{x}=-2$ and $p=(-2,0)^\top$. That happens exactly when the angle between $a$ and $b$ is more than $90^\circ$.

### 5. The projection matrix

Because $a^\top b$ is a number, $p=a\,\dfrac{a^\top b}{a^\top a}=\dfrac{a\,a^\top}{a^\top a}\,b$. So projection is multiplication by a matrix.

> **Definition 3.3 (Projection matrix onto a line).** For $a\in\mathbb{R}^n$ with $a\neq0$, the projection matrix onto the line spanned by $a$ is the $n\times n$ matrix
>
> $$P=\frac{aa^\top}{a^\top a}.$$
>
> A square matrix $M$ with $M^2=M$ is called idempotent.

Keep the two products apart: $a^\top a$ is a *number* (the squared length), while $aa^\top$ is an $n\times n$ *matrix*, the outer product of $a$ with itself.

For $a=(1,2)^\top$: $aa^\top=\begin{pmatrix}1&2\\2&4\end{pmatrix}$ and $a^\top a=5$, so $P=\tfrac15\begin{pmatrix}1&2\\2&4\end{pmatrix}$. Applied to $b=(3,1)^\top$ it gives $\tfrac15(5,10)^\top=(1,2)^\top$, which is $a$ itself; indeed $\hat{x}=\tfrac55=1$.

> **Proposition 3.4 (Properties of the projection matrix).** Let $a\in\mathbb{R}^n$, $a\neq0$, and $P=aa^\top/(a^\top a)$. Then:
>
> (i) $Pb$ is the orthogonal projection of $b$ onto the line, for every $b\in\mathbb{R}^n$;
>
> (ii) $P^\top=P$ (symmetric) and $P^2=P$ (idempotent);
>
> (iii) $Pa=a$, and $Py=0$ for every $y$ with $a\cdot y=0$;
>
> (iv) $I-P$ is symmetric and idempotent, $P(I-P)=0$, and $(I-P)b=e$;
>
> (v) $\operatorname{rank}P=1$ and $\operatorname{tr}P=1$.

*Proof.* (i) is the computation above. (ii) $(aa^\top)^\top=aa^\top$ and $a^\top a$ is a number, so $P^\top=P$; and $P^2=\dfrac{a(a^\top a)a^\top}{(a^\top a)^2}=\dfrac{aa^\top}{a^\top a}=P$. (iii) $Pa=a\,\dfrac{a^\top a}{a^\top a}=a$, and $Py=a\,\dfrac{a^\top y}{a^\top a}=0$ when $a^\top y=0$. (iv) $(I-P)^\top=I-P^\top=I-P$, $(I-P)^2=I-2P+P^2=I-P$, $P(I-P)=P-P^2=0$, and $(I-P)b=b-p=e$. (v) Every column of $P$ is a multiple of $a$ and $Pa=a\neq0$, so the column space is the line and the rank is $1$. The diagonal entries of $aa^\top$ are $a_i^2$, so $\operatorname{tr}(aa^\top)=a^\top a$ and $\operatorname{tr}P=1$. $\square$

In words, (ii) says: once a vector is on the line, projecting it again changes nothing. By (iii), $P$ has eigenvalues $1$ (for vectors along $a$, which $P$ leaves alone) and $0$ (for vectors perpendicular to $a$, which $P$ sends to zero); Day 4 returns to this. By (iv), $I-P$ is itself a projection, onto the orthogonal complement $L^\perp$.

### 6. Lengths, and a free inequality

> **Corollary 3.5 (Pythagoras for projections; Cauchy-Schwarz inequality).** Let $a,b\in\mathbb{R}^n$ with $a\neq0$, and let $p$ and $e$ be as in Theorem 3.2. Then
>
> $$\lVert b\rVert^2=\lVert p\rVert^2+\lVert e\rVert^2,\qquad \lVert p\rVert\le\lVert b\rVert,\qquad (a\cdot b)^2\le\lVert a\rVert^2\lVert b\rVert^2,$$
>
> and equality holds in the last two exactly when $b$ is a multiple of $a$.

*Proof.* Since $p$ is a multiple of $a$ and $a\cdot e=0$, $p\cdot e=0$, so $\lVert b\rVert^2=(p+e)\cdot(p+e)=\lVert p\rVert^2+\lVert e\rVert^2$. Dropping $\lVert e\rVert^2\ge0$ gives $\lVert p\rVert\le\lVert b\rVert$. Next, $\lVert p\rVert=\lvert\hat{x}\rvert\,\lVert a\rVert=\dfrac{\lvert a\cdot b\rvert}{\lVert a\rVert}$, so squaring $\lVert p\rVert\le\lVert b\rVert$ and multiplying by $\lVert a\rVert^2$ gives $(a\cdot b)^2\le\lVert a\rVert^2\lVert b\rVert^2$. Equality holds exactly when $e=0$, that is, when $b=p$ lies on the line. $\square$

So a projection is never longer than the vector it came from, and $\lVert p\rVert=\lVert b\rVert\,\lvert\cos\theta\rvert$, where $\theta$ is the angle between $a$ and $b$.

### 7. Check it by computer

```python
import numpy as np

a = np.array([2.0, 1.0, 2.0])
b = np.array([1.0, 4.0, 1.0])
x = a @ b / (a @ a)                 # the coefficient, 8/9
p, e = x * a, b - x * a
P = np.outer(a, a) / (a @ a)        # the projection matrix

print(p, e)
print(a @ e)                                        # zero up to rounding
print(np.allclose(P @ P, P), np.allclose(P, P.T), np.trace(P))
print(np.isclose(b @ b, p @ p + e @ e))             # Pythagoras
```

The script reproduces the worked example. The printed $a\cdot e$ may show a number like $10^{-16}$ instead of $0$; that is rounding, not a mistake (Week 4 explains why).

### 8. Why this is the first day of the week

Least squares asks for the best approximate solution of $Ax=b$ when $b$ is not in the column space of $A$. The best approximation is the point of that space closest to $b$. With a single column $A=a$ that is exactly today's problem, and the normal equation $a^\top a\,\hat{x}=a^\top b$ is the formula $\hat{x}=a^\top b/a^\top a$ rearranged. Day 2 replaces the line with a subspace.

## Today's work

<!-- plan:start -->
**Watch:** W03V1 and W03V2. **Read:** W03R1. Practice: 18.06SC session 2.2 problems and solutions.

**Task.** (a) Project $b=(1,2,6)^\top$ onto the line through $a=(1,1,1)^\top$ and find the error vector $e=b-p$. (b) Check that $e\cdot a=0$. (c) Write the projection matrix $P=\frac{aa^\top}{a^\top a}$ and say why $P^2=P$.

**Check.** (a) $p=\frac{a\cdot b}{a\cdot a}a=\frac93a=(3,3,3)^\top$; $e=(-2,-1,3)^\top$. (b) $-2-1+3=0$. (c) $P=\frac13\begin{pmatrix}1&1&1\\1&1&1\\1&1&1\end{pmatrix}$; projecting a vector already on the line leaves it unchanged, so $P^2=P$.

**Keep:** The formula $p=\frac{a^\top b}{a^\top a}a$ and the sentence "the error is perpendicular to the subspace".
<!-- plan:end -->


## Practice with solutions

Work each problem on paper before opening the solution.

**A1 (routine).** Project $b=(2,-1,3)^\top$ onto the line through $a=(1,2,-1)^\top$. Give $p$ and $e$ and check $a\cdot e=0$.

<details markdown="1">
<summary>Solution</summary>

$a\cdot b=2-2-3=-3$ and $a\cdot a=1+4+1=6$, so $\hat{x}=-\tfrac12$. Then $p=-\tfrac12(1,2,-1)^\top=\left(-\tfrac12,-1,\tfrac12\right)^\top$ and $e=b-p=\left(\tfrac52,0,\tfrac52\right)^\top$. Check: $a\cdot e=\tfrac52+0-\tfrac52=0$. The coefficient is negative because $a\cdot b<0$: the angle between $a$ and $b$ exceeds $90^\circ$.

</details>

**A2 (routine).** Write the projection matrix onto the line through $a=(3,4)^\top$. Apply it to $b=(1,1)^\top$ and confirm the result with the formula $p=\frac{a^\top b}{a^\top a}a$. What is $\operatorname{tr}P$?

<details markdown="1">
<summary>Solution</summary>

$a^\top a=25$ and $aa^\top=\begin{pmatrix}9&12\\12&16\end{pmatrix}$, so $P=\tfrac1{25}\begin{pmatrix}9&12\\12&16\end{pmatrix}$. Then $Pb=\tfrac1{25}(21,28)^\top$. By the formula, $a^\top b=7$ and $p=\tfrac7{25}(3,4)^\top=\tfrac1{25}(21,28)^\top$, the same. The trace is $\tfrac{9+16}{25}=1$.

</details>

**B1 (standard).** Find the point of the line through the origin and $(1,2,2)^\top$ that is closest to $(3,0,3)^\top$, and the distance from $(3,0,3)^\top$ to the line.

<details markdown="1">
<summary>Solution</summary>

With $a=(1,2,2)^\top$ and $b=(3,0,3)^\top$: $a\cdot b=3+0+6=9$ and $a\cdot a=9$, so $\hat{x}=1$ and the closest point is $p=(1,2,2)^\top$. The error is $e=(2,-2,1)^\top$, and the distance is $\lVert e\rVert=\sqrt{4+4+1}=3$. Check: $a\cdot e=2-4+2=0$.

</details>

**C1 (stretch: reflection).** The reflection of $b$ in the line is the point $r$ on the other side of the line at the same distance, so $r=2p-b$. (i) Show $r=(2P-I)b$ and that $R=2P-I$ satisfies $R^2=I$. (ii) Compute $r$ for $a=(1,1)^\top$ and $b=(5,1)^\top$, and check that $\lVert r\rVert=\lVert b\rVert$.

<details markdown="1">
<summary>Solution</summary>

(i) $2p-b=2Pb-Ib=(2P-I)b$. Using $P^2=P$: $R^2=4P^2-4P+I=4P-4P+I=I$. Reflecting twice returns every vector to where it started.

(ii) From Example 2, $p=(3,3)^\top$, so $r=2(3,3)^\top-(5,1)^\top=(1,5)^\top$. Then $\lVert r\rVert^2=1+25=26=25+1=\lVert b\rVert^2$.

</details>

**D1 (find the error).** A student projects $b=(2,1)^\top$ onto $a=(3,4)^\top$ and writes: "$a\cdot b=10$, $\lVert a\rVert=5$, so $p=\frac{10}{5}a=(6,8)^\top$." Find the mistake without recomputing everything, then give the correct $p$.

<details markdown="1">
<summary>Solution</summary>

A projection cannot be longer than $b$. Here $\lVert p\rVert=10$ but $\lVert b\rVert=\sqrt5\approx2.2$, so the answer is impossible. The student divided by $\lVert a\rVert$ instead of $\lVert a\rVert^2=a^\top a=25$. Correct: $\hat{x}=\tfrac{10}{25}=\tfrac25$, $p=\tfrac25(3,4)^\top=\left(\tfrac65,\tfrac85\right)^\top$, and $e=\left(\tfrac45,-\tfrac35\right)^\top$, which satisfies $a\cdot e=\tfrac{12-12}{5}=0$.

</details>

**E1 (transfer: the mean is a projection).** Project $b=(2,4,9)^\top$ onto the line through $\mathbf{1}=(1,1,1)^\top$. What does the coefficient $\hat{x}$ equal? What do the entries of $e$ add up to?

<details markdown="1">
<summary>Solution</summary>

$\mathbf{1}\cdot b=15$ and $\mathbf{1}\cdot\mathbf{1}=3$, so $\hat{x}=5$, which is the mean of $2,4,9$. Then $p=(5,5,5)^\top$ and $e=(-3,-1,4)^\top$, the deviations from the mean, and they sum to $0$. The residual being perpendicular to $\mathbf{1}$ is the statement that deviations from the mean sum to zero.

</details>

## Common mistakes

- **Dividing by $\lVert a\rVert$ instead of $a^\top a$.** The denominator is the *squared* length. A sign that this happened: the computed $p$ is longer than $b$. Always compare $\lVert p\rVert$ with $\lVert b\rVert$.
- **Stopping at the coefficient.** $\hat{x}=a^\top b/a^\top a$ is a number. The projection $p$ is the vector $\hat{x}\,a$.
- **Mixing up $a^\top a$ and $aa^\top$.** The first is a number, the second a matrix. If you write $P=a^\top a/\,(\cdots)$ the shapes will not match.
- **Checking the wrong perpendicularity.** The error is perpendicular to $a$ (and so to $p$), not to $b$.
- **Using a zero vector for $a$.** The formula divides by $a^\top a$, so $a\neq0$ is required.

## Why it matters

Removing the part of a vector that lies along a given direction is a projection: subtracting the mean from a data vector is projection onto $\mathbf{1}$ (Train, Inf), and dropping the component of a velocity command along a blocked direction is the same operation (Rob, Ctrl). Repeating the step direction by direction is Gram-Schmidt (Day 3), and projection onto a column space is least squares (Day 2).

## Self-test

1. What are the shapes of $a^\top a$ and $aa^\top$ when $a\in\mathbb{R}^3$?
2. If $a$ is replaced by $5a$, what happens to $p$ and to $P$?
3. Why can $\lVert p\rVert$ never exceed $\lVert b\rVert$?
4. What are the rank and the trace of $P$?
5. For which vectors $b$ is $p=0$? For which is $p=b$?

<details markdown="1">
<summary>Answers</summary>

1. $a^\top a$ is $1\times1$ (a number); $aa^\top$ is $3\times3$.
2. Nothing: both $p$ and $P$ are unchanged, because the scale of $a$ cancels.
3. $\lVert b\rVert^2=\lVert p\rVert^2+\lVert e\rVert^2$, so $\lVert p\rVert^2\le\lVert b\rVert^2$.
4. Rank $1$, trace $1$.
5. $p=0$ when $b\perp a$; $p=b$ when $b$ lies on the line through $a$.

</details>

## Teacher's notes

<details markdown="1">
<summary>Teacher's notes</summary>

**Emphasise.** Both derivations land on the same condition, $a\cdot e=0$. Students who see this once rarely forget which dot product to take. The Pythagoras step is what turns "stationary point" into "closest point"; say it aloud.

**Board plan (about 20 minutes of the Open and Read blocks).** Draw Figure 3.1 by hand. Derive $f(x)$, set the derivative to zero, then circle $a\cdot(b-xa)$ and ask the class what that says geometrically. Finish with $P$, and say $P^2=P$ as "projecting twice is projecting once".

**Ask.** Before any arithmetic, ask for the sign and rough size of $\hat{x}$ from the picture. Ask what happens to the answer if $a$ is doubled; students who say "it doubles" have confused $\hat{x}$ with $p$.

**Spot the misconception.** Walk the room during the Task. Any $p$ longer than $b$ means a $\lVert a\rVert$ versus $\lVert a\rVert^2$ slip; have the student apply the length check themselves.

**If time is short.** Do A1, B1 and D1 in class; leave C1 and E1 for Day 7. C1 is worth returning to in Week 15 (reflections and rotations).

</details>

## Go further

- Let $M$ be any symmetric idempotent $n\times n$ matrix. Show that $Mb$ and $(I-M)b$ are perpendicular for every $b$, and deduce $\lVert Mb\rVert\le\lVert b\rVert$ by the argument of Corollary 3.5.
- For $a=(1,1,1)^\top$, find the eigenvectors of the $3\times3$ matrix $P$. Which eigenvalue goes with which vector? (This previews Day 4.)
- Resource W03V2 carries the idea from a line to a subspace; read ahead of Day 2 if you finish early.
