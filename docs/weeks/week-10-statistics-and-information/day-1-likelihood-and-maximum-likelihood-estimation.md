# Day 1: Likelihood and Maximum-Likelihood Estimation

<!-- plan:start -->
**Watch:** W10V1 (skip the confidence-interval part). **Read:** W10R1, Examples 1-4.

**Task.** (a) Four independent Bernoulli observations are $1,0,1,1$ with unknown success probability $p$. Write the likelihood and log-likelihood, differentiate, find the MLE, and check by the second derivative that it is a maximum. (b) Observations $1,2,6$ come from a normal distribution with known variance and unknown mean $\mu$. Show that the log-likelihood is a constant minus $\frac{1}{2\sigma^2}\sum_i (x_i-\mu)^2$, so the MLE minimises the sum of squares, and find it. (c) Show that fitting a constant $c$ to the vector $y=(1,2,6)$ by least squares is the projection of $y$ onto $(1,1,1)$, and compare with (b).

**Check.** (a) $L=p^3(1-p)$, $\ln L=3\ln p+\ln(1-p)$, $\hat p=\frac34$; the second derivative at $\frac34$ is negative ($-\frac{64}{3}$). (b) $\hat\mu=3$. (c) The projection coefficient is $\frac{y\cdot \mathbf 1}{\mathbf 1\cdot\mathbf 1}=\frac93=3$, the same answer.

**Keep:** The log-likelihood derivation, $\hat p$ and $\hat\mu$, and one sentence on why a product of probabilities is turned into a sum of logs.
<!-- plan:end -->
