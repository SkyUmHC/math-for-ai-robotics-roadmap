# Week 3 computational lab

The six exercises below test the results of the week on a computer, at sizes and condition numbers that hand calculation cannot reach. Each one prints a few numbers; your task is to predict them from a numbered result before running the code, and then to explain any difference.

## Setup

You need Python 3 with NumPy. No other library is used. Each script runs on its own in well under ten seconds, uses fixed random seeds, and prints the same output every time on the same machine. Numbers at rounding level (those of size $10^{-7}$ or smaller in Labs 2 and 3) depend on the floating-point library, so on another machine their leading digit may differ slightly; their order of magnitude will not.

Plan about 90 minutes. Do the lab after Day 5, because Labs 4 to 6 use eigenvalues, the SVD and the condition number. In a fast class, Labs 1 to 3 can be done as an extension after Day 3.

For each lab: read the question, write down your prediction, run the code, compare with the expected output, then read the interpretation. Machine epsilon is $\epsilon=2^{-52}\approx2.2\times10^{-16}$ and unit roundoff is $u=2^{-53}$ (Week 4 treats both).

## Exercises

### Lab 1: Projection matrices are symmetric and idempotent

Take a random $6\times3$ matrix $A$, whose columns are independent with probability one, and form $P=A(A^\top A)^{-1}A^\top$. Proposition 3.13 predicts $P^\top=P$, $P^2=P$, $\operatorname{rank}P=\operatorname{tr}P=3$, and a residual $e=b-Pb$ that satisfies $A^\top e=0$. What should the eigenvalues of $P$ be?

```python
import numpy as np

rng = np.random.default_rng(0)
A = rng.standard_normal((6, 3))                # independent columns
P = A @ np.linalg.solve(A.T @ A, A.T)          # P = A (A^T A)^{-1} A^T
b = rng.standard_normal(6)
e = b - P @ b

print("trace(P)          =", round(np.trace(P), 10))
print("rank(P)           =", np.linalg.matrix_rank(P))
print("|P^2 - P| < 1e-12 :", np.linalg.norm(P @ P - P, 2) < 1e-12)
print("|P - P^T| < 1e-12 :", np.linalg.norm(P - P.T, 2) < 1e-12)
print("|A^T e| < 1e-12   :", np.linalg.norm(A.T @ e) < 1e-12)
print("eigenvalues of P  :", np.round(np.sort(np.linalg.eigvalsh((P + P.T) / 2)), 8) + 0.0)
```

<details markdown="1">
<summary>Expected output</summary>

```text
trace(P)          = 3.0
rank(P)           = 3
|P^2 - P| < 1e-12 : True
|P - P^T| < 1e-12 : True
|A^T e| < 1e-12   : True
eigenvalues of P  : [0. 0. 0. 1. 1. 1.]
```

</details>

The trace and the rank both equal $n=3$, as Proposition 3.13 states, and the two defining identities hold to rounding level. The eigenvalues are three ones and three zeros: $P$ leaves the three-dimensional subspace $C(A)$ fixed and sends its orthogonal complement $C(A)^\perp=N(A^\top)$ (Lemma 3.8) to zero. A symmetric idempotent matrix can have no other eigenvalues, since $Pv=\lambda v$ and $P^2=P$ give $\lambda^2=\lambda$.

### Lab 2: Normal equations versus QR on an ill-conditioned fit

Fit a polynomial of degree $7$ to $30$ equally spaced points of $[0,1]$. The columns $1,t,\dots,t^7$ are nearly dependent, so $\kappa(A)$ is large. The data are chosen so that the exact least-squares solution is $x=(1,\dots,1)^\top$. Solve once by the normal equations (Theorem 3.9) and once by $R\hat{x}=Q^\top b$ (Corollary 3.18), and compare the relative errors with $\kappa(A)\,u$ and $\kappa(A)^2u$.

```python
import numpy as np

t = np.linspace(0.0, 1.0, 30)
A = np.vander(t, 8, increasing=True)          # columns 1, t, ..., t^7
x_true = np.ones(8)
b = A @ x_true                                 # consistent: the exact answer is x_true

x_ne = np.linalg.solve(A.T @ A, A.T @ b)       # normal equations
Q, R = np.linalg.qr(A)
x_qr = np.linalg.solve(R, Q.T @ b)             # R x = Q^T b

kappa = np.linalg.cond(A)
err = lambda x: np.linalg.norm(x - x_true) / np.linalg.norm(x_true)
print(f"cond(A)                 = {kappa:.2e}")
print(f"cond(A)^2               = {kappa**2:.2e}")
print(f"cond(A^T A)             = {np.linalg.cond(A.T @ A):.2e}")
print(f"rel. error, normal eqns = {err(x_ne):.1e}")
print(f"rel. error, QR          = {err(x_qr):.1e}")
```

