# Day 4: Difference Equations

**Today's question.** A state is updated in steps, $x_{k+1}=Ax_k$: where is it after $k$ steps, and when does it settle?

**By the end of today you can:**

- write $x_k=A^kx_0$, compute a matrix power by repeated squaring and expand the solution in eigenvectors;
- turn a second-order recurrence into a first-order system and find the long-run ratio of its terms;
- decide stability from $\lvert\lambda\rvert<1$ and contrast this with the test of Day 3;
- find the fixed point of $x_{k+1}=Ax_k+b$ and say when the iteration converges to it.

**You need.** Powers acting on eigenvectors and diagonalisation (Week 3, Day 4). The polar form of a complex number and de Moivre's formula (Week 1, Day 5). Repeated eigenvalues (Day 2) and the matrix exponential (Day 3).

## Study notes

### 1. Steps instead of time

> **Definition 7.32 (Linear difference equation, stability).** A *linear difference equation*, or *recurrence*, is $x_{k+1}=Ax_k$ for $k=0,1,2,\dots$, with a square matrix $A$ and a given start $x_0$. The sequence $x_0,x_1,x_2,\dots$ is the *orbit* of $x_0$. The equation is *stable* if every orbit tends to $0$.

In the scalar case $x_{k+1}=ax_k$ the orbit is $x_k=a^kx_0$. For $\lvert a\rvert<1$ it decays, for $\lvert a\rvert>1$ it grows, for $\lvert a\rvert=1$ it keeps its size, and a negative $a$ makes the sign alternate (Figure 7.6, left).

> **Theorem 7.33 (Solution by powers and eigenvectors).** For every square matrix $A$ and start $x_0$, the recurrence has exactly one solution, $x_k=A^kx_0$. If moreover $A$ has independent eigenvectors $v_1,\dots,v_n$ with eigenvalues $\lambda_i$, and $x_0=c_1v_1+\dots+c_nv_n$, then
>
> $$x_k=c_1\lambda_1^kv_1+\dots+c_n\lambda_n^kv_n.$$

*Proof.* Each term fixes the next, so there is only one orbit from $x_0$, and by induction it is $A^kx_0$. The expansion is the rule for powers acting on eigenvectors (Week 3, Day 4). $\square$

This is the step version of Theorem 7.14, with $\lambda^k$ in the place of $e^{\lambda t}$.

![Left: four scalar sequences a to the power k against the step number, decaying, alternating while decaying, constant, and growing. Right: the points of a planar orbit spiralling into the origin](../../assets/figures/w07/d4-sequences.svg)

*Figure 7.6. Left: $a^k$ for four values of $a$; only $a=0.8$ and $a=-0.9$ die out. Right: an orbit of a matrix with eigenvalues $0.5\pm0.6i$, of size about $0.78$, turns and shrinks at every step.*

**Powers by hand.** To reach a high power, square repeatedly: $A^2=AA$, $A^4=A^2A^2$, $A^8=A^4A^4$. Then combine, for example $A^6=A^4A^2$. This takes far fewer multiplications than multiplying by $A$ over and over.

**Worked example 1.** Take $A=\begin{pmatrix}0.7&0.2\\0.3&0.2\end{pmatrix}$ and $x_0=(3,-2)^\top$. The equation $\lambda^2-0.9\lambda+0.08=0$ gives $\lambda=0.8$ and $0.1$, with eigenvectors $(2,1)^\top$ and $(1,-3)^\top$. Since $x_0=(2,1)^\top+(1,-3)^\top$,
$$x_k=0.8^k\begin{pmatrix}2\\1\end{pmatrix}+0.1^k\begin{pmatrix}1\\-3\end{pmatrix}.$$
Check $k=1$: the formula gives $(1.7,\,0.5)^\top=Ax_0$. Both sizes are below $1$, so the orbit tends to $0$. The part with $0.1^k$ dies first, and after a few steps $x_k$ points along $(2,1)^\top$.

### 2. When does it settle?

