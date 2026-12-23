# Day 2: Systems $x'=Ax$ and the Trace-Determinant Test

**Today's question.** For $x'=Ax$ with a $2\times2$ matrix, how do the eigenvalues give the solution, and can you tell from the trace and determinant alone whether every solution dies out?

**By the end of today you can:**

- solve $x'=Ax$ with real distinct eigenvalues by writing $x=c_1e^{\lambda_1t}v_1+c_2e^{\lambda_2t}v_2$ and fitting $x(0)$;
- turn a complex eigenpair into a real solution and read the decay rate and the period from $\alpha\pm i\beta$;
- classify a $2\times2$ system as a node, saddle, spiral or centre from $\tau=\operatorname{tr}A$ and $\Delta=\det A$, and give the eigenvalues that go with each;
- prove that a $2\times2$ system is stable if and only if $\tau<0$ and $\Delta>0$.

**You need.** The equation $x'=ax$ and the state form $u'=Mu$ (Day 1). Eigenvalues, eigenvectors, diagonalisation and the complex eigenvalues of a real matrix (Week 3, Day 4). Complex numbers and Euler's formula (Week 1, Day 5). Solving a $2\times2$ linear system (Week 2, Day 3).

## Study notes

### 1. One idea: look for solutions that keep their direction

> **Definition 7.13 (Linear system, stable system).** Let $A$ be an $n\times n$ matrix. A *solution* of the linear system $x'=Ax$ is a vector function $x(t)$ with that derivative at every $t$; an initial-value problem also fixes $x(0)=x_0$. The system is *stable* if every solution tends to $0$ as $t\to\infty$. For $n=2$ the picture of the paths $x(t)$ in the plane is the *phase portrait*.

On Day 1 the guess $e^{rt}$ solved the scalar equation. For $x'=Ax$ try the vector version $x(t)=e^{\lambda t}v$ with a fixed vector $v\neq0$. Then $x'=\lambda e^{\lambda t}v$ and $Ax=e^{\lambda t}Av$, which agree for every $t$ exactly when $Av=\lambda v$. So each eigenpair gives a solution that stays on the line through $v$ and is stretched by the factor $e^{\lambda t}$. Because the equation is linear, sums and multiples of solutions are solutions (superposition).

> **Theorem 7.14 (Solution by eigenvectors).** Let $A$ be an $n\times n$ matrix with $n$ linearly independent eigenvectors $v_1,\dots,v_n$ and eigenvalues $\lambda_1,\dots,\lambda_n$. For every $x_0$ the problem $x'=Ax$, $x(0)=x_0$, has exactly one solution,
>
> $$x(t)=c_1e^{\lambda_1t}v_1+\dots+c_ne^{\lambda_nt}v_n,$$
>
> where $c_1,\dots,c_n$ solve $c_1v_1+\dots+c_nv_n=x_0$.

*Proof.* The matrix $S=[v_1\ \cdots\ v_n]$ is invertible and $AS=S\Lambda$ with $\Lambda=\operatorname{diag}(\lambda_1,\dots,\lambda_n)$ (Week 3, Day 4). Let $x$ be any solution and put $y=S^{-1}x$. Then $y'=S^{-1}Ax=S^{-1}ASy=\Lambda y$. These are $n$ separate equations $y_i'=\lambda_iy_i$ with $y(0)=S^{-1}x_0=c$. By Theorem 7.3 each has exactly one solution, $y_i=c_ie^{\lambda_it}$. So $x=Sy$ is the displayed function, and reversing the steps shows that it is a solution. $\square$

The change of variables $y=S^{-1}x$ uncouples the system: in eigenvector coordinates each component lives its own life.

### 2. Real eigenvalues

> **Definition 7.15 (Node, saddle).** Let $A$ be a real $2\times2$ matrix with real eigenvalues. The origin is a *node* if the two eigenvalues are nonzero with the same sign (stable if negative, unstable if positive), and a *saddle* if they have opposite signs.

**Worked example 1 (a node).** Solve $x'=Ax$ with $A=\begin{pmatrix}-4&2\\1&-3\end{pmatrix}$ and $x(0)=(3,1)^\top$.

