# Week 9. Probability II

18 hours in six sessions. Load: medium. Builds on: Week 3 (matrices, symmetric matrices), Week 5 (double integrals), Week 8 (random variables, expectation, variance).

## Why this week matters

**Why learn it.** Noise and random errors add up in predictable ways. Knowing how variance behaves when quantities are added or scaled explains why some estimates are accurate and others are not.

**Where it is used.** The accuracy of a Monte Carlo estimate, why attention scores are divided by a square root, how rounding noise grows, and sensor noise in tracking.

## Overall purpose

Move from one random variable to several. Students learn joint, marginal, and conditional distributions, covariance and the covariance matrix, the law of large numbers and the central limit theorem, and the multivariate Gaussian with its transformation rule $A\Sigma A^\top$. The week's working habit is to ask how variance behaves when random quantities are added, averaged, or multiplied by a matrix. That habit explains why the error of a Monte Carlo estimate falls like $1/\sqrt n$, why rounding noise from many operations grows like a square root, and why attention scores are scaled by $\sqrt{d_k}$.

**Scope and fit:** MIT 6.041SC (Tsitsiklis) continues from Week 8; Strang's 18.065 lecture supplies the covariance matrix; Harvard Stat 110 supplies the multivariate normal (metadata only, see the gap note). Measure-theoretic proofs, characteristic functions, and Gaussian processes are outside this week. Statistical estimation from data is Week 10.

## Connecting the mathematics to examples

- **Attention score scaling.** If the components of a query $q$ and key $k$ are independent with mean $0$ and variance $1$, then $\mathrm{Var}(q\cdot k)=d_k$. This is the variance rule for sums (Day 2) and the reason for dividing by $\sqrt{d_k}$.
- **Monte Carlo and sampling.** Averaging $n$ independent samples cuts the standard error by $\sqrt n$ (Day 3). Best-of-$N$ and sampled estimates of expected reward use the same fact.
- **Quantization and rounding noise.** A rounding error uniform on an interval of width $\Delta$ has variance $\Delta^2/12$; many independent errors add in variance (Day 4).
- **Correlated noise and the Kalman filter.** A covariance matrix describes noise that is correlated across coordinates; its transformation by a matrix prepares Week 12 (Day 5).

## Resources

All pages inspected on 13 December 2026. "Content checked" means the transcript or PDF text was read, not that a video was watched.

