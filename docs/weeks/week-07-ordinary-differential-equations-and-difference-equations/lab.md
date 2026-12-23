# Week 7 computational lab

The six exercises below test the results of the week on a computer. Each one prints a few numbers; your task is to predict them from a numbered result before you run the code, and then to explain any difference.

## Setup

You need Python 3 with NumPy. No other library is used. Each script runs on its own in a few seconds, uses a fixed random seed where it needs random numbers, and reads and writes no files. Values that are pure rounding error are reported as `True` or `False` rather than printed.

Plan about 90 minutes, after Day 5. Labs 3 and 4 need Days 2 and 3 only, and Lab 5 needs Day 4, so a fast class can do them early.

For each lab: read the question, write down your prediction, run the code, compare with the expected output, then read the interpretation.

## Exercises

### Lab 1: Euler's error against the step size

The problem $x'=\sin x$, $x(0)=1$, has the exact solution $x(t)=2\arctan\bigl(\tan(\tfrac12)\,e^t\bigr)$. Integrate to $t=2$ with Euler's method and halve the step four times. By what factor should the error fall per halving, and by what factor should the error of a single step fall? Here $\lvert f'\rvert=\lvert\cos x\rvert\le1$ and $\lvert x''\rvert=\lvert\sin x\cos x\rvert\le\tfrac12$. How close is the bound of Corollary 7.45(i) to the truth?

```python
import numpy as np

exact = lambda t: 2 * np.arctan(np.tan(0.5) * np.exp(t))   # solves x' = sin x, x(0) = 1
T = 2.0

def euler(n):
    h, x = T / n, 1.0
    for _ in range(n):
        x = x + h * np.sin(x)
    return x

prev = None
for n in (10, 20, 40, 80, 160):
    h = T / n
    err = abs(exact(T) - euler(n))
    bound = 0.5 * h / 2 * (np.exp(T) - 1)          # Corollary 7.45(i) with L = 1, M = 1/2
    line = f"h = {h:<7}  error {err:.5f}   bound {bound:.5f}"
    if prev:
        line += f"   ratio {prev / err:.2f}"
    print(line)
    prev = err

local = [abs(exact(h) - (1 + h * np.sin(1.0))) for h in (0.1, 0.05, 0.025)]
print(f"one-step (local) error ratios: {local[0] / local[1]:.2f} and {local[1] / local[2]:.2f}")
```

<details markdown="1">
<summary>Expected output</summary>

```text
h = 0.2      error 0.02800   bound 0.31945
h = 0.1      error 0.01386   bound 0.15973   ratio 2.02
h = 0.05     error 0.00690   bound 0.07986   ratio 2.01
h = 0.025    error 0.00344   bound 0.03993   ratio 2.00
h = 0.0125   error 0.00172   bound 0.01997   ratio 2.00
one-step (local) error ratios: 3.94 and 3.97
```

</details>

The error halves with the step, so Euler has order $1$, while the error of one step falls by nearly $4$, as the term $\tfrac12h^2x''(c)$ of Proposition 7.43(i) predicts. You lose one power of $h$ because reaching $t=2$ takes $2/h$ steps. The bound of Corollary 7.45(i) holds in every row and is more than eleven times too large: it allows every step to push the error in the worst direction at the largest possible rate.

### Lab 2: Order, and equal work

Solve $x'=-x^2$, $x(0)=1$, up to $t=1$, where $x=\tfrac12$. Compare Euler, Heun, RK4 and a wrong version of Heun that uses only the slope at the predicted point. What ratios do you expect when the number of steps doubles? Which method wins when each may evaluate $f$ only $80$ times?