<details markdown="1">
<summary>Expected output</summary>

```text
cond(A)                 = 1.06e+05
cond(A)^2               = 1.13e+10
cond(A^T A)             = 1.13e+10
rel. error, normal eqns = 2.4e-07
rel. error, QR          = 4.7e-12
```

</details>

Proposition 3.38 is visible in the second and third lines: $\kappa(A^\top A)=\kappa(A)^2$ to the digits shown. The normal-equations error is within a factor of ten of $\kappa(A)^2u\approx1.3\times10^{-6}$, while the QR error is below $\kappa(A)\,u\approx1.2\times10^{-11}$: forming $A^\top A$ costs about five extra decimal digits here, which is $\log_{10}\kappa(A)$. Both methods solve the same mathematical problem; only the second avoids squaring the condition number.

### Lab 3: Classical versus modified Gram-Schmidt

Run Gram-Schmidt on the columns $1,t,\dots,t^9$ at $30$ points of $[0,1]$, in the classical form of Day 3 and in the modified form, which computes $r_{ij}=q_i\cdot v$ from the partly reduced vector $v$ instead of from $a_j$. In exact arithmetic the two are identical (Theorem 3.16). Measure the loss of orthogonality $\lVert Q^\top Q-I\rVert_2$, which is zero for exact orthonormal columns (Proposition 3.15(i)).

```python
import numpy as np

def gram_schmidt(A, modified):
    m, n = A.shape
    Q = np.zeros((m, n))
    for j in range(n):
        v = A[:, j].copy()
        for i in range(j):
            r = Q[:, i] @ (v if modified else A[:, j])
            v -= r * Q[:, i]
        Q[:, j] = v / np.linalg.norm(v)
    return Q

t = np.linspace(0.0, 1.0, 30)
A = np.vander(t, 10, increasing=True)         # 30 x 10, nearly dependent columns
I = np.eye(10)
print(f"cond(A)                    = {np.linalg.cond(A):.1e}")
for name, Q in [("classical GS", gram_schmidt(A, False)),
                ("modified GS", gram_schmidt(A, True)),
                ("library QR", np.linalg.qr(A)[0])]:
    print(f"{name:13s} |Q^T Q - I| = {np.linalg.norm(Q.T @ Q - I, 2):.1e}")
```

<details markdown="1">
<summary>Expected output</summary>

```text
cond(A)                    = 3.5e+06
classical GS  |Q^T Q - I| = 2.7e-02
modified GS   |Q^T Q - I| = 6.7e-11
library QR    |Q^T Q - I| = 5.6e-16
```

</details>

The classical version has lost orthogonality almost completely: an error of $3\times10^{-2}$ means the computed $q$'s are far from perpendicular. The modified version loses far less, below $\kappa(A)\,\epsilon\approx8\times10^{-10}$, and the library routine (Householder reflections) stays at rounding level whatever the conditioning. The two Gram-Schmidt variants agree as formulas and differ only in the order in which rounding errors are made, which is why a correct theorem does not guarantee a good algorithm.

### Lab 4: Power iteration and the eigenvalue ratio

Repeat $x\mapsto Ax/\lVert Ax\rVert$ from $x_0=(1,0)^\top$ for two matrices with the same top eigenvector $v_1=\tfrac1{\sqrt2}(1,1)^\top$: the Day 4 matrix $A$ with eigenvalues $5$ and $2$, and a symmetric $B$ with eigenvalues $2$ and $1.8$. Theorem 3.29(ii) predicts that the distance to $v_1$ shrinks like $\lvert\lambda_2/\lambda_1\rvert^k$, that is, like $0.4^k$ and $0.9^k$.

