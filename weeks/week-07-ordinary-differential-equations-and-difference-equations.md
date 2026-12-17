# Week 7. Ordinary Differential Equations and Difference Equations

18 hours in six sessions. Load: medium. Builds on: Week 1 (complex numbers), Week 3 (eigenvalues), Week 4 (Taylor series and Euler's method for integrals).

## Why this week matters

**Why learn it.** A robot, a controller, a physics simulation, and a recurrent layer all update themselves step by step. Their behaviour is an ODE or a difference equation, and its eigenvalues decide whether it stays stable.

**Where it is used.** A feedback loop that holds a robot steady, the time step of a simulation, and layers that carry a state from one token to the next.

## Overall purpose

Show that the behaviour of a system that updates itself, whether continuously ($x'=Ax$) or in steps ($x_{k+1}=Ax_k$), is decided by the eigenvalues of $A$. Students solve first- and second-order equations, rewrite a second-order equation as a first-order system, find solutions with eigenvalues and the matrix exponential, and compare the two stability tests: the real part of $\lambda$ must be negative for an ODE, and $|\lambda|$ must be below one for a difference equation. The week ends with Euler and Runge-Kutta methods, where the step size itself decides whether a simulation is stable.

**Scope and fit:** MIT 18.03SC (Differential Equations) supplies the clips and notes for Days 1, 2, and 5. Gilbert Strang's 18.06SC lectures 22 and 23 supply difference equations and the matrix exponential, which match a Strang-based Week 3. 18.03SC never states the Euler stability condition $|1+h\lambda|<1$, so one segment of Strang's 18.086 supplies it. Forcing functions, Laplace transforms, nonlinear phase portraits, and partial differential equations are outside this week.

## Connecting the mathematics to examples

- **Robot state update and feedback stability.** A state estimate or a controlled joint is $x_{k+1}=Ax_k$ or $x'=Ax$. Whether it settles is the eigenvalue test of Days 2 to 4.
- **Simulation step size.** Day 5 shows a step size that is too large turns a decaying solution into a growing one.
- **Recurrent and state-space layers.** A layer that updates a hidden state as $h_{k+1}=Ah_k+Bu_k$ is Day 4's equation with an input. Week 17 unrolls it into a convolution.
- **Diffusion sampling as ODE solving.** Generating a sample can be done by integrating an ODE in steps; fewer steps mean more error (Day 5). One sentence only.

## Resources

All pages inspected on 13 December 2026. The 18.03SC clips are excerpts of older lecture videos; their lengths are taken from clip bounds in the page source and are not displayed to the viewer. OCW pages for 18.03SC and 18.06SC show no runtimes; "transcript ends" is a lower bound.

| ID | Resource and assigned portion | Role | Access and runtime | Verification |
|---|---|---|---|---|
| W07V1 | MIT 18.03SC (Mattuck), "Solutions to Constant Coefficient Linear First Order ODE's". [Clip](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/resources/solutions-to-constant-coefficient-linear-first-order-odes/) | Core, Day 1 | Free. About 8 minutes (clip bounds) | Content checked (transcript read; it starts mid-lecture) |
| W07V2 | 18.03SC, "First Order Autonomous Equations". [Clip](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/resources/first-order-autonomous-equations/) | Core, Day 1 | Free. About 14 minutes | Content checked |
| W07V3 | 18.03SC, "Constant Coefficient Second Order Homogeneous DE's". [Clip](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/resources/constant-coefficient-second-order-homogeneous-des/) | Core, Day 1 | Free. About 12 minutes | Content checked |
| W07V4 | 18.03SC, "Complex Roots: Underdamping". [Clip](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/resources/complex-roots-underdamping/) | Core, Day 1 | Free. About 15 minutes | Metadata checked |
| W07V5 | 18.03SC, "Matrix Methods Introduction, First Example". [Clip](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/resources/matrix-methods-introduction-first-example/) | Core, Day 2 | Free. About 30 minutes | Content checked |
| W07V6 | 18.03SC, "Complex Eigenvalues: Example". [Clip](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/resources/complex-eigenvalues-example/) | Core, Day 2 | Free. About 12 minutes | Content checked |
| W07V7 | MIT 18.06SC (Strang), Lecture 23, "Differential Equations and exp(At)". [Lecture](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/resources/lecture-23-differential-equations-and-exp-at/) | Core, Day 3 | Free. Transcript ends 50:52 | Content checked (stability when every eigenvalue has negative real part) |
| W07V8 | 18.06SC, Lecture 22, "Diagonalization and Powers of A". [Lecture](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/resources/lecture-22-diagonalization-and-powers-of-a/) | Core, Day 4 | Free. Transcript ends 51:48 | Content checked (stable when $\lvert\lambda\rvert<1$; Fibonacci, about minutes 34-47) |
| W07V9 | 18.03SC, "Euler's Method" ([clip](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/resources/eulers-method/)) and "Better Methods" ([clip](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/resources/better-methods/)) | Core, Day 5 | Free. About 9 and 21 minutes | "Euler's Method": metadata checked. "Better Methods": content checked (transcript segment) |
| W07V11 | MIT 18.086 (Strang, Spring 2006), Lecture 1, "Difference Methods for Ordinary Differential Equations", from about minute 27 to the end. [Lecture](https://ocw.mit.edu/courses/18-086-mathematical-methods-for-engineers-ii-spring-2006/resources/lecture-1-difference-methods-for-ordinary-differential-equations/) | Core (segment), Day 5 | Free. Transcript ends 44:36 | Content checked. It gives $U_{n+1}=(1+a\Delta t)U_n$, requires $\lvert1+a\Delta t\rvert<1$, and finds the limit $a\Delta t=-2$ for real negative $a$. It is the only source found for this condition |
| W07V12 | MIT 18.085 (Strang, Fall 2008), Lecture 10, "Finite Differences in Time", first 16 minutes. [Lecture](https://ocw.mit.edu/courses/18-085-computational-science-and-engineering-i-fall-2008/resources/lecture-10-finite-differences-in-time/) | Optional, Day 5 | Free. Transcript ends 54:56 | Content checked. Forward Euler spirals out on a rotation; backward Euler spirals in |
| W07R1-R5 | 18.03SC notes: "Solution to the Constant Coefficient First Order Equation" (3 pp.), "The Characteristic Polynomial" (3), "The Companion Matrix" (4), "Complex Eigenvalues" (5), "Trace-Determinant Diagram" (3). Links in the same order: [R1](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/resources/mit18_03scf11_s8_1text/), [R2](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/resources/mit18_03scf11_s12_2btext/), [R3](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/resources/mit18_03scf11_s32_9text/), [R4](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/resources/mit18_03scf11_s33_7text/), [R5](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/resources/mit18_03scf11_s34_5text/) | Core, Days 1-2 | Free | Content checked (R2 and R4 checked at heading or opening level) |
| W07R6-R8 | 18.06SC lecture summaries for Lectures 23 ([5 pp.](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/resources/mit18_06scf11_ses2-10sum/)) and 22 ([4 pp.](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/resources/mit18_06scf11_ses2-9sum/)); 18.03SC ["The Exponential Matrix"](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/resources/mit18_03scf11_s35_7text/) (4 pp.) | Core, Days 3-4 | Free. Replaces Strang's paid textbook sections | Content checked for "The Exponential Matrix". Summaries: metadata checked (page counts) |
| W07R9 | 18.03SC, "Further Numerical Methods" ([4 pp.](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/resources/mit18_03scf11_s3_5text/)); optional "Errors in Euler's Method" ([4 pp.](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/resources/mit18_03scf11_s3_4text/)) | Core, Day 5 | Free | "Further Numerical Methods": content checked. It states orders 1, 2, 4, and that RK2 is the trapezoid rule and RK4 is Simpson's rule |
| W07E1 | Rush, "The Annotated S4": the sections "Discrete-time SSM: The Recurrent Representation" and "Tangent: A Mechanics Example" only. [Page](https://srush.github.io/annotated-s4/) | Optional, example only | Free | Content checked for those two sections |
| W07E2 | Brunton (University of Washington), "Stability and Eigenvalues [Control Bootcamp]". [YouTube](https://www.youtube.com/watch?v=h7nJ6ZL4Lf0) | Optional, example only | Free. 19:30 on a search listing | Metadata checked |
| W07E3 | Song, "Generative Modeling by Estimating Gradients of the Data Distribution", section "Probability flow ODE". [Blog post](https://yang-song.net/blog/2021/score/) | Optional, one sentence only | Free | Metadata checked |

**Solved practice (all free MIT OCW PDFs, page counts checked).** 18.03SC practice problems with solutions: [Practice Problems 10 (second order)](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/resources/mit18_03scf11_rec_08s13_sol/), the [stability quiz answer](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/resources/mit18_03scf11_s10_4quiza/), [Problem Set 8 Part I solutions](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/resources/mit18_03scf11_ps8_s33s/), [Practice Problems 34 solutions](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/resources/mit18_03scf11_rec_24s34_sol/), Practice Problems 35 on matrix exponentials ([problems](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/resources/mit18_03scf11_rec_24s35/), [solutions](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/resources/mit18_03scf11_rec_24s35_sol/)), [Practice Problems 3 on Euler, solutions](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/resources/mit18_03scf11_rec_03s3_sol/), and [Problem Set Part I](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/resources/mit18_03scf11_ps1_s3s/). 18.06SC lecture 22 and 23 problems with solutions: [lecture 22](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/resources/mit18_06scf11_ses2-9sol/) and [lecture 23](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/resources/mit18_06scf11_ses2-10sol/).

## Alternative video sources (not YouTube)

Video lectures on other platforms that can replace or supplement the YouTube portions of the same days. Nothing in this table was watched. The YouTube portions above stay the main plan.

| ID | Platform, course and link | Days it can replace, and topic | Access | Verification |
|---|---|---|---|---|
| W07A1 | MathWorks (Strang), "Differential Equations and Linear Algebra" videos: [6.4 matrix exponential](https://www.mathworks.com/videos/differential-equations-and-linear-algebra-64-the-matrix-exponential-expat-117473.html); [3.3c eigenvalues and stability](https://www.mathworks.com/videos/differential-equations-and-linear-algebra-33c-eigenvalues-and-stability-2-by-2-matrix-a-117456.html); [2.1 second-order equations](https://www.mathworks.com/videos/differential-equations-and-linear-algebra-21-second-order-equations-117375.html) | Day 3: matrix exponential. Day 2: stability test for x' = Ax. Day 1: second-order equations, oscillation | Free to view as far as the research could see | Content checked from the page descriptions. My own script got HTTP 403 from these pages, so I could not re-check them |
| W07A2 | Coursera (HKUST, Chasnov), "Differential Equations for Engineers". [Course](https://www.coursera.org/learn/differential-equations-engineers) | Day 1: Euler method, first- and second-order equations, the three root cases. Day 2: systems of linear ODEs, eigenvalues, phase portraits, stability | Enroll free; materials need a paid Certificate or trial | Content checked (lesson list read). Not watched |
| W07A3 | Coursera (HKUST, Chasnov), "Numerical Methods for Engineers". [Course](https://www.coursera.org/learn/numerical-methods-engineers) | Day 5: Euler and Runge-Kutta methods, systems of ODEs, adaptive stepping. No difference-equation lecture (Day 4) and no step-size stability | Enroll free; materials need a paid Certificate or trial | Content checked (lesson list read). Not watched |
| W07A4 | Coursera (University of Sydney, Introduction to Advanced Calculus). [Course](https://www.coursera.org/learn/introduction-to-advanced-calculus). Lectures: Module 4: "Using the Matrix Exponential to Solve Differential Equations (part 1)" (14 min), "(part 2)" (24 min), "Introduction to Simultaneous Differential Equations" (22 min). | Day 3: matrix exponential. Day 2: systems of ODEs. Content inferred from titles | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |
| W07A5 | Coursera (BITS Pilani, Differential Equations and Applications). [Course](https://www.coursera.org/learn/differential-equations-and-applications-dea). Lectures: Module 10: "Definition of e^At and d(e^At)/dt" (5 min), "Some Results About e^At" (2 min), "Diagonalization of a Matrix" (5 min), "Eigenvalues and Eigenvectors" (5 min), "Fundamental Theorem for Linear Systems" (5 min), "Solving an Initial Value Problem" (2 min). | Day 3: $e^{At}$ by diagonalization (very short clips; a second source, not a primary one) | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |
| W07A6 | Coursera (HKUST, Chasnov, Matrix Algebra for Engineers). [Course](https://www.coursera.org/learn/matrix-algebra-engineers). Lectures: Week 4: "Matrix Diagonalization \| Lecture 35" (10 min), "Matrix Diagonalization Example \| Lecture 36" (15 min), "Powers of a Matrix \| Lecture 37" (6 min), "Powers of a Matrix Example \| Lecture 38" (7 min). | Day 3: diagonalization. Day 4: powers $A^k$ (partial: the page does not show the $\lvert\lambda\rvert<1$ criterion; "Matrix Exponential" here is a reading, not a video) | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |
| W07A7 | Coursera (KAIST, Differential Equations Part III: Systems of Equations). [Course](https://www.coursera.org/learn/differential-equations-part-iii-systems-of-equations). Lectures: "4-4 Linear Systems 1" (6 min), "4-5 Linear Systems 2" (21 min), "5-1 Linear Systems 3" (15 min), "5-2 Linear Systems 4" (12 min). | Day 2: stability of $x'=Ax$ (continuous time; useful as the contrast case for Day 4) | Enroll free; materials need a paid Certificate or trial | Metadata checked (title only). Not watched |
| W07A8 | Coursera (University of Michigan, The Finite Element Method for Problems in Physics). [Course](https://www.coursera.org/learn/finite-element-method). Lectures: Module 11: "11.07. Time discretization; the Euler family - I" (23 min), "11.08. Time discretization; the Euler family - II" (10 min), "11.16. Stability of the time-discrete single degree of freedom systems" (23 min). | Day 5: Euler steps and their stability (finite-element framing, one model equation; about 1 hour in all) | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |

**Known gaps.** 18.03SC never states $\lvert1+h\lambda\rvert<1$, so the 18.086 segment bridges it; that lecture is a graduate numerics course and its statement is for real negative $a$, so the rotation case comes from the 18.085 clarification or from your own calculation (Day 5). OCW clip pages display no runtimes. There is no worked solution set for Euler stability itself: the Day 5 task is self-made. The 18.03SC "Introduction to Systems" video (about 38 minutes) is too long for Day 1 or 2 and is not assigned.

## Week 7. Daily study: Days 1-3

### Day 1 First- and Second-Order ODEs and the State Form

**Watch:** W07V1-V4 (about 50 minutes in total). **Read:** W07R1-R3. Practice: Practice Problems 10 with solutions.

**Task.** (a) Solve $x'=-3x$, $x(0)=2$, and find the time for $x$ to halve. (b) For $x'=x(1-x)$ find the equilibria and decide the stability of each from the sign of the slope of the right-hand side there. (c) Solve $x''+3x'+2x=0$ from its characteristic equation, then write it as a first-order system for $(x,v)$ with $v=x'$ and find the eigenvalues of the system matrix. (d) For $x''+2x'+5x=0$ find the roots and describe the motion.

**Check.** (a) $x=2e^{-3t}$, halving time $\frac{\ln2}{3}\approx0.231$. (b) Equilibria $0$ (slope $+1$, unstable) and $1$ (slope $-1$, stable). (c) Roots $-1,-2$. The system matrix is $\begin{bmatrix}0&1\\-2&-3\end{bmatrix}$, with the same eigenvalues $-1$ and $-2$. (d) Roots $-1\pm2i$: oscillation of angular frequency $2$ under a decaying envelope $e^{-t}$.

**Keep:** The four solutions and the sentence "the system matrix's eigenvalues are the characteristic roots".

### Day 2 Systems $x'=Ax$ and the Trace-Determinant Test

**Watch:** W07V5 and W07V6. **Read:** W07R4 and W07R5. Practice: Problem Set 8 Part I with solutions.

**Task.** (a) For $A=\begin{bmatrix}0&1\\-2&-3\end{bmatrix}$ give the trace and determinant and decide stability. (b) For $B=\begin{bmatrix}-1&2\\-2&-1\end{bmatrix}$ find the eigenvalues and describe the solution. (c) For the rotation $C=\begin{bmatrix}0&1\\-1&0\end{bmatrix}$ find the eigenvalues and say what the solution does. (d) State the trace-determinant condition for stability of a $2\times2$ system and check it on $A$ and $B$.

**Check.** (a) Trace $-3$, determinant $2$: stable node. (b) $-1\pm2i$: a stable spiral. (c) $\pm i$: a rotation that neither grows nor decays. (d) Stable if and only if trace $<0$ and determinant $>0$: $A$ ($-3$, $2$) and $B$ ($-2$, $5$) both satisfy it.

**Keep:** The four classifications, with eigenvalues written next to each.

### Day 3 The Matrix Exponential

**Watch:** W07V7. **Read:** W07R6 and the 18.03SC "Exponential Matrix" notes. Practice: 18.06SC lecture 23 problems and solutions.

**Task.** (a) For $A=\begin{bmatrix}0&1\\-2&-3\end{bmatrix}$ and $u(0)=(1,0)^\top$ find $u(t)=e^{At}u(0)$ by eigenvectors. (b) Verify $u'(0)=Au(0)$. (c) What is $\lim_{t\to\infty}u(t)$, and which eigenvalue dominates the late behaviour? (d) For the nilpotent $N=\begin{bmatrix}0&1\\0&0\end{bmatrix}$ compute $e^{Nt}$ from the series.

**Check.** (a) The eigenvectors are $(1,-1)^\top$ for $-1$ and $(1,-2)^\top$ for $-2$; writing $u(0)=2(1,-1)^\top-(1,-2)^\top$ gives $u(t)=\big(2e^{-t}-e^{-2t},\;-2e^{-t}+2e^{-2t}\big)^\top$. (b) $u'(0)=(0,-2)^\top=Au(0)$. (c) The limit is $0$; the slower decay $e^{-t}$ (eigenvalue $-1$) dominates. (d) $N^2=0$, so $e^{Nt}=I+Nt=\begin{bmatrix}1&t\\0&1\end{bmatrix}$.

**Keep:** The closed form, the check, and the stability statement "all eigenvalues have negative real part".

## Week 7. Daily study: Days 4-6

### Day 4 Difference Equations

**Watch:** W07V8. **Read:** the Lecture 22 summary (W07R6-R8). Practice: 18.06SC lecture 22 problems and solutions.

**Task.** (a) Write the Fibonacci recurrence $F_{k+1}=F_k+F_{k-1}$ as $x_{k+1}=Ax_k$ with $x_k=(F_k,F_{k-1})^\top$. Compute $A^{10}$ and read off $F_{10}$. (b) Find the eigenvalues of $A$ and the long-run ratio $F_{k+1}/F_k$. (c) For $M=\begin{bmatrix}0.5&0.2\\0.1&0.4\end{bmatrix}$ find the eigenvalues and say whether $x_{k+1}=Mx_k$ settles. (d) For $x_{k+1}=0.5x_k+1$ find the fixed point and the condition on the coefficient for convergence.

**Check.** (a) $A=\begin{bmatrix}1&1\\1&0\end{bmatrix}$ and $A^{10}=\begin{bmatrix}89&55\\55&34\end{bmatrix}$, so $F_{10}=55$. (b) $\frac{1\pm\sqrt5}2$; the ratio tends to $\frac{1+\sqrt5}2\approx1.618$. (c) $0.6$ and $0.3$, both below one in magnitude: it settles to $0$. (d) The fixed point is $\frac{1}{1-0.5}=2$; convergence needs $|a|<1$.

**Keep:** The matrix power, the two stability rules side by side (ODE: real part below zero; difference equation: magnitude below one), and the link to the Week 12 transition matrix.

### Day 5 Euler and Runge-Kutta Methods, and Stability of the Step

**Watch:** W07V9 and the W07V11 segment. **Read:** W07R9. Practice: Practice Problems 3 (Euler) with solutions.

**Task.** (a) For $x'=-2x$, $x(0)=1$, take one Euler step of size $h=0.1$ and compare with the exact $e^{-0.2}$. (b) One step of the improved Euler (RK2, Heun) method with the same $h$: predict $\tilde x=0.8$, then average the slopes. Compare its error with Euler's. (c) For $x'=-5x$ find the Euler multiplier $1-5h$ for $h=0.2$, $0.3$, $0.5$. For which $h$ is the method stable? (d) For the rotation $x'=\begin{bmatrix}0&1\\-1&0\end{bmatrix}x$ the Euler multiplier has eigenvalues $1\pm ih$. Find the growth per step and the growth over about $63$ steps of size $0.1$ (one revolution).

**Check.** (a) Euler gives $0.8$; exact $0.8187$; error $0.0187$. (b) Heun gives $1+0.05(-2-1.6)=0.82$; error $0.0013$. (c) Multipliers $0$, $-0.5$, $-1.5$. Stable when $|1-5h|<1$, that is $0<h<0.4$. (d) Growth $\sqrt{1+h^2}=1.00499$ per step and about $1.37$ over $63$ steps: forward Euler spirals outward for every $h$, even though the true solution is a pure rotation.

**Keep:** The four results and the rule "a step size can be stable for one equation and unstable for another".

### Day 6 Differential and Difference Equation Checkpoint

Closed notes. No new video. Repair path: if (a) fails, redo Day 2; (b), Day 4; (c), Day 5; (d), Day 1; then retry a different problem of the same type.

**Task.** (a) For $A=\begin{bmatrix}-2&0\\0&1\end{bmatrix}$ find the eigenvalues and state whether $x'=Ax$ is stable. (b) For $x_{k+1}=Bx_k$ with $B=\begin{bmatrix}0.5&0\\0&-1.2\end{bmatrix}$, is the system stable? Why? (c) Euler is applied to $x'=-10x$. For which $h$ is it stable? (d) Write $y''+4y=0$ as a first-order system and find its eigenvalues.

**Check.** (a) Eigenvalues $-2$ and $1$: unstable because of the positive one. (b) Unstable: $|-1.2|>1$ even though $0.5$ decays. (c) $|1-10h|<1$ gives $0<h<0.2$. (d) The matrix $\begin{bmatrix}0&1\\-4&0\end{bmatrix}$ has eigenvalues $\pm2i$, a pure oscillation of frequency $2$.

**Keep:** Corrected answers, with the failed step named.

---
