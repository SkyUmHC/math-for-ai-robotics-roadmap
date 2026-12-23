# Day 4: Sums, Products, Geometric Series, and Number Bases

**Today's question.** How do you write and evaluate long sums and products compactly, and how do positional number systems and scientific notation represent a number?

**By the end of today you can:**

- expand and evaluate sums $\sum$ and products $\prod$, including double sums, and use linearity to split them;
- derive and use $\sum_{n=0}^{N-1}r^n=\dfrac{r^N-1}{r-1}$, and say when the infinite series $\sum_{n=0}^{\infty}r^n$ converges and to what;
- convert between binary and decimal by place values, and say how many values $k$ bits can hold;
- write a number in scientific notation and read its order of magnitude from $\log_{10}$.

**You need.** Day 1 (the product law $\ln\prod=\sum\ln$ and base-$b$ logarithms). School algebra with powers.

## Study notes

### 1. Sum and product notation

> **Definition 1.28 (Sum and product notation).** For integers $m\le n$ and numbers $a_m,\dots,a_n$,
>
> $$\sum_{i=m}^{n}a_i=a_m+a_{m+1}+\dots+a_n,\qquad \prod_{i=m}^{n}a_i=a_m\,a_{m+1}\cdots a_n.$$
>
> The letter $i$ is the *index of summation*; the sum has $n-m+1$ terms. The *factorial* is $n!=\prod_{i=1}^{n}i$ for $n\ge1$, with $0!=1$.

The index is a dummy name that exists only inside the sum, so $\sum_{i=1}^{4}i^2$ and $\sum_{k=1}^{4}k^2$ are the same number. The count of terms is $n-m+1$, so $\sum_{i=3}^{11}$ has $9$ terms. For example $6!=720$.

> **Proposition 1.29 (Linearity of finite sums).** For integers $m\le n$, numbers $a_i,b_i$ and a constant $c$,
>
> $$\sum_{i=m}^{n}(c\,a_i+b_i)=c\sum_{i=m}^{n}a_i+\sum_{i=m}^{n}b_i,\qquad \sum_{i=1}^{n}c=nc\ \ (n\ge1).$$

*Proof.* A finite sum may be reordered and regrouped freely, because addition is commutative and associative. Collect all the terms $c\,a_i$ and then all the terms $b_i$, and factor $c$ out of the first group by the distributive law. The second formula adds $n$ copies of $c$. $\square$

Products and sums connect through Day 1: $\ln\prod_ia_i=\sum_i\ln a_i$.

### 2. Two sums worth knowing

> **Theorem 1.30 (Sum of the first $n$ integers).** For every integer $n\ge1$,
>
> $$\sum_{i=1}^{n}i=\frac{n(n+1)}2.$$

*Proof.* Write $S=1+2+\dots+n$ and then again in reverse order, and add the two lines term by term:
$$\begin{aligned}S&=1+2+\dots+(n-1)+n\\S&=n+(n-1)+\dots+2+1\\2S&=(n+1)+(n+1)+\dots+(n+1)=n(n+1).\end{aligned}$$
Each of the $n$ columns adds to $n+1$. Divide by $2$. $\square$

For $n=60$ this is $\frac{60\cdot61}{2}=1830$.

**Using linearity.** The odd numbers, by Proposition 1.29 and Theorem 1.30: $\sum_{i=1}^{n}(2i-1)=2\cdot\frac{n(n+1)}2-n=n^2$. For $n=12$ the sum of the first twelve odd numbers is $144$. Another: $\sum_{i=1}^{8}(3i+2)=3\cdot36+2\cdot8=124$.

> **Proposition 1.31 (Sum of squares).** For every integer $n\ge1$, $\displaystyle\sum_{i=1}^{n}i^2=\frac{n(n+1)(2n+1)}6$. (Stated without proof.)

It is proved by induction in any course on proofs, and by a telescoping sum in Go further; for now check it on small cases: $n=4$ gives $1+4+9+16=30=\frac{4\cdot5\cdot9}6$, and $n=6$ gives $91$.

