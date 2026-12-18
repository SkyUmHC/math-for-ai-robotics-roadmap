# Day 3: Taylor Remainder and Error Bounds

<!-- plan:start -->
**Watch:** W04V5. **Read:** W04R2 and W04R3. Practice: the cubic example in W04R2.

**Task.** (a) State the Lagrange bound $|R_n(x)|\le\frac{M|x-a|^{n+1}}{(n+1)!}$ where $M$ bounds $|f^{(n+1)}|$. (b) For $e^x$ at $x=1$ with the degree-$5$ polynomial, find the bound (use $M=e$) and the actual error. (c) What is the smallest odd degree for which the bound for $\sin1$ is below $10^{-6}$? Use $M=1$. (d) A hardware exercise: replace $e^x$ on $[0,0.5]$ by $1+x+\tfrac{x^2}2$. Bound the error with $M=e^{0.5}$ and compare it with the actual error at $x=0.5$.

**Check.** (b) Bound $e/720\approx0.003775$; actual error $e-\sum_{k=0}^{5}1/k!\approx0.001615$, so the bound holds and is within a factor of $2.4$. (c) Degree $7$ has bound $1/9!\approx2.8\times10^{-6}$ (the degree-$8$ polynomial equals the degree-$7$ one), which is too large; degree $9$ has bound $1/10!\approx2.8\times10^{-7}$, so the answer is $9$. (d) Bound $e^{0.5}(0.5)^3/6\approx0.0343$; actual error $e^{0.5}-1.625\approx0.0237$.

**Keep:** The bound formula and the three numbers in (b) and (d).
<!-- plan:end -->
