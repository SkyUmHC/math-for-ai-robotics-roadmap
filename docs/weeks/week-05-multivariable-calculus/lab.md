# Week 5 computational lab

The six exercises below test the results of the week on a computer. Each one prints a few numbers; your task is to predict them from a numbered result before you run the code, and then to explain any difference.

## Setup

You need Python 3 with NumPy. No other library is used. Each script runs on its own in a few seconds, uses a fixed random seed where it needs random numbers, and reads and writes no files. Values that are pure rounding error are reported as `True` or `False` rather than printed.

Plan about 90 minutes, after Day 5. Labs 1 to 4 need Days 1 to 3 only, so a fast class can do them early.

For each lab: read the question, write down your prediction, run the code, compare with the expected output, then read the interpretation.

## Exercises

### Lab 1: Check a gradient with finite differences

A gradient derived by hand can be tested against central differences, $\bigl(f(x+he_j)-f(x-he_j)\bigr)/(2h)$. Test two gradients: the least-squares one, $2A^\top(Ax-b)$, and the gradient of $f(x)=e^{x_1x_2}+\sin x_3$. How should the two errors change when $h$ is divided by $10$? Can the test catch a missing factor $2$? And what do the values $D_uf=\nabla f\cdot u$ look like over many unit vectors $u$?

```python
import numpy as np

def num_grad(f, x, h):                          # central differences, one coordinate at a time
    return np.array([(f(x + h * e) - f(x - h * e)) / (2 * h) for e in np.eye(len(x))])

rng = np.random.default_rng(0)
A, b = rng.standard_normal((6, 3)), rng.standard_normal(6)
g = lambda x: np.sum((A @ x - b) ** 2)          # least-squares loss
grad_g = lambda x: 2 * A.T @ (A @ x - b)        # Proposition 5.22
f = lambda x: np.exp(x[0] * x[1]) + np.sin(x[2])      # not a quadratic
grad_f = lambda x: np.array([x[1] * np.exp(x[0] * x[1]), x[0] * np.exp(x[0] * x[1]), np.cos(x[2])])

x = np.array([0.5, -1.0, 2.0])
for h in (1e-1, 1e-2, 1e-3):
    eg = np.linalg.norm(num_grad(g, x, h) - grad_g(x))
    ef = np.linalg.norm(num_grad(f, x, h) - grad_f(x))
    print(f"h = {h:.0e}   quadratic: error < 1e-8 is {eg < 1e-8}   other: error = {ef:.2e}")
err = lambda h: np.linalg.norm(num_grad(f, x, h) - grad_f(x))
print("h = 1e-12 is worse than h = 1e-5:", err(1e-12) > err(1e-5))

wrong = A.T @ (A @ x - b)                       # the factor 2 left out
num = num_grad(g, x, 1e-3)
print(f"relative gap with the factor 2 left out: {np.linalg.norm(num - wrong) / np.linalg.norm(num):.3f}")

U = rng.standard_normal((10000, 3))
U /= np.linalg.norm(U, axis=1)[:, None]         # 10000 random unit vectors
ratio = U @ grad_f(x) / np.linalg.norm(grad_f(x))
print("every D_u f lies within -|grad f| and +|grad f|:", bool(np.all(np.abs(ratio) <= 1 + 1e-12)))
print(f"largest and smallest D_u f / |grad f|: {ratio.max():.3f} and {ratio.min():.3f}")
```

<details markdown="1">
<summary>Expected output</summary>

```text
h = 1e-01   quadratic: error < 1e-8 is True   other: error = 1.23e-03
h = 1e-02   quadratic: error < 1e-8 is True   other: error = 1.23e-05
h = 1e-03   quadratic: error < 1e-8 is True   other: error = 1.23e-07
h = 1e-12 is worse than h = 1e-5: True
relative gap with the factor 2 left out: 0.500
every D_u f lies within -|grad f| and +|grad f|: True
largest and smallest D_u f / |grad f|: 1.000 and -1.000
```

</details>

For the least-squares loss the central difference has no truncation error at all: by Proposition 5.22 the expansion stops at the second-order term, and the two second-order terms at $x+he_j$ and $x-he_j$ cancel. For the other function the error falls by $100$ each time $h$ falls by $10$, so it behaves like $h^2$. A very small $h$ is not better: at $h=10^{-12}$ rounding error dominates, as in Week 4, Day 5. A gradient with the factor $2$ left out is wrong by half its size, which no choice of $h$ would hide. No sampled rate exceeds $\lVert\nabla f\rVert$, and the largest and smallest come very close to $\pm\lVert\nabla f\rVert$, as Corollary 5.10 says.

