# Day 6: Foundations Checkpoint

**Purpose.** To find out, on paper and without notes, whether you can use the week's tools: inverses and logarithms, sets and counting, sums and binary numbers, and complex numbers. The result tells you what to repair before Week 2, and it is the last time the basics can be fixed cheaply.

**Rules.** Closed notes and no calculator for parts (a) to (d); the numbers are chosen to work by hand. Write every step, because the marks reward method as well as answers. Work for about 60 minutes, then mark yourself with the scheme below using a different colour. The one-page summary below is for use *after* the attempt, and for the cards you keep.

**You need.** Days 1 to 5 of this week. Week 1 is the entry week, so the bridge problem and the cumulative review draw on school algebra, functions and geometry rather than on an earlier week.

## The week on one page

**Functions and inverses.** A function $f$ gives each input one output. It has an inverse only if it is one-to-one. To find $f^{-1}$, write $y=f(x)$ and solve for $x$; check both $f^{-1}(f(x))=x$ and $f(f^{-1}(y))=y$. The graph of $f^{-1}$ is the mirror image of the graph of $f$ in the line $y=x$. The symbol $f^{-1}(y)$ does not mean $1/f(y)$.

**Exponents and logarithms.** The laws are $b^{x+y}=b^xb^y$ and $(b^x)^y=b^{xy}$. The logarithm is the inverse of the exponential: $\log_bx=y\Leftrightarrow b^y=x$, defined for $x>0$. The laws are $\log_b(xy)=\log_bx+\log_by$, $\log_b(x/y)=\log_bx-\log_by$, $\log_b(x^k)=k\log_bx$, and change of base $\log_bx=\ln x/\ln b$. The logarithm of a sum has no simple rule. A product of many probabilities is handled as a sum of logarithms, which preserves order and does not underflow.

**Trigonometry.** Radians: $\pi\text{ rad}=180^\circ$ and $s=r\theta$. The point at angle $\theta$ on the unit circle is $(\cos\theta,\sin\theta)$, and on a circle of radius $r$ it is $(r\cos\theta,r\sin\theta)$. Remember $\cos^2\theta+\sin^2\theta=1$ and $\tan\theta=\sin\theta/\cos\theta$. Special angles come from the $45^\circ$ right triangle and half an equilateral triangle; other angles come from a reference angle and the signs of the quadrant. Solutions of $\sin x=c$ come in pairs $x_0$ and $\pi-x_0$, of $\cos x=c$ in pairs $x_0$ and $2\pi-x_0$, of $\tan x=c$ in pairs $x_0$ and $x_0+\pi$.

**Sets and logic.** Union, intersection, difference and complement inside a universe; $\lvert A\cup B\rvert=\lvert A\rvert+\lvert B\rvert-\lvert A\cap B\rvert$. De Morgan: $(A\cup B)^c=A^c\cap B^c$ and $(A\cap B)^c=A^c\cup B^c$. The implication $P\Rightarrow Q$ is false only when $P$ is true and $Q$ is false; it equals its contrapositive, not its converse. Negation: $\neg\forall x\,P\equiv\exists x\,\neg P$ and $\neg\exists x\,P\equiv\forall x\,\neg P$. A set with $n$ elements has $2^n$ subsets.

**Sums, products and number systems.** $\sum_{i=1}^{n}i=\frac{n(n+1)}2$. The geometric sum $\sum_{n=0}^{N-1}r^n=\frac{r^N-1}{r-1}$ has $N$ terms, and for $\lvert r\rvert<1$ the infinite series equals $\frac1{1-r}$. A number in base $b$ is $\sum d_ib^i$. Binary converts to decimal by adding place values, and decimal to binary by repeated division by $2$ with the remainders read backwards; $k$ bits hold $2^k$ values, from $0$ to $2^k-1$. Scientific notation is $m\times10^k$, and $\log_{10}$ gives $k$ plus the logarithm of $m$.

