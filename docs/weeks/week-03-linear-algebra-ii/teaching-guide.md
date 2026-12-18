# Week 3 teaching guide

For the teacher of Week 3, Linear Algebra II. This is a heavy week: five lessons and a checkpoint in six sessions of three hours, and the sources cover more than the sessions can hold. Read this guide with the six day pages open; each day page has its own Teacher's notes with a board plan, and the resource table in the week's index says which videos are core and which are optional.

## The week at a glance

Week 3 turns the vocabulary of Week 2 into the working tools of data analysis. One sentence carries the week: *find the closest point, and make the error perpendicular*. Day 1 states it for a line. Day 2 states it for a column space and gets the normal equations. Day 3 builds perpendicular columns so the same problem becomes triangular. Days 4 and 5 turn to what a matrix does when applied repeatedly (eigenvalues) and to what it does at its largest and smallest (singular values, approximation and conditioning).

| Day | Topic | Core resources | The one idea to leave with |
|---|---|---|---|
| 1 | Orthogonal projection | W03V1, W03V2, W03R1 | The error is perpendicular to the subspace, and that makes the projection the closest point |
| 2 | Least squares as projection | W03V3, W03V4, W03R2 | The normal equations are "the error is perpendicular to every column" |
| 3 | Gram-Schmidt and QR | W03V5, W03V6, W03R3 | Subtract the projections onto the earlier $q$'s, then normalise; $R$ stores the dot products |
| 4 | Eigenvalues, rotation, powers | W03V7, W03V8, W03R4 | Along an eigenvector the matrix is a number, so $A^k$ acts by $\lambda^k$ |
| 5 | SVD, low rank, conditioning | W03V9, W03V10, W03R5 | Singular values are square roots of eigenvalues of $A^\top A$; the first dropped one is the Eckart-Young error |
| 6 | Checkpoint | none | Four skills, each with a day to redo |

Video time from the resource table: Day 1 has $48{:}51+9{:}51=58{:}42$, Day 2 has $48{:}05+8{:}04=56{:}09$, Day 3 has $49{:}10+10{:}00=59{:}10$, Day 4 has $51{:}23+9{:}07=60{:}30$ and Day 5 has $47{:}16+11{:}36=58{:}52$. Days 1 to 3 and Day 5 fit the sixty-minute video block; Day 4 runs half a minute over. Days 4 and 5 are the heaviest in content. Day 4 carries eigenvalues, diagonalisation, complex eigenvalues and powers in one session, and Day 5 carries the SVD, Eckart-Young and conditioning, with three figures.

## Learning outcomes

By the end of the week a student can:

1. project a vector onto a line and onto a column space, with the checks $a\cdot e=0$ and $A^\top e=0$;
2. set up and solve a least-squares problem through the normal equations, including a model such as $C+Dt^2$ that is linear in its unknowns;
3. apply Gram-Schmidt, write $A=QR$, and use $R\hat{x}=Q^\top b$;
4. find eigenvalues and eigenvectors of a $2\times2$ matrix, including complex pairs, and use them to compute $A^kx$ and to decide whether $x_{k+1}=Ax_k$ settles;
5. compute singular values from $A^\top A$, state Eckart-Young, give the error of the best rank-$k$ approximation, and turn a condition number into bits of lost accuracy.

## Before the week: prerequisite check

Give these five questions on paper at the start of Day 1, five minutes, no notes. They use school algebra and the Weeks 1 and 2 notation only.

1. Solve $x+2y=5$, $3x-y=1$.
2. Find the length of $u=(2,-1,2)^\top$ and its dot product with $(1,2,0)^\top$.
3. Compute $\begin{pmatrix}1&0&2\\0&1&-1\end{pmatrix}\begin{pmatrix}1\\2\\3\end{pmatrix}$.
4. Solve $x^2-4x+3=0$, and find the modulus of $3+4i$.
5. What is the rank of $\begin{pmatrix}1&2\\2&4\end{pmatrix}$, and which vector spans its null space?

<details markdown="1">
<summary>Answers</summary>

