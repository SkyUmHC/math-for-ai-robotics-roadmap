# Week 5 teaching guide

For the teacher of Week 5, Multivariable Calculus: five lessons and a checkpoint in six sessions of three hours. The load is medium, but the week introduces many objects in a short time. Read this guide with the six day pages open; each day page has its own Teacher's notes with a board plan, and the resource table in the week's index says which resources are core and which are optional.

## The week at a glance

One sentence carries the first three days: *near a point, replace the function by something linear or quadratic*. One sentence carries the last two: *cut the region into small cells and find the area of each cell*. The Jacobian joins them, because the same matrix that linearises a map also says how much it stretches area.

| Day | Topic | Core resources | The one idea to leave with |
|---|---|---|---|
| 1 | Partial derivatives and the tangent plane | W05V1, W05V2, Session 26 and 27 readings | The change is the change along $x$ plus the change along $y$, each priced at its own slope |
| 2 | Chain rule, gradient, Jacobian | W05V3, W05V4, W05V5, W05R1, W05E1 | The derivative is a linear map, and composing maps multiplies their matrices |
| 3 | Hessian, second-order Taylor, least squares | W05V6, W05R2, W05R3, W05E2 | At a critical point the signs of the eigenvalues of $H$ give the shape |
| 4 | Double integrals and polar coordinates | W05V8, W05V9, W05R4, Session 50 reading | A double integral is two single integrals, and $dA=r\,dr\,d\theta$ |
| 5 | Change of variables and the Gaussian integral | W05V10, W05V11, W05R4, W05R5 | New coordinates cost a factor $\lvert\det J\rvert$, and $\int e^{-x^2}dx=\sqrt\pi$ |
| 6 | Checkpoint | none | Four skills, each with a day to redo |

The resource table gives no runtimes for the core videos of this week. Check the player length before each session, and drop a recitation video first when a session runs over. The minute plans below leave a video block of about fifty minutes; adjust it to the real lengths.

## Learning outcomes

By the end of the week a student can:

1. compute partial derivatives, write the tangent-plane approximation and show by halving the step that its error is of second order;
2. use the gradient for directional derivatives, steepest ascent and level curves, and apply the chain rule as a product of Jacobians with the right shapes;
3. build a Hessian, write the second-order Taylor expansion, classify a critical point, and derive $\nabla\lVert Ax-b\rVert^2=2A^\top(Ax-b)$ with Hessian $2A^\top A$;
4. evaluate a double integral over a rectangle, a triangle or a disk, choosing the order or the coordinates;
5. change variables with the factor $\lvert\partial(x,y)/\partial(u,v)\rvert$, prove the value of the Gaussian integral and normalise a Gaussian.

## Before the week: prerequisite check

Give these five questions on paper at the start of Day 1, eight minutes, no notes. They use Weeks 2 to 4 only.

1. Differentiate $xe^{2x}$ and $\sin(x^2)$.
2. Write the quadratic approximation of $f(x)=\dfrac1{1+x}$ at $0$ and use it to estimate $f(0.1)$.
3. For $A=\begin{pmatrix}1&0\\0&1\\1&1\end{pmatrix}$ and $b=(1,2,3)^\top$ compute $A^\top A$ and $A^\top b$.
4. Find the eigenvalues of $\begin{pmatrix}3&1\\1&3\end{pmatrix}$.
5. Compute $\int_0^2x^3\,dx$, and the area of the parallelogram spanned by $(2,0)^\top$ and $(1,3)^\top$.

<details markdown="1">
<summary>Answers</summary>

1. $(1+2x)e^{2x}$ by the product rule, and $2x\cos(x^2)$ by the chain rule.
2. $f(0)=1$, $f'(0)=-1$, $f''(0)=2$, so $f(x)\approx1-x+x^2$ and $f(0.1)\approx0.91$. The exact value is $1/1.1\approx0.90909$.
3. $A^\top A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$ and $A^\top b=(4,5)^\top$.
4. $\lambda^2-6\lambda+8=0$, so $\lambda=4$ and $\lambda=2$.
5. $\int_0^2x^3\,dx=4$. The area is $\lvert\det\rvert=6$.

</details>

If three or more students miss question 1, spend fifteen minutes on the product and chain rules (Week 4, Day 1) before Day 1, because every partial derivative uses them. If question 2 is missed, revise the quadratic approximation before Day 1 and again before Day 3. If question 3 is missed, send those students to Week 3, Day 2 before Day 3. If question 4 is missed, revise Week 3, Day 4 before Day 3, which classifies critical points by eigenvalues. If question 5 is missed, revise the integral (Week 4, Day 4) and the determinant as an area (Week 2, Day 2) before Days 4 and 5.

