# Week 2 computational lab

This lab checks the main results of Week 2 numerically, on many more vectors and larger matrices than you can handle by hand. Each exercise states a question, gives a complete program, shows its exact output, and explains what the output says about a numbered definition or theorem of the week.

## Setup

You need Python 3 with NumPy. Labs 5 and 6 also use SymPy, for exact arithmetic with integers and fractions. Every program runs on its own in a few seconds, uses fixed random seeds, and prints the same output each time; it reads no files and measures no running times. Costs are counted, never timed.

The lab takes about 90 minutes. Do it after Day 5 and before the Day 6 checkpoint. In a fast class, Labs 1 and 2 can follow Day 1, Lab 3 can follow Day 3 and Lab 4 can follow Day 4. Before you run each program, write down what you expect it to print; then run it and compare. The expected output is folded under each program so that you can check your run.

## Exercises

### Lab 1: Cauchy-Schwarz and the triangle inequality on random vectors

Theorem 2.5 says $\lvert u\cdot v\rvert\le\lVert u\rVert\lVert v\rVert$ for every pair of vectors, and Corollary 2.6 says $\lVert u+v\rVert\le\lVert u\rVert+\lVert v\rVert$. Test both on $10{,}000$ random pairs in $\mathbb{R}^{50}$, test the equality case $v=-3u$, and then look at the cosine of Definition 2.7 for random vectors in dimensions $2$, $50$ and $2000$.

```python
import numpy as np

rng = np.random.default_rng(1)
n, trials = 50, 10000
U = rng.standard_normal((trials, n))
V = rng.standard_normal((trials, n))
dots = np.sum(U * V, axis=1)
nu, nv = np.linalg.norm(U, axis=1), np.linalg.norm(V, axis=1)
cs = np.abs(dots) / (nu * nv)                      # |u.v| / (|u| |v|)
tri = np.linalg.norm(U + V, axis=1) / (nu + nv)    # |u+v| / (|u| + |v|)
print("Cauchy-Schwarz violations:", np.sum(cs > 1))
print("largest |cos| seen:", round(cs.max(), 4))
print("triangle violations:", np.sum(tri > 1))
print("largest triangle ratio:", round(tri.max(), 4))
u = U[0]
print("ratio for v = -3u:", round(abs(u @ (-3 * u)) / (np.linalg.norm(u) * np.linalg.norm(-3 * u)), 12))
for d in (2, 50, 2000):
    X, Y = rng.standard_normal((2, 2000, d))
    c = np.abs(np.sum(X * Y, axis=1)) / (np.linalg.norm(X, axis=1) * np.linalg.norm(Y, axis=1))
    print("n =", d, " mean |cos| =", round(c.mean(), 3))
```

<details markdown="1"><summary>Expected output</summary>

```text
Cauchy-Schwarz violations: 0
largest |cos| seen: 0.4963
triangle violations: 0
largest triangle ratio: 0.8584
ratio for v = -3u: 1.0
n = 2  mean |cos| = 0.634
n = 50  mean |cos| = 0.115
n = 2000  mean |cos| = 0.018
```

</details>

No pair violates either inequality, as the theorems guarantee. For random pairs the largest value of $\lvert\cos\theta\rvert$ is far below $1$; the bound is reached only by parallel vectors, and the pair $u,-3u$ gives exactly $1$, the equality case of Theorem 2.5. The last three lines show that two random vectors in high dimension are nearly orthogonal: the average $\lvert\cos\theta\rvert$ shrinks roughly like $1/\sqrt n$. This is why a cosine of $0.5$ between two embedding vectors in $\mathbb{R}^{768}$ is a strong signal.

### Lab 2: The chain of norm inequalities

Proposition 2.11 gives $\lVert x\rVert_\infty\le\lVert x\rVert_2\le\lVert x\rVert_1\le\sqrt{\lVert x\rVert_0}\,\lVert x\rVert_2$. Test the chain on about $10{,}000$ random sparse vectors in $\mathbb{R}^{20}$, find a vector where the last inequality is an equality, and compare the typical ratio $\lVert x\rVert_1/\lVert x\rVert_2$ with its upper bound $\sqrt k$ for vectors with $k$ nonzero entries.