1. Add the first equation to twice the second: $7x=7$, so $x=1$ and $y=2$. Check: $1+4=5$ and $3-2=1$.
2. The length is $\sqrt{4+1+4}=3$ and the dot product is $2-2+0=0$ (the vectors are perpendicular).
3. $(1+0+6,\;0+2-3)^\top=(7,-1)^\top$.
4. $(x-1)(x-3)=0$, so $x=1$ or $x=3$; the modulus is $\sqrt{9+16}=5$.
5. Rank $1$ (the second row is twice the first); the null space is spanned by $(-2,1)^\top$.

</details>

If three or more students miss question 2 or 3, spend ten minutes of Day 1 on dot products and on a matrix times a vector as a combination of columns (Week 2, Days 1 and 2), because the whole week uses both. If many miss question 4, revise quadratics and the modulus on the board before Day 4, which uses both for eigenvalues and complex numbers. If question 5 is missed, send those students back to Week 2, Day 5 before Day 2, because the normal equations rest on rank and null spaces. If question 1 is missed, give the students problem A1 of Day 2 only after a short elimination refresher, since the normal equations are a $2\times2$ system.

## Day-by-day teaching plan

Each session is three hours. The default pattern is a short opening, the videos, the reading, the Task, and a check. The times below are a default; video times come from the resource table of the index.

### Day 1: Orthogonal projection

**Hour 1.** 0 to 8: the prerequisite check. 8 to 13: pose the day's question: given a point in the air and a line on the ground, where is the point directly below it? 13 to 60: students watch W03V1 (48:51 in the table). It will run about two minutes into the second hour.

**Hour 2.** 60 to 62: finish W03V1. 62 to 72: W03V2 (9:51). 72 to 95: derive the projection on the board, by calculus and then by Pythagoras, and work the three-dimensional example of the Study notes. 95 to 120: students read W03R1.

**Hour 3.** 120 to 150: the Task, individually. 150 to 170: Practice A1, A2 and D1 in pairs. 170 to 180: the Keep line and an exit ticket: project $b=(5,5)^\top$ onto $a=(2,1)^\top$ (answer $p=(6,3)^\top$, $e=(-1,2)^\top$).

**Board work.** Figure 3.1 drawn by hand; the quadratic $\lVert b-xa\rVert^2$ with its minimum; the equation $a\cdot e=0$ circled; the matrix $aa^\top$ next to the number $a^\top a$.

**Questions.** What are the sign and rough size of $\hat{x}$ from the picture? What happens to $p$ if $a$ is doubled? Why can $\lVert p\rVert$ never exceed $\lVert b\rVert$? What is the projection matrix of a line in $\mathbb{R}^3$, and what is its trace?

### Day 2: Least squares as projection

**Hour 1.** 0 to 10: review the exit ticket and ask which fact of Day 1 will be needed today. 10 to 58: students watch W03V3 (48:05). 58 to 60: one sentence from each pair: "the error is perpendicular to every column".

**Hour 2.** 60 to 68: W03V4 (8:04). 68 to 95: on the board, derive the normal equations from the picture of a tilted plane, then prove that $A^\top A$ is invertible when the columns are independent. 95 to 120: students read W03R2; meanwhile the teacher checks that each student's $A$ has a column of ones.

**Hour 3.** 120 to 155: the Task. 155 to 172: Practice B1 (orthogonal columns) and D1 in pairs, and one more line fit chosen by the students. 172 to 180: the Keep line and an exit ticket: write $A^\top A$ for a line fit at $t=0,1,2,3,4$ (answer $\begin{pmatrix}5&10\\10&30\end{pmatrix}$).

**Board work.** The $(t,y)$ plane with vertical errors (Figure 3.2); the plane picture with $b$, $p$ and $e$; the two checks $\sum e_i=0$ and $t\cdot e=0$.

**Questions.** If the data lie exactly on a line, what is $e$? What does the first row of the normal equations say about the residuals? What goes wrong if two columns of $A$ are proportional? Is $y=C+Dt^2$ a linear problem, and in what sense?

### Day 3: Gram-Schmidt and the QR factorisation

**Hour 1.** 0 to 8: review the exit ticket. 8 to 57: students watch W03V5 (49:10). 57 to 60: ask what $Q^\top Q$ is.