### 3. Double sums

A *double sum* adds an inner sum for each value of the outer index. Work from the inside out. For $\sum_{i=1}^{2}\sum_{j=1}^{3}(i+j)$: for $i=1$ the inner sum is $2+3+4=9$, for $i=2$ it is $3+4+5=12$, so the total is $21$.

When the summand is a product of a function of $i$ and a function of $j$, the double sum factorises.

> **Proposition 1.32 (Factorisation of a double sum).** For numbers $a_1,\dots,a_m$ and $b_1,\dots,b_n$,
>
> $$\sum_{i=1}^{m}\sum_{j=1}^{n}a_ib_j=\Bigl(\sum_{i=1}^{m}a_i\Bigr)\Bigl(\sum_{j=1}^{n}b_j\Bigr).$$

*Proof.* For fixed $i$ the factor $a_i$ does not depend on $j$, so by Proposition 1.29 it comes out of the inner sum: $\sum_ja_ib_j=a_iB$ with $B=\sum_jb_j$. The outer sum is then $\sum_ia_iB=B\sum_ia_i$, again by Proposition 1.29. $\square$

Example: $\sum_{i=1}^{4}\sum_{j=1}^{3}ij=(1+2+3+4)(1+2+3)=10\cdot6=60$. Dot products and matrix products (Week 2) are sums of exactly this kind.

### 4. The geometric series

A *geometric sequence* multiplies by a fixed ratio $r$ each time: $1,r,r^2,\dots$.

> **Theorem 1.33 (Finite geometric sum).** Let $r$ be a real or complex number with $r\ne1$, and let $N\ge1$. Then
>
> $$\sum_{n=0}^{N-1}r^n=1+r+\dots+r^{N-1}=\frac{r^N-1}{r-1}.$$
>
> For $r=1$ the sum is $N$.

*Proof.* Let $S=1+r+r^2+\dots+r^{N-1}$. Multiply by $r$: $rS=r+r^2+\dots+r^N$. Subtract; every term except the first of $S$ and the last of $rS$ cancels, so $S-rS=1-r^N$, that is $S(1-r)=1-r^N$. Since $r\ne1$, divide by $1-r$. For $r=1$ every term is $1$. $\square$

The formula has $N$ terms, so count the terms, not the last exponent. Day 5 uses it with a complex ratio.

**Example 1.** $r=3$, $N=6$: $1+3+9+27+81+243=\frac{3^6-1}{3-1}=\frac{728}2=364$.

**Example 2 (a first term).** $5+10+20+40+80$ is $5\cdot(1+2+4+8+16)$ with $N=5$ and $r=2$, so it equals $5\cdot\frac{2^5-1}{2-1}=155$.

**The infinite series.** An infinite sum $\sum_{n=0}^{\infty}a_n$ is defined through its *partial sums* $S_N=\sum_{n=0}^{N-1}a_n$: the series *converges* to $S$ if $S_N$ approaches $S$ as $N$ grows, and *diverges* otherwise. Week 4 makes "approaches" precise as a limit; here it is used as in school.

> **Theorem 1.34 (Infinite geometric series).** Let $r$ be real. If $\lvert r\rvert<1$, the series $\sum_{n=0}^{\infty}r^n$ converges and
>
> $$\sum_{n=0}^{\infty}r^n=\frac1{1-r}.$$
>
> If $\lvert r\rvert\ge1$, the series diverges.

*Proof.* By Theorem 1.33, $S_N=\dfrac{1-r^N}{1-r}$, so $\dfrac1{1-r}-S_N=\dfrac{r^N}{1-r}$. If $\lvert r\rvert<1$, then $r^N\to0$ (a fact about limits used here without proof), so $S_N\to\frac1{1-r}$. If $\lvert r\rvert\ge1$, then $\lvert S_{N+1}-S_N\rvert=\lvert r\rvert^N\ge1$ for every $N$. If $S_N$ approached some $S$, consecutive partial sums would approach each other and their difference would approach $0$; so the series diverges. $\square$