> **Theorem 7.34 (Stability of $x_{k+1}=Ax_k$).** Let $A$ be a real square matrix.
>
> (i) If the recurrence is stable, every eigenvalue of $A$ has $\lvert\lambda\rvert<1$.
>
> (ii) If every eigenvalue has $\lvert\lambda\rvert<1$ and $A$ is diagonalisable or $2\times2$, the recurrence is stable.
>
> (iii) The conclusion of (ii) holds for every square matrix.

*Proof.* (i) Let $Av=\lambda v$ with $\lvert\lambda\rvert\ge1$. Then $\lVert A^kv\rVert=\lvert\lambda\rvert^k\lVert v\rVert\ge\lVert v\rVert$. Because $A$ is real, $A^kv$ is the orbit of $\operatorname{Re}v$ plus $i$ times the orbit of $\operatorname{Im}v$, so at least one of these two real orbits does not tend to $0$. (ii) For diagonalisable $A$ each term of Theorem 7.33 has length $\lvert c_i\rvert\lvert\lambda_i\rvert^k\lVert v_i\rVert\to0$. Otherwise $A$ is $2\times2$ with a repeated, hence real, eigenvalue, and $N=A-\lambda I$ has $N^2=0$ (Proposition 7.18). Induction gives $A^k=\lambda^kI+k\lambda^{k-1}N$. Here $\lambda^k\to0$. If $\lambda\neq0$, the ratio of successive values of $k\lvert\lambda\rvert^{k-1}$ tends to $\lvert\lambda\rvert<1$, so these tend to $0$ too; if $\lambda=0$, then $A^2=0$. $\square$

Part (iii), for defective matrices of size $3$ or more, is stated without proof: it needs the Jordan form, and this week's resources do not prove it. Resource W07V8 states the criterion $\lvert\lambda\rvert<1$.

For complex $\lambda=\rho e^{i\theta}$, each step multiplies the size of that mode by $\rho$ and turns it through $\theta$ (Week 3, Day 4). The entries of $A$ alone do not tell you: a matrix whose entries are all below $1$ can still have $\rho>1$ (problem A2).

The two tests of the week, side by side:

| | $x'=Ax$ | $x_{k+1}=Ax_k$ |
|---|---|---|
| Solution | $e^{At}x_0$ | $A^kx_0$ |
| Mode of an eigenpair | $e^{\lambda t}v$ | $\lambda^kv$ |
| Stable when every eigenvalue has | $\operatorname{Re}\lambda<0$ | $\lvert\lambda\rvert<1$ |

So $\lambda=-2$ is safe for the differential equation and unsafe for the recurrence, and $\lambda=\tfrac12$ is the other way round.

### 3. Second-order recurrences

A rule such as $x_{k+1}=x_k+2x_{k-1}$ needs two old values. Stack them into a state $s_k=(x_k,x_{k-1})^\top$, the step version of the state form of Day 1.

> **Proposition 7.35 (Second-order recurrence).** Let $q\neq0$, let $x_0,x_1$ be given and let $x_{k+1}=px_k+qx_{k-1}$ for $k\ge1$.
>
> (i) With $s_k=(x_k,x_{k-1})^\top$ this is $s_{k+1}=As_k$, where $A=\begin{pmatrix}p&q\\1&0\end{pmatrix}$ has characteristic equation $r^2-pr-q=0$.
>
> (ii) If the roots $r_1,r_2$ differ, then $x_k=C_1r_1^k+C_2r_2^k$. If there is one repeated root $r$, then $x_k=(C_1+C_2k)\,r^k$. In both cases $x_0$ and $x_1$ fix the constants.

*Proof.* (i) The first row of $s_{k+1}=As_k$ is the recurrence and the second says $x_k=x_k$. Also $\det(A-rI)=(p-r)(-r)-q=r^2-pr-q$. (ii) The values $x_0,x_1$ determine the whole sequence, so it is enough to show that the formula obeys the rule and can match them. A root satisfies $r^2=pr+q$, so $r^k$ obeys the rule, and so do combinations. The conditions $C_1+C_2=x_0$, $C_1r_1+C_2r_2=x_1$ can be solved because $r_1\neq r_2$. For a repeated root, $p=2r$ and $q=-r^2$, so for $x_k=kr^k$,
$$x_{k+1}-px_k-qx_{k-1}=r^{k+1}\bigl[(k+1)-2k+(k-1)\bigr]=0.$$
Then $C_1=x_0$ and $(C_1+C_2)\,r=x_1$ can be solved because $r\neq0$, which follows from $q\neq0$. $\square$

