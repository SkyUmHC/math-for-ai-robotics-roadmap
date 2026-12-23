# Week 7 teaching guide

For the teacher of Week 7, Ordinary Differential Equations and Difference Equations: five lessons and a checkpoint in six sessions of three hours. The load is medium. Read this guide with the six day pages open; each day page has its own Teacher's notes with a board plan, and the resource table in the week's index says which resources are core and which are optional.

## The week at a glance

One sentence carries the whole week: *the eigenvalues decide whether a system that updates itself settles or blows up*. For a differential equation you read their real parts, for a recurrence their sizes, and Day 5 shows that a numerical method turns the first into the second.

| Day | Topic | Core resources | The one idea to leave with |
|---|---|---|---|
| 1 | First- and second-order equations, state form | W07V1 to W07V4, W07R1 to W07R3 | Guess $e^{rt}$ and calculus turns into algebra |
| 2 | Systems $x'=Ax$, trace and determinant | W07V5, W07V6, W07R4, W07R5 | An eigenvector gives a solution that keeps its direction |
| 3 | The matrix exponential | W07V7, W07R6, the 18.03SC notes on the exponential matrix | $u=e^{At}u_0$ is the only solution |
| 4 | Difference equations | W07V8, W07R6 to W07R8 | Stable means every $\lvert\lambda\rvert < 1$ |
| 5 | Euler and Runge-Kutta methods | W07V9, W07V11, W07R9 | The step size enters the stability test |
| 6 | Checkpoint | none | Four skills, each with a day to redo |

## Learning outcomes

By the end of the week a student can:

1. solve $x'=ax$ and $x''+bx'+cx=0$, classify the equilibria of $x'=f(x)$ by the slope, and write a second-order equation in state form;
2. solve $x'=Ax$ with real and complex eigenvalues and classify a $2\times2$ system from its trace and determinant;
3. compute $e^{At}$ by eigenvectors or by the series of a nilpotent part, and state when the system is stable;
4. solve $x_{k+1}=Ax_k$ and $x_{k+1}=Ax_k+b$, and decide stability from the sizes of the eigenvalues;
5. take Euler and Heun steps, state the orders of Euler, Heun and RK4, and find the stable step sizes.

## Before the week: prerequisite check

Give these five questions on paper at the start of Day 1, eight minutes, no notes. They use Weeks 1, 3 and 4 only.

1. Differentiate $e^{-3t}$ and $e^{-2t}\cos t$.
2. Find the roots of $r^2+2r+5=0$.
3. Find the eigenvalues and eigenvectors of $\begin{pmatrix}4&1\\2&3\end{pmatrix}$.
4. Write the quadratic Taylor approximation of $e^x$ at $0$ and use it to estimate $e^{0.1}$.
5. Find the modulus of $0.6+0.9i$. What happens to $(0.6+0.9i)^k$ as $k$ grows?

<details markdown="1">
<summary>Answers</summary>

1. $-3e^{-3t}$, and $-e^{-2t}(2\cos t+\sin t)$ by the product rule.
2. $r=-1\pm2i$.
3. $\lambda^2-7\lambda+10=0$, so $\lambda=5$ with $(1,1)^\top$ and $\lambda=2$ with $(1,-2)^\top$.
4. $1+x+\tfrac12x^2$, giving $1.105$. The exact value is about $1.10517$.
5. $\sqrt{1.17}\approx1.082$. It is above $1$, so the powers grow without bound.

</details>

If three or more students miss question 1, spend fifteen minutes on the product and chain rules (Week 4, Day 1) before Day 1. If question 2 or 5 is missed, revise complex numbers (Week 1, Day 5) before Day 1 and again before Day 4. If question 3 is missed, revise Week 3, Day 4 before Day 2; the rest of the week rests on it. If question 4 is missed, revise Taylor series (Week 4, Days 2 and 3) before Days 3 and 5.

## Day-by-day teaching plan

Each session is three hours. The default pattern is a short opening, the videos, the board, the reading, the Task and a check. The video blocks follow the runtimes and clip bounds in the resource table; check the player length before each session.