## Day-by-day teaching plan

Each session is three hours. The default pattern is a short opening, the videos, the board, the reading, the Task and a check.

### Day 1: Partial derivatives and the tangent plane

**Hour 1.** 0 to 8: the prerequisite check. 8 to 12: pose the question of the day: nudge two inputs at once, by how much does the output change? 12 to 60: students watch W05V1 and W05V2.

**Hour 2.** 60 to 95: on the board, the two slices, the partial derivatives, the tangent plane and the worked example of section 4 with its halving test. 95 to 120: students read the Session 26 and 27 reading PDFs.

**Hour 3.** 120 to 150: the Task, individually. 150 to 170: Practice A1, B1 and D1 in pairs. 170 to 180: the Keep line and an exit ticket: write the tangent plane of $f=xy$ at $(2,3)$ and estimate $f(2.1,2.9)$ (answer $L=6+3(x-2)+2(y-3)$ and $6.1$; the exact value is $6.09$).

**Board work.** Figure 5.1 drawn by hand; $L$ with the three terms labelled; the two errors and their ratio $4$; the example $xy/(x^2+y^2)$ with the two axes and the line $y=x$.

**Questions.** If $f_x=0$ at a point, what can you say about $f$ along the $x$ direction, and what can you not say? Is $L$ above or below the dome, and why can you tell before computing? Which steps leave $L$ unchanged?

### Day 2: The chain rule, the gradient and the Jacobian

**Hour 1.** 0 to 8: review the exit ticket; ask which steps left $L$ unchanged yesterday. 8 to 60: students watch W05V3, W05V4 and W05V5. Drop a recitation if the block is too long.

**Hour 2.** 60 to 95: on the board, the gradient, $D_uf=\nabla f\cdot u$, the three cases from $\cos\theta$, the level curves, then the Jacobian and the chain rule as a matrix product. 95 to 120: students read W05R1 and the first page of W05E1.

**Hour 3.** 120 to 155: the Task. 155 to 170: Practice A1, B1 and D1. 170 to 180: the Keep line and an exit ticket: for $f=x^2y$ at $(1,1)$ give the steepest rate of increase (answer $\lVert\nabla f\rVert=\lVert(2,1)^\top\rVert=\sqrt5\approx2.236$).

**Board work.** Figure 5.3 (ellipses and arrows); $J_G J_F$ with the shapes written under each matrix; Figure 5.4 with the dashed parallelogram.

**Questions.** Which way is downhill? Why must $u$ be a unit vector? In $J_{G\circ F}$, at which point is $J_G$ evaluated? What does $\det J=0$ say about a robot arm?

### Day 3: The Hessian, second-order Taylor and least squares

**Hour 1.** 0 to 8: review the exit ticket. 8 to 50: students watch W05V6; fast students may add W05V7, which is optional and heavy. 50 to 60: collect questions and state that the Hessian comes from the readings, not from the video.

**Hour 2.** 60 to 95: on the board, restrict to a line to get $\varphi''=\delta^\top H\delta$, state the test, draw the three shapes, then expand $\lVert r+A\delta\rVert^2$. 95 to 120: students read W05R2, W05R3 and section 2 of W05E2.

**Hour 3.** 120 to 155: the Task. 155 to 170: Practice A2, B1 and D1. 170 to 180: the Keep line and an exit ticket: classify $(0,0)$ for $f=x^2-4xy+y^2$ (answer: $AC-B^2=4-16=-12<0$, a saddle).

**Board work.** Figure 5.5 with the sign pattern of the eigenvalues under each panel; the three terms of $g(x+\delta)$; the normal equations from Week 3 written beside $\nabla g=0$.

**Questions.** If $H$ has a zero eigenvalue at a critical point, what do you know? Why does a quadratic need no remainder? Which weight is safer to change, one with $h=0.1$ or one with $h=10$?

### Day 4: Double integrals and polar coordinates

**Hour 1.** 0 to 8: review the exit ticket. 8 to 58: students watch W05V8 and W05V9. 58 to 60: one sentence from each pair on what a double integral adds up.

**Hour 2.** 60 to 95: on the board, slicing and Fubini on a rectangle, the triangle in both orders (Figure 5.7), then the area of a polar cell from two sectors. 95 to 120: students read section 1 of W05R4 and the Session 50 reading.

**Hour 3.** 120 to 155: the Task. 155 to 172: Practice A2, B1, B2 and D1. 172 to 180: the Keep line and an exit ticket: find the area of the quarter disk of radius $4$ by a polar integral (answer $4\pi\approx12.566$).