If the roots are complex, $\rho e^{\pm i\theta}$, then $r^k=\rho^ke^{\pm ik\theta}$ and real data give $x_k=\rho^k(C_1\cos k\theta+C_2\sin k\theta)$, by the argument used for Theorem 7.10.

> **Proposition 7.36 (Long-run ratio).** In Proposition 7.35 let the roots be real with $\lvert r_1\rvert>\lvert r_2\rvert$, and let $C_1\neq0$. Then $x_{k+1}/x_k\to r_1$.

*Proof.* Put $\sigma=r_2/r_1$, so $\lvert\sigma\rvert<1$. Then
$$\frac{x_{k+1}}{x_k}=r_1\,\frac{C_1+C_2\sigma^{k+1}}{C_1+C_2\sigma^k}\to r_1,$$
since $\sigma^k\to0$. In particular $x_k\neq0$ for large $k$. $\square$

**Worked example 2.** Let $x_{k+1}=x_k+2x_{k-1}$, $x_0=0$, $x_1=1$. The terms are $0,1,1,3,5,11,21,43$. Here $A=\begin{pmatrix}1&2\\1&0\end{pmatrix}$, and
$$A^2=\begin{pmatrix}3&2\\1&2\end{pmatrix},\quad A^4=\begin{pmatrix}11&10\\5&6\end{pmatrix},\quad A^6=A^4A^2=\begin{pmatrix}43&42\\21&22\end{pmatrix}.$$
The state $s_1=(x_1,x_0)^\top=(1,0)^\top$, so $s_{n+1}=A^ns_1$ is the first column of $A^n$: $A^6$ gives $x_7=43$ and $x_6=21$. The roots of $r^2-r-2$ are $2$ and $-1$, and fitting the start gives $x_k=\tfrac13\bigl(2^k-(-1)^k\bigr)$. The ratios $\tfrac{11}5,\tfrac{21}{11},\tfrac{43}{21}$ close in on $2$.

**Worked example 3 (complex roots).** Let $x_{k+1}=x_k-\tfrac12x_{k-1}$ with $x_0=x_1=1$. The roots of $r^2-r+\tfrac12$ are $\tfrac12\pm\tfrac12i=\tfrac{1}{\sqrt2}e^{\pm i\pi/4}$. So $x_k=2^{-k/2}\bigl(C_1\cos\tfrac{k\pi}4+C_2\sin\tfrac{k\pi}4\bigr)$. From $x_0=1$ we get $C_1=1$, and from $x_1=1$ we get $C_2=1$. The terms $1,1,\tfrac12,0,-\tfrac14,-\tfrac14,-\tfrac18,0,\tfrac1{16}$ swing with a period of $8$ steps and shrink by the factor $\tfrac1{16}$ each period.

### 4. A constant input: affine recurrences

> **Definition 7.37 (Affine recurrence, fixed point).** An *affine recurrence* is $x_{k+1}=Ax_k+b$. A *fixed point* is a vector $x^*$ with $x^*=Ax^*+b$.

> **Theorem 7.38 (Affine recurrence).** Let $1$ not be an eigenvalue of $A$. Then:
>
> (i) there is exactly one fixed point, $x^*=(I-A)^{-1}b$;
>
> (ii) $x_k=x^*+A^k(x_0-x^*)$;
>
> (iii) $x_k\to x^*$ for every start exactly when $x_{k+1}=Ax_k$ is stable. For a single equation $x_{k+1}=ax_k+b$ with $a\neq1$, this means $\lvert a\rvert<1$.

*Proof.* (i) The condition is $(I-A)x=b$, and $I-A$ is invertible because $(I-A)v=0$ would mean $Av=v$. (ii) Subtract $x^*=Ax^*+b$ from $x_{k+1}=Ax_k+b$: the error $e_k=x_k-x^*$ obeys $e_{k+1}=Ae_k$, so $e_k=A^ke_0$. (iii) The error is an orbit of the linear recurrence, and $e_0$ can be any vector. For one equation use $e_k=a^ke_0$. $\square$

