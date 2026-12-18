# Week 1 teaching guide

This guide is for the teacher. It assumes six sessions of three hours. Every session has the same skeleton (open, watch, read and take notes, work, check, close), and the plans below say what to do in each block and what goes on the board. The students' pages are the six day files of the week; the Task and Check lines in each day's plan block are the assessed material.

## The week at a glance

Week 1 is the entry week, with medium load. It gives every student the same working language before the heavy weeks begin. Nothing in it is deep, but everything in it is used again.

| Day | Topic | What carries forward |
|---|---|---|
| 1 | Functions, inverses, exponentials and logarithms | The product law for logarithms, used in Weeks 8, 10 and 11 |
| 2 | Trigonometry on the unit circle | Reference angles, radians, the point $(r\cos\theta,r\sin\theta)$, used in Weeks 5, 16 and 17 |
| 3 | Sets and logic | Events as sets in Week 8, relations in Week 14, Boolean algebra in Week 15 |
| 4 | Sums, products, geometric series, number bases | Dot products in Week 2, floating point in Week 4, integer formats in Week 15 |
| 5 | Complex numbers | Polar form and Euler's formula in Weeks 3, 7, 16, 17 and 18 |
| 6 | Checkpoint | Diagnostic for repair before Week 2 |

Two threads matter most. Logarithms turn products into sums. The polar form $re^{i\theta}$ turns multiplication into adding angles. If a student leaves with only those two facts secure and understood, the week has done its job.

## Learning outcomes

By the end of the week a student can:

1. find the inverse of a one-to-one function and verify it by composing in both orders;
2. use the laws of exponents and logarithms, and prove the product law from the first exponent law;
3. convert between degrees and radians, read $\cos$ and $\sin$ of the special angles from the unit circle, and solve basic trigonometric equations on an interval, finding every solution;
4. compute unions, intersections, differences and complements, prove De Morgan's laws, write the truth table of an implication, and negate a statement with quantifiers;
5. expand and evaluate sums and products, derive and apply the geometric sum, and say when the infinite series converges;
6. convert between binary and decimal, state what $k$ bits can hold, and write numbers in scientific notation with $\log_{10}$;
7. do arithmetic with complex numbers, move between rectangular and polar form without a quadrant error, state and justify Euler's formula, and find all $n$ roots of $z^n=w$.

## Before the week: prerequisite check

Give this five-question quiz at the start of the first session, closed notes, ten minutes. It checks only school algebra and geometry. The point is to find the students for whom Week 1 is not a revision but new material.

1. Solve $3x-5=16$.
2. Simplify $\dfrac{2^3\cdot2^4}{2^5}$.
3. A right triangle has legs $6$ and $8$. What is the hypotenuse?
4. Expand $(x+3)(x-2)$.
5. Find the equation of the line through $(0,1)$ and $(2,5)$.

<details markdown="1">
<summary>Answers</summary>

1. $3x=21$, so $x=7$.
2. $2^{3+4-5}=2^2=4$.
3. $\sqrt{36+64}=\sqrt{100}=10$.
4. $x^2-2x+3x-6=x^2+x-6$.
5. The slope is $\frac{5-1}{2-0}=2$ and the intercept is $1$, so $y=2x+1$.

</details>

**If students fail.** Four or five correct: proceed. Two or three correct: the student can do the week with support. Give them the school-level cumulative review of Day 6 as extra practice from the first day and plan a short catch-up on exponent laws (question 2) and the Pythagorean theorem (question 3) during the Day 1 and Day 2 work blocks. Fewer than two correct: the student needs a short algebra bridge before Week 1 (a few hours with a school algebra text), because Day 1 assumes comfortable algebra, and nothing in the week will repair that.

## Day-by-day teaching plan

Times are minutes from the start of the three-hour session. The watching times use the resource table; where the table gives no runtime, the block is marked "as assigned" and you should set a time after you have previewed the clip.

### Day 1: Functions, inverses, exponentials and logarithms

**Aim.** Inverse functions as undoing; the product law for logarithms as the first exponent law read backwards; the sequence score as a sum of logs.

