# Day 3: Law of Large Numbers and Monte Carlo

<!-- plan:start -->
**Watch:** W09V3. **Read:** W09R2. Practice: 6.041SC recitation 21 solutions and 18.05 class 6 solutions.

**Task.** (a) For $U$ uniform on $(0,1)$ find the variance and the standard error of the mean of $n=100$ independent draws. (b) To estimate $E[U^2]$ by averaging $U_i^2$, find the variance of one sample and the standard error for $n=10^4$. (c) For $n=100$ and $\varepsilon=0.1$, use Chebyshev's inequality to bound $P(|\bar U-0.5|\ge\varepsilon)$. (d) By what factor must $n$ grow to cut the standard error by $10$?

**Check.** (a) $\tfrac1{12}\approx0.0833$; $\sqrt{\tfrac1{12\cdot100}}\approx0.0289$. (b) $\mathrm{Var}(U^2)=\tfrac15-\tfrac19=\tfrac4{45}$; standard error $\sqrt{\tfrac{4}{45\cdot10^4}}\approx0.00298$. (c) $\mathrm{Var}(\bar U)=\tfrac1{1200}$, so the bound is $\tfrac{1/1200}{0.01}=\tfrac1{12}\approx0.083$. (d) A factor of $100$.

**Keep:** The standard error formula $\sigma/\sqrt n$ and its use in (a), (b), and (d).
<!-- plan:end -->
