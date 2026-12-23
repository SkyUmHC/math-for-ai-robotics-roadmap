# Day 5: Floating Point, Rounding, and Cancellation

**Today's question.** A computer stores only finitely many numbers. Which numbers are they, how large is the error when a result is rounded to one of them, and when does that small error become a large one?

**By the end of today you can:**

- write a number in normalised binary floating-point form, and find the spacing of the floating-point numbers near any number from the precision and the exponent;
- round a real number to nearest with ties to even, and use the model $\mathrm{fl}(x)=x(1+\delta)$, $\lvert\delta\rvert\le u$, for storage and for each of $+,-,\times,\div$;
- explain why a decimal such as $0.1$ cannot be stored exactly;
- bound the relative error of a difference by the factor $(\lvert a\rvert+\lvert b\rvert)/\lvert a-b\rvert$, recognise cancellation, and rewrite a formula to avoid it;
- split the error of a finite difference into truncation and rounding, find the best step, and compute the overflow and underflow thresholds of a format.

**You need.** Binary place values, binary fractions and scientific notation (Week 1, Day 4: Sums, Products, Geometric Series, and Number Bases). Logarithms (Week 1, Day 1: Functions, Inverses, Exponentials, and Logarithms). The Lagrange form of the remainder (Day 3) and the rounding floor met at the end of Day 4.

## Study notes

### 1. A finite set of numbers

Days 1 to 4 measured errors that shrink with a smaller step or more terms. Day 4 ended with an error that refused to fall below a few times $10^{-16}$. The reason is that a computer works with a finite set of numbers, and every result that falls between two of them is replaced by one of them. Today describes the set, the size of that replacement error, and the two situations in which it does damage: subtracting nearly equal numbers, and results too large or too small for the set.

### 2. Floating-point numbers

Scientific notation (Week 1, Day 4) writes a positive number as $m\times10^k$ with $1\le m<10$. Floating point does the same in base $2$, with a fixed number of binary digits.

> **Definition 4.27 (Normalised binary floating-point numbers).** Let $p\ge2$ and integers $e_{\min}<e_{\max}$ be given. A *normalised floating-point number* with *precision* $p$ is a number
>
> $$x=\pm\,(1.b_1b_2\ldots b_{p-1})_2\times2^{e},\qquad b_i\in\{0,1\},\quad e_{\min}\le e\le e_{\max}.$$
>
> The string $1.b_1\ldots b_{p-1}$ is the *significand* (it has $p$ bits, the first always $1$), and the integer $e$ is the *exponent*. The *floating-point system* $F$ consists of these numbers together with $0$.

The leading bit is always $1$, so it need not be stored: a format with $p-1$ stored fraction bits has precision $p$. A toy system with $p=3$ and exponents $-1\le e\le2$ has the significands $1.00_2,1.01_2,1.10_2,1.11_2$, that is $1,\tfrac54,\tfrac32,\tfrac74$, multiplied by $\tfrac12,1,2,4$. Its positive numbers are
$$0.5,\ 0.625,\ 0.75,\ 0.875,\quad1,\ 1.25,\ 1.5,\ 1.75,\quad2,\ 2.5,\ 3,\ 3.5,\quad4,\ 5,\ 6,\ 7.$$
Figure 4.8 puts them on a line. Between two consecutive powers of $2$ there are always four of them, equally spaced, so the gaps double at each power of $2$.

![A number line from 0 to 7.5 with tick marks at the sixteen positive numbers of a toy floating-point system, four in each interval between consecutive powers of two, with the gaps one eighth, one quarter, one half and one marked above the intervals](../../assets/figures/w04/d5-toy-line.svg)

*Figure 4.8. The positive numbers of the toy system with $p=3$ and $-1\le e\le2$. Each interval between consecutive powers of $2$ holds four equally spaced numbers, so the gap doubles from one interval to the next.*

The formats used in practice follow the IEEE 754 standard.

| format | bits: sign, exponent, fraction | $p$ | $e_{\min}$ | $e_{\max}$ | largest number | smallest positive normalised |
|---|---|---|---|---|---|---|
| half | 16: 1, 5, 10 | 11 | $-14$ | $15$ | $65504$ | $6.10\times10^{-5}$ |
| single | 32: 1, 8, 23 | 24 | $-126$ | $127$ | $3.40\times10^{38}$ | $1.18\times10^{-38}$ |
| double | 64: 1, 11, 52 | 53 | $-1022$ | $1023$ | $1.80\times10^{308}$ | $2.23\times10^{-308}$ |

Double precision, the default in Python and numpy, has $11$ exponent bits that give $2^{11}=2048$ patterns; two are reserved (for zero and the subnormal numbers of Section 8, and for infinity and "not a number"), which leaves the $2046$ exponents from $-1022$ to $1023$.

> **Definition 4.28 (Machine epsilon and unit roundoff).** For a floating-point system of precision $p$, the *machine epsilon* $\epsilon=2^{1-p}$ is the distance from $1$ to the next larger floating-point number, and the *unit roundoff* is $u=2^{-p}=\epsilon/2$.