**Worked example 4.** For $x_{k+1}=-0.75\,x_k+7$ with $x_0=0$ the fixed point is $x^*=7/1.75=4$, so $x_k=4-4\,(-0.75)^k$. The terms $0,7,1.75,5.6875,\dots$ jump from one side of $4$ to the other and close in.

### 5. Sampling a differential equation

> **Proposition 7.39 (Sampling).** Let $h>0$ and let $u'=Au$. The samples $x_k=u(kh)$ satisfy $x_{k+1}=e^{Ah}x_k$. If $Av=\lambda v$, then $e^{Ah}v=e^{\lambda h}v$, and $\lvert e^{\lambda h}\rvert=e^{h\operatorname{Re}\lambda}$.

*Proof.* By Theorem 7.25 and Corollary 7.26, $u((k+1)h)=e^{A(kh+h)}u(0)=e^{Ah}e^{Akh}u(0)=e^{Ah}x_k$. Every term of the series of $e^{Ah}$ acts on $v$ by a power of $\lambda$, so $e^{Ah}v=e^{\lambda h}v$. Finally $\lvert e^{(\alpha+i\beta)h}\rvert=e^{\alpha h}$. $\square$

So $\lvert e^{\lambda h}\rvert<1$ exactly when $\operatorname{Re}\lambda<0$: the two tests are one test, seen through the map $\lambda\mapsto\mu=e^{\lambda h}$ (Figure 7.7).

![Left: the plane of lambda with the left half plane shaded and five points marked, three inside it and two outside. Right: the plane of mu with the unit disc shaded and the images of the same points, the three from the left inside the disc and the other two outside](../../assets/figures/w07/d4-exp-map.svg)

*Figure 7.7. Sampling every $h=0.5$ sends each $\lambda$ to $\mu=e^{h\lambda}$. The left half-plane goes into the unit disc, so decaying modes stay decaying.*

### 6. A link to Week 12

A Markov chain updates a row of probabilities by $\pi_{k+1}=\pi_kP$, where each row of $P$ adds to $1$. In column form, $p=\pi^\top$, this is $p_{k+1}=P^\top p_k$, today's equation. For such matrices $1$ is an eigenvalue: $P$ keeps the vector of ones, and $P^\top$ has the same eigenvalues. So the orbit does not die out, and if the other eigenvalues are below $1$ in size it can settle on a fixed distribution (problem E1).

### 7. Check it by computer

```python
import numpy as np

A = np.array([[0.7, 0.2], [0.3, 0.2]])
x0 = np.array([3.0, -2.0])
x = x0.copy()
for k in range(10):
    x = A @ x
print(x)
print(np.linalg.matrix_power(A, 10) @ x0)             # the same vector
print(np.linalg.eigvals(A))                           # 0.8 and 0.1
print(2 * 0.8**10 + 0.1**10, 0.8**10 - 3 * 0.1**10)   # the eigen-expansion
```

## Today's work

<!-- plan:start -->
**Watch:** W07V8. **Read:** the Lecture 22 summary (W07R6-R8). Practice: 18.06SC lecture 22 problems and solutions.

**Task.** (a) Write the Fibonacci recurrence $F_{k+1}=F_k+F_{k-1}$ as $x_{k+1}=Ax_k$ with $x_k=(F_k,F_{k-1})^\top$. Compute $A^{10}$ and read off $F_{10}$. (b) Find the eigenvalues of $A$ and the long-run ratio $F_{k+1}/F_k$. (c) For $M=\begin{bmatrix}0.5&0.2\\0.1&0.4\end{bmatrix}$ find the eigenvalues and say whether $x_{k+1}=Mx_k$ settles. (d) For $x_{k+1}=0.5x_k+1$ find the fixed point and the condition on the coefficient for convergence.

**Check.** (a) $A=\begin{bmatrix}1&1\\1&0\end{bmatrix}$ and $A^{10}=\begin{bmatrix}89&55\\55&34\end{bmatrix}$, so $F_{10}=55$. (b) $\frac{1\pm\sqrt5}2$; the ratio tends to $\frac{1+\sqrt5}2\approx1.618$. (c) $0.6$ and $0.3$, both below one in magnitude: it settles to $0$. (d) The fixed point is $\frac{1}{1-0.5}=2$; convergence needs $|a|<1$.

