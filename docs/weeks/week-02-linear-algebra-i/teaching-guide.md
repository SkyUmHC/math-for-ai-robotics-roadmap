# Week 2 teaching guide

For the teacher of Week 2, Linear Algebra I. This is a heavy week: five new lessons and a checkpoint in six sessions of three hours. Read it with the six day pages open; each day page has its own Teacher's notes with a board plan.

## The week at a glance

Week 2 turns vectors and matrices into tools students can calculate with, and it keeps asking two questions: what does a matrix do to vectors, and what does it cost? The thread of the week is one sentence: the columns of a matrix are where the basis vectors go. It explains the column picture of a product (Day 2), the rows and columns of an elimination matrix (Day 3), the columns of a product (Day 4) and the column space (Day 5).

| Day | Topic | Core resources | The one idea to leave with |
|---|---|---|---|
| 1 | Vectors, dot product, norms | W02V2, W02R1 (W02V1 if time allows) | The cosine formula, and that $\ell_0$ is a count and not a norm |
| 2 | Matrices as maps, row and column pictures | W02V3, W02R2 | $Ax$ is a combination of the columns |
| 3 | Gaussian elimination and pivots | W02V6, W02R3 | Row operations are reversible, and pivots decide the outcome |
| 4 | Matrix products and operation counts | W02V8, W02V9, W02R4 | The counts $2mn$ and $2mnp$, and that grouping changes the cost |
| 5 | Subspaces, rank, four fundamental subspaces | W02V10, W02R5 | The four dimensions in terms of $m$, $n$ and $r$ |
| 6 | Checkpoint | none | Four skills, each with a day to redo |

Days 4 and 5 are the heaviest. Day 4 contains the operation-count day, with the attention reordering as its worked example; Day 5 contains the four fundamental subspaces, which many students meet for the first time.

## Learning outcomes

By the end of the week a student can:

1. compute dot products, angles and the four size measures $\ell_0$, $\ell_1$, $\ell_2$, $\ell_\infty$ of a vector, and prove the Cauchy-Schwarz inequality;
2. compute $Ax$ by rows and by columns, build the matrix of a linear map from the images of the basis vectors, and use a $2\times2$ determinant as an area factor;
3. solve a linear system by elimination, record the multipliers in $L$, and recognise one, none or infinitely many solutions from the pivots;
4. multiply matrices four ways, count operations from the shapes, and choose the cheaper grouping of a product;
5. find the rank, a basis of the null space and the dimensions of the four fundamental subspaces, and use the left null space to decide whether $Ax=b$ is solvable.

## Before the week: prerequisite check

Give these five questions on paper at the start of Day 1, five minutes, no notes. They need school algebra and the Week 1 notation only.

1. Solve $2x+3=11$.
2. Expand $(a+b)^2$.
3. Evaluate $\sum_{i=1}^{4}i^2$.
4. What are $\cos60^\circ$ and $\sin60^\circ$, and what is the length of the vector $(3,4)$?
5. Solve $x+y=5$, $x-y=1$ by substitution.

<details markdown="1">
<summary>Answers</summary>

1. $x=4$.
2. $a^2+2ab+b^2$.
3. $1+4+9+16=30$.
4. $\tfrac12$ and $\tfrac{\sqrt3}{2}$; the length is $\sqrt{9+16}=5$.
5. Adding gives $2x=6$, so $x=3$ and $y=2$.

</details>

If three or more students miss question 2 or 3, spend ten minutes of Day 1 on expanding a square and on reading sigma notation, because Day 1 expands $\lVert u-tv\rVert^2$ and Day 4 swaps two sums. If many miss question 4, redo the unit circle from Week 1 Day 2 on the board before the cosine formula. If question 5 is missed, give those students the two-by-two problem A1 of Day 3 to work through before Day 3, and check it with them at the start of that session.

## Day-by-day teaching plan

Each session is three hours. The plan below is a default; the times for videos come from the resource table of the week.

### Day 1: Vectors, the dot product, and norms

**Hour 1.** 0 to 5: prerequisite check. 5 to 15: pose the day's question and ask for the sign of $u\cdot v$ for two arrows drawn on the board. 15 to 60: students watch W02V2 (49:21 in the table); stop at the matrix-norm part, which belongs to Week 3. Students who are quick add W02V1 (14:05).

**Hour 2.** 60 to 75: derive $u\cdot v=\lVert u\rVert\lVert v\rVert\cos\theta$ from the two expansions of $\lVert u-v\rVert^2$. 75 to 90: the Cauchy-Schwarz proof by the discriminant; do the equality case. 90 to 105: the three norm rules, the $\ell_1$ proof and the scaling counterexample for $\ell_0$. 105 to 120: students read W02R1 sections on the inner product and norm.

