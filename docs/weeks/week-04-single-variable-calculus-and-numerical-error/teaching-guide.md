# Week 4 teaching guide

For the teacher of Week 4, Single-Variable Calculus and Numerical Error. The load is medium: five lessons and a checkpoint in six sessions of three hours. Read this guide with the six day pages open; each day page has its own Teacher's notes with a board plan, and the resource table in the week's index says which resources are core and which are optional.

## The week at a glance

Week 4 treats calculus as the mathematics of approximation, and then shows what a computer does to the approximation. One question carries the week: *how large is the error, and where does it come from?* Day 1 matches value, slope and curvature. Day 2 matches every derivative. Day 3 bounds what is left out. Day 4 applies the same habit to areas. Day 5 adds rounding, the error that no extra term can remove.

| Day | Topic | Core resources | The one idea to leave with |
|---|---|---|---|
| 1 | Linear and quadratic approximation | W04V1, W04V2, W04R1 | Value, plus slope times step, plus half the curvature times step squared |
| 2 | Taylor series | W04V3, W04V4 | The coefficient of $(x-a)^k$ is $f^{(k)}(a)/k!$ |
| 3 | Taylor remainder | W04V5, W04R2, W04R3 | The error is the next term with the derivative taken at an unknown point |
| 4 | Numerical integration | W04V6, W04V7, W04R4 | Halve the step, take the ratio of the errors, read the order |
| 5 | Floating point | W04V8, W04R5, W04R6 | Each operation is nearly exact; subtraction can magnify what was already wrong |
| 6 | Checkpoint | none | Four skills, each with a day to redo |

The resource table gives no runtime for the MIT videos (Days 1, 2 and 4) or for the Khan Academy video (Day 3): check the player length before each session and keep the video block near sixty minutes. The one runtime given for a core video is $53{:}41$ for W04V8, of which only the first $40$ to $45$ minutes are assigned.

Two conventions need saying aloud on Day 5. First, sources disagree about "machine epsilon": this course writes $\epsilon=2^{-52}$ for the spacing above $1$ and $u=2^{-53}$ for the unit roundoff. Second, the plan block of Day 5 says that the best finite-difference step is near $\sqrt\epsilon$, while the Day 5 notes speak of the order $\sqrt u$. These differ by the factor $\sqrt2$ and both mean about $10^{-8}$. Tell students that this is a statement about the order of magnitude, and that the exact minimiser of the error bound, $2\sqrt{\rho/M_2}$, depends on the function.

## Learning outcomes

By the end of the week a student can:

1. write the linear and quadratic approximations of a function, say which way the error goes, and use the chain rule as a product of gains;
2. build a Taylor polynomial from derivatives and write the series of $e^x$, $\sin x$ and $\cos x$ from memory;
3. state the Lagrange error bound, choose a valid constant $M$, and find the degree needed for a given accuracy;
4. apply the trapezoid and Simpson rules, and read the order $p$ of a method from two runs;
5. write a number in binary floating-point form, round it, recognise cancellation and rewrite a formula to avoid it.

## Before the week: prerequisite check

Give these five questions on paper at the start of Day 1, five minutes, no notes. They use school calculus and Week 1 only.

1. Differentiate $x^5$, $e^{3x}$ and $\sin2x$.
2. Compute $\int_1^2 3x^2\,dx$.
3. Solve $2^n=1024$, and write $\log_2 10$ using natural logarithms.
4. Write $0.625$ in binary, and write $1101_2$ in decimal.
5. What are $i^3$, $i^4$ and $e^{i\pi}$?

<details markdown="1">

<summary>Answers</summary>

1. $5x^4$, $3e^{3x}$ and $2\cos2x$.
2. $x^3$ from $1$ to $2$ gives $8-1=7$.
3. $n=10$, and $\log_2 10=\ln10/\ln2\approx3.32$.
4. $0.625=\tfrac12+\tfrac18=0.101_2$, and $1101_2=8+4+1=13$.
5. $i^3=-i$, $i^4=1$ and $e^{i\pi}=-1$.

</details>

If three or more students miss question 1, spend ten minutes of Day 1 on the derivative rules listed in Section 2 of the Day 1 notes, with the chain rule, before the videos. If many miss question 2, revise the antiderivative of a power before Day 4. If question 3 or 4 is missed, send those students back to Week 1, Days 1 and 4 before Day 5, which rests on powers of $2$ and binary place values. If question 5 is missed, revise Week 1, Day 5 before Day 2.

## Day-by-day teaching plan

Each session is three hours. The times are a default. Where a video has no listed runtime, check it first and move the board work if it runs long.

### Day 1: Derivative as linear and quadratic approximation