**Board work.** The sketch of each region before its limits; the two polar cells of Figure 5.8 with their areas; $\int_0^{2\pi}\!\int_0^Rr\,dr\,d\theta=\pi R^2$.

**Questions.** Which variable must have constant limits? What area do you get for a disk of radius $3$ if you forget $r$? Is $\iint(x+y)\,dA$ a product of two integrals?

### Day 5: Change of variables and the Gaussian integral

**Hour 1.** 0 to 8: review the exit ticket. 8 to 55: students watch W05V10 and W05V11. Preview the $e^{-x^2}$ video first, because its content was not checked. 55 to 60: collect questions.

**Hour 2.** 60 to 95: on the board, the linear map and its parallelogram cells (Figure 5.9), the formula with $\lvert\det J\rvert$, then the three steps of the Gaussian integral. 95 to 120: students read W05R4 and W05R5.

**Hour 3.** 120 to 155: the Task. 155 to 172: Practice A2, D1 and E1. 172 to 180: the Keep line and an exit ticket: compute $\int_{-\infty}^{\infty}e^{-2x^2}dx$ (answer $\sqrt{\pi/2}\approx1.2533$).

**Board work.** One cell in the $(u,v)$ plane and its image with both areas; Figure 5.10, the disk, the square and the larger disk; the chain $C(a)\le S(a)\le C(a\sqrt2)$.

**Questions.** If $u$ and $v$ are given in terms of $x$ and $y$, which determinant can you write down, and what do you do with it? Why not use polar coordinates on the square? What does $e^{-9x^2}\le e^{-x^2}$ tell you before any calculation?

### Day 6: Multivariable Calculus checkpoint

**Hour 1.** 0 to 5: read the rules aloud. 5 to 60: students work parts (a), (b) and (c) of the Task, closed notes and no new video.

**Hour 2.** 60 to 80: part (d) and the checks. 80 to 95: students mark their own work against the worked solutions and note the step that failed. 95 to 120: the teacher goes through the common failures while collecting scripts.

**Hour 3.** 120 to 150: the bridge problem, notes allowed. 150 to 170: the cumulative review. 170 to 180: the reflection prompts and each student's repair path.

**Board work.** None until the marking; then the common failures, and the bridge problem's picture of nested ellipses.

**Questions.** Which check did you run in each part? Why is the estimate in (a) exact, and would it be for another step? How would you know in (d) that you had left out $r$?

## Misconceptions and how to meet them

| Misconception | How to detect it | How to fix it |
|---|---|---|
| The other variable is differentiated as well in $f_x$ | A factor of the held variable is missing or has vanished | Ask the student to put a number in place of $y$ first and then differentiate in $x$ |
| The tangent plane is $f_x\Delta x+f_y\Delta y$ | The estimate is far from $f(a,b)$ | Ask them to substitute $(x,y)=(a,b)$ into $L$ and compare with $f(a,b)$ |
| Partial derivatives that exist give a tangent plane | "Both partials are zero, so the surface is flat there" | Evaluate $xy/(x^2+y^2)$ on the line $y=x$ (Day 1, section 6) |
| Any vector may be used in $D_uf=\nabla f\cdot u$ | A rate larger than $\lVert\nabla f\rVert$ | Ask how far a step along the chosen vector moves; normalise |
| The gradient points along the level curve | The tangent line is written with the gradient as its direction | Draw ellipses and walk along one: the height does not change, so the dot product with the velocity is $0$ |
| Jacobians can be multiplied in either order | The shapes do not match, or a substitution check fails | Write $p\times m$ and $m\times n$ under the factors |
| $AC>0$ means a minimum or maximum | $x^2+3xy+y^2$ is called a minimum | Evaluate along $(1,-1)$, where the function is negative |
| $\nabla g=2(Ax-b)$ | The shape of $\nabla g$ differs from the shape of $x$ | Write $m$ and $n$ beside every object |
| $dA=dr\,d\theta$ | A disk of radius $3$ gets area $6\pi$ | Compare the two cells of Figure 5.8 |
| The wrong Jacobian in a change of variables | An area larger than the region's bounding box | Ask which map goes from which variables to which |
| $\int e^{-x^2}dx=\pi$ | The integral is compared with nothing | Bound it: the integrand is at most $1$ on $[-1,1]$ and small outside, so the value is below $3$ |

## Pacing for slow and fast classes

