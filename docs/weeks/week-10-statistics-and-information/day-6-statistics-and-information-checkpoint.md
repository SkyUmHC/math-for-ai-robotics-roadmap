# Day 6: Statistics and Information Checkpoint

<!-- plan:start -->
Closed notes. No new video. Repair path: if (a) or (c) fails, redo Day 1 or Day 5; if (b) fails, redo Day 5 part (b); then retry a different problem of the same type.

**Task.** (a) Find the Bernoulli MLE for observations $1,1,0$. (b) Softmax probabilities are $(0.2,0.3,0.5)$ and the true class is class 2. Find the cross-entropy and its gradient with respect to the logits. (c) For target-token probabilities $(\frac12,\frac14,\frac12)$ and mask $(1,0,1)$, find the masked mean negative log-likelihood. (d) Explain in two sentences why the maximum-likelihood estimate and the minimiser of cross-entropy against the empirical distribution coincide.

**Check.** (a) $\frac23$. (b) $-\ln0.3\approx1.204$; gradient $p-y=(0.2,-0.7,0.5)$, whose components sum to zero. (c) $\ln2\approx0.6931$. (d) Cross-entropy against the empirical distribution is the negative mean log-likelihood, so the two objectives have the same minimiser.

**Keep:** Corrected answers, with the failed step named.

---
<!-- plan:end -->