**Hour 2.** 60 to 70: W03V6 (10:00). 70 to 100: Gram-Schmidt on the board with Example A (fractions only), recording $R$ as the numbers appear; the proof of orthogonality in two lines. 100 to 120: students read W03R3, noting that it has no $QR$ statement; that comes from the lecture and from the Study notes.

**Hour 3.** 120 to 155: the Task. 155 to 170: Practice A2 (read off $R$) and B1 (least squares by $QR$), with a comparison against the normal equations. 170 to 180: the Keep line and an exit ticket: orthogonalise $a_1=(0,2)^\top$, $a_2=(1,1)^\top$ (answer $q_1=(0,1)^\top$, $q_2=(1,0)^\top$, $R=\begin{pmatrix}2&1\\0&1\end{pmatrix}$).

**Board work.** Figure 3.3; $A=QR$ written with the dot products in $R$; the cancellation $R^\top R\hat{x}=R^\top Q^\top b$.

**Questions.** Why is $R$ upper triangular? What does a zero remainder mean? Why is $QQ^\top$ not the identity for a tall $Q$? What does it cost to give up the normal equations?

### Day 4: Eigenvalues, rotation, and powers

**Hour 1.** 0 to 8: review the exit ticket; open with the question "which directions does a matrix leave alone?". 8 to 59: students watch W03V7 (51:23). 59 to 60: pause.

**Hour 2.** 60 to 69: W03V8 (9:07). 69 to 95: on the board, derive $\lambda^2-(\operatorname{tr}A)\lambda+\det A=0$ and run Example 1 through to $A^3x$. 95 to 120: students read W03R4, subsection on complex eigenvalues; the teacher draws a spiral for complex eigenvalues and asks what changes when $\lvert\lambda\rvert$ crosses $1$.

**Hour 3.** 120 to 160: the Task. 160 to 172: Practice A1, B1 and D1. 172 to 180: the Keep line and an exit ticket: eigenvalues of $\begin{pmatrix}2&0\\1&3\end{pmatrix}$ (answer $2$ and $3$, read off the diagonal because the matrix is triangular).

**Board work.** Figure 3.4 on the board: circle, ellipse, two dashed lines; the expansion $x=c_1v_1+c_2v_2$ and the formula $A^kx$; the trace and determinant check.

**Questions.** What are the eigenvalues of a projection (Day 1) and of a reflection? What does $\lambda=0$ say? Which eigenvalue decides the long-run direction? Why must complex eigenvalues of a real matrix come in conjugate pairs?

### Day 5: The SVD, low-rank approximation, and conditioning

**Hour 1.** 0 to 8: review the exit ticket. 8 to 55: students watch W03V9 (47:16). It recaps the SVD briefly and assumes it is known, so tell students that the Study notes carry the definition and that the lecture is for the Eckart-Young part. 55 to 60: collect questions.

**Hour 2.** 60 to 72: W03V10 (11:36). 72 to 100: derive $\sigma_i=\sqrt{\lambda_i(A^\top A)}$ and work Example 1 to $A_1$, with the sum-of-squares check. 100 to 120: students read the assigned portion of W03R5, including the condition-number slides.

**Hour 3.** 120 to 155: the Task. 155 to 172: Practice A2 (reading a spectrum), B1 (the bound attained) and D1. 172 to 180: the Keep line and an exit ticket: singular values of $\begin{pmatrix}1&1\\0&0\end{pmatrix}$ (answer $\sqrt2$ and $0$; the matrix has rank $1$).

**Board work.** Figure 3.5 (circle to ellipse); the three-line derivation of the SVD; Figure 3.7 (two nearly parallel lines); Figure 3.6 shown at the end as the payoff.

**Questions.** What are the singular values of a rotation, and of a diagonal matrix? What is the condition number of an orthogonal matrix? Why is the Eckart-Young error the first dropped singular value, not the last kept one? Why does solving the normal equations lose more accuracy than $QR$?

### Day 6: Linear Algebra II checkpoint

**Hour 1.** 0 to 5: read the rules aloud. 5 to 60: students work parts (a) and (b) of the Task, closed notes, with no new video.

