# Week 1 computational lab

Six short programs that test the week's definitions and theorems numerically, beyond what is practical by hand. Each one prints a few labelled numbers; the folded block under it gives the exact output, and the paragraph after it says what the output means and which numbered result it illustrates.

## Setup

You need Python 3 with NumPy; the standard modules `math`, `random` and `fractions` are also used. Nothing else is required. Each program runs on its own in well under a second, is deterministic (fixed random seeds, no timing, no files, no network) and can be pasted into a fresh interpreter.

Allow about 90 minutes in total. Do the lab after Day 5, because Lab 5 uses roots of unity and Lab 1 uses the binary place values of Day 4; a fast class can instead take Labs 2 to 4 on Day 4 and Labs 5 and 6 on Day 5 as an extension. Before running each program, write down on paper what you expect it to print and why. The interpretation paragraphs assume you have done so.

Floating-point conventions follow the course: machine epsilon is $\epsilon=2^{-52}$, the spacing of double-precision numbers just above $1$, and the unit roundoff is $u=2^{-53}$.

## Exercises

### Lab 1: Machine epsilon of binary64

Double precision (IEEE 754 binary64) stores a number as $m\times2^e$ with a $53$-bit significand $1\le m<2$. Find by halving the smallest power of two $h=2^{-k}$ for which the computed $1+h$ still differs from $1$, compare it with the library's machine epsilon, and test what happens to $1+2^{-53}$, to the spacing of doubles near $1024=2^{10}$, and to the classic sum $0.1+0.2$.

```python
import numpy as np

# Halve h until 1 + h is no longer different from 1 in binary64.
h, k = 1.0, 0
while 1.0 + h / 2 > 1.0:
    h, k = h / 2, k + 1
print("smallest power of two with 1 + h > 1: 2^-%d" % k)
print("equals numpy machine epsilon:", h == np.finfo(np.float64).eps)
print("1 + 2^-53 == 1:", 1.0 + 2.0 ** -53 == 1.0)
print("spacing of doubles at 1024 = 2^%d" % int(np.log2(np.spacing(1024.0))))
print("0.1 + 0.2 == 0.3:", 0.1 + 0.2 == 0.3)
print("(0.1 + 0.2) - 0.3 = 2^%d" % int(np.log2((0.1 + 0.2) - 0.3)))
```

<details markdown="1">
<summary>Expected output</summary>

```text
smallest power of two with 1 + h > 1: 2^-52
equals numpy machine epsilon: True
1 + 2^-53 == 1: True
spacing of doubles at 1024 = 2^-42
0.1 + 0.2 == 0.3: False
(0.1 + 0.2) - 0.3 = 2^-54
```

</details>

The halving loop stops at $h=2^{-52}$, the *machine epsilon* $\epsilon$ of the course conventions: the gap between $1$ and the next double. The number $1+2^{-53}$ lies exactly halfway between two doubles and is rounded to $1$ (ties go to the neighbour with an even last bit), which is why the unit roundoff is $u=2^{-53}$. The spacing at $2^{10}$ is $2^{10}\epsilon=2^{-42}$: the gaps scale with the exponent, as scientific notation in base $2$ (Definition 1.37 with $10$ replaced by $2$) predicts. Finally $0.1$, $0.2$ and $0.3$ are not finite binary fractions (Definition 1.35), so each is rounded, and the rounded sum misses the rounded $0.3$ by $2^{-54}=\epsilon/4$.

### Lab 2: Underflow and log-sum-exp

Three outcomes have natural log-probabilities $-1000$, $-1001$ and $-1002$. Compute $\ln(e^{x_1}+e^{x_2}+e^{x_3})$ directly and by the *log-sum-exp* rearrangement $\ln\sum_ie^{x_i}=m+\ln\sum_ie^{x_i-m}$ with $m=\max_ix_i$. Prove the rearrangement first: factor $e^m$ out of the sum and use Theorem 1.8.

```python
import numpy as np

x = np.array([-1000.0, -1001.0, -1002.0])      # natural logs of three tiny probabilities

with np.errstate(divide="ignore"):
    naive = np.log(np.sum(np.exp(x)))         # exp underflows to 0, log(0) = -inf
m = np.max(x)
lse = m + np.log(np.sum(np.exp(x - m)))       # log-sum-exp
print("exp(x):", np.exp(x))
print("naive log(sum(exp(x))):", naive)
print("log-sum-exp: %.6f" % lse)
print("shifted sum 1 + e^-1 + e^-2: %.6f" % np.sum(np.exp(x - m)))
print("log of 2000 factors 0.5, as a sum: %.2f" % np.sum(np.log(np.full(2000, 0.5))))
```