| ID | Resource and assigned portion | Role | Access and runtime | Verification |
|---|---|---|---|---|
| W09V1 | MIT 6.041SC (Tsitsiklis), Lecture 9, "Multiple Continuous RVs". [Video](https://ocw.mit.edu/courses/6-041sc-probabilistic-systems-analysis-and-applied-probability-fall-2013/resources/lecture-9-video/) | Core, Day 1 | Free. 00:50:51 | Content checked |
| W09V2 | MIT 18.065 (Strang), Lecture 20, "Definitions and Inequalities". Covariance matrix from about 30:00 to the end. [OCW page](https://ocw.mit.edu/courses/18-065-matrix-methods-in-data-analysis-signal-processing-and-machine-learning-spring-2018/resources/lecture-20-definitions-and-inequalities/) | Core, Day 2 | Free. Transcript ends at 54:58 | Content checked (transcript) |
| W09V3 | 6.041SC, Lecture 19, "Weak Law of Large Numbers". [Video](https://ocw.mit.edu/courses/6-041sc-probabilistic-systems-analysis-and-applied-probability-fall-2013/resources/lecture-19-video/) | Core, Day 3 | Free. 00:50:13 | Content checked |
| W09V4 | 6.041SC, Lecture 20, "Central Limit Theorem". [Video](https://ocw.mit.edu/courses/6-041sc-probabilistic-systems-analysis-and-applied-probability-fall-2013/resources/lecture-20-video/) | Core, Day 4 | Free. 00:51:23 | Content checked |
| W09V5 | Harvard Stat 110 (Blitzstein), Lecture 30, "Chi-Square, Student-t, Multivariate Normal". [YouTube](https://www.youtube.com/watch?v=MF-XSJOsGqw) | Core, Day 5 (watch the multivariate normal part only) | Free. 47:28 | Metadata checked only. Flag: I did not read its transcript, so the segment boundaries are not known; preview before assigning |
| W09V6 | Stat 110, Lecture 29 [YouTube](https://www.youtube.com/watch?v=OprNqnHsVIA) and Lecture 21 [YouTube](https://www.youtube.com/watch?v=IujCYxtpszU) | Optional, Days 2 and 5 | Free | Metadata checked |
| W09R1 | MIT 18.05, class 7a and 7b, covariance and correlation (11 and 10 pp.); class 6a and 6b, joint distributions (8 and 14 pp.; use sections 1-4 and 5 of 6b). Links: [class 6a](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/resources/mit18_05_s22_class06-prep-a_pdf/), [class 6b](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/resources/mit18_05_s22_class06-prep-b_pdf/), [class 7a](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/resources/mit18_05_s22_class07-prep-a_pdf/), [class 7b](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/resources/mit18_05_s22_class07-prep-b_pdf/) | Core, Days 1-2 | Free | Content checked |
| W09R2 | Art Owen, *Monte Carlo theory, methods and examples*, Chapter 2, sections 2.1-2.2 (pp. 15-21). [PDF](https://artowen.su.domains/mc/Ch-intro.pdf) | Core, Day 3 | Free to read | Content checked |
| W09R3 | Chuong Do, Stanford CS229, "The Multivariate Gaussian Distribution", sections 1, 2, and 5. [PDF](https://cs229.stanford.edu/section/gaussians.pdf) | Core, Day 5 | Free | Content checked |
| W09R4 | Julius O. Smith III, "Round-Off Error Variance" (Mathematics of the DFT). [Page](https://ccrma.stanford.edu/~jos/mdft/Round_Off_Error_Variance.html) | Clarification, Day 4 | Free | Content checked |
| W09R5 | Vaswani et al., "Attention Is All You Need", footnote 4 (variance of the dot product). [arXiv](https://arxiv.org/abs/1706.03762) | Example, Day 2 | Free | Content checked |

## Alternative video sources (not YouTube)

Video lectures on other platforms that can replace or supplement the YouTube portions of the same days. Nothing in this table was watched. The YouTube portions above stay the main plan.

| ID | Platform, course and link | Days it can replace, and topic | Access | Verification |
|---|---|---|---|---|
| W09A1 | Coursera (DeepLearning.AI), "Probability & Statistics for Machine Learning & Data Science". [Course](https://www.coursera.org/learn/machine-learning-probability-and-statistics) | Day 1: joint, marginal, conditional distributions. Day 2: covariance matrix. Day 3: law of large numbers. Day 4: central limit theorem | Enroll free; materials need a paid Certificate or trial | Content checked (lesson list read). Not watched |
| W09A2 | Coursera (University of Colorado Boulder), "Probability Foundations for Data Science and AI". [Course](https://www.coursera.org/learn/probability-theory-foundation-for-data-science) | Day 1: jointly distributed random variables. Day 2: covariance and correlation. Day 4: central limit theorem | Enroll free; materials need a paid Certificate or trial | Content checked (lesson list read). Not watched |
| W09A3 | Coursera (Johns Hopkins), "Advanced Probability and Statistical Methods". [Course](https://www.coursera.org/learn/advanced-probability-and-statistical-methods) | Day 1: joint distributions. Days 3-4 partly: Chebyshev, central limit theorem | Enroll free; materials need a paid Certificate or trial | Content checked (lesson list read). Not watched |
| W09A4 | DataCamp (Alexander A. Ramírez M.), "Foundations of Probability in Python". [Course](https://campus.datacamp.com/courses/foundations-of-probability-in-python) | Days 2-3 partly: chapter 4 videos "From sample mean to population mean", "Adding random variables". No Monte Carlo, no covariance matrix | Paid course; first chapter is a free preview | Content checked (lesson titles and free-preview flags read from DataCamp's public course pages). Not watched |
| W09A5 | Coursera (UC Santa Cruz, Bayesian Statistics: Techniques and Models). [Course](https://www.coursera.org/learn/mcmc-bayesian-statistics). Lectures: Module 1: "Monte Carlo integration" (9 min), "Monte Carlo error and marginalization" (6 min), "Computing Monte Carlo error" (14 min). | Day 3: Monte Carlo estimate and its error (JAGS in R; posterior-expectation examples) | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |
| W09A6 | Coursera (University of Colorado Boulder, Computational Bayesian Statistics for Data Science). [Course](https://www.coursera.org/learn/computational-bayesian-statistics-for-data-science). Lectures: Module 1: "Numeric Integration and Monte Carlo Estimation" (20 min). | Day 3: Monte Carlo estimation (one lecture; title only) | Enroll free; materials need a paid Certificate or trial | Metadata checked (title only). Not watched |
| W09A7 | Coursera (Imperial College London, Mathematics for Machine Learning: PCA). [Course](https://www.coursera.org/learn/pca-machine-learning). Lectures: Module 1: "Effect on the mean" (5 min), "Effect on the (co)variance" (4 min), "Variance of higher-dimensional datasets" (5 min). | Day 5: the dataset-level rule $\operatorname{Cov}(Ax+b)=A S A^\top$ (not Gaussian-specific) | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |
| W09A8 | Coursera (Dartmouth, Foundations for Machine Learning). [Course](https://www.coursera.org/learn/foundations-machine-learning-dartmouth). Lectures: Module 7: "Multivariate Gaussian, Part 1" (16 min), "Part 2" (8 min), "Part 3" (5 min), "Part 4" (9 min). | Day 5: multivariate Gaussian (the page does not show whether $A\Sigma A^\top$ is derived) | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |
| W09A9 | Coursera (Johns Hopkins, Caffo, Advanced Linear Models for Data Science 2: Statistical Linear Models). [Course](https://www.coursera.org/learn/linear-models-2). Lectures: Module 1: "Multivariate variances and covariances" (6 min), "Multivariate covariance and variance matrix operations" (6 min); Module 2: "Normals and multivariate normals" (9 min), "Normal conditional distributions" (9 min). | Day 2: covariance matrices. Day 5: multivariate normal, conditional normal (titles only) | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |
| W09A10 | Coursera (University of Colorado Boulder, Statistical Estimation for Data Science and AI). [Course](https://www.coursera.org/learn/statistical-inference-for-estimation-in-data-science). Lectures: "Variance and Covariance" (17 min), "Distributions of Sums" (23 min), "The Weak Law of Large Numbers" (22 min). | Day 2: variance and covariance, sums. Day 3: law of large numbers (titles only) | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |
| W09A11 | Coursera (HKUST, Discrete Math for Computer Science - Counting & Probability). [Course](https://www.coursera.org/learn/discrete-mathematics-for-computer-science-counting-probability). Lectures: Module 8: "Variance and Standard Deviation_Definition" (8 min), "Variance_Theorem" (2 min), "Bienaymé's Formula_Theorem & Proof" (3 min), "Bienaymé's Formula_Example1" (3 min, optional), "Example2" (6 min, optional). | Day 2: variance of a sum of independent variables (Bienaymé's formula) | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |

**Solved practice.** 6.041SC recitation solutions: [recitation 9](https://ocw.mit.edu/courses/6-041sc-probabilistic-systems-analysis-and-applied-probability-fall-2013/resources/mit6_041scf13_rec09_sol/), [recitation 20](https://ocw.mit.edu/courses/6-041sc-probabilistic-systems-analysis-and-applied-probability-fall-2013/resources/mit6_041scf13_rec20_sol/), [recitation 21](https://ocw.mit.edu/courses/6-041sc-probabilistic-systems-analysis-and-applied-probability-fall-2013/resources/mit6_041scf13_rec21_sol/); [assignment 5 problems](https://ocw.mit.edu/courses/6-041sc-probabilistic-systems-analysis-and-applied-probability-fall-2013/resources/mit6_041scf13_assn05/) and [solutions](https://ocw.mit.edu/courses/6-041sc-probabilistic-systems-analysis-and-applied-probability-fall-2013/resources/mit6_041scf13_assn05_sol/). 18.05 solutions: [class 06a](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/resources/mit18_05_s22_class06a_pset_sol_pdf/), [class 06b](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/resources/mit18_05_s22_class06b_pset_sol_pdf/), [class 07](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/resources/mit18_05_s22_class07_pset_sol_pdf/). All were opened and read.

**Known gaps.** No verified university video covers the multivariate Gaussian in detail or Monte Carlo as a method; Do's notes and Owen's chapter carry them. The Stat 110 lecture is metadata checked only. The MIT lectures give variance rules through examples rather than as a stated list: Day 2's task makes you write the rules down.

## Week 9. Daily study: Days 1-3

### Day 1 Joint, Marginal, and Conditional Distributions

**Watch:** W09V1. **Read:** W09R1 (class 6a and 6b). Practice: 6.041SC recitation 9 solutions.

**Task.** (a) The joint table of $X$ and $Y$ (both $0/1$) has $P(0,0)=0.4$, $P(0,1)=0.1$, $P(1,0)=0.2$, $P(1,1)=0.3$. Find both marginals, $P(Y=1\mid X=1)$, and say whether $X$ and $Y$ are independent. (b) Find $E[XY]$. (c) For the density $f(x,y)=x+y$ on the unit square, check that it integrates to $1$ and find $P(X<\tfrac12)$.

**Check.** (a) $X$: $(0.5,0.5)$; $Y$: $(0.6,0.4)$; $P(Y=1\mid X=1)=0.3/0.5=0.6$. Not independent, since $P(1,1)=0.3\ne0.5\cdot0.4=0.2$. (b) $E[XY]=P(1,1)=0.3$. (c) $\int_0^1\!\int_0^1(x+y)\,dy\,dx=1$. The marginal of $X$ is $x+\tfrac12$, so $P(X<\tfrac12)=\tfrac18+\tfrac14=\tfrac38$.

**Keep:** The joint table with its marginals and the independence test written as "joint equals product of marginals".

### Day 2 Covariance, Covariance Matrix, and Variance of Sums

**Watch:** W09V2 (from about 30:00). **Read:** W09R1 (class 7a and 7b), W09R5 (footnote 4). Practice: 6.041SC recitation 20 solutions.

**Task.** (a) Using the Day 1 table, find $\mathrm{Var}(X)$, $\mathrm{Var}(Y)$, $\mathrm{Cov}(X,Y)$, and the correlation. (b) Write the covariance matrix $\Sigma$ and find its determinant. (c) Find $\mathrm{Var}(X+Y)$ and say which rule you used. (d) The components of $q$ and $k$ are $64$ independent variables with mean $0$ and variance $1$ each. Find the variance and standard deviation of $q\cdot k=\sum_i q_ik_i$.

**Check.** (a) $0.25$, $0.24$, $\mathrm{Cov}=0.3-0.5\cdot0.4=0.1$, correlation $0.1/\sqrt{0.06}\approx0.408$. (b) $\Sigma=\begin{pmatrix}0.25&0.1\\0.1&0.24\end{pmatrix}$ with determinant $0.06-0.01=0.05$. (c) $0.25+0.24+2(0.1)=0.69$, by $\mathrm{Var}(X+Y)=\mathrm{Var}X+\mathrm{Var}Y+2\mathrm{Cov}(X,Y)$. (d) Each term $q_ik_i$ has variance $1$ and the terms are independent, so the variance is $64$ and the standard deviation is $8$.

**Keep:** The variance-of-a-sum rule, the matrix $\Sigma$, and the sentence "dividing by $\sqrt{d_k}$ restores variance $1$".

### Day 3 Law of Large Numbers and Monte Carlo

**Watch:** W09V3. **Read:** W09R2. Practice: 6.041SC recitation 21 solutions and 18.05 class 6 solutions.

**Task.** (a) For $U$ uniform on $(0,1)$ find the variance and the standard error of the mean of $n=100$ independent draws. (b) To estimate $E[U^2]$ by averaging $U_i^2$, find the variance of one sample and the standard error for $n=10^4$. (c) For $n=100$ and $\varepsilon=0.1$, use Chebyshev's inequality to bound $P(|\bar U-0.5|\ge\varepsilon)$. (d) By what factor must $n$ grow to cut the standard error by $10$?

**Check.** (a) $\tfrac1{12}\approx0.0833$; $\sqrt{\tfrac1{12\cdot100}}\approx0.0289$. (b) $\mathrm{Var}(U^2)=\tfrac15-\tfrac19=\tfrac4{45}$; standard error $\sqrt{\tfrac{4}{45\cdot10^4}}\approx0.00298$. (c) $\mathrm{Var}(\bar U)=\tfrac1{1200}$, so the bound is $\tfrac{1/1200}{0.01}=\tfrac1{12}\approx0.083$. (d) A factor of $100$.

**Keep:** The standard error formula $\sigma/\sqrt n$ and its use in (a), (b), and (d).

## Week 9. Daily study: Days 4-6

### Day 4 Central Limit Theorem and Rounding Noise

**Watch:** W09V4. **Read:** W09R4. Practice: 6.041SC assignment 5 solutions.

**Task.** (a) A rounding error is uniform on an interval of width $\Delta=0.1$. Find its mean, variance, and standard deviation. (b) Sum $100$ independent such errors. Find the standard deviation of the sum. (c) Use the normal approximation to estimate $P(|\text{sum}|<0.5)$, giving the $z$ value you use. (d) State in one sentence what the central limit theorem says and one condition it needs.

**Check.** (a) Mean $0$, variance $\Delta^2/12=0.000833$, standard deviation $\approx0.0289$. (b) $0.0289\cdot\sqrt{100}\approx0.2887$. (c) $z=0.5/0.2887\approx1.732$, so the probability is $2\Phi(1.732)-1\approx0.9167$. (d) A sum of many independent variables with finite variance, standardised, is close to a standard normal; the variables must be independent (or only weakly dependent) with finite variance.

**Keep:** The variance $\Delta^2/12$ and the square-root growth of the sum's standard deviation.

### Day 5 The Multivariate Gaussian

**Watch:** W09V5 (multivariate normal part). **Read:** W09R3. Practice: Do's notes, the worked formulas in section 2.

**Task.** Let $X\sim N(\mu,\Sigma)$ with $\mu=(1,2)^\top$ and $\Sigma=\begin{pmatrix}2&1\\1&2\end{pmatrix}$. (a) Find $\det\Sigma$ and the constant $\frac{1}{2\pi\sqrt{\det\Sigma}}$ in the density. (b) For $A=\begin{pmatrix}1&1\\1&-1\end{pmatrix}$ find the mean and covariance of $AX$, and say whether the two components of $AX$ are uncorrelated. (c) A Cholesky factor of $\Sigma$ is $L=\begin{pmatrix}\sqrt2&0\\1/\sqrt2&\sqrt{1.5}\end{pmatrix}$. Check $LL^\top=\Sigma$ and compute the sample $X=\mu+LZ$ for $Z=(1,-1)^\top$.

**Check.** (a) $\det\Sigma=3$; the constant is $\frac1{2\pi\sqrt3}\approx0.0919$. (b) Mean $A\mu=(3,-1)^\top$; covariance $A\Sigma A^\top=\begin{pmatrix}6&0\\0&2\end{pmatrix}$, so the components are uncorrelated (for a Gaussian, also independent). (c) $LL^\top$ has entries $2$, $1$, $1$, $\tfrac12+\tfrac32=2$, equal to $\Sigma$; $X\approx(2.414,\,1.482)^\top$.

**Keep:** The rule $\mathrm{Cov}(AX)=A\Sigma A^\top$ and the recipe $X=\mu+LZ$.

### Day 6 Probability II Checkpoint

Closed notes. No new video. Repair path: if (a) fails, redo Day 1; (b), Day 2; (c), Day 3; (d), Day 5; then retry a different problem of the same type.

**Task.** (a) The joint table has $P(0,0)=0.1$, $P(0,1)=0.3$, $P(1,0)=0.2$, $P(1,1)=0.4$. Find the marginal of $Y$ and $\mathrm{Cov}(X,Y)$. (b) With the same table find $\mathrm{Var}(X-Y)$. (c) The standard error of the mean of $n=400$ uniform$(0,1)$ draws. (d) $X$ has covariance $\Sigma=\mathrm{diag}(4,1)$. Find $\mathrm{Var}(X_1+2X_2)$ using $A=(1\ \ 2)$.

**Check.** (a) $Y$: $(0.3,0.7)$; $\mathrm{Cov}=0.4-0.6\cdot0.7=-0.02$. (b) $\mathrm{Var}X=0.24$, $\mathrm{Var}Y=0.21$, so $0.24+0.21-2(-0.02)=0.49$. (c) $\sqrt{\tfrac1{12\cdot400}}\approx0.0144$. (d) $A\Sigma A^\top=4+4=8$.

**Keep:** Corrected answers, with the failed step named.

---
