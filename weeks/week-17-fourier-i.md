# Week 17. Fourier I

18 hours in six sessions. Load: heavy. Builds on: Week 1 (complex exponentials, geometric sums), Week 3 (orthonormal bases, projection), Week 7 (difference equations), Week 16 (rotation as $e^{i\theta}$).

## Why this week matters

**Why learn it.** A signal can be written as a sum of waves, and this is linear algebra that students already know: a change of basis. It is the key to filtering and to fast sequence models.

**Where it is used.** Filtering a noisy signal, position features in a transformer, and long convolution layers.

## Overall purpose

Make Fourier analysis a piece of linear algebra the students already know. A periodic function is expanded in the complex exponentials $e^{2\pi ikt}$, which form an orthonormal family under the inner product $\langle f,g\rangle=\int_0^1f\bar g\,dt$, so each Fourier coefficient is a projection and Parseval's identity is the Pythagorean theorem. The week then studies convergence (and the Gibbs overshoot at a jump), and passes to the discrete Fourier transform, which with the scaling $1/\sqrt N$ is an orthonormal basis change of $\mathbb C^N$, a pure rotation as Week 16 describes. The week ends with convolution: the output of a linear time-invariant system is the input convolved with the unit-sample response, which is how an unrolled recurrence $y[n]=ay[n-1]+bx[n]$ becomes a sum. Week 18 builds the continuous transform and the FFT on these foundations.

**Scope and fit:** Stanford EE261 (Osgood, 2007 recordings) is the spine because its conventions match the roadmap: continuous kernel $e^{-2\pi ist}$ with frequency in hertz, and a DFT with negative forward exponent. MIT 6.003 supplies convolution. Convergence theory beyond the three cases in Lecture 3, distribution theory for the delta function, and the Fourier transform on the real line (Week 18) are outside this week. Day 5 asks for one derivation (the unrolled recurrence) that no source shows explicitly.

**Convention warnings.** Strang's Fourier matrix in 18.06 Lecture 26 uses a positive exponent $e^{+2\pi i/n}$, the opposite of the roadmap. Osgood's DFT is orthogonal but not orthonormal: its vectors have length $\sqrt N$. The roadmap's normalised DFT, $X_k=\frac1{\sqrt N}\sum_nx_ne^{-2\pi ikn/N}$ with inverse $x_n=\frac1{\sqrt N}\sum_kX_ke^{+2\pi ikn/N}$, comes from Smith's "Normalized DFT". With the unnormalised convention, the forward transform has no factor and the inverse has $1/N$.

## Connecting the mathematics to examples