```python
import numpy as np

rng = np.random.default_rng(2)
n, trials = 20, 10000
X = rng.standard_normal((trials, n))
X[rng.random((trials, n)) < 0.7] = 0.0               # about 70% of entries set to zero
X = X[np.count_nonzero(X, axis=1) > 0]               # keep nonzero vectors only
l0 = np.count_nonzero(X, axis=1)
l1 = np.abs(X).sum(axis=1)
l2 = np.linalg.norm(X, axis=1)
li = np.abs(X).max(axis=1)
print("vectors tested:", len(X))
print("violations of linf <= l2:", np.sum(li > l2))
print("violations of l2 <= l1:", np.sum(l2 > l1))
print("violations of l1 <= sqrt(l0) l2:", np.sum(l1 > np.sqrt(l0) * l2 * (1 + 1e-12)))
print("largest l1 / (sqrt(l0) l2):", round(float((l1 / (np.sqrt(l0) * l2)).max()), 4))
s = np.array([0, 3.0, 0, -3, 3, 0])                  # equal magnitudes on the support
print("equality case:", np.linalg.norm(s, 1), round(float(np.sqrt(np.count_nonzero(s)) * np.linalg.norm(s)), 12))
for k in (1, 3, 6, 10):
    print("support size", k, ": mean l1/l2 =", round(float((l1 / l2)[l0 == k].mean()), 3), " sqrt(k) =", round(k**0.5, 3))
```

<details markdown="1"><summary>Expected output</summary>

```text
vectors tested: 9992
violations of linf <= l2: 0
violations of l2 <= l1: 0
violations of l1 <= sqrt(l0) l2: 0
largest l1 / (sqrt(l0) l2): 1.0
equality case: 9.0 9.0
support size 1 : mean l1/l2 = 1.0  sqrt(k) = 1.0
support size 3 : mean l1/l2 = 1.504  sqrt(k) = 1.732
support size 6 : mean l1/l2 = 2.039  sqrt(k) = 2.449
support size 10 : mean l1/l2 = 2.593  sqrt(k) = 3.162
```

</details>

There are no violations. The factor $1+10^{-12}$ in the third test allows for rounding in a case of exact equality, such as a vector with one nonzero entry, where both sides are equal. The equality case $(0,3,0,-3,3,0)$ has all its nonzero entries of the same size: this is exactly the equality case of Cauchy-Schwarz used in the proof of Proposition 2.11, since the vector of absolute values is then a multiple of the indicator vector $s$. On average $\lVert x\rVert_1/\lVert x\rVert_2$ grows with the support size $k$ but stays below $\sqrt k$, which is why the ratio is used as a rough measure of how many entries of a vector matter.

### Lab 3: $LU$ by elimination, with every operation counted

Write the elimination of Definition 2.21 as a loop that also counts its operations. Check that it reproduces the $L$ and $U$ of Day 3, that the count equals $\frac{(n-1)n(4n+1)}{6}$ from Proposition 2.34, and that $LU=M$ and $\det M=u_{11}\cdots u_{nn}$ (Theorem 2.23 and Proposition 2.27) for random matrices of sizes $10$, $50$ and $200$.

```python
import numpy as np

def lu_count(A):
    """Elimination without row exchanges. Returns L, U and the exact operation count."""
    n = A.shape[0]
    L, U, ops = np.eye(n), A.astype(float).copy(), 0
    for j in range(n - 1):
        for i in range(j + 1, n):
            L[i, j] = U[i, j] / U[j, j]; ops += 1                    # one division
            U[i, j + 1:] -= L[i, j] * U[j, j + 1:]; ops += 2 * (n - j - 1)
            U[i, j] = 0.0
    return L, U, ops

A = np.array([[2.0, 1, 1], [4, 3, 3], [8, 7, 9]])
L, U, ops = lu_count(A)
print("L =", L.tolist()); print("U =", U.tolist()); print("ops for n = 3:", ops)
rng = np.random.default_rng(3)
for n in (10, 50, 200):
    M = rng.standard_normal((n, n)) + n * np.eye(n)                  # strong diagonal: pivots stay away from 0
    L, U, ops = lu_count(M)
    sign, logdet = np.linalg.slogdet(M)                              # det(M) = sign * e^logdet
    det_ok = sign == np.prod(np.sign(np.diag(U))) and np.isclose(np.log(np.abs(np.diag(U))).sum(), logdet)
    print("n =", n, " counted:", ops, " formula:", (n - 1) * n * (4 * n + 1) // 6,
          " ratio to 2n^3/3:", round(ops / (2 * n**3 / 3), 3),
          " LU = M:", bool(np.max(np.abs(L @ U - M)) < 1e-9), " det = product of pivots:", bool(det_ok))
```

