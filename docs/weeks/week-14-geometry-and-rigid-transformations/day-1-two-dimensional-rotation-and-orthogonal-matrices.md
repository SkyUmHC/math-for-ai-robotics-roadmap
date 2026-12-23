# Day 1: Two-Dimensional Rotation and Orthogonal Matrices

<!-- plan:start -->
**Watch:** W14V1 and W14V3 (0:00 to about 25:00). **Read:** W14R1 (section 3.1 and the start of 3.2.1). Practice: MR practice exercise 3.1.

**Task.** Let $R(\theta)=\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix}$. (a) Write $R(90^\circ)$ and apply it to $(1,0)^\top$ and $(0,1)^\top$. (b) Show $R(\theta)^\top R(\theta)=I$ and find $\det R(\theta)$. (c) Check numerically that $R(30^\circ)R(60^\circ)=R(90^\circ)$. (d) Find $R(30^\circ)(1,0)^\top$ and confirm its length is $1$.

**Check.** (a) $R(90^\circ)=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$; $(1,0)^\top\mapsto(0,1)^\top$ and $(0,1)^\top\mapsto(-1,0)^\top$. (b) The diagonal entries of $R^\top R$ are $\cos^2\theta+\sin^2\theta=1$ and the off-diagonal entries are $-\cos\theta\sin\theta+\sin\theta\cos\theta=0$; $\det R=\cos^2\theta+\sin^2\theta=1$. (c) The product equals $R(90^\circ)$, so angles add. (d) $(\tfrac{\sqrt3}2,\tfrac12)^\top$ with length $\sqrt{\tfrac34+\tfrac14}=1$.

**Keep:** The conditions $R^\top R=I$ and $\det R=1$ and the sentence "rotations preserve length and angle".
<!-- plan:end -->