**Hour 3.** 120 to 150: the Task, individually. 150 to 165: practice A1, A2 and D1, with pairs comparing. 165 to 175: Figures 2.1 and 2.2 on the board; ask why a diamond touches a line at a corner. 175 to 180: Keep line and exit ticket (the four norms of $(2,-1,0,2)$).

**Board work.** The triangle $0,u,v$; the quadratic $\lVert u-tv\rVert^2$ in $t$ with its discriminant; the four unit balls.

**Questions.** What is the sign of $u\cdot v$ before you compute it? Which of $\ell_1,\ell_2,\ell_\infty$ is largest for $(1,1,1,1)$? What would $\lVert x\rVert_0$ have to do to be a norm? Why does the cosine formula still make sense in $\mathbb{R}^{768}$?

### Day 2: Matrices as maps and the row and column pictures

**Hour 1.** 0 to 10: review the cosine exit ticket. 10 to 55: students watch W02V3 (39:49) and then W02V4 (10:59), the second as a clarification of the transformation picture. 55 to 60: pairs say "the columns are where the basis vectors go" to each other.

**Hour 2.** 60 to 80: compute $Ax$ by rows and by columns for the $3\times2$ example and match entries. 80 to 95: rotation matrix from $e_1$ and $e_2$ using the unit circle. 95 to 115: the determinant as area, with the base-times-height derivation. 115 to 120: the $2\times2$ inverse formula, as a formula only.

**Hour 3.** 120 to 150: the Task. 150 to 170: draw Figure 2.4 by hand for a new system; practice B2 and D1. 170 to 180: Keep and exit ticket (the matrix that sends $e_1$ to $(0,1)$ and $e_2$ to $(-1,0)$).

**Board work.** The unit square and its image; both pictures of one system side by side; the parallel-columns case.

**Questions.** Where does $(1,1)^\top$ go under the shear before computing? Which picture shows that a system has no solution? What does $\det=0$ do to the plane?

### Day 3: Gaussian elimination and pivots

**Hour 1.** 0 to 10: discussion of the exit ticket and the idea of eliminating one unknown. 10 to 58: students watch W02V6 (47:42), then W02V7 (10:18) if time remains. The two total 58:00, so shorten the break.

**Hour 2.** 60 to 85: the $3\times3$ example of the day page in full on the board, circling each pivot and writing each multiplier. 85 to 100: elementary matrices, the product $E$ with its mixed multipliers, then $L$ with the multipliers unmixed. 100 to 120: the zero-pivot cases (exchange and no exchange) with the two right-hand sides side by side.

**Hour 3.** 120 to 150: the Task. 150 to 170: practice A2, B1 and D1; every answer must be checked in the original equations. 170 to 180: Keep and exit ticket (the pivots of a system you give).

**Board work.** Augmented matrix steps; Figure 2.5 with a row of the reduced system under each panel.

**Questions.** What is the next step, before each operation? Why is the answer unchanged by a row operation? What does a row $0=0$ tell you and what does $0=1$ tell you?

### Day 4: Matrix multiplication and operation counts

This is the operation-count day. Allow the full time for it.

**Hour 1.** 0 to 5: exit-ticket review. 5 to 55: students watch W02V8 (46:49), which confirms block multiplication but does not count operations, then W02V9 (6:16), the short operation-count clip. 55 to 60: collect the counting rule in one sentence.

**Hour 2.** 60 to 75: the count of a dot product, a matrix-vector product and a matrix-matrix product, with the exact and the approximate form. 75 to 90: the four views of a product on a $2\times2$ example, ending with the outer products. 90 to 105: associativity by swapping two sums, and non-commutativity by an example. 105 to 120: the grouping worked example ($300\times300$) with the cost written under each bracket.

**Hour 3.** 120 to 140: the attention reordering, derived on the board from the shapes: write the shape of each intermediate matrix first. 140 to 155: block multiplication and Figure 2.7. 155 to 175: the Task and practice B1, D1. 175 to 180: Keep and exit ticket (the cost of $AB$ for a $20\times30$ and a $30\times5$ matrix).

**Board work.** Shapes written under every factor; Figure 2.6 sketched; the block split of $Wx$ for rows and for columns.

**Questions.** Which grouping reaches a vector sooner? What does $N/d$ mean for a context of $100{,}000$ tokens and width $128$? What is missing from the attention formula that prevents the regrouping? Why is a matrix-vector product limited by memory rather than arithmetic?

