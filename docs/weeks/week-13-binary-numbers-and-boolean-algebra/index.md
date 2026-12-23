# Week 13. Binary Numbers and Boolean Algebra

18 hours in six sessions. Load: light. Builds on: Week 1 (sets, logic, number bases), Week 4 (how a computer stores numbers), Week 6 (the quantizer grid).

## Why this week matters

**Why learn it.** A machine stores numbers as bits and computes with logic gates. Students must know what those bits can hold, what happens at the edge of the range, and how a few logic rules add two numbers.

**Where it is used.** Integer ranges for low-bit weights, overflow, and the logic circuits inside chips.

## Overall purpose

Cover two pieces of finite mathematics: binary numbers and Boolean algebra. Students convert between binary, decimal, and hexadecimal, represent signed integers in two's complement and predict overflow, verify and use the laws of Boolean algebra, simplify expressions and draw them as logic gates, and finally join the two topics by building binary addition from gates.

**Scope and fit:** MIT 6.004 supplies short videos on binary encodings and logic, and Crash Course Computer Science supplies animated videos on logic and on addition. The readings come from UC Berkeley CS 61C, the Nand2Tetris book, and *Mathematics for Computer Science*. Circuit design beyond the adder, instruction sets, relational algebra, graphs, counting, and optimal assignment are outside this week.

## Connecting the mathematics to examples

- **Integer ranges for quantized weights.** An 8-bit signed integer holds $-128$ to $127$. Day 2 quantizes three numbers with a scale and checks that the rounding error is at most half the scale (the Week 6 quantizer, now with its integer range).
- **Bits and logic in chips.** A Boolean function is a truth table (Day 3). Majority and exclusive-or are the two parts of a binary adder (Day 5).

## Resources

The MIT and reading rows were inspected on 13 December 2026; the Crash Course titles and the adder section of the Nand2Tetris chapter were checked on 23 December 2026. Video content was not watched.