- 0 to 10. Prerequisite quiz (first session only). Otherwise: a two-minute free write, "what does it mean to undo a function?".
- 10 to 20. Board: the machine picture. $f(x)=5-4x$ as "multiply by $-4$, then add $5$"; the inverse undoes the steps in reverse order. Derive the inverse by solving for $x$ and check both compositions.
- 20 to 60. Watch W01V1 (34:11 per the resource table). It is calculus flavoured and slightly beyond precalculus, so tell students to follow the inverse-function and logarithm parts and not to worry about the derivative remarks. Ask students to note one fact about the graph of $\ln$.
- 60 to 70. Break.
- 70 to 105. Read W01R1 and work through the study notes, sections 1 to 4. Board: draw $2^x$ and $\log_2x$ with the line $y=x$; prove the product law in three lines with $u=\log_bx$ and $v=\log_by$.
- 105 to 150. Task (a) to (d), then practice A1, A2, B1 and B2 from the day page. Circulate during the task: look for $\ln(a+b)$ split into two logarithms and for $f^{-1}$ read as a reciprocal.
- 150 to 170. Check line and discussion. Spend five minutes on (d) of the Task: why is a tiny product a problem and the sum is not? Show the Python block live.
- 170 to 180. Keep: students copy the product law and the inverse pair $\exp$ and $\ln$ onto a card.

**Board work.** The graph of $2^x$ and its mirror image; the three-line proof; a table with the four-token example showing the product and the sum of logs side by side.

**Questions to ask.** What is the inverse of "multiply by $3$, then add $2$"? Why can we not take the logarithm of a negative number? What does a log score of $-5.2$ tell you about the probability of the sequence? Which is larger, $\ln0.3$ or $\ln0.4$, and how do you know without a calculator?

### Day 2: Trigonometry on the unit circle

**Aim.** The circle as the definition; reference angles and quadrants; all solutions of a basic equation.

- 0 to 10. Retrieval: write the product law and one fact about inverses from memory.
- 10 to 25. Board: radians via arc length $s=r\theta$. Convert one angle in each direction.
- 25 to 70. Watch W01V3 and W01V4 as assigned (the resource table gives no runtime for either; preview them first and set a stop time). Add W01V5 only if the first two total under about 45 minutes, as the plan says.
- 70 to 80. Break.
- 80 to 110. Read W01R2 and the study notes, sections 2 to 4. Board: build $\frac\pi4$ and $\frac\pi6$ from the two triangles. Leave the $\frac\pi3$ column empty and ask the class to fill it by the mirror in the line at $\frac\pi4$.
- 110 to 155. Task (a) to (d), then practice A2, B1, B2 and D1.
- 155 to 172. Check and discussion. Ask why $\tan x=1$ has two solutions on $[0,2\pi)$ and a calculator gives one.
- 172 to 180. Keep: students sketch the unit circle with the points at $0$, $\frac\pi2$, $\pi$, $\frac{3\pi}2$.

**Board work.** A large unit circle with the sixteen special points; the horizontal line $y=\frac12$ on the sine graph with its two crossings.

**Questions to ask.** Without a calculator, is $\cos2$ positive or negative? What is $\sin(\pi-\theta)$ and why? How many solutions does $\cos x=0.3$ have on $[0,2\pi)$? What is the point at angle $\frac{3\pi}2$ on the circle of radius $2$?

### Day 3: Sets and logic

**Aim.** Operations, the element-chase proof, truth tables, the negation of quantifiers.

- 0 to 10. Retrieval: two things the circle tells you about $\sin x=c$.
- 10 to 20. Board: Figure 1.4 with the numbers $1$ to $10$ placed in the four regions. Compute each operation by pointing.
- 20 to 40. Watch W01V6 (10:55) and W01V7 (4:53), about 16 minutes in all.
- 40 to 55. Watch W01V8 only if you have decided to use it (the resource table gives the last caption cue as 44:06 and says it is about proofs more than sets). The plan allows W01R4 instead. The simpler route is to skip W01V8 and do the reading, which is what the "Known gaps" paragraph of the week index suggests.
- 55 to 65. Break.
- 65 to 105. Read W01R4 sections 3 to 6 and the study notes. Board: the element-chase proof of the first De Morgan law line by line; the implication as a promise.
- 105 to 155. Task (a) to (d), then practice A1, A2 and D1.
- 155 to 172. Check and discussion: negate three quantified statements aloud.
- 172 to 180. Keep: the De Morgan pair and the rule for negating "for every".

