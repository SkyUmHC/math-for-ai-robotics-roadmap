# Day 2: Two's Complement and Overflow

<!-- plan:start -->
**Watch:** W13V2. **Read:** W13R2; section 2.1 in W13R3.

**Task.** (a) Give the range of an 8-bit two's-complement integer and the 8-bit representation of $-45$ by inverting the bits of $45$ and adding one. (b) Add $100$ and $50$ as 8-bit two's-complement numbers. What value results and why? (c) Show that the pattern of $-45$ is the remainder of $-45$ after division by $256$, and say in one sentence why adding patterns and discarding the carry works. (d) Quantize $w=(0.623,-0.468,0.0149)$ with scale $s=0.01$ by $q=\mathrm{round}(w/s)$ into 8-bit integers, dequantize, and compare each error with $s/2$.

**Check.** (a) $-128$ to $127$. $45=00101101$; inverting gives $11010010$; adding one gives $11010011$, which is $211-256=-45$. (b) $150$ does not fit; the result wraps to $150-256=-106$: overflow. (c) $-45=-1\cdot256+211$, so the remainder is $211=11010011_2$; two's-complement addition is addition that keeps only the remainder after division by $2^8$. (d) $q=(62,-47,1)$, dequantized $(0.62,-0.47,0.01)$, errors $0.003$, $0.002$, $0.0049$, all at most $0.005=s/2$.

**Keep:** The range $-2^{n-1}$ to $2^{n-1}-1$, the overflow case, and the rule "rounding error is at most half the scale".
<!-- plan:end -->