**Complex numbers.** $z=a+bi$ with $i^2=-1$; $\bar z=a-bi$; $z\bar z=\lvert z\rvert^2$; divide by multiplying with the conjugate. Polar form $z=re^{i\theta}$ with $r=\lvert z\rvert$ and $\theta=\arg z$, found with a reference angle in the right quadrant. Euler: $e^{i\theta}=\cos\theta+i\sin\theta$. Multiply moduli and add angles; $z^n=r^ne^{in\theta}$. Multiplication by $e^{i\theta}$ rotates the plane by $\theta$. The equation $z^n=w$ has $n$ roots, equally spaced on a circle, and the $n$ roots of $1$ sum to $0$.

## Today's work

<!-- plan:start -->
Closed notes. No new video. Repair path: if (a) fails, redo Day 1; (b), Day 3; (c), Day 4; (d), Day 5; then retry a different problem of the same type.

**Task.** (a) Find the inverse of $f(x)=3x-6$ and evaluate $\ln(e^2\cdot e^3)$. (b) For $A=\{1,2,3\}$ and $B=\{2,3,4,5\}$ find $A\cap B$, $A\cup B$, and $|A\cup B|$. (c) Compute $\sum_{i=1}^{10}i$ and convert $11010_2$ to decimal. (d) Compute $(1-i)^2$ and $|5-12i|$.

**Check.** (a) $f^{-1}(y)=\frac{y+6}{3}$; $5$. (b) $\{2,3\}$, $\{1,2,3,4,5\}$, $5$. (c) $55$; $26$. (d) $-2i$ and $13$.

**Keep:** Corrected answers, with the failed step named.

---
<!-- plan:end -->


## Marking scheme and worked solutions

The checkpoint has four parts, each worth $5$ marks, $20$ in all. Mark method first, then the answer. A part with a correct answer and no working earns at most $2$ of its $5$ marks.

<details markdown="1">
<summary>(a) Inverse and logarithm: worked solution (5 marks)</summary>

*Inverse (3 marks).* From $y=3x-6$: $3x=y+6$, so $f^{-1}(y)=\dfrac{y+6}3$ (2 marks). Check: $f^{-1}(f(x))=\dfrac{3x-6+6}3=x$ (1 mark; also acceptable: $f(f^{-1}(y))=3\cdot\frac{y+6}3-6=y$).

*Logarithm (2 marks).* $\ln(e^2\cdot e^3)=\ln e^5=5$, or by the product law $\ln e^2+\ln e^3=2+3=5$. One mark for a correct method, one for the answer.

Common slips: writing $f^{-1}(y)=\frac1{3y-6}$ (the reciprocal), and splitting $\ln(e^2\cdot e^3)$ as $\ln e^2\cdot\ln e^3=6$.

</details>

<details markdown="1">
<summary>(b) Sets: worked solution (5 marks)</summary>

With $A=\{1,2,3\}$ and $B=\{2,3,4,5\}$: $A\cap B=\{2,3\}$ (1 mark), $A\cup B=\{1,2,3,4,5\}$ (2 marks, with one lost for a missing or repeated element), and $\lvert A\cup B\rvert=5$ (1 mark). The last mark is for a check or a method: $\lvert A\cup B\rvert=3+4-2=5$.

Common slips: counting $2$ and $3$ twice in the union (giving $7$), and reporting $\lvert A\cup B\rvert$ as the set instead of its size.

</details>

<details markdown="1">
<summary>(c) Sum and binary: worked solution (5 marks)</summary>

*Sum (2 marks).* $\sum_{i=1}^{10}i=\dfrac{10\cdot11}2=55$. One mark for the formula or the pairing $(1+10)+(2+9)+\dots$, one for the value.

*Binary (3 marks).* $11010_2=1\cdot16+1\cdot8+0\cdot4+1\cdot2+0\cdot1=26$. One mark for the place values $16,8,4,2,1$, one for choosing the correct bits, one for the sum.

Common slips: reading the place values from the wrong end (which gives $11$), and using $\frac{n(n-1)}2$ for the sum (which gives $45$).

</details>

