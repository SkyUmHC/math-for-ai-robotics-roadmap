# Week 11 teaching guide

For the teacher of Week 11, Optimization: five lessons and a checkpoint in six sessions of three hours. The load is medium. Read this guide with the six day pages open; each day page has its own Teacher's notes with a board plan, and the resource table in the week's index says which resources are core and which are optional.

## The week at a glance

One sentence carries the whole week: *a training step is an update rule, and you can predict what it will do*. On a quadratic the error of gradient descent is a linear recurrence whose factors come from the eigenvalues of the Hessian. The rest of the week changes one thing at a time: a memory, noise, a penalty, a constraint.

| Day | Topic | Core resources | The one idea to leave with |
|---|---|---|---|
| 1 | Convexity, gradient descent, step size | W11V1, W11R1 | The largest eigenvalue limits the step, the smallest limits the speed |
| 2 | Momentum | W11V2, W11R5 | A velocity remembers past gradients, and the iterate may overshoot |
| 3 | Minibatch gradients and Adam | W11V3, W11R5 | A batch gradient is right on average; an Adam step ignores gradient scale |
| 4 | Bias-variance, regularization, soft-thresholding | W11V4, W11R3, W11R4 | A little bias can lower the error, and $\ell_1$ gives exact zeros |
| 5 | Lagrange multipliers and KKT | W11V5, W11R2, W11R4 | At a constrained minimum the way down is blocked |
| 6 | Checkpoint | none | Four skills, each with a day to redo |

## Learning outcomes

By the end of the week a student can:

1. test a quadratic for convexity, derive $e_{k+1}=(I-\eta H)e_k$, and give the range of step sizes, the best step and its rate;
2. carry out momentum steps with parameter and velocity kept apart, and explain overshoot from the roots of a second-order recurrence;
3. show that a sample gradient is unbiased, compute its variance, and take Adam steps with bias correction;
4. split a mean squared error into squared bias and variance, solve the $\ell_2$ and $\ell_1$ problems, and name the prior behind each penalty;
5. solve a small constrained problem with a multiplier or with the KKT conditions, and take projected-gradient steps.

## Before the week: prerequisite check

Give these five questions on paper at the start of Day 1, eight minutes, no notes.

1. Find the gradient and the Hessian of $f(x,y)=3x^2+2xy+y^2$.
2. Find the eigenvalues and eigenvectors of $\begin{pmatrix}3&1\\1&3\end{pmatrix}$.
3. For which numbers $a$ does $x_{k+1}=ax_k$ tend to $0$ from every start? What do $a=-0.7$ and $a=1.2$ do?
4. Which multiple $w$ of $a=(1,2,2)^\top$ is closest to $b=(3,0,3)^\top$?
5. A random number is $1$ or $5$, each with probability $\tfrac12$. Find its mean and variance.

<details markdown="1">
<summary>Answers</summary>

1. $\nabla f=(6x+2y,\ 2x+2y)^\top$ and $H=\begin{pmatrix}6&2\\2&2\end{pmatrix}$.
2. $4$ with $(1,1)^\top$ and $2$ with $(1,-1)^\top$.
3. Exactly when $\lvert a\rvert < 1$. With $-0.7$ the values change sign at every step and die out; with $1.2$ they grow without bound.
4. $w=a^\top b/a^\top a=9/9=1$.
5. Mean $3$, variance $4$.

</details>

If three or more students miss question 1, revise the gradient and the Hessian (Week 5, Days 2 and 3) before Day 1. If question 2 is missed, revise eigenvalues (Week 3, Day 4); Days 1 and 2 rest on it. If question 3 is missed, revise difference equations (Week 7, Day 4) before Day 1. If question 4 is missed, revise projection and least squares (Week 3, Days 1 and 2) before Day 4. If question 5 is missed, spend ten minutes on mean and variance before Day 3; the lesson defines both, but it moves quickly.

## Day-by-day teaching plan

Each session is three hours. The default pattern is a short opening, the video, the board, the reading, the Task and a check. The resource table gives no runtime for most videos, so check the length in the player before each session. The plans reserve 50 minutes for a lecture unless they say otherwise. If a lecture runs longer, take the time from the reading and set the rest of the reading as homework.