The next number after $1=(1.00\ldots0)_2$ changes the last bit, which has weight $2^{-(p-1)}$; that is why $\epsilon=2^{1-p}$. In the toy system $\epsilon=\tfrac14$ and $u=\tfrac18$. In single precision $\epsilon=2^{-23}\approx1.19\times10^{-7}$ and $u=2^{-24}\approx5.96\times10^{-8}$. In double precision $p=53$, so $\epsilon=2^{-52}\approx2.22\times10^{-16}$ and $u=2^{-53}\approx1.11\times10^{-16}$. Sources disagree about which of the two they call "machine epsilon".

### 3. Spacing

> **Proposition 4.29 (Spacing of floating-point numbers).** Let $e_{\min}\le e\le e_{\max}$. The floating-point numbers in $[2^e,2^{e+1})$ are the $2^{p-1}$ numbers
>
> $$2^e+k\,\epsilon\,2^e,\qquad k=0,1,\dots,2^{p-1}-1,$$
>
> so consecutive ones are $\epsilon\,2^e$ apart. Consequently, if $2^e\le\lvert x\rvert<2^{e+1}$, the spacing $s$ of the floating-point numbers near $x$ satisfies $u\lvert x\rvert<s\le\epsilon\lvert x\rvert$.

*Proof.* The significand $(1.b_1\ldots b_{p-1})_2$ equals $1+k\,2^{1-p}=1+k\epsilon$, where $k=(b_1\ldots b_{p-1})_2$ runs through the integers $0,1,\dots,2^{p-1}-1$ (Week 1, Day 4: $p-1$ bits hold exactly these values). Multiplying by $2^e$ gives the list, with step $\epsilon2^e$. For the inequality, $s=\epsilon2^e$ and $2^e\le\lvert x\rvert<2^{e+1}$ give $\tfrac12\epsilon\lvert x\rvert<s\le\epsilon\lvert x\rvert$. $\square$

So the absolute spacing grows with the size of the number, while the relative spacing stays between $u$ and $\epsilon$ (Figure 4.9). Near $1$ the spacing is $\epsilon$. Near $10^6$, which lies between $2^{19}$ and $2^{20}$, it is $2^{19}\epsilon=2^{-33}\approx1.16\times10^{-10}$. Between $2^{53}$ and $2^{54}$ it is $2^{53}\epsilon=2$, so the integer $2^{53}+1=9007199254740993$ is not a double.

![Left: on logarithmic axes, the spacing of the doubles for x from 1 to one million, a staircase between the dashed lines epsilon times x and u times x. Right: the spacing divided by x, in units of u, a saw-tooth that jumps to 2 at each power of two and falls towards 1](../../assets/figures/w04/d5-spacing.svg)

*Figure 4.9. Left: the spacing of the doubles grows in steps, staying between $ux$ and $\epsilon x$. Right: the relative spacing lies between $u$ and $2u=\epsilon$, with a jump at every power of $2$.*

### 4. Which numbers can be stored

> **Proposition 4.30 (Fractions with a finite binary expansion).** Let $m/n$ be a fraction in lowest terms, with integers $m$ and $n\ge1$. It has a finite binary expansion if and only if $n$ is a power of $2$. In particular $\tfrac1{10}$, $\tfrac15$ and $\tfrac13$ are not floating-point numbers in any binary format.

*Proof.* A finite binary expansion with $j$ digits after the point is an integer multiple of $2^{-j}$, so the number equals $k/2^j$ for some integer $k$. If $n=2^j$, the fraction $m/n$ already has this form. Conversely, suppose $m/n=k/2^j$, so $m\,2^j=k\,n$. Every prime factor of $n$ divides $m\,2^j$ but not $m$ (the fraction is in lowest terms), so it divides $2^j$ and equals $2$. Hence $n$ is a power of $2$. $\square$

Week 1, Day 4 found the endless expansion $0.1=0.000110011\ldots_2$. A double keeps $53$ significant bits and rounds the rest, so the stored value of $0.1$ is
$$\mathrm{fl}(0.1)=\frac{3602879701896397}{2^{55}}=0.1000000000000000055511151231257827\ldots,$$
too large by about $5.55\times10^{-18}$. Every decimal you type that is not of the form $k/2^j$ is changed in this way the moment it is stored.

### 5. Rounding

> **Definition 4.31 (Rounding to nearest, ties to even).** Let $x$ be a real number whose absolute value is at most the largest floating-point number $x_{\max}$. Then $\mathrm{fl}(x)$ is the floating-point number nearest to $x$. If $x$ lies exactly halfway between two neighbouring floating-point numbers, $\mathrm{fl}(x)$ is the one whose last significand bit $b_{p-1}$ is $0$.

In the toy system, $1.3$ lies between $1.25$ and $1.5$ and is nearer $1.25$, so $\mathrm{fl}(1.3)=1.25$. The number $1.125$ is exactly halfway between $1=1.00_2$ and $1.25=1.01_2$; the tie goes to the last bit $0$, so $\mathrm{fl}(1.125)=1$. The number $1.375$ is halfway between $1.01_2$ and $1.10_2$, so $\mathrm{fl}(1.375)=1.10_2=1.5$. Ties go down as often as up, so they do not push long computations steadily in one direction. In double precision, $1+3u$ is halfway between $1+\epsilon$ (last bit $1$) and $1+2\epsilon$ (last bit $0$), so it rounds up to $1+2\epsilon$.

