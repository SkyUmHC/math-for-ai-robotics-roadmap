# Day 2: Shift, Stretch, and the Convolution Theorem

<!-- plan:start -->
**Watch:** W18V2. **Read:** W18R1 (sections 2.2 and 3.1). Practice: EE261 Problem Set 3.

**Task.** (a) Find the transform of $\Pi(t-1)$ and compare its magnitude with that of $\Pi(t)$. (b) Find the transform of $\Pi(t/2)$ and say where it first vanishes. (c) The convolution $\Pi*\Pi$ is the triangle $\Lambda(t)=\max(1-|t|,0)$. Use the convolution theorem to give its transform and check the value at $f=0$ against the area of $\Lambda$. (d) In one sentence, why does a long convolution become cheap when done with the FFT?

**Check.** (a) $e^{-2\pi if}\,\mathrm{sinc}f$, whose magnitude equals that of $\mathrm{sinc}f$: a shift changes only the phase. (b) $2\,\mathrm{sinc}(2f)$, first zero at $f=\tfrac12$: stretching in time compresses in frequency. (c) $\hat\Lambda(f)=\mathrm{sinc}^2f$ and $\hat\Lambda(0)=1$, the area of the triangle. (d) Convolution in time is multiplication in frequency, so two FFTs, a pointwise product, and an inverse FFT replace an $O(N^2)$ direct sum.

**Keep:** The three rules (shift gives phase, stretch inverts width, convolution gives product).
<!-- plan:end -->