```python
import numpy as np

def power_method(A, v1, steps):
    x = np.array([1.0, 0.0])
    errs = []
    for k in range(steps):
        x = A @ x
        x = x / np.linalg.norm(x)                 # rescale each step
        errs.append(np.linalg.norm(x - v1))       # distance to the unit eigenvector
    return errs, np.linalg.norm(A @ x)            # |A x| estimates |lambda_1|

A = np.array([[4.0, 1.0], [2.0, 3.0]])            # eigenvalues 5 and 2
B = np.array([[1.9, 0.1], [0.1, 1.9]])            # eigenvalues 2.0 and 1.8
v1 = np.array([1.0, 1.0]) / np.sqrt(2)            # top eigenvector of both
(eA, lamA), (eB, lamB) = power_method(A, v1, 20), power_method(B, v1, 20)
for k in (5, 10, 15, 20):
    print(f"k={k:2d}  error A = {eA[k-1]:.2e}   error B = {eB[k-1]:.2e}")
print(f"ratio of successive errors at k=20:  A {eA[19] / eA[18]:.4f}   B {eB[19] / eB[18]:.4f}")
print(f"estimate of lambda_1 after 20 steps: A {lamA:.6f}   B {lamB:.6f}")
```

<details markdown="1">
<summary>Expected output</summary>

```text
k= 5  error A = 7.70e-03   error B = 5.27e-01
k=10  error A = 7.86e-05   error B = 3.34e-01
k=15  error A = 8.05e-07   error B = 2.03e-01
k=20  error A = 8.25e-09   error B = 1.21e-01
ratio of successive errors at k=20:  A 0.4000   B 0.9012
estimate of lambda_1 after 20 steps: A 5.000000   B 1.997231
```

</details>

The ratio of successive errors is $0.4000$ for $A$, exactly $\lambda_2/\lambda_1$, and $0.9012$ for $B$, approaching $0.9$. After twenty steps $A$ has eight correct digits while $B$ still has an error of about $0.12$, and its eigenvalue estimate $1.997$ is not yet $2$. The speed of the power method is set by the gap between the two largest eigenvalues, not by their size.

### Lab 5: Truncated SVD and the Eckart-Young error

For a random $8\times6$ matrix, form the truncations $A_k=\sum_{i\le k}\sigma_iu_iv_i^\top$ for $k=1,\dots,5$ and compare the errors with the singular values. Theorem 3.34 predicts $\lVert A-A_k\rVert_2=\sigma_{k+1}$ and $\lVert A-A_k\rVert_F=\big(\sigma_{k+1}^2+\dots+\sigma_6^2\big)^{1/2}$.

```python
import numpy as np

rng = np.random.default_rng(1)
A = rng.standard_normal((8, 6))
U, s, Vt = np.linalg.svd(A)
print("singular values:", np.round(s, 6))
for k in range(1, 6):
    Ak = U[:, :k] @ np.diag(s[:k]) @ Vt[:k]
    e2 = np.linalg.norm(A - Ak, 2)
    eF = np.linalg.norm(A - Ak, "fro")
    print(f"k={k}  |A-A_k|_2 = {e2:.6f}  sigma_k+1 = {s[k]:.6f}  "
          f"|A-A_k|_F = {eF:.6f}  tail = {np.sqrt(np.sum(s[k:]**2)):.6f}")
```

<details markdown="1">
<summary>Expected output</summary>

```text
singular values: [4.126905 3.396147 2.517196 1.42575  0.85815  0.259407]
k=1  |A-A_k|_2 = 3.396147  sigma_k+1 = 3.396147  |A-A_k|_F = 4.550447  tail = 4.550447
k=2  |A-A_k|_2 = 2.517196  sigma_k+1 = 2.517196  |A-A_k|_F = 3.028655  tail = 3.028655
k=3  |A-A_k|_2 = 1.425750  sigma_k+1 = 1.425750  |A-A_k|_F = 1.684184  tail = 1.684184
k=4  |A-A_k|_2 = 0.858150  sigma_k+1 = 0.858150  |A-A_k|_F = 0.896500  tail = 0.896500
k=5  |A-A_k|_2 = 0.259407  sigma_k+1 = 0.259407  |A-A_k|_F = 0.259407  tail = 0.259407
```

</details>

Every row confirms both formulas to six decimals. The spectral error equals the first dropped singular value, and the Frobenius error equals the length of the whole dropped tail. For $k=5$ the tail is a single value, so the two errors coincide. A random matrix has slowly decaying singular values, so no small rank approximates it well; compare Figure 3.6, where three values stand out.

### Lab 6: The condition number as an amplification factor