**Keep:** The matrix power, the two stability rules side by side (ODE: real part below zero; difference equation: magnitude below one), and the link to the Week 12 transition matrix.
<!-- plan:end -->


## Practice with solutions

Work each problem on paper before opening the solution.

**A1 (routine).** For $x_{k+1}=-0.6\,x_k+8$ with $x_0=0$, find the fixed point, a formula for $x_k$ and $x_3$.

<details markdown="1">

<summary>Solution</summary>

$x^*=8/1.6=5$ and $x_k=5-5\,(-0.6)^k$. So $x_3=5+5\cdot0.216=6.08$. Check by stepping: $8,\ 3.2,\ 6.08$.

</details>

**A2 (routine).** Do the orbits of $P=\begin{pmatrix}0.3&0.6\\0.2&0.7\end{pmatrix}$ and of $Q=\begin{pmatrix}0.6&-0.9\\0.9&0.6\end{pmatrix}$ settle at $0$?

<details markdown="1">

<summary>Solution</summary>

For $P$: $\lambda^2-\lambda+0.09=0$ gives $0.9$ and $0.1$, so every orbit tends to $0$. For $Q$: $\lambda=0.6\pm0.9i$ with $\lvert\lambda\rvert=\sqrt{1.17}\approx1.082>1$, so the orbits spiral outwards, although every entry of $Q$ is below $1$ in size.

</details>

**B1 (standard).** Let $x_{k+1}=5x_k-6x_{k-1}$, $x_0=0$, $x_1=1$. Write it with a matrix $A$, compute $A^4$ by squaring, read off $x_5$, and find the long-run ratio.

<details markdown="1">

<summary>Solution</summary>

$A=\begin{pmatrix}5&-6\\1&0\end{pmatrix}$, $A^2=\begin{pmatrix}19&-30\\5&-6\end{pmatrix}$ and $A^4=A^2A^2=\begin{pmatrix}211&-390\\65&-114\end{pmatrix}$. The first column of $A^4$ is $(x_5,x_4)$, so $x_5=211$ and $x_4=65$. The roots of $r^2-5r+6$ are $3$ and $2$, so $x_k=3^k-2^k$, which agrees. The ratio $x_{k+1}/x_k$ tends to $3$.

</details>

**C1 (stretch).** Solve $x_{k+1}=x_k-\tfrac14x_{k-1}$ with $x_0=0$, $x_1=1$. The terms do not shrink at first, since $x_1=x_2=1$: is the recurrence still stable?

<details markdown="1">

<summary>Solution</summary>

$r^2-r+\tfrac14=(r-\tfrac12)^2$, so $x_k=(C_1+C_2k)\,2^{-k}$. The start gives $C_1=0$ and $C_2=2$: $x_k=k\,2^{1-k}$, that is $0,1,1,0.75,0.5,0.3125,\dots$. It is stable, since the root is below $1$ in size: the factor $k$ delays the decay but cannot stop it.

</details>

**D1 (find the error).** For $A=\begin{pmatrix}-1.5&1\\0&-0.2\end{pmatrix}$ a student says: "both eigenvalues are negative, so $x_{k+1}=Ax_k$ tends to $0$." What is wrong?

<details markdown="1">

<summary>Solution</summary>

The student used the test for $x'=Ax$. For a recurrence the sizes matter, and $\lvert-1.5\rvert>1$. From $x_0=(1,0)^\top$, an eigenvector, $x_k=(-1.5)^k(1,0)^\top$ alternates in sign and grows.

</details>

**E1 (transfer: a two-state chain).** Each hour a working server fails with probability $0.1$, and a failed one is repaired with probability $0.5$. Let $p_k$ be the column (probability of working, probability of failed). Start with a failed server. Find $p_k$ and its limit.

<details markdown="1">

<summary>Solution</summary>

