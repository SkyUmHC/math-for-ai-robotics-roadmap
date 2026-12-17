# Week 2. Linear Algebra I

18 hours in six sessions. Load: heavy. Builds on: Week 1 (sums, sets, functions). Week 3 continues directly.

## Why this week matters

**Why learn it.** Vectors and matrices are how modern systems store and move data. A word, an image, a sensor reading, and a model layer are each a vector or a matrix, and the cost of a matrix product decides whether a design is practical.

**Where it is used.** Search by similarity, the scores inside attention, pruning a model toward zeros, and splitting a large layer across several machines.

## Overall purpose

Make vectors and matrices tools students can calculate with. The week covers the dot product and the vector norms $\ell_0$, $\ell_1$, $\ell_2$, $\ell_\infty$; a matrix as a map and the row and column pictures of $Ax=b$; Gaussian elimination and pivots; matrix-matrix multiplication with its operation count; and subspaces, rank, and the four fundamental subspaces. The recurring habit is to ask what a matrix does to vectors, and what it costs. Cost is counted in multiplications and additions, because the order of matrix products can change the cost by a factor of hundreds.

**Scope and fit:** MIT 18.06SC (Strang) is the spine, with MIT 18.065 Lecture 8 for norms and a few short Stanford ENGR108 clips (Boyd and Duchi) for the dot product and operation counts. Both weeks of linear algebra are heavy; this is accepted because students partly know the material. Strang's Lectures 6 to 9 (column space, nullspace, independence, dimension) do not fit the five video days. Day 5 uses Lecture 10 directly and the lecture summaries for sessions 6 to 9 as reading. Students who have forgotten nullspaces should add Lectures 6 and 7 from the optional list. Determinants, inverses in depth, eigenvalues, and the SVD are in Week 3.

## Connecting the mathematics to examples

- **Attention scores and similarity search.** A score is a dot product $q^\top k$; the cosine of the angle between two embedding vectors is a normalised dot product (Day 1).
- **Pruning and sparsity.** The number of nonzero entries is the $\ell_0$ "norm", which is not a norm; the $\ell_1$ norm is the convex stand-in used to encourage zeros (Day 1; returns in Week 11).
- **Reordering a product.** For $N\times d$ matrices $Q$, $K$, $V$, computing $(QK^\top)V$ costs about $4N^2d$ operations while $Q(K^\top V)$ costs about $4Nd^2$. This is the arithmetic behind linear-attention papers; the softmax in ordinary attention prevents the reordering, so treat it only as an example of operation counting (Day 4).
- **Splitting a layer into blocks.** Block multiplication, shown in Strang Lecture 3, lets a large weight matrix be split across devices (Day 4).

## Resources

All pages inspected on 13 December 2026. OCW pages show no runtimes; runtimes below come from YouTube playlist badges and are marked. "Content checked" means the transcript or text was read, not that a video was watched.

