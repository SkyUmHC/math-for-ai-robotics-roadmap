# Day 2: Modular Arithmetic

<!-- plan:start -->
**Watch:** W15V3, first hour. **Read:** W15R4 (sections 9.6-9.7); optional W15R5.

**Task.** (a) Compute $17\bmod5$ and $(-7)\bmod5$. (b) Find the inverse of $5$ modulo $13$ and check it. (c) Show that the 8-bit two's-complement pattern of $-45$ is $-45\bmod256$ and explain in one sentence why adding patterns and discarding the carry works. (d) Does $6$ have an inverse modulo $9$? Why or why not?

**Check.** (a) $2$ and $3$. (b) $5\cdot8=40=3\cdot13+1$, so the inverse is $8$. (c) $-45\bmod256=211=11010011_2$; two's-complement addition is addition modulo $2^8$. (d) No: $\gcd(6,9)=3\ne1$.

**Keep:** The four results and the sentence linking two's complement to arithmetic modulo $2^n$.
<!-- plan:end -->