### Day 1: First- and second-order equations and the state form

**Hour 1.** 0 to 8: the prerequisite check. 8 to 12: pose the question of the day: a quantity changes at a rate set by its own value, so where does it go? 12 to 62: students watch W07V1 to W07V4, about fifty minutes in all. W07V1 starts in the middle of a lecture, so say what equation it solves before you play it.

**Hour 2.** 62 to 95: on the board, the phase line of Figure 7.1, the slope test, then $r^2+br+c=0$ with its three cases and the companion matrix. 95 to 120: students read W07R1 to W07R3.

**Hour 3.** 120 to 155: the Task. 155 to 170: Practice A2, B1 and D1 in pairs. 170 to 180: the Keep line and an exit ticket: find the halving time for $x'=-4x$ (answer $\ln2/4\approx0.173$).

**Board work.** Arrows on the $x$-axis before any algebra; the three root cases side by side with a sketch of each motion; $u=(x,v)^\top$ and $u'=Mu$.

**Questions.** What does the slope of $f$ at an equilibrium mean as a growth rate? Why does a repeated root need $te^{rt}$? Which of the three damping cases crosses zero from a start at rest?

### Day 2: Systems and the trace-determinant test

**Hour 1.** 0 to 8: review the exit ticket. 8 to 52: students watch W07V5 and W07V6, about forty minutes in all. 52 to 60: each pair writes down what an eigenvector does to the motion.

**Hour 2.** 60 to 95: on the board, $x=e^{\lambda t}v$, Worked example 1 and its portrait, the complex case, then the $(\tau,\Delta)$ plane of Figure 7.4. 95 to 120: students read W07R4 and W07R5.

**Hour 3.** 120 to 155: the Task. 155 to 170: Practice A2, B1 and D1. 170 to 180: the Keep line and an exit ticket: classify $\begin{pmatrix}0&1\\-6&-5\end{pmatrix}$ (answer: $\tau=-5$, $\Delta=6$, a stable node with $\lambda=-2,-3$).

**Board work.** The two eigenvector lines with arrows first, then the curves; the regions of the trace-determinant plane, with the parabola added last.

**Questions.** Along which direction do curves approach a stable node, and why? Why is a negative trace not enough? What is different about a centre?

### Day 3: The matrix exponential

**Hour 1.** 0 to 8: review the exit ticket. 8 to 60: students watch W07V7.

**Hour 2.** 60 to 95: on the board, the series, term-by-term differentiation, uniqueness with $w=e^{-At}u$, then $Se^{\Lambda t}S^{-1}$ and one defective matrix. 95 to 120: students read W07R6 and the 18.03SC notes on the exponential matrix.

**Hour 3.** 120 to 155: the Task. 155 to 170: Practice B1, C1 and D1. 170 to 180: the Keep line and an exit ticket: write $e^{At}$ for $A=\begin{pmatrix}2&1\\0&2\end{pmatrix}$ (answer $e^{2t}\begin{pmatrix}1&t\\0&1\end{pmatrix}$).

**Board work.** The scalar series with $A$ written over $a$; the three factors of $Se^{\Lambda t}S^{-1}$ read from right to left; Figure 7.5.

**Questions.** What is $e^{At}$ applied to an eigenvector? Which column of $e^{At}$ starts at $(1,0)^\top$? Can a stable system grow at first?

### Day 4: Difference equations

**Hour 1.** 0 to 8: review the exit ticket. 8 to 60: students watch W07V8.

**Hour 2.** 60 to 95: on the board, the scalar orbits of Figure 7.6, powers by squaring, the stacking of a second-order recurrence, the fixed point, and the table of the two tests. 95 to 120: students read the Lecture 22 summary.

**Hour 3.** 120 to 155: the Task. 155 to 170: Practice A2, B1 and D1. 170 to 180: the Keep line and an exit ticket: find the fixed point of $x_{k+1}=0.8x_k+2$ and say whether the iteration converges (answer $10$, yes, since $0.8 < 1$).