**Slow class.** Keep the core resources and drop W05V7 and the alternative sources. On Day 1, state Theorems 5.2 and 5.5 without proof but keep the counterexample. On Day 2, do sections 1 to 4 and 6 of the Study notes and leave the determinant for Day 4. On Day 3, state the second-derivative test without its proof, and keep the one-line proof of the least-squares gradient. On Day 4, do rectangles, one triangle and the disk; leave the cardioid. On Day 5, state Lemma 5.34 with its picture and skip its proof, but do not skip the three steps of the Gaussian integral, which the Task asks for.

**Fast class.** Use the Go further items. Day 1: the function whose mixed partials differ at the origin. Day 2: the gradient of $\tfrac12x^\top Mx$. Day 3: the converse of the second-derivative test. Day 4: the volume of a ball. Day 5: the integral of $x^2e^{-x^2}$ and the bound for the tails. The bridge problem of Day 6 can be started after Day 3.

**Where the time goes.** Day 2 has three videos of unknown length and two readings, so students may drop the recitations. Day 3 rests on readings, because the Hessian is not in the core videos. Day 5 has the longest argument; protect the board time for the Gaussian integral.

## Questions for discussion and oral checks

1. What does a tangent plane say that the two tangent lines do not? When does it fail to exist although both lines exist?
2. Why is the gradient perpendicular to a level curve? Answer with a picture and with the chain rule.
3. Two maps are applied, first $F$ and then $G$. Which Jacobian is on the left, and how do the shapes tell you?
4. The Hessian at a critical point has eigenvalues $3$ and $0$. What can you say, and what can you not?
5. Why are the level curves of a least-squares loss ellipses, and what makes them long and thin?
6. Where does the factor $r$ in $dA=r\,dr\,d\theta$ come from?
7. Why does the proof of the Gaussian integral need both a square and disks?
8. A change of variables has $\partial(x,y)/\partial(u,v)=-3$. What is the area factor, and what does the sign record?

## Assessment

**Running Day 6.** Students work the four parts of the Task closed-notes in about 75 minutes and mark themselves in about 15. Collect the scripts after the self-marking. The bridge problem and the cumulative review are done with notes allowed.

**Marking.** The Task is worth $20$ marks: $4$ for (a), $4$ for (b), $8$ for (c) and $4$ for (d), as on the day page. A part is secure with at least three quarters of its marks, that is $3$, $3$, $6$ and $3$. The checkpoint is passed with at least $15$ of the $20$ marks and no part below half, that is $2$, $2$, $4$ and $2$. Mark the written steps: in (a) and (d) a wrong method can still give the right number.

**After a failed part.** The student redoes the day named in the repair path, retries a different problem of the same type and is marked on the retry before Week 6 begins. Parts (b) and (c) are the most urgent, because Week 6 builds on the chain rule and on the least-squares gradient. The Task tests Day 4 only through the disk integral, so ask one oral question about it during marking: give the limits of the triangle $0\le y\le x\le1$ in both orders. If most of the class fails the same part, reteach it before starting Week 6.

**Bridge and review.** The bridge problem needs least squares, eigenvalues and singular values from Week 3. If more than a third of the class cannot solve the normal equations there, revisit Week 3, Day 2. The review questions are short and can be set as homework.

## Materials

- Paper, pencils and a whiteboard. A calculator helps with square roots, logarithms and exponentials; all the Tasks can be done by hand.
- Printed copies of Figures 5.1 to 5.10, or the figure script of the week, for the board plans.
- A computer with Python and NumPy for the "Check it by computer" blocks and for the week's computational lab; each block runs on its own.
- The verification script of the week, which recomputes the numbers in the pages, for the teacher's own use.
- The week's reference sheet, the Day 6 marking scheme and the card of the week on one page.

## Resources to preview

The index labels each resource by what was checked. Nothing was watched, so preview every video before you assign it.

- **Metadata checked:** all the core videos, W05V1 to W05V6 and W05V8 to W05V11, and the optional W05V7. Their runtimes are not verified. Note three limits from the table: the page of W05V6 does not mention the Hessian, the session page of W05V10 does not mention the Jacobian determinant, and the content of the $e^{-x^2}$ video in W05V11 was not checked.
- **Content checked:** the readings W05R1, W05R2, W05R4 and W05R5, W05R3 (in part), W05E1 (page 1 only) and W05E2 (section 2). The page counts of the Session 26, 27 and 50 readings are not verified.
- **Unverified candidate:** none in the resource table of this week.
- **Alternative sources W05A1 to W05A6:** their lesson lists or lecture titles were read, and none was watched. Preview any you plan to use; several need a paid certificate or a trial for some materials.
