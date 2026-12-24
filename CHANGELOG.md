# Changelog

All notable changes to the roadmap are listed here, newest first.

## 2.8: 24 December 2026

- Written lessons for Week 11 (Optimization): convexity, gradient descent and step size; momentum; minibatch gradients and Adam; bias and variance, ridge, soft-thresholding and MAP; Lagrange multipliers, KKT conditions and projected gradient; and a closed-notes checkpoint. 46 numbered definitions and results and 10 figures, with a teaching guide, a reference sheet and a computational lab. `scripts/verify/w11.py` (2,200 checks) recomputes the numbers. Verification now covers 5,879 checks for Weeks 1 to 7 and 11.
- Weeks 8 to 10 do not have written lessons yet, so the Week 11 lessons define the probability and statistics they use.
- Corrected in Week 11, Day 1: the plan's Check (c) said about 345 steps. 346 steps are needed.
- Week 11 checkpoint: question (c) repeated the Day 5 task, so it is replaced by a new multiplier problem.
- The PDF and Word downloads are rebuilt as version 2.8.

## 2.7: 23 December 2026

- Written lessons for Week 6 (Matrix Calculus and Computation): vector and matrix derivatives, computational graphs and the reverse pass, backpropagation through a linear layer, stable softmax, quantization and the straight-through estimator, and a closed-notes checkpoint. 44 numbered definitions and results, 8 figures.
- Written lessons for Week 7 (Ordinary Differential Equations and Difference Equations): first and second-order equations, the trace-determinant test, the matrix exponential, difference equations, Euler and Runge-Kutta methods and the stability of the step, and a closed-notes checkpoint. 49 numbered definitions and results, 11 figures.
- Both weeks have a teaching guide, a reference sheet and a computational lab. `scripts/verify/w06.py` (425 checks) and `w07.py` (605 checks) recompute the numbers. Verification now covers 3,679 checks for Weeks 1 to 7.
- The lesson checker now rejects `<` written directly before a letter inside a hidden block, which the website can read as an HTML tag.
- The week on decision theory and policy gradients is removed. The course is now 16 weeks (288 planned hours) and no longer teaches the Bellman equation, value iteration, policy gradients or importance sampling. No other week depended on it. Speculative decoding stays, through rejection sampling in Week 12.
- Binary numbers, Geometry and the two Fourier weeks move from Weeks 14 to 17 to Weeks 13 to 16, with their resource IDs.
- Week 4, Day 4 gains a short example of a PID controller, with one step worked by hand.
- The PDF and Word downloads are rebuilt as version 2.7.

## 2.6: 23 December 2026

