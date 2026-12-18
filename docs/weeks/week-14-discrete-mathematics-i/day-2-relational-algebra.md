# Day 2: Relational Algebra

<!-- plan:start -->
**Watch:** W14V2 and W14V3. **Read:** W14R2 (all sections and the practice questions); optional W14R3.

**Task.** Let $E(\text{id},\text{name},\text{dept})=\{(1,\text{Ann},D1),(2,\text{Bob},D2),(3,\text{Cy},D1),(4,\text{Di},D3)\}$ and $D(\text{dept},\text{city})=\{(D1,\text{Paris}),(D2,\text{Rome}),(D4,\text{Oslo})\}$. (a) How many rows does the Cartesian product $E\times D$ have? (b) Compute the natural join on $\text{dept}$. (c) Compute $\sigma_{\text{city}=\text{Paris}}$ of the join and $\pi_{\text{city}}$ of the join under set semantics. (d) Show that selecting on the city before the join gives the same result, and say which order handles fewer rows.

**Check.** (a) $4\times3=12$. (b) Three rows: Ann-Paris, Bob-Rome, Cy-Paris (Di has no matching department; D4 has no employee). (c) Selection gives Ann and Cy; projection gives $\{\text{Paris},\text{Rome}\}$, two rows, because duplicates collapse. (d) Selecting $D$ first leaves one department row before the join; the result is the same.

**Keep:** The product size, the join, and one sentence on why the order of operations changes the cost but not the answer.
<!-- plan:end -->
