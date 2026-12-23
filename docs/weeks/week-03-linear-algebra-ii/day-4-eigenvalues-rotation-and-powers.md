# Day 4: Eigenvalues, Rotation, and Powers

**Today's question.** Which directions does a matrix leave unturned, and what do they tell you about what happens when the matrix is applied again and again?

**By the end of today you can:**

- find the eigenvalues of a $2\times2$ matrix from $\lambda^2-(\operatorname{tr}A)\lambda+\det A=0$ and the eigenvectors from the null space of $A-\lambda I$;
- check an answer with $Av=\lambda v$, the trace (sum of eigenvalues) and the determinant (product);
- write a vector as a combination of eigenvectors and use $A^kx=c_1\lambda_1^kv_1+c_2\lambda_2^kv_2$ to compute powers;
- find complex eigenvalues, read off their size $\lvert\lambda\rvert$ and angle, and explain why a rotation has no real eigenvector;
- decide from $\lvert\lambda\rvert$ whether $x_{k+1}=Ax_k$ settles, blows up or spirals.

**You need.** Day 1 (a projection matrix leaves vectors on its line alone and kills perpendicular ones). Week 2, Day 3 (elimination and singular matrices) and Day 5 (null space). Week 1, Day 5 (complex numbers, polar form, Euler's formula) and Day 2 (sine and cosine of an angle).

## Study notes

### 1. Directions that survive

Most vectors change direction when a matrix acts on them. A few special ones do not: they are only stretched or flipped.

> **Definition 3.20 (Eigenvalue, eigenvector, eigenspace).** Let $A$ be an $n\times n$ matrix with real or complex entries. A number $\lambda\in\mathbb{C}$ is an eigenvalue of $A$ if there is a nonzero vector $v\in\mathbb{C}^n$ with
>
> $$Av=\lambda v;$$
>
> such a $v$ is an eigenvector for $\lambda$. The eigenspace of $\lambda$ is the null space $N(A-\lambda I)$: the eigenvectors for $\lambda$ together with $0$.

Take $A=\begin{pmatrix}4&1\\2&3\end{pmatrix}$. For $v=(1,1)^\top$: $Av=(5,5)^\top=5v$. For $v=(1,-2)^\top$: $Av=(2,-4)^\top=2v$. So $5$ and $2$ are eigenvalues, with these eigenvectors. Any nonzero multiple of an eigenvector is again an eigenvector with the same eigenvalue.

The left of Figure 3.4 shows what this means. $A$ maps the unit circle to an ellipse, but the two dashed lines, the eigenvector directions, stay where they are: the points on them move outwards along the same line, by the factors $5$ and $2$.

![Left: the unit circle, its elliptical image under a matrix, and two dashed lines through the origin along the eigenvector directions with the points on them scaled by 5 and 2. Right: a spiral of points converging to the origin, from a matrix with complex eigenvalues](../../assets/figures/w03/d4-eigen.svg)

*Figure 3.4. Left: the matrix $\begin{pmatrix}4&1\\2&3\end{pmatrix}$ keeps the directions of $(1,1)^\top$ and $(1,-2)^\top$. Right: the orbit $x_0,x_1,x_2,\dots$ of a matrix with eigenvalues $0.6\pm0.5i$ spirals in.*

### 2. Finding eigenvalues

$Av=\lambda v$ means $(A-\lambda I)v=0$ with $v\neq0$. That is possible only if $A-\lambda I$ is singular, and for a $2\times2$ matrix one number decides singularity.

> **Definition 3.21 (Trace, determinant, characteristic polynomial).** For a $2\times2$ matrix $A=\begin{pmatrix}a&b\\c&d\end{pmatrix}$, the trace is $\operatorname{tr}A=a+d$, the determinant is $\det A=ad-bc$, and the characteristic polynomial is
>
> $$\det(A-\lambda I)=(a-\lambda)(d-\lambda)-bc=\lambda^2-(\operatorname{tr}A)\,\lambda+\det A.$$

> **Theorem 3.22 (Eigenvalues of a $2\times2$ matrix).** Let $A$ be a $2\times2$ matrix with real or complex entries. Then $\lambda$ is an eigenvalue of $A$ if and only if
>
> $$\lambda^2-(\operatorname{tr}A)\,\lambda+\det A=0.$$
>
> This equation has two roots $\lambda_1,\lambda_2\in\mathbb{C}$, counted with multiplicity, and $\lambda_1+\lambda_2=\operatorname{tr}A$, $\lambda_1\lambda_2=\det A$.

*Proof.* First, a $2\times2$ matrix $M=\begin{pmatrix}a&b\\c&d\end{pmatrix}$ is singular exactly when $ad-bc=0$. If $a\neq0$, elimination gives the second pivot $d-\tfrac{cb}{a}=\tfrac{ad-bc}{a}$, which is zero exactly when $ad-bc=0$. If $a=0$ and $c\neq0$, swap the rows: the pivots are $c$ and $b$, and $b=0$ exactly when $ad-bc=-bc=0$. If $a=c=0$, the first column is zero, so $M$ is singular, and $ad-bc=0$. The same elimination works with complex entries. Now $\lambda$ is an eigenvalue exactly when $A-\lambda I$ is singular, that is, when $\det(A-\lambda I)=0$, which is the displayed equation by Definition 3.21. A quadratic with roots $\lambda_1,\lambda_2$ equals $(\lambda-\lambda_1)(\lambda-\lambda_2)=\lambda^2-(\lambda_1+\lambda_2)\lambda+\lambda_1\lambda_2$; compare coefficients. $\square$

So the eigenvalues are the roots of
$$\boxed{\lambda^2-(\operatorname{tr}A)\,\lambda+\det A=0}$$
and the two equations $\lambda_1+\lambda_2=\operatorname{tr}A$, $\lambda_1\lambda_2=\det A$ are your check on every eigenvalue calculation.

**Example 1.** For $A=\begin{pmatrix}4&1\\2&3\end{pmatrix}$: $\operatorname{tr}A=7$ and $\det A=12-2=10$. The equation $\lambda^2-7\lambda+10=0$ factorises as $(\lambda-5)(\lambda-2)=0$. Eigenvectors are the null spaces of $A-\lambda I$:

- $\lambda=5$: $A-5I=\begin{pmatrix}-1&1\\2&-2\end{pmatrix}$; the rows say $x_1=x_2$, so $v_1=(1,1)^\top$.
- $\lambda=2$: $A-2I=\begin{pmatrix}2&1\\2&1\end{pmatrix}$; the rows say $2x_1+x_2=0$, so $v_2=(1,-2)^\top$.

Both rows of $A-\lambda I$ are multiples of each other, as they must be: if they were not, $A-\lambda I$ would be invertible and $\lambda$ would not be an eigenvalue. Always finish by checking $Av=\lambda v$.

### 3. Eigenvectors make powers easy

If $v_1,v_2$ are independent eigenvectors, they form a basis of $\mathbb{R}^2$, so any $x$ can be written $x=c_1v_1+c_2v_2$. Apply $A$: $Ax=c_1\lambda_1v_1+c_2\lambda_2v_2$. Apply it again: $A^2x=c_1\lambda_1^2v_1+c_2\lambda_2^2v_2$.

> **Proposition 3.23 (Powers act on eigenvectors).** Let $A$ be an $n\times n$ matrix, let $v_1,\dots,v_r$ be eigenvectors of $A$ with eigenvalues $\lambda_1,\dots,\lambda_r$, and let $x=c_1v_1+\dots+c_rv_r$. Then for every integer $k\ge0$,
>
> $$A^kx=c_1\lambda_1^k\,v_1+\dots+c_r\lambda_r^k\,v_r.$$

*Proof.* Induction on $k$. For $k=0$ both sides are $x$. If the formula holds for $k$, apply $A$ and use linearity and $Av_i=\lambda_iv_i$: $A^{k+1}x=\sum_ic_i\lambda_i^k\,Av_i=\sum_ic_i\lambda_i^{k+1}v_i$. $\square$

For two eigenvectors in the plane:
$$\boxed{A^kx=c_1\lambda_1^k\,v_1+c_2\lambda_2^k\,v_2}.$$
The matrix acts on each eigenvector by $\lambda^k$, so you never multiply matrices $k$ times.

**Example 1 continued.** Take $x=(3,0)^\top$. Solve $c_1(1,1)+c_2(1,-2)=(3,0)$: $c_1+c_2=3$ and $c_1-2c_2=0$, so $c_1=2$, $c_2=1$. Then
$$A^3x=2\cdot5^3\,(1,1)^\top+2^3\,(1,-2)^\top=(250+8,\;250-16)^\top=(258,234)^\top.$$
Check by direct multiplication: $Ax=(12,6)^\top$, $A^2x=(54,42)^\top$, $A^3x=(258,234)^\top$. The same formula gives $A^kx=2\cdot5^k(1,1)^\top+2^k(1,-2)^\top$ for every $k$. For large $k$ the $5^k$ term dominates and $A^kx$ points almost exactly along $(1,1)^\top$.

### 4. Diagonalisation

Put the eigenvectors in the columns of $S$ and the eigenvalues on the diagonal of $\Lambda$.

> **Definition 3.24 (Diagonalisable matrix).** An $n\times n$ matrix $A$ is diagonalisable if there are an invertible $n\times n$ matrix $S$ and a diagonal matrix $\Lambda$ with $A=S\Lambda S^{-1}$.

> **Theorem 3.25 (Diagonalisation).** An $n\times n$ matrix $A$ is diagonalisable if and only if it has $n$ linearly independent eigenvectors $v_1,\dots,v_n$. In that case $S=[v_1\ \cdots\ v_n]$ and $\Lambda=\operatorname{diag}(\lambda_1,\dots,\lambda_n)$ work, and for every integer $k\ge0$
>
> $$A^k=S\Lambda^kS^{-1}.$$

*Proof.* Column $i$ of $AS$ is $Av_i$ and column $i$ of $S\Lambda$ is $\lambda_iv_i$, so $AS=S\Lambda$ says exactly that each column of $S$ satisfies $Av_i=\lambda_iv_i$. If the $v_i$ are independent eigenvectors, $S$ is square with independent columns, hence invertible, and $A=S\Lambda S^{-1}$. Conversely, if $A=S\Lambda S^{-1}$ then $AS=S\Lambda$, so the columns of $S$ are eigenvectors (nonzero and independent, since $S$ is invertible). Finally, in $(S\Lambda S^{-1})(S\Lambda S^{-1})\cdots(S\Lambda S^{-1})$ every inner $S^{-1}S$ cancels, leaving $S\Lambda^kS^{-1}$. $\square$

For Example 1, $S=\begin{pmatrix}1&1\\1&-2\end{pmatrix}$, $\Lambda=\operatorname{diag}(5,2)$ and $S^{-1}=\tfrac13\begin{pmatrix}2&1\\1&-1\end{pmatrix}$. This is the formula of Section 3 written as matrices; $S^{-1}x$ is the vector of coefficients $(c_1,c_2)$. When does it work?

> **Proposition 3.26 (Distinct eigenvalues give independent eigenvectors).** Let $v_1,v_2$ be eigenvectors of $A$ for eigenvalues $\lambda_1\neq\lambda_2$. Then $v_1,v_2$ are linearly independent. In particular a $2\times2$ matrix with two distinct eigenvalues is diagonalisable.

*Proof.* Suppose $c_1v_1+c_2v_2=0$. Apply $A-\lambda_2I$: since $(A-\lambda_2I)v_2=0$ and $(A-\lambda_2I)v_1=(\lambda_1-\lambda_2)v_1$, this gives $c_1(\lambda_1-\lambda_2)v_1=0$. As $\lambda_1\neq\lambda_2$ and $v_1\neq0$, $c_1=0$; then $c_2v_2=0$ gives $c_2=0$. The second sentence follows from Theorem 3.25. $\square$

The same holds for $n$ distinct eigenvalues of an $n\times n$ matrix (stated here without proof). **Repeated eigenvalues can fail.** $\begin{pmatrix}1&1\\0&1\end{pmatrix}$ has the eigenvalue $1$ twice but only the direction $(1,0)^\top$; there is no second independent eigenvector, so it cannot be diagonalised. Such a matrix is called defective. (The power rule $\lvert\lambda\rvert<1\Rightarrow$ decay still holds for it, but the proof needs more than this course covers.)

**Symmetric matrices are the friendly case.**

> **Theorem 3.27 (Spectral theorem).** Let $A$ be a real symmetric $n\times n$ matrix, $A^\top=A$.
>
> (i) Real eigenvectors of $A$ for different eigenvalues are perpendicular.
>
> (ii) If $n=2$, the eigenvalues of $A$ are real, and $\mathbb{R}^2$ has an orthonormal basis of eigenvectors of $A$.
>
> (iii) For every $n$ (stated without proof), the eigenvalues of $A$ are real and $A=Q\Lambda Q^\top$ with $Q$ an orthogonal matrix whose columns are eigenvectors and $\Lambda$ real diagonal.

*Proof.* (i) Let $Av_1=\lambda_1v_1$ and $Av_2=\lambda_2v_2$ with real eigenvalues and real eigenvectors. Then $\lambda_1\,v_1\cdot v_2=(Av_1)\cdot v_2=v_1^\top A^\top v_2=v_1\cdot(Av_2)=\lambda_2\,v_1\cdot v_2$, so $(\lambda_1-\lambda_2)\,v_1\cdot v_2=0$ and $v_1\cdot v_2=0$. (ii) For $A=\begin{pmatrix}a&b\\b&d\end{pmatrix}$ the discriminant of the characteristic polynomial is $(a+d)^2-4(ad-b^2)=(a-d)^2+4b^2\ge0$, so both roots are real. If the roots differ, take one real unit eigenvector for each; they are perpendicular by (i). If the roots are equal, the discriminant is zero, so $a=d$ and $b=0$, $A=aI$, and any orthonormal basis works. $\square$

Example: $\begin{pmatrix}5&2\\2&2\end{pmatrix}$ has $\operatorname{tr}=7$, $\det=6$, eigenvalues $6$ and $1$, eigenvectors $(2,1)^\top$ and $(1,-2)^\top$, and $2-2=0$. Day 5 relies on part (iii) for $A^\top A$.

### 5. Complex eigenvalues and rotation

Not every real matrix has real eigenvalues. The rotation through an angle $\theta$ is $\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix}$, with trace $2\cos\theta$ and determinant $\cos^2\theta+\sin^2\theta=1$. The equation is
$$\lambda^2-2\cos\theta\,\lambda+1=0\quad\Longrightarrow\quad\lambda=\cos\theta\pm i\sin\theta=e^{\pm i\theta}$$
by the quadratic formula and Euler's formula (Week 1, Day 5). The discriminant is $4\cos^2\theta-4=-4\sin^2\theta<0$ unless $\sin\theta=0$, so for every rotation other than $0^\circ$ and $180^\circ$ the eigenvalues are a **complex conjugate pair** and there is no real eigenvector. That is also geometrically obvious: a rotation turns every direction, so no real direction is left alone. For $\theta=60^\circ$: $\operatorname{tr}=1$, $\det=1$, $\lambda=\tfrac12\pm\tfrac{\sqrt3}{2}i=e^{\pm i\pi/3}$.

