# Day 5: Counting Operations and Big-O

<!-- plan:start -->
**Watch:** W14V7, from the Big-O part. **Read:** W14R1, section 14.7.

**Task.** (a) Count the multiplications in a matrix-vector product with an $m\times n$ matrix, and in a product of an $m\times n$ with an $n\times p$ matrix. (b) Show that $3n^2+5n+2$ is $\Theta(n^2)$ by exhibiting constants. (c) Compare $N^2$ and $N\log_2N$ for $N=1024$. (d) How many multiplications does computing $A^k$ by repeated multiplication of $n\times n$ matrices take, in terms of $k$ and $n$?

**Check.** (a) $mn$ and $mnp$. (b) For $n\ge1$: $3n^2\le3n^2+5n+2\le10n^2$, so the constants are $3$ and $10$. (c) $N^2=1{,}048{,}576$ and $N\log_2N=10{,}240$, a ratio of about $102$. (d) $(k-1)n^3$ multiplications, so the cost is $O(kn^3)$. Week 18 uses the $N^2$ against $N\log_2N$ comparison for the DFT and FFT.

**Keep:** The four counts and the sentence "Big-O ignores constants and lower-order terms, so it compares growth, not speed".
<!-- plan:end -->