The proof also gives the error after $N$ terms: it is $\dfrac{r^N}{1-r}$, so each extra term shrinks the error by the factor $r$. For $r=\frac13$ the sum is $\frac{1}{2/3}=\frac32$; for $r=-\frac12$ it is $\frac1{3/2}=\frac23$. Starting at $n=1$ removes the first term $1$, so $\sum_{n=1}^{\infty}(\frac13)^n=\frac32-1=\frac12$. If $\lvert r\rvert\ge1$ the terms do not shrink to zero and the series diverges (for $r=1.5$ the partial sums grow without bound). Figure 1.5, left, shows the partial sums of the two convergent cases settling at their limits, the negative ratio from alternating sides.

**A repeating decimal is a geometric series.** $0.727272\ldots=\frac{72}{100}\left(1+\frac1{100}+\frac1{100^2}+\dots\right)=\frac{72}{100}\cdot\frac1{1-1/100}=\frac{72}{99}=\frac8{11}$.

![Left: partial sums of two geometric series, ratio one third rising to one and a half and ratio minus one half alternating around two thirds. Right: the binary number 101101 drawn as six boxes with place values 32, 16, 8, 4, 2, 1 and the filled boxes adding to 45](../../assets/figures/w01/d4-series-bases.svg)

*Figure 1.5. Left: partial sums $\sum_{n=0}^{N}r^n$ for $r=\frac13$ and $r=-\frac12$ approach $\frac1{1-r}$. Right: the binary number $101101_2$ as place values; the filled boxes $32,8,4,1$ add to $45$.*

### 5. Positional number systems

In the decimal number $4096$ the digit's position tells its weight: $4\cdot10^3+0\cdot10^2+9\cdot10^1+6\cdot10^0$. The same idea works for any *base* $b\ge2$.

> **Definition 1.35 (Positional representation in base $b$).** Let $b\ge2$ be an integer. A string of digits $d_kd_{k-1}\dots d_1d_0$, each digit an integer with $0\le d_i\le b-1$, represents the number
>
> $$(d_kd_{k-1}\dots d_0)_b=\sum_{i=0}^{k}d_i\,b^{\,i}.$$
>
> Digits after a point, $0.d_{-1}d_{-2}\dots$, carry the weights $b^{-1},b^{-2},\dots$.

In base $2$ the digits are *bits*, $0$ or $1$, and the weights are $1,2,4,8,16,32,\dots$. A subscript marks the base when it could be unclear: $101101_2$.

**Binary to decimal.** Add the weights where the bit is $1$. $101101_2=32+8+4+1=45$ (Figure 1.5, right). A binary point works as in decimal, with weights $\frac12,\frac14,\frac18,\dots$: $0.101_2=\frac12+\frac18=0.625$.

**Decimal to binary, by repeated division.** Divide by $2$, record the remainder, repeat with the quotient until it is $0$, and read the remainders from last to first. For $77$: $77=2\cdot38+1$, $38=2\cdot19+0$, $19=2\cdot9+1$, $9=2\cdot4+1$, $4=2\cdot2+0$, $2=2\cdot1+0$, $1=2\cdot0+1$. The remainders, last to first, give $1001101_2$. Check by place values: $64+8+4+1=77$. Another: $200=128+64+8=11001000_2$.

Why it works: each division by $2$ peels off the lowest bit, because an integer is even exactly when its last bit is $0$.

**Fractions, by repeated doubling.** Double the fraction, record the integer part (the next bit), keep the fractional part, repeat. For $0.375$: $0.75\to0$, $1.5\to1$, $1.0\to1$, giving $0.011_2$, and $\frac14+\frac18=\frac38$ confirms it. Some short decimals never terminate in binary: $0.1=0.0001100110011\ldots_2$, where the block $0011$ repeats. The ones sit at places $4,5,8,9,12,13,\dots$, so the value is $\left(\frac1{16}+\frac1{32}\right)\left(1+\frac1{16}+\frac1{16^2}+\dots\right)=\frac{3}{32}\cdot\frac{16}{15}=\frac1{10}$ by the geometric series. A computer must cut such a number off, which is the origin of rounding error (Week 4).