> **Proposition 3.28 (Complex eigenvalues of real matrices).** Let $A$ be a real $n\times n$ matrix.
>
> (i) If $Av=\lambda v$ with $v\in\mathbb{C}^n$ nonzero, then $A\bar{v}=\bar{\lambda}\bar{v}$. So non-real eigenvalues of $A$ come in conjugate pairs $\lambda,\bar{\lambda}$, with conjugate eigenvectors.
>
> (ii) The rotation $R_\theta=\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix}$ has eigenvalues $e^{\pm i\theta}$, and it has a real eigenvector if and only if $\sin\theta=0$.

*Proof.* (i) Take complex conjugates of $Av=\lambda v$ entry by entry; since $A$ is real, $\bar{A}=A$, so $A\bar{v}=\bar{\lambda}\bar{v}$, and $\bar{v}\neq0$. (ii) The roots of $\lambda^2-2\cos\theta\,\lambda+1=0$ are $\cos\theta\pm i\sin\theta=e^{\pm i\theta}$, as computed above. A real eigenvector needs a real eigenvalue, which happens exactly when $\sin\theta=0$; then $R_\theta=\pm I$ and every nonzero vector is an eigenvector. $\square$

A real matrix with a non-real eigenvalue $\lambda$ has a complex eigenvector, found by the same null-space method with complex arithmetic.