### Lab 2: The order of the error

Take $f(x,y)=e^x\cos y$ at $(0.5,1)$ and the step $(0.4,0.2)$, halved four times. Compare the tangent plane and the quadratic model of Theorem 5.16. By what factor should each error fall per halving? Then look at $p(x,y)=xy/(x^2+y^2)$ with $p(0,0)=0$, whose partial derivatives at the origin are both $0$: is $z=0$ a tangent plane?

```python
import numpy as np

f = lambda x, y: np.exp(x) * np.cos(y)
a, b = 0.5, 1.0
e, co, si = np.exp(a), np.cos(b), np.sin(b)
grad = np.array([e * co, -e * si])
H = np.array([[e * co, -e * si], [-e * si, -e * co]])
d = np.array([0.4, 0.2])

prev = None
for k in range(5):
    s = d / 2**k
    exact = f(a + s[0], b + s[1])
    first = f(a, b) + grad @ s
    second = first + 0.5 * s @ H @ s
    e1, e2 = abs(exact - first), abs(exact - second)
    line = f"step d/{2**k:<2d}  tangent plane {e1:.2e}   quadratic {e2:.2e}"
    if prev:
        line += f"   ratios {prev[0] / e1:.2f} and {prev[1] / e2:.2f}"
    print(line)
    prev = (e1, e2)

p = lambda x, y: x * y / (x**2 + y**2)          # both partial derivatives are 0 at (0, 0)
for s in (0.1, 0.01, 0.001):
    print(f"s = {s:<5}  p(s, 0) = {p(s, 0.0):.1f}   error of the plane z = 0 over the step length: {p(s, s) / np.hypot(s, s):.1f}")
```

<details markdown="1">
<summary>Expected output</summary>

```text
step d/1   tangent plane 7.84e-02   quadratic 2.09e-02
step d/2   tangent plane 1.68e-02   quadratic 2.42e-03   ratios 4.67 and 8.63
step d/4   tangent plane 3.89e-03   quadratic 2.91e-04   ratios 4.32 and 8.30
step d/8   tangent plane 9.35e-04   quadratic 3.58e-05   ratios 4.16 and 8.15
step d/16  tangent plane 2.29e-04   quadratic 4.43e-06   ratios 4.08 and 8.07
s = 0.1    p(s, 0) = 0.0   error of the plane z = 0 over the step length: 3.5
s = 0.01   p(s, 0) = 0.0   error of the plane z = 0 over the step length: 35.4
s = 0.001  p(s, 0) = 0.0   error of the plane z = 0 over the step length: 353.6
```

</details>

The tangent-plane error ratios tend to $4$: the error is of second order, the term $\tfrac12\delta^\top H\delta$. The quadratic model leaves an error whose ratios tend to $8$, which is third order, as expected when the third derivatives are continuous (Day 3, section 3). The function $p$ is different. It vanishes on both axes, so $p_x(0,0)=p_y(0,0)=0$ and the only candidate plane is $z=0$ (Proposition 5.4). Along the line $y=x$ the error divided by the step length grows without bound, so there is no tangent plane (Definition 5.3). Theorem 5.5 does not apply, because the partial derivatives are not continuous at the origin.

### Lab 3: Jacobians, the chain rule and area

Compose $F:\mathbb{R}^2\to\mathbb{R}^3$ with $G:\mathbb{R}^3\to\mathbb{R}^2$. Predict the shapes of $J_F$, $J_G$ and both products, and which product is the Jacobian of $G\circ F$. Check the polar determinant at $r=2.5$. Then send the square $[1,1+h]^2$ through $F(s,t)=(s^2-t^2,2st)$ of Day 2 and compare the area of the image with $\det J_F(1,1)\,h^2=8h^2$.