**Board work.** Venn diagram; the truth table of "implies"; the quantifier negation rule, with the long "and" and long "or" remark.

**Questions to ask.** If I promise "if it rains I take an umbrella" and it does not rain, have I broken my promise? What is the negation of "every student passed"? Why is the complement meaningless without a universe? How many subsets does the empty set have?

### Day 4: Sums, products, geometric series and number bases

**Aim.** Sigma notation fluency; the geometric formula and its proof; place value in any base; scientific notation with logs.

- 0 to 10. Retrieval: negate "all tokens have probability above $0$".
- 10 to 20. Board: write the pairing proof of $\sum i$ and apply it.
- 20 to 40. Watch W01V9 (3:11) and W01V10 (4:07), then the segment of W01V11 on unary and binary. The table says the segment is an estimate of about 14 minutes taken from the captions of the 2025 edition, and that the 2026 edition was not re-timed, so confirm the stop point when you preview it.
- 40 to 75. Optional W01V2 (33:00); skip it if the class is behind. The plan notes the total of about 54 minutes and allows skipping W01V2.
- 75 to 85. Break.
- 85 to 115. Read W01R5, W01R6 and W01R7 and the study notes. Board: multiply and subtract for the geometric sum; $4096$ and $101101_2$ written one under the other with their place values; repeated division for $77$.
- 115 to 160. Task (a) to (d), then practice A1, B1 and D1.
- 160 to 175. Check and discussion: why does $2^k-1$ appear both in the geometric sum and as the largest $k$-bit number?
- 175 to 180. Keep: the geometric formula and the place-value rule.

**Board work.** The two proofs, the two place-value expansions, and one example of each conversion.

**Questions to ask.** How many terms does this sum have? Is $0.999\ldots$ equal to $1$, and what does the geometric series say? How many values can $8$ bits hold? What is $\log_{10}$ of a number with $7$ digits before the decimal point, roughly?

### Day 5: Complex numbers

**Aim.** The most reused idea of the week: polar form, the product rule and Euler's formula. Be exact about the argument and about $e^{i\theta}$, because Weeks 3, 7, 16, 17 and 18 depend on them.

- 0 to 10. Retrieval: the reference angle of a point in the third quadrant.
- 10 to 25. Board: rectangular arithmetic; conjugate and division; powers of $i$.
- 25 to 75. Watch W01V12 in order (five clips, $45{:}28$ in all) and then W01V13 (about $11{:}29$ at the caption end), about 57 minutes. The recitation clarifies Euler's formula; preview it for pacing.
- 75 to 85. Break.
- 85 to 120. Read W01R8 and the study notes, sections 3 to 6. Board: the proof of the product rule from the angle-addition formulas; the series proof of Euler's formula with even and odd terms in two rows; the rotation formula for $(x,y)$.
- 120 to 160. Task (a) to (d), then practice A2, B1 and D1.
- 160 to 175. Check and discussion: roots of unity and why their sum is $0$.
- 175 to 180. Keep: Euler's formula and "multiply moduli, add angles".

**Board work.** The complex plane with the two arrows and the product (Figure 1.6); the four roots of $-16$ on a circle; the closed hexagon of Figure 1.7.

**Questions to ask.** Where is $z$ after I multiply it by $i$ four times? Why is $\arctan(b/a)$ not enough for the argument? What does multiplying by $e^{i\pi}$ do? What is the sum of the cube roots of any number? If $z$ has modulus $2$ and argument $\frac\pi6$, what is the modulus and argument of $z^3$?

### Day 6: Foundations checkpoint

**Aim.** A diagnostic that tells each student which day to repair.

