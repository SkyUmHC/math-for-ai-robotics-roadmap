# Day 6: Decision Theory Checkpoint

<!-- plan:start -->
Closed notes. No new video. Repair path: if (a) fails, redo Day 1; (b), Day 2; (c), Day 3 or 4; (d), Day 5; then retry a different problem of the same type.

**Task.** (a) For $P=\begin{bmatrix}0.5&0.5\\1&0\end{bmatrix}$, $r=(2,0)^\top$, and $\gamma=\frac12$, solve $(I-\gamma P)V=r$. (b) In the Day 2 decision process, do one value-iteration sweep starting from $V=(0.5,2)$. (c) A policy chooses action 1 with probability $\sigma(\theta)=\frac34$ with $r(1)=1$, $r(0)=0$. Find $\nabla J$ by $\sigma(1-\sigma)$ and as $\mathbb E[r\nabla\ln\pi]$. (d) For $p=(0.4,0.6)$, $q=(0.8,0.2)$, and $f=(1,3)$, show that $\mathbb E_q\big[\tfrac pqf\big]=\mathbb E_p[f]$.

**Check.** (a) $V=(3.2,1.6)^\top$. (b) $(1,3)$. (c) Both give $\frac3{16}$. (d) Both equal $2.2$.

**Keep:** Corrected answers, with the failed step named.

---
<!-- plan:end -->