1. $\det(A-\lambda I)=(-4-\lambda)(-3-\lambda)-2=\lambda^2+7\lambda+10=(\lambda+2)(\lambda+5)$, so $\lambda_1=-2$, $\lambda_2=-5$.
2. For $\lambda_1=-2$: $A+2I=\begin{pmatrix}-2&2\\1&-1\end{pmatrix}$, so $v_1=(1,1)^\top$. For $\lambda_2=-5$: $A+5I=\begin{pmatrix}1&2\\1&2\end{pmatrix}$, so $v_2=(2,-1)^\top$.
3. Fit the start: $c_1+2c_2=3$ and $c_1-c_2=1$. Subtracting gives $3c_2=2$, so $c_2=\tfrac23$ and $c_1=\tfrac53$.

$$x(t)=\tfrac53e^{-2t}\begin{pmatrix}1\\1\end{pmatrix}+\tfrac23e^{-5t}\begin{pmatrix}2\\-1\end{pmatrix}.$$
Check: at $t=0$ the sum is $\left(\tfrac53+\tfrac43,\ \tfrac53-\tfrac23\right)=(3,1)$; and $x'(0)=-\tfrac{10}3(1,1)-\tfrac{10}3(2,-1)=(-10,0)$ equals $A(3,1)^\top=(-12+2,\ 3-3)=(-10,0)$. Both eigenvalues are negative, so the solution goes to $0$. Late in time the $e^{-5t}$ part has died and the path runs along $v_1$ with decay rate $2$: the *slow* eigenvalue steers the end of the motion.

**Worked example 2 (a saddle).** For $A=\begin{pmatrix}1&2\\3&0\end{pmatrix}$ we get $\lambda^2-\lambda-6=(\lambda-3)(\lambda+2)$, so $\lambda=3$ and $\lambda=-2$, with $v=(1,1)^\top$ and $(2,-3)^\top$. The solution from $(1,0)^\top=\tfrac35(1,1)^\top+\tfrac15(2,-3)^\top$ is $x=\tfrac35e^{3t}(1,1)^\top+\tfrac15e^{-2t}(2,-3)^\top$. The $e^{3t}$ term takes over and the solution runs off to infinity. Only a start exactly on the line of $(2,-3)^\top$ decays. One growing eigenvalue is enough to destroy stability, and almost every start excites it.

### 3. Complex eigenvalues

A real matrix has eigenvalues that are real or come in conjugate pairs: if $Av=\lambda v$ then $A\bar v=\bar\lambda\bar v$ (Week 3, Day 4). The solution $e^{\lambda t}v$ is then complex, but real solutions hide inside it.

> **Proposition 7.16 (Real solutions from complex ones).** Let $A$ be a real square matrix.
>
> (i) If $z(t)$ is a complex solution of $x'=Ax$, then $\operatorname{Re}z$ and $\operatorname{Im}z$ are real solutions.
>
> (ii) Let $A$ be $2\times2$ with eigenvalues $\alpha\pm i\beta$, $\beta\neq0$, and let $v=a+ib$, with real vectors $a,b$, be an eigenvector for $\alpha+i\beta$. Then $a$ and $b$ are linearly independent, and every real solution is $c_1u+c_2w$ with real constants, where
>
> $$u=e^{\alpha t}(\cos\beta t\;a-\sin\beta t\;b),\qquad w=e^{\alpha t}(\sin\beta t\;a+\cos\beta t\;b).$$

*Proof.* (i) Write $z=p+iq$. Then $z'=p'+iq'$, and $Az=Ap+iAq$ because $A$ is real. Compare real and imaginary parts. (ii) The vectors $v=a+ib$ and $\bar v=a-ib$ are eigenvectors for two different eigenvalues, so they are independent. Both are combinations of $a$ and $b$, so $a$ and $b$ are independent too. By Euler's formula, $u$ and $w$ are the real and imaginary parts of $e^{(\alpha+i\beta)t}v$, so they are solutions. Since $u(0)=a$ and $w(0)=b$, the choice $c_1a+c_2b=x(0)$ matches any real start, and by Theorem 7.14 only one solution has that start. $\square$

> **Definition 7.17 (Spiral, centre).** Let $A$ be a real $2\times2$ matrix with eigenvalues $\alpha\pm i\beta$, $\beta\neq0$. The origin is a *spiral* if $\alpha\neq0$ (stable if $\alpha<0$, unstable if $\alpha>0$) and a *centre* if $\alpha=0$.

