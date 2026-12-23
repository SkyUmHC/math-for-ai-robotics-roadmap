# Week 6 computational lab

The six exercises below test the results of the week on a computer. Each one prints a few lines; your task is to predict them from a numbered result before you run the code, and then to explain any difference.

## Setup

You need Python 3 with NumPy. No other library is used. Each script runs on its own in a few seconds, uses a fixed random seed where it needs random numbers, and reads and writes no files. Values that are pure rounding error are reported as `True` or `False` rather than printed.

Plan about 90 minutes, after Day 5. Labs 1 and 2 need Days 1 and 2 only, and Lab 3 needs Day 3, so a fast class can do them early.

For each lab: read the question, write down your prediction, run the code, compare with the expected output, then read the interpretation.

## Exercises

### Lab 1: The gradient of a quadratic form

Take a random $4\times4$ matrix $A$ that is not symmetric. Which of $(A+A^\top)x$ and $2Ax$ will central differences confirm? Does the size of the step matter for $x^\top Ax$? How will the error behave for $F(x)=\sum_i\tanh\bigl((Ax)_i\bigr)$, which is not a quadratic?

```python
import numpy as np

def num_grad(f, x, h):                      # central differences, one coordinate at a time
    return np.array([(f(x + h * e) - f(x - h * e)) / (2 * h) for e in np.eye(len(x))])

rng = np.random.default_rng(0)
A = rng.standard_normal((4, 4))             # not symmetric
x = rng.standard_normal(4)
f = lambda v: v @ A @ v
right, wrong = (A + A.T) @ x, 2 * A @ x
for h in (0.5, 1e-3):
    g = num_grad(f, x, h)
    print(f"h = {h:g}:  (A+A^T)x confirmed: {np.allclose(g, right)}   2Ax confirmed: {np.allclose(g, wrong)}")
Asym = (A + A.T) / 2
print("symmetric part gives the same value of f:", np.isclose(f(x), x @ Asym @ x))
print("2 Asym x equals (A+A^T)x:", np.allclose(2 * Asym @ x, right))

F = lambda v: np.sum(np.tanh(A @ v))        # not a quadratic
grad_F = A.T @ (1 - np.tanh(A @ x) ** 2)    # Proposition 6.8 and the chain rule
for h in (1e-2, 1e-3):
    print(f"tanh sum, h = {h:g}: error = {np.linalg.norm(num_grad(F, x, h) - grad_F):.2e}")
```

<details markdown="1">
<summary>Expected output</summary>

```text
h = 0.5:  (A+A^T)x confirmed: True   2Ax confirmed: False
h = 0.001:  (A+A^T)x confirmed: True   2Ax confirmed: False
symmetric part gives the same value of f: True
2 Asym x equals (A+A^T)x: True
tanh sum, h = 0.01: error = 4.21e-04
tanh sum, h = 0.001: error = 4.21e-06
```

</details>

Theorem 6.5 gives $(A+A^\top)x$, and the differences confirm it even with the large step $0.5$: by Proposition 6.7 the central difference has no truncation error for a quadratic. The vector $2Ax$ is rejected (Corollary 6.6). Only the symmetric part of $A$ enters the value, so writing $2Ax$ is right once $A$ has been replaced by that part. For the sum of $\tanh$ the error falls by about $100$ when the step falls by $10$, as the factor $\delta^2$ in Proposition 6.7 predicts.

### Lab 2: Matrix gradients, entry by entry

For one example, $f(W)=\lVert Wx-y\rVert^2$. Take a square $W$, so that the transposed formula $2x(Wx-y)^\top$ has the right shape. Can the finite differences tell the two apart? What are the ranks of the gradients for one example and for a batch of three?

```python
import numpy as np

def num_grad(F, W, h=1e-5):
    G = np.zeros_like(W)
    for i in np.ndindex(W.shape):
        E = np.zeros_like(W); E[i] = h
        G[i] = (F(W + E) - F(W - E)) / (2 * h)
    return G

rng = np.random.default_rng(1)
W = rng.standard_normal((5, 5))
x, y = rng.standard_normal(5), rng.standard_normal(5)
f = lambda W: np.sum((W @ x - y) ** 2)
G = 2 * np.outer(W @ x - y, x)                  # Proposition 6.15
N = num_grad(f, W)
print("2 r x^T confirmed:", np.allclose(N, G))
print("2 x r^T has the right shape:", G.T.shape == W.shape, "  confirmed:", np.allclose(N, G.T))
print("rank of the gradient for one example:", np.linalg.matrix_rank(G))

dW = rng.standard_normal((5, 5))
for t in (1e-1, 1e-2):
    rest = f(W + t * dW) - f(W) - np.sum(G * (t * dW))     # what the linear part misses
    print(f"t = {t:g}: remainder / t^2 = {rest / t**2:.4f}")
print("||dW x||^2 =", f"{np.sum((dW @ x) ** 2):.4f}")

X, Y = rng.standard_normal((3, 5)), rng.standard_normal((3, 5))   # three examples, one per row
F = lambda W: np.sum((X @ W.T - Y) ** 2)
GB = 2 * (X @ W.T - Y).T @ X
print("batch formula confirmed:", np.allclose(num_grad(F, W), GB))
print("rank of the batch gradient:", np.linalg.matrix_rank(GB))
```

