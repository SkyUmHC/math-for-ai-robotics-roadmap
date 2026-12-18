# Day 2: Momentum

<!-- plan:start -->
**Watch:** W11V2. **Read:** W11R5, the momentum part of "SGD and bells and whistles".

**Task.** (a) Use $v_t=0.5v_{t-1}+g_t$ and $\theta_t=\theta_{t-1}-0.1v_t$ with $\theta_0=1$, $v_0=0$, and supplied gradients $g_1=2$, $g_2=1$. Compute both updates. (b) For $f=\frac12\theta^2$ (so $g=\theta$) with $\theta_0=1$, $v_0=0$, $v_t=0.5v_{t-1}+g_t$, and $\theta_t=\theta_{t-1}-0.5v_t$, compute three steps. What does the sign of $\theta_3$ show?

**Check.** (a) $v_1=2$, $\theta_1=0.8$; $v_2=2$, $\theta_2=0.6$. (b) $\theta_1=0.5$, $\theta_2=0$, $\theta_3=-0.25$. The iterate passes through the minimiser and overshoots: momentum can oscillate.

**Keep:** Two momentum steps with parameter and velocity kept distinct, and the overshoot sequence.
<!-- plan:end -->