```python
import numpy as np

def jac(F, a, h=1e-6):                          # central-difference Jacobian
    return np.array([(F(a + h * e) - F(a - h * e)) / (2 * h) for e in np.eye(len(a))]).T

F = lambda p: np.array([p[0] * p[1], np.sin(p[0]), p[1] ** 2])          # R^2 -> R^3
G = lambda q: np.array([q[0] + q[1] * q[2], np.exp(q[0]) - q[2]])       # R^3 -> R^2
a = np.array([1.0, 2.0])
JF, JG = jac(F, a), jac(G, F(a))
direct = jac(lambda p: G(F(p)), a)
print("shapes: J_F", JF.shape, " J_G", JG.shape, " J_G J_F", (JG @ JF).shape, " J_F J_G", (JF @ JG).shape)
print("J_G J_F matches the direct Jacobian:", np.allclose(direct, JG @ JF, atol=1e-6))
print(np.round(JG @ JF, 4))

polar = lambda p: np.array([p[0] * np.cos(p[1]), p[0] * np.sin(p[1])])
print(f"det of the polar Jacobian at r = 2.5: {np.linalg.det(jac(polar, np.array([2.5, 0.7]))):.6f}")

def image_area(h, n=4000):                      # area of the image of [1, 1+h]^2 under F(s,t) = (s^2 - t^2, 2st)
    w = np.linspace(0, h, n, endpoint=False)
    s = 1 + np.concatenate([w, np.full(n, h), h - w, np.zeros(n)])      # walk round the square
    t = 1 + np.concatenate([np.zeros(n), w, np.full(n, h), h - w])
    X, Y = s**2 - t**2, 2 * s * t
    return 0.5 * np.sum(X * np.roll(Y, -1) - Y * np.roll(X, -1))        # shoelace formula

for h in (0.4, 0.2, 0.1, 0.05):
    A, predicted = image_area(h), 8 * h**2
    print(f"side {h:<4}  image area {A:.4f}   det J times h^2 = {predicted:.4f}   ratio {A / predicted:.4f}")
```

<details markdown="1">
<summary>Expected output</summary>

```text
shapes: J_F (3, 2)  J_G (2, 3)  J_G J_F (2, 2)  J_F J_G (3, 3)
J_G J_F matches the direct Jacobian: True
[[ 4.1612  4.3659]
 [14.7781  3.3891]]
det of the polar Jacobian at r = 2.5: 2.500000
side 0.4   image area 1.8603   det J times h^2 = 1.2800   ratio 1.4533
side 0.2   image area 0.3883   det J times h^2 = 0.3200   ratio 1.2133
side 0.1   image area 0.0883   det J times h^2 = 0.0800   ratio 1.1033
side 0.05  image area 0.0210   det J times h^2 = 0.0200   ratio 1.0508
```

</details>

Only $J_GJ_F$ has the shape $2\times2$ of the Jacobian of $G\circ F$, and it agrees with the direct computation (Theorem 5.13). The other order also multiplies without complaint, giving a $3\times3$ matrix that means nothing here: check shapes, do not rely on the computer to object. The polar determinant equals $r$. For the squares, the ratio of the true area to $8h^2$ tends to $1$ as the square shrinks. It can be found exactly with Theorem 5.31: integrating $\det J_F=4(s^2+t^2)$ over the square and dividing by $8h^2$ gives $1+h+h^2/3$.

### Lab 4: Classify critical points from the Hessian

The function $f(x,y)=x^3-3x+y^4-2y^2$ has gradient $(3x^2-3,\;4y^3-4y)^\top$, which vanishes at the six points with $x=\pm1$ and $y\in\{-1,0,1\}$. Predict the type of each from the signs of $f_{xx}=6x$ and $f_{yy}=12y^2-4$. The code computes the Hessian by differences, and then checks the verdict independently by sampling $f$ on a small circle. What happens for $x^4+y^2$ and $-x^4+y^2$ at the origin?

```python
import numpy as np

def hessian(f, a, h=1e-4):                      # central second differences
    I = np.eye(len(a)) * h
    return np.array([[(f(a + i + j) - f(a + i - j) - f(a - i + j) + f(a - i - j)) / (4 * h * h)
                      for j in I] for i in I])

def classify(H, tol=1e-4):
    lam = np.linalg.eigvalsh(H)
    if lam[0] > tol:
        return "minimum"
    if lam[-1] < -tol:
        return "maximum"
    if lam[0] < -tol and lam[-1] > tol:
        return "saddle"
    return "no conclusion"

def circle(f, a, radius=0.1, n=360):            # compare f on a small circle with f(a)
    th = 2 * np.pi * np.arange(n) / n
    diff = np.array([f(a + radius * np.array([np.cos(t), np.sin(t)])) - f(a) for t in th])
    if np.all(diff > 0):
        return "all higher"
    if np.all(diff < 0):
        return "all lower"
    return "both signs"

f = lambda p: p[0]**3 - 3 * p[0] + p[1]**4 - 2 * p[1]**2
for x in (-1, 1):
    for y in (-1, 0, 1):
        a = np.array([x, y], float)
        H = hessian(f, a)
        lam = np.round(np.linalg.eigvalsh(H), 3)
        print(f"({x:2d},{y:2d})  eigenvalues {lam[0]:6.2f} {lam[1]:6.2f}   {classify(H):8s}  circle: {circle(f, a)}")

for name, g in [("x^4 + y^2", lambda p: p[0]**4 + p[1]**2), ("-x^4 + y^2", lambda p: -p[0]**4 + p[1]**2)]:
    a = np.zeros(2)
    print(f"{name:11s} test: {classify(hessian(g, a))}   circle: {circle(g, a)}")
```

