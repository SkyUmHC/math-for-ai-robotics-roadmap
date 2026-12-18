# Day 5: Poisson, Exponential, Hashing, and Expert Load

<!-- plan:start -->
**Watch:** W08V5 (fallback W08V6). **Read:** W08R5 (optional). Practice: 6.041SC recitation 15 solutions.

**Task.** (a) For a Poisson variable with mean $3$ find $P(X=0)$ and $P(X=2)$. (b) Compare $P(X=0)$ for a binomial with $n=1000$ and $p=0.003$ with the Poisson value from (a). (c) Ten keys are hashed independently and uniformly into $100$ slots. Find the expected number of colliding pairs and the probability that no two keys collide. (d) A gate sends each of $1000$ tokens to one of four experts with probabilities $(0.4,0.3,0.2,0.1)$. What is the expected load of each expert?

**Check.** (a) $e^{-3}\approx0.0498$ and $\frac{9}{2}e^{-3}\approx0.2240$. (b) The binomial gives $0.997^{1000}\approx0.04956$, close to $0.04979$. (c) $\binom{10}{2}/100=0.45$ expected colliding pairs; $\prod_{i=0}^{9}(1-i/100)\approx0.628$. (d) $(400,300,200,100)$.

**Keep:** The four answers, with the Poisson approximation condition stated (large $n$, small $p$).
<!-- plan:end -->
