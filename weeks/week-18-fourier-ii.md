# Week 18. Fourier II

18 hours in six sessions. Load: heavy. Builds on: Week 17 (Fourier series, DFT, convolution), Week 9 (rounding-noise variance), Week 5 (the Gaussian integral and change of variables), Week 14 (divide and conquer, for the FFT).

## Why this week matters

**Why learn it.** The Fourier transform and the FFT are how audio, radio, and sensor data are analysed, and how large convolutions are made cheap. Sampling explains why digital signals can be trusted, and where they cannot.

**Where it is used.** Audio and sensor processing, fast convolution in sequence layers, and the error added when a signal is stored in a few bits.

## Overall purpose

Complete the Fourier toolkit. Students define the continuous Fourier transform with the kernel $e^{-2\pi ist}$, compute the transforms of a rectangle and a two-sided exponential, and use Parseval, the shift and stretch theorems, and the convolution theorem. They study sampling and aliasing, then the practical side of the DFT: bins, resolution, zero-padding, and leakage from windowing. The week ends with the FFT, which splits an $N$-point DFT into two $N/2$-point DFTs and turns an $O(N^2)$ computation into $O(N\log N)$. The Fourier transform is the one heavy subject of the roadmap.

**Scope and fit:** Stanford EE261 (Osgood) is the spine, as in Week 17. MIT 6.003 supplies the quantization demonstration; MIT 6.341 notes and Smith's pages supply windowing and leakage, for which no verified university video exists. Day 4 is mostly reading, so keep Lecture 22 on Day 5 uncut. Distribution theory, filter design, and hardware FFT design are outside this week.

## Connecting the mathematics to examples

- **Audio and sensors.** A sampled signal at rate $f_s$ cannot represent frequencies above $f_s/2$; a higher tone appears at a lower, aliased frequency (Day 3). The 6.003 quantization clip is the example for rounding noise.
- **Fast convolution for sequence layers.** Convolving a signal with a long kernel by multiplying FFTs is the speedup used by state-space layers; the S4 abstract does not mention it, so confirm in the paper body (Days 2 and 5).
- **Quantizing a sampled signal.** Rounding to a grid of width $\Delta$ adds noise with variance $\Delta^2/12$ (Week 9); the 6.003 clip is qualitative only (Day 4).
- **FFT cost.** $N=1024$ points cost about $N^2\approx10^6$ operations directly and about $\tfrac N2\log_2N=5120$ butterflies with the FFT. No verified source covers hardware FFTs; skip that or give a one-line verbal note.

## Resources

All pages inspected on 13 December 2026. EE261 pages show lecture durations; OCW pages show none, so MIT times are caption end times labelled "not a page runtime". "Content checked" means the transcript or text was read, not that a video was watched.