<details markdown="1">
<summary>Expected output</summary>

```text
(-1,-1)  eigenvalues  -6.00   8.00   saddle    circle: both signs
(-1, 0)  eigenvalues  -6.00  -4.00   maximum   circle: all lower
(-1, 1)  eigenvalues  -6.00   8.00   saddle    circle: both signs
( 1,-1)  eigenvalues   6.00   8.00   minimum   circle: all higher
( 1, 0)  eigenvalues  -4.00   6.00   saddle    circle: both signs
( 1, 1)  eigenvalues   6.00   8.00   minimum   circle: all higher
x^4 + y^2   test: no conclusion   circle: all higher
-x^4 + y^2  test: no conclusion   circle: both signs
```

</details>

Every verdict of the test agrees with the circle: positive eigenvalues where all nearby values are higher, negative where all are lower, mixed signs where both occur (Theorem 5.20). The Hessian is diagonal here, so the eigenvalues are $f_{xx}$ and $f_{yy}$ themselves. The last two lines have the same Hessian at the origin, with one zero eigenvalue, and different behaviour: a minimum for $x^4+y^2$ and a saddle for $-x^4+y^2$. That is why the test must say "no conclusion" there.

### Lab 5: Midpoint sums in two coordinate systems

Integrate $e^{-(x^2+y^2)}$ over the disk of radius $2$ with midpoint sums, once on a square grid in $x$ and $y$ (cells counted when their midpoint lies in the disk) and once on a grid in $r$ and $\theta$. The exact value is $\pi(1-e^{-4})$. Which sum converges more regularly? What does the polar sum give without the factor $r$?

```python
import numpy as np

exact = np.pi * (1 - np.exp(-4))                # integral of exp(-(x^2+y^2)) over the disk of radius 2
mid = lambda a, b, n: a + (np.arange(n) + 0.5) * (b - a) / n

def cartesian(n):
    X, Y = np.meshgrid(mid(-2, 2, n), mid(-2, 2, n))
    return np.sum(np.exp(-(X**2 + Y**2)) * (X**2 + Y**2 <= 4)) * (4 / n) ** 2

def polar(n, factor=True):
    R, T = np.meshgrid(mid(0, 2, n), mid(0, 2 * np.pi, n))
    w = R if factor else 1.0
    return np.sum(np.exp(-R**2) * w) * (2 / n) * (2 * np.pi / n)

prev = None
for n in (20, 40, 80, 160):
    ec, ep = abs(cartesian(n) - exact), abs(polar(n) - exact)
    line = f"n = {n:3d}   Cartesian error {ec:.2e}   polar error {ep:.2e}"
    if prev:
        line += f"   polar ratio {prev / ep:.2f}"
    print(line)
    prev = ep
print(f"exact value              {exact:.6f}")
print(f"polar sum without r      {polar(160, factor=False):.6f}")
```

<details markdown="1">
<summary>Expected output</summary>

```text
n =  20   Cartesian error 1.50e-03   polar error 2.96e-03
n =  40   Cartesian error 1.36e-03   polar error 7.39e-04   polar ratio 4.00
n =  80   Cartesian error 1.05e-04   polar error 1.85e-04   polar ratio 4.00
n = 160   Cartesian error 2.09e-05   polar error 4.62e-05   polar ratio 4.00
exact value              3.084052
polar sum without r      5.542284
```

</details>

In polar coordinates the disk is a rectangle, so the grid fits it exactly and the error falls by $4$ at every doubling of $n$, the order of the midpoint rule of Week 4, Day 4. On the square grid the boundary of the disk cuts through cells. The error still tends to $0$, but not at a steady rate: it barely changes from $n=20$ to $n=40$ and then drops by more than ten. Without the factor $r$ the sum converges to a wrong number, about $5.54$ instead of $3.08$ (Theorem 5.28): refining the grid cannot repair a wrong area element.

### Lab 6: The Gaussian integral on growing squares

