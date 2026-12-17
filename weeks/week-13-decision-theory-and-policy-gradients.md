# Week 13. Decision Theory and Policy Gradients

18 hours in six sessions. Load: medium. Builds on: Week 2 (solving linear systems), Week 8 (expectation), Week 12 (Markov chains and rejection sampling).

## Why this week matters

**Why learn it.** Many problems are about choosing actions to maximise a reward, not about predicting a label. Here that idea is turned into calculations that can be done by hand.

**Where it is used.** Reinforcement learning for robots, and post-training that tunes a chat model with reward.

## Overall purpose

Turn "choose actions to maximise expected reward" into calculation. Students write the Bellman equation of a Markov reward process as a linear system, run value iteration on a small decision process, derive the policy-gradient identity with the log-derivative trick, see why a baseline reduces variance without changing the expectation, and use importance sampling to evaluate a new policy with data from an old one. A two-action policy is used throughout because every quantity can be computed by hand.

**Scope and fit:** David Silver's UCL lectures supply the Bellman equation and value iteration. UC Berkeley CS 285 supplies the policy-gradient identity, baselines, and importance sampling. OpenAI Spinning Up is a short mathematical reading. Deep RL engineering (networks, replay buffers, PPO clipping details, reward-model training) is outside this week; the post-training example is one paragraph of context.

## Connecting the mathematics to examples

- **Post-training with reinforcement learning.** A language model is a policy over tokens; the reward comes from a reward model or a checker. The policy-gradient identity from Day 3 is the formula behind that update. The Day 5 ratio $\pi_{\text{new}}/\pi_{\text{old}}$ is the quantity that policy-update methods keep close to one.
- **Speculative decoding.** The acceptance ratio $p/q$ from Week 12 is the importance weight of Day 5.
- **Bellman as a linear system.** For a fixed policy the value function is the solution of $(I-\gamma P)V=r$, which is a Week 2 calculation with a Week 12 matrix.

## Resources

All pages inspected on 13 December 2026. The video content was not watched. Stop points inside the Silver lectures are estimated from slide positions, not verified timestamps: find them by slide title.

