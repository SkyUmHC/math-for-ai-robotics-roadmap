# Day 2: Covariance, Covariance Matrix, and Variance of Sums

<!-- plan:start -->
**Watch:** W09V2 (from about 30:00). **Read:** W09R1 (class 7a and 7b), W09R5 (footnote 4). Practice: 6.041SC recitation 20 solutions.

**Task.** (a) Using the Day 1 table, find $\mathrm{Var}(X)$, $\mathrm{Var}(Y)$, $\mathrm{Cov}(X,Y)$, and the correlation. (b) Write the covariance matrix $\Sigma$ and find its determinant. (c) Find $\mathrm{Var}(X+Y)$ and say which rule you used. (d) The components of $q$ and $k$ are $64$ independent variables with mean $0$ and variance $1$ each. Find the variance and standard deviation of $q\cdot k=\sum_i q_ik_i$.

**Check.** (a) $0.25$, $0.24$, $\mathrm{Cov}=0.3-0.5\cdot0.4=0.1$, correlation $0.1/\sqrt{0.06}\approx0.408$. (b) $\Sigma=\begin{pmatrix}0.25&0.1\\0.1&0.24\end{pmatrix}$ with determinant $0.06-0.01=0.05$. (c) $0.25+0.24+2(0.1)=0.69$, by $\mathrm{Var}(X+Y)=\mathrm{Var}X+\mathrm{Var}Y+2\mathrm{Cov}(X,Y)$. (d) Each term $q_ik_i$ has variance $1$ and the terms are independent, so the variance is $64$ and the standard deviation is $8$.

**Keep:** The variance-of-a-sum rule, the matrix $\Sigma$, and the sentence "dividing by $\sqrt{d_k}$ restores variance $1$".
<!-- plan:end -->