**Board work.** Leave the table of the two tests on the board for the whole session. Figure 7.7 shows that they are one test seen through $\mu=e^{\lambda h}$.

**Questions.** What happens for $a=-1$? How would you check which entry of $A^n$ is the term you want? Why do entries below $1$ not guarantee stability?

### Day 5: Euler and Runge-Kutta methods

**Hour 1.** 0 to 8: review the exit ticket. 8 to 58: students watch W07V9 and the W07V11 segment. 58 to 60: state that the stability condition comes from the second of these, not from the 18.03SC clips.

**Hour 2.** 60 to 95: on the board, one Euler tangent step and Heun's two slopes, the orders, the multiplier $1+h\lambda$ and its disc, then the circle and its tangent. 95 to 120: students read W07R9.

**Hour 3.** 120 to 155: the Task, with a calculator. 155 to 170: Practice A2, B1 and D1. 170 to 180: the Keep line and an exit ticket: for which $h$ is Euler stable on $x'=-4x$? (Answer $0 < h < 0.5$.)

**Board work.** Figure 7.9 for the three kinds of behaviour; Figure 7.10 for the three regions.

**Questions.** Why does halving $h$ not halve Euler's error exactly? Which eigenvalue sets the step in a system? Why can a smaller step never cure the rotation?

### Day 6: Differential and Difference Equation checkpoint

**Hour 1.** 0 to 5: read the rules aloud. 5 to 60: students work the four parts of the Task, closed notes and no new video.

**Hour 2.** 60 to 75: students check their answers. 75 to 90: they mark their own work against the worked solutions and note the step that failed. 90 to 120: go through the common failures while collecting scripts.

**Hour 3.** 120 to 150: the bridge problem, notes allowed. 150 to 170: the cumulative review. 170 to 180: the reflection prompts and each student's repair path.

**Board work.** None until the marking; then the common failures, Figure 7.11 and the step limit of the bridge problem.

**Questions.** Which test did you use in each part, and why that one? What happens at $h=0.2$? Why is part (d) not stable?

## Misconceptions and how to meet them

| Misconception | How to detect it | How to fix it |
|---|---|---|
| The sign of $f$ decides the stability of an equilibrium | Every equilibrium is called neutral, since $f=0$ there | Compare $x'=x$ and $x'=-x$ at $0$ |
| A repeated root gives two copies of $e^{rt}$ | The two initial conditions cannot be met | Ask how many free constants the answer has |
| A negative trace means stable | $\begin{pmatrix}-2&0\\0&1\end{pmatrix}$ is called stable | Ask for the product of the eigenvalues as well |
| A centre is stable like a node | "It does not blow up, so it is stable" | Ask whether the solution tends to $0$ |
| $e^{At}$ is found entry by entry | At $t=0$ the result is not $I$ | Ask for the value at $t=0$, then the derivative there |
| $e^{(A+B)t}=e^{At}e^{Bt}$ always | The matrices are never multiplied in both orders | Compute $AB$ and $BA$ first |
| The test on real parts applies to a recurrence | $\lambda=-1.2$ is called safe | Iterate three steps from an eigenvector |
| Entries below $1$ give stability | No eigenvalue is computed | Use the matrix of Day 4, problem A2 |
| A stable step is an accurate step | A factor near $-1$ is accepted | Compare the computed and exact values after a few steps |
| A small enough step makes Euler stable on a rotation | "Use $h=0.001$" | Multiply the growth per step over many turns |
| Only the real part of a complex $\lambda$ matters for Euler | $\lambda=-1+7i$ is allowed $h < 2$ | Compute $\lvert1+h\lambda\rvert$ for one $h$ |

## Pacing for slow and fast classes

**Slow class.** Keep the core resources and drop W07V12, W07E1 to W07E3 and the alternative sources. On Day 1, state the slope test without proof and keep the three root cases. On Day 2, do the node, the spiral and Theorem 7.20, and leave the other proofs as reading. On Day 3, keep the eigenvector formula and the nilpotent series. On Day 4, keep the two tests and the fixed point. On Day 5, derive only Euler's factor; RK4 can be one slide, because the Task does not use it.