<details markdown="1">
<summary>Expected output</summary>

```text
2 r x^T confirmed: True
2 x r^T has the right shape: True   confirmed: False
rank of the gradient for one example: 1
t = 0.1: remainder / t^2 = 8.1671
t = 0.01: remainder / t^2 = 8.1671
||dW x||^2 = 8.1671
batch formula confirmed: True
rank of the batch gradient: 3
```

</details>

The shape test cannot separate $2rx^\top$ from its transpose when $W$ is square, but one numerical check can. The gradient for one example has rank one (Proposition 6.15), and a sum of three such terms has rank three here. The remainder after the linear term, divided by $t^2$, stays at $\lVert dW\,x\rVert^2$: it is of second order, which is why Theorem 6.13 lets you read off the gradient from the linear term.

### Lab 3: A reverse pass written by hand

Let $a=xy$, $b=e^{-a}$, $c=a+b$ and $f=cy$. Both $y$ and $a$ are used twice. Write the reverse pass, compare it with central differences, and then leave out one path. Finally, how do the two orders of a product of three $200\times200$ Jacobians and a row compare?

```python
import numpy as np

def forward(x, y):
    a = x * y; b = np.exp(-a); c = a + b; f = c * y
    return a, b, c, f

x, y = 1.5, 0.8
a, b, c, f = forward(x, y)
fbar = 1.0
cbar, ybar_direct = fbar * y, fbar * c          # f = c * y
bbar = cbar                                     # c = a + b
abar = cbar + bbar * (-b)                       # a feeds c and b
xbar = abar * y
ybar = ybar_direct + abar * x                   # y feeds f and a
h = 1e-6
num_x = (forward(x + h, y)[3] - forward(x - h, y)[3]) / (2 * h)
num_y = (forward(x, y + h)[3] - forward(x, y - h)[3]) / (2 * h)
print(f"f = {f:.4f}   df/dx = {xbar:.4f}   df/dy = {ybar:.4f}")
print("central differences agree:", np.allclose([xbar, ybar], [num_x, num_y]))
print(f"without the direct path into y: {abar * x:.4f}")
print(f"without the path through b:     df/dx = {cbar * y:.4f}")

n, K = 200, 3
rng = np.random.default_rng(4)
J = [rng.standard_normal((n, n)) / np.sqrt(n) for _ in range(K)]
r = rng.standard_normal((1, n))
back = ((r @ J[2]) @ J[1]) @ J[0]               # from the output end
forw = r @ (J[2] @ (J[1] @ J[0]))               # matrix products first
print("same row from both orders:", np.allclose(back, forw))
print("multiplications:", K * n**2, "from the output end,", (K - 1) * n**3 + n**2, "with matrix products first")
```

<details markdown="1">
<summary>Expected output</summary>

```text
f = 1.2010   df/dx = 0.4472   df/dy = 2.3398
central differences agree: True
without the direct path into y: 0.8386
without the path through b:     df/dx = 0.6400
same row from both orders: True
multiplications: 120000 from the output end, 16040000 with matrix products first
```

</details>

The pass agrees with the differences because each adjoint is the sum over all the uses of its node (Theorem 6.20). Leaving out either path gives a number of a plausible size that is wrong, which is why a numerical check is worth the few lines. The two orders of the product give the same row, since matrix multiplication is associative, but Proposition 6.26 counts very different costs.

### Lab 4: The backward pass of a linear layer

Does $X^\top G$ reproduce the Week 5 gradient of $\lVert Xw-y\rVert^2$? What is it at the least-squares solution? Then add a second output and a bias, and check all three gradients of a batch.

