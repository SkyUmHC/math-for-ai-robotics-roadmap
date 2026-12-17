# Week 5. Multivariable Calculus

18 hours in six sessions. Load: medium. Builds on: Week 4 (linear and quadratic approximation), Week 3 (matrices, least squares, symmetric matrices).

## Why this week matters

**Why learn it.** Training a model means moving downhill on a function of millions of variables, and a robot arm's motion is governed by how its joints affect its hand. Both are derivatives of functions of many variables.

**Where it is used.** The loss surface of a neural network, the Jacobian of a robot arm, and the normal density used in statistics.

## Overall purpose

Extend the approximation idea to functions of many variables. Students learn partial derivatives and the tangent-plane approximation, the gradient and its geometric meaning, the chain rule as a product of Jacobian matrices, the Hessian and the second-order Taylor expansion with the second derivative test, and double integrals with polar coordinates and the change-of-variables factor. The week ends with the Gaussian integral $\int e^{-x^2}dx=\sqrt\pi$, which is the reason the normal density has the constant $1/\sqrt{2\pi}$. Week 3's least squares returns as a bridge problem: the gradient of $\|Ax-b\|^2$ is $2A^\top(Ax-b)$, which vanishes exactly at the normal equations. Week 6 turns this into matrix calculus and backpropagation; Weeks 9 and 11 reuse the Hessian and the Gaussian integral.

**Scope and fit:** MIT 18.02SC (Auroux) is the video spine, so the week uses one course throughout. The Hessian and the second-order Taylor expansion are missing from the 18.02SC videos (its second-derivative-test clips mention neither), so the 18.S096 notes by Edelman and Johnson fill the gap; those notes assume 18.06 and 18.02. Line and surface integrals, vector fields, and Stokes-type theorems are outside this week.

## Connecting the mathematics to examples

- **Loss surfaces and gradients.** A model's loss is a function of many parameters; the gradient points in the direction of steepest increase (Day 2).
- **Robot arm Jacobian.** The map from joint angles to hand position has a Jacobian matrix; its determinant says when a configuration loses a direction of motion. The Columbia note is assigned for its first page only (Day 2).
- **Hessian and weight damage.** If a weight changes by a small amount $\delta u$, the loss changes by about $\tfrac12h\,\delta u^2$, where $h$ is a diagonal Hessian entry. LeCun's pruning paper uses this; the same argument is the starting point of quantization error analysis, which is this roadmap's own link (Day 3).
- **The normal density.** The constant $1/\sqrt{2\pi}$ comes from the polar-coordinates trick in Day 5.

## Resources

All pages inspected on 13 December 2026. All 18.02SC session pages are free (CC BY-NC-SA) under `https://ocw.mit.edu/courses/18-02sc-multivariable-calculus-fall-2010/pages/`; none displays a runtime, so runtimes are not verified and the learner should check the player length and drop recitation videos when a day runs over. "Content checked" means the text was read, not that a video was watched.

