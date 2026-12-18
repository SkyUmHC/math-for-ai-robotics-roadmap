# Week 3. Linear Algebra II

18 hours in six sessions. Load: heavy. Builds on: Week 2 (subspaces, rank, elimination) and Week 1 (complex numbers, for rotation eigenvalues).

<!-- site:start -->
**Lessons this week**

| Day | Lesson | Kind |
|:---:|---|---|
| 1 | [Orthogonal Projection](day-1-orthogonal-projection.md) | Lesson |
| 2 | [Least Squares as Projection](day-2-least-squares-as-projection.md) | Lesson |
| 3 | [Gram-Schmidt and the QR Factorisation](day-3-gram-schmidt-and-the-qr-factorisation.md) | Lesson |
| 4 | [Eigenvalues, Rotation, and Powers](day-4-eigenvalues-rotation-and-powers.md) | Lesson |
| 5 | [The SVD, Low-Rank Approximation, and Conditioning](day-5-the-svd-low-rank-approximation-and-conditioning.md) | Lesson |
| 6 | [Linear Algebra II Checkpoint](day-6-linear-algebra-ii-checkpoint.md) | Closed-notes checkpoint |

Also this week: the [reference sheet](reference.md) (notation, definitions, results and formulas on one page) and the [computational lab](lab.md) (numerical experiments with checked output).

For the teacher: [Week 3 teaching guide](teaching-guide.md), with the session plans, misconceptions, pacing and how to mark the checkpoint.
<!-- site:end -->

## Why this week matters

**Why learn it.** Real data never fits exactly, so engineers fit models by least squares, compress with low-rank approximations, and ask whether a repeated update settles or blows up. These are the working tools of data analysis.

**Where it is used.** Fitting a line to noisy measurements, principal component analysis, low-rank adaptation of a large model, and checking whether a repeated update such as a control loop is stable.

## Overall purpose

Turn the vocabulary of Week 2 into the working tools of data analysis: projection onto a subspace, least squares as projection onto a column space, orthogonal bases and the QR factorisation, eigenvalues and powers of a matrix, and the singular value decomposition with the best low-rank approximation. Students finish able to say what happens when a matrix is applied many times (powers settle or blow up according to its eigenvalues), how to fit a model to more equations than unknowns, and how much accuracy an ill-conditioned problem loses. Week 5 reuses least squares for the gradient of $\|Ax-b\|^2$, and Week 7 reuses eigenvalues for stability.

**Scope and fit:** MIT 18.06SC (Strang) Lectures 15, 16, 17, and 21 with their recitations, then MIT 18.065 Lecture 7 for Eckart-Young. The week is more than five video days can hold. Eigenvalues really need Lectures 21 and 22, and the SVD needs Lecture 29 or 18.065 Lecture 6. Lectures 22 and 29 and the conditioning lecture are therefore optional, and the SVD definition is assumed from the Day 5 reading or from the optional primer. Determinants, symmetric-matrix theory in depth, and numerical algorithms are outside this week.

## Connecting the mathematics to examples

- **Low-rank adaptation and compression.** Replacing a large weight matrix by a product of two thin matrices is the truncated SVD idea; Eckart-Young says the truncation is the closest matrix of that rank (Day 5).
- **Rounding error through layers.** A problem with condition number $\kappa$ can lose about $\log_2\kappa$ bits of accuracy (Day 5).
- **Powers that settle or blow up.** $x_{k+1}=Ax_k$ settles when all eigenvalues have magnitude below $1$; this is the linear-algebra reason for vanishing and exploding signals in deep layers (Day 4).
- **Fitting data.** Least squares is the everyday version of "more equations than unknowns" (Day 2).

## Resources

All pages inspected on 13 December 2026. OCW pages show no runtimes; runtimes below come from YouTube playlist badges. "Content checked" means the transcript or text was read, not that a video was watched.

