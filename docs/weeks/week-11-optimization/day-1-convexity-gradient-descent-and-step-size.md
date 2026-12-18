# Day 1: Convexity, Gradient Descent, and Step Size

<!-- plan:start -->
**Watch:** W11V1. **Read:** W11R1, sections 3.1 and 9.3.

**Task.** (a) For $f(x,y)=x^2+2y^2$ find the gradient, Hessian, and global minimiser. From $(1,1)$ take one gradient-descent step of size $\frac14$ and compare $f$ before and after. (b) Write the update on the error $e_k$ (the distance from the minimiser) as $e_{k+1}=(I-\eta H)e_k$. Find the range of $\eta$ for which the error shrinks in every direction and the step size that shrinks it fastest, with the resulting rate. (c) For $f=\frac12(x^2+100y^2)$ the rate is $(\kappa-1)/(\kappa+1)$ with $\kappa=100$. How many steps cut the error by a factor $1000$?

**Check.** (a) Gradient $(2x,4y)$, Hessian $\mathrm{diag}(2,4)$, minimiser $(0,0)$. The new point is $(\frac12,0)$; $f$ falls from $3$ to $\frac14$. (b) The factors are $1-2\eta$ and $1-4\eta$, so the error shrinks for $0<\eta<\frac12$. The fastest rate is at $\eta=\frac13$, where both factors have magnitude $\frac13$. (c) $\frac{99}{101}$ per step, so $\ln1000/\ln\frac{101}{99}\approx345$ steps.

**Keep:** The recurrence, the convergence range, and the best step size, with the eigenvalues of $H$ named.
<!-- plan:end -->
