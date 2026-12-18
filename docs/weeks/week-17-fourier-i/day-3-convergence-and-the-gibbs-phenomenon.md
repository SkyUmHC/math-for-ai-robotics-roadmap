# Day 3: Convergence and the Gibbs Phenomenon

<!-- plan:start -->
**Watch:** W17V3. **Read:** W17R1 (section 1.14) and W17R2. Practice: the partial-sum plots in W17R2.

**Task.** The square wave $s(t)=1$ on $(0,\tfrac12)$ and $-1$ on $(\tfrac12,1)$ has the series $s(t)=\frac4\pi\sum_{k\text{ odd}}\frac{\sin2\pi kt}{k}$. (a) Evaluate the partial sum with $k=1,3,5$ at $t=\tfrac14$. (b) What value does the full series take at the jump $t=0$? (c) The maximum of the partial sum with $k\le99$ (50 terms) is about $1.179$. Compare with the Gibbs estimate of $9\%$ of the jump. (d) State the three convergence situations covered in Lecture 3.

**Check.** (a) $\frac4\pi\left(1-\tfrac13+\tfrac15\right)=1.1035$; with many more terms the value at $\tfrac14$ approaches $1$. (b) The average of the two one-sided limits, $0$. (c) The jump is $2$ and $9\%$ of it is $0.18$, giving about $1.18$ in agreement with $1.179$; adding terms moves the overshoot closer to the jump without reducing its height. (d) Continuous functions, functions with jumps, and mean-square (energy) convergence.

**Keep:** The statement "the overshoot is about 9% of the jump and does not shrink".
<!-- plan:end -->
