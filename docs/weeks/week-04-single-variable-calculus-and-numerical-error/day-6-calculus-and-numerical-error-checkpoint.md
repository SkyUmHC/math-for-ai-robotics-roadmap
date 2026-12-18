# Day 6: Calculus and Numerical Error Checkpoint

<!-- plan:start -->
Closed notes. No new video. Repair path: if (a) fails, redo Day 1; (b), Day 4; (c), Day 3; (d), Day 5; then retry a different problem of the same type.

**Task.** (a) Estimate $\sqrt{9.3}$ with the linear approximation at $9$. (b) Apply the trapezoid rule with $n=2$ to $\int_0^2x^2\,dx$ and give the error. (c) Bound the error of the degree-$3$ Taylor polynomial of $e^x$ on $[0,0.5]$, using $M=e^{0.5}$. (d) Does $1+2^{-53}$ equal $1$ in double precision?

**Check.** (a) $3+0.3/6=3.05$ (true $3.04959$). (b) $T_2=3$; the exact value is $\tfrac83$, so the error is $\tfrac13$. (c) $e^{0.5}(0.5)^4/24\approx0.0043$. (d) Yes: $2^{-53}$ is half the spacing, and ties round to even, giving $1$.

**Keep:** Corrected answers, with the failed step named.

---
<!-- plan:end -->