<details markdown="1"><summary>Expected output</summary>

```text
L = [[1.0, 0.0, 0.0], [2.0, 1.0, 0.0], [4.0, 3.0, 1.0]]
U = [[2.0, 1.0, 1.0], [0.0, 1.0, 1.0], [0.0, 0.0, 2.0]]
ops for n = 3: 13
n = 10  counted: 615  formula: 615  ratio to 2n^3/3: 0.923  LU = M: True  det = product of pivots: True
n = 50  counted: 82075  formula: 82075  ratio to 2n^3/3: 0.985  LU = M: True  det = product of pivots: True
n = 200  counted: 5313300  formula: 5313300  ratio to 2n^3/3: 0.996  LU = M: True  det = product of pivots: True
```

</details>

The $3\times3$ case reproduces Day 3: the multipliers $2,4,3$ sit unmixed in $L$, the pivots $2,1,2$ are the diagonal of $U$, and the count is $13$, as in Day 4. For every size the counted total equals the closed formula of Proposition 2.34 exactly, and the ratio to $\frac23n^3$ tends to $1$, so the leading term is the whole story for large $n$. The determinant is compared through logarithms because $\det M$ for $n=200$ is far beyond the largest floating-point number; the product of the pivots agrees with it in sign and size, as Proposition 2.27 states. Adding $n$ to the diagonal keeps every pivot away from zero, so no row exchanges are needed (Theorem 2.23 assumes none).

### Lab 4: Counting the cost of a matrix product and of a chain

Count the operations of the triple loop that defines $AB$ (Definition 2.28) and compare with $mp(2n-1)$ from Proposition 2.29. Then use the exact count to compare the two groupings of a product $ABC$ with $A$ of size $10\times100$, $B$ of size $100\times5$ and $C$ of size $5\times50$. Finally, for a chain of five matrices of sizes $40\times200$, $200\times10$, $10\times300$, $300\times20$ and $20\times5$, find the cheapest and the most expensive of all groupings by trying every split point recursively.

```python
import itertools
import numpy as np

def matmul_count(A, B):
    """Triple loop from the definition, counting every multiplication and addition."""
    m, n = A.shape; p = B.shape[1]; C = np.zeros((m, p)); ops = 0
    for i in range(m):
        for j in range(p):
            s = A[i, 0] * B[0, j]; ops += 1
            for k in range(1, n):
                s += A[i, k] * B[k, j]; ops += 2
            C[i, j] = s
    return C, ops

rng = np.random.default_rng(4)
A, B = rng.standard_normal((7, 9)), rng.standard_normal((9, 4))
C, ops = matmul_count(A, B)
print("7x9 times 9x4: counted", ops, " formula mp(2n-1) =", 7 * 4 * (2 * 9 - 1), " correct:", np.allclose(C, A @ B))

def cost(m, n, p): return m * p * (2 * n - 1)
print("(AB)C:", cost(10, 100, 5) + cost(10, 5, 50), " A(BC):", cost(100, 5, 50) + cost(10, 100, 50))

dims = [40, 200, 10, 300, 20, 5]                  # five matrices: 40x200, 200x10, 10x300, 300x20, 20x5
best = {}
def chain(i, j):                                  # cheapest cost and grouping of factors i..j
    if i == j: return 0, "M%d" % (i + 1)
    if (i, j) not in best:
        best[(i, j)] = min((chain(i, k)[0] + chain(k + 1, j)[0] + cost(dims[i], dims[k + 1], dims[j + 1]),
                            "(" + chain(i, k)[1] + chain(k + 1, j)[1] + ")") for k in range(i, j))
    return best[(i, j)]
def worst(i, j):
    if i == j: return 0
    return max(worst(i, k) + worst(k + 1, j) + cost(dims[i], dims[k + 1], dims[j + 1]) for k in range(i, j))
left = sum(cost(dims[0], dims[k], dims[k + 1]) for k in range(1, 5))
print("left to right:", left)
print("cheapest:", chain(0, 4)[0], chain(0, 4)[1])
print("most expensive:", worst(0, 4))
```