$p_{k+1}=\begin{pmatrix}0.9&0.5\\0.1&0.5\end{pmatrix}p_k$. The eigenvalues are $1$ and $0.4$, with eigenvectors $(5,1)^\top$ and $(1,-1)^\top$. The start $(0,1)^\top$ equals $\tfrac16(5,1)^\top-\tfrac56(1,-1)^\top$, so
$$p_k=\begin{pmatrix}5/6\\1/6\end{pmatrix}-\tfrac56\,(0.4)^k\begin{pmatrix}1\\-1\end{pmatrix}\to\begin{pmatrix}5/6\\1/6\end{pmatrix}.$$
The entries add to $1$ at every step.

</details>

## Common mistakes

- **Using the test of one kind of equation on the other.** Ask first whether you have a derivative or a step.
- **Judging from the entries of $A$.** Only the eigenvalues decide. Compute $\lvert\lambda\rvert$, also for complex pairs.
- **Reading a term off $A^n$ with the index shifted.** Write down the state you start from, and test the reading at $n=1$.
- **Forgetting the fixed point.** $x_k=a^kx_0$ is wrong when there is a constant $b$. The powers act on $x_k-x^*$.
- **Calling $\lvert\lambda\rvert=1$ stable.** The mode neither grows nor dies, so the orbit does not tend to $0$.

## Why it matters

A digital controller and a state estimator update a state once per sample, so the sizes of the eigenvalues decide whether an error dies out or builds up (Ctrl, Rob). A recurrent or state-space layer carries a hidden state as $h_{k+1}=Ah_k+Bu_k$; eigenvalues well inside the unit circle make it forget quickly, and eigenvalues outside make it blow up over long sequences (Train, Inf). A time-stepped simulation is also a recurrence, which is why Day 5 ends on this test (Sim).

## Self-test

1. For $x_{k+1}=0.9\,x_k$ with $x_0>0$, after how many steps is $x_k$ first below $x_0/2$?
2. A diagonalisable matrix has eigenvalues $0.5$ and $-1.1$. Is $x_{k+1}=Ax_k$ stable?
3. Write the matrix for $x_{k+1}=3x_k-2x_{k-1}$ and give the roots.
4. What is the fixed point of $x_{k+1}=0.2\,x_k+4$, and does the iteration converge?
5. Why is $\lambda=-2$ stable for $x'=\lambda x$ and not for $x_{k+1}=\lambda x_k$?

<details markdown="1">

<summary>Answers</summary>

1. $0.9^k<\tfrac12$ first holds at $k=7$, since $\ln2/(-\ln0.9)\approx6.58$.
2. No: $\lvert-1.1\rvert>1$.
3. $\begin{pmatrix}3&-2\\1&0\end{pmatrix}$, with roots $1$ and $2$.
4. $x^*=5$, and yes because $\lvert0.2\rvert<1$.
5. $e^{-2t}$ decays, while $(-2)^k$ doubles in size at every step.

</details>

## Teacher's notes

<details markdown="1">

<summary>Teacher's notes</summary>

**Emphasise.** The whole day is Week 3's power rule read as a dynamical system. Put the table of Section 2 on the board and keep it there: students lose marks by crossing the two tests, not by computing eigenvalues wrongly.

**Board plan (about 30 minutes).** Start with the scalar orbit $a^k$ for four values of $a$. Then Worked example 1, then the stacking trick on Worked example 2, squaring the matrix on the board. Finish with the fixed point of Worked example 4 and the sampling picture of Figure 7.7.

**Ask.** What happens to the orbit for $a=-1$? Which entry of $A^n$ is the term you want, and how would you test that on $n=1$? Why can an orbit rise before it decays?

**Spot the misconception.** Students who say "negative eigenvalue, therefore stable" for a recurrence. Problem D1 finds them.

**If time is short.** State Theorem 7.34 and Proposition 7.35 and give the proofs as reading. Keep the powers, the ratio, the two tests and the fixed point. Section 6 can be a single sentence.

</details>

## Go further

- Prove by induction that for the matrix of Worked example 2, $A^n$ has rows $(x_{n+1},\,2x_n)$ and $(x_n,\,2x_{n-1})$ for $n\ge1$.
- Show that every solution of $x_{k+1}=x_k-x_{k-1}$ repeats after six steps, and find the roots that explain it.
- Resource W07E1 (the two sections named in the index) shows a state-space layer as a recurrence.