**Fast class.** Use the Go further items. Day 1: the energy of a damped oscillator. Day 2: areas and the trace. Day 3: the determinant of $e^{At}$. Day 4: the recurrence that repeats after six steps. Day 5: backward Euler and its stability region. The bridge problem of Day 6 can be started after Day 5.

**Where the time goes.** Day 2 has the longest video and two readings. Day 3 has the most abstract argument, so protect the board time for one complete example. Day 5 needs calculator work, and no worked solution set for Euler stability was found, so plan to check answers yourself.

## Questions for discussion and oral checks

1. What does the number $f'(x^*)$ measure near an equilibrium?
2. Why do the eigenvalues of the companion matrix equal the characteristic roots?
3. A system has $\tau=-1$ and $\Delta=-2$. Describe its portrait.
4. Why is $e^{At}$ always invertible, although $A$ need not be?
5. Which eigenvalue dominates $u'=Au$ at late times, and which dominates $x_{k+1}=Ax_k$?
6. An orbit grows for ten steps. Can the recurrence still be stable?
7. What is the difference between the order of a method and its stable range of steps?
8. Why does sampling an exact solution never turn decay into growth, while Euler's method can?

## Assessment

**Running Day 6.** Students work the four parts of the Task closed-notes in about 60 minutes and mark themselves in about 15. Collect the scripts after the self-marking. The bridge problem and the cumulative review are done with notes allowed.

**Marking.** The Task is worth $20$ marks: $4$ for (a), $4$ for (b), $8$ for (c) and $4$ for (d), as on the day page. A part is secure with at least three quarters of its marks, that is $3$, $3$, $6$ and $3$. The checkpoint is passed with at least $15$ of the $20$ marks and no part below half, that is $2$, $2$, $4$ and $2$. Mark the reasons: in (b) the wrong test reaches the right verdict.

**After a failed part.** The student redoes the day named in the repair path, retries a different problem of the same type and is marked on the retry before Week 8 begins. The Task does not test Day 3, so ask one oral question about it during marking: give $e^{Nt}$ when $N^2=0$, and say why the column $e^{At}u_0$ solves $u'=Au$. If most of the class fails the same part, reteach it before moving on.

**Bridge and review.** The bridge problem needs eigenvectors and singular values from Week 3 and the Taylor remainder from Week 4. If more than a third of the class cannot find the step limit, revisit Day 5, section 3.

## Materials

- Paper, pencils and a whiteboard. A calculator is needed on Days 4 to 6 for powers and exponentials.
- Printed copies of Figures 7.1 to 7.11, or the figure script of the week, for the board plans.
- A computer with Python and NumPy for the "Check it by computer" blocks and for the week's computational lab. The first block of Day 1 also needs SymPy.
- The verification script of the week, which recomputes the numbers in the pages, for the teacher's own use.
- The week's reference sheet, the Day 6 marking scheme and the card of the week on one page.

## Resources to preview

The index labels each resource by what was checked. Nothing was watched, so preview every video before you assign it.

- **Metadata checked:** W07V4, the "Euler's Method" clip of W07V9, the lecture summaries in W07R6 to W07R8, and the optional W07E2 and W07E3.
- **Content checked (text or transcript read):** W07V1 to W07V3, W07V5 to W07V8, the "Better Methods" clip of W07V9, W07V11, the optional W07V12, W07R1 to W07R5 (W07R2 and W07R4 at heading or opening level), the notes "The Exponential Matrix", W07R9 and W07E1 (two sections).
- **Unverified candidate:** none in the resource table of this week.
- **Alternative sources W07A1 to W07A8:** their page descriptions, lesson lists or lecture titles were read, and none was watched; W07A7 had its title checked only. Preview any you plan to use. W07A2 to W07A8 need a paid certificate or a trial for materials.
- **Known gaps:** the 18.03SC clips do not state the condition $\lvert1+h\lambda\rvert < 1$; W07V11 does, for real negative rates only. There is no worked solution set for Euler stability, so the Day 5 problems are self-made.
