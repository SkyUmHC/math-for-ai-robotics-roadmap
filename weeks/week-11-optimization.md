# Week 11. Optimization

18 hours in six sessions. Load: medium. Builds on: Week 3 (eigenvalues), Week 5 (gradient and Hessian), Week 7 (difference equations), Week 10 (MAP).

## Why this week matters

**Why learn it.** Training is optimization. Step size, curvature, and regularization decide whether a model learns, learns slowly, or does not learn at all.

**Where it is used.** Gradient descent and Adam, regularization to avoid overfitting, pruning, and constrained problems in engineering.

## Overall purpose

Turn derivatives and curvature into update rules, and show why step size, conditioning, and regularization decide whether an update works. On a quadratic, the gradient-descent error follows a difference equation whose eigenvalues come from the Hessian: this is the week's main link to Weeks 3, 5, and 7. Students then compare momentum, minibatch gradients, and the Adam step, see regularization as MAP with a Gaussian or Laplace prior, and solve small constrained problems with a multiplier and with KKT conditions.

**Scope and fit:** MIT 18.065 (Strang) supplies gradient descent, momentum, and SGD. Caltech's Learning From Data supplies regularization. MIT 18.02 supplies Lagrange multipliers. Boyd and Vandenberghe and CMU 10-725 supply the reading for convexity, KKT, and soft-thresholding. Adam has no clean university video, so it comes from the CS231n notes and the original paper. Convergence-rate proofs, ODE analogies, duality theory, and optimizer engineering are outside this week.

## Connecting the mathematics to examples

- **Training.** The quadratic in Day 1 is the smallest model of a loss surface; the rate $(\kappa-1)/(\kappa+1)$ explains why badly scaled problems train slowly.
- **Adam.** Day 3 shows that the first Adam step has size about the learning rate whatever the gradient scale.
- **Pruning toward zeros.** Soft-thresholding (Day 4) sets small values exactly to zero, while $\ell_2$ shrinks without zeroing. This is the mathematical fact behind sparsity penalties.
- **Constrained problems.** A multiplier (Day 5) is the price of a constraint. Week 15 reuses this idea for the assignment problem.

## Resources

All pages inspected on 13 December 2026. "Transcript read" means the official transcript or slide text was read, not that a video was watched. Runtimes are not shown on MIT 18.065 and 18.02 pages.

