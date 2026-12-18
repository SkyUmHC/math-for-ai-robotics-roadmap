# Day 3: Bayesian Updating with Gaussians

<!-- plan:start -->
**Watch:** W12V3. **Read:** W12R3 (optional); revisit Week 10 Day 2.

**Task.** (a) A prior is $X\sim N(2,4)$ and the observation is $Z=X+V=5$ with independent $V\sim N(0,1)$. Compute $K=\frac{P}{P+R}$, the posterior mean $m+K(z-m)$, and the posterior variance $(1-K)P$. (b) Check the mean and variance by the precision-weighted form: the precisions are $\frac14$ and $1$. (c) Now let the state move as $x_{k+1}=x_k+w_k$ with $Q=1$. What are the predicted mean and variance from the posterior in (a)?

**Check.** (a) $K=\frac45$, mean $4.4$, variance $0.8$. (b) Mean $\frac{2\cdot\frac14+5\cdot1}{1.25}=4.4$ and variance $\frac1{1.25}=0.8$. (c) Mean stays $4.4$ and the variance becomes $0.8+1=1.8$.

**Keep:** The gain, posterior, and the sentence "the posterior mean is a precision-weighted average of the prior and the measurement".
<!-- plan:end -->