```python
import numpy as np

def num_grad(F, A, h=1e-5):
    g = np.zeros_like(A)
    for i in np.ndindex(A.shape):
        E = np.zeros_like(A); E[i] = h
        g[i] = (F(A + E) - F(A - E)) / (2 * h)
    return g

rng = np.random.default_rng(2)
X = rng.standard_normal((20, 3)); y = rng.standard_normal(20); w = rng.standard_normal(3)
G = 2 * (X @ w - y)                              # upstream gradient of ||Y - y||^2
layer = X.T @ G                                  # Theorem 6.28
week5 = 2 * X.T @ X @ w - 2 * X.T @ y            # the Week 5 gradient, multiplied out
print("layer gradient equals the Week 5 gradient:", np.allclose(layer, week5))
w_hat = np.linalg.lstsq(X, y, rcond=None)[0]
print("gradient at the least-squares solution is zero:", np.allclose(X.T @ (2 * (X @ w_hat - y)), 0))

W = rng.standard_normal((3, 2)); b = rng.standard_normal(2); T = rng.standard_normal((20, 2))
loss = lambda X, W, b: 0.5 * np.sum((X @ W + b - T) ** 2)
G = X @ W + b - T
dW, dX, db = X.T @ G, G @ W.T, G.sum(axis=0)     # Theorem 6.28 and Proposition 6.30
print("shapes of dL/dW, dL/dX, dL/db:", dW.shape, dX.shape, db.shape)
print("dW confirmed:", np.allclose(dW, num_grad(lambda V: loss(X, V, b), W)))
print("dX confirmed:", np.allclose(dX, num_grad(lambda V: loss(V, W, b), X)))
print("db confirmed:", np.allclose(db, num_grad(lambda v: loss(X, W, v), b)))
print("one row of G in place of the sum:", np.allclose(G[0], db))
print("multiplications: forward", 20 * 3 * 2, "  backward", 2 * 20 * 3 * 2)
```

<details markdown="1">
<summary>Expected output</summary>

```text
layer gradient equals the Week 5 gradient: True
gradient at the least-squares solution is zero: True
shapes of dL/dW, dL/dX, dL/db: (3, 2) (20, 3) (2,)
dW confirmed: True
dX confirmed: True
db confirmed: True
one row of G in place of the sum: False
multiplications: forward 120   backward 240
```

</details>

The layer formula and the Week 5 formula are the same expression (Corollary 6.32), so the gradient vanishes where the normal equations hold. With two outputs and a bias, Theorem 6.28 and Proposition 6.30 give all three gradients, and the bias collects a contribution from each of the $20$ examples. The backward pass takes twice the multiplications of the forward product (Proposition 6.29).

### Lab 5: Softmax, naive, shifted and streaming

For $x=(t-2,\,t,\,t-1)$ with $t=5$, $100$ and $800$, when does the naive softmax fail in double and in single precision? How does $\operatorname{lse}(x)-t$ depend on $t$? Then process a row of $1000$ entries in one pass and in two merged blocks.

```python
import numpy as np

def naive(x):
    e = np.exp(x)
    return e / e.sum()

def shifted(x):
    m = x.max(); e = np.exp(x - m)
    return e / e.sum(), m + np.log(e.sum())

def stream(x):
    m, d = -np.inf, 0.0
    for v in x:
        m_new = max(m, v)
        d = d * np.exp(m - m_new) + np.exp(v - m_new)    # Theorem 6.39
        m = m_new
    return m, d

np.seterr(all="ignore")
for t in (5.0, 100.0, 800.0):
    x = np.array([t - 2, t, t - 1])
    p, l = shifted(x)
    ok64 = np.isfinite(naive(x)).all()
    ok32 = np.isfinite(naive(x.astype(np.float32))).all()
    print(f"t = {t:g}: naive finite in double {ok64}, in single {ok32};  lse - t = {l - t:.6f}")

x = 1000 + np.random.default_rng(5).normal(0, 3, 1000)
p, l = shifted(x)
m, d = stream(x)
print("one pass gives the same maximum and sum:", m == x.max() and np.isclose(d, np.exp(x - x.max()).sum()))
(mA, dA), (mB, dB) = stream(x[:300]), stream(x[300:])
mm = max(mA, mB); dd = dA * np.exp(mA - mm) + dB * np.exp(mB - mm)     # Proposition 6.40
print("two merged blocks agree with one pass:", mm == m and np.isclose(dd, d))
print("1 <= d <= n:", bool(1 <= d <= len(x)), "  max <= lse <= max + ln n:", bool(x.max() <= l <= x.max() + np.log(len(x))))
h = 1e-5
num = np.array([(shifted(x + h * e)[1] - shifted(x - h * e)[1]) / (2 * h) for e in np.eye(len(x))])
print("gradient of lse equals the softmax:", np.allclose(num, p, atol=1e-6))
```

<details markdown="1">
<summary>Expected output</summary>