The solutions oscillate with angular frequency $\beta$ (period $2\pi/\beta$) inside the envelope $e^{\alpha t}$.

**Worked example 3 (a spiral).** Solve $x'=Ax$ with $A=\begin{pmatrix}1&-5\\1&-3\end{pmatrix}$ and $x(0)=(1,1)^\top$.

1. $\tau=-2$ and $\Delta=-3+5=2$, so $\lambda^2+2\lambda+2=0$ and $\lambda=-1\pm i$. Here $\alpha=-1$, $\beta=1$.
2. For $\lambda=-1+i$, solve $(A-\lambda I)v=0$. The second row is $v_1+(-3-\lambda)v_2=v_1-(2+i)v_2=0$, so take $v=(2+i,\ 1)^\top=(2,1)^\top+i\,(1,0)^\top$. Check the first row: $(2-i)(2+i)-5=5-5=0$.
3. So $a=(2,1)^\top$, $b=(1,0)^\top$, and the two real solutions are $u=e^{-t}(2\cos t-\sin t,\ \cos t)^\top$ and $w=e^{-t}(2\sin t+\cos t,\ \sin t)^\top$.
4. Fit the start: $u(0)=(2,1)^\top$, $w(0)=(1,0)^\top$ and $(1,1)^\top=u(0)-w(0)$. So $x=u-w$:
$$x(t)=e^{-t}\begin{pmatrix}\cos t-3\sin t\\ \cos t-\sin t\end{pmatrix}.$$
Check: $x(0)=(1,1)^\top$. Differentiating, $x_1'=e^{-t}(-4\cos t+2\sin t)$ and $x_2'=-2e^{-t}\cos t$, so $x'(0)=(-4,-2)^\top$, and $A(1,1)^\top=(1-5,\ 1-3)^\top=(-4,-2)^\top$. They agree.

The solution spirals into the origin: it turns with period $2\pi$ and shrinks by the factor $e^{-2\pi}\approx0.0019$ per turn. Counter-clockwise or clockwise? At $(1,0)^\top$ the velocity is $A(1,0)^\top=(1,1)^\top$, which points up, so the turn is counter-clockwise.

**Worked example 4 (a centre).** For $A=\begin{pmatrix}1&-2\\5&-1\end{pmatrix}$, $\tau=0$ and $\Delta=-1+10=9$, so $\lambda=\pm3i$. An eigenvector for $3i$ is $v=(2,\ 1-3i)^\top$, so $a=(2,1)^\top$ and $b=(0,-3)^\top$. From $x(0)=(1,0)^\top=\tfrac12a+\tfrac16b$ the solution is $\tfrac12u+\tfrac16w$:
$$x(t)=\begin{pmatrix}\cos3t+\tfrac13\sin3t\\ \tfrac53\sin3t\end{pmatrix}.$$
Check: $x_1'=-3\sin3t+\cos3t$ equals $x_1-2x_2$, and $x_2'=5\cos3t$ equals $5x_1-x_2$. The path returns to its start after time $2\pi/3$. It is a closed ellipse, not a circle: a centre neither grows nor decays, but the distance from the origin can vary during a turn.

![Four phase portraits of planar linear systems: a stable node where all curves flow into the origin tangent to the slow eigenvector, a saddle where curves approach along one eigenvector direction and leave along the other, a stable spiral, and a centre made of nested closed ellipses](../../assets/figures/w07/d2-portraits.svg)

*Figure 7.3. Phase portraits of the matrices of Worked examples 1 to 4. Dashed lines are the eigenvector directions where the eigenvalues are real. Arrows show the direction of motion.*

### 4. The trace-determinant test

You do not need the eigenvectors to decide stability. One case is still open: a repeated eigenvalue with only one eigenvector direction.

> **Proposition 7.18 (A repeated eigenvalue).** Let $A$ be a $2\times2$ matrix whose two eigenvalues both equal $\lambda$. Then $(A-\lambda I)^2=0$, and for every $x_0$ the problem $x'=Ax$, $x(0)=x_0$, has exactly one solution,
>
> $$x(t)=e^{\lambda t}\bigl(x_0+t\,(A-\lambda I)x_0\bigr).$$

