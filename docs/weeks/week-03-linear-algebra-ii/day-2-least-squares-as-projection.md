# Day 2: Least Squares as Projection

<!-- plan:start -->
**Watch:** W03V3 and W03V4. **Read:** W03R2. Practice: 18.06SC session 2.3 problems and solutions.

**Task.** Fit a line $y=C+Dt$ to the points $(0,6)$, $(1,0)$, $(2,0)$. (a) Write $A$ and $b$. (b) Form $A^\top A$ and $A^\top b$ and solve the normal equations. (c) Find the projection $p=A\hat x$ and the error $e=b-p$, and check $A^\top e=0$.

**Check.** (a) $A=\begin{pmatrix}1&0\\1&1\\1&2\end{pmatrix}$, $b=(6,0,0)^\top$. (b) $A^\top A=\begin{pmatrix}3&3\\3&5\end{pmatrix}$, $A^\top b=(6,0)^\top$, so $\hat x=(5,-3)^\top$ and the line is $y=5-3t$. (c) $p=(5,2,-1)^\top$, $e=(1,-2,1)^\top$, and $A^\top e=(1-2+1,\;-2+2)^\top=(0,0)^\top$.

**Keep:** The normal equations $A^\top A\hat x=A^\top b$ and the check $A^\top e=0$.
<!-- plan:end -->
