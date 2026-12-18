# Day 3: Graphs, Reachability, and Walks

<!-- plan:start -->
**Watch:** W14V4. **Read:** W14R1, sections 10.2-10.4.

**Task.** A directed graph on $\{1,2,3,4\}$ has edges $1\to2$, $2\to3$, $3\to1$, $3\to4$. (a) Write the adjacency matrix $A$. (b) Compute $A^2$ and $A^3$. How many walks of length $3$ lead from vertex $1$ to vertex $4$? (c) Which vertices can be reached from $1$, and from $4$? (d) Explain why $(A^k)_{ij}$ counts walks of length $k$ from $i$ to $j$.

**Check.** (a) $A_{12}=A_{23}=A_{31}=A_{34}=1$ and all other entries $0$. (b) $(A^3)_{14}=1$, the walk $1\to2\to3\to4$; $(A^2)_{14}=0$. (c) From $1$: all four vertices. From $4$: only itself, since $4$ has no outgoing edge. (d) $(A^{k})_{ij}=\sum_m (A^{k-1})_{im}A_{mj}$ adds, over the last intermediate vertex $m$, the walks to $m$ times the edge $m\to j$.

**Keep:** The matrices, the walk count, and the reachability sets. The same computation with a row-stochastic matrix gives the Week 12 $n$-step probabilities.
<!-- plan:end -->