**Example 2.** $M=\begin{pmatrix}3&-2\\1&1\end{pmatrix}$: $\operatorname{tr}=4$, $\det=5$, discriminant $16-20=-4$, so $\lambda=2\pm i$. For $\lambda=2+i$ the vector $v=(1+i,\,1)^\top$ works: $Mv=(3+3i-2,\;1+i+1)^\top=(1+3i,\;2+i)^\top$ and $(2+i)v=(2+2i+i-1,\;2+i)^\top=(1+3i,\;2+i)^\top$. Check: $\lambda_1+\lambda_2=4$ and $\lambda_1\lambda_2=4+1=5$.

**What the size and angle mean.** Write $\lambda=\lvert\lambda\rvert e^{i\phi}$. Then $\lambda^k=\lvert\lambda\rvert^k e^{ik\phi}$ (de Moivre): each application of the matrix multiplies the size by $\lvert\lambda\rvert$ and turns by the angle $\phi$. Here $\lvert2+i\rvert=\sqrt5$. The simplest case is $W=\begin{pmatrix}0.6&-0.5\\0.5&0.6\end{pmatrix}$, a rotation scaled by $\lvert\lambda\rvert=\sqrt{0.36+0.25}=\sqrt{0.61}\approx0.78$; its orbit in Figure 3.4 (right) spirals into the origin, and $\lVert Wx\rVert=0.78\,\lVert x\rVert$ at every step. For a general real matrix with eigenvalues $a\pm bi$ the picture is the same spiral, viewed in a skewed coordinate system.