> **Theorem 4.32 (Relative rounding error).** Let $x$ be real with $2^{e_{\min}}\le\lvert x\rvert\le x_{\max}$. Then
>
> $$\mathrm{fl}(x)=x(1+\delta)\qquad\text{for some }\delta\text{ with }\lvert\delta\rvert\le u.$$

*Proof.* Choose $e$ with $2^e\le\lvert x\rvert<2^{e+1}$; if $\lvert x\rvert=x_{\max}$, then $x$ is a floating-point number and $\delta=0$. By Proposition 4.29 the floating-point numbers from $2^e$ upwards are $\epsilon2^e$ apart, and the next one after them is $2^{e+1}$ (when $e=e_{\max}$, $\lvert x\rvert\le x_{\max}$ lies below the last of them). So $\lvert x\rvert$ lies within half a gap of a floating-point number of the same sign: $\lvert\mathrm{fl}(x)-x\rvert\le\tfrac12\epsilon2^e=u\,2^e\le u\lvert x\rvert$. Put $\delta=(\mathrm{fl}(x)-x)/x$. $\square$

For $0.1$, $\delta\approx5.55\times10^{-17}$, about $\tfrac12u$. Arithmetic is the other source of error: the exact sum of two floating-point numbers is usually not one.

> **Definition 4.33 (Correctly rounded arithmetic).** Arithmetic is *correctly rounded* if, for floating-point numbers $a,b$ and each operation $\circ\in\{+,-,\times,\div\}$ (with $b\neq0$ for $\div$), the computed result is $\mathrm{fl}(a\circ b)$, the exact result rounded. The IEEE 754 standard requires this for the four operations and for the square root.

> **Corollary 4.34 (Standard model of floating-point arithmetic).** With correctly rounded arithmetic, if $a\circ b$ satisfies the hypothesis of Theorem 4.32, the computed result is
>
> $$\mathrm{fl}(a\circ b)=(a\circ b)(1+\delta),\qquad\lvert\delta\rvert\le u.$$

*Proof.* Apply Theorem 4.32 to the real number $a\circ b$. $\square$

Each single operation is therefore almost perfect. Large errors come from inputs that were already rounded, and from operations that magnify errors already present.

**Worked example 1 ($0.1+0.2$).** The stored inputs are $\mathrm{fl}(0.1)=3602879701896397\cdot2^{-55}$ and $\mathrm{fl}(0.2)=3602879701896397\cdot2^{-54}$, both slightly too large. Their exact sum is $10808639105689191\cdot2^{-55}$. It lies in $[\tfrac14,\tfrac12)$, where the spacing is $2^{-2}\epsilon=2^{-54}$, and its numerator is odd, so it is exactly halfway between $5404319552844595\cdot2^{-54}$ and $5404319552844596\cdot2^{-54}$. Ties to even picks the second. Meanwhile $\mathrm{fl}(0.3)=5404319552844595\cdot2^{-54}$, slightly too small. So the computed $0.1+0.2$ is $0.3000000000000000444\ldots$, one spacing ($2^{-54}\approx5.55\times10^{-17}$) above the stored $0.3$, and the test `0.1 + 0.2 == 0.3` is false. Every step obeyed Corollary 4.34; compare computed numbers with a tolerance, never with `==`.

### 6. Cancellation

Subtracting two floating-point numbers is itself nearly exact. The danger is what the subtraction does to errors the two numbers already carry.

> **Theorem 4.35 (Relative error of a difference).** Let $a\neq b$ be real numbers and let $\hat a=a(1+\delta_a)$ and $\hat b=b(1+\delta_b)$ with $\lvert\delta_a\rvert\le\eta$ and $\lvert\delta_b\rvert\le\eta$. Then
>
> $$\frac{\lvert(\hat a-\hat b)-(a-b)\rvert}{\lvert a-b\rvert}\le\eta\,\frac{\lvert a\rvert+\lvert b\rvert}{\lvert a-b\rvert}.$$
>
> If $a$ and $b$ have the same sign, equality holds for $\delta_a=\eta$ and $\delta_b=-\eta$.

*Proof.* $(\hat a-\hat b)-(a-b)=a\delta_a-b\delta_b$, and by the triangle inequality $\lvert a\delta_a-b\delta_b\rvert\le\lvert a\rvert\eta+\lvert b\rvert\eta$. Divide by $\lvert a-b\rvert$. With $\delta_a=\eta$ and $\delta_b=-\eta$ the error is $(a+b)\eta$, whose absolute value is $(\lvert a\rvert+\lvert b\rvert)\eta$ when $a$ and $b$ have the same sign. $\square$

The factor $\kappa=(\lvert a\rvert+\lvert b\rvert)/\lvert a-b\rvert$ is the amplification. For $a=3$, $b=1$ it is $2$, which is harmless. For two numbers that agree in their first $k$ significant digits it is about $2\cdot10^k$, and the difference loses about $k$ correct digits. This is **cancellation**: the leading digits cancel, and what remains is mostly earlier rounding error. Rounding the difference adds at most $u$ more (Corollary 4.34). If only $b$ carries an error, the same proof gives the factor $\lvert b\rvert/\lvert a-b\rvert$ instead.

