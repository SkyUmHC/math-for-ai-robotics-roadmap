# Day 5: Change of Variables and the Gaussian Integral

<!-- plan:start -->
**Watch:** W05V10 and W05V11. **Read:** W05R4 and W05R5. Practice: Session 53 and 54 problems and solutions.

**Task.** (a) For the substitution $u=x+y$, $v=x-y$ find $\left|\frac{\partial(u,v)}{\partial(x,y)}\right|$ and say how $dA_{xy}$ and $du\,dv$ relate. (b) Find the area of the ellipse $x^2/4+y^2/9\le1$ with $x=2s$, $y=3t$. (c) Let $I=\int_{-\infty}^{\infty}e^{-x^2}dx$. Compute $I^2=\iint e^{-(x^2+y^2)}dA$ in polar coordinates and deduce $I$. (d) Deduce $\int e^{-x^2/2}dx$ and the constant that makes $e^{-x^2/2}$ a probability density.

**Check.** (a) $\det\begin{pmatrix}1&1\\1&-1\end{pmatrix}=-2$, so the absolute value is $2$ and $dA_{xy}=\tfrac12\,du\,dv$. (b) The Jacobian is $6$ and the unit disk has area $\pi$, so the area is $6\pi\approx18.85$. (c) $I^2=\int_0^{2\pi}\!\int_0^\infty e^{-r^2}r\,dr\,d\theta=2\pi\cdot\tfrac12=\pi$, so $I=\sqrt\pi\approx1.7725$. (d) With $x=\sqrt2\,u$ the integral is $\sqrt2\sqrt\pi=\sqrt{2\pi}\approx2.5066$, so the density is $\frac1{\sqrt{2\pi}}e^{-x^2/2}$ with constant $\approx0.3989$.

**Keep:** The polar-coordinates trick for $I^2$ and the density constant $\frac1{\sqrt{2\pi}}$.
<!-- plan:end -->