### 6. Powers: settle, blow up, or spiral

For $x_{k+1}=Ax_k$ we have $x_k=A^kx_0$, and by Proposition 3.23 each eigen-direction contributes $c_i\lambda_i^kv_i$. Since $c_i\lambda_i^kv_i$ has length $\lvert c_i\rvert\,\lvert\lambda_i\rvert^k\lVert v_i\rVert$, everything depends on the moduli $\lvert\lambda_i\rvert$.

> **Theorem 3.29 (Long-run behaviour of powers).** Let $A$ be a diagonalisable $n\times n$ matrix with eigenvalues $\lambda_1,\dots,\lambda_n$ and independent eigenvectors $v_1,\dots,v_n$, let $x_0=c_1v_1+\dots+c_nv_n$ and $x_k=A^kx_0$.
>
> (i) If $\lvert\lambda_i\rvert<1$ for every $i$, then $x_k\to0$ for every $x_0$.
>
> (ii) If $\lvert\lambda_1\rvert>\lvert\lambda_i\rvert$ for all $i\ge2$ and $c_1\neq0$, then $x_k/\lambda_1^k\to c_1v_1$, and the remainder $x_k/\lambda_1^k-c_1v_1$ shrinks like $\lvert\lambda_2/\lambda_1\rvert^k$ when $\lvert\lambda_2\rvert$ is the second-largest modulus. If moreover $\lvert\lambda_1\rvert>1$, then $\lVert x_k\rVert\to\infty$.
>
> (iii) If $\lambda_1=1$ and $\lvert\lambda_i\rvert<1$ for $i\ge2$, then $x_k\to c_1v_1$.