**Hour 1.** 0 to 8: the prerequisite check. 8 to 13: pose the day's question: you know $\ln1=0$ and the slope of $\ln$ there; guess $\ln1.2$. 13 to 60: students watch W04V1, clips 1-4.

**Hour 2.** 60 to 75: W04V2, clips 1-2. 75 to 100: on the board, the cube root of Worked example 1, then the proof of Theorem 4.3 and the error table of Worked example 2. 100 to 120: students read W04R1, section 2.1, and W04E1.

**Hour 3.** 120 to 150: the Task, individually. 150 to 170: Practice A1, D1 and E1 in pairs. 170 to 180: the Keep line and an exit ticket: estimate $1.02^{10}$ by the linear and by the quadratic approximation of $x^{10}$ at $1$ (answers $1.2$ and $1.218$; the true value is $1.218994$).

**Board work.** Figure 4.1 drawn by hand, the tangent line and the parabola; the two estimates $2.025$ and $2.0246875$ of $\sqrt[3]{8.3}$; the errors of $\ln(1+h)$ at $h=0.2$ and $h=0.1$ with their ratios.

**Questions.** Will the tangent line overestimate or underestimate, and why? What is the quadratic term of a straight line? If halving $h$ divides an error by about $4$, which approximation was used? What is the gain of two stages with gains $0.3$ and $0.2$?

### Day 2: Taylor series

**Hour 1.** 0 to 8: review the exit ticket. 8 to 60: students watch W04V3, clips 1-3.

**Hour 2.** 60 to 75: W04V4, clips 1 and 3. 75 to 105: on the board, derive $c_k=f^{(k)}(a)/k!$, do $e^x$ and then $\sinh x$ with the derivative cycle written in a row, and show the partial sums of $\ln(1+x)$ at $x=1.5$. 105 to 120: students read the assigned worked example of session 98.

**Hour 3.** 120 to 155: the Task. 155 to 170: Practice A1, B1 and D1. 170 to 180: the Keep line and an exit ticket: the first three terms of the series of $e^{-x}$, evaluated at $0.1$ (answer $1-x+x^2/2=0.905$; the true value is $0.904837$).

**Board work.** The repeated differentiation $p^{(k)}(0)=k!\,c_k$; Figure 4.3 (polynomials of higher degree follow further) and Figure 4.4 (terms rise, then collapse).

**Questions.** Why does $k!$ appear? Which needs more terms for the same accuracy, $x=1$ or $x=10$? What happens to the coefficients when $x$ is replaced by $-x^2$? Which series of today fails for large $x$, and how do its terms show it?

### Day 3: Taylor remainder and error bounds

**Hour 1.** 0 to 8: review the exit ticket. 8 to 55: students watch W04V5 (part 1 of the same series first for those who are unsure). 55 to 60: each pair writes one sentence on what $M$ bounds.

**Hour 2.** 60 to 95: on the board, the case $n=0$ from the fundamental theorem, one integration by parts for $n=1$, the statement of the Lagrange form, the bound, and the cosine example. 95 to 120: students read W04R2 and W04R3.

**Hour 3.** 120 to 155: the Task, after checking the cubic example of W04R2. 155 to 170: Practice D1, A1 and B1. 170 to 180: the Keep line and an exit ticket: bound the error of $1-x^2/2$ for $\cos x$ at $x=0.3$ (answer: with $n=3$ and $M=1$ the bound is $0.3^4/24=3.375\times10^{-4}$; the actual error is $3.365\times10^{-4}$).

**Board work.** $R_n=f-T_n$; the three places where $n+1$ appears; Figure 4.5, straight lines of slope $n+1$, and bound against actual error.

**Questions.** Which $M$ is valid for $\sin x$ on any interval? What happens to the bound if $n$ goes up by one? Why can the bound for $\cos$ sometimes use one degree more? How does the estimate change if $\lvert x-a\rvert$ is halved?

### Day 4: Numerical integration

**Hour 1.** 0 to 8: review the exit ticket. 8 to 60: students watch W04V6, clips 2-4.

**Hour 2.** 60 to 75: W04V7, clips 1-2. 75 to 100: on the board, the trapezoid weights from a picture, the one-panel error with $g(x)=\tfrac12(x-a)(b-x)$, and the Simpson weights checked with $f=1$. 100 to 120: students read W04R4, section 6.2.

**Hour 3.** 120 to 155: the Task. 155 to 170: Practice A1, B1 and D1. 170 to 180: the Keep line and an exit ticket: Simpson's rule with $n=2$ on $\int_0^1x^4\,dx$ (answer $\tfrac5{24}$ against $\tfrac15$, so $I-S_2=-\tfrac1{120}$).

