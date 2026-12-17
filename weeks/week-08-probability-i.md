# Week 8. Probability I

18 hours in six sessions. Load: medium. Builds on: Week 1 (sets and events), Week 4 (expectation as a sum or integral).

## Why this week matters

**Why learn it.** Real systems are uncertain: a classifier is not sure, a language model samples its next word, and a hash table has collisions. Probability turns "likely" into a number that can be calculated.

**Where it is used.** Choosing the next word from a distribution, keeping only the top few candidates, choosing an expert in a mixture-of-experts layer, and collisions in a database.

## Overall purpose

Give students a working toolkit for finite and continuous probability: counting outcomes, conditioning and Bayes' rule, random variables with their mean and variance, the standard distributions, and sampling from a distribution by inverting its cumulative distribution function. Two ideas from modern model use are treated as ordinary probability. Truncating a next-token distribution to its top-$k$ or top-$p$ tokens is conditioning on an event followed by renormalisation, and the probability mass that was dropped is one minus the probability of that event. Choosing an expert from a gate distribution is a draw from a categorical distribution.

**Scope and fit:** MIT 6.041SC (Tsitsiklis) is the video spine for Weeks 8 and 9. The paid 6.041 textbook is replaced by free MIT 18.05 readings and solved problems. No single video gives categorical or inverse-CDF sampling, so Art Owen's Monte Carlo chapter plus your own worked example carry it. Top-$k$ and top-$p$ are not named in any assigned source: they follow from Day 2. Measure theory, joint distributions (Week 9), and statistical inference (Week 10) are outside this week.

## Connecting the mathematics to examples

- **Classifier outputs.** A classifier's softmax output is a probability vector; the probability of an event is the sum over its outcomes.
- **Hash collisions in databases.** Day 5 computes the probability that $10$ keys hashed into $100$ slots collide, using counting and independence.
- **Token sampling, top-$k$ and top-$p$, best-of-$N$.** Day 2 treats truncation as conditioning and best-of-$N$ as $1-(1-p)^N$; Day 4 samples a token by inverting the cumulative distribution.
- **Expert routing.** The gate gives a categorical distribution over experts; the expected load of an expert is its probability times the number of tokens (Day 5).

## Resources

All pages inspected on 13 December 2026. 6.041SC lecture pages display their runtimes. "Content checked" means the transcript or the PDF text was read, not that a video was watched.

