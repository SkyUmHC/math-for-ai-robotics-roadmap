# Day 6: Discrete Mathematics II Checkpoint

<!-- plan:start -->
Closed notes. No new video. Repair path: if (a) fails, redo Day 1; (b), Day 2; (c), Day 3; (d), Day 4 or 5; then retry a different problem of the same type.

**Task.** (a) Write $-20$ as an 8-bit two's-complement number. (b) Find $23\bmod7$ and the inverse of $3$ modulo $11$. (c) Show $A\lor(A\land B)=A$ with a truth table or the algebraic laws. (d) If $7$ is added to every entry of row $1$ of $C$, find the new minimum cost and say whether the optimal assignment changes.

**Check.** (a) $20=00010100$; invert $11101011$; add one $11101100$. (b) $2$; $3\cdot4=12=1\bmod11$, so the inverse is $4$. (c) Both sides are equal for all four input rows; algebraically $A\land(1\lor B)=A$. (d) Every assignment uses exactly one entry of row $1$, so every cost rises by $7$: the new minimum is $12$ and the optimal assignment does not change.

**Keep:** Corrected answers, with the failed step named.

---
<!-- plan:end -->
