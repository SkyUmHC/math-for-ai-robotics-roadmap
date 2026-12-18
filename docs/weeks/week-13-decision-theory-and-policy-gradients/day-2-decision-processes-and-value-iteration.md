# Day 2: Decision Processes and Value Iteration

<!-- plan:start -->
**Watch:** the rest of W13V1 (MDP, Bellman optimality), then the value-iteration segment of W13V2. **Read:** W13R6 (slides 8-12 and 32-37) and W13R2 (slides 7-11 and 20-26).

**Task.** Two states $S_1$, $S_2$ and discount $\gamma=\frac12$. In $S_1$: "stay" gives reward $0.5$ and remains in $S_1$; "go" gives $0$ and moves to $S_2$. In $S_2$: "stay" gives $2$ and remains; "go" gives $0$ and moves to $S_1$. (a) Run value iteration from $V=0$ for three sweeps. (b) Find $V^*$ by solving the Bellman optimality equations and verify them. (c) By how much does the largest error shrink per sweep, and why?

**Check.** (a) Sweep 1: $(0.5,2)$; sweep 2: $(1,3)$; sweep 3: $(1.5,3.5)$. (b) $V^*=(2,4)$: $\max(0.5+0.5\cdot2,\;0.5\cdot4)=2$ and $\max(2+0.5\cdot4,\;0.5\cdot2)=4$. The optimal policy is "go" in $S_1$ and "stay" in $S_2$. (c) The largest error against $V^*=(2,4)$ is $2$, $1$, $0.5$ after sweeps 1, 2, 3, so it halves each sweep: the update is a contraction with factor $\gamma=\frac12$.

**Keep:** The three sweeps, $V^*$ with its optimality check, and the optimal policy.
<!-- plan:end -->
