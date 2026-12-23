# Week 4 computational lab

The six exercises below test the results of the week on a computer, with step sizes and term counts that hand calculation cannot reach. Each one prints a few numbers. Your task is to predict them from a numbered result before running the code, and then to explain any difference.

## Setup

You need Python 3 with NumPy; Lab 4 also uses `factorial` from the standard `math` module. Each script runs on its own in well under ten seconds, uses no random numbers and prints the same output each time on the same machine. Many of the printed errors are rounding errors: on another machine or library version their digits may differ, although their order of magnitude should not.

Plan about 90 minutes. Labs 4 and 5 can be done after Days 3 and 4. Labs 1, 2, 3 and 6 need Day 5.

For each lab: read the question, write down your prediction, run the code, compare with the expected output, then read the interpretation. Machine epsilon is $\epsilon=2^{-52}\approx2.2\times10^{-16}$ (the spacing above $1$) and the unit roundoff is $u=2^{-53}\approx1.1\times10^{-16}$ in double precision.

## Exercises

### Lab 1: Machine epsilon and the spacing of doubles

Definition 4.28 says $\epsilon=2^{1-p}$. Can a program find this for itself? The loop halves a number for as long as adding half of it to $1$ still changes the $1$. The script then measures the spacing of the doubles at several sizes. Predict the two exponents, the range of the ratio of spacing to $ux$ (Proposition 4.29), and what the last line prints.

```python
import numpy as np

for T in (np.float16, np.float32):
    one, eps = T(1), T(1)
    while one + eps / T(2) != one:            # halve while 1 + eps/2 is still seen
        eps = eps / T(2)
    p = np.finfo(T).nmant + 1
    print(f"{T.__name__}: p = {p:2d}, epsilon found by halving = 2^{int(np.log2(float(eps)))}")

u = 2.0 ** -53
for x in (1.0, 1000.0, 1e9, 1e16):
    s = np.spacing(x)                          # distance to the next double
    print(f"x = {x:.0e}: spacing = {s:.3e}, spacing / x = {s / x / u:.3f} u")

x = 1e16
print("x + 1 == x:", x + 1.0 == x, "   x + 3 - x =", (x + 3.0) - x)
```

<details markdown="1">
<summary>Expected output</summary>

```text
float16: p = 11, epsilon found by halving = 2^-10
float32: p = 24, epsilon found by halving = 2^-23
x = 1e+00: spacing = 2.220e-16, spacing / x = 2.000 u
x = 1e+03: spacing = 1.137e-13, spacing / x = 1.024 u
x = 1e+09: spacing = 1.192e-07, spacing / x = 1.074 u
x = 1e+16: spacing = 2.000e+00, spacing / x = 1.801 u
x + 1 == x: True    x + 3 - x = 4.0
```

</details>

The loop stops at $2^{-10}$ for half precision and $2^{-23}$ for single precision, which is $2^{1-p}$ with $p=11$ and $p=24$. It stops there and not one step later, because $1$ plus half of $\epsilon$ is a tie, and the tie goes back to $1$ (Definition 4.31). The ratio of the spacing to $ux$ is always above $1$ and at most $2$, as Proposition 4.29 states: it is $2$ at a power of $2$ and falls towards $1$ just before the next one. Near $10^{16}$ the spacing is $2$, so adding $1$ is a tie that goes back to $10^{16}$, while adding $3$ is a tie that goes up: the computed $(x+3)-x$ is $4$, not $3$.

### Lab 2: The U-curve of a finite difference

Theorem 4.36 splits the error of $(f(x+h)-f(x))/h$ into a truncation part $M_2h/2$ and a rounding part $2\rho/h$. Take $f(x)=\sqrt x$ at $x=2$. The square root is correctly rounded, so near $\sqrt2$ each computed value is within $\rho=u\sqrt2$ of the true one, and the steps $h=2^{-k}$ make $x+h$ exact. Predict where the error is smallest, using $h^*=2\sqrt{\rho/M_2}$, and by what factor the error falls in one row of the table above that point.

```python
import numpy as np

x, u = 2.0, 2.0 ** -53
exact = 1.0 / (2.0 * np.sqrt(x))              # derivative of sqrt at 2
M2 = 0.25 * x ** -1.5                         # |f''(t)| <= M2 for t >= 2
rho = u * np.sqrt(x)                          # size of the rounding error in one value

errs = {}
for k in range(2, 51):
    h = 2.0 ** -k                             # x + h is stored exactly
    errs[k] = abs((np.sqrt(x + h) - np.sqrt(x)) / h - exact)

for k in (4, 10, 16, 22, 28, 34, 40, 46):
    h = 2.0 ** -k
    bound = M2 * h / 2 + 2 * rho / h
    print(f"h = 2^-{k:<2d} = {h:.1e}   error = {errs[k]:.1e}   bound = {bound:.1e}")

best = min(errs, key=errs.get)
print(f"smallest measured error: h = 2^-{best}, error = {errs[best]:.1e}")
h_star = 2 * np.sqrt(rho / M2)
print(f"h* = {h_star:.1e}, bound at h* = {2 * np.sqrt(M2 * rho):.1e}")
```