### Day 1: Convexity, gradient descent and step size

**Hour 1.** 0 to 8: the prerequisite check. 8 to 12: pose the question of the day: you walk downhill in steps, so how long may a step be? 12 to 62: students watch W11V1.

**Hour 2.** 62 to 95: on the board, the chord definition of convexity, the narrow valley, $\nabla f=He$, the error recurrence and the graph of the contraction factor against $\eta$. 95 to 120: students read W11R1, sections 3.1 and 9.3. Convergence-rate proofs are outside the week, so tell them to skim those.

**Hour 3.** 120 to 155: the Task. 155 to 170: Practice A2, B1 and D1 in pairs. 170 to 180: the Keep line and an exit ticket: for $H=\operatorname{diag}(1,3)$ give the range of $\eta$, the best step and its rate (answer: $0 < \eta < \tfrac23$, $\eta^*=\tfrac12$, rate $\tfrac12$).

**Board work.** Figures 11.1 and 11.2. Keep $e_{k+1}=(I-\eta H)e_k$ visible all week.

**Questions.** Which direction of the valley limits the step, and which limits the speed? What happens when the factor $1-\eta\lambda$ is negative? When is a point with zero gradient not a minimum?

### Day 2: Momentum

**Hour 1.** 0 to 8: review the exit ticket. 8 to 58: students watch W11V2. 58 to 62: each pair writes down what problem momentum is meant to fix.

**Hour 2.** 62 to 95: on the board, Worked example 1 as a table, the velocity as a weighted sum, then the second-order recurrence and Figure 11.3. 95 to 120: students read the momentum part of "SGD and bells and whistles" in W11R5 and note how its form differs from Definition 11.11.

**Hour 3.** 120 to 155: the Task. 155 to 170: Practice A1, B1 and D1. 170 to 180: the Keep line and an exit ticket: with $\beta=0.8$, $g_1=5$ and $g_2=-3$, find $v_1$ and $v_2$ (answer $5$ and $1$: the velocity still points the old way).

**Board work.** Two labelled columns, velocity and parameter. Write the order of the two updates above them.

**Questions.** The gradient changed sign; why does $\theta$ still move the same way? Which roots give a sign change? When is momentum slower than plain descent?

### Day 3: Minibatch gradients and the Adam step

**Hour 1.** 0 to 8: review the exit ticket. 8 to 58: students watch W11V3. 58 to 62: say that the lecture does not cover Adam, which comes from the reading and the board.

**Hour 2.** 62 to 95: on the board, Worked example 1 (three sample gradients, their mean, the three pair means), the noise floor and a table of $m,v,\hat m,\hat v$ for two Adam steps. 95 to 120: students read "Per-parameter adaptive learning rate methods" in W11R5; fast readers add Algorithm 1 of W11R6.

**Hour 3.** 120 to 155: the Task, with a calculator. 155 to 170: Practice A1, B1 and D1. 170 to 180: the Keep line and an exit ticket: a sample gradient has variance $12$; what is the variance of a batch of $4$ drawn with replacement (answer $3$)? Which way and how far does the first Adam step move $\theta$ when $g=-7$, $\eta=0.01$ and $\varepsilon$ is negligible (answer: up by $0.01$)?

**Board work.** Figure 11.5 for the noise floor and Figure 11.6 for the two effects of Adam's formulas. Write "right on average" next to the word unbiased.

**Questions.** If one sample moves you too far, why is the method still sound? What would Adam do if the loss were multiplied by $1000$? Why does a constant step not converge?

### Day 4: Bias-variance, regularization and soft-thresholding

**Hour 1.** 0 to 8: review the exit ticket. 8 to 68: students watch W11V4, up to 60 minutes.

**Hour 2.** 68 to 100: on the board, the three-line decomposition, the curves of Figure 11.7, the two penalised objectives of Figure 11.8 and one row of the ISTA table. 100 to 120: students read the assigned sections of W11R3 and the "Example: ISTA" slides of W11R4.

**Hour 3.** 120 to 155: the Task. 155 to 170: Practice A2, B2 and E1. 170 to 180: the Keep line and an exit ticket: find $S_{0.5}(-2)$ and $S_{0.5}(0.3)$, and minimise $\tfrac12(w-3)^2+w^2$ (answers $-1.5$, $0$ and $1$).

