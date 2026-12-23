# Week 6 teaching guide

For the teacher of Week 6, Matrix Calculus and Computation: five lessons and a checkpoint in six sessions of three hours. The load is medium. Most of the calculus is Week 5 again, written for vectors and matrices, so the new difficulty is bookkeeping: shapes, order of factors and the direction of a computation. Read this guide with the six day pages open; each day page has its own Teacher's notes with a board plan, and the resource table in the week's index says which resources are core and which are optional.

## The week at a glance

Two sentences carry Days 1 to 4: *expand, keep the linear part, read off what multiplies the step*, and *go backwards, multiply the upstream adjoint by the local derivative, add over the uses*. Day 5 carries a third: *the same formula can be exact on paper and fail on a machine*.

| Day | Topic | Core resources | The one idea to leave with |
|---|---|---|---|
| 1 | Vector derivatives and the Jacobian | W06V1, W06V2, W06R1 sections 1.1 to 1.3 | The Jacobian is $m\times n$ and the gradient is a column |
| 2 | Derivatives with respect to a matrix | W06V3, W06R2 | The gradient has the shape of the variable, and it is read off from $\langle G,dW\rangle$ |
| 3 | Chain rule on a computational graph | W06V4, W06R3, W06R1 section 2 | One backward sweep gives every derivative of a scalar output |
| 4 | Backpropagation through a linear layer | W06V5 (first part), W06R4 | $\partial L/\partial W=X^\top G$ and $\partial L/\partial X=GW^\top$ |
| 5 | Stable softmax, streaming softmax, quantization, straight-through estimator | W06R5, W06R6, W06R7, W06R8 | Shift by the maximum; rounding costs at most $S/2$ |
| 6 | Checkpoint | none | Four skills, each with a day to redo |

The resource table gives no runtimes for the videos W06V1 to W06V4. Check the player length before each session. The minute plans below leave a video block of about fifty minutes on Days 1 to 3; adjust it to the real lengths. Day 5 has no required video.

## Learning outcomes

By the end of the week a student can:

1. write the derivative of a vector map as a Jacobian with the right shape, derive $\nabla(x^\top Ax)=(A+A^\top)x$ and test a derivative with central differences;
2. find a gradient with respect to a matrix by writing the first-order change as an inner product, and use the shape rule to catch a transposed answer;
3. draw a computational graph, run the forward and reverse passes by hand and explain why reverse order is cheap for a scalar loss;
4. derive and use the backward pass of a linear layer, with a bias and a ReLU, and show that squared loss gives the Week 5 least-squares gradient;
5. compute a softmax and a log-sum-exp without overflow, run the streaming update, apply the affine quantizer with its error bound and take a straight-through step.

## Before the week: prerequisite check

Give these five questions on paper at the start of Day 1, eight minutes, no notes. They use Weeks 1, 2, 4 and 5.

1. Find the gradient of $f(x,y)=x^2y+y^3$ at $(1,2)$.
2. Find the Jacobian of $F(x,y)=(xy,\;x+y)$ at $(2,3)$.
3. $A$ is $3\times4$ and $B$ is $4\times2$. Give the shape of $AB$, the number of multiplications it takes and an expression for $(AB)^\top$.
4. For $A=\begin{pmatrix}1&0\\0&1\\1&1\end{pmatrix}$ and $b=(1,2,3)^\top$ write $\nabla\lVert Ax-b\rVert^2$ and evaluate it at $x=0$.
5. Simplify $\ln(e^ae^b)$. What does double precision give for $1+10^{-20}$?

<details markdown="1">
<summary>Answers</summary>

1. $(2xy,\;x^2+3y^2)^\top=(4,13)^\top$.
2. $\begin{pmatrix}y&x\\1&1\end{pmatrix}=\begin{pmatrix}3&2\\1&1\end{pmatrix}$.
3. $3\times2$; $3\cdot4\cdot2=24$ multiplications; $(AB)^\top=B^\top A^\top$.
4. $2A^\top(Ax-b)$, which at $0$ is $-2A^\top b=(-8,-10)^\top$.
5. $a+b$; exactly $1$, because $10^{-20}$ is far below the unit roundoff.

</details>