```python
import numpy as np

f = lambda x: -x**2                                # x(0) = 1 gives x(1) = 1/2 exactly

def euler(x, h): return x + h * f(x)
def heun(x, h): return x + h / 2 * (f(x) + f(x + h * f(x)))
def end_slope(x, h): return x + h * f(x + h * f(x))         # a wrong "Heun": end slope only
def rk4(x, h):
    k1 = f(x); k2 = f(x + h / 2 * k1); k3 = f(x + h / 2 * k2); k4 = f(x + h * k3)
    return x + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)

def error(step, n):                                # error at time 1 after n steps
    x = 1.0
    for _ in range(n):
        x = step(x, 1 / n)
    return abs(x - 0.5)

for name, step in (("Euler", euler), ("Heun", heun), ("end slope only", end_slope), ("RK4", rk4)):
    e = [error(step, n) for n in (10, 20, 40, 80)]
    ratios = "  ".join(f"{a / b:5.2f}" for a, b in zip(e, e[1:]))
    print(f"{name:15s} error at n = 80: {e[-1]:.2e}   ratios {ratios}")

print("80 evaluations of f each:")
for name, step, n in (("Euler", euler, 80), ("Heun", heun, 40), ("RK4", rk4, 20)):
    print(f"  {name:6s} n = {n:2d}   error {error(step, n):.2e}")
```

<details markdown="1">
<summary>Expected output</summary>

```text
Euler           error at n = 80: 2.18e-03   ratios  2.06   2.03   2.01
Heun            error at n = 80: 9.86e-06   ratios  4.14   4.07   4.04
end slope only  error at n = 80: 2.23e-03   ratios  2.26   2.12   2.06
RK4             error at n = 80: 7.42e-11   ratios 15.75  15.94  15.99
80 evaluations of f each:
  Euler  n = 80   error 2.18e-03
  Heun   n = 40   error 3.98e-05
  RK4    n = 20   error 1.89e-08
```

</details>

The ratios approach $2$, $4$ and $16$, the orders $1$, $2$ and $4$ of Corollary 7.45. The version with the end slope only has ratios near $2$: it evaluates $f$ twice per step and gains nothing over Euler, because its factor on $x'=\lambda x$ is $1+z+z^2$ instead of $1+z+\tfrac12z^2$ (compare Proposition 7.47). With equal work, the higher order wins by a wide margin for this smooth problem.

### Lab 3: Trace and determinant against computed eigenvalues

Draw $2000$ matrices of size $2\times2$ with integer entries from $-4$ to $4$. Classify each from $\tau$ and $\Delta$, and again from the eigenvalues that NumPy computes. Will the two agree every time? Which type do you expect to be the most common? The second method needs a tolerance, because computed eigenvalues are not exact.

```python
import numpy as np

def by_trace_det(a, b, c, d):                      # Theorem 7.20 and Proposition 7.21
    tau, det = a + d, a * d - b * c                # exact, because the entries are integers
    if det < 0:
        return "saddle"
    if det == 0:
        return "zero eigenvalue"
    if tau == 0:
        return "centre"
    kind = "node" if tau * tau >= 4 * det else "spiral"
    return ("stable " if tau < 0 else "unstable ") + kind

def by_eigenvalues(A, tol=1e-4):
    lam = np.linalg.eigvals(A)
    re, im = lam.real, lam.imag
    if np.min(np.abs(lam)) < tol:
        return "zero eigenvalue"
    if np.max(np.abs(im)) < tol:
        if re.min() < 0 < re.max():
            return "saddle"
        return ("stable " if re.max() < 0 else "unstable ") + "node"
    if np.max(np.abs(re)) < tol:
        return "centre"
    return ("stable " if re.max() < 0 else "unstable ") + "spiral"

rng = np.random.default_rng(7)
matrices = rng.integers(-4, 5, size=(2000, 2, 2))
counts, agree, stable_agree = {}, 0, 0
for A in matrices:
    a, b, c, d = (int(v) for v in A.ravel())
    kind = by_trace_det(a, b, c, d)
    counts[kind] = counts.get(kind, 0) + 1
    agree += kind == by_eigenvalues(A)
    stable = a + d < 0 and a * d - b * c > 0
    stable_agree += stable == bool(np.max(np.linalg.eigvals(A).real) < -1e-4)

print(f"same type by both methods: {agree} of {len(matrices)}")
print(f"tau < 0 and det > 0 matches 'all real parts negative': {stable_agree} of {len(matrices)}")
for kind in sorted(counts):
    print(f"  {kind:16s} {counts[kind]:4d}")
for A in ([[-4, 2], [1, -3]], [[1, 2], [3, 0]], [[1, -5], [1, -3]], [[1, -2], [5, -1]]):
    print(A, "->", by_trace_det(*np.ravel(A).tolist()))
```