- The course is now 17 weeks (306 planned hours), down from 18. The two discrete mathematics weeks are replaced by one light week, Week 14: Binary Numbers and Boolean Algebra (binary and hexadecimal, two's complement and overflow, truth tables and laws, simplification and logic gates, binary addition from gates, and a checkpoint).
- No longer taught: relations and relational algebra, graphs, general modular arithmetic, and the assignment problem with the Hungarian algorithm. Sets stay in Week 1 and counting in Week 8. The KV cache and sparse attention examples went with the removed weeks.
- Geometry and the two Fourier weeks move from Weeks 16 to 18 to Weeks 15 to 17, with their resource IDs. The Fast Fourier Transform day gains a short note on $O(g(N))$ and divide and conquer.
- The PDF and Word downloads are rebuilt as version 2.6.
- Two PDF layout faults are fixed: table headers printed with no rows under them, and the first line of two-line headers falling outside the coloured band.

## 2.5: 23 December 2026

- Written lessons for Week 4 (Single-Variable Calculus and Numerical Error): linear and quadratic approximation, Taylor series, the Taylor remainder, numerical integration, floating point and cancellation, and a closed-notes checkpoint.
- Written lessons for Week 5 (Multivariable Calculus): partial derivatives and the tangent plane, the chain rule, gradient and Jacobian, the Hessian and least squares, double integrals, change of variables and the Gaussian integral, and a closed-notes checkpoint.
- Both weeks follow the formal layout of Weeks 1 to 3, with 37 numbered definitions and results each, a teaching guide, a reference sheet and a computational lab. 21 new figures are drawn by code.
- `scripts/verify/w04.py` (493 checks) and `w05.py` (554 checks) recompute the numbers. Verification now covers 2,644 checks for Weeks 1 to 5.

## 2.4: 18 December 2026

- Weeks 1 to 3 made more formal: 131 numbered definitions, theorems, propositions, lemmas and corollaries (48 in Week 1, 45 in Week 2, 38 in Week 3) with exact hypotheses, each result followed by its proof or marked as stated without proof.
- A reference sheet for each week (notation, every numbered definition and result, formulas and identities, common pitfalls) and a computational lab for each week (six numerical experiments per week, for example machine epsilon, log-sum-exp, exact versus numerical rank, matrix-chain costs, normal equations versus QR, classical versus modified Gram-Schmidt, power iteration, Eckart-Young). Every lab is run by the verification scripts and its output compared with the documented output.
- Corrections found during the upgrade: a circular argument between Week 1 Days 2 and 5 (the angle-addition formulas are now proved on Day 2), an unjustified step in a Week 2 Day 5 example, an imprecise statement about the direction of powers in Week 3 Day 4, and an appeal to determinants in Week 3 Day 3 that the course had not proved.
- Verification now covers 1,597 checks for Weeks 1 to 3.

## 2.3: 18 December 2026

- Written lessons for Week 3 (Linear Algebra II): projection, least squares, Gram-Schmidt and QR, eigenvalues including complex eigenvalues and powers, the SVD with low-rank approximation and conditioning, and a closed-notes checkpoint, with a teaching guide and seven figures drawn by code. `scripts/verify/w03.py` recomputes every number (592 checks).

## 2.2: 18 December 2026

- Written lessons for Weeks 1 and 2: twelve day pages with study notes, worked examples, figures, practice with folded solutions, common mistakes, a self-test and teacher's notes, two closed-notes checkpoints with marking schemes and repair paths, and a teaching guide for each week. The other sixteen weeks keep their complete daily plans; their lessons are in preparation.
- Every number in the written lessons is recomputed by `scripts/verify/w01.py` and `w02.py`; every figure is drawn by `scripts/figures/w01.py` and `w02.py`; every code block in a lesson is run by `scripts/check_lessons.py`.
- A website built from `docs/` with MkDocs and the Material theme: home page with the key strengths and illustrations, week cards, rendered mathematics, light and dark themes, and a progress tracker kept in the reader's browser. Published by `.github/workflows/pages.yml`.
- New layout: one folder per week in `docs/weeks/`, guides in `docs/guide/`. Each day's roadmap text is locked by a hash inside its lesson page, and `scripts/assemble.py` rebuilds the single-file roadmap from those blocks, so the PDF and Word roadmap are unchanged in content.
- Licence holder set to SkyUmHC.

## 2.1: 14 December 2026

- Added an "Alternative video sources (not YouTube)" table to every week: 180 rows in all, 139 of them on Coursera, the rest on DataCamp, NPTEL, Stanford Engineering Everywhere, the Internet Archive, DeepLearning.AI, MathWorks, edX and the University of Utah. Each row says which Days it can replace.
- Second Coursera pass: 94 lecture-level rows quoting lecture titles and lengths as displayed on the course pages.
- Checked all 91 YouTube addresses against their titles. Three Week 13 video IDs pointed at the wrong lectures and were corrected.
- Fixed a Week 4 table row in which a bare `|` inside a formula split the cell; formulas inside tables now use `\lvert`, `\rvert` and `\Vert`.
- Added the guide sections: key idea, key strengths, how this roadmap differs from a normal one, why learn this mathematics, and how a teacher teaches with it. Every week gained a "Why this week matters" note.
- Moved the source into a repository: one file per week and per guide section, validation scripts, and reproducible PDF and Word builds.

## 2.0: 13 December 2026

- Rebuilt the earlier 17-week draft as an 18-week roadmap of 18 hours a week (324 hours): linear algebra over two weeks, a new first week of foundations (adding complex numbers and number bases), numerical error with calculus, matrix calculus, differential and difference equations before the probability block, two weeks of discrete mathematics, geometry, and two weeks of Fourier. Laplace and Z transforms were removed.
- Added the course map with the examples, the earlier weeks each week builds on, and a bridge problem for each week from Week 3.
- Wrote the weekly plans: overall purpose, scope and fit, resource tables with verification labels, solved practice, known gaps, and six daily sessions with a checked answer for every Task.

## 1.0: earlier draft

- The 17-week learning-material roadmap that 2.0 was refined from.
