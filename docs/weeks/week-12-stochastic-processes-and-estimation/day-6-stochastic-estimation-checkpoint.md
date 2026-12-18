# Day 6: Stochastic Estimation Checkpoint

<!-- plan:start -->
Closed notes. No new video. Repair path: if (a) fails, redo Day 2; (b), redo Day 3; (c), redo Day 4; (d), redo Day 5; then retry a different problem of the same type.

**Task.** (a) Find the stationary distribution of $P=\begin{bmatrix}0.5&0.5\\0.2&0.8\end{bmatrix}$. (b) A prior is $N(1,2)$ and the observation is $4$ with measurement variance $1$. Find the gain, posterior mean, and posterior variance. (c) A two-state Gaussian has mean $(0,1)^\top$ and covariance $I$. With $A=I$, $Q=I$, $H=\begin{bmatrix}1&0\end{bmatrix}$, $R=1$, and $z=3$, compute the prediction and the correction, and explain the second posterior variance. (d) For $p=(0.7,0.3)$ and $q=(0.5,0.5)$ find the total acceptance probability of speculative decoding.

**Check.** (a) $(\frac27,\frac57)$. (b) $K=\frac23$, mean $3$, variance $\frac23$. (c) Predicted mean $(0,1)^\top$, covariance $2I$. $K=(\frac23,0)^\top$, posterior mean $(2,1)^\top$, covariance $\mathrm{diag}(\frac23,2)$. The second variance stays $2$ because that coordinate is unmeasured. (d) $\min(0.7,0.5)+\min(0.3,0.5)=0.8$.

**Keep:** Corrected answers, with the failed step named.

---
<!-- plan:end -->