*Proof.* By Proposition 3.23, $x_k=\sum_ic_i\lambda_i^kv_i$, and $\lvert\lambda_i^k\rvert=\lvert\lambda_i\rvert^k\to0$ when $\lvert\lambda_i\rvert<1$; this gives (i). For (ii), $x_k/\lambda_1^k=c_1v_1+\sum_{i\ge2}c_i(\lambda_i/\lambda_1)^kv_i$, and every ratio has modulus at most $\lvert\lambda_2/\lambda_1\rvert<1$. Then $\lVert x_k\rVert=\lvert\lambda_1\rvert^k\,\lVert x_k/\lambda_1^k\rVert$, where the second factor tends to $\lvert c_1\rvert\,\lVert v_1\rVert>0$ and the first grows without bound when $\lvert\lambda_1\rvert>1$. (iii) is (ii) with $\lambda_1=1$. $\square$

So: if every eigenvalue is inside the unit circle the state settles to zero; if one eigenvalue is strictly largest in modulus and real, the direction of $x_k$ approaches its eigenvector, at the rate $\lvert\lambda_2/\lambda_1\rvert^k$ (repeating $x\mapsto Ax$ and rescaling is the **power method**); an eigenvalue of modulus $1$ keeps its part. Complex eigenvalues follow the same size test, with the spiral added.

**Example 3: settling to a nonzero state.** $C=\begin{pmatrix}0.9&0.2\\0.1&0.8\end{pmatrix}$ has trace $1.7$ and determinant $0.72-0.02=0.7$, so $\lambda^2-1.7\lambda+0.7=(\lambda-1)(\lambda-0.7)=0$. The eigenvectors are $(2,1)^\top$ for $\lambda=1$ and $(1,-1)^\top$ for $\lambda=0.7$. Starting at $x_0=(1,0)^\top=\tfrac13(2,1)^\top+\tfrac13(1,-1)^\top$:
$$x_k=\tfrac13(2,1)^\top+\tfrac13(0.7)^k(1,-1)^\top\ \longrightarrow\ \left(\tfrac23,\tfrac13\right)^\top.$$
Check $k=1$: $\tfrac13(2.7,\,0.3)^\top=(0.9,0.1)^\top=Cx_0$. The eigenvalue $1$ keeps its part; the $0.7^k$ part dies. (The columns of $C$ add to $1$, a pattern that returns for Markov chains in Week 12.) The Fibonacci recurrence in Practice C1 is the blow-up case.