**How many values do $k$ bits hold?**

> **Proposition 1.36 (Range of $k$ digits).** Let $b\ge2$ and $k\ge1$. Every string of $k$ digits in base $b$ represents an integer between $0$ and $b^k-1$, and the string of $k$ digits $b-1$ represents $b^k-1$. In particular the largest $k$-bit number is $2^k-1$.

*Proof.* Each term $d_ib^i$ is at least $0$ and at most $(b-1)b^i$. Summing over $i=0,\dots,k-1$ and using Theorem 1.33, the value is at most $(b-1)\dfrac{b^k-1}{b-1}=b^k-1$, with equality exactly when every digit is $b-1$. $\square$

Every integer from $0$ to $b^k-1$ does have a $k$-digit representation (repeated division produces it), and it is unique (see Go further). So $k$ bits hold exactly $2^k$ different values, $0$ to $2^k-1$. A byte ($k=8$) holds $0$ to $255$. To label $N$ different items you need $\lceil\log_2N\rceil$ bits: for $N=1000$, $\log_21000\approx9.9658$, so $10$ bits (and $2^{10}=1024\ge1000>2^9$). Hexadecimal, base $16$ with digits $0$ to $9$ and $A$ to $F$, is a compact way to write groups of four bits: $\mathrm{FF}_{16}=255$. Multiplying by $2$ shifts every bit one place left: $101_2\cdot2=1010_2$. Week 13 returns to binary arithmetic and integer formats.

### 6. Scientific notation and orders of magnitude

> **Definition 1.37 (Scientific notation).** Every real $x>0$ can be written uniquely as $x=m\times10^k$ with $1\le m<10$ and $k$ an integer. This is its *scientific notation*; $m$ is the *significand* and the integer $k$ is the *exponent*.

By Theorem 1.8,
$$\log_{10}x=k+\log_{10}m,\qquad 0\le\log_{10}m<1,$$
so the exponent $k$ is $\lfloor\log_{10}x\rfloor$ and the fractional part of the logarithm describes the leading digits. Examples: $48{,}500{,}000=4.85\times10^7$ and $\log_{10}=7+0.6857=7.6857$. And $0.0072=7.2\times10^{-3}$, so $\log_{10}0.0072=-3+0.8573=-2.1427$, noting that the logarithm of a number below $1$ is negative and the fractional part is added to $-3$, not subtracted.

To multiply, multiply the leading parts and add the exponents: $(3\times10^4)(2\times10^{-7})=6\times10^{-3}$. Two numbers have the same *order of magnitude* when their $\log_{10}$ lie within about one unit. This is how the sequence probability $2^{-2000}$ of Day 1 is described: $\log_{10}2^{-2000}=-2000\log_{10}2\approx-602.06$, so $2^{-2000}=m\times10^{-603}$ with $m\approx8.7$.

### 7. Check it by computer

```python
import numpy as np

print(sum(range(1, 61)), 60 * 61 // 2)                   # Gauss sum
r, N = 3, 6
print(sum(r ** n for n in range(N)), (r ** N - 1) // (r - 1))
print(int('101101', 2), bin(77), bin(200))               # binary conversions
print(np.log10(4.85e7), np.log10(0.0072))                # orders of magnitude
```

The two numbers on each of the first two lines agree. Python writes binary with the prefix `0b`.

## Today's work

<!-- plan:start -->
**Watch:** W01V9, W01V10, W01V11 (segment), and W01V2 (about 54 min in total; skip W01V2 if over budget). **Read:** W01R5, W01R6, and W01R7. Practice: 6.042J Recitation 12 with solutions; the first example on Paul's summation page.

**Task.** (a) Compute $\sum_{i=1}^{100}i$ and $\prod_{i=1}^{5}i$. (b) Compute $\sum_{i=0}^{5}2^i$ and $\sum_{n=0}^{9}3^n$ with the geometric formula, and $\sum_{n=0}^{\infty}(\tfrac12)^n$. (c) Evaluate $\sum_{i=1}^{3}\sum_{j=1}^{2}ij$. (d) Convert $1101_2$ to decimal and $37$ to binary, then write $0.00032$ in scientific notation and give $\log_{10}$ of it.