*Proof.* Here $\operatorname{tr}A=2\lambda$ and $\det A=\lambda^2$. Multiplying out shows that every $2\times2$ matrix satisfies $A^2-(\operatorname{tr}A)A+(\det A)I=0$, which here reads $N^2=0$ with $N=A-\lambda I$. Let $x$ be a solution and put $y=e^{-\lambda t}x$. Then $y'=e^{-\lambda t}(x'-\lambda x)=Ny$ and $y''=Ny'=N^2y=0$. So $y'$ is the constant $Ny(0)=Nx_0$ and $y=x_0+tNx_0$. This $y$ does satisfy $y'=Ny$, because $N^2x_0=0$. $\square$

> **Theorem 7.19 (Eigenvalue test for two equations).** Let $A$ be a real $2\times2$ matrix. The system $x'=Ax$ is stable if and only if both eigenvalues have negative real part.

*Proof.* Suppose both real parts are negative. With two independent eigenvectors, each term of Theorem 7.14 has length $\lvert c_i\rvert e^{(\operatorname{Re}\lambda_i)t}\lVert v_i\rVert\to0$. Otherwise the eigenvalue is repeated, hence real, and in Proposition 7.18 both $e^{\lambda t}$ and $te^{\lambda t}$ tend to $0$ (for $k=-\lambda>0$, $e^{kt}\ge\tfrac12k^2t^2$, so $te^{-kt}\le2/(k^2t)$). Conversely, if an eigenvalue has $\operatorname{Re}\lambda\ge0$ and eigenvector $v$, then $z=e^{\lambda t}v$ is a solution with $\lVert z(t)\rVert\ge\lVert v\rVert$. So $z$ does not tend to $0$, and hence at least one of the real solutions $\operatorname{Re}z$, $\operatorname{Im}z$ (Proposition 7.16) does not either. $\square$

The characteristic polynomial of a $2\times2$ matrix is $\lambda^2-\tau\lambda+\Delta$, with $\tau=\operatorname{tr}A=a+d$ and $\Delta=\det A=ad-bc$, so
$$\lambda=\frac{\tau\pm\sqrt{\tau^2-4\Delta}}2,\qquad \lambda_1+\lambda_2=\tau,\quad \lambda_1\lambda_2=\Delta.$$

> **Theorem 7.20 (Trace-determinant test).** A real $2\times2$ system $x'=Ax$ is stable if and only if $\tau<0$ and $\Delta>0$.

*Proof.* By Theorem 7.19 we need both real parts negative. (i) Real eigenvalues: $\Delta=\lambda_1\lambda_2>0$ means they have the same sign, and $\tau=\lambda_1+\lambda_2<0$ means that sign is negative. Conversely two negative numbers have positive product and negative sum. (ii) Complex eigenvalues $\alpha\pm i\beta$ with $\beta\neq0$: then $\Delta=\alpha^2+\beta^2>0$ automatically and $\tau=2\alpha$, so $\alpha<0$ is the same as $\tau<0$. $\square$

> **Proposition 7.21 (Reading the type from $\tau$ and $\Delta$).** For a real $2\times2$ matrix:
>
> (i) if $\Delta<0$, the origin is a saddle;
>
> (ii) if $\Delta>0$ and $\tau^2\ge4\Delta$, it is a node, stable for $\tau<0$ and unstable for $\tau>0$;
>
> (iii) if $\tau^2<4\Delta$, the eigenvalues are $\alpha\pm i\beta$ with $\alpha=\tau/2$ and $\beta=\sqrt{\Delta-\tau^2/4}$: a stable spiral for $\tau<0$, an unstable spiral for $\tau>0$, a centre for $\tau=0$;
>
> (iv) if $\Delta=0$, one eigenvalue is $0$ and the system is not stable.

*Proof.* Use the formula for $\lambda$. (i) The square root is real and the product is negative. (ii) The roots are real; their product is positive, so they share a sign, which is the sign of their sum. (iii) The square root is imaginary. (iv) An eigenvector $v$ for $0$ gives the solution $x(t)=v$, which never decays. $\square$

