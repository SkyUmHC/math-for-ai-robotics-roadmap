# Day 3: Sets and Logic

**Today's question.** How do you describe collections and statements precisely enough to combine, negate and count them without error?

**By the end of today you can:**

- describe a set by listing its elements or by a rule, and decide membership and subset relations;
- compute unions, intersections, differences and complements inside a universe, and count a union with $\lvert A\cup B\rvert=\lvert A\rvert+\lvert B\rvert-\lvert A\cap B\rvert$;
- prove a set identity by following an arbitrary element, and prove De Morgan's laws that way;
- write truth tables for "not", "and", "or" and "implies", and use the contrapositive;
- negate statements with "for every" and "there exists", and count the subsets of a finite set.

**You need.** School arithmetic and the idea of a function from Day 1 (an input and its output). Nothing else.

## Study notes

### 1. Sets

> **Definition 1.19 (Set, subset, equality, cardinality).** A *set* is a collection of objects, its *elements*; $x\in A$ means "$x$ is an element of $A$" and $x\notin A$ is its negation. A set $A$ is a *subset* of $B$, written $A\subseteq B$, if every element of $A$ is an element of $B$. Two sets are *equal* if they have the same elements, that is, if $A\subseteq B$ and $B\subseteq A$. The *empty set* $\varnothing$ has no elements. If $A$ has finitely many elements, their number is the *cardinality* $\lvert A\rvert$.

A set is determined by its elements alone: order and repetition do not matter, so $\{1,2,3\}=\{3,1,2,2\}$. There are two ways to describe a set. By *listing*: $A=\{2,4,6,8,10\}$. By a *rule* (set-builder notation): $A=\{n\in\{1,\dots,10\}: n\text{ is even}\}$, read "the $n$ in $1,\dots,10$ such that $n$ is even". The second half of the definition of equality is the working method: to prove $A=B$, prove the two inclusions. The standard number sets are $\mathbb N$ (counting numbers), $\mathbb Z$ (integers), $\mathbb Q$ (fractions) and $\mathbb R$ (real numbers).

All the sets in one discussion live inside a *universe* $U$ (for example, the vocabulary of a language model, or the rows of a table). This is what makes the complement meaningful.

### 2. Operations

> **Definition 1.20 (Set operations).** Let $A,B\subseteq U$. The *union*, *intersection*, *difference* and *complement* are
>
> $$A\cup B=\{x\in U: x\in A\text{ or }x\in B\},\qquad A\cap B=\{x\in U: x\in A\text{ and }x\in B\},$$
>
> $$A\setminus B=\{x\in U: x\in A\text{ and }x\notin B\},\qquad A^c=U\setminus A.$$
>
> The word "or" is inclusive: $A\cup B$ contains the elements of both. $A$ and $B$ are *disjoint* if $A\cap B=\varnothing$.

Figure 1.4 shows all four regions for a concrete example. Take $U=\{1,\dots,10\}$, $A=\{2,4,6,8,10\}$ (the even numbers) and $B=\{3,6,9\}$ (the multiples of $3$). Then
$$A\cup B=\{2,3,4,6,8,9,10\},\quad A\cap B=\{6\},\quad A\setminus B=\{2,4,8,10\},\quad B\setminus A=\{3,9\},\quad A^c=\{1,3,5,7,9\}.$$

![A Venn diagram with two overlapping circles A and B inside a rectangle U, showing the elements 2, 4, 8, 10 in A only, 6 in both, 3 and 9 in B only, and 1, 5, 7 outside both circles](../../assets/figures/w01/d3-venn.svg)

*Figure 1.4. The sets $A$ (even numbers) and $B$ (multiples of $3$) inside $U=\{1,\dots,10\}$. The four regions are $A\setminus B$, $A\cap B$, $B\setminus A$ and $(A\cup B)^c$.*

**Counting a union.** $\lvert A\rvert+\lvert B\rvert$ counts every element of $A\cap B$ twice, once from each set, so subtract it once.

> **Proposition 1.21 (Inclusion-exclusion for two sets).** For finite sets $A$ and $B$,
>
> $$\lvert A\cup B\rvert=\lvert A\rvert+\lvert B\rvert-\lvert A\cap B\rvert.$$

*Proof.* The cardinality of a union of two disjoint finite sets is the sum of their cardinalities. $A\cup B$ is the union of the disjoint sets $A$ and $B\setminus A$, so $\lvert A\cup B\rvert=\lvert A\rvert+\lvert B\setminus A\rvert$. Also $B$ is the union of the disjoint sets $A\cap B$ and $B\setminus A$, so $\lvert B\setminus A\rvert=\lvert B\rvert-\lvert A\cap B\rvert$. Substitute. $\square$

