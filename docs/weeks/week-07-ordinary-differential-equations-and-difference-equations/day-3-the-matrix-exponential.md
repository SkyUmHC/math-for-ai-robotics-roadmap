# Day 3: The Matrix Exponential

<!-- plan:start -->
**Watch:** W07V7. **Read:** W07R6 and the 18.03SC "Exponential Matrix" notes. Practice: 18.06SC lecture 23 problems and solutions.

**Task.** (a) For $A=\begin{bmatrix}0&1\\-2&-3\end{bmatrix}$ and $u(0)=(1,0)^\top$ find $u(t)=e^{At}u(0)$ by eigenvectors. (b) Verify $u'(0)=Au(0)$. (c) What is $\lim_{t\to\infty}u(t)$, and which eigenvalue dominates the late behaviour? (d) For the nilpotent $N=\begin{bmatrix}0&1\\0&0\end{bmatrix}$ compute $e^{Nt}$ from the series.

**Check.** (a) The eigenvectors are $(1,-1)^\top$ for $-1$ and $(1,-2)^\top$ for $-2$; writing $u(0)=2(1,-1)^\top-(1,-2)^\top$ gives $u(t)=\big(2e^{-t}-e^{-2t},\;-2e^{-t}+2e^{-2t}\big)^\top$. (b) $u'(0)=(0,-2)^\top=Au(0)$. (c) The limit is $0$; the slower decay $e^{-t}$ (eigenvalue $-1$) dominates. (d) $N^2=0$, so $e^{Nt}=I+Nt=\begin{bmatrix}1&t\\0&1\end{bmatrix}$.

**Keep:** The closed form, the check, and the stability statement "all eigenvalues have negative real part".
<!-- plan:end -->
