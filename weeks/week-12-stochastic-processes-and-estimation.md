# Week 12. Stochastic Processes and Estimation

18 hours in six sessions. Load: medium. Builds on: Week 3 (least squares), Week 7 (state recurrences), Week 9 (covariance and the Gaussian), Week 10 (Bayes and MAP).

## Why this week matters

**Why learn it.** Most real data arrive as a sequence in time, and most of it is noisy. This week shows how to carry a belief forward and update it with each new measurement.

**Where it is used.** Tracking a moving object with noisy sensors (the Kalman filter), text generated one token at a time, and a queue of requests.

## Overall purpose

Extend uncertainty from one random variable to a sequence of states. Students propagate a Markov chain, find its stationary distribution, combine a Gaussian prior with a Gaussian measurement as a precision-weighted average, and assemble these pieces into the Kalman filter: predict with a state recurrence, then correct with a measurement. The week ends with rejection sampling, whose acceptance rule $\min(1,p/q)$ returns in Week 13 as an importance ratio.

**Scope and fit:** MIT 6.041SC supplies the Markov-chain and Bayesian lectures. The Kalman filter is built from three short sources: the MathWorks series for the picture, Faragher's note for the one-dimensional derivation, and Stanford EE363 slides for the matrix form through Gaussian conditioning. Rejection sampling comes from MacKay (Cambridge). Nonlinear filters (EKF), Riccati recursion, observer design, hidden Markov models, and Markov-chain Monte Carlo are outside this week.

## Connecting the mathematics to examples

- **Tracking from noisy sensors.** The scalar Kalman cycle in Day 4 is a position estimate: the variance grows in the predict step and shrinks in the update step.
- **Token generation as a Markov chain.** A language model that picks the next token from the previous one is a transition matrix; Day 1 and Day 2 use two-state versions of it. Real models condition on much more, so treat this as the smallest model of the idea.
- **Speculative decoding.** A cheap draft model proposes a token from $q$; the target model accepts it with probability $\min(1,p/q)$ and otherwise resamples from the residual. Day 5 shows by calculation that the output is distributed exactly as $p$.
- **Request queue.** A queue length is a Markov chain on the counts; the optional Lecture 18 of 6.041SC covers the birth-death case.

## Resources

All pages inspected on 13 December 2026. "Transcript read" means the official transcript was read, not that the video was watched. YouTube runtimes were not visible to the research tools, so they are marked not verified.