If three or more students miss question 1 or question 2, spend fifteen minutes on partial derivatives and the Jacobian (Week 5, Days 1 and 2) before Day 1, because the week starts exactly there. If question 3 is missed, revise matrix shapes and counts (Week 2, Day 4) before Day 2. If question 4 is missed, send those students to Week 5, Day 3 before Day 4, which reproduces that gradient. If question 5 is missed, revise the logarithm rules (Week 1, Day 1) and rounding (Week 4, Day 5) before Day 5.

## Day-by-day teaching plan

Each session is three hours. The default pattern is a short opening, the video or reading, the board, the Task and a check.

### Day 1: Vector derivatives and the Jacobian

**Hour 1.** 0 to 8: the prerequisite check. 8 to 12: pose the question of the day: when a vector moves a little, what object carries the step to the change in the output? 12 to 60: students watch W06V1 and W06V2.

**Hour 2.** 60 to 95: on the board, the linear map, the $m\times n$ shape, the gradient as a column, then $\nabla(x^\top Ax)$ and Example 1 with its non-symmetric matrix. 95 to 120: students read W06R1, sections 1.1 to 1.3.

**Hour 3.** 120 to 150: the Task, individually. 150 to 170: Practice A1, B1 and D1 in pairs. 170 to 180: the Keep line and an exit ticket: find $\nabla(x^\top Ax)$ at $(2,3)$ for $A=\begin{pmatrix}0&1\\0&0\end{pmatrix}$ (answer $(3,2)^\top$).

**Board work.** Figure 6.1 drawn by hand as a square becoming a parallelogram; $f(x+h)\approx f(x)+Jh$ with the three shapes written underneath; the expansion of $(x+h)^\top A(x+h)$.

**Questions.** What are the dimensions of $J$, and how do you know? What does column $j$ of $J$ tell you? If you replace $A$ by $A^\top$, what happens to $x^\top Ax$ and to its gradient?

### Day 2: Derivatives with respect to a matrix

**Hour 1.** 0 to 8: review the exit ticket. 8 to 60: students watch W06V3. It is the most abstract video of the week; if the class is lost, stop it and use W06R1 section 1.2 with W06R2.

**Hour 2.** 60 to 95: on the board, the inner product in both forms, the definition of the gradient, then $u^\top Wv$ with the trace step circled and the squared error as its application. 95 to 120: students read W06R2.

**Hour 3.** 120 to 150: the Task. 150 to 170: Practice A1, B1 and D1. 170 to 180: the Keep line and an exit ticket: for $u=(1,1)^\top$ and $v=(2,0)^\top$ give $\nabla_W(u^\top Wv)$ (answer $\begin{pmatrix}2&0\\2&0\end{pmatrix}$).

**Board work.** Figure 6.2 as a column times a row; the table of four gradients from section 5 of the Study notes, filled in as each is derived; the shape of $W$ written beside every answer.

**Questions.** Why must the gradient have the shape of $W$? If $df=\operatorname{tr}(M\,dW)$, is the gradient $M$ or $M^\top$? For which shapes of $W$ does the shape test fail to catch a transpose?

### Day 3: Chain rule on a computational graph

**Hour 1.** 0 to 8: review the exit ticket. 8 to 55: students watch W06V4. 55 to 60: each pair writes one sentence on what flows backwards.

**Hour 2.** 60 to 95: on the board, Figure 6.3 built node by node, the reverse rule, the two contributions at $y$, then the neuron of Figure 6.4 and the count of multiplications. 95 to 120: students read W06R3 and section 2 of W06R1.

**Hour 3.** 120 to 155: the Task. 155 to 172: Practice A1, B1 and D1. 172 to 180: the Keep line and an exit ticket: for $f=(x+y)^2$ with the node $p=x+y$, run the reverse pass at $(1,2)$ (answer $\bar p=6$, $\bar x=\bar y=6$).

**Board work.** Forward values above the nodes, local derivatives on the arrows, adjoints below; the two costs $2n^2$ and $n^3+n^2$ with $n=1000$.

**Questions.** What would $\bar y$ be if one arrow were forgotten? Why can $\bar x$ not be computed first? What must be kept from the forward pass?

### Day 4: Backpropagation through a linear layer

**Hour 1.** 0 to 8: review the exit ticket. 8 to 68: students watch the first hour or so of W06V5. Stop at a chapter boundary; the video is much longer than the block.

**Hour 2.** 68 to 100: on the board, $Y_{ik}=\sum_jX_{ij}W_{jk}$, the derivation of $X^\top G$ by entries, the proof by the inner product and the two-layer example of Figure 6.5. 100 to 120: students read W06R4.

