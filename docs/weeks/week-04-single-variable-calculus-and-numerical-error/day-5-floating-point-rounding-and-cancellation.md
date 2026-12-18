# Day 5: Floating Point, Rounding, and Cancellation

<!-- plan:start -->
**Watch:** W04V8 (first 40 to 45 minutes). **Read:** W04R5 and W04R6. Practice: run each check in the Solved practice paragraph in any language.

**Task.** (a) In double precision there are $52$ stored fraction bits. State the spacing $\epsilon$ above $1$ and the unit roundoff $u$. (b) Compute $1-3(4/3-1)$ in double precision and explain why it is not $0$. (c) Compute $\sqrt{1+x^2}-1$ for $x=10^{-8}$ in double precision and compare with the exact value to first order, $x^2/2$. (d) For the forward difference $(e^{1+h}-e^1)/h$ the error at $h=10^{-4}$, $10^{-8}$, $10^{-12}$ is about $1.4\times10^{-4}$, $6.6\times10^{-9}$, and $4.3\times10^{-4}$. Explain the pattern. (e) At what $x$ does $e^x$ overflow in double precision?

**Check.** (a) $\epsilon=2^{-52}\approx2.2\times10^{-16}$ and $u=2^{-53}\approx1.1\times10^{-16}$. (b) The result is $2.22\times10^{-16}$; $4/3$ has no finite binary expansion, so the stored value is slightly off and the subtraction exposes it. (c) The computer returns $0$ (because $1+10^{-16}$ rounds to $1$), while the true value is $5\times10^{-17}$: this is cancellation. (d) At large $h$ the truncation error (about $h$) dominates; at tiny $h$ the rounding error divided by $h$ dominates; the minimum is near $h\approx\sqrt\epsilon\approx10^{-8}$. (e) $e^{709}\approx8.2\times10^{307}$ is the largest value; $e^{710}$ becomes `inf`.

**Keep:** The two error sources in (d), the cancellation example in (c), and the overflow threshold $710$.
<!-- plan:end -->