Figure 7.4 shows these regions. On the parabola $\tau^2=4\Delta$, away from the origin, the node has a repeated eigenvalue (Proposition 7.18).

![The plane of trace tau and determinant delta, divided by the horizontal axis and the parabola delta equals tau squared over four into regions labelled saddle, stable and unstable node, stable and unstable spiral, with four example matrices plotted as points](../../assets/figures/w07/d2-trace-det.svg)

*Figure 7.4. The trace-determinant plane. The stable region is the upper left quadrant: $\tau<0$ and $\Delta>0$. The points are the four worked examples: $(-7,10)$ node, $(1,-6)$ saddle, $(-2,2)$ spiral, $(0,9)$ centre.*

**Worked example 5.** Classify $M=\begin{pmatrix}3&-2\\4&-1\end{pmatrix}$. $\tau=2$, $\Delta=-3+8=5$, so $\tau^2-4\Delta=4-20=-16<0$: a spiral, and since $\tau>0$ an unstable one. The eigenvalues are $\tfrac{2\pm\sqrt{-16}}2=1\pm2i$: growth rate $1$, period $\pi$. For $N=\begin{pmatrix}-3&1\\1&-3\end{pmatrix}$, $\tau=-6$, $\Delta=8$ and $\tau^2-4\Delta=4>0$: a stable node with eigenvalues $-2$ and $-4$.

### 5. Check it by computer

```python
import numpy as np

def classify(A):
    A = np.array(A, float)
    tau, det = np.trace(A), np.linalg.det(A)
    if abs(det) < 1e-9: return 'zero eigenvalue'
    if det < 0: return 'saddle'
    if abs(tau) < 1e-9: return 'centre'
    kind = 'node' if tau**2 - 4*det > -1e-9 else 'spiral'
    return ('stable ' if tau < 0 else 'unstable ') + kind

for A in ([[3, -2], [4, -1]], [[-3, 1], [1, -3]], [[1, 2], [2, 4]], [[-4, 1], [-1, -2]]):
    print(classify(A), np.linalg.eigvals(A))
```

## Today's work

<!-- plan:start -->
**Watch:** W07V5 and W07V6. **Read:** W07R4 and W07R5. Practice: Problem Set 8 Part I with solutions.

**Task.** (a) For $A=\begin{bmatrix}0&1\\-2&-3\end{bmatrix}$ give the trace and determinant and decide stability. (b) For $B=\begin{bmatrix}-1&2\\-2&-1\end{bmatrix}$ find the eigenvalues and describe the solution. (c) For the rotation $C=\begin{bmatrix}0&1\\-1&0\end{bmatrix}$ find the eigenvalues and say what the solution does. (d) State the trace-determinant condition for stability of a $2\times2$ system and check it on $A$ and $B$.

**Check.** (a) Trace $-3$, determinant $2$: stable node. (b) $-1\pm2i$: a stable spiral. (c) $\pm i$: a rotation that neither grows nor decays. (d) Stable if and only if trace $<0$ and determinant $>0$: $A$ ($-3$, $2$) and $B$ ($-2$, $5$) both satisfy it.

**Keep:** The four classifications, with eigenvalues written next to each.
<!-- plan:end -->


## Practice with solutions

Work each problem on paper before opening the solution.

**A1 (routine).** For $A=\begin{pmatrix}-2&3\\-1&-4\end{pmatrix}$ compute $\tau$ and $\Delta$, classify the system, and give the eigenvalues.

<details markdown="1">

<summary>Solution</summary>

$\tau=-6$ and $\Delta=8+3=11$. Then $\tau^2-4\Delta=36-44=-8<0$, so it is a spiral, and $\tau<0$ makes it stable. The eigenvalues are $\dfrac{-6\pm\sqrt{-8}}2=-3\pm i\sqrt2$. Check: sum $-6$, product $9+2=11$.

</details>

**A2 (routine).** Solve $x'=Ax$ for $A=\begin{pmatrix}-3&1\\2&-2\end{pmatrix}$, $x(0)=(4,-1)^\top$.

<details markdown="1">

<summary>Solution</summary>