### 7. Check it by computer

```python
import numpy as np

A = np.array([[4.0, 1.0], [2.0, 3.0]])
lam, S = np.linalg.eig(A)                       # eigenvalues, eigenvectors as columns
print(lam, np.trace(A), np.linalg.det(A))
print(np.allclose(A @ S, S @ np.diag(lam)))    # A S = S Lambda
x = np.array([3.0, 0.0])
print(np.linalg.matrix_power(A, 3) @ x)        # [258. 234.]
```

The order of the eigenvalues, and the scaling and signs of the columns of $S$, may differ from the hand calculation. They describe the same directions.

## Today's work

<!-- plan:start -->
**Watch:** W03V7 and W03V8. **Read:** W03R4. Practice: 18.06SC sessions 2.8 and 2.9 problems and solutions; session 3.1 (the 90-degree rotation test).

**Task.** (a) Find the eigenvalues and eigenvectors of $A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$ using trace and determinant. (b) Write $(1,0)^\top$ as a combination of the eigenvectors and compute $A^5(1,0)^\top$. (c) Find the eigenvalues of the rotation $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ and say why no real eigenvector exists. (d) The matrix $B=\begin{pmatrix}0.5&0.2\\0.1&0.4\end{pmatrix}$ has eigenvalues $0.6$ and $0.3$. What happens to $B^kx$ as $k$ grows, and why?

**Check.** (a) Trace $4$, determinant $3$, so $\lambda=3$ with $(1,1)^\top$ and $\lambda=1$ with $(1,-1)^\top$. (b) $(1,0)^\top=\tfrac12(1,1)^\top+\tfrac12(1,-1)^\top$, so $A^5(1,0)^\top=\tfrac12\cdot3^5(1,1)^\top+\tfrac12(1,-1)^\top=(122,121)^\top$. (c) $\lambda=\pm i$; a rotation by $90^\circ$ leaves no real direction unchanged. (d) Both eigenvalue magnitudes are below $1$, so $B^kx\to0$; the slow direction decays like $0.6^k$.

**Keep:** The rule "$A^k$ acts on each eigenvector by $\lambda^k$" and the stability test $|\lambda|<1$.
<!-- plan:end -->


## Practice with solutions

Work each problem on paper before opening the solution.

**A1 (routine).** Find the eigenvalues and eigenvectors of $A=\begin{pmatrix}1&2\\3&2\end{pmatrix}$. Check with trace and determinant.

<details markdown="1">
<summary>Solution</summary>

$\operatorname{tr}A=3$, $\det A=2-6=-4$. Then $\lambda^2-3\lambda-4=(\lambda-4)(\lambda+1)=0$. For $\lambda=4$: $A-4I=\begin{pmatrix}-3&2\\3&-2\end{pmatrix}$, so $v=(2,3)^\top$. For $\lambda=-1$: $A+I=\begin{pmatrix}2&2\\3&3\end{pmatrix}$, so $v=(1,-1)^\top$. Check: $4+(-1)=3=\operatorname{tr}A$ and $4\cdot(-1)=-4=\det A$; also $A(2,3)^\top=(8,12)^\top=4(2,3)^\top$.

</details>

**A2 (routine: powers).** For the matrix of A1 compute $A^4x$ for $x=(5,0)^\top$ using its eigenvectors.

<details markdown="1">
<summary>Solution</summary>

Solve $c_1(2,3)+c_2(1,-1)=(5,0)$: $3c_1-c_2=0$ gives $c_2=3c_1$, then $2c_1+3c_1=5$, so $c_1=1$, $c_2=3$. Then $A^4x=4^4(2,3)^\top+3\,(-1)^4(1,-1)^\top=(512+3,\;768-3)^\top=(515,765)^\top$. The negative eigenvalue flips the sign of its part at every step, but its size $1$ is small against $4$.

</details>

**B1 (standard: complex eigenvalues).** For $B=\begin{pmatrix}1&-4\\2&5\end{pmatrix}$ find the eigenvalues, one eigenvector, and $\lvert\lambda\rvert$. Does $x_{k+1}=Bx_k$ settle?

<details markdown="1">
<summary>Solution</summary>