### Day 5: Subspaces, rank, and the four fundamental subspaces

This is the densest day. If the class is slow, split it as described under Pacing.

**Hour 1.** 0 to 5: exit-ticket review. 5 to 55: students watch W02V10 (49:20). 55 to 60: pairs list the four subspaces and where each lives.

**Hour 2.** 60 to 75: subspaces, with the three non-examples. 75 to 90: column space, null space and the complete solution $x_p+x_n$. 90 to 120: Worked example 1 in full: reduce, mark pivots, special solutions, check by multiplying, left null vector from the row relation. Add the dimension table to the board as it appears.

**Hour 3.** 120 to 135: W02V11 (10:45) or the same computation done on a new matrix. 135 to 150: perpendicularity proofs and Figure 2.8. 150 to 170: the Task and practice A2, B1, D1. 170 to 180: Keep and exit ticket (the four dimensions of a $4\times6$ matrix of rank $3$).

**Board work.** Example 1 with the dimension diagram around it; Figure 2.9 with the normal drawn at a right angle to the plane.

**Questions.** What does $r$ mean for each of the four spaces? Why is the basis of the column space taken from $A$ and not from $R$? What does a left null vector say about $b$?

### Day 6: Linear Algebra I checkpoint

**Hour 1.** 0 to 5: rules. 5 to 65: the four parts of the checkpoint, closed notes. **Hour 2.** 65 to 95: students mark their own paper against the scheme on the day page, then the teacher spot-checks. 95 to 120: correct every failed part and name the failed step. **Hour 3.** 120 to 150: the bridge problem. 150 to 175: the cumulative review from Week 1. 175 to 180: reflection prompt 1.

**Board work.** None, except the markers' codes for common losses.

**Questions.** Which sentence of the one-page card would have saved you the most time? Which Week 1 skill showed up inside a Week 2 problem?

## Misconceptions and how to meet them

| Misconception | How to detect it | How to fix it |
|---|---|---|
| The cosine formula has a sum of norms in the denominator | A cosine outside the interval from minus one to one | Ask for the range of a cosine first, then rebuild the formula from the two expansions of the squared distance |
| The $\ell_0$ count is a norm | A student scales a vector and the count does not scale | Have the student test the three rules on a vector and its double |
| A matrix-vector product uses the rows of the matrix as if they were columns | The image of $e_1$ comes out as a row of the matrix | Compute the images of the two basis vectors first: they must be the columns |
| A negative determinant means a negative area | An area reported as negative | Separate size (area) from sign (orientation) with a reflection example |
| An operation is applied to the left side only | The solution fails in the original equations | Insist on the augmented matrix and on substituting back into the original system |
| Elimination fails whenever a pivot is zero | A student stops at a zero in the pivot position | Look below the pivot for a row to exchange; only a full column of zeros means no pivot there |
| Sizes are added, not multiplied, in a count | A count smaller than the number of entries of the result | Count the entries of the result, then the cost of one entry |
| $AB=BA$ | A cancellation or swap with no check | Give a two-by-two counterexample and make the student find another |
| The basis of the column space is read from the reduced form | A "basis" that does not lie in the column space | Show that the pivot columns of the reduced form are not columns of the original matrix |
| Rank is the number of nonzero rows | A claimed full rank beside a nonzero null vector | Count pivots after elimination, then test with a null vector |
| The left null space lives in the same space as the null space | A vector with the wrong number of entries | Write $y^\top A=0$ and count the entries of $y$ from the rows |

## Pacing for slow and fast classes

Week 2 is heavy, and the pace must come from a decision made in advance, not from running out of time on Day 5.

**Slow class.** Protect Days 3, 4 and 5 and trim Day 1.
- Day 1: drop W02V1, drop the high-dimensional remarks, keep the cosine formula, the Cauchy-Schwarz proof and the $\ell_0$ counterexample. Leave Figures 2.1 and 2.2 for a short discussion.
- Day 2: skip the inverse formula and leave the determinant derivation as a formula plus the figure.
- Day 4: keep Sections 1, 4 and 5 and the block formula; leave the four views and the elimination count for Day 6.
- Day 5: split into two half-sessions if needed. First half: subspaces, column space, null space, Example 1 up to the special solutions. Second half: left null space, the four dimensions and Figure 2.8. Perpendicularity proofs become statements. Day 6 asks only for rank and the null space dimension.
- Day 6: run the four parts, set the bridge problem and the review as take-home.

