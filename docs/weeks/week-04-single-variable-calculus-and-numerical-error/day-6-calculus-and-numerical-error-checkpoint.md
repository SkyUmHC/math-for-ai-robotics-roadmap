# Day 6: Calculus and Numerical Error Checkpoint

**Purpose.** Show, on paper and without notes, that you can estimate a value with a tangent line, apply the trapezoid rule and give its error, bound the remainder of a Taylor polynomial, and say what a double-precision computer does with a sum it cannot hold. These ideas return in Week 5 (Taylor approximation in several variables), Week 6 (a softmax that does not overflow) and Week 7 (Euler's method and its step size), so a gap found today is cheapest to repair today.

**Rules.** Closed notes and no new video. Work the four parts of the Task in about 75 minutes, then mark yourself against the scheme below (or have a teacher do it) in about 15 minutes. Write each formula before you put numbers into it, and show every step. A calculator may do the arithmetic once the set-up is on paper, but part (d) is answered by reasoning, not by typing it into a computer. The bridge problem and the cumulative review are done afterwards, with notes allowed.

**You need.** Everything from Days 1 to 5 of this week. For the bridge problem and the review: Week 1 (logarithms, binary place values, geometric series, complex numbers and Euler's formula), Week 2 (elimination) and Week 3 (least squares and conditioning).

## The week on one page

Copy this onto a card.

**Linear and quadratic approximation.** With the step $h=x-a$: $f(a+h)\approx f(a)+f'(a)\,h$, and with curvature $f(a+h)\approx f(a)+f'(a)\,h+\tfrac12f''(a)\,h^2$. The tangent line is the only line whose error vanishes faster than $h$. The two errors behave like $\tfrac12f''(a)h^2$ and $\tfrac16f'''(a)h^3$. If $f''>0$ near $a$, the graph lies above its tangent. Chain rule: $(f\circ g)'(x)=f'(g(x))\,g'(x)$, so gains multiply.

**Taylor polynomials.** $T_n(x)=\sum_{k=0}^{n}\dfrac{f^{(k)}(a)}{k!}(x-a)^k$. For every $x$: $e^x=\sum x^k/k!$, $\sin x=x-\dfrac{x^3}{3!}+\dfrac{x^5}{5!}-\cdots$, $\cos x=1-\dfrac{x^2}{2!}+\dfrac{x^4}{4!}-\cdots$ and $e^{ix}=\cos x+i\sin x$. The series $\ln(1+x)=x-\dfrac{x^2}2+\dfrac{x^3}3-\cdots$ is different: it diverges for $\lvert x\rvert>1$.

**Remainder.** $R_n(x)=f(x)-T_n(x)=\dfrac{f^{(n+1)}(c)}{(n+1)!}(x-a)^{n+1}$ for some $c$ between $a$ and $x$. Bound: $\lvert R_n(x)\rvert\le\dfrac{M\lvert x-a\rvert^{n+1}}{(n+1)!}$, where $M$ bounds $\lvert f^{(n+1)}\rvert$ on the whole interval. For an alternating series with shrinking terms the error is at most the first omitted term.

**Quadrature.** $h=(b-a)/n$. Trapezoid: $h\bigl(\tfrac12f_0+f_1+\cdots+f_{n-1}+\tfrac12f_n\bigr)$, with $I-T_n=-\dfrac{(b-a)h^2}{12}f''(c)$. Midpoint: $I-M_n=\dfrac{(b-a)h^2}{24}f''(c)$. Left rectangles: error of order $h$. Simpson ($n$ even): $\dfrac h3\bigl(f_0+4f_1+2f_2+\cdots+4f_{n-1}+f_n\bigr)$, with $I-S_n=-\dfrac{(b-a)h^4}{180}f^{(4)}(c)$, exact for cubics. Order from two runs: $E(h)/E(h/2)\to2^p$.

**Floating point.** Numbers $\pm(1.b_1\ldots b_{p-1})_2\times2^e$. In double precision $p=53$, $\epsilon=2^{-52}$ (the spacing above $1$) and $u=2^{-53}$. The spacing in $[2^e,2^{e+1})$ is $\epsilon\,2^e$. Round to nearest, ties to even: $\mathrm{fl}(x)=x(1+\delta)$ with $\lvert\delta\rvert\le u$, and the same holds for each of $+,-,\times,\div$. A subtraction can multiply earlier errors by $(\lvert a\rvert+\lvert b\rvert)/\lvert a-b\rvert$, so rewrite the formula. A forward difference has error at most $\dfrac{M_2h}2+\dfrac{2\rho}h$, and its best step is about $10^{-8}$ for functions of moderate size. In double precision $e^x$ overflows near $x=710$.

**The best step, said carefully.** The Day 5 plan writes $\sqrt\epsilon\approx1.5\times10^{-8}$ and the Day 5 notes write "of the order $\sqrt u$", with $\sqrt u\approx1.1\times10^{-8}$. The two differ only by the factor $\sqrt2$, and both mean "about $10^{-8}$". The exact minimiser of the bound is $2\sqrt{\rho/M_2}$, which depends on the function.

**How the pieces connect.** Every day asks one question: how large is the error, and where does it come from? Day 1 builds the first terms of an approximation, Day 2 all of them, and Day 3 bounds what is left out. Day 4 applies the same idea to an area and reads the power of $h$ from two runs. Day 5 adds the second source of error, rounding, which neither more terms nor a smaller step can remove.

## Today's work

<!-- plan:start -->
Closed notes. No new video. Repair path: if (a) fails, redo Day 1; (b), Day 4; (c), Day 3; (d), Day 5; then retry a different problem of the same type.

**Task.** (a) Estimate $\sqrt{9.3}$ with the linear approximation at $9$. (b) Apply the trapezoid rule with $n=2$ to $\int_0^2x^2\,dx$ and give the error. (c) Bound the error of the degree-$3$ Taylor polynomial of $e^x$ on $[0,0.5]$, using $M=e^{0.5}$. (d) Does $1+2^{-53}$ equal $1$ in double precision?

**Check.** (a) $3+0.3/6=3.05$ (true $3.04959$). (b) $T_2=3$; the exact value is $\tfrac83$, so the error is $\tfrac13$. (c) $e^{0.5}(0.5)^4/24\approx0.0043$. (d) Yes: $2^{-53}$ is half the spacing, and ties round to even, giving $1$.

**Keep:** Corrected answers, with the failed step named.

---
<!-- plan:end -->

## Marking scheme and worked solutions

The Task is worth $20$ marks. A part is **secure** if you earn at least three quarters of its marks. A final answer without working earns at most half of a part.

| Part | Marks | Where the marks are |
|---|---|---|
| (a) linear approximation | 4 | $f(9)$ and $f'(9)$ (2), the step and the estimate (1), a check: the direction of the error or squaring the answer (1) |
| (b) trapezoid rule | 6 | $h$ and the three values (1), the weights $\tfrac12,1,\tfrac12$ (2), $T_2$ (1), the exact integral (1), the error, with its sign or a reason for it (1) |
| (c) remainder bound | 6 | the bound with $n+1=4$ in derivative, power and factorial (2), why $M=e^{0.5}$ is valid (1), the number (2), what it guarantees (1) |
| (d) rounding | 4 | the spacing above $1$ (1), $1+2^{-53}$ is halfway (1), ties to even and the last bit (1), the conclusion (1) |

<details markdown="1">

<summary>Worked solution (a)</summary>

Take $f(x)=\sqrt x$ and $a=9$. Then $f(9)=3$ and $f'(x)=\dfrac1{2\sqrt x}$, so $f'(9)=\tfrac16$. The step is $h=9.3-9=0.3$, and by Definition 4.2

$$\sqrt{9.3}\approx3+\tfrac16(0.3)=3.05.$$

Check: $3.05^2=9.3025>9.3$, so the estimate is a little too large. It has to be: $f''<0$, so the graph lies below its tangent (Proposition 4.5(iii)). The true value is $3.049590$, and the error (true minus estimate) is $-4.1\times10^{-4}$. Not asked, but a good check of Day 1: $f''(9)=-\tfrac1{108}$, the curvature term is $-4.2\times10^{-4}$, and the quadratic estimate $3.049583$ is within $7\times10^{-6}$ of the true value.

</details>

<details markdown="1">

<summary>Worked solution (b)</summary>

Here $h=(2-0)/2=1$, and the nodes $0,1,2$ carry the values $0,1,4$. So

$$T_2=1\cdot\Bigl(\tfrac12\cdot0+1+\tfrac12\cdot4\Bigr)=3.$$

The exact value is $\int_0^2x^2\,dx=\tfrac83$, so $I-T_2=-\tfrac13$. The error has size $\tfrac13$ and the rule is too high, because $x^2$ is convex and the chords lie above the graph. Check with Theorem 4.23: $f''=2$ everywhere, so $I-T_2=-\dfrac{(b-a)h^2}{12}\cdot2=-\dfrac{2\cdot1\cdot2}{12}=-\tfrac13$.

</details>

<details markdown="1">

<summary>Worked solution (c)</summary>

The degree is $n=3$, so the bound uses the fourth derivative. Here $f^{(4)}(t)=e^t$ is increasing, so on $[0,0.5]$ its largest value is $e^{0.5}\approx1.6487$, and this is a valid $M$. By Corollary 4.16, for every $x\in[0,0.5]$,

$$\lvert R_3(x)\rvert\le\frac{e^{0.5}\,x^4}{4!}\le\frac{e^{0.5}(0.5)^4}{24}=\frac{1.6487\times0.0625}{24}\approx0.0043.$$

So the cubic $1+x+\tfrac{x^2}2+\tfrac{x^3}6$ differs from $e^x$ by at most about $0.0043$ anywhere on the interval. Check at the worst point: the cubic gives $1.645833$ at $x=0.5$ and $e^{0.5}=1.648721$, so the actual error is $0.0029$, inside the bound. Taking $M$ at the base point, $M=1$, would give $0.5^4/24=0.0026$, which is smaller than the actual error and therefore not a bound at all.

</details>

<details markdown="1">

<summary>Worked solution (d)</summary>

Yes. The doubles just above $1$ are $\epsilon=2^{-52}$ apart (Definition 4.28), so $1+2^{-53}$ lies exactly halfway between $1$ and $1+2^{-52}$. Rounding to nearest with ties to even (Definition 4.31) takes the neighbour whose last significand bit is $0$. That is $1=(1.00\ldots00)_2$, not $1+2^{-52}=(1.00\ldots01)_2$. Addition is correctly rounded (Definition 4.33), so the computer returns $1$. As real numbers the two are of course different.

The case on the other side is not a tie: $1-2^{-53}$ lies below $1$, where the spacing is $2^{-53}$, so it is stored exactly and differs from $1$.

</details>

## Repair paths

| Part | Day to redo | What to review |
|---|---|---|
| (a) linear approximation | Day 1 | The step $h=x-a$, the value and slope taken at $a$, and the sign of $f''$ as a check on the direction of the error |
| (b) trapezoid rule | Day 4 | $h=(b-a)/n$, the end weights $\tfrac12$, the check with $f=1$, and the error formula with $f''$ |
| (c) remainder bound | Day 3 (and Day 2 if the polynomial was wrong) | $n+1$ in all three places, $M$ over the whole interval, and the factorials of the series |
| (d) rounding | Day 5 | $\epsilon$ against $u$, spacing on each side of a power of $2$, ties to even |

After the repair, retry a different problem of the same type, for example another square root near a perfect square in (a) or $1+3\cdot2^{-53}$ in (d), and mark it the same way.

## Bridge problem

This problem needs earlier weeks. Notes are allowed.

Let $q(x)$ be the sum of the terms of degrees $0$ to $4$ of the exponential series, evaluated at $ix$.

(i) Use the powers of $i$ (Week 1, Day 5) to write the real and imaginary parts of $q(x)$. Evaluate them at $x=0.6$ and find the modulus of $q(0.6)$. Why should you expect it to be close to $1$?

(ii) Bound the distance $\lvert q(0.6)-e^{0.6i}\rvert$ by bounding the error of each part, and compare with the actual distance.

(iii) A machine stores $x=0.6$ in half precision ($p=11$). Write $0.6$ in binary (Week 1, Day 4), round it, and find the relative error $\delta$. Use a linear approximation to estimate how far this moves $e^{ix}$. Which is larger, this error or the truncation error of (ii)?

(iv) Use natural logarithms (Week 1, Day 1) to find the smallest precision $p$ for which $u=2^{-p}$ is below your bound in (ii).

<details markdown="1">

<summary>Solution</summary>

(i) Since $(ix)^2=-x^2$, $(ix)^3=-ix^3$ and $(ix)^4=x^4$,

$$q(x)=\Bigl(1-\frac{x^2}2+\frac{x^4}{24}\Bigr)+i\Bigl(x-\frac{x^3}6\Bigr).$$

At $x=0.6$ this is $q=0.8254+0.564\,i$, and $\lvert q\rvert=\sqrt{0.8254^2+0.564^2}=0.999691$. The full series equals $\cos x+i\sin x$ (Corollary 4.19), which has modulus $1$ (Week 1, Day 5), so a truncation should lie close to the unit circle.

(ii) The real part is the degree-$4$ polynomial of the cosine, which equals the degree-$5$ one, so its error is at most $0.6^6/6!=6.48\times10^{-5}$ (Corollary 4.16 with $M=1$). The imaginary part is the degree-$3$ polynomial of the sine, which equals the degree-$4$ one, so its error is at most $0.6^5/5!=6.48\times10^{-4}$. Hence

$$\lvert q(0.6)-e^{0.6i}\rvert\le\sqrt{(6.48\times10^{-5})^2+(6.48\times10^{-4})^2}\approx6.51\times10^{-4}.$$

With $\cos0.6=0.825336$ and $\sin0.6=0.564642$ the errors of the two parts have sizes $6.4\times10^{-5}$ and $6.4\times10^{-4}$, and the actual distance is $6.46\times10^{-4}$: inside the bound and close to it.

(iii) $0.6=\tfrac35=0.100110011001\ldots_2$, with the block $1001$ repeating, so in normalised form it is $1.001100110011\ldots_2\times2^{-1}$. Keep ten bits after the point, $1.0011001100_2$. The discarded tail $1100\ldots$ is more than half of the last place, so round up to $1.0011001101_2\times2^{-1}=\tfrac{1229}{2048}=0.60009765625$. The absolute error is $d=\tfrac1{10240}\approx9.8\times10^{-5}$ and $\delta=\tfrac1{6144}\approx1.6\times10^{-4}$, below $u=2^{-11}\approx4.9\times10^{-4}$ (Theorem 4.32).

Moving $x$ by $d$ moves $\cos x$ by about $-d\sin x$ and $\sin x$ by about $d\cos x$ (Definition 4.2), so $e^{ix}$ moves a distance of about $\sqrt{d^2\sin^2x+d^2\cos^2x}=\lvert d\rvert\approx9.8\times10^{-5}$. The truncation error $6.5\times10^{-4}$ is about $6.6$ times larger: here one more term would help, and more bits for $x$ would hardly matter.

(iv) $2^{-p}<6.51\times10^{-4}$ means $p>\dfrac{\ln\bigl(1/(6.51\times10^{-4})\bigr)}{\ln2}=10.6$, so $p=11$: the unit roundoff of half precision, $4.9\times10^{-4}$, is just below this truncation bound. In double precision $u$ is more than $10^{12}$ times smaller than the bound, so rounding is invisible beside the truncation.

</details>

## Cumulative review

Questions from Weeks 1 to 3. Work them with notes if you need to.

**R1 (Week 1, Day 4: Sums, Products, Geometric Series, and Number Bases).** Use a geometric series to write the repeating binary fraction $0.010101\ldots_2$ as an ordinary fraction. Is it a floating-point number?

<details markdown="1">

<summary>Solution</summary>

The digits $1$ are in places $2,4,6,\ldots$, so the number is $\sum_{k=1}^{\infty}4^{-k}=\dfrac{1/4}{1-1/4}=\tfrac13$. The denominator $3$ is not a power of $2$, so there is no finite binary expansion and $\tfrac13$ is not a floating-point number (Proposition 4.30).

</details>

**R2 (Week 1, Day 5: Complex Numbers).** Compute $(1+i)^{10}$ using polar form.

<details markdown="1">

<summary>Solution</summary>

$1+i=\sqrt2\,e^{i\pi/4}$, so $(1+i)^{10}=2^5e^{10i\pi/4}=32\,e^{i\pi/2}=32i$, because the angle $\tfrac{5\pi}2$ is $\tfrac\pi2$ plus one full turn.

</details>

**R3 (Week 1, Day 1: Functions, Inverses, Exponentials, and Logarithms).** You start with $h=1$ and halve it repeatedly. After how many halvings is $h<10^{-8}$ for the first time?

<details markdown="1">

<summary>Solution</summary>

$2^{-n}<10^{-8}$ means $n>\dfrac{8\ln10}{\ln2}=26.58$, so $n=27$, and then $h=2^{-27}\approx7.5\times10^{-9}$.

</details>

**R4 (Week 2, Day 3: Gaussian Elimination and Pivots).** Find the polynomial $g(x)=c_0+c_1x+c_2x^2$ with $g(-1)=1$, $g(0)=2$ and $g(1)=7$ by elimination. Integrate it over $[-1,1]$ and compare with Simpson's rule.

<details markdown="1">

<summary>Solution</summary>

The equations are $c_0-c_1+c_2=1$, $c_0=2$ and $c_0+c_1+c_2=7$. Subtracting the first from the third gives $2c_1=6$, so $c_1=3$, and then $c_2=7-2-3=2$. So $g(x)=2+3x+2x^2$ and $\int_{-1}^{1}g=4+\tfrac43=\tfrac{16}3$. Simpson's rule with $h=1$ gives $\tfrac13(1+4\cdot2+7)=\tfrac{16}3$, the same, as Proposition 4.22(i) says it must.

</details>

**R5 (Week 3, Day 2: Least Squares as Projection).** Fit $y=C+Dt$ by least squares to the values of $e^t$ at $t=-1,0,1$. Compare its sum of squared errors at these points with that of the tangent line $1+t$ of Day 1.

<details markdown="1">

<summary>Solution</summary>

The $t$ values sum to $0$, so $A^\top A=\operatorname{diag}(3,2)$ and $A^\top y=\bigl(e^{-1}+1+e,\;e-e^{-1}\bigr)^\top$. Hence $C=\tfrac13(e^{-1}+1+e)=1.362$ and $D=\tfrac12(e-e^{-1})=1.175$. The residuals are $(0.181,\,-0.362,\,0.181)^\top$, which sum to zero as they should, with sum of squares $0.197$. The tangent line has errors $0.368$, $0$ and $0.718$, with sum of squares $0.651$. Least squares wins over the three points, as it must; the tangent line wins at and very near $t=0$, where its error is zero. Which approximation is "best" depends on what you measure.

</details>

**R6 (Week 3, Day 5: The SVD, Low-Rank Approximation, and Conditioning).** A linear system with condition number $\kappa=10^4$ is solved in single precision ($p=24$). About how many bits of accuracy can be lost, and how many remain?

<details markdown="1">

<summary>Solution</summary>

About $\log_2\kappa=4\log_210\approx13.3$ bits can be lost, so about $24-13.3\approx10.7$ remain, which is some three decimal digits. Cancellation (Theorem 4.35) and ill-conditioning carry the same warning: an error that is already present gets multiplied.

</details>

## Reflection

Write a few sentences for each.

1. Which of the four parts was slowest, and at which step did you first hesitate? Which check did you actually run (squaring the answer, the trapezoid error formula, comparison with the true value, the two neighbouring numbers)?
2. Pick one of your answers. Name the source of its error (truncation, rounding of the input, or rounding in the arithmetic) and say how you would make it smaller.
3. Describe one situation in which a smaller step or more terms would not help, and say what would.

## Teacher's notes

<details markdown="1">

<summary>Teacher's notes</summary>

**Marking.** Mark against the scheme and record, for each student, which parts are secure. The checkpoint is passed with at least $15$ of the $20$ marks and no part below half. Note the step that failed as well as the part: the repair path names the day, but the step names the misunderstanding.

**Common failures.** In (a), using $9.3$ as the step, or taking the slope at $9.3$. In (b), end weights $1$, which give $T_2=5$, or no statement of the error. In (c), $M=1$, or $n$ in place of $n+1$, which gives $e^{0.5}(0.5)^3/6\approx0.034$. In (d), "yes, because $2^{-53}$ is too small to matter": the right word with the wrong reason. Ask such a student about $1+(2^{-53}+2^{-105})$, which lies just above halfway and rounds up to $1+2^{-52}$.

**Bridge and review.** The bridge problem tests Week 1 through this week's tools. If more than a third of the class cannot start (i), revise the powers of $i$; if (iii) fails, revisit binary expansions (Week 1, Day 4) and rounding (Day 5). The review questions are short and can be homework.

**If time is short.** Mark (a) to (d) in class and set the bridge problem and the review for later.

</details>
