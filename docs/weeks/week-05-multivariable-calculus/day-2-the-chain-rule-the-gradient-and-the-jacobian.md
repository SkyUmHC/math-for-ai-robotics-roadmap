# Day 2: The Chain Rule, the Gradient, and the Jacobian

<!-- plan:start -->
**Watch:** W05V3, W05V4, and W05V5. **Read:** W05R1 and the first page of W05E1. Practice: Session 32 problems; 18.S096 Problem Set 1, Problem 0.

**Task.** (a) For $f(x,y)=x^2+xy$ find $\nabla f$ at $(1,2)$. (b) Find the directional derivative of $f$ at $(1,2)$ along $(3,4)/5$ and the largest rate of increase at that point. (c) With $x=t$, $y=t^2$, find $\frac{d}{dt}f(x(t),y(t))$ at $t=1$ by substitution and by the chain rule. (d) For the polar map $(r,\theta)\mapsto(r\cos\theta,\,r\sin\theta)$ write the Jacobian matrix and its determinant.

**Check.** (a) $\nabla f=(2x+y,\,x)=(4,1)^\top$. (b) $(4\cdot3+1\cdot4)/5=3.2$; the maximum is $|\nabla f|=\sqrt{17}\approx4.123$. (c) $f=t^2+t^3$, so the derivative is $2t+3t^2=5$ at $t=1$; by the chain rule $(2x+y)\cdot1+x\cdot2t=3+2=5$. (d) $J=\begin{pmatrix}\cos\theta&-r\sin\theta\\\sin\theta&r\cos\theta\end{pmatrix}$ with $\det J=r$.

**Keep:** The chain rule written as a product of Jacobians and the determinant $r$ for polar coordinates, which returns in Day 4.
<!-- plan:end -->