$\tau=-5$, $\Delta=6-2=4$, so $\lambda^2+5\lambda+4=(\lambda+1)(\lambda+4)$: $\lambda=-1,-4$. For $-1$: $A+I=\begin{pmatrix}-2&1\\2&-1\end{pmatrix}$, $v=(1,2)^\top$. For $-4$: $A+4I=\begin{pmatrix}1&1\\2&2\end{pmatrix}$, $v=(1,-1)^\top$. Fit: $c_1+c_2=4$ and $2c_1-c_2=-1$ give $c_1=1$, $c_2=3$. So $x=e^{-t}(1,2)^\top+3e^{-4t}(1,-1)^\top$. Check: $x(0)=(4,-1)$ and $x'(0)=-(1,2)-12(1,-1)=(-13,10)$, and $A(4,-1)^\top=(-13,10)$.

</details>

**B1 (standard).** For $A=\begin{pmatrix}0&1\\k&-4\end{pmatrix}$ find all $k$ for which $x'=Ax$ is stable. Classify the system for $k=-3$, $k=-4$ and $k=-8$.

<details markdown="1">

<summary>Solution</summary>

$\tau=-4<0$ always, and $\Delta=-k$. Stable exactly when $\Delta>0$, that is $k<0$. The discriminant is $\tau^2-4\Delta=16+4k$. For $k=-3$: $4>0$, a stable node with $\lambda=-1,-3$. For $k=-4$: $0$, on the parabola, repeated eigenvalue $-2$. For $k=-8$: $-16<0$, a stable spiral with $\lambda=-2\pm2i$. This is the equation $x''+4x'-kx=0$: a stronger spring means oscillation.

</details>

**C1 (stretch).** The system matrix of $x''+bx'+10x=0$ with $b>0$ has $\tau=-b$ and $\Delta=10$. Find the value of $b$ at which the motion changes from oscillating to non-oscillating, and the angular frequency of the oscillation when $b=2$.

<details markdown="1">

<summary>Solution</summary>

The change happens on the parabola $\tau^2=4\Delta$: $b^2=40$, so $b=2\sqrt{10}\approx6.325$. For $b<2\sqrt{10}$ the eigenvalues are complex. For $b=2$: $\beta=\sqrt{\Delta-\tau^2/4}=\sqrt{10-1}=3$, with $\alpha=-1$.

</details>

**D1 (find the error).** A student says: "$A=\begin{pmatrix}-1&4\\2&-1\end{pmatrix}$ has trace $-2<0$, so the system is stable." Find the error and give the eigenvalues.

<details markdown="1">

<summary>Solution</summary>

A negative trace is necessary but not sufficient: stability also needs $\Delta>0$. Here $\Delta=1-8=-7<0$, so the eigenvalues have opposite signs: $\lambda^2+2\lambda-7=0$ gives $\lambda=-1\pm\sqrt8$, that is $1.83$ and $-3.83$. It is a saddle, and unstable.

</details>

**E1 (transfer: two connected cells).** Two cells exchange a substance: $x_1'=-x_1+x_2$, $x_2'=x_1-x_2$. Find $x(t)$ from $x(0)=(3,1)^\top$ and explain why the answer settles even though $\Delta=0$.

<details markdown="1">

<summary>Solution</summary>

$A=\begin{pmatrix}-1&1\\1&-1\end{pmatrix}$ has $\tau=-2$, $\Delta=0$, so $\lambda=0$ and $-2$, with $v=(1,1)^\top$ and $(1,-1)^\top$. Fit $(3,1)^\top=2(1,1)^\top+1\cdot(1,-1)^\top$, so $x=(2,2)^\top+e^{-2t}(1,-1)^\top$. The solution tends to $(2,2)$, not to $0$. The zero eigenvalue goes with a conserved total: $(x_1+x_2)'=0$, so $x_1+x_2=4$ for ever. The test is for decay to $0$; here the system settles at a nonzero equilibrium instead.

</details>

## Common mistakes

- **Checking only the trace.** $\tau<0$ is necessary but not sufficient. Always compute both numbers, and ask whether the two eigenvalues could have opposite signs ($\Delta<0$).
- **Reading $\tau^2-4\Delta$ with the wrong sign.** Positive means real roots, negative means complex. If you find a node with $\tau=0$, recheck: $\tau=0$ and $\Delta>0$ always gives a centre.
- **Using an eigenvector with the wrong eigenvalue.** After finding $v$, compute $Av$ and compare it with $\lambda v$. The check is one line.
- **Leaving the answer complex.** For a real system and a real start, $x(t)$ is real. Take the real and imaginary parts of $e^{\lambda t}v$ and fit the real start with them.
- **Calling a centre stable in the same sense as a node.** The solution stays bounded but never decays, so "every solution tends to $0$" fails.