- 0 to 10. Hand out the paper; explain closed notes and no calculator.
- 10 to 70. The checkpoint, parts (a) to (d), silent. Collect the papers.
- 70 to 80. Break.
- 80 to 125. Hand out the one-page summary and the marking scheme. Students mark their own work in a different colour, with you circulating. Settle disputed marks by the scheme.
- 125 to 165. Bridge problem and cumulative review. Students work in pairs on the bridge problem and individually on two of R1 to R6.
- 165 to 180. Repair plan: each student writes the failed step of each failed part on a card, picks a repair path and sets a date for the retry.

**Board work.** None planned. After the marking block, work the bridge problem at the board only if most students were stuck.

**Questions to ask.** Which part would you have done differently with ten more minutes? Where in a later week do you expect to use today's weakest part?

## Misconceptions and how to meet them

| Misconception | How to detect it | How to fix it |
|---|---|---|
| The logarithm of a sum is the sum of the logarithms | A line such as "ln of 2 plus 3 equals ln 2 plus ln 3" | Test with numbers: ln 5 is about 1.609 and ln 6 is about 1.792. Then restate the law: products become sums |
| $f^{-1}$ means the reciprocal $1/f$ | The student writes $\frac1{3x-6}$ for the inverse of $3x-6$ | Ask for the composition $f^{-1}(f(x))$; it will not return $x$ |
| A calculator's inverse trig answer is the only solution | One solution to $\sin x=c$ on a full period | Draw the circle and the horizontal line, and count the points |
| Degrees and radians are interchangeable in formulas | A sine of $30$ computed in radian mode | Show $\sin(30)$ in radian mode, then convert first |
| "For every" is negated as "for none" | The negation of "all tokens have $p>0$" given as "no token has $p>0$" | Ask for the one object that would prove the original claim wrong |
| A false hypothesis makes an implication false | The truth-table row with $P$ false marked F | Use the promise story; a promise about rain is not broken on a dry day |
| The number of terms equals the last exponent | $\sum_{n=0}^{4}2^n$ computed with $N=4$ | Write the first and last terms and count them |
| The argument of a complex number is just $\arctan(b/a)$ | $-1-i$ placed in the first quadrant | Sketch the point; use a reference angle and the quadrant |
| Moduli add when complex numbers multiply | A modulus for $z_1z_2$ that disagrees with $\lvert z_1\rvert\lvert z_2\rvert$ | Multiply two numbers of known length, such as $3i$ and $2$ |
| An equation $z^n=w$ has one root | Only the principal root is listed | Write all $n$ angles $\frac{\varphi+2\pi k}n$ and plot them |

## Pacing for slow and fast classes

Week 1 is a medium-load week, so there is some slack. Use it to fix gaps, not to add topics.

**Slow class.** Skip W01V5 (Day 2), W01V8 (Day 3) and W01V2 (Day 4); these are explicitly optional or replaceable in the plan. Treat Day 2 sections 1 to 4 as essential and move the equation-solving examples to the work block. On Day 3 drop the double-quantifier example and the distributive law. On Day 4 spend the saved time on repeated division and the geometric sum with an explicit first term, and leave scientific notation to a short worked example. On Day 5 keep sections 1 to 5 and the rotation formula; leave the roots of unity for the start of Week 16 if needed (keep the single sentence that the $n$ roots are equally spaced). On Day 6 mark only parts (a) to (d) in class and set the bridge problem as homework.

**Fast class.** Add the Go further items: the three-set inclusion and exclusion formula (Day 3), the proof of the sum of squares by induction (Day 4), the trigonometric identities from $(\cos\theta+i\sin\theta)^n$ (Day 5). Ask them to derive the formula for $\tan(\alpha+\beta)$ from Theorem 1.17 on Day 2, and on Day 5 to show that the squares of the $n$-th roots of unity also sum to zero when $n\ge3$ (the ratio $\omega^2$ is then not $1$). Resource W01R9 (optional, not scheduled) is a preview of Week 4 and suits a fast student.

## Questions for discussion and oral checks

Use these at the start of a session, as exit questions, or in pairs.

