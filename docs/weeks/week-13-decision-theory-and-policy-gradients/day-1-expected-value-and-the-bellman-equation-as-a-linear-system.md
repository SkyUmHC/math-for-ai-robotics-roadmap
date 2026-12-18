# Day 1: Expected Value and the Bellman Equation as a Linear System

<!-- plan:start -->
**Watch:** W13V1, from the start to the "Value Functions" slides. **Read:** W13R6 (slides 7 and 55-58); optional W13R5. Practice: Silver's exam answers on the two-state example.

**Task.** A Markov reward process has two states with $P=\begin{bmatrix}0&1\\0.5&0.5\end{bmatrix}$, rewards $r=(1,0)^\top$, and discount $\gamma=\frac12$. (a) Write the Bellman equation $V=r+\gamma PV$ as $(I-\gamma P)V=r$ and solve it. (b) Check your answer in the original equation. (c) Start from $V=0$ and compute two iterations of $V\leftarrow r+\gamma PV$. Does the iteration move toward your answer?

**Check.** (a) $I-\gamma P=\begin{bmatrix}1&-0.5\\-0.25&0.75\end{bmatrix}$ and $V=(1.2,0.4)^\top$. (b) $1.2=1+0.5\cdot0.4$ and $0.4=0.5(0.5\cdot1.2+0.5\cdot0.4)$. (c) $V^{(1)}=(1,0)$, $V^{(2)}=(1,0.25)$, closer to $(1.2,0.4)$, and the next iterate $(1.125,0.3125)$ is closer still.

**Keep:** The linear system, its solution, and the sentence "the value of a state is its reward plus the discounted average value of its successors".
<!-- plan:end -->