<details markdown="1">
<summary>Expected output</summary>

```text
same type by both methods: 2000 of 2000
tau < 0 and det > 0 matches 'all real parts negative': 2000 of 2000
  centre             42
  saddle            923
  stable node       159
  stable spiral     268
  unstable node     193
  unstable spiral   241
  zero eigenvalue   174
[[-4, 2], [1, -3]] -> stable node
[[1, 2], [3, 0]] -> saddle
[[1, -5], [1, -3]] -> stable spiral
[[1, -2], [5, -1]] -> centre
```

</details>

The two methods agree on every matrix, and $\tau < 0$ with $\Delta > 0$ picks out exactly the matrices whose eigenvalues all have negative real part (Theorem 7.20, Proposition 7.21). Saddles are by far the most common. The centres and zero eigenvalues occur here because small integers often give $\tau=0$ or $\Delta=0$ exactly; for real-valued random entries they would almost never appear. The tolerance matters: a repeated eigenvalue with one eigenvector is computed much less accurately than a simple one. With a tolerance of $10^{-8}$ or smaller, three of these matrices are misread.

### Lab 4: The series against the eigenvector formula

Sum the series of $e^{At}$ for the matrix of Day 3, Worked example 1, and compare with $Se^{\Lambda t}S^{-1}$. How fast does the error fall with the number of terms? What happens at $t=12$, however many terms you take? Then try a defective matrix, for which there is no basis of eigenvectors.

```python
import numpy as np

def series(A, t, terms):                           # partial sum of Definition 7.22
    term, total = np.eye(len(A)), np.eye(len(A))
    for k in range(1, terms):
        term = term @ A * t / k
        total = total + term
    return total

def by_eigenvectors(A, t):                         # Theorem 7.27
    lam, S = np.linalg.eig(A)
    return S @ np.diag(np.exp(lam * t)) @ np.linalg.inv(S), np.linalg.cond(S)

A = np.array([[-6.0, 4.0], [-3.0, 1.0]])
exact, cond = by_eigenvectors(A, 0.5)
for terms in (5, 10, 15):
    print(f"t = 0.5, {terms:2d} terms: error {np.linalg.norm(series(A, 0.5, terms) - exact):.1e}")
print("t = 0.5, 30 terms: error below 1e-12:", bool(np.linalg.norm(series(A, 0.5, 30) - exact) < 1e-12))

exact, _ = by_eigenvectors(A, 12.0)
rel = np.linalg.norm(series(A, 12.0, 200) - exact) / np.linalg.norm(exact)
print("t = 12, 200 terms: relative error of the series above 1:", bool(rel > 1))

D = np.array([[-5.0, 4.0], [-1.0, -1.0]])          # repeated eigenvalue -3, one eigenvector
formula = np.exp(-3 * 0.5) * (np.eye(2) + 0.5 * (D + 3 * np.eye(2)))    # Proposition 7.29
_, cond_D = by_eigenvectors(D, 0.5)
print(f"cond(S): diagonalisable {cond:.1f}, defective above 1e6: {bool(cond_D > 1e6)}")
print("defective matrix, series matches e^(-3t)(I + tN):", bool(np.allclose(series(D, 0.5, 30), formula)))
print(np.round(formula, 5))
```

<details markdown="1">
<summary>Expected output</summary>

