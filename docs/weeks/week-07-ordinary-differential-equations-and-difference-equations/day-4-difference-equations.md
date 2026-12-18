# Day 4: Difference Equations

<!-- plan:start -->
**Watch:** W07V8. **Read:** the Lecture 22 summary (W07R6-R8). Practice: 18.06SC lecture 22 problems and solutions.

**Task.** (a) Write the Fibonacci recurrence $F_{k+1}=F_k+F_{k-1}$ as $x_{k+1}=Ax_k$ with $x_k=(F_k,F_{k-1})^\top$. Compute $A^{10}$ and read off $F_{10}$. (b) Find the eigenvalues of $A$ and the long-run ratio $F_{k+1}/F_k$. (c) For $M=\begin{bmatrix}0.5&0.2\\0.1&0.4\end{bmatrix}$ find the eigenvalues and say whether $x_{k+1}=Mx_k$ settles. (d) For $x_{k+1}=0.5x_k+1$ find the fixed point and the condition on the coefficient for convergence.

**Check.** (a) $A=\begin{bmatrix}1&1\\1&0\end{bmatrix}$ and $A^{10}=\begin{bmatrix}89&55\\55&34\end{bmatrix}$, so $F_{10}=55$. (b) $\frac{1\pm\sqrt5}2$; the ratio tends to $\frac{1+\sqrt5}2\approx1.618$. (c) $0.6$ and $0.3$, both below one in magnitude: it settles to $0$. (d) The fixed point is $\frac{1}{1-0.5}=2$; convergence needs $|a|<1$.

**Keep:** The matrix power, the two stability rules side by side (ODE: real part below zero; difference equation: magnitude below one), and the link to the Week 12 transition matrix.
<!-- plan:end -->