For $A=\begin{pmatrix}1&1\\1&1+\delta\end{pmatrix}$, compute $\kappa(A)$ and the amplification $\dfrac{\lVert\delta x\rVert/\lVert x\rVert}{\lVert\delta b\rVert/\lVert b\rVert}$ when $b$ lies along $u_1$ and $\delta b$ along $u_2$, the case of equality in Theorem 3.36. Then, for $\delta=0.01$, draw $1000$ random pairs $b,\delta b$ and record the amplification.

```python
import numpy as np

for d in (1e-2, 1e-4, 1e-6):
    A = np.array([[1.0, 1.0], [1.0, 1.0 + d]])
    U, s, Vt = np.linalg.svd(A)
    kappa = s[0] / s[1]
    b, db = U[:, 0], 1e-10 * U[:, 1]              # worst case: b along u1, db along u2
    x = np.linalg.solve(A, b)
    dx = np.linalg.solve(A, b + db) - x
    amp = (np.linalg.norm(dx) / np.linalg.norm(x)) / (np.linalg.norm(db) / np.linalg.norm(b))
    print(f"delta={d:.0e}  kappa = {kappa:.4e}  worst-case amplification = {amp:.4e}")

rng = np.random.default_rng(2)                    # random directions for delta = 0.01
A = np.array([[1.0, 1.0], [1.0, 1.01]])
amps = []
for _ in range(1000):
    b, db = rng.standard_normal(2), 1e-8 * rng.standard_normal(2)
    x = np.linalg.solve(A, b)
    dx = np.linalg.solve(A, db)
    amps.append((np.linalg.norm(dx) / np.linalg.norm(x)) / (np.linalg.norm(db) / np.linalg.norm(b)))
print(f"random pairs: median amplification = {np.median(amps):.1f}, largest = {max(amps):.1f}")
```

<details markdown="1">
<summary>Expected output</summary>

```text
delta=1e-02  kappa = 4.0201e+02  worst-case amplification = 4.0201e+02
delta=1e-04  kappa = 4.0002e+04  worst-case amplification = 4.0002e+04
delta=1e-06  kappa = 4.0000e+06  worst-case amplification = 4.0000e+06
random pairs: median amplification = 1.0, largest = 360.6
```

</details>

In the worst case the amplification equals $\kappa(A)$ to five digits, as Theorem 3.36 states, and $\kappa$ grows like $4/\delta$: each factor of $100$ in $\delta$ costs two more decimal digits. For random directions the typical amplification is about $1$ and the largest of $1000$ is $361$, below $\kappa\approx402$. The bound is a guarantee, not a typical value; by Corollary 3.37, $1/\kappa$ is the relative distance from $A$ to a singular matrix, which is what makes the bad directions exist.

## What the lab shows

| Lab | Result tested | What the numbers show |
|---|---|---|
| 1 | Proposition 3.13, Lemma 3.8 | $P$ is symmetric and idempotent, with trace and rank $n$ and eigenvalues $0$ and $1$ only |
| 2 | Theorem 3.9, Corollary 3.18, Proposition 3.38 | Normal equations lose about $\log_{10}\kappa(A)^2$ digits, QR about $\log_{10}\kappa(A)$ |
| 3 | Theorem 3.16, Proposition 3.15 | Algebraically equal algorithms can differ greatly in floating point |
| 4 | Theorem 3.29 | The power method converges at the rate $\lvert\lambda_2/\lambda_1\rvert^k$ |
| 5 | Theorem 3.34, Proposition 3.33 | The truncation errors equal $\sigma_{k+1}$ and the tail norm exactly |
| 6 | Theorem 3.36, Corollary 3.37 | $\kappa$ is the worst-case amplification, attained only in special directions |

Lab 1 turns the algebra of Day 2 into a check you can run on any projection: test symmetry, idempotence and $A^\top e=0$, and read the rank from the trace. Labs 2 and 3 are the numerical side of Day 3: the QR route to least squares is preferred because it does not square the condition number, and how it is computed matters as much as the formula. Lab 4 shows the long-run behaviour of powers from Day 4 as a working algorithm for the largest eigenvalue, whose speed is set by the eigenvalue ratio. Labs 5 and 6 confirm the two uses of the singular values from Day 5: they measure exactly how much a rank-$k$ truncation loses, and their ratio bounds how much a linear system can amplify an error in its data.