## Why it matters

A robot joint under feedback, a vehicle holding a heading and a damped sensor mount are all close to $x'=Ax$ near their operating point, and the controller is designed so that the eigenvalues of $A$ have negative real parts (Ctrl, Rob). One entry with the wrong sign can turn a stable loop into a saddle, which is why the determinant matters as much as the trace. The rate $\alpha$ is the time scale on which disturbances die out, and $\beta$ is the ringing frequency that an engineer sees on a step response (Ctrl). In training, gradient flow near a minimum with positive definite Hessian $H$ has the matrix $-H$, which is symmetric, so its eigenvalues are real and negative and it settles without spiralling (Train).

## Self-test

1. For $A=\begin{pmatrix}a&b\\c&d\end{pmatrix}$ write $\tau$ and $\Delta$.
2. What does $\Delta<0$ tell you about the eigenvalues?
3. A system has $\lambda=-3\pm4i$. What are the decay rate and the period?
4. Can a system with $\tau>0$ be stable?
5. Why does the formula $c_1e^{\lambda_1t}v_1+c_2e^{\lambda_2t}v_2$ need $v_1,v_2$ to be independent?

<details markdown="1">

<summary>Answers</summary>

1. $\tau=a+d$ and $\Delta=ad-bc$.
2. They are real and have opposite signs (their product is negative): a saddle.
3. Decay rate $3$ (the envelope is $e^{-3t}$) and period $\tfrac{2\pi}4=\tfrac\pi2\approx1.571$.
4. No. If the eigenvalues are real, $\tau>0$ means at least one is positive; if complex, $\alpha=\tau/2>0$.
5. At $t=0$ the formula must reproduce any start, so $x(0)=c_1v_1+c_2v_2$ must be solvable for every $x(0)$. That needs $v_1,v_2$ to span the plane.

</details>

## Teacher's notes

<details markdown="1">

<summary>Teacher's notes</summary>

**Emphasise.** Three facts, in this order: an eigenvector gives a solution that keeps its direction; complex eigenvalues give rotation at rate $\beta$ and decay at rate $\alpha$; and the trace and determinant are the sum and product of the eigenvalues, so they decide the signs without any eigenvector. The proof of Theorem 7.20 is short and worth doing at the board.

**Board plan (about 25 minutes).** Do Worked example 1 completely, then draw the portrait in the eigenvector axes: first the two lines, then arrows on them, then a few curves that bend toward the slow direction. Then derive $\lambda^2-\tau\lambda+\Delta$ and sketch the $(\tau,\Delta)$ plane (Figure 7.4), adding the parabola last.

**Ask.** If both eigenvalues are negative, along which direction do curves approach the origin, and why? Is the sign of $\beta$ meaningful? (No: it only labels the conjugate pair; the direction of turning comes from the matrix.) What does $\Delta=\tau^2/4$ mean for the eigenvalues?

**Spot the misconception.** Students who decide stability from the trace alone, and students who leave complex answers. Ask for the sum and product of the eigenvalues as a check on every characteristic polynomial.

**If time is short.** Do Worked examples 1 and 3, Theorem 7.20 and a few lines of Proposition 7.21. Leave the saddle and the centre to a five-minute demonstration with the portraits, and set the proofs of Propositions 7.16 and 7.18 as reading. C1 and E1 can move to Day 7.

</details>

## Go further

- Let $x$ and $y$ be two solutions of a $2\times2$ system and put $W=x_1y_2-x_2y_1$, the signed area of the parallelogram they span. Show that $W'=\tau W$: the trace is the rate at which areas grow.
- On the parabola $\tau^2=4\Delta$, compare the paths for $A=\lambda I$ with those for a matrix that has only one eigenvector direction, using Proposition 7.18.
- A $3\times3$ system is stable if all three eigenvalues have negative real part. Why can the trace and determinant alone no longer decide it?
