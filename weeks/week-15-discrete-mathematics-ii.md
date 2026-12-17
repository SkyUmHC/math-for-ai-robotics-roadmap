# Week 15. Discrete Mathematics II

18 hours in six sessions. Load: medium. Builds on: Week 1 (sets, logic, number bases), Week 6 (the quantizer grid), Week 11 (Lagrange multipliers).

## Why this week matters

**Why learn it.** A machine stores integers in a fixed number of bits, so students must know what happens at the edge of the range. The same week covers matching tasks to workers in the best way.

**Where it is used.** Integer ranges for low-bit weights, overflow, logic circuits in chips, and assigning tasks to robots.

## Overall purpose

Cover the finite mathematics of numbers inside machines and of optimal matching. Students convert between binary and decimal, represent signed integers in two's complement and predict overflow, compute with remainders, simplify Boolean expressions, and solve a small assignment problem by the Hungarian algorithm, including the dual lower bound that proves the answer is optimal. Two's complement is shown to be arithmetic modulo $2^n$, so the number-system and modular-arithmetic days support each other.

**Scope and fit:** MIT 6.004 supplies short videos on binary encodings and logic. MIT 6.042J supplies modular arithmetic. The Hungarian algorithm uses an IIT Madras NPTEL lecture, one-page and course-note readings, and Stanford and Cornell notes for the dual bound. Circuit design, instruction sets, number-theoretic cryptography, and linear-programming theory are outside this week.

## Connecting the mathematics to examples

- **Integer ranges for quantized weights.** An 8-bit signed integer holds $-128$ to $127$. Day 1 quantizes three numbers with a scale and checks that the rounding error is at most half the scale (the Week 6 quantizer, now with its integer range).
- **Bits and logic in chips.** A Boolean function is a truth table (Day 3). Two such functions, majority and exclusive-or, are the standard small examples.
- **Matching tasks to robots and balanced expert routing.** Both are assignment problems. Day 5 shows that sending every token to its cheapest expert violates the one-token-per-expert constraint, and that the Hungarian answer repairs it at a higher cost.

## Resources

All pages inspected on 13 December 2026. Video content was not watched. Minute marks marked "est." are proportional estimates from transcript length.