| ID | Resource and assigned portion | Role | Access and runtime | Verification |
|---|---|---|---|---|
| W12V1 | MIT 6.041SC, Lecture 16, "Markov Chains I" (John Tsitsiklis). Whole lecture. [OCW page](https://ocw.mit.edu/courses/6-041sc-probabilistic-systems-analysis-and-applied-probability-fall-2013/pages/unit-iii/lecture-16/) | Core, Day 1 | Free. 00:52:06 | Content checked (transcript read) |
| W12V2 | MIT 6.041SC, Lecture 17, "Markov Chains II". Whole lecture. [OCW page](https://ocw.mit.edu/courses/6-041sc-probabilistic-systems-analysis-and-applied-probability-fall-2013/pages/unit-iii/lecture-17/) | Core, Day 2 | Free. 00:51:25 | Content checked (steady state, balance equations, periodic chains in the transcript) |
| W12V3 | MIT 6.041SC, Lecture 22, "Bayesian Statistical Inference II". Whole lecture. [OCW page](https://ocw.mit.edu/courses/6-041sc-probabilistic-systems-analysis-and-applied-probability-fall-2013/pages/unit-iv/lecture-22/) | Core, Day 3 | Free. 00:52:16 | Content checked (the prior mean is treated as an extra observation in a weighted average, weights $1/\sigma^2$) |
| W12V4 | MathWorks, "Understanding Kalman Filters", Part 3 "An Optimal State Estimator" ([page](https://www.mathworks.com/videos/understanding-kalman-filters-part-3-optimal-state-estimator--1490710645421.html)) and Part 4 "An Optimal State Estimator Algorithm" ([page](https://www.mathworks.com/videos/understanding-kalman-filters-part-4-optimal-state-estimator-algorithm--1493129749201.html)) | Core, Day 4. Company-made, not a university course | Free. 6:42 and 8:36 | Metadata checked (Part 4 page confirms predict and update steps, Kalman gain, covariance) |
| W12V5 | Cyrill Stachniss (University of Bonn), "Kalman Filter - 5 Minutes with Cyrill" ([YouTube](https://www.youtube.com/watch?v=o_HW6GnLqvg)); the long "Kalman Filter & EKF" video ([YouTube](https://www.youtube.com/watch?v=E-6paM_Iwfc)) only up to its one-dimensional example. [Course list](https://www.ipb.uni-bonn.de/online-training-robotics/) | Clarification, Day 4 | Free. Runtime not verified | Metadata checked |
| W12V6 | David MacKay (Cambridge), Lecture 12, "Monte Carlo Methods (I)": watch only the rejection-sampling part. [Lecture index](https://www.inference.org.uk/itprnn_lectures/) | Core with a caveat, Day 5 | Free. About 908 MB mp4. Runtime not verified; the rejection-sampling start time is not identified | Metadata checked |
| W12R1 | Grinstead and Snell, *Introduction to Probability*, Chapter 11: section 11.1 (pp. 405-416) and section 11.3 (pp. 433-447). [Free PDF of the book](https://math.dartmouth.edu/~prob/prob/prob.pdf) | Core, Days 1 and 2 | Free | Content checked (table of contents and opening of 11.1). Solutions to odd exercises were not found |
| W12R3 | MIT 18.05, "Class 14 reading: Continuous Data with Continuous Priors" (normal prior with normal data). [PDF](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/mit18_05_s22_class14-prep.pdf) | Optional, Day 3 | Free | Metadata checked |
| W12R4 | Ramsey Faragher, "Understanding the Basis of the Kalman Filter Via a Simple and Intuitive Derivation" (IEEE Signal Processing Magazine). [PDF, 5 pp., UIUC copy](https://courses.grainger.illinois.edu/ECE420/fa2022/7_UnderstandingKalmanFilter.pdf) | Core, Day 4 | Free | Content checked (product of two Gaussians, Kalman gain) |
| W12R5 | Stanford EE363 (Sanjay Lall), "The Kalman filter" slides: Gauss-Markov model, measurement update, time update. [PDF, 28 slides](https://ee363.stanford.edu/lectures/021_kf.pdf) | Core, Day 4 | Free | Content checked. Skip the steady-state and Riccati slides |
| W12R6 | MacKay, *Information Theory, Inference, and Learning Algorithms*, section 29.3 (pp. 364-365), optionally 29.1-29.2. [Free PDF of the book](http://www.inference.org.uk/itprnn/book.pdf) | Core, Day 5 | Free for on-screen viewing | Content checked |
| W12R7 | Stanford MS&E 319, Lecture 10 slides, "Speculative Decoding and Efficient Inference" (course term not stated on the slides). The acceptance rule and residual slides only. [PDF](https://web.stanford.edu/class/msande319/lectures/lecture-10-slides-animated.pdf) | Optional, example only | Free | Content checked (acceptance rule $\min(1,p/q)$, residual $[p-q]_+$, proof that the output is $p$) |
| W12R8 | Leviathan, Kalman, Matias, "Fast Inference from Transformers via Speculative Decoding", section 2.3 and Appendix A. [arXiv](https://arxiv.org/abs/2211.17192) | Optional, example only | Free | Content checked in the Week 13 research (PDF text extracted) |

## Alternative video sources (not YouTube)

Video lectures on other platforms that can replace or supplement the YouTube portions of the same days. Nothing in this table was watched. The YouTube portions above stay the main plan.

| ID | Platform, course and link | Days it can replace, and topic | Access | Verification |
|---|---|---|---|---|
| W12A1 | Coursera (University of Colorado Boulder), "Discrete-Time Markov Chains and Monte Carlo Methods". [Course](https://www.coursera.org/learn/discrete-time-markov-chains-monte-carlo-methods) | Day 1: Markov chains, transition matrix, Chapman-Kolmogorov. Day 2: stationary distributions. Day 5: accept-reject sampling | Enroll free; materials need a paid Certificate or trial | Content checked (lesson list read). Not watched |
| W12A2 | Coursera (University of Colorado Boulder), "Linear Kalman Filter Deep Dive (and Target Tracking)". [Course](https://www.coursera.org/learn/kalman-filter-deep-dive-target-tracking) | Day 4: predict and correct steps, Kalman gain, derivation | Enroll free; materials need a paid Certificate or trial | Content checked (lesson list read). Not watched |
| W12A3 | Coursera (University of Colorado Boulder), "Kalman Filter Boot Camp (and State Estimation)". [Course](https://www.coursera.org/learn/kalman-filter-boot-camp-state-estimation) | Day 4: key concepts, a worked example. Day 3 partly: uncertainty, mean and covariance | Enroll free; materials need a paid Certificate or trial | Content checked (lesson list read). Not watched |
| W12A4 | NPTEL (IIT Kharagpur), "Estimation of Signals and Systems". [Course](https://nptel.ac.in/courses/108105059) | Day 4: Kalman filter model and derivation (lectures of about 50 minutes as displayed) | Free audit; MP4 downloads listed (player may be YouTube-backed) | Content checked (lesson list read). Not watched |
| W12A5 | NPTEL (IIT Kanpur), "Perception Algorithms for Autonomous Systems". [Course](https://nptel.ac.in/courses/127104001?tab=lessons) | Day 4: Kalman filter fundamentals and properties. Day 3 partly: recursive Bayes estimation | Free audit; MP4 downloads listed (player may be YouTube-backed) | Content checked (lesson list read). Not watched |
| W12A6 | Coursera (Duke, Bayesian Statistics). [Course](https://www.coursera.org/learn/bayesian). Lectures: Module 2: "Bayes Updating" (3 min); Module 3: "The Normal-Normal Conjugate Families" (4 min); Module 4: "The Normal-Gamma Conjugate Family" (6 min). | Day 3: Gaussian updating (scalar only; short) | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |
| W12A7 | Coursera (UC Santa Cruz, Bayesian Statistics: From Concept to Data Analysis). [Course](https://www.coursera.org/learn/bayesian-statistics). Lectures: Module 4: "Lesson 10.1 Normal likelihood with variance known" (4 min). | Day 3: normal likelihood with known variance (title only) | Enroll free; materials need a paid Certificate or trial | Metadata checked (title only). Not watched |
| W12A8 | Coursera (University of Colorado Boulder, Discrete-Time Markov Chains and Monte Carlo Methods). [Course](https://www.coursera.org/learn/discrete-time-markov-chains-monte-carlo-methods). Lectures: Module 4: "Introduction to Stationary Distributions" (14 min), "Finding a Stationary Distribution" (12 min), "Existence and Uniqueness of the Stationary Distribution" (24 min), "Rate of Convergence to Stationarity: The Eigenvalue Connection" (11 min); Module 5: "The Accept-Reject Method, Part 1" (17 min), "Part 2" (11 min). | Day 2: stationary distribution. Day 5: rejection sampling. Same course as W12A1 | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |
| W12A9 | Coursera (University of Colorado Boulder, Computational Bayesian Statistics for Data Science). [Course](https://www.coursera.org/learn/computational-bayesian-statistics-for-data-science). Lectures: Module 2: "Rejection Sampling Procedure" (8 min), "Proof of Rejection Sampling" (17 min), "Rejection Sampling Example in R: Part 1" (11 min), "Part 2" (15 min). | Day 5: rejection sampling (proof included; examples in R) | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |
| W12A10 | Coursera (University of Pittsburgh, Bayesian Inference Fundamentals). [Course](https://www.coursera.org/learn/bayesian-inference-fundamentals-odc). Lectures: Module 3: "Rejection Sampling" (4 min video); a 30-minute reading and a 60-minute lab on the same topic. | Day 5: rejection sampling (short video, then reading and lab) | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |

**Solved practice.** MIT 6.041SC Recitation 18 and Tutorial 9 with solutions (Markov chains: [tutorial 9 solutions](https://ocw.mit.edu/courses/6-041sc-probabilistic-systems-analysis-and-applied-probability-fall-2013/resources/mit6_041scf13_tut09_sol/)) and Recitation 22 ([problems](https://ocw.mit.edu/courses/6-041sc-probabilistic-systems-analysis-and-applied-probability-fall-2013/resources/mit6_041scf13_rec22/), [solutions](https://ocw.mit.edu/courses/6-041sc-probabilistic-systems-analysis-and-applied-probability-fall-2013/resources/mit6_041scf13_rec22_sol/)) and Tutorial 11 ([solutions](https://ocw.mit.edu/courses/6-041sc-probabilistic-systems-analysis-and-applied-probability-fall-2013/resources/mit6_041scf13_tut11_sol/)) on Bayesian inference are metadata checked, for example [Recitation 18](https://ocw.mit.edu/courses/6-041sc-probabilistic-systems-analysis-and-applied-probability-fall-2013/resources/mit6_041scf13_rec18/) with its [solution](https://ocw.mit.edu/courses/6-041sc-probabilistic-systems-analysis-and-applied-probability-fall-2013/resources/mit6_041scf13_rec18_sol/). No solved Kalman problems were found, so the Check lines below carry the answers.

**Known gaps.** The MacKay rejection-sampling segment is not isolated and its start time is unknown, so find it by topic (it follows importance sampling) and fall back to W12R6 and W12R7 if the file is too large. No short university video on rejection sampling was found. The Bertsekas and Tsitsiklis textbook is not free. The Stachniss long video mixes in the extended Kalman filter, which is out of scope.

## Week 12. Daily study: Days 1-3

### Day 1 Markov Chains and Transition Matrices

**Watch:** W12V1. **Read:** W12R1, section 11.1.

**Task.** Use row distributions and a row-stochastic matrix: rows are current states, columns are next states. (a) For $P=\begin{bmatrix}0.8&0.2\\0.3&0.7\end{bmatrix}$ and $\pi_0=(1,0)$, compute $\pi_1=\pi_0P$ and $\pi_2=\pi_1P$ and verify each sums to one. (b) Compute $P^2$ and check that $\pi_0P^2=\pi_2$. (c) Read the two states as "token A" and "token B" and say in words what $P^2_{12}$ means.

**Check.** (a) $\pi_1=(0.8,0.2)$, $\pi_2=(0.7,0.3)$. (b) $P^2=\begin{bmatrix}0.70&0.30\\0.45&0.55\end{bmatrix}$ and its first row is $\pi_2$. (c) $P^2_{12}=0.30$ is the probability of being at B two steps after being at A.

**Keep:** Two distributions with normalisation checks and $P^2$.

### Day 2 Stationary Distributions and Convergence

**Watch:** W12V2. **Read:** W12R1, section 11.3.

**Task.** (a) For the same $P$, solve $\pi P=\pi$ with $\pi_1+\pi_2=1$. (b) Find the eigenvalues of $P$ and show that $\pi_n-\pi^*=0.5^n(\pi_0-\pi^*)$ for $\pi_0=(1,0)$. Check it at $n=2$. (c) A chain on two tokens has $P=\begin{bmatrix}0.5&0.5\\0.2&0.8\end{bmatrix}$. Find its stationary distribution and say which token it visits more often in the long run.

**Check.** (a) $\pi^*=(0.6,0.4)$. (b) The eigenvalues are $1$ and $0.5$. $\pi_0-\pi^*=(0.4,-0.4)$, so $\pi_2-\pi^*=(0.1,-0.1)$, which matches $(0.7,0.3)-(0.6,0.4)$. (c) $\pi^*=(\frac27,\frac57)$; the second token is visited more often.

**Keep:** The stationary vector, the eigenvalue $0.5$ as the convergence rate, and the Week 3 and Week 7 link: powers of a matrix are governed by its eigenvalues.

### Day 3 Bayesian Updating with Gaussians

**Watch:** W12V3. **Read:** W12R3 (optional); revisit Week 10 Day 2.

**Task.** (a) A prior is $X\sim N(2,4)$ and the observation is $Z=X+V=5$ with independent $V\sim N(0,1)$. Compute $K=\frac{P}{P+R}$, the posterior mean $m+K(z-m)$, and the posterior variance $(1-K)P$. (b) Check the mean and variance by the precision-weighted form: the precisions are $\frac14$ and $1$. (c) Now let the state move as $x_{k+1}=x_k+w_k$ with $Q=1$. What are the predicted mean and variance from the posterior in (a)?

**Check.** (a) $K=\frac45$, mean $4.4$, variance $0.8$. (b) Mean $\frac{2\cdot\frac14+5\cdot1}{1.25}=4.4$ and variance $\frac1{1.25}=0.8$. (c) Mean stays $4.4$ and the variance becomes $0.8+1=1.8$.

**Keep:** The gain, posterior, and the sentence "the posterior mean is a precision-weighted average of the prior and the measurement".

## Week 12. Daily study: Days 4-6

### Day 4 The Kalman Filter

**Watch:** W12V4 (Parts 3 and 4) and W12V5 (5-minute video). **Read:** W12R4, then W12R5 (the measurement-update and time-update slides).

**Task.** (a) A scalar Gaussian state has previous mean $0$ and variance $1$. It evolves as $X_{\text{next}}=X+W$ with $Q=1$ and is observed as $Z=X_{\text{next}}+V=3$ with $R=1$. Compute prediction, gain, and posterior. Then run a second cycle with the same $Q$, $R$, and $z=3$. (b) Matrix prediction: mean $m=(1,2)^\top$, covariance $P=\mathrm{diag}(1,4)$, $A=\mathrm{diag}(1,\frac12)$, $Q=\mathrm{diag}(\frac12,1)$. Compute the next mean and covariance. (c) Matrix update: predicted mean $(1,0)^\top$, predicted covariance $\mathrm{diag}(1,2)$, $H=\begin{bmatrix}1&0\end{bmatrix}$, $R=1$, $z=3$. Compute $K$, the new mean, and the new covariance, and explain the second diagonal entry.

**Check.** (a) Prediction: mean $0$, variance $2$. $K=\frac23$, posterior mean $2$, variance $\frac23$. Second cycle: predicted variance $\frac53$, $K=\frac58$, mean $\frac{21}8=2.625$, variance $\frac58$. (b) Mean $(1,1)^\top$, covariance $\mathrm{diag}(\frac32,2)$. (c) $K=(\frac12,0)^\top$, mean $(2,0)^\top$, covariance $\mathrm{diag}(\frac12,2)$. The second coordinate is not measured and not correlated with the first, so its variance does not change.

**Keep:** One predict/update table, the matrix shapes, and the sentence "predict grows the variance, update shrinks it".

### Day 5 Rejection Sampling and Speculative Decoding

**Watch:** W12V6, rejection-sampling segment only; if the file is too large, read W12R6. **Read:** W12R6; optional W12R7 and W12R8.

**Task.** (a) The target is $p=(0.5,0.3,0.2)$ on $\{a,b,c\}$ and the proposal is uniform, $q=(\frac13,\frac13,\frac13)$. Find the smallest $M$ with $p\le Mq$, the acceptance probability $\frac{p(x)}{Mq(x)}$ for each outcome, and the overall acceptance rate. Show that the accepted samples follow $p$. (b) A draft model has $q=(0.6,0.3,0.1)$ and the target is $p=(0.5,0.4,0.1)$. Find the acceptance probability $\min(1,p/q)$ for each token, the total acceptance $\sum_x\min(p,q)$, and the residual distribution proportional to $(p-q)_+$. (c) Compute the output distribution of the combined procedure: accept the draft token with probability $\min(1,p/q)$, otherwise resample from the residual. Compare with $p$.

**Check.** (a) $M=1.5$. Acceptance probabilities $(1,0.6,0.4)$, overall rate $\frac1M=\frac23$. The probability of proposing and accepting $x$ is $q\cdot\frac{p}{Mq}=\frac pM$, so conditioning on acceptance gives $p$. (b) Acceptance $(\frac56,1,1)$, total $0.9$, residual $\propto(0,0.1,0)$, so it is the second token with probability one. (c) Output $(0.5,0.4,0.1)=p$.

**Keep:** The acceptance rule, the proof that the output is $p$ in the example, and the sentence "the draft only changes speed, never the distribution".

### Day 6 Stochastic Estimation Checkpoint

Closed notes. No new video. Repair path: if (a) fails, redo Day 2; (b), redo Day 3; (c), redo Day 4; (d), redo Day 5; then retry a different problem of the same type.

**Task.** (a) Find the stationary distribution of $P=\begin{bmatrix}0.5&0.5\\0.2&0.8\end{bmatrix}$. (b) A prior is $N(1,2)$ and the observation is $4$ with measurement variance $1$. Find the gain, posterior mean, and posterior variance. (c) A two-state Gaussian has mean $(0,1)^\top$ and covariance $I$. With $A=I$, $Q=I$, $H=\begin{bmatrix}1&0\end{bmatrix}$, $R=1$, and $z=3$, compute the prediction and the correction, and explain the second posterior variance. (d) For $p=(0.7,0.3)$ and $q=(0.5,0.5)$ find the total acceptance probability of speculative decoding.

**Check.** (a) $(\frac27,\frac57)$. (b) $K=\frac23$, mean $3$, variance $\frac23$. (c) Predicted mean $(0,1)^\top$, covariance $2I$. $K=(\frac23,0)^\top$, posterior mean $(2,1)^\top$, covariance $\mathrm{diag}(\frac23,2)$. The second variance stays $2$ because that coordinate is unmeasured. (d) $\min(0.7,0.5)+\min(0.3,0.5)=0.8$.

**Keep:** Corrected answers, with the failed step named.

---