```text
t = 0.5,  5 terms: error 3.1e-01
t = 0.5, 10 terms: error 9.7e-05
t = 0.5, 15 terms: error 2.2e-09
t = 0.5, 30 terms: error below 1e-12: True
t = 12, 200 terms: relative error of the series above 1: True
cond(S): diagonalisable 14.1, defective above 1e6: True
defective matrix, series matches e^(-3t)(I + tN): True
[[ 0.       0.44626]
 [-0.11157  0.44626]]
```

</details>

At $t=0.5$ the error falls very fast, because $k!$ soon beats $\lVert At\rVert^k$ (Proposition 7.23). At $t=12$ the true matrix is tiny, but the partial sums pass through huge terms that must cancel, and rounding destroys the result: the cancellation of Week 4, Day 5. For the defective matrix the computed eigenvector matrix has an enormous condition number, so $Se^{\Lambda t}S^{-1}$ cannot be trusted, while the series agrees with $e^{-3t}\bigl(I+t(A+3I)\bigr)$ (Proposition 7.29).

### Lab 5: Settling, blowing up, and rising first

Iterate $x_{k+1}=Ax_k$ from $(0,1)^\top$ for three matrices and look at $\lVert x_k\rVert$. Which shrink? Can the length grow for a while even when the largest $\lvert\lambda\rvert$ is below $1$? Then iterate an affine recurrence from a distant start and watch the distance to the fixed point.

```python
import numpy as np

matrices = {
    "shrinks":       np.array([[0.5, -0.6], [0.6, 0.5]]),
    "grows":         np.array([[0.6, -0.9], [0.9, 0.6]]),
    "rises, decays": np.array([[0.9, 5.0], [0.0, 0.8]]),
}
x0 = np.array([0.0, 1.0])
for name, A in matrices.items():
    rho = np.max(np.abs(np.linalg.eigvals(A)))
    norms = [np.linalg.norm(np.linalg.matrix_power(A, k) @ x0) for k in (1, 5, 20, 100)]
    print(f"{name:14s} largest |lambda| {rho:.3f}   |x_k| at k = 1, 5, 20, 100: "
          + "  ".join(f"{v:.2e}" for v in norms))

A, b = np.array([[0.7, 0.2], [0.3, 0.2]]), np.array([1.0, 2.0])
fixed = np.linalg.solve(np.eye(2) - A, b)          # Theorem 7.38(i)
x = np.array([100.0, -50.0])
for k in range(1, 61):
    x = A @ x + b
    if k in (1, 10, 30, 60):
        print(f"k = {k:2d}   distance to the fixed point {np.linalg.norm(x - fixed):.2e}")
print("fixed point:", np.round(fixed, 4))
```

<details markdown="1">
<summary>Expected output</summary>

```text
shrinks        largest |lambda| 0.781   |x_k| at k = 1, 5, 20, 100: 7.81e-01  2.91e-01  7.13e-03  1.85e-11
grows          largest |lambda| 1.082   |x_k| at k = 1, 5, 20, 100: 1.08e+00  1.48e+00  4.81e+00  2.57e+03
rises, decays  largest |lambda| 0.900   |x_k| at k = 1, 5, 20, 100: 5.06e+00  1.31e+01  5.50e+00  1.33e-03
k =  1   distance to the fixed point 5.69e+01
k = 10   distance to the fixed point 7.72e+00
k = 30   distance to the fixed point 8.90e-02
k = 60   distance to the fixed point 1.10e-04
fixed point: [6.6667 5.    ]
```

</details>

The first matrix has $\lvert\lambda\rvert\approx0.781$ and shrinks; the second has entries below $1$ and yet grows, since $\lvert\lambda\rvert\approx1.082$. The third has eigenvalues $0.9$ and $0.8$, so it is stable, but its large off-diagonal entry makes the length rise more than tenfold before it falls: Theorem 7.34 speaks about large $k$ only. In the affine recurrence the distance to $x^*=(I-A)^{-1}b$ tends to $0$ from any start (Theorem 7.38), at a rate set by the larger eigenvalue $0.8$.