<details markdown="1">
<summary>Expected output</summary>

```text
exp(x): [0. 0. 0.]
naive log(sum(exp(x))): -inf
log-sum-exp: -999.592394
shifted sum 1 + e^-1 + e^-2: 1.503215
log of 2000 factors 0.5, as a sum: -1386.29
```

</details>

Each $e^{x_i}$ is far below the smallest subnormal double $2^{-1074}$, so it underflows to $0$ and the direct formula returns $\ln0=-\infty$. The rearranged sum has largest term $e^0=1$, so it cannot underflow, and the answer $-1000+\ln(1+e^{-1}+e^{-2})\approx-999.592394$ is computed to full accuracy. The identity is exact mathematics (Proposition 1.5 and Theorem 1.8); only the order of operations changed. The last line repeats the Day 1 example: $2000$ factors $0.5$ have log $-1386.29$, while their product is $0$ in binary64.

### Lab 3: Convergence of the geometric series

For $r=\frac13$, $r=-\frac12$ and $r=0.9$, compute the partial sums $S_N=\sum_{n=0}^{N-1}r^n$ for $N=10$ and $N=11$, the errors $e_N=\frac1{1-r}-S_N$, and the ratio $e_{11}/e_{10}$. Then use the error formula from the proof of Theorem 1.34 to find the first $N$ for which the error for $r=0.9$ is below $10^{-6}$.

```python
import math

for r in (1 / 3, -1 / 2, 0.9):
    limit = 1 / (1 - r)
    S = [sum(r ** n for n in range(N)) for N in (10, 11)]   # S_10 and S_11
    e10, e11 = limit - S[0], limit - S[1]
    print("r = %5.2f  S_11 = %.8f  limit = %.8f  error = %.3e  ratio e11/e10 = %.4f"
          % (r, S[1], limit, e11, e11 / e10))

r, tol = 0.9, 1e-6
N = math.ceil(math.log(tol * (1 - r)) / math.log(r))
print("r = 0.9: first N with error below 1e-6:", N)
print("errors at N-1 and N: %.3e %.3e" % (r ** (N - 1) / (1 - r), r ** N / (1 - r)))
```

<details markdown="1">
<summary>Expected output</summary>

```text
r =  0.33  S_11 = 1.49999153  limit = 1.50000000  error = 8.468e-06  ratio e11/e10 = 0.3333
r = -0.50  S_11 = 0.66699219  limit = 0.66666667  error = -3.255e-04  ratio e11/e10 = -0.5000
r =  0.90  S_11 = 6.86189404  limit = 10.00000000  error = 3.138e+00  ratio e11/e10 = 0.9000
r = 0.9: first N with error below 1e-6: 153
errors at N-1 and N: 1.109e-06 9.979e-07
```

</details>

The proof of Theorem 1.34 gives $e_N=\frac{r^N}{1-r}$, so $e_{N+1}/e_N=r$ exactly, and the printed ratios are $\frac13$, $-\frac12$ and $0.9$. A negative ratio makes the error alternate in sign, as in Figure 1.5. The ratio controls the speed: with $r=0.9$ eleven terms still leave an error above $3$, and the condition $\frac{0.9^N}{0.1}<10^{-6}$, solved with logarithms as on Day 1 (dividing by $\ln0.9<0$ flips the inequality), needs $N=153$. The two printed errors confirm that $N=152$ is not enough and $N=153$ is.

### Lab 4: Base conversion and the binary expansion of 0.1

Implement conversion of a non-negative integer to base $b$ by repeated division, test it on $10000$ random pairs $(n,b)$ with $0\le n<10^{12}$ and $2\le b\le16$ against Python's own parser, and check that a $k$-digit result satisfies $b^{k-1}\le n<b^k$. Then generate the binary digits of $\frac1{10}$ by repeated doubling in exact rational arithmetic and compare $\frac1{10}$ with the double that Python stores for `0.1`.