| ID | Resource and assigned portion | Role | Access and runtime | Verification |
|---|---|---|---|---|
| W15V1 | MIT 6.004 (Spring 2017), Unit 1 topic videos: 1.2.5 Fixed-length Encodings (5:51), 1.2.6 Signed Integers: 2's complement (4:34), 1.2.12 Worked Examples: Two's Complement Representation (5:49) and Addition (4:58). YouTube IDs `cVEj5p9GiBA`, `RbJV-g9Lob8`, `m_G3z-C1C2g`, `ydboHy_yNts` (`https://www.youtube.com/watch?v=<ID>`). [OCW unit page](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c1/c1s2/) | Core, Day 1 | Free. About 21 minutes in total | Metadata checked |
| W15V3 | MIT 6.042J (Fall 2010), Lecture 5, "Number Theory II", about the first 60 minutes (est.): congruence, remainder arithmetic, inverses; skip the final Fermat and Euler part. [YouTube](https://www.youtube.com/watch?v=XX7ePR21Ook) | Core, Day 2 | Free. 1:18:45 | Content checked (transcript read; congruence about minute 18 est.) |
| W15V4 | MIT 6.004, Unit 4 topic videos: 4.2.1 Sum of Products (9:38), 4.2.2 Useful Logic Gates (5:56), 4.2.4 Logic Simplification (5:00), 4.2.5 Karnaugh Maps (10:58), 4.2.8 worked examples on truth tables (4:47) and Karnaugh maps (3:39). IDs `3YjMdixww4c`, `r6Tk1-jZxzg`, `VdRC2raV8fA`, `VHVsCE9XmQk`, `tjIFsdM-hBA`; 4.2.1 on [its OCW page](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/resources/sum-of-products-9-38-/). [Unit page](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c4/c4s2/) | Core, Day 3 | Free. About 40 minutes | Metadata checked. The unit's annotated slides (`pages/c4/c4s1/`) are content checked: truth tables, De Morgan, sum-of-products simplification, K-maps |
| W15V5 | NPTEL (IIT Madras), "Lec-16 Assignment Problem - Hungarian Algorithm". [YouTube](https://www.youtube.com/watch?v=BUGIhEecipE) | Core, Day 4 | Free. 1:00:16, slightly over the 60-minute budget | Metadata checked. The attribution to Prof. G. Srinivasan comes from third-party listings, and whether it states the dual bound is not verified |
| W15V6 | Tim Roughgarden (Stanford CS261, Winter 2016), "Lecture 5: Minimum-Cost Bipartite Matching". Watch about 50 minutes; where to start is not verified (prices and the Hungarian algorithm seem to come in the second half). [YouTube](https://www.youtube.com/watch?v=Wq2tkITYYHE) | Core, Day 5 | Free. 1:21:01. Assumes max-flow background from earlier lectures | Metadata checked. The notes (W15R7) are content checked |
| W15R1 | UC Berkeley CS 61C course notes, "Binary, Decimal, Hexadecimal". [Page](https://notes.cs61c.org/content/number-rep/binary-decimal-hex) | Core, Day 1 | Free | Content checked |
| W15R2 | CS 61C notes, "Integer Representations": unsigned, sign-magnitude, two's complement (range, negation, overflow). [Page](https://notes.cs61c.org/content/number-rep/integer-representations) | Core, Day 1 | Free | Content checked. It does not cover sign extension |
| W15R3 | Nisan and Schocken, *The Elements of Computing Systems* (Nand2Tetris): Chapter 2, section 2.1 (binary numbers, two's complement) ([PDF, 12 pp.](https://www.nand2tetris.org/_files/ugd/44046b_f0eaab042ba042dcb58f3e08b46bb4d7.pdf)); Chapter 1, section 1.1.1 (Boolean algebra, truth tables) ([PDF, 22 pp.](https://www.nand2tetris.org/_files/ugd/44046b_f2c9e41f0b204a34ab78be0ae4953128.pdf)). [Course page](https://www.nand2tetris.org/course) | Core, Days 1 and 3 | Free chapter PDFs | Content checked |
| W15R4 | Lehman, Leighton, Meyer, *Mathematics for Computer Science* (2018 ed.), sections 3.3-3.4 (pp. 54-62) and 9.6-9.7 (pp. 362-366). [Free PDF](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf) | Core, Days 2 and 3 | Free | Content checked (table of contents and printed pages) |
| W15R5 | UC Berkeley CS 70, Note 5, "Modular Arithmetic". [PDF, 4 pp.](https://www.eecs70.org/assets/pdf/notes/n5.pdf) | Clarification, Day 2 | Free | Content checked |
| W15R6 | Harvard Mathematics, "Hungarian method for assignment problem", one page with a worked 4x4 example. [PDF](https://legacy-www.math.harvard.edu/archive/20_fall_04/lectures/Hungarian.pdf) | Core, Day 4 | Free | Content checked. The course and instructor are not stated |
| W15R7 | Roughgarden, CS261 Lecture 5 notes, section 3 (reduced costs and invariants) and the section 4 example. [PDF, 14 pp.](https://theory.stanford.edu/~tim/w16/l/l5.pdf) | Core, Day 5 | Free | Content checked. It calls the dual variables prices and has no 3x3 example |
| W15R8 | Cornell CS 6820 (Fall 2013), "Primal-dual min-cost bipartite matching", sections 1-2: the dual lower bound $p_x+q_y\le c(x,y)$ and the dual adjustment. [PDF, 6 pp.](https://www.cs.cornell.edu/courses/cs6820/2013fa/handouts/matchings.pdf) | Core, Day 5 | Free | Content checked. It has no numeric worked example |
| W15E1 | Maarten Grootendorst, "A Visual Guide to Quantization": integer ranges, scale and zero point. [Page](https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-quantization) | Optional, example only | Free | Content checked |
| W15E2 | Lewis et al., "BASE Layers: Simplifying Training of Large, Sparse Models" (token-to-expert allocation as a linear assignment problem). [arXiv](https://arxiv.org/abs/2103.16716) | Optional, example only | Free | Content checked (abstract only) |

## Alternative video sources (not YouTube)

Video lectures on other platforms that can replace or supplement the YouTube portions of the same days. Nothing in this table was watched. The YouTube portions above stay the main plan.

| ID | Platform, course and link | Days it can replace, and topic | Access | Verification |
|---|---|---|---|---|
| W15A1 | NPTEL, "Digital Electronic Circuits". [Course](https://nptel.ac.in/courses/108105132), [Downloads](https://nptel.ac.in/courses/108105132/downloads) | Day 1: number systems, two's complement, overflow. Day 3: Boolean algebra, truth tables, Karnaugh maps | Free audit; MP4 downloads listed (player may be YouTube-backed) | Content checked (lesson list read). Not watched |
| W15A2 | NPTEL, "Fundamentals of Operations Research". [Course](https://nptel.ac.in/courses/112106134), [Downloads](https://nptel.ac.in/courses/112106134/downloads) | Day 4: Lesson 16 (Hungarian algorithm). Day 5: Lesson 17 and the duality lessons 8-9 | Free audit; MP4 downloads listed (player may be YouTube-backed) | Content checked (lesson list read). Not watched |
| W15A3 | Coursera (Hebrew University of Jerusalem), "Build a Modern Computer from First Principles: From Nand to Tetris". [Course](https://www.coursera.org/learn/build-a-computer) | Day 1: binary numbers, binary addition, negative numbers. Day 3: Boolean logic and functions | Enroll free; materials need a paid Certificate or trial | Content checked (lesson list read). Not watched |
| W15A4 | Coursera, "Number Theory and Cryptography". [Course](https://www.coursera.org/learn/number-theory-cryptography) | Day 2: modular arithmetic | Enroll free; materials need a paid Certificate or trial | Content checked (lesson list read). Not watched |
| W15A5 | Coursera (IIIT Hyderabad, Introduction to Computer Organization). [Course](https://www.coursera.org/learn/introduction-to-computer-organization). Lectures: Module 3: "Binary Representation and ASCII vs. Binary" (5 min), "Negative Numbers" (5 min), "2's Complement" (6 min), "2's Complement (Continued) and Example" (6 min), "Signed-Unsigned Representations" (5 min), "Sign Extension and Alternative Representation" (5 min), "Addition and Substraction" (4 min). | Day 1: binary and two's complement (about 36 minutes; MIPS-based; overflow is not named) | Enroll free; materials need a paid Certificate or trial (the page says included with Coursera Plus) | Content checked (lecture titles and durations from the course page). Not watched |
| W15A6 | Coursera (University of Sydney, Introduction to Linear Algebra). [Course](https://www.coursera.org/learn/introduction-to-linear-algebra). Lectures: Module 2: "Modular arithmetic" (20 min), "Mixing arithmetics" (15 min). | Day 2: modular arithmetic (a short aside in a linear algebra course) | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |
| W15A7 | Coursera (Universitat Autonoma de Barcelona, Digital Systems: From Logic Gates to Processors). [Course](https://www.coursera.org/learn/digital-systems). Lectures: "L0.1. Binary numeration system" (19 min), "L2.2. Boolean Algebra" (26 min), "L2.3. NAND, NOR, XOR, NXOR, TRI-STATE" (27 min). | Day 1: binary numeration. Day 3: Boolean algebra (hardware-design framing) | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |
| W15A8 | Coursera (National Taiwan University, Kung, Operations Research (3): Theory). [Course](https://www.coursera.org/learn/operations-research-theory). Lectures: Module 2: "2-2: Primal-dual pairs - The first example" (9 min), "2-5: Weak duality and sufficiency of optimality" (8 min), "2-6: Dual optimal solution and strong duality" (11 min), "2-10: Shadow prices" (9 min); Module 4: "4-4: Total unimodularity" (13 min), "4-7: Assignment and transshipment problems" (7 min). | Day 4: assignment as a linear program. Day 5: duality and the lower bound. The Hungarian algorithm is not named. Same course as W11A8 | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |
| W15A9 | Coursera (EDUCBA, Operational Research for Decision Optimization). [Course](https://www.coursera.org/learn/operational-research-decision-optimization). Lectures: "Introduction to Assignment Problem" (6 min), "Application and Method of Solving Assignment Problem" (10 min), and worked examples of 7 to 8 minutes each (minimization, maximization, unbalanced). | Day 4: assignment problem by hand (the description mentions the Hungarian method; no title names it; no duality) | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |
| W15A10 | Coursera (S. P. Jain Institute, Data Optimization). [Course](https://www.coursera.org/learn/data-optimization). Lectures: Module 2: "Assignment Problem" (7 min), "Assignment Problem" (2 min). | Day 4: assignment problem (Excel-based, beginner) | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |

**Solved practice.** UC Berkeley CS 61C [Discussion 1 worksheet](https://cs61c.org/fa26/pdfs/discussions/disc01/disc01.pdf) and [solutions](https://cs61c.org/fa26/pdfs/discussions/disc01/disc01-sols.pdf) (radix conversion, two's complement, overflow) are content checked. MIT 6.004 has a Unit 1 [worksheet](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/resources/information_worksheet/) with [answers](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/resources/information_answers/) (content checked) and a Unit 4 worksheet and answers (metadata checked). MIT 6.042J [recitation 5 with solutions](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/resources/mit6_042jf10_rec05_sol/) covers modular arithmetic (content checked).

**Known gaps.** No official free Nand2Tetris lecture videos were verified, so the book chapters are used. CS 61C lecture recordings are not public. No university source works a 3x3 or 4x4 Hungarian problem and states the dual lower bound in one sitting: the Day 4 and 5 tasks below do that, and the Check lines carry the answers. In MIT 6.004, Boolean algebra is taught through gate design, so the MCS sections 3.3-3.4 supply the algebraic-laws view.

## Week 15. Daily study: Days 1-3

### Day 1 Binary Numbers and Integer Formats

**Watch:** W15V1. **Read:** W15R1 and W15R2; Nand2Tetris section 2.1 in W15R3.

**Task.** (a) Convert $45$ to binary and $10110_2$ to decimal. (b) Give the range of an 8-bit two's-complement integer and the 8-bit representation of $-45$ by inverting the bits of $45$ and adding one. (c) Add $100$ and $50$ as 8-bit two's-complement numbers. What value results and why? (d) Quantize $w=(0.623,-0.468,0.0149)$ with scale $s=0.01$ by $q=\mathrm{round}(w/s)$ into 8-bit integers, dequantize, and compare each error with $s/2$.

**Check.** (a) $45=101101_2$ and $10110_2=22$. (b) $-128$ to $127$. $45=00101101$; inverting gives $11010010$; adding one gives $11010011$, which is $211-256=-45$. (c) $150$ does not fit; the result wraps to $150-256=-106$: overflow. (d) $q=(62,-47,1)$, dequantized $(0.62,-0.47,0.01)$, errors $0.003$, $0.002$, $0.0049$, all at most $0.005=s/2$.

**Keep:** The conversions, the range, the overflow case, and the rule "rounding error is at most half the scale".

### Day 2 Modular Arithmetic

**Watch:** W15V3, first hour. **Read:** W15R4 (sections 9.6-9.7); optional W15R5.

**Task.** (a) Compute $17\bmod5$ and $(-7)\bmod5$. (b) Find the inverse of $5$ modulo $13$ and check it. (c) Show that the 8-bit two's-complement pattern of $-45$ is $-45\bmod256$ and explain in one sentence why adding patterns and discarding the carry works. (d) Does $6$ have an inverse modulo $9$? Why or why not?

**Check.** (a) $2$ and $3$. (b) $5\cdot8=40=3\cdot13+1$, so the inverse is $8$. (c) $-45\bmod256=211=11010011_2$; two's-complement addition is addition modulo $2^8$. (d) No: $\gcd(6,9)=3\ne1$.

**Keep:** The four results and the sentence linking two's complement to arithmetic modulo $2^n$.

### Day 3 Boolean Algebra

**Watch:** W15V4. **Read:** W15R4 (sections 3.3-3.4) and Nand2Tetris section 1.1.1 in W15R3.

**Task.** (a) Verify De Morgan's law $\lnot(A\land B)=\lnot A\lor\lnot B$ with a truth table. (b) Simplify $(A\land B)\lor(A\land\lnot B)$. (c) Write exclusive-or $A\oplus B$ using only AND, OR, and NOT. (d) The majority function $M(A,B,C)$ is $1$ when at least two inputs are $1$. List its truth table rows that are $1$ and give a simplified sum-of-products form.

**Check.** (a) Both sides are $1$ except when $A=B=1$. (b) $A\land(B\lor\lnot B)=A$. (c) $(A\land\lnot B)\lor(\lnot A\land B)$. (d) The rows $011,101,110,111$ (numbered $3,5,6,7$) give $M=AB+AC+BC$.

**Keep:** The truth tables and one sentence on why Boolean algebra is the algebra of sets and logic from Week 1.

## Week 15. Daily study: Days 4-6

### Day 4 The Assignment Problem and the Hungarian Algorithm

**Watch:** W15V5. **Read:** W15R6.

**Task.** Costs: $C=\begin{bmatrix}4&1&3\\2&0&5\\3&2&2\end{bmatrix}$, rows are workers (or tokens) and columns are jobs (or experts). (a) Write the problem as: choose a permutation to minimise total cost. How many feasible permutations exist? (b) Subtract each row minimum, then each column minimum. Record both minimum vectors and the reduced matrix. (c) Find a largest set of independent zeros and a minimum line cover of all zeros. Is a full assignment available yet?

**Check.** (a) $3!=6$. (b) Row minima $(1,0,2)$ give $\begin{bmatrix}3&0&2\\2&0&5\\1&0&0\end{bmatrix}$; column minima $(1,0,0)$ give $\begin{bmatrix}2&0&2\\1&0&5\\0&0&0\end{bmatrix}$. (c) At most two independent zeros, for example $(1,2)$ and $(3,1)$; row $3$ and column $2$ cover all zeros with two lines, fewer than $3$, so no full assignment yet and an adjustment is needed.

**Keep:** The reduced matrix, the two independent zeros, and the two-line cover.

### Day 5 The Adjustment Step and the Dual Lower Bound

**Watch:** W15V6, about 50 minutes. **Read:** W15R8 (sections 1-2) and W15R7 (reduced costs and the example).

**Task.** (a) For the reduced matrix above, cover row $3$ and column $2$. Subtract the smallest uncovered entry from all uncovered entries and add it to the doubly covered entry. Choose three independent zeros and evaluate that assignment in the original $C$. (b) Check that $u=(2,1,2)$ and $v=(1,-1,0)$ satisfy $u_i+v_j\le C_{ij}$ for all $i,j$, find $\sum u_i+\sum v_j$, and explain why it is a lower bound on the cost of every assignment. (c) List all six permutation costs and confirm the optimum. (d) Treat $C$ as the cost of sending token $i$ to expert $j$ with one token per expert. What cost and expert choices result if each token picks its cheapest expert, and why is that not allowed?

**Check.** (a) The smallest uncovered entry is $1$. The adjusted matrix is $\begin{bmatrix}1&0&1\\0&0&4\\0&1&0\end{bmatrix}$ and the independent zeros $(1,2),(2,1),(3,3)$ cost $1+2+2=5$ in the original matrix. (b) All nine inequalities hold; $\sum u+\sum v=5+0=5$. Any assignment picks one entry per row and per column, so its cost is at least $\sum_i u_i+\sum_j v_j=5$. (c) The costs of $(1,2,3),(1,3,2),(2,1,3),(2,3,1),(3,1,2),(3,2,1)$ are $6,11,5,9,7,6$, so $5$ at $(2,1,3)$ is the unique optimum and equals the lower bound. (d) Each token's cheapest expert is expert $2$ for tokens $1$ and $2$ and expert $2$ or $3$ for token $3$, giving cost $1+0+2=3$ but sending several tokens to one expert. The balanced optimum costs $5$.

**Keep:** The adjusted matrix, the matching with its original cost, the matching lower bound, and one sentence on why the balance constraint raises the cost.

### Day 6 Discrete Mathematics II Checkpoint

Closed notes. No new video. Repair path: if (a) fails, redo Day 1; (b), Day 2; (c), Day 3; (d), Day 4 or 5; then retry a different problem of the same type.

**Task.** (a) Write $-20$ as an 8-bit two's-complement number. (b) Find $23\bmod7$ and the inverse of $3$ modulo $11$. (c) Show $A\lor(A\land B)=A$ with a truth table or the algebraic laws. (d) If $7$ is added to every entry of row $1$ of $C$, find the new minimum cost and say whether the optimal assignment changes.

**Check.** (a) $20=00010100$; invert $11101011$; add one $11101100$. (b) $2$; $3\cdot4=12=1\bmod11$, so the inverse is $4$. (c) Both sides are equal for all four input rows; algebraically $A\land(1\lor B)=A$. (d) Every assignment uses exactly one entry of row $1$, so every cost rises by $7$: the new minimum is $12$ and the optimal assignment does not change.

**Keep:** Corrected answers, with the failed step named.

---
