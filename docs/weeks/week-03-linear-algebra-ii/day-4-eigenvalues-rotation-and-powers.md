# Day 4: Eigenvalues, Rotation, and Powers

<!-- plan:start -->
**Watch:** W03V7 and W03V8. **Read:** W03R4. Practice: 18.06SC sessions 2.8 and 2.9 problems and solutions; session 3.1 (the 90-degree rotation test).

**Task.** (a) Find the eigenvalues and eigenvectors of $A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$ using trace and determinant. (b) Write $(1,0)^\top$ as a combination of the eigenvectors and compute $A^5(1,0)^\top$. (c) Find the eigenvalues of the rotation $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ and say why no real eigenvector exists. (d) The matrix $B=\begin{pmatrix}0.5&0.2\\0.1&0.4\end{pmatrix}$ has eigenvalues $0.6$ and $0.3$. What happens to $B^kx$ as $k$ grows, and why?

**Check.** (a) Trace $4$, determinant $3$, so $\lambda=3$ with $(1,1)^\top$ and $\lambda=1$ with $(1,-1)^\top$. (b) $(1,0)^\top=\tfrac12(1,1)^\top+\tfrac12(1,-1)^\top$, so $A^5(1,0)^\top=\tfrac12\cdot3^5(1,1)^\top+\tfrac12(1,-1)^\top=(122,121)^\top$. (c) $\lambda=\pm i$; a rotation by $90^\circ$ leaves no real direction unchanged. (d) Both eigenvalue magnitudes are below $1$, so $B^kx\to0$; the slow direction decays like $0.6^k$.

**Keep:** The rule "$A^k$ acts on each eigenvector by $\lambda^k$" and the stability test $|\lambda|<1$.
<!-- plan:end -->
