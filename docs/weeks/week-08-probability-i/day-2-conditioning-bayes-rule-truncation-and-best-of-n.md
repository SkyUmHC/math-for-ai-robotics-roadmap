# Day 2: Conditioning, Bayes' Rule, Truncation, and Best-of-N

<!-- plan:start -->
**Watch:** W08V2. **Read:** W08R1 (class 3). Practice: 18.05 class 3 in-class solutions.

**Task.** (a) A condition has prevalence $1\%$. A test is positive with probability $0.90$ for those who have it and $0.05$ for those who do not. Find $P(\text{condition}\mid\text{positive})$. (b) A model assigns next-token probabilities $(0.5,0.2,0.15,0.1,0.05)$ to five tokens. Keep the top two tokens, find the dropped mass, and write the renormalised distribution as a conditional probability. (c) One sample is correct with probability $0.3$, independently. What is the probability that at least one of $N=5$ samples is correct?

**Check.** (a) $\frac{0.009}{0.009+0.0495}=\frac2{13}\approx0.154$. (b) Kept mass $0.7$, dropped mass $0.3$; renormalised $(\frac57,\frac27)\approx(0.714,0.286)$, which is $P(\text{token}\mid\text{token in the kept set})$. (c) $1-0.7^5\approx0.832$.

**Keep:** The Bayes calculation with its denominator named, and the sentence "top-$p$ truncation is conditioning on the kept set".
<!-- plan:end -->