| ID | Resource and assigned portion | Role | Access and runtime | Verification |
|---|---|---|---|---|
| W08V1 | MIT 6.041SC (Tsitsiklis), Lecture 4, "Counting". [Lecture page](https://ocw.mit.edu/courses/6-041sc-probabilistic-systems-analysis-and-applied-probability-fall-2013/pages/unit-i/lecture-4/) | Core, Day 1 | Free. 00:51:35 | Content checked |
| W08V2 | 6.041SC, Lecture 2, "Conditioning and Bayes' Rule". [Video](https://ocw.mit.edu/courses/6-041sc-probabilistic-systems-analysis-and-applied-probability-fall-2013/resources/lecture-2-video/) | Core, Day 2 | Free. 00:51:11 | Content checked |
| W08V3 | 6.041SC, Lecture 5, "Discrete RVs; PMFs; Expectations". [Video](https://ocw.mit.edu/courses/6-041sc-probabilistic-systems-analysis-and-applied-probability-fall-2013/resources/lecture-5-video/) | Core, Day 3 | Free. 00:50:35 | Content checked |
| W08V4 | 6.041SC, Lecture 8, "Continuous Random Variables". [Video](https://ocw.mit.edu/courses/6-041sc-probabilistic-systems-analysis-and-applied-probability-fall-2013/resources/lecture-8-video/) | Core, Day 4 | Free. 00:50:29 | Content checked |
| W08V5 | 6.041SC, Lecture 14, "Poisson Process - I". [Video](https://ocw.mit.edu/courses/6-041sc-probabilistic-systems-analysis-and-applied-probability-fall-2013/resources/lecture-14-video/) | Core, Day 5 | Free. 00:52:44 | Content checked. It is the hardest lecture of the week and reviews Bernoulli and binomial only briefly |
| W08V6 | Harvard Stat 110 (Blitzstein), Lecture 11 "The Poisson distribution" (42:46) and Lecture 16 "Exponential Distribution" (18:19). [Playlist](https://www.youtube.com/playlist?list=PL2SOU6wwxB0uwwH80KTQ6ht66KWxbzTIo) | Fallback for Day 5 (about 61 minutes together) | Free | Metadata checked (titles and runtimes from the playlist page) |
| W08R1 | MIT 18.05 (Orloff and Bloom), reading for class 1b, "Counting and Sets" (9 pp.); class 3, "Conditional Probability, Independence, Bayes' Theorem" (12 pp.). [Class 1b](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/resources/mit18_05_s22_class01-prep-b_pdf/), [class 3](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/resources/mit18_05_s22_class03-prep_pdf/) | Core, Days 1-2 | Free | Content checked |
| W08R2 | 18.05, class 4a, section 3 "Specific Distributions", pp. 6-11 (Bernoulli, binomial, geometric, uniform); class 4b, "Expected Value" (7 pp.); optional class 5a, "Variance of Discrete RVs" (7 pp.). [Class 4a](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/resources/mit18_05_s22_class04-prep-a_pdf/), [class 4b](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/resources/mit18_05_s22_class04-prep-b_pdf/) | Core, Day 3 | Free | Content checked. Day 3 reading is long (about 27 pages across 4a, 4b, 5a): trim as noted |
| W08R3 | 18.05, class 5c, "Gallery of Continuous Variables", pp. 1-7 (uniform, exponential, normal). [PDF](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/resources/mit18_05_s22_class05-prep-c_pdf/) | Core, Day 4 | Free | Content checked |
| W08R4 | Art Owen, *Monte Carlo theory, methods and examples*, Chapter 4 "Non-uniform Random Numbers", section 4.1 "Inverting the CDF" (pp. 3-6) and section 4.4 "Inversion for discrete random variables" (pp. 11-12). [PDF](https://artowen.su.domains/mc/Ch-nonunifrng.pdf) | Core, Day 4 | Free to read; the author asks readers not to redistribute | Content checked. Equation 4.5 is categorical sampling |
| W08R5 | Grinstead and Snell, *Introduction to Probability*, section 5.1 "Poisson Distribution" (p. 187) and 5.2 "Exponential and Gamma Densities" (p. 205); printed page numbers, PDF page equals printed page plus 8. [Free PDF](https://math.dartmouth.edu/~prob/prob/prob.pdf) | Clarification, Day 5 | Free | Content checked (headings and page numbers) |
| W08E1 | Holtzman et al., "The Curious Case of Neural Text Degeneration". [arXiv](https://arxiv.org/abs/1904.09751) | Optional, example only | Free | Metadata checked (abstract). It describes nucleus sampling informally and does not use the term top-$p$ |
| W08E2 | Shazeer et al., "Outrageously Large Neural Networks: The Sparsely-Gated Mixture-of-Experts Layer". [arXiv](https://arxiv.org/abs/1701.06538) | Optional, example only | Free | Metadata checked. The abstract says a gating network determines a sparse combination of experts |

## Alternative video sources (not YouTube)

Video lectures on other platforms that can replace or supplement the YouTube portions of the same days. Nothing in this table was watched. The YouTube portions above stay the main plan.

| ID | Platform, course and link | Days it can replace, and topic | Access | Verification |
|---|---|---|---|---|
| W08A1 | Coursera (DeepLearning.AI), "Probability & Statistics for Machine Learning & Data Science". [Course](https://www.coursera.org/learn/machine-learning-probability-and-statistics) | Day 1: probability rules, independence. Day 2: Bayes. Day 3: expected value, variance. Day 4: continuous distributions, sampling | Enroll free; materials need a paid Certificate or trial | Content checked (lesson list read). Not watched |
| W08A2 | Coursera (University of Colorado Boulder), "Probability Foundations for Data Science and AI". [Course](https://www.coursera.org/learn/probability-theory-foundation-for-data-science) | Best day-by-day match. Day 1: counting, axioms. Day 2: conditioning, Bayes. Day 3: random variables, expectation, variance. Day 4: continuous. Day 5: Poisson, exponential | Enroll free; materials need a paid Certificate or trial | Content checked (lesson list read). Not watched |
| W08A3 | Coursera (Duke), "Introduction to Probability and Data with R". [Course](https://www.coursera.org/learn/probability-intro) | Day 2: conditional probability, probability trees, Bayesian inference | Enroll free; materials need a paid Certificate or trial | Content checked (lesson list read). Not watched |
| W08A4 | DataCamp (Alexander A. Ramírez M.), "Foundations of Probability in Python". [Course](https://campus.datacamp.com/courses/foundations-of-probability-in-python) | Day 2: "Conditional probabilities", "Total probability law", "Bayes' rule". Day 3: "Expected value, mean, and variance". Day 5: Poisson distributions | Paid course; first chapter is a free preview | Content checked (lesson titles and free-preview flags read from DataCamp's public course pages). Not watched |
| W08A5 | DataCamp (Maggie Matsui), "Introduction to Statistics in Python". [Course](https://campus.datacamp.com/courses/introduction-to-statistics-in-python) | Day 4: discrete and continuous distributions, binomial, normal, Poisson, central limit theorem | Paid course; first chapter is a free preview | Content checked (lesson titles and free-preview flags read from DataCamp's public course pages). Not watched |
| W08A6 | edX (HarvardX), "Introduction to Probability" (Stat 110). [Course](https://www.edx.org/learn/probability/harvard-university-introduction-to-probability) | Whole week; no day-level mapping | edX Plus (7-day free trial, then paid); audit option shown, free video not confirmed | Metadata checked only |
| W08A7 | Coursera (Princeton, Sedgewick, Analysis of Algorithms). [Course](https://www.coursera.org/learn/analysis-of-algorithms). Lectures: Module 9: "Birthday Problem" (7 min), "Coupon Collector Problem" (14 min), "Hash Tables" (14 min). | Day 5: birthday problem and hashing. Heavier than this plan's level; "Birthday Problem" is the best fit | Free: the page says all features are free; no certificate | Content checked (lecture titles and durations from the course page). Not watched |
| W08A8 | Coursera (HKUST, Discrete Math for Computer Science - Counting & Probability). [Course](https://www.coursera.org/learn/discrete-mathematics-for-computer-science-counting-probability). Lectures: Module 2 "Basics of Counting" (41 min of short clips), Module 3 "Permutations and Combinations" (65 min), Module 4 "Binomial Coefficients" (59 min); "Conditional Probability" (6 min); "Conditional Probability_The Birthday Problem" (4 min). | Day 1: counting. Day 2: conditional probability (no truncation lecture). Day 5: birthday problem (no hashing lecture) | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |
| W08A9 | Coursera (UC San Diego, Combinatorics and Probability). [Course](https://www.coursera.org/learn/combinatorics). Lectures: Module 1: "Why Counting" (10 min), "Number of Paths" (20 min), "Number of Tuples" (10 min); Module 2: "Combinations" (9 min), "Pascal's Triangle" (10 min), "Binomial Theorem" (13 min). | Day 1: counting rules, combinations | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |
| W08A10 | Coursera (University of Colorado Boulder, Discrete-Time Markov Chains and Monte Carlo Methods). [Course](https://www.coursera.org/learn/discrete-time-markov-chains-monte-carlo-methods). Lectures: Module 5: "The Goal of Discrete and Continuous Random Variable Simulation" (12 min), "The Inverse CDF Method" (13 min), "'Interval Chopping' for Discrete Random Variable Simulation" (10 min). | Day 4: inverse-CDF sampling. Same course as W12A1 | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |

**Solved practice.** 18.05 in-class problem solutions (page counts checked): [class 01 (3 pp.)](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/resources/mit18_05_s22_class01_pset_sol_pdf/), [class 02 (7 pp.)](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/resources/mit18_05_s22_class02_pset_sol_pdf/), [class 03 (7 pp.)](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/resources/mit18_05_s22_class03_pset_sol_pdf/), [class 04 (5 pp.)](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/resources/mit18_05_s22_class04_pset_sol_pdf/), [class 05a (6 pp.)](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/resources/mit18_05_s22_class05a_pset_sol_pdf/), [class 05b (4 pp.)](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/resources/mit18_05_s22_class05b_pset_sol_pdf/). 6.041SC recitation solutions (3 to 4 pages each, with TA help videos): [recitation 2](https://ocw.mit.edu/courses/6-041sc-probabilistic-systems-analysis-and-applied-probability-fall-2013/resources/mit6_041scf13_rec02_sol/), [recitation 4](https://ocw.mit.edu/courses/6-041sc-probabilistic-systems-analysis-and-applied-probability-fall-2013/resources/mit6_041scf13_rec04_sol/), [recitation 5](https://ocw.mit.edu/courses/6-041sc-probabilistic-systems-analysis-and-applied-probability-fall-2013/resources/mit6_041scf13_rec05_sol/), [recitation 8](https://ocw.mit.edu/courses/6-041sc-probabilistic-systems-analysis-and-applied-probability-fall-2013/resources/mit6_041scf13_rec08_sol/), [recitation 15](https://ocw.mit.edu/courses/6-041sc-probabilistic-systems-analysis-and-applied-probability-fall-2013/resources/mit6_041scf13_rec15_sol/). Grinstead and Snell's [answers to odd exercises](https://chance.dartmouth.edu/teaching_aids/books_articles/probability_book/Answersodd-10-14-08.pdf) (74 pages) are content checked. The official Stat 110 site blocks automated access, so its materials are unverified.

**Known gaps.** No single video gives an inverse-CDF or categorical sampler; Owen's chapter plus the Day 4 task is the best verified route. Lectures 1 and 2 of 6.041SC both display 00:51:11, which may be a page error: Lecture 1 is only an optional refresher on the axioms. Best-of-$N$ has no source; it is $1-(1-p)^N$ from independence.

## Week 8. Daily study: Days 1-3

### Day 1 Counting and Events

**Watch:** W08V1. **Read:** W08R1 (class 1b). Practice: 18.05 class 1 in-class solutions.

**Task.** (a) How many ways can $3$ of $5$ distinct tokens be arranged in order, and how many unordered choices of $3$ exist? (b) Two fair dice are rolled. What is $P(\text{sum}=7)$? (c) Three fair dice are rolled. Find the probability that at least one shows a $6$ by counting the complement.

**Check.** (a) $5\cdot4\cdot3=60$ ordered and $\binom53=10$ unordered. (b) $\frac{6}{36}=\frac16$. (c) $1-\left(\frac56\right)^3=\frac{91}{216}\approx0.4213$.

**Keep:** The three answers, with the sample space written as a set in (b).

### Day 2 Conditioning, Bayes' Rule, Truncation, and Best-of-N

**Watch:** W08V2. **Read:** W08R1 (class 3). Practice: 18.05 class 3 in-class solutions.

**Task.** (a) A condition has prevalence $1\%$. A test is positive with probability $0.90$ for those who have it and $0.05$ for those who do not. Find $P(\text{condition}\mid\text{positive})$. (b) A model assigns next-token probabilities $(0.5,0.2,0.15,0.1,0.05)$ to five tokens. Keep the top two tokens, find the dropped mass, and write the renormalised distribution as a conditional probability. (c) One sample is correct with probability $0.3$, independently. What is the probability that at least one of $N=5$ samples is correct?

**Check.** (a) $\frac{0.009}{0.009+0.0495}=\frac2{13}\approx0.154$. (b) Kept mass $0.7$, dropped mass $0.3$; renormalised $(\frac57,\frac27)\approx(0.714,0.286)$, which is $P(\text{token}\mid\text{token in the kept set})$. (c) $1-0.7^5\approx0.832$.

**Keep:** The Bayes calculation with its denominator named, and the sentence "top-$p$ truncation is conditioning on the kept set".

### Day 3 Random Variables, Expectation, and Variance

**Watch:** W08V3. **Read:** W08R2 (class 4a section 3 and class 4b; class 5a if time allows). Practice: 18.05 class 4 and 5a solutions.

**Task.** (a) For a fair die find the mean and variance. (b) For a binomial with $n=10$ and $p=0.3$ find the mean and variance. (c) For a geometric variable with success probability $0.25$ find the mean and the probability that the first success is on trial $3$. (d) State linearity of expectation and use it to find $E[2X+1]$ for the die.

**Check.** (a) $3.5$ and $\frac{35}{12}\approx2.917$. (b) $3$ and $2.1$. (c) Mean $4$; $(0.75)^2(0.25)=0.140625$. (d) $E[aX+b]=aE[X]+b$, so $E[2X+1]=8$.

**Keep:** The four answers and the formulas used.

## Week 8. Daily study: Days 4-6

### Day 4 Continuous Random Variables and Inverse-CDF Sampling

**Watch:** W08V4. **Read:** W08R3 and W08R4 (sections 4.1 and 4.4). Practice: 18.05 class 5b solutions.

**Task.** (a) For $X$ uniform on $(0,2)$ find $E[X]$, $\mathrm{Var}(X)$, and $P(X>1.5)$. (b) For an exponential with rate $2$, write the cumulative distribution function and its inverse, and find the sample produced by $u=0.5$. (c) A categorical distribution over tokens $1,2,3$ has probabilities $(0.5,0.3,0.2)$. Write the cumulative sums and say which token $u=0.1$, $u=0.65$, and $u=0.92$ select. (d) For a standard normal, give $P(|Z|<1)$.

**Check.** (a) $1$, $\frac13$, $0.25$. (b) $F(x)=1-e^{-2x}$, $F^{-1}(u)=-\frac{\ln(1-u)}{2}$; $u=0.5$ gives $\frac{\ln2}{2}\approx0.3466$. (c) Cumulative sums $(0.5,0.8,1)$; $u=0.1\to$ token $1$, $0.65\to$ token $2$, $0.92\to$ token $3$. (d) About $0.6827$.

**Keep:** The inverse CDF and the cumulative-sum table, with the rule "pick the first token whose cumulative sum reaches $u$".

### Day 5 Poisson, Exponential, Hashing, and Expert Load

**Watch:** W08V5 (fallback W08V6). **Read:** W08R5 (optional). Practice: 6.041SC recitation 15 solutions.

**Task.** (a) For a Poisson variable with mean $3$ find $P(X=0)$ and $P(X=2)$. (b) Compare $P(X=0)$ for a binomial with $n=1000$ and $p=0.003$ with the Poisson value from (a). (c) Ten keys are hashed independently and uniformly into $100$ slots. Find the expected number of colliding pairs and the probability that no two keys collide. (d) A gate sends each of $1000$ tokens to one of four experts with probabilities $(0.4,0.3,0.2,0.1)$. What is the expected load of each expert?

**Check.** (a) $e^{-3}\approx0.0498$ and $\frac{9}{2}e^{-3}\approx0.2240$. (b) The binomial gives $0.997^{1000}\approx0.04956$, close to $0.04979$. (c) $\binom{10}{2}/100=0.45$ expected colliding pairs; $\prod_{i=0}^{9}(1-i/100)\approx0.628$. (d) $(400,300,200,100)$.

**Keep:** The four answers, with the Poisson approximation condition stated (large $n$, small $p$).

### Day 6 Probability I Checkpoint

Closed notes. No new video. Repair path: if (a) fails, redo Day 2; (b), Day 3; (c), Day 4; (d), Day 5; then retry a different problem of the same type.

**Task.** (a) A test has sensitivity $0.8$ and false-positive rate $0.1$ for a condition with prevalence $5\%$. Find $P(\text{condition}\mid\text{positive})$. (b) For a binomial with $n=20$ and $p=0.5$ find the mean and variance. (c) For an exponential with rate $1$ find the sample for $u=0.8$ by inverting the CDF. (d) Probabilities $(0.6,0.3,0.1)$ and truncation to the top two tokens: give the dropped mass and the renormalised pair.

**Check.** (a) $\frac{0.04}{0.04+0.095}=\frac{8}{27}\approx0.296$. (b) $10$ and $5$. (c) $-\ln(0.2)\approx1.609$. (d) Dropped mass $0.1$; renormalised $(\frac23,\frac13)$.

**Keep:** Corrected answers, with the failed step named.

---
