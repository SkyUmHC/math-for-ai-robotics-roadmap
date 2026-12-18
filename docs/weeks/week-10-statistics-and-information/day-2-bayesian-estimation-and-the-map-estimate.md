# Day 2: Bayesian Estimation and the MAP Estimate

<!-- plan:start -->
**Watch:** W10V2. **Read:** W10R2, then W10R5 section 5.6.1.

**Task.** (a) Use the observations $1,0,1,1$ and the prior density $6p(1-p)$ on $0<p<1$. Write the posterior up to proportionality and find the MAP estimate. Compare with the MLE from Day 1. (b) What prior makes the MAP equal the MLE? (c) Data $1,2,6$ with known unit variance and a prior $\mu\sim N(0,1)$. Show that maximising the posterior minimises $\frac12\sum_i(x_i-\mu)^2+\frac12\mu^2$ and find $\hat\mu_{\text{MAP}}$.

**Check.** (a) The posterior is proportional to $p^4(1-p)^2$, so MAP $=\frac23$ against MLE $\frac34$. (b) A flat prior. (c) Setting the derivative to zero gives $3\mu-9+\mu=0$, so $\hat\mu_{\text{MAP}}=\frac94=2.25$, pulled from $3$ toward $0$.

**Keep:** The unnormalised posterior, the MAP-versus-MLE comparison, and the penalty form in (c). Week 11 returns to this penalty as regularization.
<!-- plan:end -->