**Worked example 2 ($1-\cos x$).** For small $x$, $\cos x\approx1-\tfrac{x^2}2$ (Day 2), so $1-\cos x\approx\tfrac{x^2}2$ is tiny. The computer rounds $\cos x$, with relative error at most $u$, and subtracts it from the exact number $1$. Only $b=\cos x$ carries an error, so the relative error of the difference is at most $u\lvert b\rvert/\lvert a-b\rvert\approx2u/x^2$. For $x=10^{-6}$ that is $2.2\times10^{-4}$: only about four digits can be trusted. The computer returns $5.000444502911705\times10^{-13}$, while the true value is $4.999999999999583\times10^{-13}$, a relative error of $8.9\times10^{-5}$, inside the bound.

**Rewriting.** The cure is to change the formula, before anything is rounded, into one that does not subtract nearly equal numbers. The identity $1-\cos x=2\sin^2\tfrac x2$ does it: $\sin\tfrac x2$ has relative error about $u$, squaring and doubling add a few more $u$, and nothing is subtracted. At $x=10^{-6}$ the rewritten form gives $4.999999999999583\times10^{-13}$, correct in every printed digit. Figure 4.10 compares the two forms over a range of $x$. The measured error of the naive form follows the prediction $2u/x^2$, and for the smallest $x$ the computed $\cos x$ is exactly $1$, so the naive form returns $0$.

![Left: one minus cos x, divided by x squared, for x from 1e-8 to 0.1; the stable form stays at one half, while the naive form is noisy for small x and drops to zero at the left. Right: the relative error of the naive form on logarithmic axes, points that follow a dashed line labelled 2u over x squared](../../assets/figures/w04/d5-cancellation.svg)

*Figure 4.10. Left: $(1-\cos x)/x^2$ computed naively and as $2\sin^2(x/2)/x^2$; the true value is close to $\tfrac12$. Right: the relative error of the naive form follows the prediction $2u/x^2$ from Theorem 4.35.*

**Worked example 3 ($\sqrt{x+1}-\sqrt x$ for large $x$).** At $x=10^{15}$ the two square roots are about $3.16\times10^7$ and agree in their first $14$ significant digits. Their computed values each have relative error at most $u$, and since $\sqrt{x+1}-\sqrt x\approx1/(2\sqrt x)$, the amplification is $\kappa\approx4x=4\times10^{15}$, so Theorem 4.35 allows a relative error up to $\kappa u\approx0.44$. The computer returns $1.862645149230957\times10^{-8}$; the true value is $1.5811388300841893\times10^{-8}$. The error is $18\%$, and not even the first digit is right. Multiply and divide by the sum:
$$\sqrt{x+1}-\sqrt x=\frac{(x+1)-x}{\sqrt{x+1}+\sqrt x}=\frac1{\sqrt{x+1}+\sqrt x}.$$
The right side adds two positive numbers and divides, with no cancellation, and it returns $1.5811388300841893\times10^{-8}$, correct to all printed digits.

The recipe: find where two nearly equal quantities are subtracted, and remove the subtraction with an exact identity (trigonometric, the conjugate, or a few Taylor terms for small $x$).

### 7. Truncation against rounding: finite differences

The derivative is the limit of $(f(x+h)-f(x))/h$ (Definition 4.1), so it is tempting to make $h$ tiny. But the numerator subtracts two nearly equal numbers.

> **Theorem 4.36 (Error of a computed forward difference).** Let $h>0$, let $f$ be twice differentiable on an open interval containing $[x,x+h]$ with $\lvert f''\rvert\le M_2$ on $[x,x+h]$, and suppose the values of $f$ at $x$ and $x+h$ are available only as numbers $\hat f(x)$ and $\hat f(x+h)$ with $\lvert\hat f(y)-f(y)\rvert\le\rho$. Then
>
> $$\Bigl\lvert\frac{\hat f(x+h)-\hat f(x)}{h}-f'(x)\Bigr\rvert\le\frac{M_2h}{2}+\frac{2\rho}{h}.$$
>
> As a function of $h$, with $M_2$ and $\rho$ held fixed, the right side is smallest at $h^*=2\sqrt{\rho/M_2}$, where it equals $2\sqrt{M_2\rho}$.