**Board work.** Figure 4.6 (straight tops against one parabola); the columns of errors at $n=8$ and $n=16$ with their ratios; Figure 4.7 and its rounding floor.

**Questions.** Why is the trapezoid rule exact for a straight line? Which way does it err for a convex function? Why must $n$ be even for Simpson's rule? What ratio would you expect for $\int_0^1\sqrt x\,dx$, and why not $4$?

### Day 5: Floating point, rounding, and cancellation

**Hour 1.** 0 to 8: review the exit ticket. 8 to 53: students watch the first $40$ to $45$ minutes of W04V8; the index gives no timestamp for the stopping point, so choose it in advance. 53 to 60: ask which number the lecture calls machine epsilon, and compare with $\epsilon$ and $u$.

**Hour 2.** 60 to 90: on the board, the toy system of Figure 4.8, rounding $1.3$, $1.125$ and $1.375$, the bound $\lvert\delta\rvert\le u$ from half a gap, then Theorem 4.35 and Worked example 2. 90 to 120: students read W04R5, section 1.7, and W04R6, sections 4.4-4.6.

**Hour 3.** 120 to 155: the Task, running the checks in any language. 155 to 170: Practice A1, B1 and D1. 170 to 180: the Keep line and an exit ticket: the spacing of the doubles between $8$ and $16$, and $\mathrm{fl}(2.2)$ in the toy system (answers $2^{-49}\approx1.78\times10^{-15}$; $\mathrm{fl}(2.2)=2$ with $\delta\approx-0.091$).

**Board work.** Figure 4.8; the two lines of the proof of Theorem 4.35; the V of Figure 4.11 with "truncation falls like $h$, rounding grows like $1/h$" written under it.

**Questions.** Is $0.5+0.25$ computed exactly? Is $0.1+0.2$? What happens to $\sqrt{x+1}-\sqrt x$ as $x$ grows, and what would you write instead? Where is the minimum of $Ah+B/h$? For Task (d), accept any answer that puts the best step at the order $10^{-8}$ and names both error sources.

### Day 6: Calculus and numerical error checkpoint

**Hour 1.** 0 to 5: read the rules aloud. 5 to 60: students work the four parts of the Task, closed notes, with no new video.

**Hour 2.** 60 to 80: finish the Task (about $75$ minutes in all). 80 to 95: students mark their own work against the worked solutions, noting the step that failed. 95 to 120: the teacher marks a sample and collects the scripts.

**Hour 3.** 120 to 160: the bridge problem, notes allowed. 160 to 180: review questions, and each student writes down a repair path.

**Board work.** None until marking; then the common failures.

**Questions.** Which check did you run in each part? In (b), would Simpson's rule have been exact, and why? In (c), why is $M=1$ not allowed? In (d), what changes for $1+3\cdot2^{-53}$?

## Misconceptions and how to meet them

| Misconception | How to detect it | How to fix it |
|---|---|---|
| The step is $x$, not $x-a$ | $\ln1.2\approx1.2$ | Ask whether $\ln1.2$ can exceed $1$, then have the student label $a$ and $h$ on a number line |
| The curvature term has no $\tfrac12$ | The quadratic approximation of $x^2$ comes out as $2x^2$ | Test the formula on $x^2$ at $0$, which it must reproduce exactly |
| The Taylor coefficient is $f^{(k)}(a)$ | The series of $\cosh x$ is too large at $x=1$ | Differentiate $x^4$ four times and count what comes down |
| $M$ is the derivative at the base point | The "bound" is smaller than the actual error | Compare with a calculator, then ask where the unknown point $c$ can lie |
| Degree $n$ and derivative $n$ go together in the bound | Factorial or power off by one | Write $n+1$ three times before substituting anything |
| The end values of the trapezoid rule have full weight | The rule does not give $b-a$ for $f=1$ | Draw two panels and count how often each node is used |
| The error bound is the error | Surprise that the actual error is smaller | Put bound and actual error side by side, as in Figure 4.5 |
| $\epsilon$ and $u$ are the same number | Answers off by a factor $2$ | Draw the spacing above $1$ and mark half of it |
| Relative errors stay small through a subtraction | "The difference is accurate to $2u$" | Ask for the absolute error first, then divide by $\lvert a-b\rvert$ |
| A smaller step is always more accurate | Choosing $h=10^{-15}$ | Plot the V of Figure 4.11, or run Lab 2 |

## Pacing for slow and fast classes