$\operatorname{tr}=6$, $\det=5+8=13$, so $\lambda^2-6\lambda+13=0$ and $\lambda=3\pm2i$ (discriminant $36-52=-16$). For $\lambda=3+2i$ try $v=(2,\,-1-i)^\top$: $Bv=(2+4+4i,\;4-5-5i)^\top=(6+4i,\;-1-5i)^\top$ and $(3+2i)v=(6+4i,\;-3-3i-2i+2)^\top=(6+4i,\;-1-5i)^\top$. Here $\lvert\lambda\rvert=\sqrt{9+4}=\sqrt{13}\approx3.6>1$, so the orbit spirals outwards and does not settle. Check: $\lambda_1\lambda_2=9+4=13=\det B$.

</details>

**C1 (stretch: Fibonacci).** The Fibonacci numbers satisfy $F_{k+1}=F_k+F_{k-1}$. Write $x_k=(F_{k+1},F_k)^\top$ and $x_{k+1}=Fx_k$ with $F=\begin{pmatrix}1&1\\1&0\end{pmatrix}$. Find the eigenvalues, and explain why $F_{k+1}/F_k$ approaches the larger one. Check with $F_{10}=55$.

<details markdown="1">
<summary>Solution</summary>

$\operatorname{tr}F=1$, $\det F=-1$, so $\lambda^2-\lambda-1=0$ and $\lambda=\varphi=\tfrac{1+\sqrt5}{2}\approx1.618$ or $\psi=\tfrac{1-\sqrt5}{2}\approx-0.618$ (check: $\varphi+\psi=1$, $\varphi\psi=-1$). An eigenvector for $\lambda$ is $(\lambda,1)^\top$, since the second row of $Fv=\lambda v$ reads $\lambda=\lambda\cdot1$. Starting from $x_0=(1,0)^\top=\tfrac1{\sqrt5}\left[(\varphi,1)^\top-(\psi,1)^\top\right]$, the second entry of $x_k$ is $F_k=\tfrac{\varphi^k-\psi^k}{\sqrt5}$. Since $\lvert\psi\rvert<1$, $\psi^k\to0$ and $F_k\approx\tfrac{\varphi^k}{\sqrt5}$; so $F_{k+1}/F_k\to\varphi$. Check: $\tfrac{\varphi^{10}}{\sqrt5}\approx55.0$, and $F_{11}/F_{10}=\tfrac{89}{55}\approx1.618$.

</details>

**D1 (find the error).** A student finds the eigenvalues of $A=\begin{pmatrix}1&2\\2&1\end{pmatrix}$ by row-reducing to $\begin{pmatrix}1&2\\0&-3\end{pmatrix}$ and reading the diagonal: "the eigenvalues are $1$ and $-3$." Find the mistake with a quick check, and give the correct eigenvalues.

<details markdown="1">
<summary>Solution</summary>

The trace of $A$ is $2$, but $1+(-3)=-2$, so the claimed eigenvalues fail the trace check. Row operations change eigenvalues: eigenvalues belong to $A-\lambda I$ for a single $\lambda$, not to a reduced form. (The product of the pivots, $1\cdot(-3)=-3$, does equal $\det A$, which is why the slip is tempting.) Correct: $\lambda^2-2\lambda-3=(\lambda-3)(\lambda+1)=0$, so $\lambda=3$ and $-1$, with eigenvectors $(1,1)^\top$ and $(1,-1)^\top$.

</details>

**E1 (transfer: reflection).** From Day 1, Practice C1, the reflection in the line through $a=(1,1)^\top$ is $R=2P-I=\begin{pmatrix}0&1\\1&0\end{pmatrix}$. Find its eigenvalues and eigenvectors, and use them to say what $R^k$ is.

<details markdown="1">
<summary>Solution</summary>

$\operatorname{tr}R=0$, $\det R=-1$, so $\lambda^2-1=0$ and $\lambda=1$ or $-1$. The eigenvector for $1$ is $(1,1)^\top$ (the mirror line: reflected points stay), and for $-1$ it is $(1,-1)^\top$ (perpendicular to the mirror, which is flipped). Since $\lambda^k$ is $1$ for the first and $(-1)^k$ for the second, $R^k=I$ for even $k$ and $R^k=R$ for odd $k$.

</details>

## Common mistakes