*Proof.* Split the error into two parts:
$$\Bigl(\frac{f(x+h)-f(x)}{h}-f'(x)\Bigr)+\frac{\bigl(\hat f(x+h)-f(x+h)\bigr)-\bigl(\hat f(x)-f(x)\bigr)}{h}.$$
By Theorem 4.15 with $n=1$, $f(x+h)=f(x)+f'(x)h+\tfrac12f''(c)h^2$ for some $c$ in $(x,x+h)$, so the first part equals $\tfrac12f''(c)h$ and has size at most $\tfrac12M_2h$. By the triangle inequality the second part has size at most $2\rho/h$. For the minimum, $g(h)=Ah+B/h$ with $A=\tfrac12M_2$ and $B=2\rho$ has $g'(h)=A-B/h^2$, which is negative for $h<\sqrt{B/A}$ and positive after, so $g$ is smallest at $h^*=\sqrt{B/A}=2\sqrt{\rho/M_2}$, where $g(h^*)=2\sqrt{AB}=2\sqrt{M_2\rho}$. $\square$

The first term is the **truncation error**, from cutting the Taylor series after the linear term; it falls like $h$. The second is the **rounding error**; it grows like $1/h$, because a fixed error in the numerator is divided by a shrinking $h$. If the values of $f$ are correctly rounded, $\rho\approx u\lvert f(x)\rvert$, and when $\lvert f\rvert$ and $M_2$ are of moderate size the best step and the best error are both of the order $\sqrt u$: about half the digits are lost however $h$ is chosen. Rounding $x+h$, if it is not a floating-point number, adds an error of the same order $u/h$.

**Worked example 4 ($\sin$ at $x=1$).** Here $f'(1)=\cos1$, and near $1$ both $\lvert f\rvert$ and $\lvert f''\rvert=\lvert\sin\rvert$ are about $\sin1\approx0.84$. With $\rho=u\sin1$ and $M_2=\sin1$, the best step is $h^*=2\sqrt u\approx2.1\times10^{-8}$ and the bound there is $2\sin1\,\sqrt u\approx1.8\times10^{-8}$. The measured errors of $\frac{\sin(1+h)-\sin1}{h}$ as estimates of $\cos1$ are:

| step $h$ | 1e-01 | 1e-03 | 1e-05 | 1e-07 | 1e-09 | 1e-11 | 1e-13 |
|---|---|---|---|---|---|---|---|
| error | -4.29e-02 | -4.21e-04 | -4.21e-06 | -4.18e-08 | 5.25e-08 | -1.17e-06 | -7.34e-04 |

Down to $h=10^{-5}$ each error is close to the truncation term $-\tfrac12h\sin1$ and falls by a factor $100$ when $h$ does. Beyond $h=10^{-7}$ the errors grow again and change sign irregularly: rounding has taken over. Figure 4.11 shows this V, together with the central difference $\frac{f(x+h)-f(x-h)}{2h}$, whose truncation error falls like $h^2$ (C1).

![On logarithmic axes, the errors of the forward and central difference estimates of cos 1 against the step h. Each forms a V: for large steps the error follows a line of slope 1 (forward) or 2 (central), for small steps a dashed line labelled u over h. The forward difference bottoms out near h equal to 1e-8, the central difference near 1e-5](../../assets/figures/w04/d5-fd-ucurve.svg)

*Figure 4.11. Error of the forward and central differences of $\sin$ at $x=1$. Truncation error falls with $h$ (slopes $1$ and $2$); rounding error, about $u/h$, rises as $h$ shrinks.*

### 8. Overflow and underflow

> **Proposition 4.37 (Range of a floating-point system).** In a system with precision $p$ and exponents $e_{\min}\le e\le e_{\max}$, the largest number is $x_{\max}=(2-\epsilon)\,2^{e_{\max}}$ and the smallest positive normalised number is $x_{\min}=2^{e_{\min}}$.

*Proof.* The largest significand is $(1.11\ldots1)_2=1+\tfrac12+\dots+2^{1-p}=2-2^{1-p}=2-\epsilon$ by the finite geometric sum (Week 1, Day 4); take the largest exponent. The smallest significand is $1$; take the smallest exponent. $\square$

A result larger than about $x_{\max}$ in size **overflows**: IEEE arithmetic returns `inf`, which ruins the rest of the computation. A nonzero result smaller than $x_{\min}$ **underflows**: it is stored as a *subnormal* number, with exponent $e_{\min}$ and leading bit $0$, so it has fewer significant bits and Theorem 4.32 no longer applies; below half the smallest subnormal it becomes $0$. For an increasing function such as $e^x$, the threshold comes from the inverse function.

**Worked example 5 (single and half precision).** In single precision $x_{\max}=(2-2^{-23})\,2^{127}\approx3.40\times10^{38}$, so $e^x$ overflows for $x>\ln(3.40\times10^{38})\approx88.72$: $e^{88}\approx1.65\times10^{38}$ is stored, $e^{89}\approx4.49\times10^{38}$ becomes `inf`. At the other end, $e^x$ drops below $x_{\min}=2^{-126}\approx1.18\times10^{-38}$ for $x<\ln(1.18\times10^{-38})\approx-87.34$. In half precision $x_{\max}=(2-2^{-10})\,2^{15}=65504$, so $e^x$ overflows already for $x>\ln65504\approx11.09$. Overflow can also strike an intermediate result when the final answer is moderate (E1).

### 9. Check it by computer

```python
import numpy as np
from fractions import Fraction

print(0.1 + 0.2 == 0.3, 0.1 + 0.2 - 0.3)     # one spacing apart
print(Fraction(0.1))                          # the stored value of 0.1, exactly
for t in (np.float16, np.float32):
    f = np.finfo(t)
    print(t.__name__, f.eps, f.max, f.tiny)   # epsilon, largest, smallest normalised
x = 1e-6
print(1 - np.cos(x), 2 * np.sin(x / 2) ** 2)  # naive and rewritten 1 - cos x
h = 2.0 ** -26                                # about 1.5e-8, near the best step
print((np.sin(1 + h) - np.sin(1)) / h - np.cos(1))
```

The output shows `False` and $5.55\times10^{-17}$, the fraction of Section 4, $\epsilon$, $x_{\max}$ and $x_{\min}$ for half and single precision, and the two forms of Worked example 2. The last line prints an error of about $-6.9\times10^{-9}$, below the bound of Worked example 4; the step $2^{-26}$ is a power of $2$, so $1+h$ is stored exactly.

## Today's work

<!-- plan:start -->
**Watch:** W04V8 (first 40 to 45 minutes). **Read:** W04R5 and W04R6. Practice: run each check in the Solved practice paragraph in any language.

**Task.** (a) In double precision there are $52$ stored fraction bits. State the spacing $\epsilon$ above $1$ and the unit roundoff $u$. (b) Compute $1-3(4/3-1)$ in double precision and explain why it is not $0$. (c) Compute $\sqrt{1+x^2}-1$ for $x=10^{-8}$ in double precision and compare with the exact value to first order, $x^2/2$. (d) For the forward difference $(e^{1+h}-e^1)/h$ the error at $h=10^{-4}$, $10^{-8}$, $10^{-12}$ is about $1.4\times10^{-4}$, $6.6\times10^{-9}$, and $4.3\times10^{-4}$. Explain the pattern. (e) At what $x$ does $e^x$ overflow in double precision?

**Check.** (a) $\epsilon=2^{-52}\approx2.2\times10^{-16}$ and $u=2^{-53}\approx1.1\times10^{-16}$. (b) The result is $2.22\times10^{-16}$; $4/3$ has no finite binary expansion, so the stored value is slightly off and the subtraction exposes it. (c) The computer returns $0$ (because $1+10^{-16}$ rounds to $1$), while the true value is $5\times10^{-17}$: this is cancellation. (d) At large $h$ the truncation error (about $h$) dominates; at tiny $h$ the rounding error divided by $h$ dominates; the minimum is near $h\approx\sqrt\epsilon\approx10^{-8}$. (e) $e^{709}\approx8.2\times10^{307}$ is the largest value; $e^{710}$ becomes `inf`.

**Keep:** The two error sources in (d), the cancellation example in (c), and the overflow threshold $710$.
<!-- plan:end -->

## Practice with solutions

Work each problem on paper before opening the solution.

**A1 (routine: half precision).** Half precision has $p=11$, $e_{\min}=-14$ and $e_{\max}=15$. Find $\epsilon$ and $u$, the spacing of the numbers in $[1024,2048)$ and in $[2048,4096)$, and $\mathrm{fl}(2049)$ and $\mathrm{fl}(2051)$.

<details markdown="1">

<summary>Solution</summary>

$\epsilon=2^{-10}\approx9.77\times10^{-4}$ and $u=2^{-11}\approx4.88\times10^{-4}$. By Proposition 4.29 the spacing in $[2^{10},2^{11})$ is $\epsilon\,2^{10}=1$, so every integer there is stored exactly, and in $[2^{11},2^{12})$ it is $2$. The number $2049$ is halfway between $2048=1.0000000000_2\times2^{11}$ (last bit $0$) and $2050=1.0000000001_2\times2^{11}$ (last bit $1$), so $\mathrm{fl}(2049)=2048$. The number $2051$ is halfway between $2050$ (last bit $1$) and $2052=1.0000000010_2\times2^{11}$ (last bit $0$), so $\mathrm{fl}(2051)=2052$. Check: the relative error of the first is $1/2049$, just below $u$, as Theorem 4.32 requires.

</details>

**A2 (routine: stored or not).** Which of $0.375$, $0.2$, $\tfrac5{16}$, $0.6$, $\tfrac7{24}$ are floating-point numbers in double precision? Then round $2.3$ and $6.6$ in the toy system of Section 2 and give the relative errors.

<details markdown="1">

<summary>Solution</summary>

By Proposition 4.30 look at the denominator in lowest terms: $0.375=\tfrac38$ and $\tfrac5{16}$ are stored exactly; $0.2=\tfrac15$, $0.6=\tfrac35$ and $\tfrac7{24}$ (denominator $8\cdot3$) are not. In the toy system $2.3$ lies between $2$ and $2.5$ and is nearer $2.5$, so $\mathrm{fl}(2.3)=2.5$ with $\delta=0.2/2.3=0.0870$. Next, $6.6$ lies between $6$ and $7$ and is nearer $7$, so $\mathrm{fl}(6.6)=7$ with $\delta=0.4/6.6=0.0606$. Both are below $u=\tfrac18$.

</details>

**B1 (standard: a small root).** The roots of $x^2-10^6x+1=0$ are $\tfrac12\bigl(b\pm d\bigr)$ with $b=10^6$ and $d=\sqrt{b^2-4}$. (i) Explain why the formula with the minus sign loses accuracy, and bound its relative error with Theorem 4.35. (ii) Rewrite it without cancellation. (iii) The naive formula returns $1.00000761449337\times10^{-6}$, and the small root is $1.000000000001\times10^{-6}$ to $13$ digits. Compare.

<details markdown="1">

<summary>Solution</summary>

(i) $d\approx999999.999998$ differs from $b$ by only $b-d\approx2\times10^{-6}$, a relative difference of $2\times10^{-12}$. The amplification is $\kappa=(b+d)/(b-d)\approx10^{12}$, so with relative errors up to $u$ the bound is $\kappa u\approx1.1\times10^{-4}$. (ii) Multiply and divide by $b+d$: $\tfrac12(b-d)=\dfrac{b^2-d^2}{2(b+d)}=\dfrac{2}{b+d}$, since $b^2-d^2=4$. (iii) The naive value has relative error $7.6\times10^{-6}$, inside the bound but with only five correct digits. The rewritten formula has no cancellation and returns $1.000000000001\times10^{-6}$. A second route: the product of the roots is $1$, so the small root is $1$ divided by the large one.

</details>

**C1 (stretch: the central difference).** (i) Use Theorem 4.15 with $n=2$ at $x+h$ and at $x-h$ to show $\Bigl\lvert\frac{f(x+h)-f(x-h)}{2h}-f'(x)\Bigr\rvert\le\frac{M_3h^2}{6}$ when $\lvert f'''\rvert\le M_3$ on $[x-h,x+h]$. (ii) With errors at most $\rho$ in the two values, show that the total error is at most $\frac{M_3h^2}6+\frac\rho h$, and find the best step. (iii) Evaluate it for $\sin$ at $1$ with $\rho=u\sin1$ and $M_3=\cos1$, and compare with Figure 4.11.

<details markdown="1">

<summary>Solution</summary>

(i) $f(x\pm h)=f(x)\pm f'(x)h+\tfrac12f''(x)h^2\pm\tfrac16f'''(c_\pm)h^3$. Subtracting, $f(x+h)-f(x-h)=2f'(x)h+\tfrac16\bigl(f'''(c_+)+f'''(c_-)\bigr)h^3$; divide by $2h$. The error is $\tfrac1{12}\bigl(f'''(c_+)+f'''(c_-)\bigr)h^2$, at most $\tfrac16M_3h^2$ in size. (ii) The rounding part is at most $2\rho/(2h)=\rho/h$. For $g(h)=\tfrac16M_3h^2+\rho/h$, $g'(h)=\tfrac13M_3h-\rho/h^2$ vanishes at $h^*=(3\rho/M_3)^{1/3}$, where $g$ is smallest. (iii) $h^*=(3u\sin1/\cos1)^{1/3}\approx8.0\times10^{-6}$ and the bound there is about $1.7\times10^{-11}$. Figure 4.11 shows the central-difference V bottoming out near $h=10^{-5}$ at about $10^{-11}$. The best step is of order $u^{1/3}$ and the best error of order $u^{2/3}$, three digits better than the forward difference.

</details>

**D1 (find the error).** A student argues: "$a=1.0001$ is stored with relative error at most $u$ and $b=1$ exactly, so the computed $a-b$ has relative error at most $2u$." The computer returns $9.999999999998899\times10^{-5}$ for $a-b$. Find the flaw and give a correct bound.

<details markdown="1">

<summary>Solution</summary>

Relative errors do not carry over through a subtraction; absolute errors do. The absolute error of $\mathrm{fl}(1.0001)$ is at most $1.0001\,u$, and dividing by $\lvert a-b\rvert=10^{-4}$ gives a relative error up to $1.0001\times10^4\,u\approx1.1\times10^{-12}$ (only $a$ carries an error; the subtraction itself is exact here). The actual relative error is $\lvert9.999999999998899\times10^{-5}-10^{-4}\rvert/10^{-4}\approx1.1\times10^{-13}$: inside the correct bound, and about $500$ times larger than the student's $2u\approx2.2\times10^{-16}$.

</details>

**E1 (transfer: overflow in an intermediate result).** In single precision, compute $\sqrt{x^2+y^2}$ for $x=3\times10^{20}$ and $y=4\times10^{20}$. What goes wrong, and how does dividing by $s=\max(\lvert x\rvert,\lvert y\rvert)$ first fix it?

<details markdown="1">

<summary>Solution</summary>

$x^2=9\times10^{40}$ exceeds $x_{\max}\approx3.40\times10^{38}$, so it overflows to `inf` and so does the result, although the answer $5\times10^{20}$ is far inside the range. Write $\sqrt{x^2+y^2}=s\sqrt{(x/s)^2+(y/s)^2}$ with $s=4\times10^{20}$: the squares are $0.5625$ and $1$, the square root is $1.25$, and the result is $5\times10^{20}$. After scaling the squares are at most $1$ and the result is at most $\sqrt2\,s$. The same idea, subtracting the largest input before exponentiating, keeps softmax finite in Week 6.

</details>

## Common mistakes

- **Testing floating-point results with `==`.** $0.1+0.2$ and $0.3$ differ by one spacing. Compare with a tolerance scaled to the size of the numbers.
- **Expecting relative errors to stay small through a subtraction.** Absolute errors add; the relative error is multiplied by $(\lvert a\rvert+\lvert b\rvert)/\lvert a-b\rvert$. Warning sign: a result much smaller than the numbers it was computed from.
- **Taking the step of a finite difference as small as possible.** Below about $\sqrt u$ the rounding error, of order $u/h$, grows. Check by halving $h$: if the estimate stops improving or jumps about, you are past the best step.
- **Confusing $\epsilon$ and $u$.** They differ by a factor $2$: $\epsilon$ is the spacing above $1$, $u$ the largest relative rounding error. Say which one a source means before comparing numbers.
- **Believing that a printed $0.1$ is exactly one tenth.** Printing rounds again to a few decimal digits. Proposition 4.30 decides which fractions are stored exactly.
- **Thinking overflow only matters when the answer is huge.** An intermediate result such as $x^2$ can overflow while the final answer is moderate (E1).

## Why it matters

Low-precision formats save memory and time in training and inference, but half precision has $u\approx4.9\times10^{-4}$ and overflows above $65504$, so cancellation and overflow appear far sooner than in double precision (Train, HW). Week 6 computes softmax as $e^{z_i-\max_jz_j}\big/\sum_ke^{z_k-\max_jz_j}$, which is the same function but keeps every exponential at most $1$ (Inf). Checking a gradient code against finite differences needs a step near $\sqrt u$, not the smallest possible one (Train). In a simulation clock kept in single precision, $10^6+0.01$ rounds back to $10^6$, because the spacing there is $0.0625$: the step is lost (Sim, Rob).

## Self-test

1. What are $p$, $\epsilon$ and $u$ for single precision?
2. What is the spacing of the doubles between $1024$ and $2048$?
3. Is $0.75$ a floating-point number? Is $0.7$?
4. What is the amplification factor $(\lvert a\rvert+\lvert b\rvert)/\lvert a-b\rvert$ for $a=1.001$ and $b=1$?
5. In the toy system of Section 2, what is $\mathrm{fl}(3.25)$?
6. Why does a forward difference stop improving as $h\to0$?
7. Above which $x$ does $e^x$ overflow in half precision?

<details markdown="1">

<summary>Answers</summary>

1. $p=24$, $\epsilon=2^{-23}\approx1.19\times10^{-7}$, $u=2^{-24}\approx5.96\times10^{-8}$.
2. $2^{10}\epsilon=2^{-42}\approx2.27\times10^{-13}$.
3. Yes, $0.75=\tfrac34$. No, $0.7=\tfrac7{10}$ has the factor $5$ in its denominator.
4. $2.001/0.001=2001$.
5. $3.25$ is halfway between $3=1.10_2\times2$ (last bit $0$) and $3.5=1.11_2\times2$ (last bit $1$), so $\mathrm{fl}(3.25)=3$.
6. The rounding error in the numerator is divided by $h$, so it grows like $u/h$ while the truncation error falls like $h$.
7. $x>\ln65504\approx11.09$.

</details>

## Teacher's notes

<details markdown="1">

<summary>Teacher's notes</summary>

**Emphasise.** Two messages. First, every single operation is almost exact: $\lvert\delta\rvert\le u$. Second, errors that are already present can be amplified enormously by a subtraction, by the factor of Theorem 4.35. Students who leave with "floating point is random noise" have missed the first; students who leave with "double precision gives sixteen correct digits" have missed the second.

**Board plan (about 30 minutes).** Draw Figure 4.8 by hand and round $1.3$, $1.125$ and $1.375$ on it. Derive $\epsilon=2^{1-p}$ and the bound $\lvert\delta\rvert\le u$ from the picture: half a gap, divided by the size. Then do Theorem 4.35 in two lines and Worked example 2 with the class. Finish with the V of Figure 4.11 and the sentence "truncation falls like $h$, rounding grows like $1/h$".

**Ask.** Before running anything, ask whether $0.5+0.25$ is computed exactly (yes: all three numbers have power-of-two denominators). Ask what happens to $\sqrt{x+1}-\sqrt x$ as $x$ grows, and which form a careful programmer would write. Ask where the minimum of $Ah+B/h$ lies.

**Spot the misconception.** A student who adds relative errors in a subtraction (D1) has not seen that the denominator $\lvert a-b\rvert$ can be tiny; ask them for the absolute error first and only then to divide by $\lvert a-b\rvert$. A student who picks $h=10^{-15}$ "for accuracy" should plot the V.

**If time is short.** Do Sections 2, 5 and 6 carefully, show Figure 4.11 for Section 7 without the proof, and set Section 8 and E1 as reading. Do A1, B1 and D1 in class.

</details>

## Go further

- Show that if $x$ and $y$ are floating-point numbers with $\tfrac y2\le x\le2y$, then $x-y$ is a floating-point number, so the subtraction in a cancellation is exact and all the damage comes from earlier rounding. Test it on the toy system.
- Show that the computed sum of $n$ positive floating-point numbers, added from left to right, has relative error at most about $(n-1)u$ when $nu$ is small. Which order of addition makes the bound smallest?
- Read the cancellation part of resource W04R8, and the IEEE slides W04R7, which use $u=2^{-53}$ under the name "machine epsilon".
