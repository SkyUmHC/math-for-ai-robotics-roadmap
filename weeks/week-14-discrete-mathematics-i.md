# Week 14. Discrete Mathematics I

18 hours in six sessions. Load: medium. Builds on: Week 1 (sets and logic), Week 2 (matrix products), Week 8 (counting), Week 12 (transition matrices).

## Why this week matters

**Why learn it.** Databases, memories, and graphs are finite and exact. Counting tells how much storage and work a design needs before anyone runs it.

**Where it is used.** Joining two database tables, how large a cache of attention keys must be, and the number of ways to choose experts.

## Overall purpose

Give students the finite mathematics behind databases and counting. They treat a table as a set of tuples, compute selection, projection, and join by hand, use graphs and the powers of an adjacency matrix to count walks, count subsets and arrangements with binomial coefficients, and count operations to compare algorithms. The counting skill is the point: later weeks need "how many" and "how much work" answers without running code.

**Scope and fit:** MIT 6.042J (Mathematics for Computer Science) supplies relations, counting, and asymptotics. Stanford's database course (Jennifer Widom) and UC Berkeley CS186 supply relational algebra. MIT 6.006 supplies breadth-first search for reachability. SQL programming, query planning, graph algorithms beyond reachability, and proofs by induction are outside this week.

## Connecting the mathematics to examples

- **Database joins.** A join is a filtered Cartesian product. Day 2 computes the size of the product and of the join for a small example, which is why the order of operations changes the cost.
- **Sparse attention as a graph.** Which token may look at which other token is an adjacency matrix. Day 3 shows how reachability and walk counts follow from matrix powers.
- **KV-cache size and eviction.** The memory of a cache is a product of counts (Day 4). Choosing which entries to keep is a choice of $k$ items out of $n$.
- **Number of expert choices.** Picking the top 2 of 8 experts has $\binom82$ possibilities (Day 4).

## Resources

All pages inspected on 13 December 2026. Minute marks marked "est." are proportional estimates from transcript length, not timestamps: find the stop point by topic. The MIT 6.042J videos are from 2010, are 64-85 minutes long, and are best watched on YouTube or archive.org (the OCW pages carry only a transcript and an archive.org file).