<details markdown="1">
<summary>Expected output</summary>

```text
h = 2^-4  = 6.2e-02   error = 2.7e-03   bound = 2.8e-03
h = 2^-10 = 9.8e-04   error = 4.3e-05   bound = 4.3e-05
h = 2^-16 = 1.5e-05   error = 6.7e-07   bound = 6.7e-07
h = 2^-22 = 2.4e-07   error = 1.1e-08   bound = 1.2e-08
h = 2^-28 = 3.7e-09   error = 3.6e-08   bound = 8.4e-08
h = 2^-34 = 5.8e-11   error = 3.4e-06   bound = 5.4e-06
h = 2^-40 = 9.1e-13   error = 3.8e-05   bound = 3.5e-04
h = 2^-46 = 1.4e-14   error = 9.8e-03   bound = 2.2e-02
smallest measured error: h = 2^-23, error = 6.1e-09
h* = 8.4e-08, bound at h* = 7.5e-09
```

</details>

Above the best step the error falls by about $64$ from row to row, because each row divides $h$ by $2^6$: this is truncation, and it sits just under the bound. Below the best step the error grows again. It grows irregularly, since the rounding errors of two square roots follow no pattern, and it stays under the bound, sometimes far under. The smallest measured error is at $h=2^{-23}\approx1.2\times10^{-7}$, next to $h^*=8.4\times10^{-8}$, and about eight digits of the derivative are correct. Notice that $h^*$ is eight times larger than $\sqrt u\approx10^{-8}$, because the curvature of the square root at $2$ is small. The rule "take $h$ about $10^{-8}$" is a rule of thumb; $2\sqrt{\rho/M_2}$ is the minimiser of the bound.

### Lab 3: Cancellation in the quadratic formula

The small root of $t^2-bt+3=0$ is $(b-d)/2$ with $d=\sqrt{b^2-12}$, and for large $b$ this subtracts two nearly equal numbers. Only $d$ carries a rounding error, at most about $1.5u$ in relative terms, so by Theorem 4.35 the relative error of the root is at most $1.5u\,d/(b-d)$. The rewritten form $6/(b+d)$ adds instead of subtracting. Predict the number of correct digits of the naive form for $b=10^5$, $10^7$ and $10^9$.

```python
import numpy as np

u, c = 2.0 ** -53, 3.0
for b in (1e3, 1e5, 1e7, 1e9):
    d = np.sqrt(b * b - 4 * c)                # b*b is exact for these b
    naive = (b - d) / 2                       # small root of t^2 - b t + c = 0
    stable = 2 * c / (b + d)                  # the same root, no subtraction
    rel = abs(naive - stable) / stable
    bound = 1.5 * u * d / (2 * stable)        # 1.5 u d / (b - d), with b - d = 2 * root
    print(f"b = {b:.0e}: naive = {naive:.10e}  stable = {stable:.10e}")
    print(f"          relative error = {rel:.1e}   bound = {bound:.1e}")
```

<details markdown="1">
<summary>Expected output</summary>

```text
b = 1e+03: naive = 3.0000090001e-03  stable = 3.0000090001e-03
          relative error = 2.4e-12   bound = 2.8e-11
b = 1e+05: naive = 3.0000002880e-05  stable = 3.0000000009e-05
          relative error = 9.6e-08   bound = 2.8e-07
b = 1e+07: naive = 2.9988586903e-07  stable = 3.0000000000e-07
          relative error = 3.8e-04   bound = 2.8e-03
b = 1e+09: naive = 0.0000000000e+00  stable = 3.0000000000e-09
          relative error = 1.0e+00   bound = 2.8e+01
```

</details>

Since $b-d\approx6/b$, the factor $d/(b-d)$ is about $b^2/6$, so the bound grows by $10^4$ each time $b$ grows by $100$. The naive form keeps about eleven correct digits, then seven, then three, and finally none: for $b=10^9$ the number $b^2-12$ rounds to $b^2$, so $d=b$ and the naive root is exactly $0$. There the bound exceeds $1$, which promises nothing. Every measured error is below its bound, and the rewritten form has no cancellation at any size of $b$.

### Lab 4: The remainder bound against the actual error

