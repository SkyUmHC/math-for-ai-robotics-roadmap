# Week 1. Foundations and Notation

18 hours in six sessions. Load: medium. Builds on: high-school algebra. Everything in later weeks uses this week's notation.

## Why this week matters

**Why learn it.** Every later week is written in this language. Logarithms, number bases, sets, and complex numbers look small, but a student who is not fluent in them will lose time on every later week.

**Where it is used.** A language model scores a sentence as a sum of logarithms of probabilities. Chips and file formats store every number in binary. A rotation or a wave is written as a complex number.

## Overall purpose

Give every student the same working vocabulary before the heavy weeks begin: functions and their inverses, exponentials and logarithms, trigonometry on the unit circle, sets and logic, sum and product notation, positional number systems, and complex numbers in rectangular and polar form. The aim is fluency, not new theory. Two ideas carry forward most often. Logarithms turn products into sums, which is why long products of probabilities are handled as sums of logs from Week 8 onward. The polar form $re^{i\theta}$ turns multiplication into adding angles, which returns in Weeks 3, 16, 17, and 18.

**Scope and fit:** There is no single famous-university video course for this material, so the week mixes MIT pieces (Strang's *Highlights of Calculus*, RES.6-012 sets, 6.1200J notes, 18.03SC complex numbers), a University of Utah trigonometry course, and CS50 for binary. It is a patchwork, and the Known gaps note says where. Calculus (Weeks 4-6), proofs, and floating-point detail are outside this week; a short optional floating-point reading is listed but not scheduled.

## Connecting the mathematics to examples

- **Log-probabilities.** A sequence of tokens with probabilities $0.5$, $0.25$, $0.1$ has probability $0.0125$, and the sum of the natural logs is $-4.382$. Models score sequences by summing logs because long products underflow (Day 1).
- **Tables as sets.** A database table is a set of rows; selecting rows and combining tables are set operations. Week 14 builds on this (Day 3).
- **Binary and number bases.** A byte holds $8$ binary digits and represents $0$ to $255$; the number system explains why hardware uses powers of two (Day 4).
- **Euler's formula and rotation.** $e^{i\theta}$ moves around the unit circle; this is the seed of rotations in Week 16 and of Fourier analysis in Weeks 17-18 (Day 5).

## Resources

All pages inspected on 13 December 2026. OCW pages show no runtimes; runtimes below come from YouTube playlist badges or from caption end times and are marked. "Content checked" means the transcript or text was read, not that a video was watched.

| ID | Resource and assigned portion | Role | Access and runtime | Verification |
|---|---|---|---|---|
| W01V1 | Strang, MIT RES.18-005 *Highlights of Calculus*, "Inverse Functions $f^{-1}(y)$ and the Logarithm $x=\ln y$". [OCW](https://ocw.mit.edu/courses/res-18-005-highlights-of-calculus-spring-2010/resources/inverse-functions-f-1-y-and-the-logarithm-x-ln-y/), [YouTube](https://www.youtube.com/watch?v=I_ril7ToAi4) | Core, Day 1 | Free. 34:11 | Content checked. Calculus flavoured, slightly beyond precalculus |
| W01V2 | Strang, "Growth Rate and Log Graphs". [OCW](https://ocw.mit.edu/courses/res-18-005-highlights-of-calculus-spring-2010/resources/growth-rate-and-log-graphs/), [YouTube](https://www.youtube.com/watch?v=WU1m2QQrlho) | Clarification, Day 4 (orders of magnitude, $\log_{10}$) | Free. 33:00 | Content checked (scan) |
| W01V3 | University of Utah, Math 1060, "TG 03A The Unit Circle (Part 1)". [Page](https://mediaspace.utah.edu/media/t/0_wx8xxtrn) | Core, Day 2 | Free. Runtime not verified | Metadata checked |
| W01V4 | Utah Math 1060, "TG 03B The Unit Circle (Part 2)". [Page](https://mediaspace.utah.edu/media/t/0_g6qxr5f6) | Core, Day 2 | Free. Runtime not verified | Metadata checked |
| W01V5 | Utah Math 1060, "TG 04 The Six Trigonometric Functions". [Page](https://mediaspace.utah.edu/media/t/0_xcl238ok) | Optional, Day 2 (add only if the first two total under about 45 min) | Free. Runtime not verified | Metadata checked |
| W01V6 | Tsitsiklis, MIT RES.6-012, "S01.1 Sets". [OCW](https://ocw.mit.edu/courses/res-6-012-introduction-to-probability-spring-2018/resources/sets/), [YouTube](https://www.youtube.com/watch?v=47W1ApSRUqs) | Core, Day 3 | Free. 10:55 | Content checked (keyword scan) |
| W01V7 | RES.6-012, "S01.2 De Morgan's Laws". [OCW](https://ocw.mit.edu/courses/res-6-012-introduction-to-probability-spring-2018/resources/de-morgans-laws/), [YouTube](https://www.youtube.com/watch?v=pdR9hV8mRWE) | Core, Day 3 | Free. 4:53 | Content checked |
| W01V8 | Leighton, MIT 6.042J (Fall 2010), "Lecture 1: Introduction and Proofs". [OCW](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/resources/lecture-1-introduction-and-proofs/), [YouTube](https://www.youtube.com/watch?v=L3LMbpZIKhQ) | Core, Day 3 (propositions, quantifiers, implication) | Free. Last caption cue 44:06 (page shows no runtime) | Content checked. It is about proofs more than sets, so sets come from W01V6 and W01R4 |
| W01V9 | RES.6-012, "S01.5 Infinite Series". [YouTube](https://www.youtube.com/watch?v=nYe4OZVCnIs) | Core, Day 4 | Free. 3:11 | Content checked (scan) |
| W01V10 | RES.6-012, "S01.6 The Geometric Series". [YouTube](https://www.youtube.com/watch?v=cCmWW7Hu43A) | Core, Day 4 | Free. 4:07 | Content checked (scan) |
| W01V11 | Malan, Harvard CS50x Lecture 0. [Course page](https://cs50.harvard.edu/x/2026/weeks/0/), [transcript](https://cdn.cs50.net/2025/fall/lectures/0/lang/en/lecture0.srt). Segment about 00:15:00 to 00:29:00 (unary, binary, place values) | Core, Day 4 | Free. Whole lecture 2:00:20; the 14-minute segment is my estimate from caption times of the 2025 edition | Content checked (caption times). The 2026 edition was not re-timed |
| W01V12 | MIT 18.03SC, "Complex Arithmetic and Exponentials" (five clips of one lecture): arithmetic and Euler's formula 6:37, justification of Euler's formula 17:21, polar form 6:02, example of complex replacement 9:35, $n$-th roots 5:53; total 45:28. [Session page](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/pages/unit-i-first-order-differential-equations/complex-arithmetic-and-exponentials/) | Core, Day 5 | Free. Clip lengths taken from the page's embedded start and end times | Content checked (transcript) |
| W01V13 | 18.03SC recitation, "Complex Numbers and Euler's Formula". [OCW](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/resources/complex-numbers-and-eulers-formula/), [YouTube](https://www.youtube.com/watch?v=sn3orkHWqUQ) | Clarification, Day 5 | Free. About 11:29 (caption end) | Content checked (start of transcript) |
| W01R1 | Paul's Online Notes, Calculus I Review: functions (1.1), inverse functions (1.2), exponential functions (1.7), logarithm functions (1.8). [Logarithms page](https://tutorial.math.lamar.edu/Classes/CalcI/LogFcns.aspx) and its siblings in the same folder | Core, Day 1 | Free | Content checked. Worked examples with solutions |
| W01R2 | Paul's Notes, Calculus I Review 1.3 trig functions. [Page](https://tutorial.math.lamar.edu/Classes/CalcI/TrigFcns.aspx). Utah Math 1060 post-notes 3 (9 pp.). [PDF](https://www.math.utah.edu/lectures/math1060New/3PostNotes.pdf) | Core, Day 2 | Free | Content checked |
| W01R4 | MIT 6.1200J (Spring 2024), Lecture 1 notes, sections 3 to 6 (PDF pp. 2-6). [PDF](https://ocw.mit.edu/courses/6-1200j-mathematics-for-computer-science-spring-2024/mit6_1200j_s24_lec01.pdf) | Core, Day 3 | Free | Content checked |
| W01R5 | Paul's Notes, "Summation Notation". [Page](https://tutorial.math.lamar.edu/Classes/CalcI/SummationNotation.aspx) | Core, Day 4 | Free | Content checked. No product notation and no practice problems |
| W01R6 | CS50x Lecture 0 notes, the binary and ASCII section. [2025 edition](https://cs50.harvard.edu/x/2025/notes/0/) | Core, Day 4 | Free | Content checked (2025 edition) |
| W01R7 | d2l.ai, "Notation". [Page](https://d2l.ai/chapter_notation/index.html) | Core, Day 4 (sum, product, set symbols, norms) | Free | Content checked. It has no logic symbols, so those come from W01R4 |
| W01R8 | MIT 18.03SC notes: Complex Arithmetic (3 pp.) [PDF](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/resources/mit18_03scf11_s6_1text/), Complex Arithmetic Examples (2 pp.), Euler's Formula and Polar Representation (5 pp.), same folder, files `s6_2text` and `s6_5text` | Core, Day 5 | Free | Content checked (`s6_5` read) |
| W01R9 | Moler, *Numerical Computing with MATLAB*, Chapter 1 section 1.7 "Floating-Point Arithmetic" (begins at printed p. 35). [PDF](https://www.mathworks.com/content/dam/mathworks/mathworks-dot-com/moler/intro.pdf) | Optional, not scheduled (preview of Week 4) | Free | Content checked. MATLAB flavoured; not a university course |
| W01E1 | d2l.ai section 8.6 "Beam Search". [Page](https://d2l.ai/chapter_recurrent-modern/beam-search.html) | Example, Day 1 (sequence score as a sum of log-probabilities) | Free | Content checked |
| W01E2 | 3Blue1Brown, "$e^{i\pi}$ in 3.14 minutes, using dynamics". [Page](https://www.3blue1brown.com/lessons/eulers-formula-dynamically) | Example, Day 5 | Free. No runtime on the page | Metadata checked |

## Alternative video sources (not YouTube)

Video lectures on other platforms that can replace or supplement the YouTube portions of the same days. Nothing in this table was watched. The YouTube portions above stay the main plan.

| ID | Platform, course and link | Days it can replace, and topic | Access | Verification |
|---|---|---|---|---|
| W01A1 | Coursera (HKUST, Chasnov), "Calculus for Engineers". [Course](https://www.coursera.org/learn/calculus-for-engineers) | Day 1: inverse functions, exponential, natural log. Day 2: trigonometric functions and identities. Day 5: complex numbers, complex exponential, polar form | Free account; the page says you can audit | Content checked (lesson list read). Not watched |
| W01A2 | University of Utah (self-hosted MediaSpace), MATH 1050 "College Algebra". [Lecture list](https://www.math.utah.edu/lectures/math1050.php). MATH 1060 is already W01V3-V5 | Day 1: inverse functions, exponentials and logarithms, log properties. Day 4: sequences and series | Free per the public page; playback page not opened | Content checked (lesson list read). Not watched |
| W01A3 | Coursera (Stanford Online), "Introduction to Mathematical Thinking". [Course](https://www.coursera.org/learn/mathematical-thinking) | Day 3 (logic only): logical combinators, implication, quantifiers. No sets lecture | Enroll free; materials need a paid Certificate or trial | Content checked (lesson list read). Not watched |
| W01A4 | Coursera (Duke, Data Science Math Skills). [Course](https://www.coursera.org/learn/datasciencemathskills). Lectures: "Sets - Basics and Vocabulary" (10 min), "Sets - Medical Testing Example" (11 min), "Sets - Venn Diagrams" (8 min); "Sigma Notation - Introduction to Summation" (9 min), "Sigma Notation - Simplification Rules" (7 min). | Day 3: sets. Day 4: sigma notation. Beginner pace; the page does not mention geometric series | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |
| W01A5 | Coursera (HKUST, Discrete Math for Computer Science - Logic & Set Theory). [Course](https://www.coursera.org/learn/discrete-mathematics-for-computer-science-logic-set). Lectures: Module 5: "Sets_Set & Set Builder" (2 min), "Sets_Union & Intersection" (2 min), "Sets_Union, Intersection, and Cardinality" (6 min), "Sets_Difference and Complement" (2 min), "Sets_Set Identities and Logic Equivalences" (3 min). | Day 3: sets and set operations (about 15 minutes in all, very short clips) | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |
| W01A6 | Coursera (University of London and Goldsmiths, Mathematics for Computer Science). [Course](https://www.coursera.org/learn/mathematics-for-computer-science). Lectures: "Introduction to number bases" (14 min), "Working in other bases" (12 min), "Conversion of integer numbers between different bases" (8 min), "Geometric and arithmetic series" (8 min), "Formula for summing geometric and arithmetic sequences" (15 min). | Day 4: number bases and geometric series | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |
| W01A7 | Coursera (Wesleyan University, Introduction to Complex Analysis). [Course](https://www.coursera.org/learn/complex-analysis). Lectures: "Algebra and Geometry in the Complex Plane" (31 min), "Polar Representation of Complex Numbers" (33 min), "The Complex Exponential Function" (25 min). | Day 5: complex numbers, polar form, complex exponential. Proof-oriented and long; the page does not name Euler's formula | Enroll free; materials need a paid Certificate or trial | Metadata checked (title only). Not watched |
| W01A8 | Coursera (HKUST, Chasnov, Differential Equations for Engineers). [Course](https://www.coursera.org/learn/differential-equations-engineers). Lectures: "Complex Numbers" (18 min). | Day 5: complex numbers (one lecture; the page does not name Euler's formula) | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |

**Solved practice.** Paul's Online Notes practice problems with solutions (content checked): [functions](https://tutorial.math.lamar.edu/Problems/CalcI/Functions.aspx), [inverse functions](https://tutorial.math.lamar.edu/Problems/CalcI/InverseFunctions.aspx), [exponential functions](https://tutorial.math.lamar.edu/Problems/CalcI/ExpFunctions.aspx), [logarithms](https://tutorial.math.lamar.edu/Problems/CalcI/LogFcns.aspx), [exponential and logarithm equations](https://tutorial.math.lamar.edu/Problems/CalcI/ExpLogEqns.aspx), [trig functions](https://tutorial.math.lamar.edu/Problems/CalcI/TrigFcns.aspx); and [complex numbers](https://tutorial.math.lamar.edu/Problems/Alg/ComplexNumbers.aspx). MIT 6.042J Fall 2010 Recitation 1 on logic ([problems](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/resources/mit6_042jf10_rec01/), [solutions](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/resources/mit6_042jf10_rec01_sol/), 7 pp.) and Recitation 12 on double sums ([problems](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/resources/mit6_042jf10_rec12/), [solutions](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/resources/mit6_042jf10_rec12_sol/), 8 pp.). MIT 18.03SC complex numbers: [Practice Problems 6](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/resources/mit18_03scf11_rec_05s6/) with [solutions](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/resources/mit18_03scf11_rec_05s6_sol/); Problem Set [Part I](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/resources/mit18_03scf11_ps2_s6q/) with [solutions](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/resources/mit18_03scf11_ps2_s6s/); [Part II](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/resources/mit18_03scf11_ps2_ii_s6q/) with [solutions](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/resources/mit18_03scf11_ps2_ii_s6s/); a [quiz](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/resources/mit18_03scf11_s6_6quizq/) with [answers](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/resources/mit18_03scf11_s6_6quiza/). Problem and solution text was opened for these. 6.1200J Spring 2024 posts problems but I found no solutions.

**Known gaps.** There is no famous-university precalculus video course for functions, trigonometry, and exponentials and logarithms; Strang is calculus flavoured and Utah runtimes are unverified. Khan Academy could not be inspected (it returned a challenge page), so no day depends on it. There is no short university video for sum and product notation beyond W01V9 and W01V10, no solved sigma drill set, and no verified scientific-notation source. The 6.042J and 6.1200J full lectures run about 78 to 82 minutes each, which is too long for one day, so Day 3 uses the 6.1200J notes instead of the video.

## Week 1. Daily study: Days 1-3

### Day 1 Functions, Inverses, Exponentials, and Logarithms

**Watch:** W01V1. **Read:** W01R1. Practice: Paul's practice problems for functions, inverse functions, exponentials, and logarithms.

**Task.** (a) Find the inverse of $f(x)=2x+3$ and check that $f^{-1}(f(x))=x$. (b) Evaluate $\log_2 32$ and $\ln(e^3)$. (c) A sequence of three tokens has probabilities $0.5$, $0.25$, and $0.1$. Find the probability of the sequence, then the sum of the natural logs of the three probabilities, and show that exponentiating the sum recovers the product. (d) Twenty tokens each have probability $0.5$. Find $\ln$ of the product by the sum rule and explain why $0.5^{20}\approx9.5\times10^{-7}$ is already tiny.

**Check.** (a) $f^{-1}(y)=\frac{y-3}{2}$; $f^{-1}(2x+3)=x$. (b) $5$ and $3$. (c) The product is $0.0125$; the sum of logs is $-0.6931-1.3863-2.3026=-4.3820$; $e^{-4.3820}\approx0.0125$. (d) $20\ln0.5=-13.863$; $e^{-13.863}\approx9.54\times10^{-7}$. The sum is easy to hold; the product shrinks toward the smallest numbers a computer can store as the sequence grows.

**Keep:** The rule $\ln(ab)=\ln a+\ln b$ and the inverse pair $\exp$ and $\ln$.

### Day 2 Trigonometry on the Unit Circle

**Watch:** W01V3 and W01V4 (W01V5 only if time allows). **Read:** W01R2. Practice: Paul's trig practice problems with solutions.

**Task.** (a) Convert $150^\circ$ to radians. (b) Give $\sin\frac{\pi}{3}$ and $\cos\frac{\pi}{3}$ and check that $\sin^2+\cos^2=1$. (c) Find the coordinates of the point at angle $\frac{2\pi}{3}$ on the circle of radius $2$. (d) Solve $\tan x=1$ for $0\le x<2\pi$.

**Check.** (a) $\frac{5\pi}{6}$. (b) $\frac{\sqrt3}{2}$ and $\frac12$; $\frac34+\frac14=1$. (c) $(2\cos\frac{2\pi}3,\,2\sin\frac{2\pi}3)=(-1,\sqrt3)$. (d) $x=\frac{\pi}{4}$ and $\frac{5\pi}{4}$.

**Keep:** The unit-circle picture with the points at $0$, $\frac{\pi}{2}$, $\pi$, $\frac{3\pi}{2}$ and the identity $\sin^2+\cos^2=1$.

### Day 3 Sets and Logic

**Watch:** W01V6, W01V7, and W01V8 (or W01R4 if time is short). **Read:** W01R4. Practice: 6.042J Recitation 1 with solutions.

**Task.** Let $U=\{1,\dots,6\}$, $A=\{1,2,3,4\}$, $B=\{3,4,5\}$. (a) Find $A\cup B$, $A\cap B$, $A\setminus B$, and $A^c$ (complement in $U$). (b) Verify De Morgan's law $(A\cup B)^c=A^c\cap B^c$ for these sets. (c) Write the truth table of "$P$ implies $Q$" and say in which row it is false. (d) Negate "for every token $t$, $p(t)>0$" and say how many subsets $A$ has.

**Check.** (a) $\{1,2,3,4,5\}$, $\{3,4\}$, $\{1,2\}$, $\{5,6\}$. (b) Both sides equal $\{6\}$. (c) False only when $P$ is true and $Q$ is false. (d) "There exists a token $t$ with $p(t)\le0$"; $2^4=16$ subsets.

**Keep:** The De Morgan pair and the rule for negating "for every".

## Week 1. Daily study: Days 4-6

### Day 4 Sums, Products, Geometric Series, and Number Bases

**Watch:** W01V9, W01V10, W01V11 (segment), and W01V2 (about 54 min in total; skip W01V2 if over budget). **Read:** W01R5, W01R6, and W01R7. Practice: 6.042J Recitation 12 with solutions; the first example on Paul's summation page.

**Task.** (a) Compute $\sum_{i=1}^{100}i$ and $\prod_{i=1}^{5}i$. (b) Compute $\sum_{i=0}^{5}2^i$ and $\sum_{n=0}^{9}3^n$ with the geometric formula, and $\sum_{n=0}^{\infty}(\tfrac12)^n$. (c) Evaluate $\sum_{i=1}^{3}\sum_{j=1}^{2}ij$. (d) Convert $1101_2$ to decimal and $37$ to binary, then write $0.00032$ in scientific notation and give $\log_{10}$ of it.

**Check.** (a) $5050$ and $120$. (b) $63$; $\frac{3^{10}-1}{2}=29524$; $2$. (c) $(1+2+3)(1+2)=18$. (d) $13$; $100101_2$; $3.2\times10^{-4}$ and $\log_{10}=-3.495$.

**Keep:** The geometric sum formula $\sum_{n=0}^{N-1}r^n=\frac{r^N-1}{r-1}$ and the place-value rule for binary.

### Day 5 Complex Numbers

**Watch:** W01V12 (clips in order) and W01V13. **Read:** W01R8. Practice: 18.03SC Practice Problems 6 with solutions.

**Task.** (a) For $z=3+4i$ find the modulus and the argument. (b) Compute $(1+i)^2$, then write $1+i$ in polar form and use it to find $(1+i)^8$. (c) Compute $i(2+i)$ and describe in words what multiplying by $i$ does to a point. (d) Find the three cube roots of $1$ in rectangular form.

**Check.** (a) $|z|=5$; $\arg z=\arctan\frac43\approx0.9273$ rad. (b) $(1+i)^2=2i$; $1+i=\sqrt2\,e^{i\pi/4}$, so $(1+i)^8=(\sqrt2)^8e^{2\pi i}=16$. (c) $-1+2i$; a rotation by $90^\circ$ anticlockwise. (d) $1$, $-\frac12+\frac{\sqrt3}{2}i$, $-\frac12-\frac{\sqrt3}{2}i$.

**Keep:** Euler's formula $e^{i\theta}=\cos\theta+i\sin\theta$ and the rule "multiply moduli, add angles".

### Day 6 Foundations Checkpoint

Closed notes. No new video. Repair path: if (a) fails, redo Day 1; (b), Day 3; (c), Day 4; (d), Day 5; then retry a different problem of the same type.

**Task.** (a) Find the inverse of $f(x)=3x-6$ and evaluate $\ln(e^2\cdot e^3)$. (b) For $A=\{1,2,3\}$ and $B=\{2,3,4,5\}$ find $A\cap B$, $A\cup B$, and $|A\cup B|$. (c) Compute $\sum_{i=1}^{10}i$ and convert $11010_2$ to decimal. (d) Compute $(1-i)^2$ and $|5-12i|$.

**Check.** (a) $f^{-1}(y)=\frac{y+6}{3}$; $5$. (b) $\{2,3\}$, $\{1,2,3,4,5\}$, $5$. (c) $55$; $26$. (d) $-2i$ and $13$.

**Keep:** Corrected answers, with the failed step named.

---