| ID | Resource and assigned portion | Role | Access and runtime | Verification |
|---|---|---|---|---|
| W13V1 | David Silver (UCL), "RL Course, Lecture 2: Markov Decision Process". Day 1: from the start to the "Value Functions" slides (about 55-60 minutes, estimated). Day 2: the rest through the Bellman optimality slides. [YouTube](https://www.youtube.com/watch?v=lfHX2hHRMVQ) | Core, Days 1-2 | Free. 1:42:05 on the playlist listing | Metadata checked. The slides (W13R1) are content checked |
| W13V2 | Silver, "Lecture 3: Planning by Dynamic Programming", value-iteration segment only (slides 20-26, about 15 minutes, estimated). [YouTube](https://www.youtube.com/watch?v=Nd1-UUMVfz4) | Core, Day 2 | Free. 1:39:09 | Metadata checked. Slides (W13R2) content checked |
| W13V3 | Silver, "Lecture 7: Policy Gradient Methods". [YouTube](https://www.youtube.com/watch?v=KHZVXao4qXs) | Optional second view of the score function | Free. 1:33:58 | Metadata checked. Slides (W13R3) content checked |
| W13V4 | UC Berkeley CS 285 (Fall 2023 playlist), Lecture 5, Parts 1-6: [Part 1](https://www.youtube.com/watch?v=hfj9mS3nTLU) (14:02), [Part 2](https://www.youtube.com/watch?v=GKoKNYaBvM0) (13:17), [Part 3](https://www.youtube.com/watch?v=VSPYKXm_hMA) (14:52), [Part 4](https://www.youtube.com/watch?v=VgdSubQN35g) (15:41), [Part 5](https://www.youtube.com/watch?v=KZd508qGFt0) (7:33), [Part 6](https://www.youtube.com/watch?v=QRLDAQbWc78) (13:32). [Playlist](https://www.youtube.com/playlist?list=PL_iWQOsE6TfVYGEGiAOMaOzzv41Jfm_Ps) | Core, Days 3-5 | Free. Total 78:57 | Metadata checked. Slide titles checked (direct policy differentiation; baselines; off-policy learning and importance sampling) |
| W13V5 | CS 285, Lecture 9 "Advanced Policy Gradients", [Part 1](https://www.youtube.com/watch?v=cmGSnu-PIwU) (21:23) and [Part 2](https://www.youtube.com/watch?v=ySenCHPsKJU) (18:48), same playlist | Core (Part 1) and optional (Part 2), Day 5 | Free | Metadata checked |
| W13R1 | Silver, Lecture 2 slides, slides 10-23 (Markov reward process, return, value function, Bellman equation, "Solving the Bellman Equation") and 24-48 (MDP, Bellman expectation and optimality). [PDF](https://davidstarsilver.wordpress.com/wp-content/uploads/2025/04/lecture-2-mdp.pdf) | Core, Days 1-2 | Free | Content checked. Slide 23 gives $(I-\gamma P)^{-1}$ and the $O(n^3)$ cost |
| W13R2 | Silver, Lecture 3 slides, slides 7-11 and 20-26. [PDF](https://davidstarsilver.wordpress.com/wp-content/uploads/2025/04/lecture-3-planning-by-dynamic-programming-.pdf) | Core, Day 2 | Free | Content checked (slide titles) |
| W13R3 | Silver, Lecture 7 slides, slides 16-21 and 29-31. [PDF](https://davidstarsilver.wordpress.com/wp-content/uploads/2025/04/lecture-7-policy-gradient-methods.pdf) | Clarification, Days 3-4 | Free | Content checked |
| W13R4 | OpenAI Spinning Up, "Intro to RL, Part 3: Intro to Policy Optimization": "Deriving the Simplest Policy Gradient", "The Log-Derivative Trick", "Expected Grad-Log-Prob Lemma", "Baselines in Policy Gradients". [Web page](https://spinningup.openai.com/en/latest/spinningup/rl_intro3.html) | Core, Days 3-4. Not a university course | Free | Content checked |
| W13R5 | Spinning Up, Part 1: "Value Functions", "Bellman Equations". [Web page](https://spinningup.openai.com/en/latest/spinningup/rl_intro.html) | Clarification, Day 1 | Free | Metadata checked (headings) |
| W13R6 | Stanford CS234 (Winter 2026), Lecture 2 slides, slides 7-12, 32-37, and 55-58 (matrix form and analytic solution of the Bellman equation). [PDF](https://web.stanford.edu/class/cs234/slides/lecture2pre.pdf) | Core, Days 1-2 | Free | Content checked (slide titles) |
| W13R8 | CS234 Lecture 6 slides, slides 11-15 (baseline is unbiased; variance argument) and 62-68 (importance sampling for off-policy policy gradient). [PDF](https://web.stanford.edu/class/cs234/slides/lecture6pre.pdf) | Core, Days 4-5 | Free | Content checked (slide titles) |
| W13R9 | CS 285 slides: Lecture 5 slides 5-9, 16-19, 23-25 and Lecture 9 slides 3-8. [Lecture 5](https://rail.eecs.berkeley.edu/deeprlcourse-fa23/deeprlcourse-fa23/static/slides/lec-5.pdf), [Lecture 9](https://rail.eecs.berkeley.edu/deeprlcourse-fa23/deeprlcourse-fa23/static/slides/lec-9.pdf) | Core, Days 3-5 | Free | Content checked (titles only; equations are images) |
| W13E1 | Lambert et al., "Illustrating Reinforcement Learning from Human Feedback (RLHF)", Hugging Face blog. [Page](https://huggingface.co/blog/rlhf) | Optional, example only | Free | Content checked |
| W13E2 | Leviathan, Kalman, Matias, "Fast Inference from Transformers via Speculative Decoding", section 2.3 and Appendix A. [arXiv](https://arxiv.org/abs/2211.17192) | Optional, example only | Free | Content checked |

## Alternative video sources (not YouTube)

Video lectures on other platforms that can replace or supplement the YouTube portions of the same days. Nothing in this table was watched. The YouTube portions above stay the main plan.

| ID | Platform, course and link | Days it can replace, and topic | Access | Verification |
|---|---|---|---|---|
| W13A1 | Coursera (University of Colorado Boulder), "Mastering Classic Reinforcement Learning Algorithms". [Course](https://www.coursera.org/learn/mastering-classic-reinforcement-learning-algorithms) | Days 1-2: Markov chains, Bellman equations, value iteration | Enroll free; materials need a paid Certificate or trial | Content checked (lesson list read). Not watched |
| W13A2 | Coursera (University of Alberta), "Fundamentals of Reinforcement Learning". [Course](https://www.coursera.org/learn/fundamentals-of-reinforcement-learning) | Days 1-2: MDPs, value functions, Bellman equations, dynamic programming | Enroll free; materials need a paid Certificate or trial | Content checked (lesson list read). Not watched |
| W13A3 | DataCamp (Fouad Trad), "Reinforcement Learning with Gymnasium in Python". [Course](https://campus.datacamp.com/courses/reinforcement-learning-with-gymnasium-in-python) | Days 1-2: chapter 2 videos "Markov Decision Processes", "Policies and state-value functions", "Policy iteration and value iteration" | Paid course; first chapter is a free preview | Content checked (lesson titles and free-preview flags read from DataCamp's public course pages). Not watched |
| W13A4 | Coursera (University of Colorado Boulder), "Deep Reinforcement Learning: From Theory to Practice". [Course](https://www.coursera.org/learn/deep-reinforcement-learning-from-theory-to-practice) | Days 3-4: policy gradients and REINFORCE, variance | Enroll free; materials need a paid Certificate or trial | Content checked (lesson list read). Not watched |
| W13A5 | Coursera (University of Alberta), "Prediction and Control with Function Approximation". [Course](https://www.coursera.org/learn/prediction-control-function-approximation) | Day 3: policy-gradient theorem | Enroll free; materials need a paid Certificate or trial | Content checked (lesson list read). Not watched |
| W13A6 | Coursera (University of Alberta), "Sample-based Learning Methods". [Course](https://www.coursera.org/learn/sample-based-learning-methods) | Day 5: off-policy learning, importance sampling | Enroll free; materials need a paid Certificate or trial | Content checked (lesson list read). Not watched |
| W13A7 | Coursera (University of Alberta, Sample-based Learning Methods). [Course](https://www.coursera.org/learn/sample-based-learning-methods). Lectures: Module 2: "Why does off-policy learning matter?" (5 min), "Importance Sampling" (4 min), "Off-Policy Monte Carlo Prediction" (5 min). | Day 5: importance sampling as an off-policy ratio (not general Monte Carlo importance sampling). Same course as W13A6 | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |
| W13A8 | Coursera (University of Colorado System, Plett, Particle Filters (and Navigation)). [Course](https://www.coursera.org/learn/particle-filters-navigation). Lectures: "4.2.1: Introducing the Monte-Carlo method for approximating an integral" (13 min), "4.2.2: The importance of an importance density" (12 min), "4.2.3: Weight normalization" (17 min). | Day 5: importance sampling for an expectation (state-estimation framing; 4.2.2 and 4.2.3 are the useful pair) | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |
| W13A9 | Coursera (Johns Hopkins, Introduction to Uncertainty Quantification). [Course](https://www.coursera.org/learn/introduction-to-uncertainty-quantification). Lectures: "Monte Carlo Simulation" (6 min); "Variance Reduction Methods - Importance Sampling" (5 min). | Day 5: importance sampling (reliability-analysis framing) | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |
| W13A10 | Coursera (University of Colorado Boulder, Deep Reinforcement Learning: From Theory to Practice). [Course](https://www.coursera.org/learn/deep-reinforcement-learning-from-theory-to-practice). Lectures: Module 3 videos: "Learning Policies Directly" (7 min), "Expected Return as an Optimization Problem" (8 min), "How To Differentiate Through Sampled Actions" (13 min), "Monte Carlo Policy-Gradient Learning" (13 min), "Making Policy Gradients Practical" (11 min), "Why We Need Learned Critics" (10 min). "Baselines and Advantages" (15 min) is a reading. | Day 3: policy-gradient identity. Day 4: baselines (reading only). Same course as W13A4 | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |
| W13A11 | Coursera (Columbia, Decision Making and Reinforcement Learning). [Course](https://www.coursera.org/learn/dmrol). Lectures: "3.6 Bellman Optimality Equations" (4 min), "4.1 Time-Limited Values" (8 min). | Day 2: Bellman optimality and value iteration (titles only; the page does not present the linear-system view) | Enroll free; materials need a paid Certificate or trial | Metadata checked (title only). Not watched |

**Solved practice.** David Silver's [previous exam questions](https://davidstarsilver.wordpress.com/wp-content/uploads/2025/04/previous-rl-exam-questions-.pdf) and [answers](https://davidstarsilver.wordpress.com/wp-content/uploads/2025/04/previous-rl-exam-answers.pdf) are content checked: the answers solve a two-state Bellman equation, state the optimality equation, and run a value-iteration sweep. UC Berkeley CS188's [MDP midterm review solutions](https://inst.eecs.berkeley.edu/~cs188/fa23/assets/discussions/mt-mdps-sols.pdf) show a worked value-iteration table. There is no free solved set for the log-derivative trick or baselines, so the Check lines carry those answers.

**Known gaps.** Silver's slides do not prove baselines or importance sampling, which is why CS 285 and CS234 are used. The Silver lectures are 94-102 minutes, so partial viewing by slide title is needed. The CS 285 part boundaries are not mapped to slides: the importance-sampling slides fall somewhere in Parts 4-6. The public CS234 videos are Spring 2024 and may differ slightly from the Winter 2026 slides. Sutton and Barto's book could not be opened by the research tools, so it is not assigned.

## Week 13. Daily study: Days 1-3

### Day 1 Expected Value and the Bellman Equation as a Linear System

**Watch:** W13V1, from the start to the "Value Functions" slides. **Read:** W13R6 (slides 7 and 55-58); optional W13R5. Practice: Silver's exam answers on the two-state example.

**Task.** A Markov reward process has two states with $P=\begin{bmatrix}0&1\\0.5&0.5\end{bmatrix}$, rewards $r=(1,0)^\top$, and discount $\gamma=\frac12$. (a) Write the Bellman equation $V=r+\gamma PV$ as $(I-\gamma P)V=r$ and solve it. (b) Check your answer in the original equation. (c) Start from $V=0$ and compute two iterations of $V\leftarrow r+\gamma PV$. Does the iteration move toward your answer?

**Check.** (a) $I-\gamma P=\begin{bmatrix}1&-0.5\\-0.25&0.75\end{bmatrix}$ and $V=(1.2,0.4)^\top$. (b) $1.2=1+0.5\cdot0.4$ and $0.4=0.5(0.5\cdot1.2+0.5\cdot0.4)$. (c) $V^{(1)}=(1,0)$, $V^{(2)}=(1,0.25)$, closer to $(1.2,0.4)$, and the next iterate $(1.125,0.3125)$ is closer still.

**Keep:** The linear system, its solution, and the sentence "the value of a state is its reward plus the discounted average value of its successors".

### Day 2 Decision Processes and Value Iteration

**Watch:** the rest of W13V1 (MDP, Bellman optimality), then the value-iteration segment of W13V2. **Read:** W13R6 (slides 8-12 and 32-37) and W13R2 (slides 7-11 and 20-26).

**Task.** Two states $S_1$, $S_2$ and discount $\gamma=\frac12$. In $S_1$: "stay" gives reward $0.5$ and remains in $S_1$; "go" gives $0$ and moves to $S_2$. In $S_2$: "stay" gives $2$ and remains; "go" gives $0$ and moves to $S_1$. (a) Run value iteration from $V=0$ for three sweeps. (b) Find $V^*$ by solving the Bellman optimality equations and verify them. (c) By how much does the largest error shrink per sweep, and why?

**Check.** (a) Sweep 1: $(0.5,2)$; sweep 2: $(1,3)$; sweep 3: $(1.5,3.5)$. (b) $V^*=(2,4)$: $\max(0.5+0.5\cdot2,\;0.5\cdot4)=2$ and $\max(2+0.5\cdot4,\;0.5\cdot2)=4$. The optimal policy is "go" in $S_1$ and "stay" in $S_2$. (c) The largest error against $V^*=(2,4)$ is $2$, $1$, $0.5$ after sweeps 1, 2, 3, so it halves each sweep: the update is a contraction with factor $\gamma=\frac12$.

**Keep:** The three sweeps, $V^*$ with its optimality check, and the optimal policy.

### Day 3 The Policy-Gradient Identity

**Watch:** W13V4, Lecture 5 Parts 1 and 2 (27:19). **Read:** W13R4 ("Deriving the Simplest Policy Gradient", "The Log-Derivative Trick") and W13R3 (slides 16-21).

**Task.** A policy chooses action $1$ with probability $\sigma(\theta)=\frac{1}{1+e^{-\theta}}$ and action $0$ otherwise. Rewards are $r(1)=1$ and $r(0)=0$, so $J(\theta)=\mathbb E[r]=\sigma(\theta)$. (a) Show that $\nabla_\theta\pi=\pi\nabla_\theta\ln\pi$. (b) Compute $\nabla_\theta\ln\pi(1)$ and $\nabla_\theta\ln\pi(0)$. (c) At $\theta=0$ compute $\nabla J$ directly and as $\mathbb E[r\nabla\ln\pi]$. (d) Find the variance of the one-sample estimator $r\nabla\ln\pi$ at $\theta=0$.

**Check.** (a) Divide and multiply by $\pi$. (b) $\nabla\ln\pi(1)=1-\sigma$ and $\nabla\ln\pi(0)=-\sigma$. (c) $\nabla J=\sigma(1-\sigma)=\frac14$, and $\mathbb E[r\nabla\ln\pi]=\frac12\cdot1\cdot\frac12=\frac14$. (d) The estimator takes the values $0.5$ and $0$ with probability $\frac12$ each, so its variance is $\frac1{16}$.

**Keep:** The log-derivative step and the matching direct and expected computation.

## Week 13. Daily study: Days 4-6

### Day 4 Baselines and Variance

**Watch:** W13V4, Lecture 5 Parts 3 and 4 (30:33). **Read:** W13R4 ("Expected Grad-Log-Prob Lemma", "Baselines in Policy Gradients") and W13R8 (slides 11-15).

**Task.** Use the Day 3 policy at $\theta=0$ but shift the rewards to $r(1)=11$ and $r(0)=10$. (a) Show that $\mathbb E[\nabla\ln\pi]=0$ and conclude that subtracting a constant baseline $b$ from the reward does not change the expected gradient. (b) Compute the expected value and variance of the estimator $r\nabla\ln\pi$ without a baseline. (c) Repeat with the baseline $b=10.5$.

**Check.** (a) $\sigma(1-\sigma)+(1-\sigma)(-\sigma)=0$. (b) The estimator takes the values $5.5$ (action 1) and $-5$ (action 0): expectation $\frac14$, variance $\frac{441}{16}\approx27.56$. (c) With $b=10.5$ both values are $\frac14$: expectation still $\frac14$, variance $0$.

**Keep:** The lemma, the two variances, and the sentence "a baseline changes the noise, not the answer".

### Day 5 Importance Sampling and the Policy Ratio

**Watch:** W13V4, Lecture 5 Parts 5 and 6 (7:33 and 13:32; confirm by the slide titles on off-policy learning and importance sampling), and W13V5 Part 1 if time allows. **Read:** W13R8 (slides 62-68) and W13R9; optional W13E1 and W13E2.

**Task.** (a) The target is $p=(0.5,0.3,0.2)$, the sampling distribution is uniform $q$, and $f=(1,2,3)$. Compute $\mathbb E_p[f]$ directly and as $\mathbb E_q\big[\tfrac pqf\big]$. Compare the variance of the importance-weighted estimator with sampling from $p$ directly. (b) For the Day 4 bandit, the old policy has $\pi_{\text{old}}(1)=0.5$, the new policy $\pi_{\text{new}}(1)=0.6$, and the advantage is $A=r-10.5$. Compute the ratios $\pi_{\text{new}}/\pi_{\text{old}}$ and the surrogate $\mathbb E_{\text{old}}\big[\tfrac{\pi_{\text{new}}}{\pi_{\text{old}}}A\big]$. Compare with $J_{\text{new}}-J_{\text{old}}$.

**Check.** (a) $\mathbb E_p[f]=1.7$ both ways, with weights $(1.5,0.9,0.6)$. The importance-weighted estimator has variance $0.02$ against $0.61$ for sampling from $p$ directly. This is a favourable proposal; a poor one can have a far larger variance. (b) The ratios are $1.2$ (action 1) and $0.8$ (action 0). The surrogate is $0.5\cdot1.2\cdot0.5+0.5\cdot0.8\cdot(-0.5)=0.1$, which equals $J_{\text{new}}-J_{\text{old}}=0.6-0.5$.

**Keep:** The importance-weight identity, the policy-ratio surrogate, and the link to the $p/q$ ratio in speculative decoding.

### Day 6 Decision Theory Checkpoint

Closed notes. No new video. Repair path: if (a) fails, redo Day 1; (b), Day 2; (c), Day 3 or 4; (d), Day 5; then retry a different problem of the same type.

**Task.** (a) For $P=\begin{bmatrix}0.5&0.5\\1&0\end{bmatrix}$, $r=(2,0)^\top$, and $\gamma=\frac12$, solve $(I-\gamma P)V=r$. (b) In the Day 2 decision process, do one value-iteration sweep starting from $V=(0.5,2)$. (c) A policy chooses action 1 with probability $\sigma(\theta)=\frac34$ with $r(1)=1$, $r(0)=0$. Find $\nabla J$ by $\sigma(1-\sigma)$ and as $\mathbb E[r\nabla\ln\pi]$. (d) For $p=(0.4,0.6)$, $q=(0.8,0.2)$, and $f=(1,3)$, show that $\mathbb E_q\big[\tfrac pqf\big]=\mathbb E_p[f]$.

**Check.** (a) $V=(3.2,1.6)^\top$. (b) $(1,3)$. (c) Both give $\frac3{16}$. (d) Both equal $2.2$.

**Keep:** Corrected answers, with the failed step named.

---
