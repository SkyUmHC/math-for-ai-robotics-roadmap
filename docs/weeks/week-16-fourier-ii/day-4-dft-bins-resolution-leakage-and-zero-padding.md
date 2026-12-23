# Day 4: DFT Bins, Resolution, Leakage, and Zero-Padding

<!-- plan:start -->
**Watch:** W16V6 (about 17 min, example only). **Read:** W16R2 and W16R3. Practice: the leakage and zero-padding plots on the Smith pages in W16R3.

**Task.** (a) For $N=8$ samples at $f_s=8$ Hz give the bin spacing and the magnitudes $|X_k|$ of the unnormalised DFT of $\cos(2\pi\cdot2\,n/8)$. (b) A $2.5$ Hz cosine falls between bins: what happens to its spectrum, and what does zero-padding to $16$ points show? (c) A signal is rounded to steps of width $\Delta=0.1$ before sampling. Give the variance and standard deviation of the rounding error (Week 9). (d) How many samples at $f_s=8$ Hz give a bin spacing of $0.25$ Hz, and does zero-padding an $8$-sample record to that length improve the resolution?

**Check.** (a) Spacing $f_s/N=1$ Hz; the energy is in bins $2$ and $6$ with $|X_2|=|X_6|=N/2=4$ and all others $0$. (b) The energy leaks into neighbouring bins (magnitudes $1.19$, $2.80$, $2.40$, $1.00$ around the true location); padding to $16$ points halves the spacing to $0.5$ Hz and bin $5$ (2.5 Hz) reaches $4$, showing the peak without improving resolution. (c) $\Delta^2/12=0.000833$, so the standard deviation is $\approx0.0289$. (d) $N=f_s/0.25=32$ samples (a $4$ s record); zero-padding $8$ samples to $32$ gives the same bin spacing but only interpolates the spectrum, so the resolution is not improved.

**Keep:** The bin spacing formula, the leakage versus zero-padding distinction, and the noise variance $\Delta^2/12$.
<!-- plan:end -->