- **Sinusoidal position features.** Each coordinate pair of a sinusoidal positional encoding is a sine and cosine of a different frequency, an application of a Fourier basis (Day 1). The cited paper's section on this was not reviewed.
- **Long convolution kernels.** A state-space sequence layer can be computed as a convolution of the input with a long kernel, which an FFT makes fast (Day 5). The cited paper's abstract does not mention convolution, so confirm the view in its body.
- **Filtering.** Removing the high-frequency components of a signal is a projection onto a subspace of the Fourier basis; EE261 Lecture 9 (in Week 18's optional list) shows a filtering example.

## Resources

All pages inspected on 13 December 2026. The EE261 pages show lecture durations (41 to 57 minutes); OCW pages show none, so MIT times are caption end times labelled "not a page runtime". "Content checked" means the transcript or text was read, not that a video was watched.

| ID | Resource and assigned portion | Role | Access and runtime | Verification |
|---|---|---|---|---|
| W17V1 | Stanford EE261 (Osgood), "Lecture 2: Periodicity; How Sine And Cosine Can Be Used To Model More Complex Functions". [Page](https://see.stanford.edu/Course/EE261/119) | Core, Day 1 | Free. 53 min (page-displayed) | Content checked (transcript keyword hits and the page topic list). Series with complex exponential notation |
| W17V2 | EE261 "Lecture 4: Wrapping Up Fourier Series; Making Sense Of Infinite Sums And Convergence". [Page](https://see.stanford.edu/Course/EE261/122) | Core, Day 2 | Free. 52 min (page-displayed) | Content checked. Inner product, norm, Pythagoras, coefficients as projections |
| W17V3 | EE261 "Lecture 3: Summary Of Previous Lecture..." [Page](https://see.stanford.edu/Course/EE261/141) | Core, Day 3 | Free. 51 min (page-displayed) | Content checked. Convergence cases. No "Gibbs" appears in any transcript, so Gibbs comes from reading |
| W17V4 | EE261 "Lecture 20: Review: Definition Of The DFT". [Page](https://see.stanford.edu/Course/EE261/121) | Core, Day 4 | Free. 53 min (page-displayed) | Content checked. The vectors are orthogonal but not orthonormal, with length $\sqrt N$ |
| W17V5 | MIT 6.003 (Freeman), "Lecture 8: Convolution", 0:00 to about 40:00. [OCW](https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/resources/lecture-8-convolution/), [YouTube](https://www.youtube.com/watch?v=w1Z2FX8rQc0) | Core, Day 5 | Free. Caption ends 53:37 (not a page runtime) | Content checked (caption text read in 5-minute blocks). Discrete convolution by superposition and flip-shift-multiply; the unit impulse as a limit at about 30 to 40 min |
| W17V6 | MIT 6.003, "Lecture 3: Feedback, Poles, and Fundamental Modes", 0:00 to about 20:00. [OCW page](https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/resources/lecture-3-feedback-poles-and-fundamental-modes/); use the OCW embed, since a YouTube address I found for it is not this lecture | Clarification, Day 5 | Free. Caption ends 51:16 (not a page runtime) | Content checked. A feedback loop gives a geometric unit-sample response with pole $p_0$ |
| W17V7 | MIT 18.06, "Lecture 26: Complex matrices; fast Fourier transform", about 15:40 to 32:30. [OCW](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/resources/lecture-26-complex-matrices-fast-fourier-transform/), [YouTube](https://www.youtube.com/watch?v=M0Sa8fLOajA) | Optional, Day 4 (mind the sign convention) | Free. Caption ends 47:47 (not a page runtime) | Content checked. Unitary matrix at 15:43, Fourier matrix at 17:11, orthogonal columns at about 27:41. Uses $e^{+2\pi i/n}$ |
| W17V8 | 3Blue1Brown, "But what is the Fourier Transform? A visual introduction". [Page](https://www.3blue1brown.com/lessons/fourier-transforms), [YouTube](https://www.youtube.com/watch?v=spUNpyF58BY) | Optional, any day | Free. Runtime not verified (third-party listings give 15 to 21 min) | Content checked for the page text only. The video was not viewed |
| W17V9 | Osgood, EE261 "Lecture 12" (about the delta function, 53 min, "Cop Story"). [Course page](https://see.stanford.edu/Course/EE261) | Optional, Day 5 | Free. 53 min | Content checked by keyword. It treats the delta through distributions, heavier than needed; the delta is kept to 6.003 Lecture 8 |
| W17R1 | Osgood, *EE 261 Course Reader* (Fall 2007), 428 pp. [PDF](https://see.stanford.edu/materials/lsoftaee261/book-fall-07.pdf). Printed page numbers from the table of contents. Day 1: sections 1.6-1.8 (pp. 13-26). Day 2: 1.9 (pp. 26-33) and 1.12 (pp. 38-39). Day 3: 1.14 (pp. 50-58; Gibbs near p. 57), optionally 1.18 (pp. 62-64). Day 4: 6.2 (pp. 254-259) and 6.7 (pp. 264-273). Day 5: 3.1-3.3 (pp. 95-102) | Core, Days 1-5 | Free | Content checked (table of contents and the text of 1.14 and 6.9). Uses $e^{-2\pi int}$ on $[0,1]$. Interior page claims are approximate |
| W17R2 | MIT 18.03SC, "Gibbs' Phenomenon" (2 pp.). [PDF](https://www.ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/05cce833730ffd3c39f420a41ad82fd6_MIT18_03SCF11_s22_7text.pdf) | Core, Day 3 | Free | Content checked. The overshoot is about 9% of the jump, with partial-sum plots up to $n=33$ |
| W17R3 | Julius O. Smith III, "Mathematics of the DFT", "Normalized DFT". [Page](https://ccrma.stanford.edu/~jos/mdft/Normalized_DFT.html); index [here](https://ccrma.stanford.edu/~jos/mdft/mdft.html) | Core, Day 4 | Free | Content checked. Defines $\frac1{\sqrt N}\sum x(n)e^{-j2\pi kn/N}$ and calls it a pure rotation in $\mathbb C^N$. The orthogonality page is listed in the contents but was not read |
| W17E1 | Vaswani et al., "Attention Is All You Need". [arXiv](https://arxiv.org/abs/1706.03762) | Example, Day 1 | Free | Metadata checked: the abstract does not mention positional encodings and I did not review section 3.5, so treat the section as an unverified candidate |
| W17E2 | Gu, Goel, and Ré, "Efficiently Modeling Long Sequences with Structured State Spaces" (S4). [arXiv](https://arxiv.org/abs/2111.00396) | Example, Day 5 | Free | Metadata checked. The abstract does not mention convolution or the FFT |

## Alternative video sources (not YouTube)

Video lectures on other platforms that can replace or supplement the YouTube portions of the same days. Nothing in this table was watched. The YouTube portions above stay the main plan.

| ID | Platform, course and link | Days it can replace, and topic | Access | Verification |
|---|---|---|---|---|
| W17A1 | Coursera (EPFL), "Digital Signal Processing 1: Basic Concepts and Algorithms". [Course](https://www.coursera.org/learn/dsp) | Day 1: complex exponentials. Day 2: vector space, bases. Day 4: DFT as a change of basis, definition, analysis and synthesis | Free to enroll; free audit not confirmed | Content checked (lesson list read). Not watched |
| W17A2 | Stanford Engineering Everywhere, EE261 (Osgood). Same lectures as W17V1-V4; here as MP4 download. [Course](https://see.stanford.edu/Course/EE261) | Day 1: Lectures 1-2. Day 2: Lecture 4. Day 3: Lecture 3. Day 4: Lectures 20-21. Day 5: Lectures 24-25. About 50 minutes each. Parseval not named | Free; MP4 downloads. The lecture page's built-in player is a YouTube embed | Content checked (topic list; transcripts keyword-scanned) |
| W17A3 | Internet Archive, MIT 6.003 Signals and Systems, Fall 2011 (mirror of MIT OCW videos). [Item](https://archive.org/details/MIT6.003F11) | Day 1: Lectures 14-15. Day 4: Lectures 17-18. Day 5: Lecture 8 (convolution) | Free (CC BY-NC-SA) | Content checked (lesson list read). Not watched |
| W17A4 | Internet Archive, MIT RES.6-008 Digital Signal Processing, 1975. [Item](https://archive.org/details/MITRES.6-008) | Day 4: Lectures 8-9 (discrete Fourier series and transform). Day 5: Lecture 10 (circular convolution) | Free (CC BY-NC-SA) | Content checked (lesson list read). Not watched |
| W17A5 | Internet Archive, MIT 18.085 Fall 2008, Lecture 29. [Item](https://archive.org/details/MIT18.085F08) | Days 2-3 (probable): orthogonality, Gibbs phenomenon. The lecture mapping is probable, not certain | Free (CC BY-NC-SA) | Content checked (transcript of the OCW version read) |
| W17A6 | Coursera (BITS Pilani, Differential Equations and Applications). [Course](https://www.coursera.org/learn/differential-equations-and-applications-dea). Lectures: Module 7: "Orthogonality of Trigonometric Functions" (8 min), "Derivation of Euler's Formula" (9 min; the Fourier-coefficient formula), "Sum of a Fourier Series" (8 min), "Gibbs Phenomenon" (7 min); Module 8: "Idea of Parseval's Identity" (9 min), "Application of Parseval's Identity" (3 min). | Days 1-3: orthogonality, Fourier coefficients, Parseval, Gibbs. The best single match for the Fourier-series block (ODE framing). Same course as W07A5 | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |
| W17A7 | Coursera (Koc University, Askar, Linear Algebra I: Spaces and Operators (Turkish audio, English subtitles)). [Course](https://www.coursera.org/learn/linearalgebra1). Lectures: Module 5: "Operations in Function Spaces and Orthogonality" (31 min), "Real and Complex Valued Fourier Series" (29 min), "Gibbs Phenomenon and Convergence in the Norm" (32 min). | Days 1-3: Fourier series as an orthogonal expansion in a function space | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |
| W17A8 | Coursera (HKUST, Chasnov, Differential Equations for Engineers). [Course](https://www.coursera.org/learn/differential-equations-engineers). Lectures: "Fourier Series \| Lecture 49" (13 min), "Fourier Sine and Cosine Series \| Lecture 50" (6 min), "Fourier Series: Example \| Lecture 51" (11 min). | Day 1: Fourier series (the page does not mention Gibbs) | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |
| W17A9 | Coursera (University of Rochester, Fundamentals of Audio and Music Engineering: Part 1). [Course](https://www.coursera.org/learn/audio-engineering). Lectures: Module 4: "Fourier Series of a Square Wave" (12 min), "Fourier Series of a Triangle Wave" (4 min), "Graphical Interpretation of Fourier Series Integrals" (7 min). | Day 1: Fourier series of a square wave and a triangle wave | Enroll free; materials need a paid Certificate or trial (the page says included with Coursera Plus) | Content checked (lecture titles and durations from the course page). Not watched |
| W17A10 | Coursera (EPFL, Prandoni and Vetterli, Digital Signal Processing 2: Filtering). [Course](https://www.coursera.org/learn/dsp2). Lectures: "2.2.1.a Impulse truncation (and the Gibbs phenomenon)" (4 min); "2.1.1.a Linear time-invariant filters" (4 min), "2.1.1.b Convolution" (7 min), "2.1.2.a The moving average filter" (8 min), "2.1.3.b Filter stability" (6 min). | Day 3: Gibbs (filter-design setting). Day 5: convolution and LTI systems | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |
| W17A11 | Coursera (Universitat Pompeu Fabra and Stanford Online, Audio Signal Processing for Music Applications). [Course](https://www.coursera.org/learn/audio-signal-processing). Lectures: Module 2: "DFT 1" (11 min), "DFT 2" (16 min), "Sinusoids" (14 min), "DFT" (16 min). | Day 4: the DFT (music framing; the titles do not say orthonormal basis) | Free: the page says all features are free; no certificate | Content checked (lecture titles and durations from the course page). Not watched |
| W17A12 | Coursera (University of Colorado Boulder, Dynamic Programming, Greedy Algorithms). [Course](https://www.coursera.org/learn/dynamic-programming-greedy-algorithms). Lectures: Module 1: "FFT Part 2: Definition and Interpretation of Discrete Fourier Transforms" (35 min). | Day 4: DFT definition and interpretation (algorithms course; advanced) | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |
| W17A13 | Coursera (Columbia, Nayar, Camera and Imaging). [Course](https://www.coursera.org/learn/cameraandimaging). Lectures: "5.3 LSIS and Convolution" (22 min). | Day 5: linear shift-invariant systems and convolution (imaging framing) | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |

**Solved practice.** Stanford EE261 problem sets with solutions (content checked at the heading level): Problem Set 1 ([questions](https://see.stanford.edu/materials/lsoftaee261/PS-1-2007.pdf), [solutions](https://see.stanford.edu/materials/lsoftaee261/PS-1-2007-Solutions.pdf); problem 1 on geometric sums and complex exponentials including $\sum e^{2\pi in/N}$, problem 5 on inner products), Problem Set 2 ([questions](https://see.stanford.edu/materials/lsoftaee261/PS-2-2007.pdf), [solutions](https://see.stanford.edu/materials/lsoftaee261/PS-2-2007-Solutions.pdf); problem 2 is Rayleigh's identity), and Problem Set 7 ([questions](https://see.stanford.edu/materials/lsoftaee261/PS-7-2007.pdf), [solutions](https://see.stanford.edu/materials/lsoftaee261/PS-7-2007-Solutions.pdf); problem 1 "DFT basics", problem 2 "$1*f$"; use it at the end of the week if time allows). MIT 18.06SC session 3.2 (complex matrices and the FFT), problems 26.1 and 26.2 with [solutions](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/resources/mit18_06scf11_ses3-2sol/), content checked; there are only two problems and the solutions use Strang's sign convention. MIT 6.003 problem sets 1 to 14 have solutions on its [assignments page](https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/pages/assignments/); the calendar suggests HW4 relates to convolution, but I did not open the sets, so the mapping is inferred.

**Known gaps.** Osgood's lectures do not cover Gibbs, so Day 3 relies on the reading and the 18.03SC note; no EE261 timestamps are verified (only total durations), so plan to watch whole lectures. The unrolled recurrence appears in no lecture explicitly; the 6.003 Lecture 3 and Lecture 8 pairing plus the Day 5 exercise is the best available. The SEE site holds 2007 recordings and the Osgood book is not free. The delta function is covered only through 6.003 Lecture 8 (about 30 to 40 minutes in).

## Week 17. Daily study: Days 1-3

### Day 1 Fourier Series with Complex Exponentials

**Watch:** W17V1. **Read:** W17R1 (sections 1.6-1.8). Practice: EE261 Problem Set 1, problem 1.

**Task.** Use period $1$ and the coefficients $c_k=\int_0^1f(t)e^{-2\pi ikt}dt$. (a) For $f(t)=\cos2\pi t+\tfrac12\sin4\pi t$ write $f$ with complex exponentials and read off $c_0$, $c_{\pm1}$, $c_{\pm2}$. (b) For $f(t)=t$ on $[0,1)$ find $c_0$ and $c_k$ for $k\ne0$. (c) What symmetry do the coefficients of a real function satisfy?

**Check.** (a) $\cos2\pi t=\tfrac12(e^{2\pi it}+e^{-2\pi it})$ and $\tfrac12\sin4\pi t=\tfrac1{4i}(e^{4\pi it}-e^{-4\pi it})$, so $c_0=0$, $c_1=c_{-1}=\tfrac12$, $c_2=-\tfrac i4$, $c_{-2}=\tfrac i4$. (b) $c_0=\tfrac12$ and integrating by parts gives $c_k=\frac{i}{2\pi k}$ for $k\ne0$ (for example $c_1\approx0.159i$). (c) $c_{-k}=\overline{c_k}$.

**Keep:** The coefficient formula, the pair $\cos\leftrightarrow\tfrac12(e^{i}+e^{-i})$, and the conjugate symmetry.

### Day 2 Inner Products, Orthogonality, and Parseval

**Watch:** W17V2. **Read:** W17R1 (sections 1.9 and 1.12). Practice: EE261 Problem Set 2, problem 2 (Rayleigh's identity).

**Task.** (a) Show that $\langle e^{2\pi ikt},e^{2\pi ilt}\rangle=\int_0^1e^{2\pi i(k-l)t}dt$ is $1$ for $k=l$ and $0$ otherwise. (b) For the Day 1 function $f=\cos2\pi t+\tfrac12\sin4\pi t$ compute $\int_0^1|f|^2dt$ directly and as $\sum|c_k|^2$. (c) What is the energy of the error if $f$ is approximated by its terms with $|k|\le1$? (d) Check Parseval for $f(t)=t$: $\int_0^1t^2dt=\tfrac13$ against $\tfrac14+2\sum_{k\ge1}\frac1{4\pi^2k^2}$, using $\sum1/k^2=\pi^2/6$.

**Check.** (a) For $k\ne l$ the antiderivative $\frac{e^{2\pi i(k-l)t}}{2\pi i(k-l)}$ takes equal values at $0$ and $1$. (b) Directly $\tfrac12+\tfrac18=\tfrac58$; by coefficients $\tfrac14+\tfrac14+\tfrac1{16}+\tfrac1{16}=\tfrac58$. (c) The dropped terms are $c_{\pm2}$, with energy $\tfrac18$; this is the smallest possible error for any approximation using only those frequencies $|k|\le1$. (d) $\tfrac14+\tfrac1{2\pi^2}\cdot\tfrac{\pi^2}6=\tfrac14+\tfrac1{12}=\tfrac13$.

**Keep:** Orthonormality, "coefficient equals projection", and Parseval as the Pythagorean theorem.

### Day 3 Convergence and the Gibbs Phenomenon

**Watch:** W17V3. **Read:** W17R1 (section 1.14) and W17R2. Practice: the partial-sum plots in W17R2.

**Task.** The square wave $s(t)=1$ on $(0,\tfrac12)$ and $-1$ on $(\tfrac12,1)$ has the series $s(t)=\frac4\pi\sum_{k\text{ odd}}\frac{\sin2\pi kt}{k}$. (a) Evaluate the partial sum with $k=1,3,5$ at $t=\tfrac14$. (b) What value does the full series take at the jump $t=0$? (c) The maximum of the partial sum with $k\le99$ (50 terms) is about $1.179$. Compare with the Gibbs estimate of $9\%$ of the jump. (d) State the three convergence situations covered in Lecture 3.

**Check.** (a) $\frac4\pi\left(1-\tfrac13+\tfrac15\right)=1.1035$; with many more terms the value at $\tfrac14$ approaches $1$. (b) The average of the two one-sided limits, $0$. (c) The jump is $2$ and $9\%$ of it is $0.18$, giving about $1.18$ in agreement with $1.179$; adding terms moves the overshoot closer to the jump without reducing its height. (d) Continuous functions, functions with jumps, and mean-square (energy) convergence.

**Keep:** The statement "the overshoot is about 9% of the jump and does not shrink".

## Week 17. Daily study: Days 4-6

### Day 4 The Discrete Fourier Transform as an Orthonormal Basis

**Watch:** W17V4 (optional W17V7, mind the sign). **Read:** W17R3 and W17R1 (sections 6.2 and 6.7). Practice: EE261 Problem Set 7, problem 1.

**Task.** For $N=4$ let $F_{jk}=\frac1{\sqrt N}e^{-2\pi ijk/N}$. (a) Compute $Fx$ for $x=(1,0,0,0)$, $x=(1,1,1,1)$, and $x=(1,0,-1,0)$. (b) Check that $\|x\|^2=\|Fx\|^2$ in each case. (c) State the inverse transform. (d) Without the $1/\sqrt N$, the forward DFT is $X_k=\sum x_ne^{-2\pi ikn/N}$. What scaling must the inverse have?

**Check.** (a) $(\tfrac12,\tfrac12,\tfrac12,\tfrac12)$; $(2,0,0,0)$; $(0,1,0,1)$. (b) $1=1$; $4=4$; $2=2$. (c) $x=F^{H}X$, that is $x_n=\frac1{\sqrt N}\sum_kX_ke^{+2\pi ikn/N}$, and $F^HF=I$ (verified numerically for $N=4$). (d) The inverse carries a factor $1/N$.

**Keep:** The normalised DFT as an orthonormal change of basis and the note "Osgood and Strang differ in scaling and sign".

### Day 5 Convolution and the Unrolled Recurrence

**Watch:** W17V5 (0:00 to about 40:00) and W17V6 (0:00 to about 20:00). **Read:** W17R1 (sections 3.1-3.3). Practice: EE261 Problem Set 7, problem 2, if time allows.

**Task.** (a) Compute the discrete convolution of $x=(1,2,3)$ and $h=(1,-1)$. (b) For $y[n]=0.5\,y[n-1]+x[n]$ with $y[-1]=0$, find the unit-sample response $h[n]$, write $y[n]$ as a sum over $k$ of $x[n-k]$, and compute $y$ for $x=(1,1,1)$. (c) Show that the circular convolution of $x=(1,2,0,0)$ and $h=(1,1,0,0)$ is $(1,3,2,0)$ and that the unnormalised DFT of the result equals the product of the unnormalised DFTs. (d) With the normalised DFT, what factor appears in the corresponding statement?

**Check.** (a) $(1,1,1,-3)$. (b) $h[n]=0.5^n$ and $y[n]=\sum_{k\ge0}0.5^kx[n-k]$; $y=(1,1.5,1.75)$. (c) Direct computation gives $(1,3,2,0)$ and the product relation holds (checked numerically). (d) With $F=\frac1{\sqrt N}\times$(unnormalised DFT), $F(x\circledast h)=\sqrt N\,(Fx)\cdot(Fh)$.

**Keep:** The unrolled sum in (b), the unit-sample response $0.5^n$ (from Week 7), and the statement "convolution in time is multiplication in frequency".

### Day 6 Fourier I Checkpoint

Closed notes. No new video. Repair path: if (a) fails, redo Day 1; (b), Day 2; (c), Day 4; (d), Day 5; then retry a different problem of the same type.

**Task.** (a) Find the Fourier coefficients of $f(t)=3\cos4\pi t$ on period $1$. (b) Apply Parseval to find $\int_0^1|f|^2dt$. (c) For $x=(1,1,1,1)$ give the normalised DFT and its norm. (d) Convolve $x=(1,1,1)$ with $h=(1,2)$.

**Check.** (a) $c_{\pm2}=\tfrac32$ and all others $0$. (b) $\tfrac94+\tfrac94=\tfrac92$ (also $9\times\tfrac12$ directly). (c) $(2,0,0,0)$ with norm $2$. (d) $(1,3,3,2)$.

**Keep:** Corrected answers, with the failed step named.

---
