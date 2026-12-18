# Day 1: Orthogonal Projection

<!-- plan:start -->
**Watch:** W03V1 and W03V2. **Read:** W03R1. Practice: 18.06SC session 2.2 problems and solutions.

**Task.** (a) Project $b=(1,2,6)^\top$ onto the line through $a=(1,1,1)^\top$ and find the error vector $e=b-p$. (b) Check that $e\cdot a=0$. (c) Write the projection matrix $P=\frac{aa^\top}{a^\top a}$ and say why $P^2=P$.

**Check.** (a) $p=\frac{a\cdot b}{a\cdot a}a=\frac93a=(3,3,3)^\top$; $e=(-2,-1,3)^\top$. (b) $-2-1+3=0$. (c) $P=\frac13\begin{pmatrix}1&1&1\\1&1&1\\1&1&1\end{pmatrix}$; projecting a vector already on the line leaves it unchanged, so $P^2=P$.

**Keep:** The formula $p=\frac{a^\top b}{a^\top a}a$ and the sentence "the error is perpendicular to the subspace".
<!-- plan:end -->