**Check.** (a) $5050$ and $120$. (b) $63$; $\frac{3^{10}-1}{2}=29524$; $2$. (c) $(1+2+3)(1+2)=18$. (d) $13$; $100101_2$; $3.2\times10^{-4}$ and $\log_{10}=-3.495$.

**Keep:** The geometric sum formula $\sum_{n=0}^{N-1}r^n=\frac{r^N-1}{r-1}$ and the place-value rule for binary.
<!-- plan:end -->


## Practice with solutions

Work each problem on paper before opening the solution.

**A1 (routine).** Evaluate $\sum_{k=1}^{20}(2k+1)$ using linearity and the sum of the first $n$ integers.

<details markdown="1">
<summary>Solution</summary>

$\sum_{k=1}^{20}(2k+1)=2\sum_{k=1}^{20}k+\sum_{k=1}^{20}1=2\cdot\frac{20\cdot21}2+20=420+20=440$.

</details>

**A2 (routine).** Convert $110010_2$ to decimal, and $90$ to binary.

<details markdown="1">
<summary>Solution</summary>

$110010_2=32+16+2=50$. For $90$: the largest power of $2$ not above it is $64$, remainder $26$; then $16$, remainder $10$; then $8$, remainder $2$; then $2$. So $90=64+16+8+2=1011010_2$.

</details>

**B1 (standard).** Evaluate (i) $\sum_{n=0}^{6}10^n$ and (ii) $\sum_{n=0}^{\infty}3\left(\frac25\right)^n$.

<details markdown="1">
<summary>Solution</summary>

(i) Seven terms with $r=10$: $\frac{10^7-1}{9}=1111111$. (ii) Here $\lvert r\rvert=\frac25<1$, and the factor $3$ comes out: $3\cdot\frac1{1-2/5}=3\cdot\frac53=5$.

</details>

**B2 (standard).** Write $0.8125$ in binary by repeated doubling, and check by place values.

<details markdown="1">
<summary>Solution</summary>

$0.8125\cdot2=1.625$ (bit $1$), $0.625\cdot2=1.25$ (bit $1$), $0.25\cdot2=0.5$ (bit $0$), $0.5\cdot2=1.0$ (bit $1$), and the fraction is now $0$. So $0.8125=0.1101_2$. Check: $\frac12+\frac14+\frac1{16}=\frac{13}{16}=0.8125$.

</details>

**C1 (stretch: a repeating decimal).** Write $0.363636\ldots$ as a fraction using a geometric series.

<details markdown="1">
<summary>Solution</summary>

$0.363636\ldots=\frac{36}{100}\left(1+\frac1{100}+\frac1{100^2}+\dots\right)=\frac{36}{100}\cdot\frac1{1-1/100}=\frac{36}{99}=\frac4{11}$. Check: $4\div11=0.3636\ldots$.

</details>

**D1 (find the error).** A student computes $\sum_{n=0}^{4}2^n$ as $\frac{2^4-1}{2-1}=15$. Find the mistake and give the right value.

<details markdown="1">
<summary>Solution</summary>

The sum has five terms ($n=0,1,2,3,4$), so $N=5$ and the formula gives $\frac{2^5-1}{1}=31$. The student used the last exponent $4$ in place of the number of terms. Check by adding: $1+2+4+8+16=31$. The value $15$ is the sum of only four terms.

</details>

**E1 (transfer: scientific notation).** A data set has $3.2\times10^5$ items, each of $4.5\times10^3$ bytes. Give the total in scientific notation and its $\log_{10}$.

<details markdown="1">
<summary>Solution</summary>

Multiply the leading parts, $3.2\cdot4.5=14.4$, and add the exponents, $5+3=8$: $14.4\times10^8=1.44\times10^9$ bytes. Then $\log_{10}(1.44\times10^9)=9+\log_{10}1.44\approx9.1584$.