<details markdown="1"><summary>Expected output</summary>

```text
7x9 times 9x4: counted 476  formula mp(2n-1) = 476  correct: True
(AB)C: 14450  A(BC): 144500
left to right: 874600
cheapest: 187250 (M1(M2(M3(M4M5))))
most expensive: 6415000
```

</details>

The loop count agrees with Proposition 2.29 exactly: each of the $28$ entries is one multiplication plus $8$ multiply-add pairs, $17$ operations. For the three-factor chain, $(AB)C$ costs $14{,}450$ operations and $A(BC)$ costs $144{,}500$, ten times more; Theorem 2.31 guarantees that both give the same matrix. For the five-factor chain the cheapest grouping costs $187{,}250$ operations, the naive left-to-right order costs $874{,}600$, about $4.7$ times more, and the worst grouping costs $6{,}415{,}000$, about $34$ times more. The cheapest grouping starts from the right, where the last factor has only $5$ columns, which is the rule of thumb of Proposition 2.32 in a longer chain. The recursive search is the standard *matrix-chain ordering* algorithm, a form of dynamic programming.

### Lab 5: Exact rank versus numerical rank

Rank is defined exactly (Definition 2.38) and computed exactly by elimination (Theorem 2.40). Build an $8\times6$ integer matrix $A$ of rank $3$ as the product of an $8\times3$ and a $3\times6$ matrix, and perturb it by $10^{-10}E$ with $E$ a matrix of entries $-1$, $0$, $1$. Compare the exact ranks, found by SymPy with fractions, with the *numerical rank*: the number of singular values above a tolerance. Singular values are defined in Week 3; here you need only that a matrix of rank $r$ has exactly $r$ nonzero singular values.

```python
import numpy as np
import sympy as sp

rng = np.random.default_rng(5)
F = rng.integers(-3, 4, size=(8, 3)); G = rng.integers(-3, 4, size=(3, 6))
A = F @ G                                          # 8x6 integer matrix of rank at most 3
E = rng.integers(-1, 2, size=(8, 6))               # small integer perturbation pattern
eps = sp.Rational(1, 10**10)
print("exact rank of A:", sp.Matrix(A).rank())
print("exact rank of A + 1e-10 E:", (sp.Matrix(A) + eps * sp.Matrix(E)).rank())
s = np.linalg.svd(A + 1e-10 * E, compute_uv=False)
print("three largest singular values:", np.round(s[:3], 3).tolist())
print("three smallest singular values:", ["%.1e" % x for x in s[3:]])
for tol in (1e-6, 1e-8, 1e-12):
    print("numerical rank with tolerance", tol, ":", int(np.sum(s > tol)))
print("numpy matrix_rank of A + 1e-10 E (default tolerance):", np.linalg.matrix_rank(A + 1e-10 * E))
print("numpy matrix_rank of A (default tolerance):", np.linalg.matrix_rank(A))
```

<details markdown="1"><summary>Expected output</summary>

```text
exact rank of A: 3
exact rank of A + 1e-10 E: 6
three largest singular values: [30.85, 24.472, 14.084]
three smallest singular values: ['2.7e-10', '2.1e-10', '1.4e-10']
numerical rank with tolerance 1e-06 : 3
numerical rank with tolerance 1e-08 : 3
numerical rank with tolerance 1e-12 : 6
numpy matrix_rank of A + 1e-10 E (default tolerance): 6
numpy matrix_rank of A (default tolerance): 3
```

</details>

In exact arithmetic the perturbation raises the rank from $3$ to $6$: the perturbed matrix has independent columns. Numerically, three singular values are of size $14$ to $31$ and three are of size about $10^{-10}$, the size of the perturbation. Any tolerance between those two scales reports rank $3$, and a tolerance below $10^{-10}$ reports $6$. NumPy's default tolerance is the largest singular value times $\max(m,n)$ times $\epsilon=2^{-52}$, about $5.5\times10^{-14}$ here, so it counts the tiny singular values and reports $6$, while for $A$ itself it reports the exact rank $3$. Rank as a number is exact; in floating point it depends on a tolerance, which must match the accuracy of the data.