**Hour 3.** 120 to 150: the Task. 150 to 170: Practice A2, B1 and D1. 170 to 180: the Keep line and an exit ticket: $X$ is $8\times3$ and $W$ is $3\times2$; give the shapes of $\partial L/\partial W$ and $\partial L/\partial X$ and the multiplications for both (answer $3\times2$, $8\times3$, $96$ in total).

**Board work.** The shapes of $X$, $W$, $Y$ and $G$ before any formula; Figure 6.5 with the backward row filled from right to left; the Week 5 gradient written beside $X^\top G$.

**Questions.** Which of $X$ and $W$ does each gradient need? What does the ReLU mask do to a unit that is off? Where does the factor $2$ enter?

### Day 5: Stable softmax, streaming softmax, quantization and the straight-through estimator

**Hour 1.** 0 to 8: review the exit ticket. 8 to 40: students read W06R5 and sections 2 and 3 of W06R6. 40 to 60: on the board, the failure of $e^{710}$, the shift and Example 1.

**Hour 2.** 60 to 80: on the board, the streaming update and Example 3. 80 to 95: students read sections 2.1 and 3 of W06R7 and section 4 of W06R8. 95 to 120: the quantizer, the staircase of Figure 6.7, the error bound and the table of Example 5.

**Hour 3.** 120 to 155: the Task. 155 to 172: Practice A1, B1, D1 and E1. 172 to 180: the Keep line and an exit ticket: compute $\operatorname{lse}(100,100,100)$ (answer $100+\ln3\approx101.0986$).

**Board work.** The three overflow thresholds of Figure 6.6; the old sum being rescaled; the sawtooth of the error with the clipped regions; $w$ and $y$ side by side for the straight-through steps.

**Questions.** Why the maximum and not another constant? What is the rescaling factor when the new entry is below the maximum? Where is the derivative of the rounding step nonzero?

### Day 6: Matrix Calculus and Computation checkpoint

**Hour 1.** 0 to 5: read the rules aloud. 5 to 60: students work the four parts of the Task, closed notes and no new video.

**Hour 2.** 60 to 75: students mark their own work against the worked solutions and note the step that failed. 75 to 95: the teacher goes through the common failures. 95 to 120: the bridge problem, steps 1 to 3, notes allowed.

**Hour 3.** 120 to 140: the bridge problem, steps 4 and 5. 140 to 165: the cumulative review. 165 to 180: the reflection prompts and each student's repair path.

**Board work.** None until the marking; then the graph of part (b) with its adjoints, and the three shifted exponents of bridge step 4.

**Questions.** Which check did you run in each part? Is $\max x+\ln n$ always the value of $\operatorname{lse}(x)$? Why can you find the rise in the loss in bridge step 3 without the data $y$?

## Misconceptions and how to meet them

| Misconception | How to detect it | How to fix it |
|---|---|---|
| The Jacobian of $f:\mathbb{R}^n\to\mathbb{R}^m$ is $n\times m$ | The product $Jh$ is not defined | Ask for the shape of $h$ and of the change in $f$, then of the matrix between them |
| $\nabla(x^\top Ax)=2Ax$ for every $A$ | A non-symmetric $A$ gives an answer that a finite difference rejects | Expand a $2\times2$ case by hand and compare with $(A+A^\top)x$ |
| The gradient with respect to $W$ is $x\,r^\top$ | The answer cannot be subtracted from $W$ | Use a non-square $W$ and write its shape beside the answer |
| Factors inside a matrix product may be swapped like numbers | Shapes stop matching | Allow only the cyclic move inside a trace, $\operatorname{tr}(PQ)=\operatorname{tr}(QP)$ |
| A node used twice gets one adjoint term | The reverse pass disagrees with direct differentiation | Count the arrows out of every node before the pass |
| The backward pass needs nothing from the forward pass | Local derivatives are left as letters | List the stored values beside the graph |
| $\partial L/\partial X=W^\top G$ | The product is not defined when $n$, $d$, $m$ differ | Write all four shapes, then choose the only product that fits |
| The softmax can be shifted by any constant with equal safety | Subtracting the minimum of $(0,800)$ still overflows | Ask what the largest exponent is after the shift |
| $\operatorname{lse}(x)$ is computed without adding $m$ back | A value below $\max x$ | Apply the bound $\operatorname{lse}(x)\ge\max x$ |
| The error bound $S/2$ holds for every input | A clipped value has a larger error | Compare $r$ with the ends of the grid first |
| The straight-through gradient is the derivative | "The slope of rounding is $1$" | Draw the staircase and ask for the slope of one step |

