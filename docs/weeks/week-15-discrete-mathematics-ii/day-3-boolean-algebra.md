# Day 3: Boolean Algebra

<!-- plan:start -->
**Watch:** W15V4. **Read:** W15R4 (sections 3.3-3.4) and Nand2Tetris section 1.1.1 in W15R3.

**Task.** (a) Verify De Morgan's law $\lnot(A\land B)=\lnot A\lor\lnot B$ with a truth table. (b) Simplify $(A\land B)\lor(A\land\lnot B)$. (c) Write exclusive-or $A\oplus B$ using only AND, OR, and NOT. (d) The majority function $M(A,B,C)$ is $1$ when at least two inputs are $1$. List its truth table rows that are $1$ and give a simplified sum-of-products form.

**Check.** (a) Both sides are $1$ except when $A=B=1$. (b) $A\land(B\lor\lnot B)=A$. (c) $(A\land\lnot B)\lor(\lnot A\land B)$. (d) The rows $011,101,110,111$ (numbered $3,5,6,7$) give $M=AB+AC+BC$.

**Keep:** The truth tables and one sentence on why Boolean algebra is the algebra of sets and logic from Week 1.
<!-- plan:end -->