- Why is "undoing" a function possible only when the function is one-to-one? Give an example of a function without an inverse and repair it.
- Why do language models add log-probabilities instead of multiplying probabilities? Name two reasons (order is preserved; the product underflows).
- What is the value of $\log_21024$, and what does it say about the number of bits needed?
- On the unit circle, why must $\sin^2\theta+\cos^2\theta=1$? Where does each of the two special triangles come from?
- State De Morgan's laws in words, and say what they have to do with negating "for every".
- A student says "$P$ implies $Q$ is the same as $Q$ implies $P$". Find a counterexample.
- Why does the geometric sum have the factor $r^N-1$ and not $r^{N-1}-1$?
- A byte holds $0$ to $255$. How does that follow from a geometric sum?
- Why does multiplying two complex numbers multiply their lengths but add their angles? Which earlier identity does the proof use?
- What are the cube roots of $1$ geometrically, and why do they add to $0$?

## Assessment

**Setting the checkpoint.** Day 6 is closed notes and takes about an hour. Collect the papers before students see the one-page summary.

**Marking.** Use the scheme on the Day 6 page: four parts of $5$ marks each, $20$ in all. Method marks come first, and an answer without working earns at most $2$ of $5$. Have students self-mark in a different colour, and re-mark a sample yourself to calibrate. Accept equivalent forms (for example $\frac{y+6}3$ or $\frac y3+2$).

**Thresholds.** $16$ to $20$ is secure: go on. $12$ to $15$ is a pass with repairs: go on, and repair any part below $4$ during Week 2. Below $12$, or any part below $3$, requires repair first: redo the day named in the repair table, then retry a different problem of the same type. The Keep line of the plan asks for corrected answers with the failed step named; collect these cards.

**After a failed part.** Use the repair table on the Day 6 page: part (a) to Day 1, (b) to Day 3, (c) to Day 4, (d) to Day 5. Day 2 is tested indirectly; a student with a wrong argument in (d) or in the bridge problem should repeat the reference-angle work of Day 2. Set the retry problem within two days, since longer gaps lose the benefit.

**Use of the bridge problem.** The bridge problem is not scored in the $20$ marks. Treat it as a coaching problem: a student who solves it has joined the quadratic formula, polar form and powers.

## Materials

- A whiteboard with at least three colours, and graph paper for the plots of $2^x$ and the sine curve.
- A compass and a protractor for the unit circle and for the complex plane (Figure 1.6 is easy to reproduce by hand).
- Printed copies of Figures 1.1 to 1.7 and the one-page summary of Day 6.
- A computer with Python, numpy and sympy for the short code blocks. They are checks, not the main work, and every lesson can be taught without them. A calculator may be used to check arithmetic after the mathematical setup is written down; do not allow it on Day 6.
- Index cards for the Keep lines and the repair plan.
- The resource table of the week index, for the video and reading assignments.

## Resources to preview

No resource in the week-1 table is labelled "Unverified candidate". The following are labelled "Metadata checked" and nothing in the table says they were watched or read in full, so preview them before you assign them.

- W01V3, W01V4 and W01V5 (Utah, unit circle and the six trigonometric functions). Metadata checked, and the table says the runtimes are not verified. Watch them yourself, record the runtime of each, and decide where to stop. W01V5 is optional.
- W01E2 (3Blue1Brown, Euler's formula dynamically). Metadata checked; the page shows no runtime. Preview it before using it as an example on Day 5.
- W01A7 (the Coursera complex analysis course, alternative source). Metadata checked on the title only; it is proof oriented and long, and the table says the page does not name Euler's formula. Use it only as a supplement.

The following are "Content checked", but only by a scan, a keyword scan, an early part of the transcript or caption times, and a short preview is wise.

- W01V2, W01V6, W01V9 and W01V10 (scans). Confirm that each fits the day's notes.
- W01V8 (caption end only; the page shows no runtime). Decide whether to assign it or to use W01R4 alone.
- W01V11 (the segment of CS50 Lecture 0). The segment is an estimate from the 2025 captions and the 2026 edition was not re-timed; find the stop point yourself.
- W01V13 (start of the transcript checked). Preview the end.

Nothing in this guide claims that any video was watched. The Coursera alternatives of the second table (W01A1 to W01A8) were checked by lesson list only and were not watched.