```python
import random
from fractions import Fraction

def to_base(n, b):
    digits = []
    while n > 0:
        n, d = divmod(n, b)                    # n = b*q + d, d is the next digit
        digits.append("0123456789ABCDEF"[d])
    return "".join(reversed(digits)) or "0"

random.seed(1)
bad = 0
for _ in range(10000):
    n, b = random.randrange(0, 10 ** 12), random.randrange(2, 17)
    s = to_base(n, b)
    bad += int(s, b) != n or not (n == 0 or b ** (len(s) - 1) <= n < b ** len(s))
print("round-trip failures in 10000 conversions:", bad)
print("77 in base 2:", to_base(77, 2), " 255 in base 16:", to_base(255, 16))
print("largest 8-bit value:", int("1" * 8, 2), "= 2^8 - 1:", 2 ** 8 - 1)

x = Fraction(1, 10)
bits = ""
for _ in range(20):
    x *= 2
    bits += str(int(x >= 1))
    x -= int(x >= 1)
print("0.1 in binary, first 20 bits: 0." + bits)
print("stored double 0.1 =", Fraction(0.1))
print("stored minus true value:", Fraction(0.1) - Fraction(1, 10))
```

<details markdown="1">
<summary>Expected output</summary>

```text
round-trip failures in 10000 conversions: 0
77 in base 2: 1001101  255 in base 16: FF
largest 8-bit value: 255 = 2^8 - 1: 255
0.1 in binary, first 20 bits: 0.00011001100110011001
stored double 0.1 = 3602879701896397/36028797018963968
stored minus true value: 1/180143985094819840
```

</details>

No conversion fails, and every $k$-digit representation lies between $b^{k-1}$ and $b^k-1$, the upper end being Proposition 1.36. The doubling algorithm shows the repeating block $0011$ found on Day 4. Because the expansion never ends, the stored double is the nearest binary64 number, which in lowest terms is $\frac{3602879701896397}{2^{55}}$, which exceeds $\frac1{10}$ by $\frac{1}{180143985094819840}=\frac{1}{10\cdot2^{54}}$, a relative error of $2^{-54}$, below the unit roundoff $u=2^{-53}$.

### Lab 5: Roots of unity sum to zero

For every $n$ from $2$ to $64$, sum the $n$-th roots of unity $e^{2\pi ik/n}$ in floating point. Then, for $n=8$, sum the $k$-th powers $\sum_{j=0}^{7}\omega^{jk}$ for $k=0,\dots,16$, and compute $(\sqrt3+i)^6$ both by de Moivre's formula and by repeated multiplication.

```python
import numpy as np

worst = 0.0
for n in range(2, 65):
    w = np.exp(2j * np.pi * np.arange(n) / n)
    worst = max(worst, abs(w.sum()))
print("largest |sum of n-th roots of unity|, n = 2..64, below 1e-13:", worst < 1e-13)

n = 8
w = np.exp(2j * np.pi * np.arange(n) / n)
sums = [np.sum(w ** k) for k in range(0, 17)]
print("sum of k-th powers of 8th roots, k = 0..16:", [int(round(s.real)) for s in sums])
print("all imaginary parts below 1e-12:", all(abs(s.imag) < 1e-12 for s in sums))
z = np.sqrt(3) + 1j
print("(sqrt3 + i)^6 by de Moivre: %.6f" % (2 ** 6 * np.cos(6 * np.pi / 6)))
print("(sqrt3 + i)^6 by multiplication: %.6f" % (z ** 6).real)
```

<details markdown="1">
<summary>Expected output</summary>

```text
largest |sum of n-th roots of unity|, n = 2..64, below 1e-13: True
sum of k-th powers of 8th roots, k = 0..16: [8, 0, 0, 0, 0, 0, 0, 0, 8, 0, 0, 0, 0, 0, 0, 0, 8]
all imaginary parts below 1e-12: True
(sqrt3 + i)^6 by de Moivre: -64.000000
(sqrt3 + i)^6 by multiplication: -64.000000
```

</details>

Corollary 1.48 says the exact sum is $0$; the computed sums are below $10^{-13}$, which is rounding error of a few multiples of $\epsilon$ per term. The sum of $k$-th powers is a geometric sum with ratio $\omega^k$ (Theorem 1.33): it equals $8$ when $\omega^k=1$, that is when $8$ divides $k$, and $0$ otherwise. This pattern is the orthogonality behind the Discrete Fourier Transform of Week 15. The two values of $(\sqrt3+i)^6$ agree with $-64$ (Corollary 1.44, Example 6 of Day 5).

### Lab 6: De Morgan's laws on all subsets and on random sets