For $a=1,2,3,4$ compute $I(a)^2$, the integral of $e^{-(x^2+y^2)}$ over the square $[-a,a]^2$, and put it between the values for the disks of radius $a$ and $a\sqrt2$. How fast should the gap to $\pi$ close? Then predict $\iint e^{-\lVert Mw\rVert^2}dA$ over the plane for $M=\begin{pmatrix}2&1\\0&1\end{pmatrix}$ by changing variables, and the integral of the density $\sqrt{c/\pi}\,e^{-c(x-\mu)^2}$.

```python
import numpy as np

mid = lambda a, b, n: a + (np.arange(n) + 0.5) * (b - a) / n
for a in (1, 2, 3, 4):
    I = np.sum(np.exp(-mid(-a, a, 20000) ** 2)) * 2 * a / 20000
    lower, upper = np.pi * (1 - np.exp(-a**2)), np.pi * (1 - np.exp(-2 * a**2))
    print(f"a = {a}   {lower:.6f} <= {I**2:.6f} <= {upper:.6f}   pi - I(a)^2 = {np.pi - I**2:.1e}")

M = np.array([[2.0, 1.0], [0.0, 1.0]])
X, Y = np.meshgrid(mid(-6, 6, 1200), mid(-6, 6, 1200))
U, V = M[0, 0] * X + M[0, 1] * Y, M[1, 0] * X + M[1, 1] * Y     # (u, v) = M (x, y)
total = np.sum(np.exp(-(U**2 + V**2))) * (12 / 1200) ** 2
print(f"integral of exp(-|Mw|^2) = {total:.6f}   pi / |det M| = {np.pi / abs(np.linalg.det(M)):.6f}")

c, mu = 1 / 8, 1.0
x = mid(mu - 20, mu + 20, 40000)
p = np.sqrt(c / np.pi) * np.exp(-c * (x - mu) ** 2)
print(f"integral of the density with c = 1/8, mu = 1: {np.sum(p) * 40 / 40000:.6f}")
```

<details markdown="1">
<summary>Expected output</summary>

```text
a = 1   1.985865 <= 2.230985 <= 2.716424   pi - I(a)^2 = 9.1e-01
a = 2   3.084052 <= 3.112270 <= 3.140539   pi - I(a)^2 = 2.9e-02
a = 3   3.141205 <= 3.141454 <= 3.141593   pi - I(a)^2 = 1.4e-04
a = 4   3.141592 <= 3.141593 <= 3.141593   pi - I(a)^2 = 9.7e-08
integral of exp(-|Mw|^2) = 1.570796   pi / |det M| = 1.570796
integral of the density with c = 1/8, mu = 1: 1.000000
```

</details>

The squeeze of Theorem 5.35 holds in every row, and the gap $\pi-I(a)^2$ shrinks from about $0.9$ to about $10^{-7}$, at most $\pi e^{-a^2}$ as the lower bound requires. For the linear map, put $(u,v)^\top=Mw$: then $du\,dv=\lvert\det M\rvert\,dA_w$, so the integral is $\pi/\lvert\det M\rvert=\pi/2$ (Theorem 5.31, applied on growing regions). The density integrates to $1$, which is what the constant $\sqrt{c/\pi}$ is for (Corollary 5.36). The sums cover a large finite interval or square, and the parts left out are far smaller than the digits printed.

## What the lab shows

| Lab | Result tested | What the numbers show |
|---|---|---|
| 1 | Proposition 5.22, Corollary 5.10 | Central differences confirm a gradient, and no directional rate exceeds its length |
| 2 | Definition 5.3, Theorem 5.16 | The tangent plane is second-order accurate and the quadratic model third-order |
| 3 | Theorem 5.13, Definition 5.12 | The chain rule is $J_GJ_F$, and $\det J$ is the local area factor |
| 4 | Theorem 5.20, Proposition 5.19 | The eigenvalue signs match the behaviour on a small circle, except where one is zero |
| 5 | Theorem 5.28 | Polar sums converge steadily on a disk, and the factor $r$ cannot be dropped |
| 6 | Theorem 5.35, Lemma 5.34, Corollary 5.36 | The square is squeezed between two disks, and all tend to $\pi$ |

Labs 1 and 2 give you two tools for any later derivation: a finite-difference test of a gradient, and a halving test that reveals the order of an approximation. Labs 3 and 4 show the two matrices of the week at work, the Jacobian as a linear map with an area factor and the Hessian as the shape of a critical point. Labs 5 and 6 turn the integrals into sums you can compute, and show why the right coordinates make both the proof and the numerics simple.