| ID | Resource and assigned portion | Role | Access and runtime | Verification |
|---|---|---|---|---|
| W02V1 | Stanford ENGR108 (Boyd and Duchi), Lecture 5, "VMLS inner product". [YouTube](https://www.youtube.com/watch?v=YiCAeeBEo50), [playlist](https://www.youtube.com/playlist?list=PLoROMvodv4rMz-WbFQtNUsUElIh2cPmN9) | Core, Day 1 (drop it if over budget) | Free. 14:05 | Metadata checked (title and runtime). Content not reviewed |
| W02V2 | MIT 18.065 (Strang), Lecture 8, "Norms of Vectors and Matrices". [OCW](https://ocw.mit.edu/courses/18-065-matrix-methods-in-data-analysis-signal-processing-and-machine-learning-spring-2018/resources/lecture-8-norms-of-vectors-and-matrices/), [YouTube](https://www.youtube.com/watch?v=NcPUI7aPFhA) | Core, Day 1 | Free. 49:21 | Content checked. States that $\ell_0$ is not a norm and shows the $\ell_1$ unit ball as a diamond. The matrix-norm part is for Week 3 |
| W02V3 | MIT 18.06SC (Strang), Lecture 1, "The Geometry of Linear Equations". [YouTube](https://www.youtube.com/watch?v=J7DzL2_Na80) | Core, Day 2 | Free. 39:49 | Content checked. The OCW session page carries a summary, recitation, and problems |
| W02V4 | 3Blue1Brown, "Linear transformations and matrices" (*Essence of Linear Algebra*, chapter 3). [YouTube](https://www.youtube.com/watch?v=kYB8IZa5AuE) | Clarification, Day 2 | Free. 10:59 | Metadata checked |
| W02V5 | ENGR108 Lecture 18, "VMLS matrix vector mult". [YouTube](https://www.youtube.com/watch?v=1_LEoD33gC0) | Optional, Day 2 | Free. 8:10 | Metadata checked |
| W02V6 | 18.06SC Lecture 2, "Elimination with Matrices". [YouTube](https://www.youtube.com/watch?v=QVKj3LADCnA) | Core, Day 3 | Free. 47:42 | Content checked |
| W02V7 | 18.06SC recitation, "Elimination with Matrices". [YouTube](https://www.youtube.com/watch?v=GLFg2UBMAxc) | Clarification, Day 3 | Free. 10:18 | Metadata checked |
| W02V8 | 18.06SC Lecture 3, "Multiplication and Inverse Matrices". [YouTube](https://www.youtube.com/watch?v=FX4C-JpTFgY) | Core, Day 4 | Free. 46:49 | Content checked (block multiplication confirmed). It does not count operations |
| W02V9 | ENGR108 Lecture 6, "VMLS complexity". [YouTube](https://www.youtube.com/watch?v=wqcknO3fArY) | Core, Day 4 (operation counts) | Free. 6:16 | Metadata checked. Preview before relying on it |
| W02V10 | 18.06SC Lecture 10, "The Four Fundamental Subspaces". [YouTube](https://www.youtube.com/watch?v=nHlE7EgJFds) | Core, Day 5 | Free. 49:20 | Content checked |
| W02V11 | 18.06SC recitation, "Computing the Four Fundamental Subspaces". [YouTube](https://www.youtube.com/watch?v=D8u1LV9CnCk) | Clarification, Day 5 | Free. 10:45 | Metadata checked |
| W02V12 | Optional bridge: 18.06SC Lecture 6, "Column Space and Nullspace" [YouTube](https://www.youtube.com/watch?v=8o5Cmfpeo6g) (46:01, content checked); recitation "Vector Subspaces" [YouTube](https://www.youtube.com/watch?v=S8DQZjE4V8U) (8:46, metadata checked) | Optional, for students who forgot nullspaces | Free | As shown |
| W02R1 | Boyd and Vandenberghe, *Introduction to Applied Linear Algebra* (VMLS). [PDF](https://web.stanford.edu/~boyd/vmls/vmls.pdf). Printed page = PDF page minus 10. Day 1: section 1.4 inner product (pp. 19-21), section 1.1 on sparsity (p. 6), section 3.1 norm (pp. 45-48), start of 3.4 Cauchy-Schwarz (pp. 56-58), exercise 3.5 (p. 64) | Core, Day 1 | Free PDF | Content checked |
| W02R2 | Margalit and Rabinoff, *Interactive Linear Algebra* (ILA), section 3.1 "Matrix Transformations" (printed pp. 114-128; skim). [Page](https://textbooks.math.gatech.edu/ila/matrix-transformations.html) | Clarification, Day 2 | Free | Content checked (table of contents) |
| W02R3 | ILA section 1.2 "Row Reduction" (pp. 11-23). [Page](https://textbooks.math.gatech.edu/ila/row-reduction.html) | Core, Day 3 | Free | Content checked |
| W02R4 | VMLS section 6.5 "Complexity" (pp. 122-123) and section 10.1 "Matrix-matrix multiplication" (pp. 177-183; the matrix triple-product box is on p. 182). [VMLS PDF](https://web.stanford.edu/~boyd/vmls/vmls.pdf) | Core, Day 4 | Free | Content checked. States matrix-vector $=2mn$ and matrix-matrix $=2mnp$ operations |
| W02R5 | ILA section 2.6 "Subspaces" (pp. 81-91) and 2.9 "The Rank Theorem" (pp. 108-112); optional 2.7 "Basis and Dimension" (pp. 92-100). [Subspaces](https://textbooks.math.gatech.edu/ila/subspaces.html), [rank theorem](https://textbooks.math.gatech.edu/ila/rank-thm.html). Plus the 18.06SC lecture-summary PDFs for sessions 6 to 9 ([session 1.6](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/resources/mit18_06scf11_ses1-6sum/), [1.7](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/resources/mit18_06scf11_ses1-7sum/), [1.8](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/resources/mit18_06scf11_ses1-8sum/), [1.9](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/resources/mit18_06scf11_ses1-9sum/)) | Core, Day 5 | Free | Content checked (table of contents) |
| W02E1 | Google Machine Learning course, "Measuring similarity from embeddings". [Page](https://developers.google.com/machine-learning/clustering/dnn-clustering/supervised-similarity) | Example, Day 1 | Free | Content checked. Compares Euclidean distance, cosine, and dot product |
| W02E2 | d2l.ai section 10.2, "Attention Scoring and Masking". [Page](https://d2l.ai/chapter_attention-mechanisms-and-transformers/attention-scoring-functions.html) | Example, Day 1 | Free | Content checked |
| W02E3 | Katharopoulos et al., "Transformers are RNNs". [arXiv](https://arxiv.org/abs/2006.16236) | Example, Day 4 | Free | Metadata checked (abstract only) |
| W02E4 | Shoeybi et al., "Megatron-LM". [arXiv](https://arxiv.org/abs/1909.08053) | Example, Day 4 (block splitting) | Free | Metadata checked (abstract only) |

## Alternative video sources (not YouTube)

Video lectures on other platforms that can replace or supplement the YouTube portions of the same days. Nothing in this table was watched. The YouTube portions above stay the main plan.

| ID | Platform, course and link | Days it can replace, and topic | Access | Verification |
|---|---|---|---|---|
| W02A1 | Coursera (DeepLearning.AI), "Linear Algebra for Machine Learning and Data Science". [Course](https://www.coursera.org/learn/machine-learning-linear-algebra) | Day 1: vectors, dot product. Day 2: matrix times vector, matrices as transformations. Day 3: row reduction, Gaussian elimination. Day 4: matrix multiplication | Enroll free; materials need a paid Certificate or trial | Content checked (lesson list read). Not watched |
| W02A2 | Coursera (Imperial College London), "Mathematics for Machine Learning: Linear Algebra". [Course](https://www.coursera.org/learn/mathematics-for-machine-learning-linear-algebra) | Day 1: modulus, inner and cosine product. Day 2: how matrices transform space. Day 3: Gaussian elimination, inverse matrix | Free to enroll; free audit not confirmed | Content checked (lesson list read). Not watched |
| W02A3 | DataCamp (Eric Eager), "Linear Algebra for Data Science in R". [Course](https://campus.datacamp.com/courses/linear-algebra-for-data-science-in-r) | Chapter 1 videos "Matrix-Vector Operations" and "Matrix-Matrix Calculations" (Days 2 and 4); chapter 2 "Solving Matrix-Vector Equations" (Day 3). R-based. No norms or operation counts | Paid course; first chapter is a free preview | Content checked (lesson titles and free-preview flags read from DataCamp's public course pages). Not watched |
| W02A4 | Stanford Engineering Everywhere, EE263 (Boyd). [Course](https://see.stanford.edu/Course/EE263) | Day 5: basis, dimension, nullspace, range, rank (Lectures 3 and 4). Day 1 partly: norm, inner product (Lecture 4) | Free; MP4 downloads | Content checked (lesson list read). Not watched |
| W02A5 | NPTEL (IIT Madras), "Linear Algebra". [Course](https://nptel.ac.in/courses/111106051) | Day 3: row-reduced echelon matrices. Day 5: null space, range space, rank-nullity, row and column rank | Free audit; MP4 downloads listed (player may be YouTube-backed) | Content checked (lesson list read). Not watched |
| W02A6 | Internet Archive, MIT 18.06 Spring 2005 (mirror of the MIT OCW videos used in W02V3, V6, V8, V10). [Item](https://archive.org/details/MIT18.06S05_MP4) | Day 2: Lecture 1. Day 3: Lectures 2 and 4. Day 4: Lecture 3. Day 5: Lectures 6, 9, 10 | Free (CC BY-NC-SA) | Content checked (lesson list read). Not watched |
| W02A7 | Coursera (University of Colorado Boulder, Essential Linear Algebra for Data Science). [Course](https://www.coursera.org/learn/essential-linear-algebra-for-data-science). Lectures: "Norm (Length) of a Vector" (4 min), "Unit Vector Creation" (4 min), "Distance Between Two Vectors" (3 min). | Day 1: norm and distance (the Euclidean norm only as far as the page shows; no $\ell_0$, $\ell_1$ or $\ell_\infty$) | Enroll free; materials need a paid Certificate or trial | Metadata checked (title only). Not watched |
| W02A8 | Coursera (HKUST, Chasnov, Numerical Methods for Engineers). [Course](https://www.coursera.org/learn/numerical-methods-engineers). Lectures: "Operation Counts \| Lecture 27" (9 min), "Operation Counts for Gaussian Elimination \| Lecture 28" (9 min), "Operation Counts for Forward and Backward Substitution \| Lecture 29" (7 min). | Day 4: operation counts. The page does not say that matrix-vector and matrix-matrix products are counted; Lecture 27 is the general one | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |
| W02A9 | Coursera (HKUST, Chasnov, Matrix Algebra for Engineers). [Course](https://www.coursera.org/learn/matrix-algebra-engineers). Lectures: Week 3: "Null Space \| Lecture 21" (13 min), "Application of the Null Space \| Lecture 22" (14 min), "Column Space \| Lecture 23" (9 min), "Row Space, Left Null Space and Rank \| Lecture 24" (15 min). | Day 5: the four subspaces and rank | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |
| W02A10 | Coursera (BITS Pilani, Linear Algebra for Machine Learning & AI). [Course](https://www.coursera.org/learn/bits-linear-algebra-for-machine-learning-and-ai). Lectures: Module 3: "The Null Space of a Matrix" (8 min), "Bases for Nul A and Col A" (12 min), "The Column Space of a Matrix" (9 min), "Definition of Row Space" (6 min), "The Rank Theorem" (8 min). | Day 5: null space, column space, row space, rank | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |

**Solved practice.** MIT 18.06SC session problems with solutions: session 1.1 ([problems](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/resources/mit18_06scf11_ses1-1prob/), [solutions](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/resources/mit18_06scf11_ses1-1sol/)), session 1.2 ([problems](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/resources/mit18_06scf11_ses1-2prob/), [solutions](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/resources/mit18_06scf11_ses1-2sol/)), session 1.3 ([problems](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/resources/mit18_06scf11_ses1-3prob/), [solutions](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/resources/mit18_06scf11_ses1-3sol/)), session 1.6 ([problems](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/resources/mit18_06scf11_ses1-6prob/), [solutions](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/resources/mit18_06scf11_ses1-6sol/)), session 1.10 ([problems](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/resources/mit18_06scf11_ses1-10prob/), [solutions](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/resources/mit18_06scf11_ses1-10sol/)). Problem text was read for all of these, and solutions for sessions 1.2 and 1.10 were opened. Paul's Online Notes practice problems with solutions for the [dot product](https://tutorial.math.lamar.edu/Problems/CalcII/DotProduct.aspx) and for augmented matrices ([I](https://tutorial.math.lamar.edu/Problems/Alg/AugmentedMatrix.aspx), [II](https://tutorial.math.lamar.edu/Problems/Alg/AugmentedMatrixII.aspx)); these are 2-3 variable problems only. Stanford ENGR108 homework solutions are behind a Stanford login, VMLS exercises have no public solutions, and ILA has no exercise set, so students derive operation counts by hand and check them against the VMLS text.

**Known gaps.** Strang's Lectures 2 and 3 never count operations; counts come only from the VMLS reading and the short ENGR108 clip. The ENGR108 clips are metadata checked, so preview them before assigning. There are no solved drills for norms or operation counts in free form. Strang's textbook readings are not free, so ILA and the lecture summary PDFs replace them. The "why is decoding memory-bound" example has no good verified short source: the operation count (a matrix-vector product does $2mn$ operations while reading $mn$ numbers, VMLS p. 123) is the mathematical reason.

## Week 2. Daily study: Days 1-3

### Day 1 Vectors, the Dot Product, and Norms

**Watch:** W02V2 (and W02V1 if time allows; the two total about 63 min). **Read:** W02R1. Practice: Paul's dot-product problems with solutions.

**Task.** Let $u=(3,-4,0,2)$ and $v=(1,2,-1,0)$. (a) Find the $\ell_0$ count, $\ell_1$, $\ell_2$, and $\ell_\infty$ norms of $u$. (b) Find $u\cdot v$ and the cosine of the angle between $u$ and $v$. (c) Check the Cauchy-Schwarz inequality $|u\cdot v|\le\|u\|_2\|v\|_2$ for these vectors. (d) Why is the $\ell_0$ count not a norm? (Hint: scale $u$ by $2$.)

**Check.** (a) $3$ nonzero entries, $\ell_1=9$, $\ell_2=\sqrt{29}\approx5.385$, $\ell_\infty=4$. (b) $u\cdot v=3-8+0+0=-5$; $\|v\|_2=\sqrt6\approx2.449$; cosine $\frac{-5}{\sqrt{29}\sqrt6}\approx-0.379$. (c) $5\le5.385\cdot2.449\approx13.19$. (d) A norm must satisfy $\|2u\|=2\|u\|$, but the nonzero count of $2u$ is still $3$.

**Keep:** The four norm values and the cosine formula $\cos\theta=\frac{u\cdot v}{\|u\|\|v\|}$.

### Day 2 Matrices as Maps and the Row and Column Pictures

**Watch:** W02V3 and W02V4 (W02V5 optional). **Read:** W02R2. Practice: 18.06SC session 1.1 problems and solutions.

**Task.** Let $A=\begin{pmatrix}2&0\\1&1\end{pmatrix}$. (a) Compute $Ax$ for $x=(1,2)^\top$ as a combination of the columns of $A$. (b) Where do $e_1=(1,0)^\top$ and $e_2=(0,1)^\top$ go under $x\mapsto Ax$? (c) Find $\det A$ and say what it does to areas. (d) Draw the row picture of $2x=2$, $x+y=3$ and read off the solution.

**Check.** (a) $1\cdot(2,1)^\top+2\cdot(0,1)^\top=(2,3)^\top$. (b) $e_1\mapsto(2,1)^\top$ and $e_2\mapsto(0,1)^\top$, the columns of $A$. (c) $\det A=2$; areas double. (d) The lines $x=1$ and $x+y=3$ cross at $(1,2)$.

**Keep:** The statement "the columns of $A$ are where the basis vectors go".

### Day 3 Gaussian Elimination and Pivots

**Watch:** W02V6 and W02V7. **Read:** W02R3. Practice: 18.06SC session 1.2 problems and solutions; Paul's augmented-matrix problems.

**Task.** Solve by elimination and back-substitution
$$x+2y+z=2,\qquad 3x+8y+z=12,\qquad 4y+z=2.$$
(a) Write the row operations and the pivots. (b) Give the solution and check it in all three equations. (c) Write the elimination steps as multiplication by a lower-triangular matrix.

**Check.** (a) Subtract $3\times$ row 1 from row 2, then $2\times$ row 2 from row 3; the pivots are $1$, $2$, $5$. (b) $(x,y,z)=(2,1,-2)$: $2+2-2=2$, $6+8-2=12$, $4-2=2$. (c) $L=\begin{pmatrix}1&0&0\\3&1&0\\0&2&1\end{pmatrix}$ and the upper-triangular result is $U=\begin{pmatrix}1&2&1\\0&2&-2\\0&0&5\end{pmatrix}$, with $LU$ equal to the original matrix.

**Keep:** The pivot list and the statement "row operations are left multiplications".

## Week 2. Daily study: Days 4-6

### Day 4 Matrix Multiplication and Operation Counts

**Watch:** W02V8 and W02V9. **Read:** W02R4. Practice: 18.06SC session 1.3 problems and solutions; derive the counts by hand.

**Task.** (a) How many operations does $Ax$ cost for a $100\times50$ matrix $A$? How many does $AB$ cost for $B$ of size $50\times20$? (b) For $1000\times1000$ matrices $A$, $B$ and a vector $x\in\mathbb R^{1000}$, compare the cost of $(AB)x$ with $A(Bx)$. (c) For $N\times d$ matrices $Q$, $K$, $V$ with $N=4096$ and $d=64$, compare the cost of $(QK^\top)V$ with $Q(K^\top V)$, using $4N^2d$ and $4Nd^2$. (d) Why does the reordering in (c) not apply to ordinary attention? One sentence.

**Check.** (a) $2\cdot100\cdot50=10{,}000$ and $2\cdot100\cdot50\cdot20=200{,}000$. (b) $(AB)x$: $2\cdot10^9+2\cdot10^6\approx2.0\times10^9$; $A(Bx)$: $2\cdot2\cdot10^6=4\times10^6$; the ratio is about $500$. (c) $4N^2d=4{,}294{,}967{,}296$ against $4Nd^2=67{,}108{,}864$; the ratio is $N/d=64$. (d) A softmax is applied to $QK^\top$ before multiplying by $V$, and a softmax is not linear, so the product cannot be regrouped.

**Keep:** The rules $2mn$ and $2mnp$ and the ratio $N/d$.

### Day 5 Subspaces, Rank, and the Four Fundamental Subspaces

**Watch:** W02V10 and W02V11. **Read:** W02R5. Practice: 18.06SC sessions 1.10 and 1.6 problems and solutions.

**Task.** Let $A=\begin{pmatrix}1&2&0&1\\2&4&1&3\\3&6&1&4\end{pmatrix}$. (a) Row-reduce $A$ and find the rank. (b) Find a basis for the null space. (c) State the dimension of each of the four fundamental subspaces. (d) Row 3 equals row 1 plus row 2: which subspace does this relation show up in?

**Check.** (a) The reduced form is $\begin{pmatrix}1&2&0&1\\0&0&1&1\\0&0&0&0\end{pmatrix}$, so the rank is $2$. (b) A basis is $(-2,1,0,0)^\top$ and $(-1,0,-1,1)^\top$. (c) Column space $2$, row space $2$, null space $4-2=2$, left null space $3-2=1$. (d) The left null space: $(-1,-1,1)A=0$.

**Keep:** The four dimensions in terms of $m$, $n$, $r$ and the check $A\cdot(\text{null-space vector})=0$.

### Day 6 Linear Algebra I Checkpoint

Closed notes. No new video. Repair path: if (a) fails, redo Day 1; (b), Day 3; (c), Day 4; (d), Day 5; then retry a different problem of the same type.

**Task.** (a) For $w=(1,-2,2)$ find the $\ell_1$, $\ell_2$, and $\ell_\infty$ norms. (b) Solve $x+y=3$, $2x-y=0$ by elimination. (c) How many operations does a matrix-vector product cost for a $50\times200$ matrix? (d) Find the rank of $\begin{pmatrix}1&2\\2&4\\3&6\end{pmatrix}$ and the dimension of its null space.

**Check.** (a) $5$, $3$, $2$. (b) $(x,y)=(1,2)$. (c) $2\cdot50\cdot200=20{,}000$. (d) Rank $1$; null space dimension $2-1=1$.

**Keep:** Corrected answers, with the failed step named.

---
