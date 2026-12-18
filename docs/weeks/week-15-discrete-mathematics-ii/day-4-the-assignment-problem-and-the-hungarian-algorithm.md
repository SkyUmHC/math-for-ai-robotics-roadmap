# Day 4: The Assignment Problem and the Hungarian Algorithm

<!-- plan:start -->
**Watch:** W15V5. **Read:** W15R6.

**Task.** Costs: $C=\begin{bmatrix}4&1&3\\2&0&5\\3&2&2\end{bmatrix}$, rows are workers (or tokens) and columns are jobs (or experts). (a) Write the problem as: choose a permutation to minimise total cost. How many feasible permutations exist? (b) Subtract each row minimum, then each column minimum. Record both minimum vectors and the reduced matrix. (c) Find a largest set of independent zeros and a minimum line cover of all zeros. Is a full assignment available yet?

**Check.** (a) $3!=6$. (b) Row minima $(1,0,2)$ give $\begin{bmatrix}3&0&2\\2&0&5\\1&0&0\end{bmatrix}$; column minima $(1,0,0)$ give $\begin{bmatrix}2&0&2\\1&0&5\\0&0&0\end{bmatrix}$. (c) At most two independent zeros, for example $(1,2)$ and $(3,1)$; row $3$ and column $2$ cover all zeros with two lines, fewer than $3$, so no full assignment yet and an adjustment is needed.

**Keep:** The reduced matrix, the two independent zeros, and the two-line cover.
<!-- plan:end -->
