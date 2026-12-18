# Day 5: Rejection Sampling and Speculative Decoding

<!-- plan:start -->
**Watch:** W12V6, rejection-sampling segment only; if the file is too large, read W12R6. **Read:** W12R6; optional W12R7 and W12R8.

**Task.** (a) The target is $p=(0.5,0.3,0.2)$ on $\{a,b,c\}$ and the proposal is uniform, $q=(\frac13,\frac13,\frac13)$. Find the smallest $M$ with $p\le Mq$, the acceptance probability $\frac{p(x)}{Mq(x)}$ for each outcome, and the overall acceptance rate. Show that the accepted samples follow $p$. (b) A draft model has $q=(0.6,0.3,0.1)$ and the target is $p=(0.5,0.4,0.1)$. Find the acceptance probability $\min(1,p/q)$ for each token, the total acceptance $\sum_x\min(p,q)$, and the residual distribution proportional to $(p-q)_+$. (c) Compute the output distribution of the combined procedure: accept the draft token with probability $\min(1,p/q)$, otherwise resample from the residual. Compare with $p$.

**Check.** (a) $M=1.5$. Acceptance probabilities $(1,0.6,0.4)$, overall rate $\frac1M=\frac23$. The probability of proposing and accepting $x$ is $q\cdot\frac{p}{Mq}=\frac pM$, so conditioning on acceptance gives $p$. (b) Acceptance $(\frac56,1,1)$, total $0.9$, residual $\propto(0,0.1,0)$, so it is the second token with probability one. (c) Output $(0.5,0.4,0.1)=p$.

**Keep:** The acceptance rule, the proof that the output is $p$ in the example, and the sentence "the draft only changes speed, never the distribution".
<!-- plan:end -->