```text
t = 5: naive finite in double True, in single True;  lse - t = 0.407606
t = 100: naive finite in double True, in single False;  lse - t = 0.407606
t = 800: naive finite in double False, in single False;  lse - t = 0.407606
one pass gives the same maximum and sum: True
two merged blocks agree with one pass: True
1 <= d <= n: True   max <= lse <= max + ln n: True
gradient of lse equals the softmax: True
```

</details>

The naive formula works at $t=5$, fails in single precision at $t=100$ (above $88.72$) and in both at $t=800$ (above $709.78$), as Proposition 6.35 says. The value of $\operatorname{lse}(x)-t$ does not depend on $t$, which is Proposition 6.34. The one-pass and merged results agree with the direct sum (Theorem 6.39, Proposition 6.40), and the gradient of the log-sum-exp is the softmax (Theorem 6.37).

### Lab 6: The quantizer and the straight-through estimator

For a range $[-1,2]$ with $b=2$, $4$ and $8$ bits, how large is the largest error compared with $S/2$? What happens to a value outside the range? Then run the straight-through steps of Day 5, Example 5, long enough to see where the latent weight ends up.

```python
import numpy as np

def fake_quantize(r, S, Z, qmax):
    q = np.clip(np.round(r / S) + Z, 0, qmax)
    return S * (q - Z)

rng = np.random.default_rng(3)
for b in (2, 4, 8):
    S = 3.0 / (2**b - 1); Z = np.round(1.0 / S)      # range [-1, 2]
    r = rng.uniform(-1.0, 2.0, 100000)
    err = np.abs(r - fake_quantize(r, S, Z, 2**b - 1))
    print(f"b = {b}: S = {S:.6f}   within S/2: {bool(err.max() <= S / 2 + 1e-12)}   largest error / (S/2) = {err.max() / (S / 2):.3f}")
print(f"clipped input r = 3 with b = 8: error / (S/2) = {abs(3.0 - fake_quantize(3.0, S, Z, 255)) / (S / 2):.1f}")

S, target, eta, w = 0.25, 0.2, 0.1, 0.8
L = lambda w: (S * np.round(w / S) - target) ** 2
print("true derivative at the start:", (L(w + 1e-6) - L(w - 1e-6)) / 2e-6)
history = []
for k in range(34):
    history.append(w)
    w = w - eta * 2 * (S * np.round(w / S) - target)     # treat dy/dw as 1
print("steps 0 to 6:  ", " ".join(f"{v:.2f}" for v in history[:7]))
print("steps 24 to 33:", " ".join(f"{v:.2f}" for v in history[24:]))
```

<details markdown="1">
<summary>Expected output</summary>

```text
b = 2: S = 1.000000   within S/2: True   largest error / (S/2) = 1.000
b = 4: S = 0.200000   within S/2: True   largest error / (S/2) = 1.000
b = 8: S = 0.011765   within S/2: True   largest error / (S/2) = 1.000
clipped input r = 3 with b = 8: error / (S/2) = 170.0
true derivative at the start: 0.0
steps 0 to 6:   0.80 0.69 0.58 0.52 0.46 0.40 0.34
steps 24 to 33: 0.16 0.15 0.14 0.13 0.12 0.16 0.15 0.14 0.13 0.12
```

</details>

Inside the range the error never exceeds $S/2$ and comes very close to it, so the bound of Theorem 6.42 cannot be improved. A value above the grid is clipped and its error is far larger. The true derivative of the loss with respect to $w$ is zero (Proposition 6.44), so gradient descent with it would not move. The straight-through steps do move $w$, until the quantized weight reaches the grid value nearest the target. Then $w$ cycles through five values around the rounding boundary $0.125$, so the quantized weight is right four steps out of five: useful, and biased.

## What the lab shows

| Lab | Result tested | What the numbers show |
|---|---|---|
| 1 | Theorem 6.5, Corollary 6.6, Proposition 6.7 | Central differences confirm $(A+A^\top)x$ and reject $2Ax$ |
| 2 | Proposition 6.15, Theorem 6.13 | A numerical check separates a gradient from its transpose, and the remainder is of second order |
| 3 | Theorem 6.20, Proposition 6.26 | Every use of a value adds a term, and the order of a product sets its cost |
| 4 | Theorem 6.28, Proposition 6.30, Corollary 6.32 | A linear layer with squared loss is least squares |
| 5 | Theorem 6.36, Theorem 6.39, Proposition 6.40 | Shifting by the maximum keeps every number finite, in one pass or in blocks |
| 6 | Theorem 6.42, Proposition 6.44 | The error is at most $S/2$ without clipping, and the straight-through step is not a derivative |

Labs 1 to 4 give you one tool for any later derivation: compare a hand formula with central differences before you trust it. Labs 5 and 6 show the other habit of the week: ask what the machine does with the numbers, not only what the formula says.