| ID | Resource and assigned portion | Role | Access and runtime | Verification |
|---|---|---|---|---|
| W05V1 | 18.02SC (Auroux), Session 26, "Partial Derivatives". [Session page](https://ocw.mit.edu/courses/18-02sc-multivariable-calculus-fall-2010/pages/2.-partial-derivatives/part-a-functions-of-two-variables-tangent-approximation-and-optimization/session-26-partial-derivatives/) | Core, Day 1 (clip and recitation) | Free. Runtime not verified | Metadata checked (clip, recitation, reading, problems and solutions listed) |
| W05V2 | 18.02SC Session 27, "Approximation Formula", [session page](https://ocw.mit.edu/courses/18-02sc-multivariable-calculus-fall-2010/pages/2.-partial-derivatives/part-a-functions-of-two-variables-tangent-approximation-and-optimization/session-27-approximation-formula/); [clip page](https://ocw.mit.edu/courses/18-02sc-multivariable-calculus-fall-2010/resources/clip-approximation-formula/) | Core, Day 1 | Free. Runtime not verified | Metadata checked. The clip is from 18.02 Fall 2007 Lecture 9, with an English transcript |
| W05V3 | 18.02SC Session 32, "Total Differentials and the Chain Rule", [session page](https://ocw.mit.edu/courses/18-02sc-multivariable-calculus-fall-2010/pages/2.-partial-derivatives/part-b-chain-rule-gradient-and-directional-derivatives/session-32-total-differentials-and-the-chain-rule/) | Core, Day 2 (clip) | Free. Runtime not verified | Metadata checked |
| W05V4 | 18.02SC Session 34, "The Chain Rule with More Variables", [session page](https://ocw.mit.edu/courses/18-02sc-multivariable-calculus-fall-2010/pages/2.-partial-derivatives/part-b-chain-rule-gradient-and-directional-derivatives/session-34-the-chain-rule-with-more-variables/) | Core, Day 2 (clip; recitation optional) | Free. Runtime not verified | Metadata checked |
| W05V5 | 18.02SC Session 35, "Gradient: Definition, Perpendicular to Level Curves", [session page](https://ocw.mit.edu/courses/18-02sc-multivariable-calculus-fall-2010/pages/2.-partial-derivatives/part-b-chain-rule-gradient-and-directional-derivatives/session-35-gradient-definition-perpendicular-to-level-curves/) | Core, Day 2 (clip) | Free. Runtime not verified | Metadata checked |
| W05V6 | 18.02SC Session 30, "Second Derivative Test" (clips "Quadratic Example" and "Second Derivative Test"), [session page](https://ocw.mit.edu/courses/18-02sc-multivariable-calculus-fall-2010/pages/2.-partial-derivatives/part-a-functions-of-two-variables-tangent-approximation-and-optimization/session-30-second-derivative-test/) | Core, Day 3 | Free. Runtime not verified | Metadata checked. The page does not mention the Hessian |
| W05V7 | MIT 18.S096 (Edelman and Johnson), Lecture 7 Part 2, "Second Derivatives, Bilinear Forms, and Hessian Matrices". [Page](https://ocw.mit.edu/courses/18-s096-matrix-calculus-for-machine-learning-and-beyond-january-iap-2023/resources/ocw_18s096_lecture07-part2_2023feb01_mp4/) | Optional, Day 3 | Free. Runtime not verified | Metadata checked. States that the second derivative is a bilinear form and the Hessian is symmetric. May be heavy |
| W05V8 | 18.02SC Session 48, "Examples of Double Integration", [session page](https://ocw.mit.edu/courses/18-02sc-multivariable-calculus-fall-2010/pages/3.-double-integrals-and-line-integrals-in-the-plane/part-a-double-integrals/session-48-examples-of-double-integration/) | Core, Day 4 (clip; recitation "Regions of Integration" optional) | Free. Runtime not verified | Metadata checked |
| W05V9 | 18.02SC Session 50, "Double Integrals in Polar Coordinates", [session page](https://ocw.mit.edu/courses/18-02sc-multivariable-calculus-fall-2010/pages/3.-double-integrals-and-line-integrals-in-the-plane/part-a-double-integrals/session-50-double-integrals-in-polar-coordinates/) | Core, Day 4 (clip and recitation) | Free. Runtime not verified | Metadata checked |
| W05V10 | 18.02SC Session 53, "Change of Variables", [session page](https://ocw.mit.edu/courses/18-02sc-multivariable-calculus-fall-2010/pages/3.-double-integrals-and-line-integrals-in-the-plane/part-a-double-integrals/session-53-change-of-variables/); [clip](https://ocw.mit.edu/courses/18-02sc-multivariable-calculus-fall-2010/resources/clip-change-of-variables/) | Core, Day 5 | Free. Runtime not verified | Metadata checked. The session page does not mention the Jacobian determinant; the reading does |
| W05V11 | 18.02SC Session 54, "Example: Polar Coordinates", [session page](https://ocw.mit.edu/courses/18-02sc-multivariable-calculus-fall-2010/pages/3.-double-integrals-and-line-integrals-in-the-plane/part-a-double-integrals/session-54-example-polar-coordinates/); and the video [Integral of $e^{-x^2}$](https://ocw.mit.edu/courses/18-02sc-multivariable-calculus-fall-2010/resources/integral-of-exp-x-sup-2-sup/) | Core, Day 5 | Free. Runtime not verified | Metadata checked. The resource page lists the $e^{-x^2}$ item as a lecture video with no description; its content was not checked |
| W05R1 | MIT 18.S096 notes chapter 2, "Derivatives as Linear Operators", sections 2.3-2.5 (PDF pp. 4-9). [PDF](https://ocw.mit.edu/courses/18-s096-matrix-calculus-for-machine-learning-and-beyond-january-iap-2023/mit18_s096iap23_lec02.pdf) | Core, Day 2 | Free | Content checked. Gradient is a column vector with the shape of $x$; Jacobian is $m\times n$; the chain rule is a Jacobian product |
| W05R2 | 18.S096 notes chapter 12, "Second Derivatives, Bilinear Maps, and Hessian Matrices": section 12.1 (p. 1), 12.3 quadratic approximation (p. 6), 12.4.3 (p. 8); skip 12.2. [PDF](https://ocw.mit.edu/courses/18-s096-matrix-calculus-for-machine-learning-and-beyond-january-iap-2023/mit18_s096iap23_lec12.pdf) | Core, Day 3 | Free | Content checked. Gives $f(x+\delta x)=f+f'[\delta x]+\tfrac12f''[\delta x,\delta x]$ and the symmetric Hessian |
| W05R3 | MIT 18.02 (Fall 2007), "SD. Second Derivative Test" (5 pp.). [PDF](https://www.ocw.mit.edu/courses/18-02-multivariable-calculus-fall-2007/8ba72b6c820c6d1966c7894124070f0a_2nd_derivative.pdf) | Core, Day 3 | Free | Content checked in part. States the test with $A$, $B$, $C$ and $AC-B^2$; the part read does not name the Hessian |
| W05R4 | 18.02SC notes, "Changing Variables in Multiple Integrals" (4 pp., section 1 and polar). [PDF](https://ocw.mit.edu/courses/18-02sc-multivariable-calculus-fall-2010/53cab862607d9ad1abdab1a10013be9e_MIT18_02SC_MNotes_cv1.pdf) | Core, Days 4-5 | Free | Content checked. Polar $dA=r\,dr\,d\theta$ and the Jacobian determinant |
| W05R5 | 18.02SC Session 54 notes, "The area element" (2 pp.). [PDF](https://ocw.mit.edu/courses/18-02sc-multivariable-calculus-fall-2010/78a094df09c1690c6751d789acb0432a_MIT18_02SC_MNotes_cv2.pdf) | Clarification, Day 5 | Free | Content checked |
| W05E1 | Peter Allen, Columbia CS 4733, "Kinematic Singularities and Jacobians" (9 pp.; assign page 1 or 2). [PDF](https://www.cs.columbia.edu/~allen/F15/NOTES/jacobians.pdf) | Example, Day 2 | Free | Content checked, page 1 only. A 2-link polar manipulator with $x=r\cos\theta$, $y=r\sin\theta$. Engineering flavoured |
| W05E2 | LeCun, Denker, and Solla, "Optimal Brain Damage" (NIPS 1989), section 2 only (about 1.5 pp.). [PDF](https://papers.nips.cc/paper/1989/file/6c9882bbac1c7093bd25041881277658-Paper.pdf) | Example, Day 3 | Free | Content checked, section 2. Gives $\Delta E\approx\tfrac12\sum h_{ii}\delta u_i^2$ under diagonal, extremal, and quadratic approximations. The paper is about pruning; the quantization link is this roadmap's own |

## Alternative video sources (not YouTube)

Video lectures on other platforms that can replace or supplement the YouTube portions of the same days. Nothing in this table was watched. The YouTube portions above stay the main plan.

| ID | Platform, course and link | Days it can replace, and topic | Access | Verification |
|---|---|---|---|---|
| W05A1 | Coursera (Imperial College London), "Mathematics for Machine Learning: Multivariate Calculus". [Course](https://www.coursera.org/learn/multivariate-calculus-machine-learning) | Day 1: partial derivatives, linearisation. Day 2: Jacobian, multivariate chain rule. Day 3: Hessian, multivariate Taylor, regression | Free to enroll; free audit not confirmed | Content checked (lesson list read). Not watched |
| W05A2 | Coursera (DeepLearning.AI), "Calculus for Machine Learning and Data Science". [Course](https://www.coursera.org/learn/machine-learning-calculus) | Day 1: tangent planes, partial derivatives. Day 2: gradients. Day 3: second derivative, Hessian, least squares by gradient descent | Enroll free; materials need a paid Certificate or trial | Content checked (lesson list read). Not watched |
| W05A3 | NPTEL (IIT Roorkee), "Multivariable Calculus". [Course](https://nptel.ac.in/courses/111107108) | Days 1-3: partial derivatives, chain rule, tangent planes, extreme values, Taylor. Days 4-5: multiple integrals, change of variables. No Gaussian integral lecture was confirmed | Free audit; MP4 downloads listed (player may be YouTube-backed) | Content checked (lesson list read). Not watched |
| W05A4 | Coursera (HKUST, Chasnov), "Vector Calculus for Engineers". [Course](https://www.coursera.org/learn/vector-calculus-engineers) | Day 4: double and triple integrals. Day 5: change of variables (Jacobian) | Enroll free; materials need a paid Certificate or trial | Content checked (lesson list read). Not watched |
| W05A5 | Coursera (Johns Hopkins, Foundational Mathematics for AI). [Course](https://www.coursera.org/learn/foundational-mathematics-for-ai). Lectures: Module 12: "Partial Derivatives" (24 min), "Directional Derivatives and the Gradient" (23 min). | Day 2: directional derivative and gradient. The same 23-minute title appears in the JHU course "Calculus through Data & Modeling: Differentiation Rules" | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |
| W05A6 | Coursera (University of Colorado Boulder, Integral Calculus and Numerical Analysis for Data Science). [Course](https://www.coursera.org/learn/integral-calculus-and-numerical-analysis-for-data-science). Lectures: Module 4: "Directional Derivatives with example" (6 min), "Gradient Vectors & Steepest Descent" (9 min). | Day 2: directional derivative, steepest descent (short, example-driven) | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |

**Solved practice.** 18.02SC Problem Set 4 (Unit 2A: least squares, tangent approximation, second derivative test): [problems](https://ocw.mit.edu/courses/18-02sc-multivariable-calculus-fall-2010/resources/mit18_02sc_pset4/), [solutions](https://ocw.mit.edu/courses/18-02sc-multivariable-calculus-fall-2010/resources/mit18_02sc_pset4sol/), with [supplemental problems](https://ocw.mit.edu/courses/18-02sc-multivariable-calculus-fall-2010/resources/mit18_02sc_supprob2/) and [supplemental solutions](https://ocw.mit.edu/courses/18-02sc-multivariable-calculus-fall-2010/resources/mit18_02sc_supprobsol2/) (metadata checked). Problem Set 5 (chain rule and gradient): [page](https://ocw.mit.edu/courses/18-02sc-multivariable-calculus-fall-2010/pages/2.-partial-derivatives/part-b-chain-rule-gradient-and-directional-derivatives/problem-set-5/), [problems](https://ocw.mit.edu/courses/18-02sc-multivariable-calculus-fall-2010/resources/mit18_02sc_pset5/), [solutions](https://ocw.mit.edu/courses/18-02sc-multivariable-calculus-fall-2010/resources/mit18_02sc_pset5sol/); I did not open the problem files. Problem Set 7 (double integrals, polar, change of variables): [page](https://ocw.mit.edu/courses/18-02sc-multivariable-calculus-fall-2010/pages/3.-double-integrals-and-line-integrals-in-the-plane/part-a-double-integrals/problem-set-7/), [problems](https://ocw.mit.edu/courses/18-02sc-multivariable-calculus-fall-2010/resources/mit18_02sc_pset7/), [solutions](https://ocw.mit.edu/courses/18-02sc-multivariable-calculus-fall-2010/resources/mit18_02sc_pset7sol/), [supplemental problems](https://ocw.mit.edu/courses/18-02sc-multivariable-calculus-fall-2010/resources/mit18_02sc_supprob3/), [supplemental solutions](https://ocw.mit.edu/courses/18-02sc-multivariable-calculus-fall-2010/resources/mit18_02sc_supprobsol3/) (metadata checked). Per-session problems with solutions are on the session pages. MIT 18.S096 Problem Set 1 ([problems](https://ocw.mit.edu/courses/18-s096-matrix-calculus-for-machine-learning-and-beyond-january-iap-2023/mit18_s096iap23_pset1.pdf), 3 pp.; [solutions](https://ocw.mit.edu/courses/18-s096-matrix-calculus-for-machine-learning-and-beyond-january-iap-2023/mit18_s096iap23_pset1sol.pdf), 7 pp.; content checked) fits Day 2 but is somewhat harder than 18.02SC.

**Known gaps.** The Hessian and second-order Taylor expansion are not in the 18.02SC videos, so Day 3 rests on readings and a prerequisite-heavy optional lecture. The Gaussian integral uses 18.02SC Session 54 because 18.01SC Session 65 does the bell curve by "volumes by slices", not polar coordinates; the content of the $e^{-x^2}$ video was not checked. Page counts for the Session 26, 27, and 50 readings are not verified. Khan Academy multivariable pages did not load, so none is used. Day 2 has three clips plus reading with unknown runtimes, so students may drop the recitations. Link to Week 3: the session on least squares (Session 29) is optional, and its page does not mention the normal equations; the matrix connection in Day 3 is this roadmap's own.

## Week 5. Daily study: Days 1-3

### Day 1 Partial Derivatives and the Tangent-Plane Approximation

**Watch:** W05V1 and W05V2. **Read:** the Session 26 and 27 reading PDFs (page counts not verified). Practice: Session 26 problems and solutions.

**Task.** Let $f(x,y)=x^2y+3y$. (a) Find $f_x$ and $f_y$. (b) Write the tangent-plane approximation at $(1,2)$. (c) Use it to estimate $f(1.1,1.9)$ and compare with the exact value. (d) What happens to the estimate if $x$ and $y$ move in a direction along which $f$ does not change to first order?

**Check.** (a) $f_x=2xy$, $f_y=x^2+3$. (b) $f(1,2)=8$, $f_x=4$, $f_y=4$, so $f\approx8+4(x-1)+4(y-2)$. (c) $8+0.4-0.4=8.0$; the exact value is $1.21\cdot1.9+5.7=7.999$, error $0.001$. (d) The estimate stays at $8$; such a direction is perpendicular to the gradient $(4,4)$, for example $(1,-1)$.

**Keep:** The tangent-plane formula and the sentence "partial derivatives are the slopes along the axes".

### Day 2 The Chain Rule, the Gradient, and the Jacobian

**Watch:** W05V3, W05V4, and W05V5. **Read:** W05R1 and the first page of W05E1. Practice: Session 32 problems; 18.S096 Problem Set 1, Problem 0.

**Task.** (a) For $f(x,y)=x^2+xy$ find $\nabla f$ at $(1,2)$. (b) Find the directional derivative of $f$ at $(1,2)$ along $(3,4)/5$ and the largest rate of increase at that point. (c) With $x=t$, $y=t^2$, find $\frac{d}{dt}f(x(t),y(t))$ at $t=1$ by substitution and by the chain rule. (d) For the polar map $(r,\theta)\mapsto(r\cos\theta,\,r\sin\theta)$ write the Jacobian matrix and its determinant.

**Check.** (a) $\nabla f=(2x+y,\,x)=(4,1)^\top$. (b) $(4\cdot3+1\cdot4)/5=3.2$; the maximum is $|\nabla f|=\sqrt{17}\approx4.123$. (c) $f=t^2+t^3$, so the derivative is $2t+3t^2=5$ at $t=1$; by the chain rule $(2x+y)\cdot1+x\cdot2t=3+2=5$. (d) $J=\begin{pmatrix}\cos\theta&-r\sin\theta\\\sin\theta&r\cos\theta\end{pmatrix}$ with $\det J=r$.

**Keep:** The chain rule written as a product of Jacobians and the determinant $r$ for polar coordinates, which returns in Day 4.

### Day 3 The Hessian, Second-Order Taylor, and Least Squares

**Watch:** W05V6 (and W05V7 optionally). **Read:** W05R2, W05R3, and W05E2 (section 2). Practice: Problem Set 4 problems on the second derivative test.

**Task.** (a) For $f(x,y)=x^2+xy+y^2$ find $\nabla f$ and the Hessian $H$, and decide whether $(0,0)$ is a minimum using the eigenvalues of $H$ and the test $AC-B^2$. (b) Write the second-order Taylor expansion of $g(x)=\|Ax-b\|^2$ at a point $x_0$ and say why it is exact. (c) For $A=\begin{pmatrix}1&0\\1&1\\1&2\end{pmatrix}$ and $b=(6,0,0)^\top$ compute $\nabla g$ and the Hessian at $x_0=(0,0)^\top$, then $\nabla g$ at $x=(5,-3)^\top$. (d) If one weight with $h=4$ changes by $\delta u=0.05$, estimate the change in loss.

**Check.** (a) $\nabla f=(2x+y,\,x+2y)^\top$, $H=\begin{pmatrix}2&1\\1&2\end{pmatrix}$ with eigenvalues $3$ and $1$ (both positive); $AC-B^2=4-1=3>0$ with $A=2>0$, so it is a minimum. (b) $\nabla g=2A^\top(Ax-b)$ and the Hessian is $2A^\top A$, so $g(x_0+\delta)=g(x_0)+\nabla g^\top\delta+\tfrac12\delta^\top(2A^\top A)\delta$ exactly: a quadratic equals its second-order expansion. (c) At $(0,0)$: $\nabla g=-2A^\top b=(-12,0)^\top$ and $H=\begin{pmatrix}6&6\\6&10\end{pmatrix}$; at $(5,-3)$: $\nabla g=(0,0)^\top$, which is the least-squares solution from Week 3. (d) $\tfrac12\cdot4\cdot0.05^2=0.005$.

**Keep:** The formula $\nabla\|Ax-b\|^2=2A^\top(Ax-b)$ and the check that it vanishes at the normal equations.

## Week 5. Daily study: Days 4-6

### Day 4 Double Integrals and Polar Coordinates

**Watch:** W05V8 and W05V9. **Read:** W05R4 (section 1) and the Session 50 reading. Practice: Problem Set 7 problems on double integrals and polar coordinates.

**Task.** (a) Compute $\iint_{[0,1]^2}(x+y)\,dA$. (b) Find the area of the disk of radius $2$ in polar coordinates. (c) Compute $\iint_{x^2+y^2\le1}(x^2+y^2)\,dA$ and explain the role of the factor $r$ in $dA=r\,dr\,d\theta$.

**Check.** (a) $\int_0^1\!\int_0^1(x+y)\,dy\,dx=\tfrac12+\tfrac12=1$. (b) $\int_0^{2\pi}\!\int_0^2r\,dr\,d\theta=2\pi\cdot2=4\pi\approx12.566$. (c) $\int_0^{2\pi}\!\int_0^1r^2\cdot r\,dr\,d\theta=2\pi\cdot\tfrac14=\tfrac\pi2\approx1.571$. The factor $r$ is the Jacobian determinant from Day 2: a small step $d\theta$ covers arc length $r\,d\theta$.

**Keep:** The conversion rule $dA=r\,dr\,d\theta$ and the integration limits for a disk.

### Day 5 Change of Variables and the Gaussian Integral

**Watch:** W05V10 and W05V11. **Read:** W05R4 and W05R5. Practice: Session 53 and 54 problems and solutions.

**Task.** (a) For the substitution $u=x+y$, $v=x-y$ find $\left|\frac{\partial(u,v)}{\partial(x,y)}\right|$ and say how $dA_{xy}$ and $du\,dv$ relate. (b) Find the area of the ellipse $x^2/4+y^2/9\le1$ with $x=2s$, $y=3t$. (c) Let $I=\int_{-\infty}^{\infty}e^{-x^2}dx$. Compute $I^2=\iint e^{-(x^2+y^2)}dA$ in polar coordinates and deduce $I$. (d) Deduce $\int e^{-x^2/2}dx$ and the constant that makes $e^{-x^2/2}$ a probability density.

**Check.** (a) $\det\begin{pmatrix}1&1\\1&-1\end{pmatrix}=-2$, so the absolute value is $2$ and $dA_{xy}=\tfrac12\,du\,dv$. (b) The Jacobian is $6$ and the unit disk has area $\pi$, so the area is $6\pi\approx18.85$. (c) $I^2=\int_0^{2\pi}\!\int_0^\infty e^{-r^2}r\,dr\,d\theta=2\pi\cdot\tfrac12=\pi$, so $I=\sqrt\pi\approx1.7725$. (d) With $x=\sqrt2\,u$ the integral is $\sqrt2\sqrt\pi=\sqrt{2\pi}\approx2.5066$, so the density is $\frac1{\sqrt{2\pi}}e^{-x^2/2}$ with constant $\approx0.3989$.

**Keep:** The polar-coordinates trick for $I^2$ and the density constant $\frac1{\sqrt{2\pi}}$.

### Day 6 Multivariable Calculus Checkpoint

Closed notes. No new video. Repair path: if (a) fails, redo Day 1; (b), Day 2; (c), Day 3; (d), Day 5; then retry a different problem of the same type.

**Task.** (a) For $f(x,y)=xy+y^2$ find the tangent-plane approximation at $(1,1)$ and use it for $f(1.1,0.9)$. (b) Find $\nabla f$ at $(1,1)$ and the directional derivative along $(0,1)$. (c) For $g(x)=\|Ax-b\|^2$ write $\nabla g$ and the Hessian in terms of $A$ and $b$. (d) Compute $\iint_{x^2+y^2\le4}dA$ using polar coordinates and state $\int e^{-x^2}dx$.

**Check.** (a) $f(1,1)=2$, $f_x=y=1$, $f_y=x+2y=3$, so $f\approx2+0.1-0.3=1.8$ (exact $0.99+0.81=1.80$). (b) $\nabla f=(1,3)^\top$; the directional derivative along $(0,1)$ is $3$. (c) $\nabla g=2A^\top(Ax-b)$ and $H=2A^\top A$. (d) $4\pi$; $\sqrt\pi$.

**Keep:** Corrected answers, with the failed step named.

---