**Slow class.** Keep the core resources and drop the optional ones (W04V9, W04R7, W04R8 and the alternative sources). Day 1 is the foundation: do not move on until every student can write both approximations with the correct step. On Day 2, keep $e^x$, $\sinh x$ and the Task, and set term-by-term integration and the other base point as reading. On Day 3, state Theorems 4.14 and 4.15 without proof and spend the time on the bound and on choosing $M$. On Day 4, present the error derivation as a demonstration and keep the ratio method. On Day 5, do Sections 2, 5 and 6 of the notes carefully, show Figure 4.11 without the proof of Theorem 4.36, and set overflow as reading.

**Fast class.** Add the Go further items: the logistic function on Day 1, the even and odd parts of the exponential series on Day 2, the remainder of $\ln(1+x)$ on Day 3, the sharp Simpson error on Day 4, and the exactness of a subtraction of nearby numbers on Day 5. The computational lab fits a fast class well: Labs 4 and 5 after Days 3 and 4, the rest after Day 5.

**Where the time goes.** Days 3 and 5 carry the most new ideas. If the class is behind, protect the error bound on Day 3 and cancellation on Day 5, and cut proofs before examples.

## Questions for discussion and oral checks

1. What property picks out the tangent line among all lines through the point?
2. Where does the factor $k!$ in a Taylor coefficient come from?
3. The series of $e^x$ converges for every $x$, that of $\ln(1+x)$ does not. What is different about their terms?
4. What does $M$ bound, and why can it not be read off at the base point?
5. Halving the step changes an error from $4\times10^{-3}$ to $2.5\times10^{-4}$. What is $p$, and which rule of this week might it be?
6. Every operation is correctly rounded, yet `0.1 + 0.2 == 0.3` is false. Why?
7. Two formulas for the same quantity disagree in the third digit in double precision. Which do you suspect, and how do you test it?
8. Why does a forward difference give only about eight correct digits in double precision?
9. Is $1-2^{-53}$ equal to $1$ in double precision? Why is the answer different from Day 6, part (d)?

## Assessment

**Running Day 6.** Students work the four parts of the Task closed-notes, with no new video, then mark themselves. A calculator may do arithmetic after the set-up is written; part (d) is answered by reasoning. Collect the scripts after the self-marking. The bridge problem and the cumulative review are done with notes allowed.

**Marking.** The Task is worth $20$ marks: $4$ for (a), $6$ for (b), $6$ for (c) and $4$ for (d), as on the day page. A part is secure with at least three quarters of its marks, that is $3$, $5$, $5$ and $3$ marks (rounding $4.5$ up). The checkpoint is passed with at least $15$ of the $20$ marks and no part below half, that is $2$, $3$, $3$ and $2$ marks. A final answer without working earns at most half of a part.

**After a failed part.** The student redoes the day named in the repair path, retries a different problem of the same type before the next week begins, and is marked on the retry. The plan's repair path lists Days 1, 4, 3 and 5. Day 2 is checked only through the polynomial in part (c), so ask one oral question about series during marking (question 2 or 3 above). If most of the class fails the same part, reteach it before Week 5, which uses second-order Taylor approximation in several variables.

## Materials

- Paper, pencils and a whiteboard.
- A scientific calculator for the arithmetic of the Tasks and of Day 6.
- Printed copies of Figures 4.1 to 4.11, or the figure scripts, for the board plans.
- A computer with Python and numpy for Day 5, for the "Check it by computer" blocks and for the computational lab.
- The verification script of the week, which recomputes every number in the lessons, for the teacher's own use.
- The Day 6 marking scheme and the card of the week on one page.

## Resources to preview

The index labels each resource by what was checked, and none of the videos was watched. Preview the following before assigning them.

- **Metadata checked:** W04V1, W04V2, W04V3, W04V4, W04V6, W04V7, the optional W04V9 and W04R8, and the example source W04E2 (abstract only). The index notes that the pages of W04V3 and W04V4 do not mention the remainder, and that the page of W04V6 carries no formulas or error bounds.
- **Content checked, with limits:** W04V5 was read only through a third-party transcript mirror, its link is not verified, and the transcript has no $e^x$ example. W04V8 uses $2^{-53}$ for machine epsilon, goes on to topics beyond this week, has no timestamp for the stopping point, and its transcript contains one transcription error. W04R3 is terse. W04R4 and W04R5 are written around MATLAB: skip the commands and exercises. W04R7 also uses $2^{-53}$.
- **Unverified candidate:** none in the resource table of this week.
- **Alternative sources W04A1 to W04A5:** nothing in them was watched. Several need a paid certificate or a trial.
- **Not given an ID:** the session 98 worked example and problem of Day 2, and the worked examples attached to sessions 23, 25, 63 and 64. Open each before the session. The index does not identify the session page that hosts W04R2.
