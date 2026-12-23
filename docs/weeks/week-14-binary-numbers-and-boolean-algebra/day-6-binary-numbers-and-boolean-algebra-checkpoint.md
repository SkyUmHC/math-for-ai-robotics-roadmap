# Day 6: Binary Numbers and Boolean Algebra Checkpoint

<!-- plan:start -->
Closed notes. No new video. Repair path: if (a) fails, redo Day 2; (b), Day 1; (c), Day 3; (d), Day 5; then retry a different problem of the same type.

**Task.** (a) Write $-20$ as an 8-bit two's-complement number. (b) Convert $11010110_2$ to an unsigned decimal number and to hexadecimal. (c) Show $A\lor(A\land B)=A$ with a truth table or the algebraic laws. (d) Add $0101_2$ and $0100_2$ with a four-bit adder, and say whether it overflows as two's complement.

**Check.** (a) $20=00010100$; invert $11101011$; add one $11101100$. (b) $214$ and $\mathrm{D6}_{16}$. (c) Both sides are equal for all four input rows; algebraically $A\land(1\lor B)=A$. (d) The result is $1001_2$, which as two's complement is $-7$; $5+4=9$ is above $7$, so it overflows.

**Keep:** Corrected answers, with the failed step named.

---
<!-- plan:end -->