## Pacing for slow and fast classes

**Slow class.** Keep the core resources and drop the alternative sources. On Day 1, state Proposition 6.7 without proof. On Day 2, skip the proof of Lemma 6.11 and the trace problem C1. On Day 3, state Theorem 6.20 without proof and keep the worked graph. On Day 4, derive the two formulas by entries and leave the inner-product proof as reading; show the two-layer example on the board instead of setting it. On Day 5, keep the shift, the streaming update and the error bound, and give one straight-through step only.

**Fast class.** Use the Go further items. Day 1: the Jacobian of $x/\lVert x\rVert$. Day 2: the gradient of $g(Wx)$ for a general $g$. Day 3: forward mode on Example 1. Day 4: $\tanh$ in place of the ReLU. Day 5: the streaming weighted sum. Lab 3 can be started after Day 3.

**Where the time goes.** Day 2 is the abstract one. Day 4 has a long video, so split it and leave the second part as optional. Day 5 has four readings and four ideas; protect the board time for the shift by the maximum, which the Task and Week 10 both use.

## Questions for discussion and oral checks

1. What does the Jacobian do to a small step, and why does that fix its shape?
2. Why is $(A+A^\top)x$ the gradient of $x^\top Ax$, and when may you write $2Ax$?
3. Why does a gradient from one training example have rank at most one?
4. In a graph, why are contributions added and not multiplied when a value is used twice?
5. Why is reverse order cheaper than forward order for a loss with many inputs? When is it not?
6. Which forward values must a linear layer keep for its backward pass?
7. A colleague computes $\operatorname{lse}(1000,999)$ and gets infinity. What happened and what do they change?
8. The error of a quantizer is $0.4$ with $S=0.5$. What do you conclude?

## Assessment

**Running Day 6.** Students work the four parts of the Task closed-notes in about 60 minutes and mark themselves in about 15. Collect the scripts after the self-marking. The bridge problem and the cumulative review are done with notes allowed.

**Marking.** The Task is worth $20$ marks: $4$ for (a), $8$ for (b), $4$ for (c) and $4$ for (d), as on the day page. A part is secure with at least three quarters of its marks, that is $3$, $6$, $3$ and $3$. The checkpoint is passed with at least $15$ of the $20$ marks and no part below half, that is $2$, $4$, $2$ and $2$.

**After a failed part.** The student redoes the day named in the repair path, retries a different problem of the same type and is marked on the retry before Week 7 begins. The Task does not test Days 2 and 4 directly, so ask two oral questions during marking: the shape and formula of $\nabla_W\lVert Wx-y\rVert^2$, and the two gradients of a linear layer. If most of the class fails the same part, reteach it before starting Week 7.

**Bridge and review.** The bridge problem needs least squares from Week 3, rounding from Week 4 and the gradient from Week 5. If more than a third of the class cannot do its first two steps, revisit Day 4, section 8. The review questions are short and can be set as homework.

## Materials

- Paper, pencils and a whiteboard. A calculator with exponentials and natural logarithms for Days 3 and 5.
- Printed copies of Figures 6.1 to 6.8 for the board plans.
- A computer with Python and NumPy for the code blocks in the lessons and for the week's computational lab; each block runs on its own.
- The verification script of the week, which recomputes the numbers in the pages, for the teacher's own use.
- The week's reference sheet, the Day 6 marking scheme and the card of the week on one page.

## Resources to preview

The index labels each resource by what was checked. Nothing was watched, so preview every video before you assign it.

- **Metadata checked:** all the videos, W06V1 to W06V8. The runtimes of the 18.S096 parts are not verified. W06V5 runs 2 h 25 min as displayed on the author's page, and its video page did not load when it was checked. The content of W06V8 was not inspected, and it goes into hardware detail.
- **Content checked:** the readings W06R1 to W06R10. Note the limits in the table: W06R3 was checked at section level, W06R10 at abstract and introduction level, and W06R8 is about stochastic binary neurons, not weight quantization.
- **Content checked at heading level only:** W06R11.
- **Unverified candidate:** none in the resource table of this week.
- **Alternative sources W06A1 to W06A10:** their lesson lists or lecture titles were read, and none was watched. Preview any you plan to use; several need a paid certificate or a trial for some materials.
