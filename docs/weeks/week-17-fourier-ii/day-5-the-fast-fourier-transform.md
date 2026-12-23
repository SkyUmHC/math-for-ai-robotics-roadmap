# Day 5: The Fast Fourier Transform

<!-- plan:start -->
**Watch:** W17V4. **Read:** W17R1 (section 6.10). Practice: EE261 Problem Set 7 (upsampling and downsampling), or the 18.06SC session 3.2 $F_4$ factorisation.

**Before the FFT.** $O(g(N))$ means that the operation count is at most a constant times $g(N)$ for all large $N$. *Divide and conquer* solves a problem by splitting it into smaller problems of the same kind and combining their answers. Doubling $N$ multiplies an $N^2$ count by $4$, but an $N\log_2N$ count by only a little more than $2$.

**Task.** (a) For $x=(1,2,3,4)$ split into even-indexed $(1,3)$ and odd-indexed $(2,4)$ samples, compute the two $2$-point DFTs. (b) Combine them using $X_k=E_k+W^kO_k$ and $X_{k+2}=E_k-W^kO_k$ with $W=e^{-2\pi i/4}=-i$. (c) How many multiplications does the direct DFT need for $N=1024$, and how many butterflies does the FFT use? (d) Explain the recursion that gives $N\log N$.

**Check.** (a) $E=(4,-2)$ and $O=(6,-2)$. (b) $X=(10,\,-2+2i,\,-2,\,-2-2i)$, matching a library FFT. (c) $N^2=1{,}048{,}576$ against $\tfrac N2\log_2N=5120$, a ratio of $204.8$. (d) Each size-$N$ transform splits into two size-$N/2$ transforms plus $N/2$ butterflies, and the recursion has $\log_2N$ levels each costing about $N/2$ butterflies.

**Keep:** The even/odd recurrence and the cost count.
<!-- plan:end -->