**Hour 2.** 60 to 120: parts (c) and (d), closed notes.

**Hour 3.** 120 to 150: students mark their own work against the worked solutions, noting the step that failed. 150 to 170: the teacher marks a sample and collects the scripts. 170 to 180: students start the bridge problem or the review, or note their repair path.

**Board work.** None until marking; then the common failures.

**Questions.** Which check did you run in each part? Which step of the failed part would you redo first? What would $\sigma_2$ have been if the matrix had been $\operatorname{diag}(3,-5)$?

## Misconceptions and how to meet them

| Misconception | How to detect it | How to fix it |
|---|---|---|
| The projection formula divides by $\lVert a\rVert$ | The computed $p$ is longer than $b$ | Have the student apply the length check $\lVert p\rVert\le\lVert b\rVert$ themselves, then redo the division by $a^\top a$ |
| $\hat{x}$ and $p$ are the same thing | The student reports two numbers $C$, $D$ as the "fitted values" | Ask for the length of each vector: $\hat{x}$ has two entries, $p$ has one per data point |
| $A^\top$ can be cancelled in the normal equations | The student writes $A\hat{x}=b$ or inverts a $3\times2$ matrix | Use Worked example 2 of Day 2: $\hat{x}$ solves the normal equations but $A\hat{x}$ is not $b$ |
| Gram-Schmidt on unnormalised vectors | The new vector is not perpendicular in the dot-product check | Show that $(q\cdot a)\,q$ is a projection only when $\lVert q\rVert=1$; use Practice D1 of Day 3 |
| Eigenvalues come from the echelon form | The claimed eigenvalues fail the trace check | Ask which single matrix $A-\lambda I$ the row operations were done on; run the trace and determinant check |
| A real matrix must have real eigenvalues | The student says a rotation "has no eigenvalues" | Distinguish eigenvalues from real eigenvectors; show the negative discriminant and $e^{\pm i\theta}$ |
| Stability means $\lambda<1$ | The student calls $\lambda=-4$ stable | Plot the first few terms of $(-4)^k$; test $\lvert\lambda\rvert$ and use the modulus for complex numbers |
| Singular values are the eigenvalues of $A^\top A$ | The sum-of-squares check fails | Show $\sum\sigma_i^2=\sum a_{ij}^2$ with the square roots, on $A=\begin{pmatrix}1&2\\2&1\end{pmatrix}$ |
| The Eckart-Young error is the last kept singular value | The quoted error is $\sigma_k$ or a sum | Write $A-A_k=\sum_{i>k}\sigma_iu_iv_i^\top$ and ask for its largest stretch |

## Pacing for slow and fast classes

Week 3 is a heavy week, and the sources carry more than the sessions can hold. Use the following adjustments.

**Slow class.** Keep the core resources and drop the optional ones (W03V8b, W03V11, W03V12, W03V13 and the alternative sources). Day 1 is the foundation: do not move on until every student can run both checks of the Task. On Day 2, cover the normal equations and Worked example 1 first, and leave the invertibility proof and the projection matrix for the second half of the session. On Day 3, do Example A and the least-squares application, and leave $QR$ for a three-column matrix to students who finish. On Day 4, drop diagonalisation (Section 4 of the Study notes) and keep the coefficient method $A^kx=c_1\lambda_1^kv_1+c_2\lambda_2^kv_2$ and the complex eigenvalues. On Day 5, keep the singular values, the statement of Eckart-Young with its example and the condition number with the bit count; leave the proofs of the spectral norm and of the bound. The rest can go to Day 7, which is free.

**Fast class.** Add the Go further items. Day 2: the slope formula $\hat{D}=\sum(t_i-\bar{t})(y_i-\bar{y})/\sum(t_i-\bar{t})^2$. Day 3: the product of orthogonal matrices and the projection $QQ^\top$. Day 4: the scaled rotation and its spiral, and the Fibonacci problem C1. Day 5: the nearest singular matrix and the optional resources. Students who finish early can try the checkpoint's bridge problem on Day 5.