<details markdown="1">
<summary>(d) Complex numbers: worked solution (5 marks)</summary>

*Square (3 marks).* $(1-i)^2=1-2i+i^2=1-2i-1=-2i$. One mark for expanding, one for using $i^2=-1$, one for the result. (Polar check: $1-i=\sqrt2e^{-i\pi/4}$, so the square is $2e^{-i\pi/2}=-2i$.)

*Modulus (2 marks).* $\lvert5-12i\rvert=\sqrt{25+144}=\sqrt{169}=13$. One mark for the formula $\sqrt{a^2+b^2}$, one for the value.

Common slips: forgetting the middle term of $(1-i)^2$, and writing $\lvert5-12i\rvert=5-12$ or $5+12$.

</details>

**Thresholds.** $16$ to $20$: secure, go on to Week 2. $12$ to $15$: go on, and do the repair path for any part below $4$ during Week 2. Below $12$, or any part below $3$: repair first, then retry a different problem of the same type (see the repair paths).

## Repair paths

| Part | Day to redo | What to review |
|---|---|---|
| (a) inverse and logarithm | Day 1 | Solve for $x$ and check both compositions; the product law $\ln(ab)=\ln a+\ln b$ and its proof; do A1, B1 and D1 again |
| (b) sets and counting | Day 3 | The four operations on a Venn diagram; inclusion and exclusion; do A1 and B1 again |
| (c) sums and binary | Day 4 | The pairing proof for $\sum i$; place values $1,2,4,8,16,\dots$; repeated division; do A1, A2 and D1 again |
| (d) complex numbers | Day 5 | Expanding with $i^2=-1$; modulus $\sqrt{a^2+b^2}$; polar form and the product rule; do A1, A2 and D1 again |

After the repair, write a fresh problem of the same type for yourself (change the numbers), solve it, and have it checked.

## Bridge problem

Week 1 is the entry week, so this problem links the week's tools to school algebra. It needs the quadratic formula (school), and then Days 1, 2, 4 and 5 together.

Consider the equation $z^2-2\sqrt3\,z+4=0$.

(a) Solve it with the quadratic formula. (b) Write both roots in the form $re^{i\theta}$. (c) Find the smallest positive integer $n$ for which $z^n$ is real and positive for both roots, and give its value. (d) Give $\ln\lvert z^{n}\rvert$ for that $n$.

<details markdown="1">
<summary>Solution</summary>

(a) The discriminant is $(2\sqrt3)^2-4\cdot4=12-16=-4$, so $z=\dfrac{2\sqrt3\pm2i}2=\sqrt3\pm i$. Check with the sum and product of the roots: the sum is $2\sqrt3$ and the product is $3+1=4$, matching $-b/a$ and $c/a$.

(b) $r=\sqrt{3+1}=2$. The point $\sqrt3+i$ is in the first quadrant with reference angle $\arctan\frac1{\sqrt3}=\frac\pi6$, so the roots are $2e^{i\pi/6}$ and $2e^{-i\pi/6}$ (conjugates).

(c) $z^n=2^ne^{\pm in\pi/6}$. This is real and positive when the angle $\frac{n\pi}6$ is a multiple of $2\pi$, that is, when $n$ is a multiple of $12$. The smallest is $n=12$, and $z^{12}=2^{12}e^{\pm2\pi i}=4096$ for both roots. As a check, $z^6=2^6e^{\pm i\pi}=-64$, so $z^{12}=(-64)^2=4096$.

(d) $\lvert z^{12}\rvert=4096$ and $\ln4096=12\ln2\approx8.3178$.

</details>

## Cumulative review

These questions use school-level prerequisites (algebra, functions, geometry) that the week assumes. Try them before opening the solutions.

**R1.** Solve $2x^2-7x+3=0$.

<details markdown="1">
<summary>Solution</summary>

Factor: $2x^2-7x+3=(2x-1)(x-3)$, since $(2x-1)(x-3)=2x^2-6x-x+3$. So $x=\frac12$ or $x=3$. By the quadratic formula the discriminant is $49-24=25$ and $x=\frac{7\pm5}4$, the same two values.