| ID | Resource and assigned portion | Role | Access and runtime | Verification |
|---|---|---|---|---|
| W11V1 | MIT 18.065 (Strang), Lecture 22, "Gradient Descent: Downhill to a Minimum". Whole lecture. [OCW page](https://ocw.mit.edu/courses/18-065-matrix-methods-in-data-analysis-signal-processing-and-machine-learning-spring-2018/resources/lecture-22-gradient-descent-downhill-to-a-minimum/) | Core, Day 1 | Free. Runtime not verified | Content checked (transcript read: convex, Hessian, condition number on a quadratic) |
| W11V2 | MIT 18.065, Lecture 23, "Accelerating Gradient Descent (Use Momentum)". Whole lecture. [OCW page](https://ocw.mit.edu/courses/18-065-matrix-methods-in-data-analysis-signal-processing-and-machine-learning-spring-2018/resources/lecture-23-accelerating-gradient-descent-use-momentum/) | Core, Day 2 | Free. Runtime not verified | Content checked (transcript read) |
| W11V3 | MIT 18.065, Lecture 25, "Stochastic Gradient Descent". Whole lecture. [OCW page](https://ocw.mit.edu/courses/18-065-matrix-methods-in-data-analysis-signal-processing-and-machine-learning-spring-2018/resources/lecture-25-stochastic-gradient-descent/) | Core, Day 3 | Free. Runtime not verified | Content checked (transcript read). It does not mention Adam |
| W11V4 | Caltech, Yaser Abu-Mostafa, *Learning From Data*, Lecture 12, "Regularization". Up to 60 minutes. [YouTube](https://www.youtube.com/watch?v=I-VfYXzC5ro); [slides](http://work.caltech.edu/slides/slides12.pdf) | Core, Day 4 | Free. Runtime not verified | Content checked for the slides (weight decay, augmented error). The video was not reviewed |
| W11V5 | MIT 18.02 (Denis Auroux), Lecture 13, "Lagrange Multipliers". Whole lecture. [OCW page](https://www.ocw.mit.edu/courses/18-02-multivariable-calculus-fall-2007/resources/lecture-13-lagrange-multipliers) | Core, Day 5 | Free. Runtime not displayed | Content checked (transcript read) |
| W11V6 | Caltech, Abu-Mostafa, Lecture 8, "Bias-Variance Tradeoff". [YouTube](https://www.youtube.com/watch?v=zrEyxfl2-a8); [slides](http://work.caltech.edu/slides/slides08.pdf) | Optional alternative to W11V4 | Free. Runtime not verified | Metadata checked |
| W11V7 | Stanford EE364A (Boyd), 2008 recordings, Lecture 9, "KKT Conditions, Sensitivity Analysis, Reformulations". [Page](https://see.stanford.edu/Course/EE364A/83); [transcript](https://see.stanford.edu/materials/lsocoee364a/transcripts/ConvexOptimizationI-Lecture09.html) | Optional, Day 5 extension | Free. 1 hr 17 per the course page: watch at most 60 minutes | Content checked for the transcript |
| W11R1 | Boyd and Vandenberghe, *Convex Optimization*, section 3.1 (pp. 67-78) and section 9.3 (pp. 466-475). [Free PDF](https://web.stanford.edu/~boyd/cvxbook/bv_cvxbook.pdf) | Core, Day 1 | Free | Metadata checked (page numbers from the table of contents) |
| W11R2 | Same book as W11R1, section 5.5 (pp. 241-249), optionally section 5.1. [Free PDF](https://web.stanford.edu/~boyd/cvxbook/bv_cvxbook.pdf) | Core, Day 5 | Free | Metadata checked |
| W11R3 | Goodfellow, Bengio, Courville, *Deep Learning*: Chapter 5 sections 5.4.4 and 5.6.1 ([web text](https://www.deeplearningbook.org/contents/ml.html)); Chapter 7 sections 7.1.1 and 7.1.2 ([web text](https://www.deeplearningbook.org/contents/regularization.html)). | Core, Day 4 | Free | Content checked. Chapter 7 states that $\ell_2$ is MAP with a Gaussian prior and $\ell_1$ is MAP with a Laplace prior |
| W11R4 | CMU 10-725 (Tibshirani), slides: "Example: ISTA" in the proximal-gradient slides and the KKT slides. [Course page](https://www.stat.cmu.edu/~ryantibs/convexopt/); [prox-grad](https://www.stat.cmu.edu/~ryantibs/convexopt/lectures/prox-grad.pdf); [KKT](https://www.stat.cmu.edu/~ryantibs/convexopt/lectures/kkt.pdf) | Core, Days 4 and 5 | Free | Content checked (soft-thresholding operator and KKT conditions found in the text) |
| W11R5 | Stanford CS231n, "Neural Networks Part 3": "SGD and bells and whistles" and "Per-parameter adaptive learning rate methods". [Notes](https://cs231n.github.io/neural-networks-3/) | Clarification, Days 2 and 3 | Free | Content checked at section level |
| W11R6 | Kingma and Ba, "Adam: A Method for Stochastic Optimization", Algorithm 1 only. [arXiv](https://arxiv.org/abs/1412.6980) | Optional, Day 3 | Free | Metadata checked (abstract only) |

## Alternative video sources (not YouTube)

Video lectures on other platforms that can replace or supplement the YouTube portions of the same days. Nothing in this table was watched. The YouTube portions above stay the main plan.

| ID | Platform, course and link | Days it can replace, and topic | Access | Verification |
|---|---|---|---|---|
| W11A1 | Coursera (DeepLearning.AI), "Improving Deep Neural Networks". [Course](https://www.coursera.org/learn/deep-neural-network) | Day 2: gradient descent with momentum. Day 3: mini-batch, RMSprop, Adam | Enroll free; materials need a paid Certificate or trial | Content checked (lesson list read). Not watched |
| W11A2 | Stanford Engineering Everywhere, EE364A (Boyd). [Course](https://see.stanford.edu/Course/EE364A) | Day 1: Lectures 3 and 15 (convexity, gradient and Newton methods). Day 4: Lecture 10 (regularized approximation). Day 5: KKT lectures | Free; MP4 downloads | Content checked (lesson list read). Not watched |
| W11A3 | Coursera (Imperial College London), "Mathematics for Machine Learning: Multivariate Calculus". [Course](https://www.coursera.org/learn/multivariate-calculus-machine-learning) | Day 1: gradient descent. Day 5: constrained optimisation, Lagrange multipliers | Free to enroll; free audit not confirmed | Content checked (lesson list read). Not watched |
| W11A4 | Stanford Engineering Everywhere, CS229 (Ng). [Course](https://see.stanford.edu/Course/CS229) | Day 1: Lecture 2 (gradient descent). Day 4: Lecture 11 (regularization). Day 5: Lecture 7 (Lagrange duality, KKT) | Free; MP4 downloads | Content checked (lesson list read). Not watched |
| W11A5 | DataCamp (James Chapman, Jasmin Ludolf), "Introduction to Optimization in Python". [Course](https://campus.datacamp.com/courses/introduction-to-optimization-in-python) | Day 1: univariate and multivariate optimization, unconstrained optimization. Day 5: convex constrained optimization. No soft-thresholding or momentum | Paid course; chapters 1 and 3 are free previews | Content checked (lesson titles and free-preview flags read from DataCamp's public course pages). Not watched |
| W11A6 | Coursera (University of Washington, Fox and Guestrin, Machine Learning: Regression). [Course](https://www.coursera.org/learn/ml-regression). Lectures: "Choosing stepsize and convergence criteria" (6 min); Module 4: "Irreducible error and bias" (6 min), "Variance and the bias-variance tradeoff" (7 min), "Formally defining the 3 sources of error" (14 min); Module 5: "How ridge regression balances bias and variance" (2 min); Module 6: "The lasso objective and its coefficient path" (7 min), "Coordinate descent for lasso (normalized features)" (5 min), "Deriving the lasso coordinate descent update" (19 min). | Day 1: step size. Day 4: bias-variance, ridge, lasso (the page never uses the words "soft thresholding") | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |
| W11A7 | Coursera (University of Colorado Boulder, Introduction to Machine Learning: Supervised Learning). [Course](https://www.coursera.org/learn/introduction-to-machine-learning-supervised-learning). Lectures: Module 4: "Introduction to Regularization: L1, L2, and Elastic Net" (12 min), "Mathematical Foundation of Bias and Variance: Problem Setup" (7 min), "Expected Squared Error" (5 min), "Derivation (Part 1)" (16 min), "Derivation (Part 2)" (9 min). | Day 4: regularization and the bias-variance derivation | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |
| W11A8 | Coursera (National Taiwan University, Kung, Operations Research (3): Theory). [Course](https://www.coursera.org/learn/operations-research-theory). Lectures: Module 6: "6-2 Lagrange relaxation" (8 min), "6-5 The KKT condition" (10 min), "6-6 Visualizing the KKT condition" (12 min), "6-7 Example 1 of applying the KKT condition" (11 min), "6-8 Example 2" (14 min). | Day 5: Lagrange multipliers and KKT (the best single fit; operations-research framing) | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |
| W11A9 | Coursera (BITS Pilani, Introduction to Machine Learning). [Course](https://www.coursera.org/learn/introduction-to-machine-learning-iml). Lectures: Module 8: "Constrained and Unconstrained Optimisation" (7 min), "Lagrange Multiplier" (8 min), "KKT Conditions" (9 min). | Day 5: Lagrange multipliers and KKT (support-vector-machine framing) | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |
| W11A10 | Coursera (Stanford and DeepLearning.AI, Ng, Supervised Machine Learning: Regression and Classification). [Course](https://www.coursera.org/learn/machine-learning). Lectures: Week 2: "Feature scaling part 1" (7 min), "Feature scaling part 2" (8 min), "Checking gradient descent for convergence" (6 min), "Choosing the learning rate" (6 min). | Day 1: step size and scaling (the page does not mention the condition number) | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |
| W11A11 | Coursera (Stanford and DeepLearning.AI, Ng, Advanced Learning Algorithms). [Course](https://www.coursera.org/learn/advanced-learning-algorithms). Lectures: Week 3: "Diagnosing bias and variance" (11 min), "Regularization and bias/variance" (10 min), "Bias/variance and neural networks" (11 min). | Day 4: bias and variance in practice (diagnosis, not the derivation) | Free trial option for eligible learners; certificate needs purchase | Content checked (lecture titles and durations from the course page). Not watched |

**Solved practice.** MIT 18.02SC Session 39 Lagrange-multiplier problems with solutions ([session page](https://www.ocw.mit.edu/courses/18-02sc-multivariable-calculus-fall-2010/pages/2.-partial-derivatives/part-c-lagrange-multipliers-and-constrained-differentials/session-39-statement-of-lagrange-multipliers-and-example)) are metadata checked. The Lecture 25 transcript contains one worked gradient step. No answer key was found for an $\ell_1$ or KKT set, so the Check lines below carry the answers.

**Known gaps.** No university video covers Adam. Soft-thresholding has no standalone lecture, so use the CMU slides. Day 4 is the heaviest day: if it overruns, swap W11V4 for the shorter W11V6 and read regularization only. The 18.065 textbook readings are not free and are omitted. The 18.065 index path under `.../pages/video-lectures/` returned an error; the lecture pages linked above work.

## Week 11. Daily study: Days 1-3

### Day 1 Convexity, Gradient Descent, and Step Size

**Watch:** W11V1. **Read:** W11R1, sections 3.1 and 9.3.

**Task.** (a) For $f(x,y)=x^2+2y^2$ find the gradient, Hessian, and global minimiser. From $(1,1)$ take one gradient-descent step of size $\frac14$ and compare $f$ before and after. (b) Write the update on the error $e_k$ (the distance from the minimiser) as $e_{k+1}=(I-\eta H)e_k$. Find the range of $\eta$ for which the error shrinks in every direction and the step size that shrinks it fastest, with the resulting rate. (c) For $f=\frac12(x^2+100y^2)$ the rate is $(\kappa-1)/(\kappa+1)$ with $\kappa=100$. How many steps cut the error by a factor $1000$?

**Check.** (a) Gradient $(2x,4y)$, Hessian $\mathrm{diag}(2,4)$, minimiser $(0,0)$. The new point is $(\frac12,0)$; $f$ falls from $3$ to $\frac14$. (b) The factors are $1-2\eta$ and $1-4\eta$, so the error shrinks for $0<\eta<\frac12$. The fastest rate is at $\eta=\frac13$, where both factors have magnitude $\frac13$. (c) $\frac{99}{101}$ per step, so $\ln1000/\ln\frac{101}{99}\approx345$ steps.

**Keep:** The recurrence, the convergence range, and the best step size, with the eigenvalues of $H$ named.

### Day 2 Momentum

**Watch:** W11V2. **Read:** W11R5, the momentum part of "SGD and bells and whistles".

**Task.** (a) Use $v_t=0.5v_{t-1}+g_t$ and $\theta_t=\theta_{t-1}-0.1v_t$ with $\theta_0=1$, $v_0=0$, and supplied gradients $g_1=2$, $g_2=1$. Compute both updates. (b) For $f=\frac12\theta^2$ (so $g=\theta$) with $\theta_0=1$, $v_0=0$, $v_t=0.5v_{t-1}+g_t$, and $\theta_t=\theta_{t-1}-0.5v_t$, compute three steps. What does the sign of $\theta_3$ show?

**Check.** (a) $v_1=2$, $\theta_1=0.8$; $v_2=2$, $\theta_2=0.6$. (b) $\theta_1=0.5$, $\theta_2=0$, $\theta_3=-0.25$. The iterate passes through the minimiser and overshoots: momentum can oscillate.

**Keep:** Two momentum steps with parameter and velocity kept distinct, and the overshoot sequence.

### Day 3 Minibatch Gradients and the Adam Step

**Watch:** W11V3. **Read:** W11R5, "Per-parameter adaptive learning rate methods"; optionally W11R6, Algorithm 1.

**Task.** (a) For prediction $wx$ and sample loss $\frac12(wx-y)^2$ with data $(x,y)=(1,1)$ and $(2,0)$, current $w=1$, and step size $0.1$, compute both sample gradients, the full mean-gradient update, and the update from sample 2 alone. Find the expectation and variance of the gradient when one sample is chosen uniformly. (b) Take the first Adam step on the full gradient with $\beta_1=0.9$, $\beta_2=0.999$, learning rate $0.1$, and $\varepsilon$ negligible. Find $m$, $v$, their bias-corrected values, and the step. Then repeat with all gradients multiplied by $10$.

**Check.** (a) Sample gradients $0$ and $4$; full mean gradient $2$ gives $w=0.8$; sample 2 alone gives $w=0.6$. The expectation of the one-sample gradient is $2$ (the full gradient) and its variance is $4$. (b) Full gradient $g=2$: $m=0.2$, $v=0.004$, corrected $\hat m=2$, $\hat v=4$, step $0.1\cdot2/\sqrt4=0.1$. Multiplying the gradients by $10$ leaves the step unchanged at $0.1$.

**Keep:** The sample gradients, the unbiasedness statement, and why the first Adam step does not depend on gradient scale.

## Week 11. Daily study: Days 4-6

### Day 4 Bias-Variance, Regularization, and Soft-Thresholding

**Watch:** W11V4 (up to 60 minutes). **Read:** W11R3, then the "Example: ISTA" slides of W11R4.

**Task.** (a) An estimator $\bar x$ has mean $\mu=2$ and variance $\sigma^2/n=1$. Compare $\bar x$ with the shrunk estimator $c\bar x$ by computing bias, variance, and mean squared error for $c=1$ and $c=\frac45$. (b) Minimise $\frac12(w-2)^2+\frac{\lambda}{2}w^2$ for general $\lambda$ and for $\lambda=\frac32$. (c) Minimise $\frac12(w-z)^2+\lambda|w|$ by soft-thresholding for $\lambda=\frac32$ and $z=2$ and $z=1$, and compare with the $\ell_2$ answers. (d) State which prior gives $\ell_2$ and which gives $\ell_1$, and write the penalty each produces.

**Check.** (a) $c=1$: bias $0$, variance $1$, MSE $1$. $c=\frac45$: bias $-0.4$, variance $0.64$, MSE $0.16+0.64=0.80$. Shrinkage lowers the MSE here. (b) $w^*=\frac{2}{1+\lambda}$, which is $0.8$ for $\lambda=\frac32$. (c) $z=2$: soft-threshold $=0.5$, $\ell_2$ gives $0.8$. $z=1$: soft-threshold $=0$, $\ell_2$ gives $0.4$. The $\ell_1$ penalty produces an exact zero. (d) A Gaussian prior gives $\frac{1}{2\sigma^2}w^2$ ($\ell_2$); a Laplace prior gives a multiple of $|w|$ ($\ell_1$).

**Keep:** The MSE comparison, both minimisers, and one sentence on why $\ell_1$ gives zeros and $\ell_2$ does not.

### Day 5 Lagrange Multipliers and KKT Conditions

**Watch:** W11V5. **Read:** W11R2 (section 5.5) and the KKT slides of W11R4; optionally W11V7 for at most 60 minutes.

**Task.** (a) Minimise $x^2+y^2$ subject to $x+y=1$ with a multiplier, and check the answer by substituting the constraint. (b) Minimise $\frac12(w-2)^2$ subject to $0\le w\le\frac12$ using KKT conditions: find the minimiser, which constraint is active, and the multiplier, and verify the sign condition. (c) For $f(w)=\frac12(w-2)^2+\frac12w^2$ find the unconstrained minimiser, then take one projected-gradient step from $w_0=0.4$ with step size $\frac12$ onto $[0,\frac12]$.

**Check.** (a) $x=y=\frac12$, value $\frac12$, multiplier $1$. (b) $w=\frac12$ with the upper constraint active; stationarity $(w-2)+\mu=0$ gives $\mu=\frac32\ge0$. (c) The unconstrained minimiser is $1$. The gradient at $0.4$ is $-1.2$, so the step lands at $1.0$ and projection gives $0.5$, the constrained minimiser.

**Keep:** The multiplier solution, the KKT sign check, and the projected step.

### Day 6 Optimization Checkpoint

Closed notes. No new video. Repair path: if (a) fails, redo Day 1; (b), redo Day 3; (c), redo Day 5; (d), redo Day 4; then retry a different problem of the same type.

**Task.** (a) For $L=\frac12\|Ax-b\|^2$ with $A=\mathrm{diag}(1,2)$, $b=(1,0)^\top$, and $x=(0,1)^\top$, take one step of size $\frac14$. (b) Average the sample gradients $(2,0)^\top$ and $(0,4)^\top$ and update $\theta=(1,1)^\top$ with step $0.1$. (c) Minimise $x^2+y^2$ subject to $x+y=1$ using a multiplier. (d) Apply soft-thresholding with $\lambda=1$ to $2.5$ and to $-0.4$.

**Check.** (a) Gradient $A^\top(Ax-b)=(-1,4)^\top$, new $x=(\frac14,0)^\top$. (b) Mean gradient $(1,2)^\top$, new $\theta=(0.9,0.8)^\top$. (c) $x=y=\frac12$. (d) $1.5$ and $0$.

**Keep:** Corrected answers, with the failed step named.

---
