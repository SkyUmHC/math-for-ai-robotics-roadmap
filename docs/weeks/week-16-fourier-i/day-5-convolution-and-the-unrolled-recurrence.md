# Day 5: Convolution and the Unrolled Recurrence

<!-- plan:start -->
**Watch:** W16V5 (0:00 to about 40:00) and W16V6 (0:00 to about 20:00). **Read:** W16R1 (sections 3.1-3.3). Practice: EE261 Problem Set 7, problem 2, if time allows.

**Task.** (a) Compute the discrete convolution of $x=(1,2,3)$ and $h=(1,-1)$. (b) For $y[n]=0.5\,y[n-1]+x[n]$ with $y[-1]=0$, find the unit-sample response $h[n]$, write $y[n]$ as a sum over $k$ of $x[n-k]$, and compute $y$ for $x=(1,1,1)$. (c) Show that the circular convolution of $x=(1,2,0,0)$ and $h=(1,1,0,0)$ is $(1,3,2,0)$ and that the unnormalised DFT of the result equals the product of the unnormalised DFTs. (d) With the normalised DFT, what factor appears in the corresponding statement?

**Check.** (a) $(1,1,1,-3)$. (b) $h[n]=0.5^n$ and $y[n]=\sum_{k\ge0}0.5^kx[n-k]$; $y=(1,1.5,1.75)$. (c) Direct computation gives $(1,3,2,0)$ and the product relation holds (checked numerically). (d) With $F=\frac1{\sqrt N}\times$(unnormalised DFT), $F(x\circledast h)=\sqrt N\,(Fx)\cdot(Fh)$.

**Keep:** The unrolled sum in (b), the unit-sample response $0.5^n$ (from Week 7), and the statement "convolution in time is multiplication in frequency".
<!-- plan:end -->