| ID | Resource and assigned portion | Role | Access and runtime | Verification |
|---|---|---|---|---|
| W14V1 | MIT 6.042J (Fall 2010), Lecture 11, "Relations, Partial Orders, and Scheduling". The first 30-35 minutes (est.): relations, equivalence relations; stop when partial orders begin. [YouTube](https://www.youtube.com/watch?v=1nScXLQAQ9A); [OCW page](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/resources/lecture-11-relations-partial-orders-and-scheduling/) | Core, Day 1 | Free. 1:04:00 | Content checked (transcript read) |
| W14V2 | Stanford Dbclass (Jennifer Widom), "Relational Algebra 1" (05-01). [YouTube](https://www.youtube.com/watch?v=tii7xcFilOA) | Core, Day 2 | Free. 18:05 on a YouTube listing | Metadata checked |
| W14V3 | Stanford Dbclass, "Relational Algebra 2" (05-02). [YouTube](https://www.youtube.com/watch?v=GkBf2dZAES0) | Core, Day 2 | Free. 19:44 | Metadata checked |
| W14V4 | MIT 6.006 (Spring 2020), Lecture 9, "Breadth-First Search" (Justin Solomon). [YouTube](https://www.youtube.com/watch?v=oFVYVzlvk9c); [OCW page](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/resources/lecture-9-breadth-first-search/) | Core, Day 3 | Free. 52:53 | Content checked (transcript: adjacency, reachability) |
| W14V5 | MIT 6.042J, Lecture 17, "Counting Rules II", from about minute 28 (est.) to the end. [YouTube](https://www.youtube.com/watch?v=09yIb3VHhMI) | Core, Day 4 | Free. 1:25:24 | Content checked (transcript: bookkeeper rule, binomial, subset rule) |
| W14V6 | MIT 6.042J, Lecture 16, "Counting Rules I". [YouTube](https://www.youtube.com/watch?v=pNt5Ll6hGqo) | Optional prerequisite for Day 4 | Free. 1:20:02 | Content checked (transcript) |
| W14V7 | MIT 6.042J, Lecture 13, "Sums and Asymptotics", from about minute 46 (est.) to the end. [YouTube](https://www.youtube.com/watch?v=X9eErxRjQEI) | Core, Day 5 | Free. 1:23:40 | Content checked (transcript). Big-O first appears about minute 48 (est.) |
| W14R1 | Lehman, Leighton, Meyer, *Mathematics for Computer Science* (2018 ed.): sections 4.1 and 4.4 (Day 1); 10.2-10.4 (Day 3); 15.4-15.6 (Day 4); 14.7 (Day 5); printed page numbers. [Free PDF, 1,048 pp.](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf) | Core | Free | Content checked. Section 10.3 states that matrix powers count walks and gives a four-vertex example |
| W14R2 | UC Berkeley CS 186, "Note 6: Relational Algebra", with its four practice questions and solutions. [Web page](https://cs186berkeley.net/notes/note6/) | Core, Day 2 | Free | Content checked |
| W14R3 | CMU 15-445 (Fall 2025), Lecture 1 notes, section 6 "Relational Algebra" (PDF pages 3-5). [PDF, 6 pp.](https://15445.courses.cs.cmu.edu/fall2025/notes/01-relationalmodel.pdf) | Clarification, Day 2 | Free | Content checked. It shows why the order of select and join changes the cost |
| W14E1 | Lilian Weng, "Large Transformer Model Inference Optimization": the sparse-attention-patterns section. [Blog post](https://lilianweng.github.io/posts/2023-01-10-inference-optimization/) | Optional, example only | Free | Content checked. It gives no KV-cache size formula |
| W14E2 | Sanseviero et al., "Mixture of Experts Explained" (Hugging Face). [Blog post](https://huggingface.co/blog/moe) | Optional, example only | Free | Content checked (headings). It does not state the number of top-$k$ choices: compute it yourself |

## Alternative video sources (not YouTube)

Video lectures on other platforms that can replace or supplement the YouTube portions of the same days. Nothing in this table was watched. The YouTube portions above stay the main plan.

| ID | Platform, course and link | Days it can replace, and topic | Access | Verification |
|---|---|---|---|---|
| W14A1 | NPTEL (IIT Kanpur), "Fundamentals of Database Systems". [Course](https://nptel.ac.in/courses/106104135), [Downloads](https://nptel.ac.in/courses/106104135/downloads) | Day 2: relational algebra lessons | Free audit; MP4 downloads listed (player may be YouTube-backed) | Content checked (lesson list read). Not watched |
| W14A2 | Coursera (Shanghai Jiao Tong University, Scheder), "Discrete Mathematics". [Course](https://www.coursera.org/learn/discrete-mathematics) | Day 1: sets, relations, functions. Day 3 partly: graphs. Day 4: counting, Pascal's triangle, binomial coefficients | Enroll free; materials need a paid Certificate or trial | Content checked (lesson list read). Not watched |
| W14A3 | NPTEL (CMI), "Discrete Mathematics". [Course](https://nptel.ac.in/courses/111106086), [Downloads](https://nptel.ac.in/courses/111106086/downloads) | Day 1: sets, relations, functions. Day 3: graph theory. Day 4: counting. Day 5: asymptotic relations | Free audit; MP4 downloads listed (player may be YouTube-backed) | Content checked (lesson list read). Not watched |
| W14A4 | NPTEL (IIT Madras), "Discrete Mathematical Structures". [Course](https://nptel.ac.in/courses/106106094), [Downloads](https://nptel.ac.in/courses/106106094/downloads) | Day 1: sets, relations, functions. Day 3: graphs. Day 4: pigeonhole, permutations and combinations | Free audit; MP4 downloads listed (player may be YouTube-backed) | Content checked (lesson list read). Not watched |
| W14A5 | DataCamp, "Joining Data in SQL". [Course](https://campus.datacamp.com/courses/joining-data-in-sql) | Day 2 (application example, not relational algebra): chapter 3 "Set theory for SQL Joins", INTERSECT, EXCEPT | Paid course; first chapter is a free preview | Content checked (lesson titles and free-preview flags read from DataCamp's public course pages). Not watched |
| W14A6 | Coursera (University of Washington, Howe, Data Manipulation at Scale: Systems and Algorithms). [Course](https://www.coursera.org/learn/data-manipulation). Lectures: Module 2: "Relational Algebra Overview" (4 min), "Relational Algebra Operators: Union, Difference, Selection" (6 min), "...Projection, Cross Product" (5 min), "...Cross Product cont'd, Join" (6 min), "...Outer Join" (4 min), "...Theta-Join" (4 min), "From SQL to RA" (6 min); Module 5: "Representation: Adjacency Matrix" (3 min), "Representation: Edge Table, Adjacency List" (4 min); Module 3: "A Sketch of Algorithmic Complexity" (5 min). | Day 2: relational algebra (about 35 minutes). Day 3: graph representations (they do not count walks). Day 5: complexity sketch | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |
| W14A7 | Coursera (UC San Diego, Advanced Data Structures in Java). [Course](https://www.coursera.org/learn/advanced-data-structures). Lectures: Module 2: "Support: Multiplying Adjacency Matrices" (4 min). | Day 3: adjacency-matrix products (one 4-minute lecture in a Java course; the page shows no transcript) | Enroll free; materials need a paid Certificate or trial | Metadata checked (title only). Not watched |
| W14A8 | Coursera (UC San Diego, Combinatorics and Probability). [Course](https://www.coursera.org/learn/combinatorics). Lectures: Module 2: "Number of Games in a Tournament" (11 min), "Combinations" (9 min), "Pascal's Triangle" (10 min), "Symmetries" (4 min), "Row Sums" (11 min), "Binomial Theorem" (13 min), "Practice Counting" (13 min). | Day 4: subsets, binomial coefficients (about 71 minutes). Same course as W08A9 | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |
| W14A9 | Coursera (UC San Diego, Algorithmic Toolbox). [Course](https://www.coursera.org/learn/algorithmic-toolbox). Lectures: Module 2: "Computing Runtimes" (10 min), "Asymptotic Notation" (7 min), "Big-O Notation" (7 min), "Using Big-O" (10 min). | Day 5: big-O (about 34 minutes; programming-challenge course) | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |
| W14A10 | Coursera (UC San Diego, Graph Theory: Solve Problems with Graphs and Networks). [Course](https://www.coursera.org/learn/graphs). Lectures: "Paths" (5 min), "Connectivity" (3 min), "Directed Graphs" (3 min). | Day 3: graph vocabulary only (no adjacency matrices or walk counts on the page) | Enroll free; materials need a paid Certificate or trial | Metadata checked (title only). Not watched |

**Solved practice.** MIT 6.042J recitations with solutions, useful ones (content checked): [recitation 11 (equivalence classes)](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/resources/mit6_042jf10_rec11_sol/), [13 (asymptotic notation)](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/resources/mit6_042jf10_rec13_sol/), [15 ("The Tao of BOOKKEEPER", counting with repeated letters)](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/resources/mit6_042jf10_rec15_sol/), [16 (combinatorial proof)](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/resources/mit6_042jf10_rec16_sol/), [06 (graph basics)](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/resources/mit6_042jf10_rec06_sol/). Berkeley CS186 Note 6 has practice questions with a solutions section.

**Known gaps.** The 6.042J relations lecture covers binary relations and equivalence classes, not relational algebra; the Widom videos and CS186 Note 6 fill that. No university video was found for "powers of the adjacency matrix count walks": it comes from the text (section 10.3). 6.006 Lecture 9 is programming-oriented. Complexity-counting video coverage is thin, so the second half of Lecture 13 is the main source. CS 70 lecture videos are not public. Days 1 and 2 are light on video (about 35-38 minutes), leaving time for the solved recitations.

## Week 14. Daily study: Days 1-3

### Day 1 Sets, Relations, and Functions

**Watch:** W14V1, first part. **Read:** W14R1, sections 4.1 and 4.4.

**Task.** (a) On $\{1,2,3,4\}$ let $R=\{(1,1),(2,2),(3,3),(4,4),(1,2),(2,1),(3,4),(4,3)\}$. Decide whether $R$ is reflexive, symmetric, and transitive. If it is an equivalence relation, list its classes. (b) How many binary relations exist on a three-element set? (c) Give an example of a relation that is not a function and say which property of a function fails.

**Check.** (a) Reflexive, symmetric, and transitive, so it is an equivalence relation with classes $\{1,2\}$ and $\{3,4\}$. (b) A relation is a subset of the $3\times3=9$ ordered pairs, so there are $2^9=512$. (c) For example $\{(1,a),(1,b)\}$: the input $1$ has two outputs.

**Keep:** The three property checks and the equivalence classes.

### Day 2 Relational Algebra

**Watch:** W14V2 and W14V3. **Read:** W14R2 (all sections and the practice questions); optional W14R3.

**Task.** Let $E(\text{id},\text{name},\text{dept})=\{(1,\text{Ann},D1),(2,\text{Bob},D2),(3,\text{Cy},D1),(4,\text{Di},D3)\}$ and $D(\text{dept},\text{city})=\{(D1,\text{Paris}),(D2,\text{Rome}),(D4,\text{Oslo})\}$. (a) How many rows does the Cartesian product $E\times D$ have? (b) Compute the natural join on $\text{dept}$. (c) Compute $\sigma_{\text{city}=\text{Paris}}$ of the join and $\pi_{\text{city}}$ of the join under set semantics. (d) Show that selecting on the city before the join gives the same result, and say which order handles fewer rows.

**Check.** (a) $4\times3=12$. (b) Three rows: Ann-Paris, Bob-Rome, Cy-Paris (Di has no matching department; D4 has no employee). (c) Selection gives Ann and Cy; projection gives $\{\text{Paris},\text{Rome}\}$, two rows, because duplicates collapse. (d) Selecting $D$ first leaves one department row before the join; the result is the same.

**Keep:** The product size, the join, and one sentence on why the order of operations changes the cost but not the answer.

### Day 3 Graphs, Reachability, and Walks

**Watch:** W14V4. **Read:** W14R1, sections 10.2-10.4.

**Task.** A directed graph on $\{1,2,3,4\}$ has edges $1\to2$, $2\to3$, $3\to1$, $3\to4$. (a) Write the adjacency matrix $A$. (b) Compute $A^2$ and $A^3$. How many walks of length $3$ lead from vertex $1$ to vertex $4$? (c) Which vertices can be reached from $1$, and from $4$? (d) Explain why $(A^k)_{ij}$ counts walks of length $k$ from $i$ to $j$.

**Check.** (a) $A_{12}=A_{23}=A_{31}=A_{34}=1$ and all other entries $0$. (b) $(A^3)_{14}=1$, the walk $1\to2\to3\to4$; $(A^2)_{14}=0$. (c) From $1$: all four vertices. From $4$: only itself, since $4$ has no outgoing edge. (d) $(A^{k})_{ij}=\sum_m (A^{k-1})_{im}A_{mj}$ adds, over the last intermediate vertex $m$, the walks to $m$ times the edge $m\to j$.

**Keep:** The matrices, the walk count, and the reachability sets. The same computation with a row-stochastic matrix gives the Week 12 $n$-step probabilities.

## Week 14. Daily study: Days 4-6

### Day 4 Counting Subsets and Arrangements

**Watch:** W14V5 (optional W14V6 first). **Read:** W14R1, sections 15.4-15.6.

**Task.** (a) A router picks $2$ of $8$ experts. How many unordered choices exist, and how many ordered ones? (b) How many distinct arrangements does the word BOOKKEEPER have? (c) A model has $32$ layers and hidden size $4096$. Storing keys and values for $1000$ tokens at $2$ bytes per number takes $2\cdot32\cdot1000\cdot4096\cdot2$ bytes. Compute it in bytes and gigabytes. (d) Why is the number of ways to keep $100$ of $1000$ cache entries not a number you would list?

**Check.** (a) $\binom82=28$ unordered, $8\cdot7=56$ ordered. (b) $\frac{10!}{2!\,2!\,3!}=151200$ (B once, O twice, K twice, E three times, P once, R once). (c) $524{,}288{,}000$ bytes, about $0.52$ GB (decimal), about $0.49$ GiB. (d) $\binom{1000}{100}$ is astronomically large; the useful question is which entries to keep, not how many ways exist.

**Keep:** The three counts and the factor structure of the memory formula.

### Day 5 Counting Operations and Big-O

**Watch:** W14V7, from the Big-O part. **Read:** W14R1, section 14.7.

**Task.** (a) Count the multiplications in a matrix-vector product with an $m\times n$ matrix, and in a product of an $m\times n$ with an $n\times p$ matrix. (b) Show that $3n^2+5n+2$ is $\Theta(n^2)$ by exhibiting constants. (c) Compare $N^2$ and $N\log_2N$ for $N=1024$. (d) How many multiplications does computing $A^k$ by repeated multiplication of $n\times n$ matrices take, in terms of $k$ and $n$?

**Check.** (a) $mn$ and $mnp$. (b) For $n\ge1$: $3n^2\le3n^2+5n+2\le10n^2$, so the constants are $3$ and $10$. (c) $N^2=1{,}048{,}576$ and $N\log_2N=10{,}240$, a ratio of about $102$. (d) $(k-1)n^3$ multiplications, so the cost is $O(kn^3)$. Week 18 uses the $N^2$ against $N\log_2N$ comparison for the DFT and FFT.

**Keep:** The four counts and the sentence "Big-O ignores constants and lower-order terms, so it compares growth, not speed".

### Day 6 Discrete Mathematics I Checkpoint

Closed notes. No new video. Repair path: if (a) fails, redo Day 1; (b), Day 2; (c), Day 3; (d), Day 4 or 5; then retry a different problem of the same type.

**Task.** (a) Is $\{(1,1),(2,2),(1,2)\}$ on $\{1,2,3\}$ reflexive? Is it symmetric? (b) With $R(a,b)=\{(1,x),(2,x),(3,y)\}$ find $\pi_b(R)$ and $\sigma_{a>1}(R)$. (c) For the Day 3 graph, how many walks of length $2$ go from $2$ to $1$? (d) How many $3$-element subsets does a $10$-element set have, and how many multiplications does a $5\times5$ matrix times a $5\times5$ matrix take?

**Check.** (a) Not reflexive (no $(3,3)$) and not symmetric (no $(2,1)$). (b) $\pi_b=\{x,y\}$; $\sigma_{a>1}=\{(2,x),(3,y)\}$. (c) One walk, $2\to3\to1$. (d) $\binom{10}3=120$ and $5^3=125$.

**Keep:** Corrected answers, with the failed step named.

---
