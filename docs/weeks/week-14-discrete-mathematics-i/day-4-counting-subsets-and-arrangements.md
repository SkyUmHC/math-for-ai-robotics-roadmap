# Day 4: Counting Subsets and Arrangements

<!-- plan:start -->
**Watch:** W14V5 (optional W14V6 first). **Read:** W14R1, sections 15.4-15.6.

**Task.** (a) A router picks $2$ of $8$ experts. How many unordered choices exist, and how many ordered ones? (b) How many distinct arrangements does the word BOOKKEEPER have? (c) A model has $32$ layers and hidden size $4096$. Storing keys and values for $1000$ tokens at $2$ bytes per number takes $2\cdot32\cdot1000\cdot4096\cdot2$ bytes. Compute it in bytes and gigabytes. (d) Why is the number of ways to keep $100$ of $1000$ cache entries not a number you would list?

**Check.** (a) $\binom82=28$ unordered, $8\cdot7=56$ ordered. (b) $\frac{10!}{2!\,2!\,3!}=151200$ (B once, O twice, K twice, E three times, P once, R once). (c) $524{,}288{,}000$ bytes, about $0.52$ GB (decimal), about $0.49$ GiB. (d) $\binom{1000}{100}$ is astronomically large; the useful question is which entries to keep, not how many ways exist.

**Keep:** The three counts and the factor structure of the memory formula.
<!-- plan:end -->
