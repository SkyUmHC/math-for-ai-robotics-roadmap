# Day 4: Baselines and Variance

<!-- plan:start -->
**Watch:** W13V4, Lecture 5 Parts 3 and 4 (30:33). **Read:** W13R4 ("Expected Grad-Log-Prob Lemma", "Baselines in Policy Gradients") and W13R8 (slides 11-15).

**Task.** Use the Day 3 policy at $\theta=0$ but shift the rewards to $r(1)=11$ and $r(0)=10$. (a) Show that $\mathbb E[\nabla\ln\pi]=0$ and conclude that subtracting a constant baseline $b$ from the reward does not change the expected gradient. (b) Compute the expected value and variance of the estimator $r\nabla\ln\pi$ without a baseline. (c) Repeat with the baseline $b=10.5$.

**Check.** (a) $\sigma(1-\sigma)+(1-\sigma)(-\sigma)=0$. (b) The estimator takes the values $5.5$ (action 1) and $-5$ (action 0): expectation $\frac14$, variance $\frac{441}{16}\approx27.56$. (c) With $b=10.5$ both values are $\frac14$: expectation still $\frac14$, variance $0$.

**Keep:** The lemma, the two variances, and the sentence "a baseline changes the noise, not the answer".
<!-- plan:end -->
