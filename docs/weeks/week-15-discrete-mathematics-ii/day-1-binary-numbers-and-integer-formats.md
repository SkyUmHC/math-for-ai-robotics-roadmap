# Day 1: Binary Numbers and Integer Formats

<!-- plan:start -->
**Watch:** W15V1. **Read:** W15R1 and W15R2; Nand2Tetris section 2.1 in W15R3.

**Task.** (a) Convert $45$ to binary and $10110_2$ to decimal. (b) Give the range of an 8-bit two's-complement integer and the 8-bit representation of $-45$ by inverting the bits of $45$ and adding one. (c) Add $100$ and $50$ as 8-bit two's-complement numbers. What value results and why? (d) Quantize $w=(0.623,-0.468,0.0149)$ with scale $s=0.01$ by $q=\mathrm{round}(w/s)$ into 8-bit integers, dequantize, and compare each error with $s/2$.

**Check.** (a) $45=101101_2$ and $10110_2=22$. (b) $-128$ to $127$. $45=00101101$; inverting gives $11010010$; adding one gives $11010011$, which is $211-256=-45$. (c) $150$ does not fit; the result wraps to $150-256=-106$: overflow. (d) $q=(62,-47,1)$, dequantized $(0.62,-0.47,0.01)$, errors $0.003$, $0.002$, $0.0049$, all at most $0.005=s/2$.

**Keep:** The conversions, the range, the overflow case, and the rule "rounding error is at most half the scale".
<!-- plan:end -->
