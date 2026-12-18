# Day 6: Optimization Checkpoint

<!-- plan:start -->
Closed notes. No new video. Repair path: if (a) fails, redo Day 1; (b), redo Day 3; (c), redo Day 5; (d), redo Day 4; then retry a different problem of the same type.

**Task.** (a) For $L=\frac12\|Ax-b\|^2$ with $A=\mathrm{diag}(1,2)$, $b=(1,0)^\top$, and $x=(0,1)^\top$, take one step of size $\frac14$. (b) Average the sample gradients $(2,0)^\top$ and $(0,4)^\top$ and update $\theta=(1,1)^\top$ with step $0.1$. (c) Minimise $x^2+y^2$ subject to $x+y=1$ using a multiplier. (d) Apply soft-thresholding with $\lambda=1$ to $2.5$ and to $-0.4$.

**Check.** (a) Gradient $A^\top(Ax-b)=(-1,4)^\top$, new $x=(\frac14,0)^\top$. (b) Mean gradient $(1,2)^\top$, new $\theta=(0.9,0.8)^\top$. (c) $x=y=\frac12$. (d) $1.5$ and $0$.

**Keep:** Corrected answers, with the failed step named.

---
<!-- plan:end -->