For $e^x$ at $x=1.5$, compare the remainder $R_n=e^x-T_n$ with the Lagrange bound of Corollary 4.16, using $M=e^{1.5}$. Then solve $R_n=e^c x^{n+1}/(n+1)!$ for the point $c$ of Theorem 4.15. Where must $c$ lie? The second part sums $101$ terms of the series for $e^{-20}$. The remainder bound is then tiny: is the answer right?

```python
import numpy as np
from math import factorial

x = 1.5
print(" n    actual     bound     bound/actual   c")
for n in (1, 2, 4, 6, 8):
    Tn = sum(x ** k / factorial(k) for k in range(n + 1))
    R = np.exp(x) - Tn                                      # remainder R_n(x)
    bound = np.exp(x) * x ** (n + 1) / factorial(n + 1)     # M = e^x on [0, x]
    c = np.log(R * factorial(n + 1) / x ** (n + 1))         # Lagrange point
    print(f"{n:2d}   {R:.2e}   {bound:.2e}   {bound / R:6.2f}       {c:.3f}")

y, term, total, biggest = -20.0, 1.0, 1.0, 1.0
for k in range(1, 101):                                     # series of e^y, 101 terms
    term = term * y / k
    total += term
    biggest = max(biggest, abs(term))
print(f"series for e^-20: {total:.6e}   true value: {np.exp(y):.6e}")
print(f"largest term: {biggest:.1e}   first omitted term: {abs(term * y / 101):.1e}")
print(f"1 / (series for e^20): {1 / sum(20.0 ** k / factorial(k) for k in range(101)):.6e}")
```

<details markdown="1">
<summary>Expected output</summary>

```text
 n    actual     bound     bound/actual   c
 1   1.98e+00   5.04e+00     2.54       0.566
 2   8.57e-01   2.52e+00     2.94       0.421
 4   8.33e-02   2.84e-01     3.41       0.274
 6   4.15e-03   1.52e-02     3.66       0.202
 8   1.24e-04   4.75e-04     3.82       0.160
series for e^-20: 5.621884e-09   true value: 2.061154e-09
largest term: 4.3e+07   first omitted term: 2.7e-29
1 / (series for e^20): 2.061154e-09
```

</details>

Every $c$ lies strictly between $0$ and $1.5$, as Theorem 4.15 promises, and it moves towards $0$ as $n$ grows. The ratio of bound to error is $e^{1.5-c}$, so the bound becomes more cautious as $c$ falls. For $e^{-20}$ the truncation error is at most $20^{101}/101!\approx2.7\times10^{-29}$, the first omitted term, yet the computed sum is wrong in its first digit. The largest term is $4.3\times10^7$, and a rounding error of relative size $u$ in a number that large is about $5\times10^{-9}$, larger than the answer itself. A remainder bound speaks only about truncation. The series for $e^{20}$ has only positive terms, so its reciprocal is accurate.

### Lab 5: The order of the trapezoid and Simpson rules

Proposition 4.26 says that $\log_2\bigl(E(n)/E(2n)\bigr)$ tends to the order $p$ of a rule. Theorem 4.23 predicts $p=2$ for the trapezoid rule and Theorem 4.25 predicts $p=4$ for Simpson's rule. Will both hold for $\sqrt x$ on $[0,1]$, whose derivatives are unbounded at $0$? The last two lines also test the constant: $(I-T_n)/h^2$ should approach $-(f'(b)-f'(a))/12$.

```python
import numpy as np

def trap(f, a, b, n):
    y = f(np.linspace(a, b, n + 1))
    return (b - a) / n * (y.sum() - (y[0] + y[-1]) / 2)

def simpson(f, a, b, n):
    y = f(np.linspace(a, b, n + 1))
    return (b - a) / n / 3 * (y[0] + y[-1] + 4 * y[1:-1:2].sum() + 2 * y[2:-1:2].sum())

for name, f, a, b, exact in (("cos x on [0, 2]", np.cos, 0.0, 2.0, np.sin(2.0)),
                             ("sqrt x on [0, 1]", np.sqrt, 0.0, 1.0, 2.0 / 3.0)):
    print(name)
    for rule in (trap, simpson):
        E = [abs(rule(f, a, b, n) - exact) for n in (8, 16, 32, 64, 128)]
        p = [np.log2(E[i] / E[i + 1]) for i in range(4)]
        print(f"  {rule.__name__:8s} E(8) = {E[0]:.2e}  E(128) = {E[-1]:.2e}  orders:",
              " ".join(f"{q:.2f}" for q in p))

h = 2.0 / 128
I = np.sin(2.0)
print(f"trapezoid (I - T)/h^2 = {(I - trap(np.cos, 0.0, 2.0, 128)) / h**2:.6f}")
print(f"-(f'(2) - f'(0))/12   = {np.sin(2.0) / 12:.6f}")
```