**Board work.** Draw $\tfrac12(w-z)^2+\lambda\lvert w\rvert$ and move $z$ until the minimum leaves zero.

**Questions.** Why can a biased rule beat an unbiased one? Where does the kink go when the penalty is $\ell_2$? Why is the ISTA threshold $\eta\lambda$ and not $\lambda$?

This is the heaviest day. If it overruns, swap W11V4 for the shorter W11V6 and have students read about regularization only.

### Day 5: Lagrange multipliers and KKT conditions

**Hour 1.** 0 to 8: review the exit ticket. 8 to 58: students watch W11V5. 58 to 62: pose the question: what replaces "the gradient is zero" on a fence?

**Hour 2.** 62 to 95: on the board, Figure 11.9 and $\nabla f=\lambda\nabla h$, then the four KKT conditions and the case table of Worked example 3. 95 to 120: students read W11R2, section 5.5, and the KKT slides of W11R4. W11V7 is optional and belongs outside the session.

**Hour 3.** 120 to 155: the Task. 155 to 170: Practice A2, B1 and D1. 170 to 180: the Keep line and an exit ticket: minimise $(w+2)^2$ subject to $w\ge0$ and give the multiplier (answer $w=0$, $\mu=4$).

**Board work.** Figures 11.9 and 11.10. Write the inequality as $g\le0$ before any derivative is taken.

**Questions.** What would a multiplier of zero mean for an equality constraint? What does a negative $\mu$ tell you? Why is clipping the unconstrained minimiser not enough?

### Day 6: Optimization checkpoint

**Hour 1.** 0 to 5: read the rules aloud. 5 to 50: students work the four parts of the Task, closed notes and no new video. 50 to 65: they mark their own work against the worked solutions and note the step that failed.

**Hour 2.** 65 to 90: go through the common failures, collect scripts and ask each student the oral question on momentum. 90 to 135: the bridge problem, notes allowed.

**Hour 3.** 135 to 170: the cumulative review. 170 to 180: the reflection prompts and each student's repair path.

**Board work.** None until the marking; then the common failures and the two views of step 5 of the bridge problem.

**Questions.** Where did $A^\top$ come from in (a)? What does the multiplier in (c) measure? Why is one answer in (d) exactly zero?

## Misconceptions and how to meet them

| Misconception | How to detect it | How to fix it |
|---|---|---|
| The smallest eigenvalue limits the step | The range is written as $\eta < 2/\lambda_{\min}$ | Substitute a step from that range into the factor of the largest eigenvalue |
| A negative factor means divergence | A factor of $-0.8$ is called unstable | Iterate three steps and watch the size |
| $(\kappa-1)/(\kappa+1)$ is the rate for any step | It is quoted before a step is chosen | Ask for both factors at a given $\eta$ |
| A step count may be rounded down | An answer such as $20.6$ becomes $20$ | Compute the factor after that many steps |
| $\beta$ multiplies the parameter | The first velocity differs from the first gradient | Two columns, and $v_0=0$ written in |
| Overshoot means momentum has failed | A sign change is reported as an error | Draw the shrinking envelope of Figure 11.3 and iterate on |
| Unbiased means accurate | One sample gradient is treated as the full gradient | List every sample gradient and their mean |
| Adam uses $m_t$ and $v_t$ directly | The first step is about three times $\eta$ | Compute $\hat m_1$ and $\hat v_1$ and compare them with $g_1$ |
| The ISTA threshold is $\lambda$ | The limit changes when the step changes | Derive the step from the one-variable problem |
| An $\ell_2$ penalty produces zeros | Small weights are set to zero by hand | Divide a small number by $1+\lambda$ |
| Any stationary point of the Lagrangian is the minimum | A negative $\mu$ is kept | Check all four KKT conditions aloud |
| Clip the unconstrained minimiser | Worked example 4 is answered with $(1,0.2)$ | Evaluate $f$ there and at $(1,0.7)$ |

## Pacing for slow and fast classes

