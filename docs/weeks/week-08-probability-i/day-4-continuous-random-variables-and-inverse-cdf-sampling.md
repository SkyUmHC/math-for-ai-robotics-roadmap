# Day 4: Continuous Random Variables and Inverse-CDF Sampling

<!-- plan:start -->
**Watch:** W08V4. **Read:** W08R3 and W08R4 (sections 4.1 and 4.4). Practice: 18.05 class 5b solutions.

**Task.** (a) For $X$ uniform on $(0,2)$ find $E[X]$, $\mathrm{Var}(X)$, and $P(X>1.5)$. (b) For an exponential with rate $2$, write the cumulative distribution function and its inverse, and find the sample produced by $u=0.5$. (c) A categorical distribution over tokens $1,2,3$ has probabilities $(0.5,0.3,0.2)$. Write the cumulative sums and say which token $u=0.1$, $u=0.65$, and $u=0.92$ select. (d) For a standard normal, give $P(|Z|<1)$.

**Check.** (a) $1$, $\frac13$, $0.25$. (b) $F(x)=1-e^{-2x}$, $F^{-1}(u)=-\frac{\ln(1-u)}{2}$; $u=0.5$ gives $\frac{\ln2}{2}\approx0.3466$. (c) Cumulative sums $(0.5,0.8,1)$; $u=0.1\to$ token $1$, $0.65\to$ token $2$, $0.92\to$ token $3$. (d) About $0.6827$.

**Keep:** The inverse CDF and the cumulative-sum table, with the rule "pick the first token whose cumulative sum reaches $u$".
<!-- plan:end -->
