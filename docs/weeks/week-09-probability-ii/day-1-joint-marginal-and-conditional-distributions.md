# Day 1: Joint, Marginal, and Conditional Distributions

<!-- plan:start -->
**Watch:** W09V1. **Read:** W09R1 (class 6a and 6b). Practice: 6.041SC recitation 9 solutions.

**Task.** (a) The joint table of $X$ and $Y$ (both $0/1$) has $P(0,0)=0.4$, $P(0,1)=0.1$, $P(1,0)=0.2$, $P(1,1)=0.3$. Find both marginals, $P(Y=1\mid X=1)$, and say whether $X$ and $Y$ are independent. (b) Find $E[XY]$. (c) For the density $f(x,y)=x+y$ on the unit square, check that it integrates to $1$ and find $P(X<\tfrac12)$.

**Check.** (a) $X$: $(0.5,0.5)$; $Y$: $(0.6,0.4)$; $P(Y=1\mid X=1)=0.3/0.5=0.6$. Not independent, since $P(1,1)=0.3\ne0.5\cdot0.4=0.2$. (b) $E[XY]=P(1,1)=0.3$. (c) $\int_0^1\!\int_0^1(x+y)\,dy\,dx=1$. The marginal of $X$ is $x+\tfrac12$, so $P(X<\tfrac12)=\tfrac18+\tfrac14=\tfrac38$.

**Keep:** The joint table with its marginals and the independence test written as "joint equals product of marginals".
<!-- plan:end -->