</details>

**R2.** Find the distance between $(1,2)$ and $(4,6)$, and the midpoint of the segment joining them.

<details markdown="1">
<summary>Solution</summary>

The differences are $3$ and $4$, so by Pythagoras the distance is $\sqrt{9+16}=5$. The midpoint averages the coordinates: $\left(\frac{1+4}2,\frac{2+6}2\right)=\left(\frac52,4\right)$.

</details>

**R3.** Find the equation of the line through $(1,2)$ and $(3,8)$.

<details markdown="1">
<summary>Solution</summary>

The slope is $\frac{8-2}{3-1}=3$. Using the point $(1,2)$: $y-2=3(x-1)$, so $y=3x-1$. Check with $(3,8)$: $3\cdot3-1=8$.

</details>

**R4.** Simplify $\dfrac{(2x^3)^2}{8x^4}$.

<details markdown="1">
<summary>Solution</summary>

$(2x^3)^2=4x^6$, so the fraction is $\dfrac{4x^6}{8x^4}=\dfrac{x^2}2$. Check at $x=2$: the original is $\frac{(16)^2}{128}=2$ and $\frac{x^2}2=2$.

</details>

**R5.** Let $f(x)=x^2+1$ and $g(x)=2x-3$. Find $f(g(x))$ and $g(f(x))$, and evaluate $f(g(2))$.

<details markdown="1">
<summary>Solution</summary>

$f(g(x))=(2x-3)^2+1=4x^2-12x+10$ and $g(f(x))=2(x^2+1)-3=2x^2-1$. The two differ: composition is not commutative. Then $g(2)=1$ and $f(1)=2$, and $4\cdot4-24+10=2$ agrees.

</details>

**R6.** A right triangle has hypotenuse $13$ and one leg $5$. Find the other leg and the sine and cosine of the angle opposite the leg of length $5$.

<details markdown="1">
<summary>Solution</summary>

The other leg is $\sqrt{169-25}=\sqrt{144}=12$. The sine of the angle opposite the leg $5$ is $\frac5{13}$ and the cosine is $\frac{12}{13}$. Check: $\frac{25}{169}+\frac{144}{169}=1$.

</details>

## Reflection

1. Which step of which part cost you the most time, and what would have made it quicker?
2. Pick the idea of the week that you could not yet explain to a classmate in two minutes. What is the one example that would make it clear?
3. Name one place in a later week (a sum of logarithms, a binary number, a rotation) where you expect to need this week, and write down the tool you will use.

## Teacher's notes

<details markdown="1">
<summary>Teacher's notes</summary>

**Purpose of the day.** This is a diagnostic as much as a test. The four parts map one to one onto Days 1, 3, 4 and 5, so a low part points directly at a day. Day 2 (trigonometry) is tested indirectly through the bridge problem and through Day 5 (a student with a wrong argument for $1-i$ usually has a Day 2 reference-angle problem).

**Running it.** Closed notes, about an hour, no calculators. Collect the papers before students see the one-page summary, then hand it out for self-marking. Marking uses the scheme above: method marks are worth more than the final number. For a part with an answer but no working, give at most $2$ of $5$.

**Marking tips.** Accept any correct form of the same answer, for example $\frac{y+6}3$ or $\frac y3+2$. In (b) accept $\{2,3\}$ in either order. For (d), $-2i$ and $0-2i$ are the same number.

**Watch for.** The reciprocal instead of the inverse in (a), a double count in (b), the place values read backwards in (c), and a missing middle term in (d). These are the four slips the common-mistakes lists of Days 1, 3, 4 and 5 describe.

**If a student fails a part.** Use the repair table, set a different problem of the same type within two days, and record the corrected answer with the failed step named, as the Keep line asks.

**If time is short.** Mark only parts (a) to (d); set the bridge problem and the cumulative review as homework. The bridge problem is the best single check that the week fits together.

</details>