| ID | Resource and assigned portion | Role | Access and runtime | Verification |
|---|---|---|---|---|
| W18V1 | Stanford EE261 (Osgood), "Lecture 6: Correction To Heat Equation Discussion". [Page](https://see.stanford.edu/Course/EE261/138) | Core, Day 1 | Free. 48 min (page-displayed) | Content checked. Derives the transform from the Fourier series; definition, inversion, rectangle example |
| W18V2 | EE261 "Lecture 8: Effect On Fourier Transform Of Shifting A Signal". [Page](https://see.stanford.edu/Course/EE261/130) | Core, Day 2 | Free. 51 min (page-displayed) | Content checked. Shift, stretch, and convolution theorems |
| W18V3 | EE261 "Lecture 18: Review Of Sampling And Interpolation Results". [Page](https://see.stanford.edu/Course/EE261/126) | Core, Day 3 | Free. 51 min (page-displayed) | Content checked. Sampling rate, Nyquist rate, aliasing with a cosine. Lecture 17 (41 min, bandlimited interpolation) is optional and is the prerequisite for the sampling theorem |
| W18V4 | EE261 "Lecture 22: FFT Algorithm: Setup: DFT Matrix Notation". [Page](https://see.stanford.edu/Course/EE261/142) | Core, Day 5 | Free. 51 min (page-displayed) | Content checked. The even/odd split into two $N/2$ DFTs and $O(N^2)\to O(N\log N)$ |
| W18V6 | MIT 6.003, "Lecture 22: Sampling and Quantization", about 8:20 to 25:00. [OCW](https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/resources/lecture-22-sampling-and-quantization/), [YouTube](https://www.youtube.com/watch?v=bJvv5SckGeA) | Example, Day 4 (about 17 min) | Free. Caption ends 52:55 (not a page runtime) | Content checked. A qualitative demonstration (hiss in audio, fewer gray levels in images). It has no noise-power formula; Week 9 supplies it |
| W18V7 | MIT 6.003, "Lecture 21: Sampling". [OCW](https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/resources/lecture-21-sampling/), [YouTube](https://www.youtube.com/watch?v=1El4znkRH0g) | Optional, Day 3 | Free. Caption ends 52:19 (not a page runtime) | Content checked. Aliasing demonstration with $\cos(7\pi n/3)$ and $\cos(\pi n/3)$ at about 16:00; sampling theorem at about 32:00 |
| W18V8 | MIT 18.06 Lecture 26 (as W17V7), FFT part, about 32:41 to 47:47. [OCW](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/resources/lecture-26-complex-matrices-fast-fourier-transform/), [YouTube](https://www.youtube.com/watch?v=M0Sa8fLOajA) | Optional, Day 5 | Free. Caption ends 47:47 (not a page runtime) | Content checked. The $F_{2n}$ factorisation into two $F_n$ with an odd/even permutation. Uses the opposite sign convention |
| W18V9 | MIT 6.046J (Demaine), "Lecture 3: Divide & Conquer: FFT", about 30:00 to 70:00. [OCW](https://ocw.mit.edu/courses/6-046j-design-and-analysis-of-algorithms-spring-2015/resources/lecture-3-divide-conquer-fft/), [YouTube](https://www.youtube.com/watch?v=iTMn0Kt18tg) | Optional, Day 5 (the link to Week 14; too long to assign whole) | Free. Caption ends 1:20:49 (not a page runtime) | Content checked. Divide and conquer, recursion tree, roots of unity at about 50 to 60 min, polynomial multiplication |
| W18R1 | Osgood, *EE 261 Course Reader* (as W17R1). [PDF](https://see.stanford.edu/materials/lsoftaee261/book-fall-07.pdf). Day 1: section 2.1 (pp. 65-75; Parseval near p. 74). Day 2: 2.2 (pp. 75-94; shift near p. 86, stretch near p. 87) and 3.1 (pp. 95-98). Day 3: 5.5-5.6 (pp. 223-229) and 5.9 (pp. 236-246). Day 5: 6.10 (pp. 279-292) | Core, Days 1-5 | Free | Content checked. Interior page numbers are approximate; section starts follow the table of contents |
| W18R2 | MIT 6.341 (Oppenheim), "Lecture 17: Spectral Analysis with the DFT" (3 pp.). [PDF](https://ocw.mit.edu/courses/6-341-discrete-time-signal-processing-fall-2005/7a2c817eebc3562e82f73da7540d3cd1_lec17.pdf) | Core, Day 4 | Free | Content checked. Windowing as periodic convolution in frequency; leakage; main-lobe resolution; zero-padding samples the same spectrum more finely without improving resolution. Compressed, and refers to figures in a textbook not provided |
| W18R3 | Julius O. Smith III, *Mathematics of the DFT*: "FFT of a Not-So-Simple Sinusoid" [page](https://ccrma.stanford.edu/~jos/mdft/FFT_Not_So_Simple_Sinusoid.html), "Zero Padding Theorem" [page](https://ccrma.stanford.edu/~jos/mdft/Zero_Padding_Theorem_Spectral.html), and "Spectrum Analysis of a Sinusoid: Windowing, Zero-Padding, and FFT" [page](https://ccrma.stanford.edu/~jos/mdft/Spectrum_Analysis_Sinusoid_Windowing.html) | Clarification, Day 4 | Free | Content checked for the first two (page text read); the third is metadata checked. The first page shows a half-bin sinusoid with extensive leakage; the second shows zero-padding as ideal spectral interpolation |

## Alternative video sources (not YouTube)

Video lectures on other platforms that can replace or supplement the YouTube portions of the same days. Nothing in this table was watched. The YouTube portions above stay the main plan.

| ID | Platform, course and link | Days it can replace, and topic | Access | Verification |
|---|---|---|---|---|
| W18A1 | Stanford Engineering Everywhere, EE261 (Osgood). Same lectures as W18V1-V4; here as MP4 download. [Course](https://see.stanford.edu/Course/EE261) | Day 1: Lectures 6-7. Day 2: Lectures 8-9. Day 3: Lectures 18-19. Day 5: Lecture 22 (FFT). No windowing or leakage lecture; Parseval not named | Free; MP4 downloads. The lecture page's built-in player is a YouTube embed | Content checked (topic list; transcripts keyword-scanned) |
| W18A2 | Coursera (EPFL), "Digital Signal Processing 3: Analog vs Digital". [Course](https://www.coursera.org/learn/dsp3) | Day 3: sampling theorem, aliasing, bandpass sampling | Free to enroll; free audit not confirmed | Content checked (lesson list read). Not watched |
| W18A3 | Coursera (EPFL), "Digital Signal Processing 1: Basic Concepts and Algorithms". [Course](https://www.coursera.org/learn/dsp) | Day 4: interpreting a DFT plot, zero padding, short-time Fourier transform. Day 5: fast Fourier transform | Free to enroll; free audit not confirmed | Content checked (lesson list read). Not watched |
| W18A4 | Internet Archive, MIT RES.6-008 Digital Signal Processing, 1975. [Item](https://archive.org/details/MITRES.6-008) | Day 3: sampling and aliasing demonstrations. Day 4: DFT, circular convolution. Day 5: FFT lectures | Free (CC BY-NC-SA) | Content checked (lesson list read). Not watched |
| W18A5 | Internet Archive, MIT 6.003 Signals and Systems, Fall 2011 (mirror of MIT OCW videos). [Item](https://archive.org/details/MIT6.003F11) | Days 1-2: Lectures 16, 19, 8. Day 3: Lectures 21-22 (sampling) | Free (CC BY-NC-SA) | Content checked (lesson list read). Not watched |
| W18A6 | Coursera (KAIST, Park, MRI Fundamentals). [Course](https://www.coursera.org/learn/mri-fundamentals). Lectures: Module 3: "Lecture 3-1 Fourier Transform and MR images" (16 min), "Lecture 3-2 Properties of Fourier Transform" (8 min), "Lecture 3-3 Basic Signal Functions" (14 min), "Lecture 3-4 Sampling" (11 min), "Lecture 3-5 Nyquist Sampling Theorem" (13 min). | Days 1-3: Fourier transform and its properties, sampling (MRI framing; the page does not say continuous-time) | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |
| W18A7 | Coursera (Columbia, Nayar, Camera and Imaging). [Course](https://www.coursera.org/learn/cameraandimaging). Lectures: "6.2 Fourier Transform" (17 min), "6.3 Convolution Theorem" (8 min), "6.4 Image Filtering in Frequency Domain" (14 min), "6.5 Deconvolution" (12 min), "6.6 Sampling Theory and Aliasing" (13 min). | Day 1: Fourier transform. Day 2: convolution theorem. Day 3: sampling and aliasing (2D image framing) | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |
| W18A8 | Coursera (Caltech, Jensen, Getting started in cryo-EM). [Course](https://www.coursera.org/learn/cryo-em). Lectures: Module 3: "1-D Sine Waves and their Sums" (33 min), "1-D Reciprocal Space" (20 min), "2-D Transforms and Filters" (33 min), "Convolution and Cross-Correlation" (15 min). | Days 1-2: Fourier transform intuition and convolution (microscopy framing) | Free: the page says all features are free; no certificate | Content checked (lecture titles and durations from the course page). Not watched |
| W18A9 | Coursera (Universitat Pompeu Fabra and Stanford Online, Audio Signal Processing for Music Applications). [Course](https://www.coursera.org/learn/audio-signal-processing). Lectures: Module 3: "Fourier properties 1" (14 min), "Fourier properties 2" (13 min), "Fourier properties" (23 min); Module 4: "Windows" (17 min), "STFT 1" (18 min), "STFT 2" (16 min). | Day 2: Fourier properties (discrete transform). Day 4: windows and the short-time transform (the page does not name leakage) | Free: the page says all features are free; no certificate | Content checked (lecture titles and durations from the course page). Not watched |
| W18A10 | Coursera (EPFL, Prandoni and Vetterli, Digital Signal Processing 2: Filtering). [Course](https://www.coursera.org/learn/dsp2). Lectures: "2.1.4.a The convolution theorem" (7 min), "2.1.4.b Examples of frequency response" (14 min), "2.2.1.b The window method" (11 min). | Day 2: convolution theorem. Day 4: window method (filter-design windowing, not spectral leakage) | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |
| W18A11 | Coursera (Vanderbilt, Noble, Introduction to Data, Signal, and Image Analysis with MATLAB). [Course](https://www.coursera.org/learn/matlab-image-processing). Lectures: Module 3: "Sampling and Aliasing" (20 min), "Signal Frequency Analysis" (91 min). | Day 3: sampling and aliasing (MATLAB course; one video is 91 minutes) | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |
| W18A12 | Coursera (University of Colorado Boulder, Dynamic Programming, Greedy Algorithms). [Course](https://www.coursera.org/learn/dynamic-programming-greedy-algorithms). Lectures: Module 1: "FFT Part 1: Introduction and Complex Numbers" (48 min), "FFT Part 2: Definition and Interpretation of Discrete Fourier Transforms" (35 min), "FFT Part 3: Divide and Conquer Algorithm for FFT" (22 min), "Application # 1: Fast Polynomial Multiplication using FFT" (9 min), "Application # 2: Data Analysis using FFT" (18 min). | Day 5: the FFT (about 130 minutes; advanced; algorithm and complexity oriented) | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |

**Solved practice.** Stanford EE261 Problem Set 3 on shift, stretch, and convolution ([questions](https://see.stanford.edu/materials/lsoftaee261/PS-3-2007.pdf), [solutions](https://see.stanford.edu/materials/lsoftaee261/PS-3-2007-Solutions.pdf)) and Problem Set 6 on the Nyquist rate and sampling ([questions](https://see.stanford.edu/materials/lsoftaee261/PS-6-2007.pdf), [solutions](https://see.stanford.edu/materials/lsoftaee261/PS-6-2007-Solutions.pdf)); content checked at the heading level. Problem Set 7 as in Week 17 ([questions](https://see.stanford.edu/materials/lsoftaee261/PS-7-2007.pdf), [solutions](https://see.stanford.edu/materials/lsoftaee261/PS-7-2007-Solutions.pdf)). The EE261 practice midterm, midterm, and final with solutions are listed on the [EE261 page](https://see.stanford.edu/Course/EE261). MIT 18.06SC session 3.2 (the $F_4$ factorisation) as in Week 17. MIT 6.003 HW11 and HW12 (due at Lectures 21 and 22, sampling and quantization) have solutions on its assignments page; the mapping is inferred from the calendar and I did not open the sets.

**Known gaps.** No university video covers windowing, leakage, or zero-padding: the best available are the 6.341 Lecture 17 notes and Smith's pages (the 6.341 course had no verified video). Parseval and the derivative theorem are covered in reading rather than in the assigned lectures. The 6.003 quantization clip is qualitative only. No verified source covers the FFT in hardware. Interior Osgood page numbers are approximate. Day 4 is reading-heavy, with one short video.

## Week 18. Daily study: Days 1-3

### Day 1 The Fourier Transform and Parseval

**Watch:** W18V1. **Read:** W18R1 (section 2.1). Practice: EE261 Problem Set 3, first problems.

**Task.** Use $F(f)=\int_{-\infty}^{\infty}x(t)e^{-2\pi ift}dt$. (a) For the rectangle $\Pi(t)=1$ on $|t|<\tfrac12$ find $F(f)$, say where it first vanishes, and give $F(0)$. (b) Use Parseval, $\int|x|^2dt=\int|F|^2df$, to state $\int\mathrm{sinc}^2(f)\,df$. (c) For $x(t)=e^{-2|t|}$ the transform is $F(f)=\frac{4}{4+4\pi^2f^2}$. Find $F(0)$ and $F(0.25)$ and relate $F(0)$ to the area under $x$.

**Check.** (a) $F(f)=\frac{\sin\pi f}{\pi f}=\mathrm{sinc}f$; it first vanishes at $f=1$; $F(0)=1$, the area of the rectangle. (b) $\int|\Pi|^2dt=1$, so $\int\mathrm{sinc}^2f\,df=1$ (numerically $1.000$). (c) $F(0)=1$, which equals $\int e^{-2|t|}dt=1$; $F(0.25)=\frac{4}{4+4\pi^2(0.0625)}\approx0.6185$ (a numerical integral gives the same).

**Keep:** The definition with kernel $e^{-2\pi ift}$, the pair $\Pi\leftrightarrow\mathrm{sinc}$, and "$F(0)$ is the area".

### Day 2 Shift, Stretch, and the Convolution Theorem

**Watch:** W18V2. **Read:** W18R1 (sections 2.2 and 3.1). Practice: EE261 Problem Set 3.

**Task.** (a) Find the transform of $\Pi(t-1)$ and compare its magnitude with that of $\Pi(t)$. (b) Find the transform of $\Pi(t/2)$ and say where it first vanishes. (c) The convolution $\Pi*\Pi$ is the triangle $\Lambda(t)=\max(1-|t|,0)$. Use the convolution theorem to give its transform and check the value at $f=0$ against the area of $\Lambda$. (d) In one sentence, why does a long convolution become cheap when done with the FFT?

**Check.** (a) $e^{-2\pi if}\,\mathrm{sinc}f$, whose magnitude equals that of $\mathrm{sinc}f$: a shift changes only the phase. (b) $2\,\mathrm{sinc}(2f)$, first zero at $f=\tfrac12$: stretching in time compresses in frequency. (c) $\hat\Lambda(f)=\mathrm{sinc}^2f$ and $\hat\Lambda(0)=1$, the area of the triangle. (d) Convolution in time is multiplication in frequency, so two FFTs, a pointwise product, and an inverse FFT replace an $O(N^2)$ direct sum.

**Keep:** The three rules (shift gives phase, stretch inverts width, convolution gives product).

### Day 3 Sampling and Aliasing

**Watch:** W18V3 (optional W18V7). **Read:** W18R1 (sections 5.5-5.6 and 5.9). Practice: EE261 Problem Set 6.

**Task.** (a) A cosine of frequency $7$ Hz is sampled at $f_s=10$ Hz. At what frequency does the sampled sequence appear, and show that the samples of the two cosines agree. (b) A $4$ kHz tone is sampled at $6$ kHz. What frequency appears? (c) State the condition on $f_s$ for a signal with highest frequency $B$ to be recoverable. (d) Why can a tone above $f_s/2$ not be distinguished from a lower one?

**Check.** (a) $|7-10|=3$ Hz; $\cos(2\pi\cdot7n/10)=\cos(2\pi\cdot3n/10)$ for every integer $n$ (verified numerically for $n=0,\dots,9$). (b) $|4-6|=2$ kHz. (c) $f_s>2B$. (d) Sampling sees only the values at the sample instants, and two frequencies differing by a multiple of $f_s$ give identical values there.

**Keep:** The aliasing rule "frequency folds to $|f-kf_s|$" and the Nyquist condition.

## Week 18. Daily study: Days 4-6

### Day 4 DFT Bins, Resolution, Leakage, and Zero-Padding

**Watch:** W18V6 (about 17 min, example only). **Read:** W18R2 and W18R3. Practice: the leakage and zero-padding plots on the Smith pages in W18R3.

**Task.** (a) For $N=8$ samples at $f_s=8$ Hz give the bin spacing and the magnitudes $|X_k|$ of the unnormalised DFT of $\cos(2\pi\cdot2\,n/8)$. (b) A $2.5$ Hz cosine falls between bins: what happens to its spectrum, and what does zero-padding to $16$ points show? (c) A signal is rounded to steps of width $\Delta=0.1$ before sampling. Give the variance and standard deviation of the rounding error (Week 9). (d) How many samples at $f_s=8$ Hz give a bin spacing of $0.25$ Hz, and does zero-padding an $8$-sample record to that length improve the resolution?

**Check.** (a) Spacing $f_s/N=1$ Hz; the energy is in bins $2$ and $6$ with $|X_2|=|X_6|=N/2=4$ and all others $0$. (b) The energy leaks into neighbouring bins (magnitudes $1.19$, $2.80$, $2.40$, $1.00$ around the true location); padding to $16$ points halves the spacing to $0.5$ Hz and bin $5$ (2.5 Hz) reaches $4$, showing the peak without improving resolution. (c) $\Delta^2/12=0.000833$, so the standard deviation is $\approx0.0289$. (d) $N=f_s/0.25=32$ samples (a $4$ s record); zero-padding $8$ samples to $32$ gives the same bin spacing but only interpolates the spectrum, so the resolution is not improved.

**Keep:** The bin spacing formula, the leakage versus zero-padding distinction, and the noise variance $\Delta^2/12$.

### Day 5 The Fast Fourier Transform

**Watch:** W18V4. **Read:** W18R1 (section 6.10). Practice: EE261 Problem Set 7 (upsampling and downsampling), or the 18.06SC session 3.2 $F_4$ factorisation.

**Task.** (a) For $x=(1,2,3,4)$ split into even-indexed $(1,3)$ and odd-indexed $(2,4)$ samples, compute the two $2$-point DFTs. (b) Combine them using $X_k=E_k+W^kO_k$ and $X_{k+2}=E_k-W^kO_k$ with $W=e^{-2\pi i/4}=-i$. (c) How many multiplications does the direct DFT need for $N=1024$, and how many butterflies does the FFT use? (d) Explain the recursion that gives $N\log N$.

**Check.** (a) $E=(4,-2)$ and $O=(6,-2)$. (b) $X=(10,\,-2+2i,\,-2,\,-2-2i)$, matching a library FFT. (c) $N^2=1{,}048{,}576$ against $\tfrac N2\log_2N=5120$, a ratio of $204.8$. (d) Each size-$N$ transform splits into two size-$N/2$ transforms plus $N/2$ butterflies, and the recursion has $\log_2N$ levels each costing about $N/2$ butterflies.

**Keep:** The even/odd recurrence and the cost count.

### Day 6 Fourier II Checkpoint

Closed notes. No new video. Repair path: if (a) fails, redo Days 1 and 2; (b), Day 3; (c), Day 4; (d), Day 5; then retry a different problem of the same type.

**Task.** (a) The transform of $e^{-|t|}$ is $\frac{2}{1+4\pi^2f^2}$. Find its value at $f=0$ and at $f=0.25$. (b) A $9$ Hz tone is sampled at $12$ Hz: which frequency appears? (c) For $N=16$ samples at $16$ Hz give the bin spacing. (d) Compare $N^2$ with $\tfrac N2\log_2N$ for $N=8$.

**Check.** (a) $2$ and $\frac{2}{1+\pi^2/4}\approx0.5768$. (b) $|9-12|=3$ Hz. (c) $1$ Hz. (d) $64$ against $12$, a ratio of about $5.3$.

**Keep:** Corrected answers, with the failed step named.
