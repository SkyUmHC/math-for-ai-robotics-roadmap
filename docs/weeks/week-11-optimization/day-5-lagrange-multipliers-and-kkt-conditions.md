# Day 5: Lagrange Multipliers and KKT Conditions

<!-- plan:start -->
**Watch:** W11V5. **Read:** W11R2 (section 5.5) and the KKT slides of W11R4; optionally W11V7 for at most 60 minutes.

**Task.** (a) Minimise $x^2+y^2$ subject to $x+y=1$ with a multiplier, and check the answer by substituting the constraint. (b) Minimise $\frac12(w-2)^2$ subject to $0\le w\le\frac12$ using KKT conditions: find the minimiser, which constraint is active, and the multiplier, and verify the sign condition. (c) For $f(w)=\frac12(w-2)^2+\frac12w^2$ find the unconstrained minimiser, then take one projected-gradient step from $w_0=0.4$ with step size $\frac12$ onto $[0,\frac12]$.

**Check.** (a) $x=y=\frac12$, value $\frac12$, multiplier $1$. (b) $w=\frac12$ with the upper constraint active; stationarity $(w-2)+\mu=0$ gives $\mu=\frac32\ge0$. (c) The unconstrained minimiser is $1$. The gradient at $0.4$ is $-1.2$, so the step lands at $1.0$ and projection gives $0.5$, the constrained minimiser.

**Keep:** The multiplier solution, the KKT sign check, and the projected step.
<!-- plan:end -->
