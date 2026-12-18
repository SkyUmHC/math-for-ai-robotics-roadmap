# Day 4: Central Limit Theorem and Rounding Noise

<!-- plan:start -->
**Watch:** W09V4. **Read:** W09R4. Practice: 6.041SC assignment 5 solutions.

**Task.** (a) A rounding error is uniform on an interval of width $\Delta=0.1$. Find its mean, variance, and standard deviation. (b) Sum $100$ independent such errors. Find the standard deviation of the sum. (c) Use the normal approximation to estimate $P(|\text{sum}|<0.5)$, giving the $z$ value you use. (d) State in one sentence what the central limit theorem says and one condition it needs.

**Check.** (a) Mean $0$, variance $\Delta^2/12=0.000833$, standard deviation $\approx0.0289$. (b) $0.0289\cdot\sqrt{100}\approx0.2887$. (c) $z=0.5/0.2887\approx1.732$, so the probability is $2\Phi(1.732)-1\approx0.9167$. (d) A sum of many independent variables with finite variance, standardised, is close to a standard normal; the variables must be independent (or only weakly dependent) with finite variance.

**Keep:** The variance $\Delta^2/12$ and the square-root growth of the sum's standard deviation.
<!-- plan:end -->
