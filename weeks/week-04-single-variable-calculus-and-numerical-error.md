# Week 4. Single-Variable Calculus and Numerical Error

18 hours in six sessions. Load: medium. Builds on: Week 1 (exponentials, logarithms, trigonometry, series) and Week 3 (least-squares fits as a model for approximation).

## Why this week matters

**Why learn it.** A computer never computes a function exactly. It approximates and rounds. This week gives the tools to say how large the error is and where it comes from.

**Where it is used.** Activation functions on a chip, the step size of a simulation, and why an exponential overflows in floating-point arithmetic.

## Overall purpose

Teach calculus as the mathematics of approximation, and then teach what a computer does to the approximation. Students use the derivative as the best linear approximation and the second derivative as the next correction, extend this to Taylor series for $e^x$, $\sin x$, and $\cos x$, and learn the remainder bound that says how wrong a truncated series can be. They then meet numerical integration with error that shrinks like a power of the step size, and the limits of floating-point arithmetic: spacing between numbers, rounding error, cancellation, and overflow. The week's single habit is to ask "how big is the error, and where does it come from?" Weeks 5 to 7 and Week 11 reuse the same linear-plus-correction pattern.

**Scope and fit:** MIT 18.01SC (Jerison) carries approximation, Taylor series, and numerical integration. Two gaps are filled from outside: 18.01SC never states the Taylor remainder, and no MIT video covers floating point. The remainder comes from a Khan Academy video (with a transcript read through a mirror) plus two short MIT and Harvard readings with a worked example; floating point comes from an Oxford lecture by Trefethen plus Moler's text. Convergence tests, integration techniques, and a full course on numerical analysis are outside this week.

**Convention.** Two conventions for "machine epsilon" are in use. Moler and the MIT 18.S096 notes use $\epsilon=2^{-52}$, the spacing between $1$ and the next double. Trefethen, Persson (MIT 18.335), and Higham use $u=2^{-53}$, the largest relative rounding error. This roadmap writes $\epsilon=2^{-52}\approx2.2\times10^{-16}$ for the spacing and $u=\epsilon/2$ for the rounding error, and students must expect to see either number in sources.

## Connecting the mathematics to examples

- **Activation functions and their slopes.** A sigmoid's derivative is near zero for large inputs; the linear approximation says a flat curve passes almost no gradient back (Day 1).
- **Approximating a function a chip cannot compute directly.** A low-degree Taylor polynomial with a known error bound can replace $e^x$ on a small interval; the exercise in Day 3 bounds that error for a degree-2 polynomial (no verified source gives a hardware example, so the exercise is the example).
- **Small steps in finite differences.** A numerical derivative improves as the step shrinks, until rounding error takes over (Day 5).
- **Overflow in exponentials.** $e^{x}$ overflows in double precision near $x=710$, which is why Week 6 computes softmax with a shift.

## Resources

All pages inspected on 13 December 2026. MIT OCW video pages show no runtimes, so MIT runtimes are "not verified": 18.01SC sessions are made of short clips, and the learner should check the player length and keep each day near 60 minutes. "Content checked" means the transcript or text was read, not that a video was watched.

