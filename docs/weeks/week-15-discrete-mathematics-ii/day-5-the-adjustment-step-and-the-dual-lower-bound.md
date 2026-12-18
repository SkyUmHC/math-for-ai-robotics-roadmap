# Day 5: The Adjustment Step and the Dual Lower Bound

<!-- plan:start -->
**Watch:** W15V6, about 50 minutes. **Read:** W15R8 (sections 1-2) and W15R7 (reduced costs and the example).

**Task.** (a) For the reduced matrix above, cover row $3$ and column $2$. Subtract the smallest uncovered entry from all uncovered entries and add it to the doubly covered entry. Choose three independent zeros and evaluate that assignment in the original $C$. (b) Check that $u=(2,1,2)$ and $v=(1,-1,0)$ satisfy $u_i+v_j\le C_{ij}$ for all $i,j$, find $\sum u_i+\sum v_j$, and explain why it is a lower bound on the cost of every assignment. (c) List all six permutation costs and confirm the optimum. (d) Treat $C$ as the cost of sending token $i$ to expert $j$ with one token per expert. What cost and expert choices result if each token picks its cheapest expert, and why is that not allowed?

**Check.** (a) The smallest uncovered entry is $1$. The adjusted matrix is $\begin{bmatrix}1&0&1\\0&0&4\\0&1&0\end{bmatrix}$ and the independent zeros $(1,2),(2,1),(3,3)$ cost $1+2+2=5$ in the original matrix. (b) All nine inequalities hold; $\sum u+\sum v=5+0=5$. Any assignment picks one entry per row and per column, so its cost is at least $\sum_i u_i+\sum_j v_j=5$. (c) The costs of $(1,2,3),(1,3,2),(2,1,3),(2,3,1),(3,1,2),(3,2,1)$ are $6,11,5,9,7,6$, so $5$ at $(2,1,3)$ is the unique optimum and equals the lower bound. (d) Each token's cheapest expert is expert $2$ for tokens $1$ and $2$ and expert $2$ or $3$ for token $3$, giving cost $1+0+2=3$ but sending several tokens to one expert. The balanced optimum costs $5$.

**Keep:** The adjusted matrix, the matching with its original cost, the matching lower bound, and one sentence on why the balance constraint raises the cost.
<!-- plan:end -->
