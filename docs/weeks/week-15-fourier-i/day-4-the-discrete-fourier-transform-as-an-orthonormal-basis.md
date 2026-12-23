# Day 4: The Discrete Fourier Transform as an Orthonormal Basis

<!-- plan:start -->
**Watch:** W15V4 (optional W15V7, mind the sign). **Read:** W15R3 and W15R1 (sections 6.2 and 6.7). Practice: EE261 Problem Set 7, problem 1.

**Task.** For $N=4$ let $F_{jk}=\frac1{\sqrt N}e^{-2\pi ijk/N}$. (a) Compute $Fx$ for $x=(1,0,0,0)$, $x=(1,1,1,1)$, and $x=(1,0,-1,0)$. (b) Check that $\|x\|^2=\|Fx\|^2$ in each case. (c) State the inverse transform. (d) Without the $1/\sqrt N$, the forward DFT is $X_k=\sum x_ne^{-2\pi ikn/N}$. What scaling must the inverse have?

**Check.** (a) $(\tfrac12,\tfrac12,\tfrac12,\tfrac12)$; $(2,0,0,0)$; $(0,1,0,1)$. (b) $1=1$; $4=4$; $2=2$. (c) $x=F^{H}X$, that is $x_n=\frac1{\sqrt N}\sum_kX_ke^{+2\pi ikn/N}$, and $F^HF=I$ (verified numerically for $N=4$). (d) The inverse carries a factor $1/N$.

**Keep:** The normalised DFT as an orthonormal change of basis and the note "Osgood and Strang differ in scaling and sign".
<!-- plan:end -->
