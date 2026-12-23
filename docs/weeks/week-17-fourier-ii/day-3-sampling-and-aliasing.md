# Day 3: Sampling and Aliasing

<!-- plan:start -->
**Watch:** W17V3 (optional W17V7). **Read:** W17R1 (sections 5.5-5.6 and 5.9). Practice: EE261 Problem Set 6.

**Task.** (a) A cosine of frequency $7$ Hz is sampled at $f_s=10$ Hz. At what frequency does the sampled sequence appear, and show that the samples of the two cosines agree. (b) A $4$ kHz tone is sampled at $6$ kHz. What frequency appears? (c) State the condition on $f_s$ for a signal with highest frequency $B$ to be recoverable. (d) Why can a tone above $f_s/2$ not be distinguished from a lower one?

**Check.** (a) $|7-10|=3$ Hz; $\cos(2\pi\cdot7n/10)=\cos(2\pi\cdot3n/10)$ for every integer $n$ (verified numerically for $n=0,\dots,9$). (b) $|4-6|=2$ kHz. (c) $f_s>2B$. (d) Sampling sees only the values at the sample instants, and two frequencies differing by a multiple of $f_s$ give identical values there.

**Keep:** The aliasing rule "frequency folds to $|f-kf_s|$" and the Nyquist condition.
<!-- plan:end -->