<details markdown="1">
<summary>Expected output</summary>

```text
cos x on [0, 2]
  trap     E(8) = 4.74e-03  E(128) = 1.85e-05  orders: 2.00 2.00 2.00 2.00
  simpson  E(8) = 1.99e-05  E(128) = 3.01e-10  orders: 4.01 4.00 4.00 4.00
sqrt x on [0, 1]
  trap     E(8) = 8.54e-03  E(128) = 1.41e-04  orders: 1.47 1.48 1.48 1.49
  simpson  E(8) = 3.59e-03  E(128) = 5.61e-05  orders: 1.50 1.50 1.50 1.50
trapezoid (I - T)/h^2 = 0.075775
-(f'(2) - f'(0))/12   = 0.075775
```

</details>

For $\cos x$ the orders are $2$ and $4$, and with $128$ panels Simpson's rule is about $60\,000$ times more accurate than the trapezoid rule from the same function values. For $\sqrt x$ both orders are about $1.5$, so Simpson's rule loses its advantage in order. The theorems assume that $f''$, or $f^{(4)}$, is continuous on the whole of $[a,b]$, and the square root does not satisfy this at $0$. An order belongs to a rule together with a class of functions. The last two lines agree to the six decimals shown.

### Lab 6: The order of summation in single precision

Add $1/k^2$ for $k=1,\dots,100\,000$ in single precision, first with the largest terms first and then with the smallest first. By Corollary 4.34 each addition has relative error at most $u=2^{-24}$, and by Proposition 4.29 the floating-point numbers between $1$ and $2$ are $2^{-23}$ apart. Predict the term after which the forward sum stops changing.

```python
import numpy as np

N = 100_000
k = np.arange(1, N + 1, dtype=np.float32)
terms = np.float32(1) / (k * k)                               # 1/k^2 in single precision

forward = np.cumsum(terms, dtype=np.float32)                  # largest terms first
backward = np.cumsum(terms[::-1], dtype=np.float32)[-1]       # smallest terms first
wide = np.sum(1.0 / np.arange(1, N + 1, dtype=np.float64) ** 2)

last = np.nonzero(np.diff(forward))[0][-1] + 2                # last k that changed the sum
print(f"double precision    : {wide:.8f}")
print(f"single, forward     : {forward[-1]:.8f}   error = {wide - float(forward[-1]):.1e}")
print(f"single, backward    : {backward:.8f}   error = {wide - float(backward):.1e}")
print(f"forward sum stops changing after k = {last}")
print(f"1/k^2 at k = {last + 1}: {float(terms[last]):.3e}, half a spacing: {np.spacing(forward[-1]) / 2:.3e}")
```

<details markdown="1">
<summary>Expected output</summary>

```text
double precision    : 1.64492407
single, forward     : 1.64472532   error = 2.0e-04
single, backward    : 1.64492404   error = 2.2e-08
forward sum stops changing after k = 4096
1/k^2 at k = 4097: 5.958e-08, half a spacing: 5.960e-08
```

</details>

Forward, the partial sum is soon near $1.6447$, and from $k=4097$ on every term is less than half a spacing, $2^{-24}\approx5.96\times10^{-8}$. Each addition then rounds back to the number it started from. All the remaining $95\,904$ terms, which add up to about $2.3\times10^{-4}$, are lost. Backward, the small terms are added to each other first, so they are still there when they meet the large ones, and the error is below half a spacing. The numbers and the precision are the same; only the order differs. Floating-point addition is not associative.

## What the lab shows

| Lab | Result tested | What the numbers show |
|---|---|---|
| 1 | Definition 4.28, Proposition 4.29 | $\epsilon=2^{1-p}$, and the spacing is proportional to the size of the number within a factor of $2$ |
| 2 | Theorem 4.36 | Truncation falls with $h$, rounding grows like $1/h$, and the best step lies between them |
| 3 | Theorem 4.35 | Cancellation destroys digits at the predicted rate, and rewriting removes it |
| 4 | Theorem 4.15, Corollary 4.16 | The point $c$ lies inside the interval; the bound covers truncation and not rounding |
| 5 | Theorems 4.23 and 4.25, Proposition 4.26 | Orders $2$ and $4$ for a smooth integrand, about $1.5$ for $\sqrt x$ |
| 6 | Corollary 4.34, Proposition 4.29 | A term below half a spacing is lost, so the order of summation matters |

Labs 4 and 5 show truncation error behaving as the theorems of Days 3 and 4 say, and show where their hypotheses matter. Labs 1, 3 and 6 show rounding on its own: it has a definite size, set by the spacing, and it does damage through subtraction and through long sums. Lab 2 puts the two together. In every case the question of the week has an answer: you can say how large the error is and where it comes from.