- **Using $\det(A-\lambda)$ instead of $\det(A-\lambda I)$, or forgetting the minus sign.** The constant subtracted is $\lambda I$. Notice it when the trace of your roots does not match $\operatorname{tr}A$.
- **Eigenvalues from row reduction.** Elimination changes eigenvalues. Notice it with the trace check.
- **Believing a real matrix must have real eigenvalues.** A rotation does not. If the discriminant of the quadratic is negative, the roots are complex, and that is a correct answer.
- **Using the eigenvector formula with dependent eigenvectors.** $A=S\Lambda S^{-1}$ needs $S$ invertible. Notice it when $A-\lambda I$ for a repeated $\lambda$ has rank $1$ in a $2\times2$ problem and only one direction appears.
- **Testing $\lambda<1$ instead of $\lvert\lambda\rvert<1$.** The eigenvalue $-4$ is far from settling. Look at sizes, and for complex numbers use the modulus.

## Why it matters

Whether a repeated update $x_{k+1}=Ax_k$ settles or blows up is decided by the eigenvalue sizes, which is the linear-algebra reason a feedback loop is stable or not (Ctrl) and why signals can vanish or explode through many layers (Inf, Train). Complex eigenvalues are how a spiral or oscillation appears in a state update (Rob). Week 7 turns this into a stability test for differential and difference equations.

## Self-test

1. What do the trace and the determinant of a $2\times2$ matrix equal in terms of its eigenvalues?
2. What does an eigenvalue $\lambda=0$ say about $A$?
3. If $A$ has eigenvalues $3$ and $-\tfrac12$, what are the eigenvalues of $A^2$, and does $A^kx$ settle?
4. A real $2\times2$ matrix has the eigenvalue $1-2i$. What is the other, and what is $\lvert\lambda\rvert$?
5. Why can a rotation by $60^\circ$ not have a real eigenvector?
6. For a symmetric matrix, how are eigenvectors for different eigenvalues related?

<details markdown="1">
<summary>Answers</summary>

1. The sum and the product of the eigenvalues.
2. $A$ is singular: $Av=0$ for some $v\neq0$, so its determinant is $0$.
3. $9$ and $\tfrac14$. It does not settle: $3^k$ grows without bound (unless the coefficient of that eigenvector is zero).
4. $1+2i$ (conjugate), and $\lvert\lambda\rvert=\sqrt5$.
5. It turns every direction, so no direction is mapped onto itself; algebraically the discriminant $-4\sin^2\theta$ is negative.
6. They are perpendicular.

</details>

## Teacher's notes

<details markdown="1">
<summary>Teacher's notes</summary>

**Emphasise.** The one idea of the day is $A^kv=\lambda^kv$: along an eigenvector a matrix is a number. Everything else, diagonalisation, spirals, stability, is that sentence applied to a basis of eigenvectors. Insist on the check $Av=\lambda v$ and on trace and determinant; both take seconds and catch most errors.

**Board plan (about 30 minutes around the Read block).** Draw Figure 3.4 (left) by hand: circle, ellipse, two lines. Do Example 1 from trace and determinant to the vector $A^3x$. Then draw a spiral for complex eigenvalues and ask what changes when $\lvert\lambda\rvert$ crosses $1$. Do not evaluate the rotation through $90^\circ$ on the board; it is part of the Task.

**Ask.** Before computing: what are the eigenvalues of a projection matrix (Day 1)? What should the eigenvalues of a reflection be? What happens to $A^k$ if $\lvert\lambda\rvert=1$? Which eigenvalue decides the long-run direction?

**Spot the misconception.** A student who writes the eigenvalues as the diagonal of the echelon form needs the trace check. A student who says a rotation "has no eigenvalues" has confused real eigenvectors with eigenvalues. A student who tests $\lambda<1$ misses negative and complex cases.

**If time is short.** Drop the diagonalisation matrices (Section 4) and keep the coefficient method of Section 3, which is all the Task needs. Keep the complex-eigenvalue section: Weeks 7 and 15 use it. Do A1, B1 and D1 in class; leave C1 and E1 for Day 7.

</details>

## Go further

- Show that a real $2\times2$ matrix with a non-real eigenvalue $\lambda$ satisfies $\lvert\lambda\rvert^2=\det A$, using Proposition 3.28 and Theorem 3.22. Use it to decide from the determinant alone whether the orbit spirals in or out.
- Resource W03E2 discusses vanishing and exploding signals in deep networks. Its page does not mention eigenvalues, so the link to this lesson is the rule of Section 6, as developed in W03V8.
- Find the eigenvalues of the rotation scaled by $r$, $\begin{pmatrix}r\cos\theta&-r\sin\theta\\r\sin\theta&r\cos\theta\end{pmatrix}$, and say for which $r$ the orbit spirals inwards.
