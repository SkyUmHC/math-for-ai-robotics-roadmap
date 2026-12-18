# Day 1: First- and Second-Order ODEs and the State Form

<!-- plan:start -->
**Watch:** W07V1-V4 (about 50 minutes in total). **Read:** W07R1-R3. Practice: Practice Problems 10 with solutions.

**Task.** (a) Solve $x'=-3x$, $x(0)=2$, and find the time for $x$ to halve. (b) For $x'=x(1-x)$ find the equilibria and decide the stability of each from the sign of the slope of the right-hand side there. (c) Solve $x''+3x'+2x=0$ from its characteristic equation, then write it as a first-order system for $(x,v)$ with $v=x'$ and find the eigenvalues of the system matrix. (d) For $x''+2x'+5x=0$ find the roots and describe the motion.

**Check.** (a) $x=2e^{-3t}$, halving time $\frac{\ln2}{3}\approx0.231$. (b) Equilibria $0$ (slope $+1$, unstable) and $1$ (slope $-1$, stable). (c) Roots $-1,-2$. The system matrix is $\begin{bmatrix}0&1\\-2&-3\end{bmatrix}$, with the same eigenvalues $-1$ and $-2$. (d) Roots $-1\pm2i$: oscillation of angular frequency $2$ under a decaying envelope $e^{-t}$.

**Keep:** The four solutions and the sentence "the system matrix's eigenvalues are the characteristic roots".
<!-- plan:end -->