### Lab 6: Null spaces, rank-nullity and orthogonality

For five integer matrices of planted rank, compute with exact arithmetic a basis of $N(A)$ and of $N(A^\top)$, verify every basis vector by $An=0$, check that every row of $A$ is orthogonal to every null-space vector, and confirm the dimension counts of Theorem 2.41.

```python
import numpy as np
import sympy as sp

rng = np.random.default_rng(6)
print(" m  n  r  dim N(A)  dim N(A^T)  A n = 0  rows . n = 0")
for m, n, k in [(3, 4, 2), (4, 6, 3), (5, 3, 3), (6, 6, 4), (7, 9, 1)]:
    A = sp.Matrix(rng.integers(-4, 5, size=(m, k)) @ rng.integers(-4, 5, size=(k, n)))
    r = A.rank()
    N = A.nullspace(); Nt = A.T.nullspace()
    ok = all(A * v == sp.zeros(m, 1) for v in N)
    perp = all(A[i, :].dot(v) == 0 for i in range(m) for v in N)
    print("%2d %2d %2d %6d %10d %8s %10s" % (m, n, r, len(N), len(Nt), ok, perp))
    assert r + len(N) == n and r + len(Nt) == m
```

<details markdown="1"><summary>Expected output</summary>

```text
 m  n  r  dim N(A)  dim N(A^T)  A n = 0  rows . n = 0
 3  4  2      2          1     True       True
 4  6  3      3          1     True       True
 5  3  3      0          2     True       True
 6  6  4      2          2     True       True
 7  9  1      8          6     True       True
```

</details>

Each row of the table satisfies $r+\dim N(A)=n$ and $r+\dim N(A^\top)=m$, the rank-nullity statement of Theorem 2.41, and the `assert` line would stop the program if one did not. Every basis vector passes the check $An=0$, and every row of $A$ has zero dot product with it, which is Proposition 2.42 (row space orthogonal to null space). The $5\times3$ matrix of rank $3$ has $N(A)=\{0\}$, full column rank as in Corollary 2.44(a), and the $7\times9$ matrix of rank $1$ is an outer product $uv^\top$ (Proposition 2.45) with a null space of dimension $8$. The rank is the planted value in each case; a product of an $m\times k$ and a $k\times n$ matrix can have rank below $k$, but for these seeds it does not.

## What the lab shows

| Lab | Result tested | What the numbers show |
|---|---|---|
| 1 | Theorem 2.5, Corollary 2.6, Definition 2.7 | No violations in $10{,}000$ trials; equality exactly for parallel vectors; random high-dimensional vectors are nearly orthogonal |
| 2 | Proposition 2.11 | The whole chain $\lVert x\rVert_\infty\le\lVert x\rVert_2\le\lVert x\rVert_1\le\sqrt{\lVert x\rVert_0}\lVert x\rVert_2$ holds; equality in the last step needs equal magnitudes on the support |
| 3 | Theorem 2.23, Propositions 2.27 and 2.34 | Elimination stores the multipliers in $L$; the counted cost equals $\frac{(n-1)n(4n+1)}{6}\approx\frac23n^3$; the pivots give the determinant |
| 4 | Proposition 2.29, Theorem 2.31, Proposition 2.32 | A product costs $mp(2n-1)$ operations; grouping does not change the answer but changes the cost by factors of $10$ to $34$ |
| 5 | Definition 2.38, Theorem 2.40 | Exact rank is a property of exact numbers; floating-point rank depends on a tolerance |
| 6 | Theorems 2.40 and 2.41, Proposition 2.42 | Null-space bases pass $An=0$, rank plus nullity equals the number of columns, and rows are orthogonal to the null space |

Labs 1 and 2 show that the inequalities of Day 1 are not just true on the examples of the notes: they hold on thousands of random vectors, and the equality cases are exactly the ones the proofs predict. Lab 3 turns Day 3 into an algorithm and Day 4's count into an exact identity. Lab 4 shows that associativity is a licence to choose the cheapest order, and that the choice matters more as the chain grows. Labs 5 and 6 separate the exact statements of Day 5 from their floating-point versions: rank-nullity and orthogonality are exact facts, checked here in exact arithmetic, while the rank of a matrix stored in floating point is only defined relative to a tolerance. Week 3 explains singular values and why they are the right tool for that decision.