</details>

## Common mistakes

- **Counting terms wrongly.** The sum $\sum_{n=0}^{N-1}$ has $N$ terms, and $\sum_{i=m}^{n}$ has $n-m+1$. Write the first and last terms out to be sure.
- **Applying the infinite formula when $\lvert r\rvert\ge1$.** $\frac1{1-r}$ makes sense for $r=2$ but the series does not converge. Check $\lvert r\rvert<1$ first.
- **Reading binary digits from the wrong end.** The leftmost digit has the largest weight. In repeated division the first remainder is the *last* bit.
- **Mixing up the largest value with the count of values.** $k$ bits hold $2^k$ values, from $0$ to $2^k-1$.
- **Subtracting the fractional part of a negative logarithm.** For $x<1$, $\log_{10}x=k+\log_{10}m$ with $k$ negative; the leading part adds.

## Why it matters

A dot product is a sum of products (Train, Inf), and the cost of a method is often a sum such as $1+2+\dots+n$ (Sim). Geometric series describe repeated shrinking or growth, from learning-rate decay to the state of a recurrence $x_{k+1}=rx_k$ (Ctrl). Binary place values explain why a byte holds $0$ to $255$ and why $0.1$ cannot be stored exactly (HW), and scientific notation with $\log_{10}$ is how Week 4 will describe floating-point numbers and rounding error.

## Self-test

1. How many terms are in $\sum_{i=3}^{11}a_i$?
2. Does $\sum_{n=0}^{\infty}1.5^n$ converge? Why or why not?
3. What is $1111_2$ in decimal?
4. How many bits are needed to store the integers $0$ to $1023$?
5. Give $\log_{10}(5\times10^{-6})$ to four decimal places.

<details markdown="1">
<summary>Answers</summary>

1. $11-3+1=9$.
2. No: $\lvert r\rvert=1.5\ge1$, so the terms grow and the partial sums are unbounded.
3. $8+4+2+1=15$.
4. $10$ bits: $2^{10}-1=1023$.
5. $-6+\log_{10}5\approx-6+0.6990=-5.3010$.

</details>

## Teacher's notes

<details markdown="1">
<summary>Teacher's notes</summary>

**Emphasise.** Two derivations carry the day: the pairing proof for $\sum i$ and the multiply-and-subtract proof for the geometric sum. Both are three lines. Also stress that binary is the same place-value idea as decimal with a different base, so nothing about it is mysterious.

**Board plan (about 30 minutes).** Derive $S(1-r)=1-r^N$ on the board and apply it twice, once with $r=3$ and once with $r=\frac13$ extended to infinity. Then write $4096$ as $\sum d_i10^i$ and $101101_2$ as $\sum d_i2^i$ one under the other. Convert $77$ by repeated division, and connect $2^k-1$ back to the geometric formula.

**Ask.** "How many terms are in this sum?" before any evaluation. "Why is the sum $1+2+4+\dots+2^{k-1}$ one less than the next power of two?" "Is $0.999\ldots$ equal to $1$?" (Geometric series: $\frac{9}{10}\cdot\frac1{1-1/10}=1$.)

**Spot the misconception.** Off-by-one slips in the number of terms, and a remainder list read top to bottom. Have the student check by converting back.

**If time is short.** Keep sections 1, 4 and 5; state the double-sum factorisation without examples; leave scientific notation to a ten-minute worked example. Skip W01V2 as the plan allows.

</details>

## Go further

- Prove $\sum_{i=1}^{n}i^2=\frac{n(n+1)(2n+1)}6$ by induction, or by showing that $\sum_{i=1}^{n}\left[(i+1)^3-i^3\right]$ collapses.
- Show that every integer from $0$ to $2^k-1$ has exactly one $k$-bit representation by counting: there are $2^k$ bit strings and $2^k$ integers in the range, and distinct strings give distinct values.
- Convert $0.2$ to binary by repeated doubling and identify the repeating block, then use the geometric series to confirm the value.
