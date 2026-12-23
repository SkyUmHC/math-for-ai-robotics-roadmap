# Day 4: Simplifying Expressions and Logic Gates

<!-- plan:start -->
**Watch:** W13V4. **Read:** W13R4 (sections 3.3-3.4).

**Task.** (a) Simplify $(A\land B)\lor(\lnot A\land B)\lor(A\land\lnot B)$. (b) The majority function $M(A,B,C)$ is $1$ when at least two inputs are $1$. List the rows where it is $1$ and give a simplified sum-of-products form. (c) Count the two-input AND and OR gates in your form, then factor out $C$ and count again. (d) Build NOT, AND, and OR using only NAND gates, where $\mathrm{NAND}(A,B)=\lnot(A\land B)$.

**Check.** (a) The first two terms give $B$, and $B\lor(A\land\lnot B)=A\lor B$. (b) The rows $011,101,110,111$ give $M=AB+AC+BC$. (c) $AB+AC+BC$ uses $3$ AND and $2$ OR gates; $AB+C(A+B)$ uses $2$ AND and $2$ OR gates. (d) With $N=\mathrm{NAND}$: $\lnot A=N(A,A)$; $A\land B=N(N(A,B),N(A,B))$; $A\lor B=N(N(A,A),N(B,B))$.

**Keep:** The majority form, the gate counts, and the fact that NAND alone can build the other gates.
<!-- plan:end -->