Here $5+3-1=7$, which matches the seven listed elements.

**Database view.** A table is a set of rows. Selecting the rows that satisfy two conditions is an intersection of two row sets; allowing either condition is a union; excluding a condition is a complement. Week 14 builds on this.

### 3. Proving a set identity: follow an element

To prove that two sets are equal, show that an arbitrary element of one is in the other, in both directions. Each step is a statement about "and", "or" and "not", which is why logic comes next.

> **Theorem 1.22 (De Morgan's laws for sets).** For all subsets $A,B$ of a universe $U$,
>
> $$(A\cup B)^c=A^c\cap B^c,\qquad (A\cap B)^c=A^c\cup B^c.$$

*Proof.* Let $x\in U$. Then $x\in(A\cup B)^c$ if and only if $x\notin A\cup B$, if and only if "$x\in A$ or $x\in B$" is false, if and only if $x\notin A$ and $x\notin B$, if and only if $x\in A^c\cap B^c$. Every step is reversible, so the two sets are equal. The second law is proved the same way, using that "$x\in A$ and $x\in B$" fails exactly when at least one of them fails. $\square$

In words: the complement turns a union into an intersection and an intersection into a union.

**Check on the example.** $(A\cup B)^c=\{1,5,7\}$ and $A^c\cap B^c=\{1,3,5,7,9\}\cap\{1,2,4,5,7,8,10\}=\{1,5,7\}$. For the second law, $(A\cap B)^c=U\setminus\{6\}$ has nine elements and equals $A^c\cup B^c=\{1,2,3,4,5,7,8,9,10\}$.

> **Proposition 1.23 (Distributive law).** For all sets $A,B,C$, $A\cap(B\cup C)=(A\cap B)\cup(A\cap C)$.

*Proof.* Follow an element. $x\in A\cap(B\cup C)$ if and only if $x\in A$ and ($x\in B$ or $x\in C$), if and only if ($x\in A$ and $x\in B$) or ($x\in A$ and $x\in C$), if and only if $x\in(A\cap B)\cup(A\cap C)$. The middle step holds because "$P$ and ($Q$ or $R$)" is true exactly when $P$ is true together with at least one of $Q,R$. $\square$

The law has the same shape as $a(b+c)=ab+ac$ for numbers. With $C=\{1,2,3,4,5\}$: $B\cup C=\{1,2,3,4,5,6,9\}$, so $A\cap(B\cup C)=\{2,4,6\}$, and $(A\cap B)\cup(A\cap C)=\{6\}\cup\{2,4\}=\{2,4,6\}$.

### 4. Statements and truth tables

> **Definition 1.24 (Propositions and connectives).** A *proposition* is a statement that is either true or false. For propositions $P$ and $Q$: the *negation* $\neg P$ is true exactly when $P$ is false; the *conjunction* $P\wedge Q$ ("and") is true exactly when both are true; the *disjunction* $P\vee Q$ ("or") is true exactly when at least one is true; the *implication* $P\Rightarrow Q$ is false exactly when $P$ is true and $Q$ is false, and true otherwise. Two compound statements are *logically equivalent*, written $\equiv$, if they have the same truth value for every assignment of truth values to their parts.

A *truth table* lists the value of a compound statement for every combination of values of its parts. With two parts there are four rows, so an equivalence can be proved by checking four rows.

| P | Q | not P | P and Q | P or Q |
|---|---|---|---|---|
| T | T | F | T | T |
| T | F | F | F | T |
| F | T | T | F | T |
| F | F | T | F | F |

**Implication.** "$P$ implies $Q$", written $P\Rightarrow Q$, is a promise: whenever $P$ holds, $Q$ holds. It is broken in exactly one case, when $P$ is true and $Q$ is false. In the other cases nothing was promised or the promise was kept. A statement such as "if $x>5$ then $x>3$" is true for every $x$, including $x=0$, where the hypothesis fails and the promise is kept vacuously.

> **Proposition 1.25 (Basic logical equivalences).** For all propositions $P$ and $Q$:
>
> (i) $P\Rightarrow Q\ \equiv\ (\neg P)\vee Q$;
>
> (ii) $P\Rightarrow Q\ \equiv\ \neg Q\Rightarrow\neg P$ (the *contrapositive*);
>
> (iii) $\neg(P\Rightarrow Q)\ \equiv\ P\wedge\neg Q$;
>
> (iv) $\neg(P\wedge Q)\equiv\neg P\vee\neg Q$ and $\neg(P\vee Q)\equiv\neg P\wedge\neg Q$ (*De Morgan's laws for logic*).
>
> The *converse* $Q\Rightarrow P$ is in general *not* equivalent to $P\Rightarrow Q$.

*Proof.* Compare the four rows. (i) $(\neg P)\vee Q$ is false only when $\neg P$ and $Q$ are both false, that is, when $P$ is true and $Q$ is false, which is the only row where $P\Rightarrow Q$ is false. (ii) $\neg Q\Rightarrow\neg P$ is false only when $\neg Q$ is true and $\neg P$ is false, the same row. (iii) $P\wedge\neg Q$ is true only in that row, so it is the negation of $P\Rightarrow Q$. (iv) $\neg(P\wedge Q)$ is false only in the row where both are true, and so is $\neg P\vee\neg Q$; the second law is checked the same way in the row where both are false. For the converse, the row $P$ false, $Q$ true makes $P\Rightarrow Q$ true and $Q\Rightarrow P$ false. $\square$

In use: to show "if $n^2$ is even then $n$ is even", it is easier to show the contrapositive "if $n$ is odd then $n^2$ is odd". And "if $x>5$ then $x>3$" is always true, while its converse "if $x>3$ then $x>5$" fails at $x=4$. The set laws of Theorem 1.22 are (iv) applied to "$x\in A$" and "$x\in B$".

**Negating an implication.** By (iii), the only way to break the promise is $P$ true and $Q$ false. Example: the claim "for every integer $n$, if $n$ is a multiple of $6$ then $n$ is a multiple of $4$" is false, and the counterexample $n=6$ is a multiple of $6$ that is not a multiple of $4$.

### 5. Quantifiers

A statement about elements uses a *predicate* $P(x)$, true or false for each $x$. "For every" is written $\forall$ and "there exists" $\exists$.

- $\forall x\ P(x)$: $P$ holds for every $x$ in the universe.
- $\exists x\ P(x)$: $P$ holds for at least one $x$.

> **Proposition 1.26 (Negating quantifiers).** Let $P(x)$ be a predicate on a universe $U$. Then
>
> $$\neg\bigl(\forall x\in U\ P(x)\bigr)\equiv\exists x\in U\ \neg P(x),\qquad \neg\bigl(\exists x\in U\ P(x)\bigr)\equiv\forall x\in U\ \neg P(x).$$

*Proof.* "$\forall x\in U\ P(x)$" is false exactly when the set $\{x\in U:P(x)\text{ is false}\}$ is not empty, which is what "$\exists x\in U\ \neg P(x)$" says. For the second, apply the first to the predicate $\neg P$: $\neg\bigl(\forall x\ \neg P(x)\bigr)\equiv\exists x\ P(x)$; negating both sides gives the claim. $\square$

To deny "for every", find one failure. To deny "there exists", show that all fail. Think of $\forall$ as a long "and" and $\exists$ as a long "or"; the rule is De Morgan's law again. Example: the negation of "every token has probability at most $\frac12$" is "some token has probability greater than $\frac12$". Note that the negation of "$\le$" is "$>$", and that "some token has probability at least $\frac12$" would be a wrong negation.

**Order matters.** On the integers, $\forall x\ \exists y\ (y>x)$ is true: whatever $x$ is, take $y=x+1$. But $\exists y\ \forall x\ (y>x)$ is false: no single integer exceeds all integers, because $x=y$ defeats any proposed $y$. When you negate a statement with several quantifiers, flip each one in turn and negate the statement at the end.

### 6. Counting subsets

> **Theorem 1.27 (Number of subsets).** For every integer $n\ge0$, a set with $n$ elements has exactly $2^n$ subsets.

*Proof.* Let the set be $\{a_1,\dots,a_n\}$. A subset is fixed by deciding, for each $a_k$, "in" or "out", and by Definition 1.19 different sequences of decisions give different subsets, since the subsets then differ in some element. So subsets correspond one-to-one to sequences of $n$ decisions with two options each, and there are $2\cdot2\cdots2=2^n$ such sequences. For $n=0$ the only subset is $\varnothing$, and $2^0=1$. $\square$

The set of all subsets of $A$ is the *power set* of $A$. For $\{a,b,c\}$ the eight subsets are $\varnothing$, $\{a\}$, $\{b\}$, $\{c\}$, $\{a,b\}$, $\{a,c\}$, $\{b,c\}$, $\{a,b,c\}$. A set of $5$ elements has $32$ subsets, and a set of $10$ elements has $1024$. This doubling is why the number of possible subsets of a large vocabulary is beyond any enumeration, a point Week 14 makes precise.

### 7. Check it by computer

```python
U = set(range(1, 11))
A = {2, 4, 6, 8, 10}
B = {3, 6, 9}
print(A | B, A & B, A - B, U - A)
print(U - (A | B) == (U - A) & (U - B))          # De Morgan, first law
print(U - (A & B) == (U - A) | (U - B))          # De Morgan, second law
print(len(A | B) == len(A) + len(B) - len(A & B))
```

Each comparison prints `True`. A check on one example is not a proof, but a single `False` would be a counterexample.

## Today's work

<!-- plan:start -->
**Watch:** W01V6, W01V7, and W01V8 (or W01R4 if time is short). **Read:** W01R4. Practice: 6.042J Recitation 1 with solutions.

**Task.** Let $U=\{1,\dots,6\}$, $A=\{1,2,3,4\}$, $B=\{3,4,5\}$. (a) Find $A\cup B$, $A\cap B$, $A\setminus B$, and $A^c$ (complement in $U$). (b) Verify De Morgan's law $(A\cup B)^c=A^c\cap B^c$ for these sets. (c) Write the truth table of "$P$ implies $Q$" and say in which row it is false. (d) Negate "for every token $t$, $p(t)>0$" and say how many subsets $A$ has.

**Check.** (a) $\{1,2,3,4,5\}$, $\{3,4\}$, $\{1,2\}$, $\{5,6\}$. (b) Both sides equal $\{6\}$. (c) False only when $P$ is true and $Q$ is false. (d) "There exists a token $t$ with $p(t)\le0$"; $2^4=16$ subsets.

**Keep:** The De Morgan pair and the rule for negating "for every".
<!-- plan:end -->


## Practice with solutions

Work each problem on paper before opening the solution.

**A1 (routine).** Let $U=\{1,\dots,8\}$, $A=\{1,3,5,7\}$ and $B=\{1,2,3,4\}$. Find $A\cup B$, $A\cap B$, $A\setminus B$, $B\setminus A$ and $A^c$.

<details markdown="1">
<summary>Solution</summary>

$A\cup B=\{1,2,3,4,5,7\}$, $A\cap B=\{1,3\}$, $A\setminus B=\{5,7\}$, $B\setminus A=\{2,4\}$ and $A^c=\{2,4,6,8\}$. Check the count: $\lvert A\cup B\rvert=4+4-2=6$.

</details>

**A2 (routine).** Complete a truth table for $P\wedge\neg Q$ with the columns $P$, $Q$, $\neg Q$, $P\wedge\neg Q$. Which compound statement does the last column match?

<details markdown="1">
<summary>Solution</summary>

For $(P,Q)=(T,T),(T,F),(F,T),(F,F)$ the column $\neg Q$ is $F,T,F,T$ and $P\wedge\neg Q$ is $F,T,F,F$. It is true only in the row $P$ true, $Q$ false, which is the only row where $P\Rightarrow Q$ is false. So $P\wedge\neg Q\equiv\neg(P\Rightarrow Q)$.

</details>

**B1 (standard).** Let $U=\{1,\dots,7\}$, $A=\{2,4,6\}$ and $B=\{4,5,6,7\}$. Verify $(A\cap B)^c=A^c\cup B^c$ for these sets.

<details markdown="1">
<summary>Solution</summary>

$A\cap B=\{4,6\}$, so $(A\cap B)^c=\{1,2,3,5,7\}$. Also $A^c=\{1,3,5,7\}$ and $B^c=\{1,2,3\}$, so $A^c\cup B^c=\{1,2,3,5,7\}$. The two sides agree.

</details>

**B2 (standard).** Write the negation of "for every robot $r$ there is a task $t$ that $r$ can do". Use the quantifier rule, and say whether the order of the quantifiers changed.

<details markdown="1">
<summary>Solution</summary>

Flip each quantifier and negate the end: "there is a robot $r$ such that for every task $t$, $r$ cannot do $t$". The order is the same ($r$ first, then $t$); only the quantifiers and the final predicate changed. The negation says that some robot can do nothing at all.

</details>

**C1 (stretch: inclusion and exclusion).** In a class of $40$ students, $25$ take mathematics, $18$ take physics and $8$ take neither. How many take both? How many take exactly one of the two?

<details markdown="1">
<summary>Solution</summary>

At least one subject: $40-8=32$ students, so $\lvert M\cup P\rvert=32$. From $\lvert M\cup P\rvert=\lvert M\rvert+\lvert P\rvert-\lvert M\cap P\rvert$ we get $\lvert M\cap P\rvert=25+18-32=11$. Exactly one: $32-11=21$. Check by parts: mathematics only $25-11=14$, physics only $18-11=7$, and $14+7=21$.

</details>

**D1 (find the error).** A student negates "every token has $p(t)>0$" as "no token has $p(t)>0$". Find the mistake and give the correct negation.

<details markdown="1">
<summary>Solution</summary>

The student negated the quantifier wrongly: the negation of "for every" is "there exists", not "for none", and the predicate $p(t)>0$ must also be negated to $p(t)\le0$. Correct: "there is a token $t$ with $p(t)\le0$". The student's version is much stronger. It would be false for a model that merely gives probability $0$ to a single token, yet that model already breaks the original claim.

</details>

## Common mistakes

- **Negating "for every" as "for none".** The negation needs only one failure. You notice it when the "negation" requires checking all elements instead of finding one.
- **Forgetting to negate the predicate.** The negation of $p(t)>0$ is $p(t)\le0$, not $p(t)<0$.
- **Reading $P\Rightarrow Q$ as "$P$ causes $Q$".** It is only a promise about truth values; if $P$ is false, the implication is true. Test with the truth table.
- **Confusing the converse with the contrapositive.** $Q\Rightarrow P$ is not equivalent to $P\Rightarrow Q$; $\neg Q\Rightarrow\neg P$ is.
- **Taking the complement of a set without a universe.** $A^c$ depends on $U$. State $U$ before computing it.

## Why it matters

Selecting rows of a table that satisfy several conditions is an intersection, a union or a complement of sets of rows (DB), and the same operations describe which tokens survive a filter on a vocabulary (Inf). Statements with "for every" and "there exists" are the language of every definition in later weeks, such as the definition of a derivative in Week 4 and events in Week 8, where an event is a set of outcomes and De Morgan's laws are used to compute the probability of "at least one". Counting subsets, $2^n$, is the first step towards the counting of Week 14.

## Self-test

1. How many subsets does a set with $6$ elements have?
2. Write the negation of "there exists $x$ with $P(x)$".
3. Is "if $x>5$ then $x>3$" equivalent to "if $x>3$ then $x>5$"? Give a value of $x$ to support your answer.
4. If $\lvert A\rvert=12$, $\lvert B\rvert=7$ and $\lvert A\cap B\rvert=4$, find $\lvert A\cup B\rvert$.
5. For $U=\{1,2,3\}$, $A=\{1\}$, $B=\{2\}$, is $(A\cup B)^c$ equal to $A^c\cup B^c$?

<details markdown="1">
<summary>Answers</summary>

1. $2^6=64$.
2. "For every $x$, not $P(x)$."
3. No. At $x=4$ the second statement is false (the hypothesis $4>3$ is true, the conclusion $4>5$ is false) while the first is true for every $x$.
4. $12+7-4=15$.
5. No. $(A\cup B)^c=\{3\}$ but $A^c\cup B^c=\{2,3\}\cup\{1,3\}=\{1,2,3\}$. De Morgan's law gives $A^c\cap B^c=\{3\}$ instead.

</details>

## Teacher's notes

<details markdown="1">
<summary>Teacher's notes</summary>

**Emphasise.** Set operations and logical connectives are the same thing in two notations: union is "or", intersection is "and", complement is "not". Once students see this, De Morgan's laws and the quantifier rule become one idea met three times.

**Board plan (about 25 minutes).** Draw Figure 1.4 and fill the four regions with the numbers $1$ to $10$. Compute each operation by pointing at regions. Then write the element-chase proof of the first De Morgan law line by line, and finish with the truth table for $P\Rightarrow Q$ told as a promise: "if it rains, I take an umbrella".

**Ask.** "If I promise 'if it rains I take an umbrella' and it does not rain, did I break my promise?" "What is the negation of 'every student passed'?" "What is the smallest set, and how many subsets does it have?" (One, $\varnothing$, with $2^0=1$.)

**Spot the misconception.** Students who negate "for every" as "for none", or who treat a false hypothesis as making the implication false. Ask for a counterexample: what single object would prove the original claim wrong?

**If time is short.** Do A1, A2, D1, and leave C1 for Day 7. Sections 1 to 5 are essential; section 6 can be a one-line statement of $2^n$ with the three-element example.

</details>

## Go further

- Prove the second distributive law $A\cup(B\cap C)=(A\cup B)\cap(A\cup C)$ by following an element, as in Proposition 1.23, and then check it on three small sets of your own choosing.
- Extend inclusion and exclusion to three sets: find a formula for $\lvert A\cup B\cup C\rvert$ and test it on small sets.
- Read the sections of W01R4 on proofs by contradiction, and write the contrapositive of "if $n^2$ is even then $n$ is even".
