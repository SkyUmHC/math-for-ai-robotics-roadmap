# Week 4. Single-Variable Calculus and Numerical Error

18 hours in six sessions. Load: medium. Builds on: Week 1 (exponentials, logarithms, trigonometry, series) and Week 3 (least-squares fits as a model for approximation).

<!-- site:start -->
**Lessons this week**

| Day | Lesson | Kind |
|:---:|---|---|
| 1 | [Derivative as Linear and Quadratic Approximation](day-1-derivative-as-linear-and-quadratic-approximation.md) | Lesson |
| 2 | [Taylor Series for $e^x$, $\sin x$, $\cos x$](day-2-taylor-series-for-e-x-sin-x-cos-x.md) | Lesson |
| 3 | [Taylor Remainder and Error Bounds](day-3-taylor-remainder-and-error-bounds.md) | Lesson |
| 4 | [Numerical Integration](day-4-numerical-integration.md) | Lesson |
| 5 | [Floating Point, Rounding, and Cancellation](day-5-floating-point-rounding-and-cancellation.md) | Lesson |
| 6 | [Calculus and Numerical Error Checkpoint](day-6-calculus-and-numerical-error-checkpoint.md) | Closed-notes checkpoint |

Also this week: the [reference sheet](reference.md) (notation, definitions, results and formulas on one page) and the [computational lab](lab.md) (numerical experiments with checked output).

For the teacher: [Week 4 teaching guide](teaching-guide.md), with the session plans, misconceptions, pacing and how to mark the checkpoint.
<!-- site:end -->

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
- **PID controller.** A robot command built from an error, its integral and its derivative uses the trapezoid rule and a difference quotient (Day 4). Week 7 asks whether the controlled system settles.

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