| ID | Resource and assigned portion | Role | Access and runtime | Verification |
|---|---|---|---|---|
| W03V1 | MIT 18.06SC (Strang), Lecture 15, "Projections onto Subspaces". [YouTube](https://www.youtube.com/watch?v=Y_Ac6KiQ1t0) | Core, Day 1 | Free. 48:51 | Content checked (projection matrix, best-fit line) |
| W03V2 | 18.06SC recitation, "Projection into Subspaces". [YouTube](https://www.youtube.com/watch?v=t-n4a18AW08) | Clarification, Day 1 | Free. 9:51 | Metadata checked |
| W03V3 | 18.06SC Lecture 16, "Projection Matrices and Least Squares". [YouTube](https://www.youtube.com/watch?v=osh80YCg_GM) | Core, Day 2 | Free. 48:05 | Content checked |
| W03V4 | 18.06SC recitation, "Least Squares Approximation". [YouTube](https://www.youtube.com/watch?v=AmQcoopBUTk) | Clarification, Day 2 | Free. 8:04 | Metadata checked |
| W03V5 | 18.06SC Lecture 17, "Orthogonal Matrices and Gram-Schmidt". [YouTube](https://www.youtube.com/watch?v=0MtwqhIwdrI) | Core, Day 3 | Free. 49:10 | Content checked ($A=QR$ appears in the transcript) |
| W03V6 | 18.06SC recitation, "Gram-Schmidt Orthogonalization". [YouTube](https://www.youtube.com/watch?v=HEQuN0QELSQ) | Clarification, Day 3 | Free. 10:00 | Metadata checked |
| W03V7 | 18.06SC Lecture 21, "Eigenvalues and Eigenvectors". [YouTube](https://www.youtube.com/watch?v=cdZnhQjJu4I) | Core, Day 4 | Free. 51:23 | Content checked. Includes the 90-degree rotation with complex eigenvalues, linking to Week 1 |
| W03V8 | 18.06SC recitation, "Powers of a Matrix". [YouTube](https://www.youtube.com/watch?v=5IGTFgPqlkw) | Core, Day 4 (settles or blows up) | Free. 9:07 | Metadata checked. It supports Lecture 22, which is optional |
| W03V8b | 18.06SC Lecture 22, "Diagonalization and Powers of A". [YouTube](https://www.youtube.com/watch?v=13r9QY6cmjc) | Optional | Free. 51:50 | Content checked |
| W03V9 | MIT 18.065 (Strang), Lecture 7, "Eckart-Young: The Closest Rank $k$ Matrix to $A$". [OCW](https://ocw.mit.edu/courses/18-065-matrix-methods-in-data-analysis-signal-processing-and-machine-learning-spring-2018/resources/lecture-7-eckart-young-the-closest-rank-k-matrix-to-a/), [YouTube](https://www.youtube.com/watch?v=Y4f7K9XF04k) | Core, Day 5 | Free. 47:16 | Content checked. It recaps the SVD briefly and assumes it is known |
| W03V10 | 18.06SC recitation, "Computing the Singular Value Decomposition". [YouTube](https://www.youtube.com/watch?v=pSbafxDHdgE) | Clarification, Day 5 | Free. 11:36 | Metadata checked |
| W03V11 | Optional SVD primer: 18.06SC Lecture 29, "Singular Value Decomposition". [YouTube](https://www.youtube.com/watch?v=TX_vooSnhm8) (40:29, content checked), or 18.065 Lecture 6 [YouTube](https://www.youtube.com/watch?v=rYz83XPxiZo) (53:34, metadata checked) | Optional, over budget | Free | As shown |
| W03V12 | Optional conditioning: 18.065 Lecture 10, "Survey of Difficulties with $Ax=b$". [YouTube](https://www.youtube.com/watch?v=Z_5uLqcwDgM) | Optional | Free. 49:36 | Content checked (start of transcript: condition number defined) |
| W03V13 | Optional: 3Blue1Brown, "Eigenvectors and eigenvalues". [YouTube](https://www.youtube.com/watch?v=PFDu9oVAE-g) | Optional | Free. 17:16 | Metadata checked |
| W03R1 | ILA section 6.3 "Orthogonal Projection" (printed pp. 356-372). [Page](https://textbooks.math.gatech.edu/ila/projections.html) | Core, Day 1 | Free | Content checked (table of contents) |
| W03R2 | ILA section 6.5 "The Method of Least Squares" (pp. 386-408; first two subsections); VMLS sections 12.1-12.2 (pp. 225-231). [ILA](https://textbooks.math.gatech.edu/ila/least-squares.html) | Core, Day 2 | Free | Content checked |
| W03R3 | ILA section 6.4 "Orthogonal Sets" (pp. 373-385; Gram-Schmidt in 6.4.2); VMLS section 5.4 (pp. 97-102) and 10.4 QR (pp. 189-190). [ILA](https://textbooks.math.gatech.edu/ila/orthogonal-sets.html) | Core, Day 3 | Free | Content checked. ILA 6.4 has no QR factorisation: the statement $A=QR$ comes from Lecture 17 and VMLS 10.4 |
| W03R4 | ILA section 5.5 "Complex Eigenvalues" (pp. 300-321; subsections 5.5.1 and 5.5.2); skim 5.4 "Diagonalization" (pp. 277-299). [ILA](https://textbooks.math.gatech.edu/ila/complex-eigenvalues.html) | Core, Day 4 | Free | Content checked |
| W03R5 | Deisenroth, Faisal, and Ong, *Mathematics for Machine Learning*, section 4.5 "Singular Value Decomposition" (printed pp. 119-129) and 4.6 "Matrix Approximation" (pp. 129-134). Printed page = PDF page minus 6. [PDF](https://mml-book.github.io/book/mml-book.pdf). Stanford EE263 Lecture 16 slides, condition number on slides 16-17. [PDF](https://web.stanford.edu/class/archive/ee/ee263/ee263.1082/lectures/svd.pdf) | Core, Day 5 | Free | Content checked (table of contents; slide text read). Optional: PCA in MML 10.1-10.3 (pp. 318-333) |
| W03E1 | Hu et al., "LoRA: Low-Rank Adaptation of Large Language Models". [arXiv](https://arxiv.org/abs/2106.09685) | Example, Day 5 | Free | Metadata checked (abstract only) |
| W03E2 | d2l.ai section 4.4, "Numerical Stability and Initialization". [Page](https://d2l.ai/chapter_multilayer-perceptrons/numerical-stability-and-init.html) | Example, Day 4 | Free | Content checked. It does not mention eigenvalues; that link comes from W03V8 |

## Alternative video sources (not YouTube)

Video lectures on other platforms that can replace or supplement the YouTube portions of the same days. Nothing in this table was watched. The YouTube portions above stay the main plan.

| ID | Platform, course and link | Days it can replace, and topic | Access | Verification |
|---|---|---|---|---|
| W03A1 | Stanford Engineering Everywhere, EE263 (Boyd). [Course](https://see.stanford.edu/Course/EE263) | Day 3: Lecture 5 (Gram-Schmidt, QR). Days 1-2: Lectures 6 and 7 (least squares, projection, data fitting). Day 5: Lecture 17 (gain of a matrix, singular values) | Free; MP4 downloads | Content checked (lesson list read). Not watched |
| W03A2 | Coursera (Imperial College London), "Mathematics for Machine Learning: PCA". [Course](https://www.coursera.org/learn/pca-machine-learning) | Day 1: Module 3, orthogonal projection onto 1D and higher-dimensional subspaces | Free to enroll; free audit not confirmed | Content checked (lesson list read). Not watched |
| W03A3 | Coursera (Imperial College London), "Mathematics for Machine Learning: Linear Algebra". [Course](https://www.coursera.org/learn/mathematics-for-machine-learning-linear-algebra) | Day 3: orthogonal matrices, Gram-Schmidt. Day 4: eigenvalues, eigenvectors, eigenbasis, PageRank | Free to enroll; free audit not confirmed | Content checked (lesson list read). Not watched |
| W03A4 | Coursera (DeepLearning.AI), "Linear Algebra for Machine Learning and Data Science". [Course](https://www.coursera.org/learn/machine-learning-linear-algebra) | Day 4: eigenvalues and eigenvectors, discrete dynamical systems (Week 4 of the course) | Enroll free; materials need a paid Certificate or trial | Content checked (lesson list read). Not watched |
| W03A5 | DataCamp (Eric Eager), "Linear Algebra for Data Science in R". [Course](https://campus.datacamp.com/courses/linear-algebra-for-data-science-in-r) | Day 4: chapter 3 eigenvalue and eigenvector videos. Day 5: chapter 4 "The Linear Algebra Behind PCA". R-based | Paid course; first chapter is a free preview | Content checked (lesson titles and free-preview flags read from DataCamp's public course pages). Not watched |
| W03A6 | Internet Archive, MIT 18.06 Spring 2005 and MIT 18.065 Spring 2018 (mirrors of MIT OCW videos). [18.06 item](https://archive.org/details/MIT18.06S05_MP4), [18.065 item](https://archive.org/details/MIT18.065S18) | Day 1: 18.06 Lecture 15. Day 2: Lecture 16. Day 3: Lecture 17. Day 4: Lectures 21 and 22. Day 5: 18.06 Lecture 29 and 18.065 Lectures 6 and 7 | Free (CC BY-NC-SA) | Content checked (lesson list read). Not watched |
| W03A7 | Coursera (HKUST, Chasnov, Matrix Algebra for Engineers). [Course](https://www.coursera.org/learn/matrix-algebra-engineers). Lectures: "Orthogonal Projections \| Lecture 25" (11 min), "The Least-Squares Problem \| Lecture 26" (10 min), "Solution of the Least-Squares Problem \| Lecture 27" (15 min); "Gram-Schmidt Process \| Lecture 19" (14 min), "Gram-Schmidt Process Example \| Lecture 20" (10 min). | Day 2: projection and least squares. Day 3: Gram-Schmidt (the page does not name QR) | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |
| W03A8 | Coursera (University of Minnesota, Boley, Matrix Methods). [Course](https://www.coursera.org/learn/matrix-methods). Lectures: Module 4: "Orthogonality and Inner Product" (4 min), "Linear Least Squares: Best Approximation" (3 min), "Least Distance -> Orthogonality -> Normal Equations" (5 min), "Example: Approximate Curve Fitting" (5 min). | Day 2: normal equations (the clearest title match). Intermediate level | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |
| W03A9 | Coursera (Johns Hopkins, Linear Algebra: Orthogonality and Diagonalization). [Course](https://www.coursera.org/learn/orthogonality-and-diagonalization). Lectures: "Orthogonal Projections" (18 min), "Least-Squares Problems" (19 min), "Gram-Schmidt Process" (14 min). | Day 2: projection and least squares. Day 3: Gram-Schmidt (not named as QR) | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |
| W03A10 | Coursera (Johns Hopkins, Caffo, Advanced Linear Models for Data Science 1: Least Squares). [Course](https://www.coursera.org/learn/linear-models). Lectures: Module 4: "Least squares" (4 min), "Second derivation of least squares" (5 min), "Projections" (10 min), "Third derivation of least squares" (12 min). | Day 2: three derivations of least squares (statistics framing; the page does not say "normal equations") | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |
| W03A11 | Coursera (University of Colorado Boulder, Integral Calculus and Numerical Analysis for Data Science). [Course](https://www.coursera.org/learn/integral-calculus-and-numerical-analysis-for-data-science). Lectures: Module 3: "Singular Value Decomposition Overview" (7 min), "Singular Value Decomposition Example" (8 min). | Day 5: SVD (no low-rank or Eckart-Young lecture named) | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |
| W03A12 | Coursera (University of Minnesota, Matrix Factorization and Advanced Techniques). [Course](https://www.coursera.org/learn/matrix-factorization). Lectures: Module 2: "Introduction to Matrix Factorization and Dimensionality Reduction" (14 min), "Singular Value Decomposition" (18 min). | Day 5: SVD in a recommender-systems frame | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |

**Solved practice.** MIT 18.06SC session problems and solutions: projection (2.2) ([problems](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/resources/mit18_06scf11_ses2-2prob/), [solutions](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/resources/mit18_06scf11_ses2-2sol/)), least squares (2.3, a fit through three points) ([problems](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/resources/mit18_06scf11_ses2-3prob/), [solutions](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/resources/mit18_06scf11_ses2-3sol/)), Gram-Schmidt (2.4) ([problems](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/resources/mit18_06scf11_ses2-4prob/), [solutions](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/resources/mit18_06scf11_ses2-4sol/)), eigenvalues (2.8) ([problems](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/resources/mit18_06scf11_ses2-8prob/), [solutions](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/resources/mit18_06scf11_ses2-8sol/)), diagonalisation and powers (2.9) ([problems](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/resources/mit18_06scf11_ses2-9prob/), [solutions](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/resources/mit18_06scf11_ses2-9sol/)), symmetric matrices (3.1, includes a 90-degree rotation test) ([problems](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/resources/mit18_06scf11_ses3-1prob/), [solutions](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/resources/mit18_06scf11_ses3-1sol/)), the SVD (3.5) ([problems](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/resources/mit18_06scf11_ses3-5prob/), [solutions](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/resources/mit18_06scf11_ses3-5sol/)). Problem text was read for all of these, and solutions for 2.3, 2.4, 2.8, 2.9, and 3.5 were opened. 18.065 lecture pages carry textbook problems without solutions, so they are drill problems that cannot be self-checked from OCW. ILA has no exercise set; VMLS and ENGR108 solutions are not public.

**Known gaps.** Conditioning has the thinnest video support: no short verified university video exists, 18.065 Lecture 10 is a 49-minute survey, and the EE263 slides are the best concise source. PCA has one lecture (18.065 Lecture 7) and no solved drills; MML chapter 10 is heavy for a 30-minute reading, so it is optional. Complex eigenvalues come only from Lecture 21 and ILA 5.5, with no dedicated video. The SVD basics rest on the reading or an optional lecture. Strang's 18.065 textbook is paid, so MML, ILA, and VMLS replace it. The 2005 Lecture 29 playlist entry (41:35) and the 18.06SC entry (40:29) differ; the 18.06SC one is listed.
