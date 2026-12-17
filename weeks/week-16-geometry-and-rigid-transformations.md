# Week 16. Geometry and Rigid Transformations

18 hours in six sessions. Load: light. Builds on: Week 1 (complex numbers, Euler's formula), Week 3 (orthogonal matrices, QR, eigenvalues of a rotation), Week 5 (Jacobians, chain rule).

## Why this week matters

**Why learn it.** Robots and cameras describe where things are, and how they move, by rotations. A rotation is also a complex number, which prepares the ground for Fourier analysis.

**Where it is used.** A robot arm, graphics and cameras, and rotary position embeddings in language models.

## Overall purpose

Give students the geometry of motion without changing shape: rotation matrices in two and three dimensions with $R^\top R=I$ and $\det R=1$, composition of rotations and its non-commutativity in three dimensions, homogeneous transformation matrices that combine a rotation with a translation, and the identification of a planar rotation with multiplication by $e^{i\theta}$. The last identification explains the eigenvalues $e^{\pm i\theta}$ of a rotation, ties Week 1's complex numbers to Week 3's matrices, and prepares Fourier analysis, where a frequency is a rotation rate. The week is deliberately light: its video totals about 45 minutes a day or less, which leaves room to consolidate Weeks 14 and 15 and to start Week 17.

**Scope and fit:** Northwestern's *Modern Robotics* (Lynch) supplies short clips and the book; MIT 18.06 (Strang) supplies orthogonal matrices and the 90-degree rotation; the UCSD graphics videos (Ramamoorthi) supply composition. The robotics clips are framed for engineers (twists, wrenches), so only the rotation and homogeneous-transform clips are used. Twists, screw motion, quaternions, and Lie-group theory are outside this week.

## Connecting the mathematics to examples

- **Rotary position embeddings.** A pair of coordinates is rotated by an angle proportional to the token position; the dot product of a rotated query and a rotated key depends only on the position difference (Day 5).
- **Frame bookkeeping for a robot arm.** The hand position of a two-link arm is the product of two homogeneous transforms; this is bookkeeping, not control (Day 5).
- **Cameras and graphics.** The same matrices place a virtual camera in a scene; the UCSD videos use this framing (Days 2 and 3).

## Resources

All pages inspected on 13 December 2026. "Page-displayed" runtimes appear on the *Modern Robotics* video list; OCW pages show no runtime, so caption end times are given and labelled "not a page runtime". "Content checked" means the text or transcript was read, not that a video was watched.

| ID | Resource and assigned portion | Role | Access and runtime | Verification |
|---|---|---|---|---|
| W16V1 | *Modern Robotics*, "Chapter 3: Introduction to Rigid-Body Motions", "3.2.1 Rotation Matrices (Parts 1 and 2 of 2)" (Lynch, Northwestern): [clip 1](https://youtu.be/29LhXWjn7Pc), [clip 2](https://youtu.be/OZucG1DY_sY), [clip 3](https://youtu.be/6KIPusOv5fA). [Video list](https://hades.mech.northwestern.edu/index.php/Modern_Robotics_Videos) | Core, Day 1 (all three, 9:18 together) | Free. 2:10, 2:54, 4:14 (page-displayed) | Metadata checked (titles and runtimes from the list, titles confirmed by oEmbed). Content not reviewed |
| W16V2 | *Modern Robotics* "3.3.1 Homogeneous Transformation Matrices". [YouTube](https://youtu.be/vlb3P7arbkU); [page](https://modernrobotics.northwestern.edu/nu-gm-book-resource/3-3-1-homogeneous-transformation-matrices/) | Core, Day 3 | Free. 6:22 (page-displayed) | Metadata checked |
| W16V3 | MIT 18.06 (Strang), "Lecture 17: Orthogonal matrices and Gram-Schmidt", 0:00 to about 25:00 only. [OCW](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/resources/lecture-17-orthogonal-matrices-and-gram-schmidt/), [YouTube](https://www.youtube.com/watch?v=0MtwqhIwdrI) | Core, Day 1 | Free. Caption ends 48:59 (not a page runtime) | Content checked (transcript). Orthonormal columns, $Q^\top Q=I$, the rotation example. Gram-Schmidt starts at about 25:20 |
| W16V4 | MIT 18.06, "Lecture 21: Eigenvalues and eigenvectors", from about 36:50 to the end. [OCW](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/resources/lecture-21-eigenvalues-and-eigenvectors/), [YouTube](https://www.youtube.com/watch?v=cdZnhQjJu4I) | Core, Day 4 (watch from the start if eigenvalue basics are rusty) | Free. Caption ends 51:22 (not a page runtime) | Content checked. The 90-degree rotation, trace $0$, determinant $1$, eigenvalues $\pm i$ |
| W16V5 | Ramamoorthi, UCSD CSE 167 online lectures: "Online Graphics Transforms 1: Basic2D" ([YouTube](https://www.youtube.com/watch?v=CNfL13YlYfU)), "Composing Transforms" ([YouTube](https://www.youtube.com/watch?v=vXzh97XPawg)), "3D Rotations" ([YouTube](https://www.youtube.com/watch?v=LazSPnaoJ_Q)); [index](https://cseweb.ucsd.edu/~viscomp/classes/cse167/wi23/onlinelectures1.html) | Clarification, Day 2 (stop at 60 minutes if the total runs over) | Free. Runtime not verified | Metadata checked (index and oEmbed titles). Content not reviewed. Graphics flavoured |
| W16V6 | Ramamoorthi, "Transforms 2: Homogeneous Coordinates". [YouTube](https://www.youtube.com/watch?v=dkWVytJd5_g) | Clarification, Day 3 | Free. Runtime not verified | Metadata checked |
| W16V7 | Ramamoorthi, "Transforms 2: Rotations, Coordinate Frames". [YouTube](https://www.youtube.com/watch?v=gdoI2nM6Lio) | Optional, Day 5 | Free. Runtime not verified | Metadata checked |
| W16V8 | *Modern Robotics* "3.2.2 Angular Velocities" (3:28) [YouTube](https://youtu.be/zJJldJYMxVU) and "3.2.3 Exponential Coordinates of Rotation" (2:04 and 3:43) [clip 1](https://youtu.be/v_KBHaG0mas), [clip 2](https://youtu.be/WHn9xJl43nY) | Optional, Day 5 (the derivative of $R(t)$; beyond the core) | Free. Runtimes page-displayed | Metadata checked |
| W16V9 | 3Blue1Brown, "Linear transformations and matrices". [Page](https://www.3blue1brown.com/lessons/linear-transformations) | Optional, Day 1 | Free. No runtime on the page | Metadata checked (page summary read). The columns-as-images idea and a 90-degree rotation. The page gave no YouTube link and I did not verify the video |
| W16R1 | Lynch and Park, *Modern Robotics* (free PDF, "Dec 2019 preprint of updated first edition"): section 3.1 (pp. 60-66), 3.2.1 (pp. 66-74), 3.3.1 (pp. 87-95). [PDF](https://hades.mech.northwestern.edu/images/2/25/MR-v2.pdf). Printed page = PDF page minus 20 | Core, Days 1-3 | Free | Content checked: sections 3.1 and 3.2.1 read; 3.3.1 headings only. Contains $R^\top R=I$, $\det R=1$, closure, and $R^{-1}=R^\top$ with proofs |
| W16R2 | MIT 18.03SC, "Euler's Formula, Polar Representation" (OCW title "Complex Arithmetic and Exponentials"), 5 pp. [PDF](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/6ae2bc2f86967cd3cf686b0b2e782544_MIT18_03SCF11_s6_5text.pdf) | Core, Day 4 | Free | Content checked. Multiply moduli and add angles |
| W16E1 | EleutherAI, "Rotary Embeddings: A Relative Revolution" (about 3,000 words by my estimate). [Blog](https://blog.eleuther.ai/rotary-embeddings/) | Example, Day 5 | Free | Content checked. $2\times2$ rotation blocks, a complex-number view, and a dot product that depends only on $m-n$ |
| W16E2 | Su et al., "RoFormer: Enhanced Transformer with Rotary Position Embedding". [arXiv](https://arxiv.org/abs/2104.09864) | Optional, Day 5 | Free | Metadata checked (abstract only). The body was not reviewed |

## Alternative video sources (not YouTube)

Video lectures on other platforms that can replace or supplement the YouTube portions of the same days. Nothing in this table was watched. The YouTube portions above stay the main plan.

| ID | Platform, course and link | Days it can replace, and topic | Access | Verification |
|---|---|---|---|---|
| W16A1 | Coursera (Northwestern, Lynch), "Modern Robotics, Course 1: Foundations of Robot Motion". [Course](https://www.coursera.org/learn/modernrobotics-course1) | Days 1-2: rotation matrices, angular velocities, exponential coordinates. Day 3: homogeneous transformation matrices. Videos of 2 to 6 minutes | Free to enroll; free audit not confirmed | Content checked (lesson list read). Not watched |
| W16A2 | NPTEL (IIT Kanpur), "Introduction to Robotics". [Course](https://nptel.ac.in/courses/112104298), [Lecture 03](https://nptel.ac.in/courses/112104298/lesson/85547), [Lecture 04](https://nptel.ac.in/courses/112104298/lesson/85548) | Days 1-2: Lecture 03, rotation of a vector (59:58 as displayed). Day 3: Lecture 04, rotation plus translation (58:03 as displayed) | Free audit; MP4 downloads listed (player may be YouTube-backed) | Content checked (lesson list read). Not watched |
| W16A3 | Coursera (Imperial College London), "Mathematics for Machine Learning: Linear Algebra". [Course](https://www.coursera.org/learn/linear-algebra-machine-learning) | Day 1: matrices as transformations, composition, orthogonal matrices | Free to enroll; free audit not confirmed | Content checked (lesson list read). Not watched |
| W16A4 | Coursera (Northwestern, Lynch), "Modern Robotics, Course 2: Robot Kinematics". [Course](https://www.coursera.org/learn/modernrobotics-course2) | Day 5 partly: chaining frames, product of exponentials | Free to enroll; free audit not confirmed | Content checked (syllabus read). Not watched |
| W16A5 | Coursera (Packt, Advanced Game Math - Affine Transformations). [Course](https://www.coursera.org/learn/packt-advanced-game-math-affine-transformations-jhnbc). Lectures: Module 1: "Homogeneous Coordinates" (5 min), "Transformations" (8 min), "Translation" (20 min), "Rotation" (17 min), "Affine Transformations" (17 min), "Quaternions" (18 min), "Extracting the Rotation Axis and Angle" (11 min). | Days 1-3: rotation, homogeneous coordinates, composition (Unity game framing) | Paid only: the page says the course is open only to learners who have paid or have financial aid | Content checked (lecture titles and durations from the course page). Not watched |
| W16A6 | Coursera (University of Sydney, Introduction to Linear Algebra). [Course](https://www.coursera.org/learn/introduction-to-linear-algebra). Lectures: Module 4: "Introduction to linear transformations (a)" (21 min), "(b)" (17 min), "(c)" (12 min). | Day 1: rotation, dilation and reflection matrices in the plane (no 3D or homogeneous coordinates). Same course as W15A6 | Enroll free; materials need a paid Certificate or trial | Content checked (module description and lecture durations read). Not watched |
| W16A7 | Coursera (Universita di Napoli Federico II, Siciliano, Robotics Foundations I - Robot Modelling). [Course](https://www.coursera.org/learn/robotics-foundations-robot-modelling). Lectures: Module 2 videos: "Euler angles" (8 min), "Angle and Axis" (8 min), "Direct Kinematics" (6 min), "Denavit-Hartenberg Convention" (7 min). The rotation matrix and homogeneous transformations are readings (25 min each), not videos. | Days 2 and 5: Euler angles, axis-angle, chains of poses | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |
| W16A8 | Coursera (National Taiwan University, Lin, Robotics (1) (taught in Traditional Chinese)). [Course](https://www.coursera.org/learn/robotics1). Lectures: "1-4_Rotation Matrix 1" (14 min), "1-4_Rotation Matrix 2" (10 min), "1-4_Rotation Matrix 3" (14 min), "2-3_Euler Angles 1" (9 min), "2-3_Euler Angles 2" (10 min), "2-6_Trans Matrix" (18 min). | Days 1-3: rotation matrices, Euler angles, transformation matrix. Chinese language; the page does not use the word "homogeneous" | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |
| W16A9 | Coursera (University of Rochester, Fundamentals of Audio and Music Engineering: Part 1). [Course](https://www.coursera.org/learn/audio-engineering). Lectures: Module 3: "Complex Numbers and Arithmetic" (10 min), "Complex Exponentials and Eulers Formula" (12 min), "Phasors" (9 min). | Day 4: Euler's formula (phasor framing; rotation is not named in the titles) | Enroll free; materials need a paid Certificate or trial (the page says included with Coursera Plus) | Content checked (lecture titles and durations from the course page). Not watched |
| W16A10 | Coursera (Board Infinity, Deep Learning: Advanced Backbones and Efficient GPU Training). [Course](https://www.coursera.org/learn/deep-learning-advanced-backbones-and-efficient-gpu-training). Lectures: Module 2: "Why Position Encoding Matters" (8 min), "RoPE Explained Intuitively" (9 min). | Day 5: rotary embeddings (titles only; unclear whether the 2D rotation algebra is shown) | Enroll free; materials need a paid Certificate or trial | Metadata checked (title only). Not watched |
| W16A11 | Coursera (Edureka, Transformer Architectures and Multimodal Models). [Course](https://www.coursera.org/learn/transformer-architectures-multimodal-models). Lectures: Module 2: "Sinusoidal and RoPE Encodings" (3 min), "Demonstration: RoPE Implementation" (7 min). | Day 5: rotary embeddings (short, implementation-oriented; the page never says "rotary") | Enroll free; materials need a paid Certificate or trial | Metadata checked (title only). Not watched |

**Solved practice.** *Modern Robotics* [practice exercises with solutions](https://hades.mech.northwestern.edu/images/e/ef/MR_practice_exercises.pdf) (Chapter 3 solutions begin on p. 25): use Practice 3.1 (frame composition with transposes), 3.8 ($R_{ab}$ applied to a point), and 3.13 (transforms in a robot scene); skip 3.2 to 3.7 and 3.9 to 3.12 (twists and screws). I read the questions and solution 3.1 only. The book's own Chapter 3 exercises (section 3.8, p. 114) have no free answer key. MIT 18.06SC session problems with solutions: session 2.4 ([problems](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/resources/mit18_06scf11_ses2-4prob/), [solutions](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/resources/mit18_06scf11_ses2-4sol/)) and session 2.8 ([problems](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/resources/mit18_06scf11_ses2-8prob/), [solutions](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/resources/mit18_06scf11_ses2-8sol/)) (content checked, about 2 problems each, so a thin set).

**Known gaps.** No university video covers rotation as complex multiplication; the best combination is the 18.03SC notes plus the 18.06 Lecture 21 segment. The UCSD runtimes are not shown, so I could not verify them. The *Modern Robotics* Chapter 3 playlist totals 40:35 and is engineering framed. I rejected MIT's Tedrake manipulation notes (graduate level, no homogeneous coordinates), the Bonn (Stachniss) pages (slides without video links), and the Berkeley CS184 pages (slides only). Coursera's *Modern Robotics* Course 1 covers Chapters 2 and 3, but I did not verify what access is free.

## Week 16. Daily study: Days 1-3

### Day 1 Two-Dimensional Rotation and Orthogonal Matrices

**Watch:** W16V1 and W16V3 (0:00 to about 25:00). **Read:** W16R1 (section 3.1 and the start of 3.2.1). Practice: MR practice exercise 3.1.

**Task.** Let $R(\theta)=\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix}$. (a) Write $R(90^\circ)$ and apply it to $(1,0)^\top$ and $(0,1)^\top$. (b) Show $R(\theta)^\top R(\theta)=I$ and find $\det R(\theta)$. (c) Check numerically that $R(30^\circ)R(60^\circ)=R(90^\circ)$. (d) Find $R(30^\circ)(1,0)^\top$ and confirm its length is $1$.

**Check.** (a) $R(90^\circ)=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$; $(1,0)^\top\mapsto(0,1)^\top$ and $(0,1)^\top\mapsto(-1,0)^\top$. (b) The diagonal entries of $R^\top R$ are $\cos^2\theta+\sin^2\theta=1$ and the off-diagonal entries are $-\cos\theta\sin\theta+\sin\theta\cos\theta=0$; $\det R=\cos^2\theta+\sin^2\theta=1$. (c) The product equals $R(90^\circ)$, so angles add. (d) $(\tfrac{\sqrt3}2,\tfrac12)^\top$ with length $\sqrt{\tfrac34+\tfrac14}=1$.

**Keep:** The conditions $R^\top R=I$ and $\det R=1$ and the sentence "rotations preserve length and angle".

### Day 2 Rotations in Three Dimensions and Non-Commutativity

**Watch:** W16V5 (three UCSD videos; stop at 60 minutes). **Read:** W16R1 (section 3.2.1, pp. 68-74). Practice: MR practice exercise 3.8.

**Task.** Let $R_x(\theta)=\begin{pmatrix}1&0&0\\0&\cos\theta&-\sin\theta\\0&\sin\theta&\cos\theta\end{pmatrix}$ and $R_z(\theta)=\begin{pmatrix}\cos\theta&-\sin\theta&0\\\sin\theta&\cos\theta&0\\0&0&1\end{pmatrix}$. (a) Apply $R_x(90^\circ)R_z(90^\circ)$ and then $R_z(90^\circ)R_x(90^\circ)$ to $e_1=(1,0,0)^\top$. (b) What do the two results say about the order of rotations? (c) Compute $\det R_x(\theta)$ and say what property of a rotation it expresses.

**Check.** (a) $R_x(90^\circ)R_z(90^\circ)e_1=(0,0,1)^\top$, because $R_z$ first sends $e_1$ to $e_2$ and then $R_x$ sends $e_2$ to $e_3$. The other order gives $(0,1,0)^\top$: $R_x$ leaves $e_1$ fixed, then $R_z$ sends it to $e_2$. (b) The results differ, so three-dimensional rotations do not commute; the order of the factors matters. (c) $\det R_x(\theta)=\cos^2\theta+\sin^2\theta=1$, which says a rotation preserves orientation (no reflection).

**Keep:** The statement that matrix products are applied right to left and the example of non-commutativity.

### Day 3 Homogeneous Transformation Matrices

**Watch:** W16V2 and W16V6. **Read:** W16R1 (section 3.3.1, pp. 87-95). Practice: MR practice exercise 3.13.

**Task.** In the plane, let $T=\begin{pmatrix}0&-1&2\\1&0&1\\0&0&1\end{pmatrix}$, which rotates by $90^\circ$ and then translates by $(2,1)$. (a) Apply $T$ to the point $(1,0)$ written as $(1,0,1)^\top$. (b) Find $T^{-1}$ in the form $\begin{pmatrix}R^\top&-R^\top p\\0&1\end{pmatrix}$ and check that $T^{-1}$ sends the result of (a) back. (c) Let $T_2$ translate by $(3,0)$. Compare $T\,T_2$ and $T_2\,T$ applied to the origin $(0,0,1)^\top$.

**Check.** (a) $R(1,0)+p=(0,1)+(2,1)=(2,2)$. (b) $T^{-1}=\begin{pmatrix}0&1&-1\\-1&0&2\\0&0&1\end{pmatrix}$ and $T^{-1}(2,2,1)^\top=(1,0,1)^\top$. (c) $T\,T_2(0,0,1)^\top=(2,4,1)^\top$ (translate then rotate and shift), while $T_2\,T(0,0,1)^\top=(5,1,1)^\top$; the order changes the result.

**Keep:** The block form $\begin{pmatrix}R&p\\0&1\end{pmatrix}$ and its inverse.

## Week 16. Daily study: Days 4-6

### Day 4 Rotation as Complex Multiplication and Eigenvalues $e^{\pm i\theta}$

**Watch:** W16V4. **Read:** W16R2. Practice: 18.06SC session 2.8 problems and solutions.

**Task.** (a) Compute $(3+4i)\cdot i$ and compare with applying $R(90^\circ)$ to $(3,4)^\top$. (b) Compute $(1+i)e^{i\pi/6}$ and compare with $R(30^\circ)(1,1)^\top$. (c) For $R(60^\circ)$ find the trace, the determinant, and the eigenvalues. (d) Explain in one sentence why a rotation by an angle other than $0$ or $180^\circ$ has no real eigenvector.

**Check.** (a) $-4+3i$, and $R(90^\circ)(3,4)^\top=(-4,3)^\top$. (b) $0.366+1.366i$, and $R(30^\circ)(1,1)^\top=(0.366,1.366)^\top$. (c) Trace $2\cos60^\circ=1$, determinant $1$, and the eigenvalues solve $\lambda^2-\lambda+1=0$, giving $\tfrac12\pm\tfrac{\sqrt3}2i=e^{\pm i\pi/3}$. (d) A real eigenvector would be a direction left unchanged by the rotation, and no direction is, so the eigenvalues must be complex.

**Keep:** The identification of the point $(x,y)$ with $x+iy$, in which $R(\theta)$ is multiplication by $e^{i\theta}$.

### Day 5 Rotary Embeddings and Pose Chains

**Watch:** W16V7 (optional; W16V8 for the link to Week 5's chain rule). **Read:** W16E1. Practice: MR practice exercises 3.1, 3.8, and 3.13 if not already done.

**Task.** (a) Rotary embeddings rotate a query $q$ at position $m$ by $R(m\theta)$ and a key $k$ at position $n$ by $R(n\theta)$. Show that $(R(m\theta)q)\cdot(R(n\theta)k)=q^\top R((n-m)\theta)k$. (b) With $\theta=30^\circ$, $q=(1,0)^\top$, $k=(1,1)^\top$, evaluate the dot product for $(m,n)=(3,1)$, $(5,3)$, $(2,2)$, and $(4,0)$. (c) A two-link planar arm has links of length $1$. Joint $1$ rotates by $90^\circ$ and joint $2$ by $-90^\circ$. Using homogeneous transforms $T_i=\mathrm{Rot}(\phi_i)\cdot\mathrm{Trans}(1,0)$, find the hand position $T_1T_2(0,0,1)^\top$.

**Check.** (a) $(R(m\theta)q)^\top R(n\theta)k=q^\top R(m\theta)^\top R(n\theta)k=q^\top R((n-m)\theta)k$. (b) $(3,1)$ and $(5,3)$ both have $n-m=-2$ and give $1.366$; $(2,2)$ gives $1.000$; $(4,0)$ gives $0.366$. (c) $T_2$ sends the origin to $(1,0)$; $T_1$ rotates this by $90^\circ$ to $(0,1)$ and translates by $(1,0)$, so the hand is at $(1,1)$.

**Keep:** The identity in (a) and the pose-chain order "last link first".

### Day 6 Geometry Checkpoint

Closed notes. No new video. Repair path: if (a) fails, redo Day 1; (b), Day 3; (c), Day 4; (d), Day 5; then retry a different problem of the same type.

**Task.** (a) Find $R(45^\circ)(1,0)^\top$. (b) Apply $T=\begin{pmatrix}R(90^\circ)&p\\0&1\end{pmatrix}$ with $p=(1,0)^\top$ to the point $(1,1)$. (c) Compute $(1+2i)\cdot i$. (d) With $\theta=30^\circ$, $q=(1,0)^\top$, $k=(1,1)^\top$, evaluate the rotary dot product for $m=n=2$ and for $m=4$, $n=0$.

**Check.** (a) $(\tfrac{\sqrt2}{2},\tfrac{\sqrt2}2)^\top\approx(0.707,0.707)^\top$. (b) $R(1,1)+p=(-1,1)+(1,0)=(0,1)$. (c) $-2+i$. (d) $1.000$ and $\tfrac{\sqrt3-1}{2}\approx0.366$.

**Keep:** Corrected answers, with the failed step named.

---
