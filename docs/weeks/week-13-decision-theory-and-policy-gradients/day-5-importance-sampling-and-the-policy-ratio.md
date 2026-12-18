# Day 5: Importance Sampling and the Policy Ratio

<!-- plan:start -->
**Watch:** W13V4, Lecture 5 Parts 5 and 6 (7:33 and 13:32; confirm by the slide titles on off-policy learning and importance sampling), and W13V5 Part 1 if time allows. **Read:** W13R8 (slides 62-68) and W13R9; optional W13E1 and W13E2.

**Task.** (a) The target is $p=(0.5,0.3,0.2)$, the sampling distribution is uniform $q$, and $f=(1,2,3)$. Compute $\mathbb E_p[f]$ directly and as $\mathbb E_q\big[\tfrac pqf\big]$. Compare the variance of the importance-weighted estimator with sampling from $p$ directly. (b) For the Day 4 bandit, the old policy has $\pi_{\text{old}}(1)=0.5$, the new policy $\pi_{\text{new}}(1)=0.6$, and the advantage is $A=r-10.5$. Compute the ratios $\pi_{\text{new}}/\pi_{\text{old}}$ and the surrogate $\mathbb E_{\text{old}}\big[\tfrac{\pi_{\text{new}}}{\pi_{\text{old}}}A\big]$. Compare with $J_{\text{new}}-J_{\text{old}}$.

**Check.** (a) $\mathbb E_p[f]=1.7$ both ways, with weights $(1.5,0.9,0.6)$. The importance-weighted estimator has variance $0.02$ against $0.61$ for sampling from $p$ directly. This is a favourable proposal; a poor one can have a far larger variance. (b) The ratios are $1.2$ (action 1) and $0.8$ (action 0). The surrogate is $0.5\cdot1.2\cdot0.5+0.5\cdot0.8\cdot(-0.5)=0.1$, which equals $J_{\text{new}}-J_{\text{old}}=0.6-0.5$.

**Keep:** The importance-weight identity, the policy-ratio surrogate, and the link to the $p/q$ ratio in speculative decoding.
<!-- plan:end -->