| ID | Resource and assigned portion | Role | Access and runtime | Verification |
|---|---|---|---|---|
| W13V1 | MIT 6.004 (Spring 2017), 1.2.5 "Fixed-length Encodings". [YouTube](https://www.youtube.com/watch?v=cVEj5p9GiBA); [OCW unit page](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c1/c1s2/) | Core, Day 1 | Free. 5:51 | Metadata checked |
| W13V2 | MIT 6.004, 1.2.6 "Signed Integers: 2's complement" ([YouTube](https://www.youtube.com/watch?v=RbJV-g9Lob8)) and 1.2.12 worked examples on [representation](https://www.youtube.com/watch?v=m_G3z-C1C2g) and [addition](https://www.youtube.com/watch?v=ydboHy_yNts) | Core, Day 2 | Free. About 15 minutes | Metadata checked |
| W13V3 | Crash Course Computer Science #3, "Boolean Logic & Logic Gates". [YouTube](https://www.youtube.com/watch?v=gI-qXk7XojA) | Core, Day 3 | Free. Runtime not verified | Metadata checked (title). Animated |
| W13V4 | MIT 6.004, 4.2.1 "Sum of Products" ([OCW page](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/resources/sum-of-products-9-38-/)), 4.2.2 [Useful Logic Gates](https://www.youtube.com/watch?v=3YjMdixww4c), 4.2.4 [Logic Simplification](https://www.youtube.com/watch?v=r6Tk1-jZxzg), 4.2.8 [worked examples on truth tables](https://www.youtube.com/watch?v=VHVsCE9XmQk); optional 4.2.5 [Karnaugh Maps](https://www.youtube.com/watch?v=VdRC2raV8fA) | Core, Day 4 | Free. About 25 minutes without the optional part | Metadata checked |
| W13V5 | Crash Course Computer Science #5, "How Computers Calculate - the ALU". [YouTube](https://www.youtube.com/watch?v=1I5ZMmrOfnA) | Core, Day 5 | Free. Runtime not verified | Metadata checked (title). Animated |
| W13V6 | Crash Course Computer Science #4, "Representing Numbers and Letters with Binary". [YouTube](https://www.youtube.com/watch?v=1GSjbWt0c9M) | Optional, Day 1 opener | Free. Runtime not verified | Metadata checked (title). Animated |
| W13R1 | UC Berkeley CS 61C course notes, "Binary, Decimal, Hexadecimal". [Page](https://notes.cs61c.org/content/number-rep/binary-decimal-hex) | Core, Day 1 | Free | Content checked |
| W13R2 | CS 61C notes, "Integer Representations": unsigned, sign-magnitude, two's complement (range, negation, overflow). [Page](https://notes.cs61c.org/content/number-rep/integer-representations) | Core, Day 2 | Free | Content checked. It does not cover sign extension |
| W13R3 | Nisan and Schocken, *The Elements of Computing Systems* (Nand2Tetris): Chapter 2, sections 2.1 (two's complement) and 2.2.1 (half adder, full adder) ([PDF, 12 pp.](https://www.nand2tetris.org/_files/ugd/44046b_f0eaab042ba042dcb58f3e08b46bb4d7.pdf)); Chapter 1, section 1.1.1 (Boolean algebra, truth tables) ([PDF, 22 pp.](https://www.nand2tetris.org/_files/ugd/44046b_f2c9e41f0b204a34ab78be0ae4953128.pdf)). [Course page](https://www.nand2tetris.org/course) | Core, Days 2, 3, and 5 | Free chapter PDFs | Content checked |
| W13R4 | Lehman, Leighton, Meyer, *Mathematics for Computer Science* (2018 ed.), sections 3.3-3.4 (pp. 54-62). [Free PDF](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf) | Core, Days 3 and 4 | Free | Content checked (table of contents and printed pages) |
| W13E1 | Maarten Grootendorst, "A Visual Guide to Quantization": integer ranges, scale and zero point. [Page](https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-quantization) | Optional, example only | Free | Content checked |

## Alternative video sources (not YouTube)

Video lectures on other platforms that can replace or supplement the YouTube portions of the same days. Nothing in this table was watched. The YouTube portions above stay the main plan.

| ID | Platform, course and link | Days it can replace, and topic | Access | Verification |
|---|---|---|---|---|
| W13A1 | NPTEL, "Digital Electronic Circuits". [Course](https://nptel.ac.in/courses/108105132), [Downloads](https://nptel.ac.in/courses/108105132/downloads) | Days 1-2: number systems, two's complement, overflow. Days 3-4: Boolean algebra, truth tables, Karnaugh maps | Free audit; MP4 downloads listed (player may be YouTube-backed) | Content checked (lesson list read). Not watched |
| W13A2 | Coursera (Hebrew University of Jerusalem), "Build a Modern Computer from First Principles: From Nand to Tetris". [Course](https://www.coursera.org/learn/build-a-computer) | Days 1-2: binary numbers, negative numbers. Days 3-4: Boolean logic and functions. Day 5: binary addition | Enroll free; materials need a paid Certificate or trial | Content checked (lesson list read). Not watched |
| W13A3 | Coursera (IIIT Hyderabad, Introduction to Computer Organization). [Course](https://www.coursera.org/learn/introduction-to-computer-organization). Lectures: Module 3: "Binary Representation and ASCII vs. Binary" (5 min), "Negative Numbers" (5 min), "2's Complement" (6 min), "2's Complement (Continued) and Example" (6 min), "Signed-Unsigned Representations" (5 min), "Sign Extension and Alternative Representation" (5 min), "Addition and Substraction" (4 min). | Days 1-2: binary and two's complement (about 36 minutes; MIPS-based; overflow is not named) | Enroll free; materials need a paid Certificate or trial (the page says included with Coursera Plus) | Content checked (lecture titles and durations from the course page). Not watched |
| W13A4 | Coursera (Universitat Autonoma de Barcelona, Digital Systems: From Logic Gates to Processors). [Course](https://www.coursera.org/learn/digital-systems). Lectures: "L0.1. Binary numeration system" (19 min), "L2.2. Boolean Algebra" (26 min), "L2.3. NAND, NOR, XOR, NXOR, TRI-STATE" (27 min). | Day 1: binary numeration. Days 3-4: Boolean algebra and gates (hardware-design framing) | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |

**Solved practice.** UC Berkeley CS 61C [Discussion 1 worksheet](https://cs61c.org/fa26/pdfs/discussions/disc01/disc01.pdf) and [solutions](https://cs61c.org/fa26/pdfs/discussions/disc01/disc01-sols.pdf) (radix conversion, two's complement, overflow) are content checked. MIT 6.004 has a Unit 1 [worksheet](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/resources/information_worksheet/) with [answers](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/resources/information_answers/) (content checked) and a Unit 4 worksheet and answers (metadata checked).

**Known gaps.** No official free Nand2Tetris lecture videos were verified, so the book chapters are used. CS 61C lecture recordings are not public. In MIT 6.004, Boolean algebra is taught through gate design, so the *Mathematics for Computer Science* sections 3.3-3.4 supply the algebraic-laws view. The two Crash Course videos were checked by title only, so preview them before class.