### Lab 6: Euler on a rotation

Apply Euler's method to $x'=Jx$ from $(1,0)^\top$ for about one revolution with three step sizes. Predict each final length from Proposition 7.49. What happens after $100$ revolutions with the smallest step? Then compare the factors of Euler, Heun and RK4 over $63$ steps of size $0.1$.

```python
import numpy as np

J = np.array([[0.0, -1.0], [1.0, 0.0]])            # x' = J x turns at angular frequency 1

def euler_length(h, n):
    x = np.array([1.0, 0.0])
    for _ in range(n):
        x = x + h * (J @ x)
    return np.linalg.norm(x)

for h in (0.1, 0.01, 0.001):
    n = int(round(2 * np.pi / h))                  # about one revolution
    predicted = (1 + h**2) ** (n / 2)              # Proposition 7.49
    print(f"h = {h:<5}  steps {n:5d}   |x| {euler_length(h, n):.5f}   predicted {predicted:.5f}")
print(f"h = 0.001, 100 revolutions: |x| = {euler_length(0.001, 628319):.4f}")

z = 0.1j                                           # z = h * lambda with h = 0.1, lambda = i
factors = {"Euler": 1 + z, "Heun": 1 + z + z**2 / 2,
           "RK4": 1 + z + z**2 / 2 + z**3 / 6 + z**4 / 24}
for name, R in factors.items():
    change = abs(R) ** 63 - 1
    print(f"{name:5s} |R|^63 - 1 = {change:+.2e}   stable: {bool(abs(R) < 1)}")
```

<details markdown="1">
<summary>Expected output</summary>

```text
h = 0.1    steps    63   |x| 1.36812   predicted 1.36812
h = 0.01   steps   628   |x| 1.03190   predicted 1.03190
h = 0.001  steps  6283   |x| 1.00315   predicted 1.00315
h = 0.001, 100 revolutions: |x| = 1.3691
Euler |R|^63 - 1 = +3.68e-01   stable: False
Heun  |R|^63 - 1 = +7.88e-04   stable: False
RK4   |R|^63 - 1 = -4.37e-07   stable: True
```

</details>

The computed lengths match $(1+h^2)^{n/2}$. A smaller step makes the growth per revolution smaller, but $100$ revolutions with $h=0.001$ do about as much damage as one revolution with $h=0.1$: no step is stable for Euler (Theorem 7.48). Heun also grows, far more slowly, since $\lvert R(iy)\rvert^2=1+\tfrac14y^4$. RK4 has $\lvert R\rvert$ just below $1$ at this step, so its values shrink very slightly although the exact motion does not.

## What the lab shows

| Lab | Result tested | What the numbers show |
|---|---|---|
| 1 | Proposition 7.43, Corollary 7.45 | Local error of second order, global error of first order, and a safe but loose bound |
| 2 | Corollary 7.45, Proposition 7.47 | Orders $1$, $2$ and $4$, and the price of a wrong slope |
| 3 | Theorem 7.20, Proposition 7.21 | Two numbers give the same type as the eigenvalues |
| 4 | Proposition 7.23, Theorem 7.27, Proposition 7.29 | The series defines $e^{At}$ but is not always a safe way to compute it |
| 5 | Theorem 7.34, Theorem 7.38 | The eigenvalue sizes decide the long run, not the first steps |
| 6 | Proposition 7.49, Theorem 7.48 | Euler leaves every circle, whatever the step |

Labs 1 and 2 give you a test for any implementation: halve the step and check that the error falls by $2^p$. Labs 3 to 5 separate what the eigenvalues promise from what a computer shows at early steps or with rounding. Lab 6 is the warning to keep: a method can be accurate over a short run and still wrong in kind over a long one.