**Fast class.** Add depth rather than speed.
- Day 1: the $\ell_p$ drawing task of the Go further list, and the proof of $\lVert x\rVert_1\le\sqrt n\lVert x\rVert_2$.
- Day 3: the $PA=LU$ factorisation with a permutation on a $4\times4$ example.
- Day 4: the elimination count and the rank-one cost $2n+m$, then the question of what happens if $B$ is a single column.
- Day 5: W02V12 as a bridge, the proof that $N(A^\top A)=N(A)$, and a rank-one matrix with all four subspaces (practice C1).
- Everyone: ask for a one-paragraph note on why the order of a product changes its cost.

## Questions for discussion and oral checks

Use these in the last ten minutes of a session, or as short oral checks while students work.

1. Why can the same word, "length", have four different definitions, and what does each one measure?
2. What does the dot product of a query and a key measure, and what would change if you normalised both?
3. If a matrix sends $e_1$ and $e_2$ to two parallel vectors, what can you say about its determinant and about the solutions of $Ax=b$?
4. Why does subtracting one equation from another never change the set of solutions?
5. Why is $(QK^\top)V$ the same matrix as $Q(K^\top V)$, and why does it cost a different number of operations?
6. If a layer has a nonzero null space, what has the layer lost, and can anything downstream recover it?
7. What is the simplest example of a matrix whose left null space is not zero?

## Assessment

**Running Day 6.** Day 6 is closed notes. Hand out the four parts of the Task from the plan block of the day page, give about 60 minutes, and collect before students look at any notes. Then return the scheme and let students mark their own work; spot-check at least one script in four, preferring those that scored very high or very low.

**Marking.** The total is $20$ marks: part (a) $4$, part (b) $5$, part (c) $5$, part (d) $6$, as set out in the marking scheme of the day page. Award method marks. An answer with no working scores at most half. Record each lost mark with a short code (for example sign in $\ell_1$, right-side slip, sum for product, rows for pivots) so patterns across the class show up.

**Thresholds.** A part is secure at $75\%$ of its marks. Move on when the total is at least $16$ and every part is secure. A student with a total from $12$ to $15$, or with one insecure part, follows the repair path for that part. A student below $12$, or with two insecure parts, redoes the named days in full and retries before Week 3 begins, because Week 3 uses all four skills.

**After a failed part.** Follow the repair table: (a) Day 1, (b) Day 3, (c) Day 4, (d) Day 5. The student redoes two practice problems from that day, names the step where the first error began, and then attempts a different problem of the same type, with no hints. Collect the retry at the next session. The bridge problem and cumulative review are formative; they do not change the thresholds, but they show whether Week 1 gaps are the real cause of a Week 2 failure.

## Materials

- Squared paper and rulers for the row and column pictures and for the unit square.
- Printed copies of Figures 2.1 to 2.9, or the site open on a projector.
- Coloured pens: one colour for pivots, one for multipliers, one for checks.
- Index cards, one per student for the one-page card of Day 6.
- A calculator for arithmetic checks only.
- Optional: a computer with Python and numpy or sympy to run the short blocks in the Study notes; none of the Tasks needs one.
- The resource table of the week index, for the video and reading assignments.

## Resources to preview

The table in the week index labels several resources "Metadata checked", which means title and runtime were checked but the content was not reviewed. Preview these before assigning them, and replace or trim any that do not match the day page.

- W02V1 (Day 1, optional): metadata checked, content not reviewed. Preview before relying on it, or leave it out.
- W02V4 (Day 2): metadata checked. Look for whether it uses the same convention for columns as the day page.
- W02V5 (Day 2, optional): metadata checked.
- W02V7 (Day 3, recitation): metadata checked.
- W02V9 (Day 4, the operation-count clip): metadata checked and the table says to preview it before relying on it. This is the only video of the week that counts operations, so check that its counts agree with $2mn$ and $2mnp$ before assigning it; if it does not, teach the counts from the day page.
- W02V11 (Day 5, recitation): metadata checked.
- W02V12 (optional bridge): the recitation part is metadata checked; the lecture part was content checked.
- W02E3 and W02E4 (Day 4 examples): metadata checked from the abstract only. Read the abstracts before using them as examples of reordering and of splitting a layer.
- The alternative sources W02A1 to W02A10 are labelled content checked or metadata checked and none was watched. W02A7 is metadata checked (title only). Treat all of them as optional until previewed.

No resource of this week is labelled "Unverified candidate". Resources labelled "Content checked" (W02V2, W02V3, W02V6, W02V8, W02V10, W02R1 to W02R5) were read, not watched, so a short skim before the session is still sensible.