| ID | Resource and assigned portion | Role | Access and runtime | Verification |
|---|---|---|---|---|
| W04V1 | MIT 18.01SC (Jerison), Session 23, "Linear Approximation", clips 1-4. [Page](https://ocw.mit.edu/courses/18-01sc-single-variable-calculus-fall-2010/pages/unit-2-applications-of-differentiation/part-a-approximation-and-curve-sketching/session-23-linear-approximation/) | Core, Day 1 | Free. Runtime not verified | Metadata checked (5 clips and a worked example listed) |
| W04V2 | 18.01SC Session 25, "Introduction to Quadratic Approximation", clips 1-2. [Page](https://ocw.mit.edu/courses/18-01sc-single-variable-calculus-fall-2010/pages/unit-2-applications-of-differentiation/part-a-approximation-and-curve-sketching/session-25-introduction-to-quadratic-appoximation/) (the site's address has the typo "appoximation") | Core, Day 1 | Free. Runtime not verified | Metadata checked |
| W04V3 | 18.01SC Session 98, "Taylor's Series", clips 1-3. [Page](https://ocw.mit.edu/courses/18-01sc-single-variable-calculus-fall-2010/pages/unit-5-exploring-the-infinite/part-b-taylor-series/session-98-taylors-series/) | Core, Day 2 | Free. Runtime not verified | Metadata checked. The page does not mention the remainder |
| W04V4 | 18.01SC Session 99, "Taylor's Series, Continued", clips 1 and 3. [Page](https://ocw.mit.edu/courses/18-01sc-single-variable-calculus-fall-2010/pages/unit-5-exploring-the-infinite/part-b-taylor-series/session-99-taylors-series-continued/) | Core, Day 2 | Free. Runtime not verified | Metadata checked. The page does not mention $e^x$, $\cos x$, or the remainder |
| W04V5 | Khan Academy, "Taylor polynomial remainder (part 2)". A YouTube address obtained from a mirror is `yUUPP70Fhpo` ([link](https://www.youtube.com/watch?v=yUUPP70Fhpo), not verified). Watch "part 1" first if unsure | Core, Day 3 (no university video was verified for the remainder) | Free. Runtime not verified | Content checked through a third-party transcript mirror only. The official Khan page and the YouTube page did not load. The transcript derives $\vert E\vert \le M\vert x-a\vert ^{n+1}/(n+1)!$ by repeated integration and has no $e^x$ example |
| W04V6 | 18.01SC Session 63, "Numerical Integration", clips 2-4 (Riemann, trapezoid, Simpson). [Page](https://ocw.mit.edu/courses/18-01sc-single-variable-calculus-fall-2010/pages/unit-3-the-definite-integral-and-its-applications/part-c-average-value-probability-and-numerical-integration/session-63-numerical-integration/) | Core, Day 4 | Free. Runtime not verified | Metadata checked. No formulas or error bounds on the page |
| W04V7 | 18.01SC Session 64, "Numerical Integration, Continued", clips 1-2 ($\int 1/x$ by trapezoid and Simpson). [Page](https://ocw.mit.edu/courses/18-01sc-single-variable-calculus-fall-2010/pages/unit-3-the-definite-integral-and-its-applications/part-c-average-value-probability-and-numerical-integration/session-64-numerical-integration-continued/) | Core, Day 4 | Free. Runtime not verified | Metadata checked |
| W04V8 | Nick Trefethen, Oxford, "Dense Linear Algebra (2.3)" in *Scientific Computing for DPhil Students*. [Page](https://podcasts.ox.ac.uk/dense-linear-algebra-23); [transcript](https://media.podcasts.ox.ac.uk/maths/sci-comp/2015-11-10-MT_scientific_computing_lecture_07.srt). Watch the first 40 to 45 minutes | Core, Day 5 | Free. 53:41 (page-displayed) | Content checked (transcript read). It states $\epsilon=2^{-53}$. It ends with stability, conditioning, and QR, which are beyond this week; I have no timestamps for the stopping point. The transcript contains one transcription error ("10^-60") |
| W04V9 | 3Blue1Brown, "Taylor series" (chapter 14). [Page](https://www.3blue1brown.com/lessons/taylor-series) | Optional, Day 2 | Free. Runtime not verified | Metadata checked. The page says error bounds are not covered |
| W04R1 | MIT 18.S096 notes, chapter 2 "Derivatives as Linear Operators" (Edelman and Johnson), section 2.1 (PDF p. 1). [PDF](https://ocw.mit.edu/courses/18-s096-matrix-calculus-for-machine-learning-and-beyond-january-iap-2023/mit18_s096iap23_lec02.pdf) | Core, Day 1 | Free | Content checked |
| W04R2 | 18.01SC "Generalizing the Mean Value Theorem: Taylor's theorem" (Brubaker and Burgiel), problem [PDF](https://ocw.mit.edu/courses/18-01sc-single-variable-calculus-fall-2010/a91bdbc7b1b980bf109fe3feb0b42b01_MIT18_01SCF10_ex34prb.pdf) and solution [PDF](https://www.ocw.mit.edu/courses/18-01sc-single-variable-calculus-fall-2010/fa6fe41a34bc6ea7e0d9d4f6482e5c19_MIT18_01SCF10_ex34sol.pdf), about 2 pp. each | Core, Day 3 | Free | Content checked. States $f(b)-P_n(b)=f^{(n+1)}(c)(b-a)^{n+1}/(n+1)!$ with a checked cubic example. The session page that hosts it was not identified |
| W04R3 | Oliver Knill, Harvard Math 1B, Lecture 13 handout "Taylor Error Term" (2 pp.). [PDF](https://legacy-www.math.harvard.edu/~knill/teaching/fall2021/handouts/lecture13.pdf) | Core, Day 3 | Free | Content checked. Terse. Gives the Lagrange bound with $e^x$ at $x=1$, $n=5$ (bound $0.00377$, actual $0.00161$). No video found |
| W04R4 | Cleve Moler, *Numerical Computing with MATLAB*, chapter 6 "Quadrature", section 6.2, pp. 2-5. [PDF](https://www.mathworks.com/content/dam/mathworks/mathworks-dot-com/moler/quad.pdf) | Core, Day 4 | Free | Content checked. Midpoint, trapezoid, and Simpson on $\int x^2$; error proportional to $h^p$. MATLAB flavoured; skip its exercises |
| W04R5 | Moler, chapter 1 "Introduction to MATLAB", section 1.7 "Floating-Point Arithmetic", printed pp. 35-44. [PDF](https://www.mathworks.com/content/dam/mathworks/mathworks-dot-com/moler/intro.pdf) | Core, Day 5 | Free | Content checked. Normalised form, $\epsilon=2^{-52}$, $0.1$ in binary, `realmax`, and cancellation in $(x-1)^7$. Skip the MATLAB command sections |
| W04R6 | MIT 18.S096 notes, chapter 4 "Finite-Difference Approximations", sections 4.4-4.6 (PDF pp. 3-4). [PDF](https://ocw.mit.edu/courses/18-s096-matrix-calculus-for-machine-learning-and-beyond-january-iap-2023/mit18_s096iap23_lec04.pdf) | Core, Day 5 | Free | Content checked. Truncation against roundoff and the rule $\delta x\approx\epsilon\Vert x\Vert$. Uses $\epsilon=2^{-52}$ |
| W04R7 | MIT 18.335J (Persson), Lecture 2 slides "Floating-Point Arithmetic, The IEEE Standard". [PDF](https://ocw.mit.edu/courses/18-335j-introduction-to-numerical-methods-spring-2019/2f313023ae3404bc217a81a31b227170_MIT18_335JS19_lec2.pdf) | Optional, Day 5 | Free | Content checked. Uses $\epsilon_{\text{machine}}=2^{-53}$. The 18.335 Spring 2019 page has notes but no videos |
| W04R8 | David Goldberg, "What Every Computer Scientist Should Know About Floating-Point Arithmetic" (Oracle reprint), the "Cancellation" part only. [HTML](https://docs.oracle.com/cd/E19957-01/806-3568/ncg_goldberg.html) | Optional, Day 5 | Free | Metadata checked. Edited reprint; only the first part was read. The original ACM paper was not accessed |
| W04E1 | Stanford CS231n notes, "Neural Networks Part 1", section "Commonly used activation functions". [Page](https://cs231n.github.io/neural-networks-1/) | Example, Day 1 | Free | Content checked (section level). Says sigmoids "saturate and kill gradients" |
| W04E2 | Hendrycks and Gimpel, "Gaussian Error Linear Units". [arXiv](https://arxiv.org/abs/1606.08415) | Example, Day 3 (definition only) | Free | Metadata checked (abstract only). I did not verify any polynomial or tanh approximation inside it |

## Alternative video sources (not YouTube)

Video lectures on other platforms that can replace or supplement the YouTube portions of the same days. Nothing in this table was watched. The YouTube portions above stay the main plan.

| ID | Platform, course and link | Days it can replace, and topic | Access | Verification |
|---|---|---|---|---|
| W04A1 | Coursera (UPenn, Ghrist), "Calculus: Single Variable Part 1 - Functions". [Course](https://www.coursera.org/learn/single-variable-calculus) | Day 2: Taylor series, computing and convergence, expansion points (module 3). Day 3 partly: orders of growth | Enroll free; materials need a paid Certificate or trial | Content checked (lesson list read). Not watched |
| W04A2 | Coursera (UPenn, Ghrist), course at the "discrete-calculus" address; the page title reads "Single Variable Calculus". [Course](https://www.coursera.org/learn/discrete-calculus) | Day 2: power series. Day 3: "Approximation and Error", "Taylor Series Redux". Day 4: "Numerical Integration". Trapezoid and Simpson are not named | Enroll free; materials need a paid Certificate or trial | Content checked (lesson list read). Not watched |
| W04A3 | Coursera (Imperial College London), "Mathematics for Machine Learning: Multivariate Calculus". [Course](https://www.coursera.org/learn/multivariate-calculus-machine-learning) | Day 1: derivative definition, linearisation. Days 2-3: building approximate functions, power series. No remainder bound, integration, or floating point | Free to enroll; free audit not confirmed | Content checked (lesson list read). Not watched |
| W04A4 | NPTEL (IIT Bombay, Baskar), "Numerical Analysis". [Course](https://nptel.ac.in/courses/111101165) | Days 2-3: Taylor approximation, order of convergence. Day 4: trapezoid, Simpson, quadrature. Day 5: floating-point arithmetic, condition number | Free audit; MP4 downloads listed (player may be YouTube-backed) | Content checked (lesson list read). Not watched |
| W04A5 | Coursera (HKUST, Chasnov, Numerical Methods for Engineers). [Course](https://www.coursera.org/learn/numerical-methods-engineers). Lectures: "Trapezoidal Rule \| Lecture 37" (8 min), "Simpson's Rule \| Lecture 38" (6 min), "Composite Quadrature Rules \| Lecture 39" (13 min), "Adaptive Quadrature \| Lecture 41" (12 min); "Binary Numbers \| Lecture 1" (11 min), "Double Precision \| Lecture 2" (14 min). | Day 4: trapezoid and Simpson rules (the page does not say the error orders are derived). Day 5: binary numbers and double precision (MATLAB-based; machine epsilon, cancellation and overflow are not named) | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |

**Solved practice.** MIT 18.01SC Problem Set 3 (Unit 2A) with [solutions](https://ocw.mit.edu/courses/18-01sc-single-variable-calculus-fall-2010/resources/mit18_01sc_pset2sol/); the page is [here](https://ocw.mit.edu/courses/18-01sc-single-variable-calculus-fall-2010/pages/unit-2-applications-of-differentiation/part-a-approximation-and-curve-sketching/problem-set-3/) (metadata checked). The 18.01SC session pages linked in W04V1, W04V2, W04V6, and W04V7 (sessions 23, 25, 63, and 64) each carry a worked example with a problem PDF and a solution PDF. The cubic example in W04R2 has a built-in check. There is no published answer key for floating-point exercises, so use these self-checks by computation: $1-3(4/3-1)$ equals $2.22\times10^{-16}$ rather than $0$; $0.1+0.2$ is not exactly $0.3$; and $e^{710}$ overflows in double precision.

**Known gaps.** There is no verified university video for the Taylor remainder, only the Khan lecture through a mirror. The Oxford lecture is at doctoral level, so students may stop after cancellation and the $e^{-40}$ Taylor-sum example. None of the 18.01SC pages mentions $e^{ix}$, $\cos x$, or the Euler connection, so the link to Week 1 is made in the Day 2 task. There is no verified source for the Taylor or piecewise approximation of $e^x$ or GELU in hardware. MIT 6.00 Fall 2008 lecture 5 video pages return an error and are not used.

## Week 4. Daily study: Days 1-3

### Day 1 Derivative as Linear and Quadratic Approximation

**Watch:** W04V1 (clips 1-4) and W04V2 (clips 1-2). **Read:** W04R1 (section 2.1) and W04E1. Practice: the worked examples attached to sessions 23 and 25.

**Task.** (a) Use $f(x)=\sqrt x$ at $x=4$ to estimate $\sqrt{4.1}$ by the linear approximation and find the error against $\sqrt{4.1}=2.024846$. (b) Add the quadratic term using $f''(x)=-\tfrac14x^{-3/2}$ and find the new error. (c) For $e^x$ at $0$, write the linear and quadratic approximations and use them for $e^{0.1}$. (d) Explain in one sentence why a sigmoid with a nearly flat graph gives a gradient close to zero.

**Check.** (a) $f'(4)=\tfrac14$, so $\sqrt{4.1}\approx2+0.1/4=2.025$, error $1.5\times10^{-4}$. (b) $f''(4)=-\tfrac1{32}$, so the correction is $\tfrac12\cdot(-\tfrac1{32})(0.1)^2=-1.5625\times10^{-4}$ and the estimate is $2.02484375$, which differs from the true value by about $1.9\times10^{-6}$. (c) $1+x$ gives $1.1$ and $1+x+\tfrac{x^2}2$ gives $1.105$; the true value is $1.105171$. (d) The derivative is the slope of the linear approximation; a flat curve has slope near zero.

**Keep:** The pattern "value plus slope times step plus half curvature times step squared" and the two error sizes.

### Day 2 Taylor Series for $e^x$, $\sin x$, $\cos x$

**Watch:** W04V3 (clips 1-3) and W04V4 (clips 1 and 3); W04V9 optional. **Read:** the session 98 worked example "Proving that the Taylor Series of a Function is Equal to the Function". Practice: the session 98 problem and solution PDFs.

**Task.** (a) Write the Taylor series of $e^x$, $\sin x$, and $\cos x$ about $0$ through the terms of degree $5$. (b) Use three terms of the sine series to estimate $\sin0.5$ and compare with $0.4794255$. (c) Replace $x$ by $ix$ in the series for $e^x$ and group the real and imaginary parts; which series do you get? (d) Differentiate the sine series term by term and say what you obtain.

**Check.** (a) $e^x=1+x+\tfrac{x^2}2+\tfrac{x^3}6+\tfrac{x^4}{24}+\tfrac{x^5}{120}$; $\sin x=x-\tfrac{x^3}6+\tfrac{x^5}{120}$; $\cos x=1-\tfrac{x^2}2+\tfrac{x^4}{24}$. (b) $0.5-0.020833+0.000260=0.479427$, within $2\times10^{-6}$ of the true value. (c) Powers of $i$ cycle through $1,i,-1,-i$, so the real part is the cosine series and the imaginary part is the sine series: $e^{ix}=\cos x+i\sin x$. (d) $1-\tfrac{x^2}2+\tfrac{x^4}{24}-\cdots$, the cosine series.

**Keep:** The three series and the line "$e^{ix}$ splits into cosine and $i$ times sine", which Week 1 used without proof.

### Day 3 Taylor Remainder and Error Bounds

**Watch:** W04V5. **Read:** W04R2 and W04R3. Practice: the cubic example in W04R2.

**Task.** (a) State the Lagrange bound $|R_n(x)|\le\frac{M|x-a|^{n+1}}{(n+1)!}$ where $M$ bounds $|f^{(n+1)}|$. (b) For $e^x$ at $x=1$ with the degree-$5$ polynomial, find the bound (use $M=e$) and the actual error. (c) What is the smallest odd degree for which the bound for $\sin1$ is below $10^{-6}$? Use $M=1$. (d) A hardware exercise: replace $e^x$ on $[0,0.5]$ by $1+x+\tfrac{x^2}2$. Bound the error with $M=e^{0.5}$ and compare it with the actual error at $x=0.5$.

**Check.** (b) Bound $e/720\approx0.003775$; actual error $e-\sum_{k=0}^{5}1/k!\approx0.001615$, so the bound holds and is within a factor of $2.4$. (c) Degree $7$ has bound $1/9!\approx2.8\times10^{-6}$ (the degree-$8$ polynomial equals the degree-$7$ one), which is too large; degree $9$ has bound $1/10!\approx2.8\times10^{-7}$, so the answer is $9$. (d) Bound $e^{0.5}(0.5)^3/6\approx0.0343$; actual error $e^{0.5}-1.625\approx0.0237$.

**Keep:** The bound formula and the three numbers in (b) and (d).

## Week 4. Daily study: Days 4-6

### Day 4 Numerical Integration

**Watch:** W04V6 (clips 2-4) and W04V7 (clips 1-2). **Read:** W04R4 (section 6.2). Practice: the worked examples attached to sessions 63 and 64.

**Task.** (a) Estimate $\int_0^1x^2\,dx=\tfrac13$ by the trapezoid rule with $n=2$ and $n=4$ and find the errors. (b) What does the error ratio tell you about how the error depends on the step $h$? (c) Apply Simpson's rule with $n=2$ to the same integral. (d) Estimate $\ln2=\int_1^2\frac{dx}x$ by the trapezoid and Simpson rules with $n=2$ and give the errors.

**Check.** (a) $T_2=0.375$ (error $0.0417=\tfrac1{24}$) and $T_4=0.34375$ (error $0.0104=\tfrac1{96}$). (b) Halving $h$ divides the error by $4$, so the trapezoid error behaves like $h^2$. (c) $\tfrac{0.5}{3}(0+4\cdot0.25+1)=\tfrac13$, exact for a quadratic. (d) Trapezoid $0.7083$ (error $0.0152$); Simpson $0.6944$ (error $0.0013$); $\ln2=0.6931$.

**Keep:** The error-ratio argument "error $\propto h^p$" and which rule has $p=2$ and which $p=4$.

### Day 5 Floating Point, Rounding, and Cancellation

**Watch:** W04V8 (first 40 to 45 minutes). **Read:** W04R5 and W04R6. Practice: run each check in the Solved practice paragraph in any language.

**Task.** (a) In double precision there are $52$ stored fraction bits. State the spacing $\epsilon$ above $1$ and the unit roundoff $u$. (b) Compute $1-3(4/3-1)$ in double precision and explain why it is not $0$. (c) Compute $\sqrt{1+x^2}-1$ for $x=10^{-8}$ in double precision and compare with the exact value to first order, $x^2/2$. (d) For the forward difference $(e^{1+h}-e^1)/h$ the error at $h=10^{-4}$, $10^{-8}$, $10^{-12}$ is about $1.4\times10^{-4}$, $6.6\times10^{-9}$, and $4.3\times10^{-4}$. Explain the pattern. (e) At what $x$ does $e^x$ overflow in double precision?

**Check.** (a) $\epsilon=2^{-52}\approx2.2\times10^{-16}$ and $u=2^{-53}\approx1.1\times10^{-16}$. (b) The result is $2.22\times10^{-16}$; $4/3$ has no finite binary expansion, so the stored value is slightly off and the subtraction exposes it. (c) The computer returns $0$ (because $1+10^{-16}$ rounds to $1$), while the true value is $5\times10^{-17}$: this is cancellation. (d) At large $h$ the truncation error (about $h$) dominates; at tiny $h$ the rounding error divided by $h$ dominates; the minimum is near $h\approx\sqrt\epsilon\approx10^{-8}$. (e) $e^{709}\approx8.2\times10^{307}$ is the largest value; $e^{710}$ becomes `inf`.

**Keep:** The two error sources in (d), the cancellation example in (c), and the overflow threshold $710$.

### Day 6 Calculus and Numerical Error Checkpoint

Closed notes. No new video. Repair path: if (a) fails, redo Day 1; (b), Day 4; (c), Day 3; (d), Day 5; then retry a different problem of the same type.

**Task.** (a) Estimate $\sqrt{9.3}$ with the linear approximation at $9$. (b) Apply the trapezoid rule with $n=2$ to $\int_0^2x^2\,dx$ and give the error. (c) Bound the error of the degree-$3$ Taylor polynomial of $e^x$ on $[0,0.5]$, using $M=e^{0.5}$. (d) Does $1+2^{-53}$ equal $1$ in double precision?

**Check.** (a) $3+0.3/6=3.05$ (true $3.04959$). (b) $T_2=3$; the exact value is $\tfrac83$, so the error is $\tfrac13$. (c) $e^{0.5}(0.5)^4/24\approx0.0043$. (d) Yes: $2^{-53}$ is half the spacing, and ties round to even, giving $1$.

**Keep:** Corrected answers, with the failed step named.

---
