# Day 5: The Multivariate Gaussian

<!-- plan:start -->
**Watch:** W09V5 (multivariate normal part). **Read:** W09R3. Practice: Do's notes, the worked formulas in section 2.

**Task.** Let $X\sim N(\mu,\Sigma)$ with $\mu=(1,2)^\top$ and $\Sigma=\begin{pmatrix}2&1\\1&2\end{pmatrix}$. (a) Find $\det\Sigma$ and the constant $\frac{1}{2\pi\sqrt{\det\Sigma}}$ in the density. (b) For $A=\begin{pmatrix}1&1\\1&-1\end{pmatrix}$ find the mean and covariance of $AX$, and say whether the two components of $AX$ are uncorrelated. (c) A Cholesky factor of $\Sigma$ is $L=\begin{pmatrix}\sqrt2&0\\1/\sqrt2&\sqrt{1.5}\end{pmatrix}$. Check $LL^\top=\Sigma$ and compute the sample $X=\mu+LZ$ for $Z=(1,-1)^\top$.

**Check.** (a) $\det\Sigma=3$; the constant is $\frac1{2\pi\sqrt3}\approx0.0919$. (b) Mean $A\mu=(3,-1)^\top$; covariance $A\Sigma A^\top=\begin{pmatrix}6&0\\0&2\end{pmatrix}$, so the components are uncorrelated (for a Gaussian, also independent). (c) $LL^\top$ has entries $2$, $1$, $1$, $\tfrac12+\tfrac32=2$, equal to $\Sigma$; $X\approx(2.414,\,1.482)^\top$.

**Keep:** The rule $\mathrm{Cov}(AX)=A\Sigma A^\top$ and the recipe $X=\mu+LZ$.
<!-- plan:end -->
