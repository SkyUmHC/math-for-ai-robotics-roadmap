# Day 5: Euler and Runge-Kutta Methods, and Stability of the Step

<!-- plan:start -->
**Watch:** W07V9 and the W07V11 segment. **Read:** W07R9. Practice: Practice Problems 3 (Euler) with solutions.

**Task.** (a) For $x'=-2x$, $x(0)=1$, take one Euler step of size $h=0.1$ and compare with the exact $e^{-0.2}$. (b) One step of the improved Euler (RK2, Heun) method with the same $h$: predict $\tilde x=0.8$, then average the slopes. Compare its error with Euler's. (c) For $x'=-5x$ find the Euler multiplier $1-5h$ for $h=0.2$, $0.3$, $0.5$. For which $h$ is the method stable? (d) For the rotation $x'=\begin{bmatrix}0&1\\-1&0\end{bmatrix}x$ the Euler multiplier has eigenvalues $1\pm ih$. Find the growth per step and the growth over about $63$ steps of size $0.1$ (one revolution).

**Check.** (a) Euler gives $0.8$; exact $0.8187$; error $0.0187$. (b) Heun gives $1+0.05(-2-1.6)=0.82$; error $0.0013$. (c) Multipliers $0$, $-0.5$, $-1.5$. Stable when $|1-5h|<1$, that is $0<h<0.4$. (d) Growth $\sqrt{1+h^2}=1.00499$ per step and about $1.37$ over $63$ steps: forward Euler spirals outward for every $h$, even though the true solution is a pure rotation.

**Keep:** The four results and the rule "a step size can be stable for one equation and unstable for another".
<!-- plan:end -->
