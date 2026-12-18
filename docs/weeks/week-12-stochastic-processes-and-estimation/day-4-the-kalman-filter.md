# Day 4: The Kalman Filter

<!-- plan:start -->
**Watch:** W12V4 (Parts 3 and 4) and W12V5 (5-minute video). **Read:** W12R4, then W12R5 (the measurement-update and time-update slides).

**Task.** (a) A scalar Gaussian state has previous mean $0$ and variance $1$. It evolves as $X_{\text{next}}=X+W$ with $Q=1$ and is observed as $Z=X_{\text{next}}+V=3$ with $R=1$. Compute prediction, gain, and posterior. Then run a second cycle with the same $Q$, $R$, and $z=3$. (b) Matrix prediction: mean $m=(1,2)^\top$, covariance $P=\mathrm{diag}(1,4)$, $A=\mathrm{diag}(1,\frac12)$, $Q=\mathrm{diag}(\frac12,1)$. Compute the next mean and covariance. (c) Matrix update: predicted mean $(1,0)^\top$, predicted covariance $\mathrm{diag}(1,2)$, $H=\begin{bmatrix}1&0\end{bmatrix}$, $R=1$, $z=3$. Compute $K$, the new mean, and the new covariance, and explain the second diagonal entry.

**Check.** (a) Prediction: mean $0$, variance $2$. $K=\frac23$, posterior mean $2$, variance $\frac23$. Second cycle: predicted variance $\frac53$, $K=\frac58$, mean $\frac{21}8=2.625$, variance $\frac58$. (b) Mean $(1,1)^\top$, covariance $\mathrm{diag}(\frac32,2)$. (c) $K=(\frac12,0)^\top$, mean $(2,0)^\top$, covariance $\mathrm{diag}(\frac12,2)$. The second coordinate is not measured and not correlated with the first, so its variance does not change.

**Keep:** One predict/update table, the matrix shapes, and the sentence "predict grows the variance, update shrinks it".
<!-- plan:end -->