Represent a subset of $U=\{0,\dots,5\}$ as a $6$-bit integer whose bit $k$ is $1$ when $k$ is in the set. Then union is bitwise OR, intersection is bitwise AND and the complement is XOR with $111111_2$. Check both De Morgan laws and inclusion-exclusion on every pair of subsets. Then draw $1000$ random pairs of subsets of a $20$-element set and count how often the false law $(A\cup B)^c=A^c\cup B^c$ holds.

```python
import random

n = 6
FULL = (1 << n) - 1                            # the universe {0,...,5} as the bit mask 111111
pairs = fails1 = fails2 = fails_ie = 0
for A in range(1 << n):                        # every subset is a 6-bit number
    for B in range(1 << n):
        pairs += 1
        fails1 += (FULL ^ (A | B)) != ((FULL ^ A) & (FULL ^ B))
        fails2 += (FULL ^ (A & B)) != ((FULL ^ A) | (FULL ^ B))
        fails_ie += bin(A | B).count("1") != bin(A).count("1") + bin(B).count("1") - bin(A & B).count("1")
print("subsets of a 6-element set:", 1 << n)
print("pairs checked:", pairs, " De Morgan failures:", fails1, fails2, " inclusion-exclusion failures:", fails_ie)

random.seed(0)
U = set(range(20))
wrong_law_holds = 0
for _ in range(1000):
    A = {x for x in U if random.random() < 0.5}
    B = {x for x in U if random.random() < 0.5}
    assert U - (A | B) == (U - A) & (U - B)
    wrong_law_holds += (U - (A | B) == (U - A) | (U - B))
print("random pairs where the false law (A u B)^c = A^c u B^c holds:", wrong_law_holds, "of 1000")
```

<details markdown="1">
<summary>Expected output</summary>

```text
subsets of a 6-element set: 64
pairs checked: 4096  De Morgan failures: 0 0  inclusion-exclusion failures: 0
random pairs where the false law (A u B)^c = A^c u B^c holds: 0 of 1000
```

</details>

The bit masks run through $0,\dots,2^6-1$, so the loop visits exactly $2^6=64$ subsets (Theorem 1.27, with Definition 1.35 giving the correspondence between subsets and $6$-bit strings) and $64^2=4096$ pairs. No pair violates Theorem 1.22 or Proposition 1.21, and because every pair was tested this is a proof for this universe, not just evidence. The false law holds only when $A\cup B=A\cap B$, that is when $A=B$, which happens with probability $2^{-20}$ per random pair; it did not happen in $1000$ draws.

## What the lab shows

| Lab | Result tested | What the numbers show |
|---|---|---|
| 1 | Definitions 1.35 and 1.37 in base $2$ | Doubles near $1$ are spaced $\epsilon=2^{-52}$ apart and the spacing scales with the power of two; decimal fractions such as $0.1$ are rounded, so exact equality tests between computed numbers fail. |
| 2 | Proposition 1.5, Theorem 1.8, Proposition 1.10 | Exact identities can be evaluated in different orders with very different floating-point results; log-sum-exp keeps every intermediate value representable. |
| 3 | Theorems 1.33 and 1.34 | The error after $N$ terms is exactly $\frac{r^N}{1-r}$, so it shrinks by the factor $r$ per term, and the number of terms needed follows from a logarithm. |
| 4 | Definition 1.35, Proposition 1.36 | Repeated division gives correct base-$b$ digits, the $k$-digit range is $b^{k-1}$ to $b^k-1$, and $\frac1{10}$ has an infinite binary expansion, so the stored value is off by a relative $2^{-54}$. |
| 5 | Theorems 1.33 and 1.47, Corollaries 1.44 and 1.48 | Roots of unity sum to zero up to rounding, sums of their powers are $n$ or $0$, and de Moivre's formula agrees with direct multiplication. |
| 6 | Theorem 1.22, Proposition 1.21, Theorem 1.27 | Encoding subsets as bit strings turns set operations into bit operations; an exhaustive check over a small universe proves the laws there, while random tests can only fail to find counterexamples. |

Two lessons run through all six labs. First, a computer check of an identity on one example is evidence, not proof; an exhaustive check over a finite universe (Lab 6) is a proof for that universe, and a theorem covers every case at once. Second, floating-point numbers are a finite set of binary fractions with a spacing proportional to their size. Every result that leaves that set is rounded to a neighbour, so mathematically equal expressions can give different computed values, and rearranging a formula with exact identities, as in Lab 2, is the standard remedy. Week 4 builds the full model of floating-point error on these observations.