**Slow class.** Keep the core resources and drop the alternative sources. On Day 1, prove only that a positive semidefinite Hessian puts the graph above its tangent planes. On Day 2, do the tables and the window for complex roots, and leave the other proofs as reading. On Day 3, state the variance for replacement only and the noise floor without its derivation. On Day 4, keep the decomposition, soft-thresholding and the two priors. On Day 5, keep the multiplier, the case table and one projected step.

**Fast class.** Use the Go further items and the stretch problems C1. The computational lab, about 90 minutes after Day 5, is a good extension: Lab 1 can be done after Day 1, Labs 2 and 3 after Day 3, and Labs 4 and 5 after Day 4.

**Where the time goes.** Day 4 has the longest video and two readings. Day 3 has two separate ideas, and Adam has no university video, so protect the board time for it. Days 3 and 4 need calculator work. No answer key was found for an $\ell_1$ or KKT problem set, so check your own answers to any extra problem you set.

## Questions for discussion and oral checks

1. Why does the quadratic model tell you something about losses that are not quadratic?
2. Two losses differ only by a factor of $1000$. What must change in gradient descent, and what in Adam?
3. Momentum amplifies some gradient components and damps others. Which, and why?
4. What is the difference between an unbiased gradient and an accurate one? Between an unbiased estimator and a good one?
5. Why does a corner in the penalty produce exact zeros?
6. What does a penalty strength have in common with a Lagrange multiplier?
7. ISTA and projected gradient look alike. What is the shared pattern?
8. You are given a point that a solver returned. How do you test it without running the solver again?

## Assessment

**Running Day 6.** Students work the four parts of the Task closed-notes in about 45 minutes and mark themselves in about 15. Collect the scripts after the self-marking. The bridge problem and the cumulative review are done with notes allowed.

**Marking.** The Task is worth $20$ marks: $8$ for (a) and $4$ each for (b), (c) and (d), as on the day page. A part is secure with at least three quarters of its marks, that is $6$, $3$, $3$ and $3$. The checkpoint is passed with at least $15$ of the $20$ marks and no part below half, that is $4$, $2$, $2$ and $2$. A final answer without working earns at most half of a part.

**After a failed part.** The student redoes the day named in the repair path ((a) Day 1, (b) Day 3, (c) Day 5, (d) Day 4), retries a different problem of the same type and is marked on the retry before Week 12 begins. The Task does not test momentum (Day 2), so ask one oral question about it during marking: with $\beta=0.9$ and a steady gradient the long-run step is ten times the plain step, and the velocity can carry the parameter past the minimiser. If most of the class fails the same part, reteach it before moving on.

**Bridge and review.** The bridge problem needs least squares and eigenvalues from Week 3, the Hessian from Week 5 and difference equations and Euler's method from Week 7. If more than a third of the class cannot write the error recurrence, revisit Day 1, Sections 4 and 5.

## Materials

- Paper, pencils and a whiteboard. A calculator for Days 1, 3, 4 and 6.
- Printed copies of Figures 11.1 to 11.10, or the figure script of the week, for the board plans.
- A computer with Python and NumPy for the "Check it by computer" blocks and for the week's computational lab.
- The verification script of the week, which recomputes the numbers in the pages, for the teacher's own use.
- The week's reference sheet, the Day 6 marking scheme and the card of the week on one page.

## Resources to preview

The index labels each resource by what was checked. Nothing was watched, so preview every video before you assign it.

- **Content checked (transcript, slide or page text read):** W11V1, W11V2, W11V3, W11V5 and the optional W11V7 (transcripts); W11V4 (slides only, the video was not reviewed); W11R3, W11R4 and W11R5 (W11R5 at section level).
- **Metadata checked:** the optional W11V6, W11R1 (page numbers from the table of contents), W11R2 and the optional W11R6 (abstract only).
- **Unverified candidate:** none in the resource table of this week.
- **Alternative sources W11A1 to W11A11:** their lesson lists, lecture titles or preview flags were read, and none was watched. W11A2 and W11A4 are free; for W11A3 free audit is not confirmed; the others need payment or a trial for some or all materials. Preview any you plan to use.
- **Known gaps:** no university video covers Adam, and the Lecture 25 transcript does not mention it. Soft-thresholding has no lecture of its own, so it comes from the CMU slides. The solved multiplier problems of MIT 18.02SC Session 39 are metadata checked, and no answer key was found for an $\ell_1$ or KKT set.
