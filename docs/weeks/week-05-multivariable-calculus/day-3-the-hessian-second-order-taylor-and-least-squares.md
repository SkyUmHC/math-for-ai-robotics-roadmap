# Day 3: The Hessian, Second-Order Taylor, and Least Squares

<!-- plan:start -->
**Watch:** W05V6 (and W05V7 optionally). **Read:** W05R2, W05R3, and W05E2 (section 2). Practice: Problem Set 4 problems on the second derivative test.

**Task.** (a) For $f(x,y)=x^2+xy+y^2$ find $\nabla f$ and the Hessian $H$, and decide whether $(0,0)$ is a minimum using the eigenvalues of $H$ and the test $AC-B^2$. (b) Write the second-order Taylor expansion of $g(x)=\|Ax-b\|^2$ at a point $x_0$ and say why it is exact. (c) For $A=\begin{pmatrix}1&0\\1&1\\1&2\end{pmatrix}$ and $b=(6,0,0)^\top$ compute $\nabla g$ and the Hessian at $x_0=(0,0)^\top$, then $\nabla g$ at $x=(5,-3)^\top$. (d) If one weight with $h=4$ changes by $\delta u=0.05$, estimate the change in loss.

**Check.** (a) $\nabla f=(2x+y,\,x+2y)^\top$, $H=\begin{pmatrix}2&1\\1&2\end{pmatrix}$ with eigenvalues $3$ and $1$ (both positive); $AC-B^2=4-1=3>0$ with $A=2>0$, so it is a minimum. (b) $\nabla g=2A^\top(Ax-b)$ and the Hessian is $2A^\top A$, so $g(x_0+\delta)=g(x_0)+\nabla g^\top\delta+\tfrac12\delta^\top(2A^\top A)\delta$ exactly: a quadratic equals its second-order expansion. (c) At $(0,0)$: $\nabla g=-2A^\top b=(-12,0)^\top$ and $H=\begin{pmatrix}6&6\\6&10\end{pmatrix}$; at $(5,-3)$: $\nabla g=(0,0)^\top$, which is the least-squares solution from Week 3. (d) $\tfrac12\cdot4\cdot0.05^2=0.005$.

**Keep:** The formula $\nabla\|Ax-b\|^2=2A^\top(Ax-b)$ and the check that it vanishes at the normal equations.
<!-- plan:end -->
