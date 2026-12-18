# Day 6: Matrix Calculus and Computation Checkpoint

<!-- plan:start -->
Closed notes. No new video. Repair path: if (a) fails, redo Day 1; (b), Day 3; (c), Day 5; (d), Day 5; then retry a different problem of the same type.

**Task.** (a) Find $\nabla(x^\top Ax)$ for $A=\begin{pmatrix}2&1\\0&1\end{pmatrix}$ at $x=(1,2)^\top$. (b) For $f(x,y)=x^2y$ at $(2,3)$ run the reverse pass on $a=x^2$, $f=ay$ and give both partial derivatives. (c) Compute $\mathrm{lse}(1000,1000)$. (d) Quantize $r=0.37$ with $S=0.05$, $Z=10$ and give the dequantized value and the error.

**Check.** (a) $(A+A^\top)x=\begin{pmatrix}4&1\\1&2\end{pmatrix}\begin{pmatrix}1\\2\end{pmatrix}=(6,5)^\top$. (b) $\partial f/\partial y=a=4$ and $\partial f/\partial x=y\cdot2x=12$. (c) $1000+\ln2\approx1000.6931$. (d) $q=\mathrm{round}(7.4)+10=17$, $\hat r=0.35$, error $0.02\le0.025$.

**Keep:** Corrected answers, with the failed step named.

---
<!-- plan:end -->