**Where the time goes.** Day 4 has the heaviest video block (the table gives $51{:}23$ for W03V7 and $9{:}07$ for W03V8). If the class is behind, watch W03V7 only and use the written lesson for powers. Day 5's W03V9 assumes the SVD is known; if the class is behind, skip it and teach Eckart-Young from the Study notes.

## Questions for discussion and oral checks

1. Why is the closest point on a line the one whose error is perpendicular to the line? Answer with a picture and with an equation.
2. Why do the residuals of a line fit sum to zero? What would it mean if they did not?
3. When is $A^\top A$ not invertible, and what does the least-squares answer look like then?
4. What does the factorisation $A=QR$ record that Gram-Schmidt computed anyway?
5. A matrix has eigenvalues $0.9$ and $-1.1$. What happens to $A^kx$, and does the answer depend on $x$?
6. What is the picture of the singular values of a $2\times2$ matrix?
7. Two sets of data differ by $1\%$ and the solutions differ by $100\%$. What does that say about the matrix, and what does it say about the right-hand side?
8. Why can a very small singular value be a sign of trouble in one problem and be harmless in another?

## Assessment

**Running Day 6.** Students work the four parts of the Task closed-notes in the first two hours, with no new video. Collect the scripts after the self-marking stage. The bridge problem and the cumulative review are done with notes allowed, in class if there is time or afterwards.

**Marking.** The Task is worth $20$ marks: $4$ for (a), $6$ for (b), $4$ for (c) and $6$ for (d), as in the day page. A part is secure with at least three quarters of its marks, that is $3$, $5$, $3$ and $5$ marks (rounding $4.5$ up). The checkpoint is passed with at least $15$ of the $20$ marks and no part below half, that is $2$, $3$, $2$ and $3$ marks. Mark the checks as carefully as the numbers: a student who solved (b) but did not verify $A^\top e=0$ was lucky. Record the step that failed as well as the part.

**After a failed part.** The student redoes the day named in the repair path, retries a different problem of the same type before the next week begins, and is marked on the retry. Note that the repair path of the plan lists Days 1, 2, 4 and 5; Day 3 is repaired through part (b) when a student used $QR$, and the checkpoint does not test it separately, so ask one oral question about $QR$ (question 4 of the oral checks below) during marking. If most of the class fails the same part, reteach it first, and use the failure to decide what to cut from Week 5, which uses least squares for the gradient of $\lVert Ax-b\rVert^2$.

**Bridge and review.** The bridge problem needs complex numbers in polar form (Week 1) and the four fundamental subspaces (Week 2). If more than a third of the class cannot do part (i), schedule a short revision of polar form before Week 7 and Week 16; if part (ii) fails, revisit the left null space.

## Materials

- Paper, pencils and a whiteboard. Calculators are optional; all the checks are done by hand with small integers or simple fractions.
- Printed copies of Figures 3.1 to 3.7, or the figure scripts, for the board plans.
- A computer with Python and numpy for the optional "Check it by computer" blocks; each block runs on its own.
- The verification script of the week, which recomputes every number in the lessons, for the teacher's own use.
- The Day 6 marking scheme and the card of the week on one page.

## Resources to preview

The index labels each resource by what was checked. Preview the following before assigning them, because their content was not read.

- **Metadata checked:** W03V2 (9:51), W03V4 (8:04), W03V6 (10:00), W03V8 (9:07), W03V10 (11:36), the optional W03V13 (17:16), the 18.065 Lecture 6 option of W03V11 (53:34), and W03E1 (abstract only). Watch or read them yourself before the session, and check that each matches the Study notes of its day. W03V8 supports Lecture 22 and is the only video on powers of a matrix in the core plan.
- **Unverified candidate:** none in the resource table of this week.
- **Alternative sources W03A1 to W03A12:** the table says that nothing in them was watched. Preview any you plan to use. Several are behind a paid certificate or a trial, and the free audit of some courses is not confirmed.
- **Content checked, but note the limits:** W03V9 recaps the SVD briefly and assumes it is known, W03R3 has no $QR$ factorisation (the statement comes from W03V5), and W03E2 does not mention eigenvalues (the link comes from W03V8).
