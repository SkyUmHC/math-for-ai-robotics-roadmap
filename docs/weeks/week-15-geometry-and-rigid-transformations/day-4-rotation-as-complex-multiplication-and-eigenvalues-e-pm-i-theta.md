# Day 4: Rotation as Complex Multiplication and Eigenvalues $e^{\pm i\theta}$

<!-- plan:start -->
**Watch:** W15V4. **Read:** W15R2. Practice: 18.06SC session 2.8 problems and solutions.

**Task.** (a) Compute $(3+4i)\cdot i$ and compare with applying $R(90^\circ)$ to $(3,4)^\top$. (b) Compute $(1+i)e^{i\pi/6}$ and compare with $R(30^\circ)(1,1)^\top$. (c) For $R(60^\circ)$ find the trace, the determinant, and the eigenvalues. (d) Explain in one sentence why a rotation by an angle other than $0$ or $180^\circ$ has no real eigenvector.

**Check.** (a) $-4+3i$, and $R(90^\circ)(3,4)^\top=(-4,3)^\top$. (b) $0.366+1.366i$, and $R(30^\circ)(1,1)^\top=(0.366,1.366)^\top$. (c) Trace $2\cos60^\circ=1$, determinant $1$, and the eigenvalues solve $\lambda^2-\lambda+1=0$, giving $\tfrac12\pm\tfrac{\sqrt3}2i=e^{\pm i\pi/3}$. (d) A real eigenvector would be a direction left unchanged by the rotation, and no direction is, so the eigenvalues must be complex.

**Keep:** The identification of the point $(x,y)$ with $x+iy$, in which $R(\theta)$ is multiplication by $e^{i\theta}$.
<!-- plan:end -->
