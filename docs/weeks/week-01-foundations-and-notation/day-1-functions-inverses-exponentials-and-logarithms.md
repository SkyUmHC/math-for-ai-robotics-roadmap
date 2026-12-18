# Day 1: Functions, Inverses, Exponentials, and Logarithms

**Today's question.** How do you undo a function, and why does the logarithm, which undoes the exponential, turn products into sums?

**By the end of today you can:**

- find the inverse of a one-to-one function by solving $y=f(x)$ for $x$, and check it by composing in both orders;
- use the laws of exponents to simplify and evaluate expressions with $b^x$;
- evaluate $\log_b x$ and move between bases with $\log_b x=\dfrac{\ln x}{\ln b}$;
- prove $\ln(ab)=\ln a+\ln b$ from the laws of exponents, and use it to solve equations of the form $c\,b^{x}=d$;
- turn a long product of probabilities into a sum of logarithms and explain why the sum is safe on a computer when the product is not.

**You need.** School algebra: solving linear equations, whole-number exponents, and reading the graph of $y=f(x)$. No earlier day.

## Study notes

### 1. Functions and their inverses

A function $f$ is a rule that gives each input $x$ in its *domain* exactly one output $f(x)$. The set of outputs that actually occur is the *range*. Two functions can be chained: $(g\circ f)(x)=g(f(x))$ means "apply $f$, then $g$".

An *inverse* function undoes $f$. If $f$ sends $x$ to $y$, then $f^{-1}$ sends $y$ back to $x$:
$$f^{-1}(f(x))=x\quad\text{for every }x\text{ in the domain of }f,\qquad f\bigl(f^{-1}(y)\bigr)=y\quad\text{for every }y\text{ in the range of }f.$$
Both checks matter, and each one catches slips the other can miss.

An inverse exists only when $f$ is *one-to-one*: different inputs give different outputs. If two inputs shared an output, $f^{-1}$ would not know which one to return. The function $x^2$ on all real numbers fails, since $2^2=(-2)^2=4$. Restrict the domain to $x\ge0$ and it has the inverse $\sqrt{y}$. On a graph, one-to-one means that every horizontal line meets the curve at most once.

Beware the notation: $f^{-1}(y)$ means "the inverse function", not $1/f(y)$.

**Method.** Write $y=f(x)$, solve for $x$ in terms of $y$, and the result is $f^{-1}(y)$. The letter used for the input of $f^{-1}$ is only a name.

**Example 1.** Let $f(x)=5-4x$. From $y=5-4x$ we get $4x=5-y$, so $f^{-1}(y)=\dfrac{5-y}{4}$. Check both orders:
$$f^{-1}(f(x))=\frac{5-(5-4x)}{4}=x,\qquad f\bigl(f^{-1}(y)\bigr)=5-4\cdot\frac{5-y}{4}=y.$$

**Example 2 (a restricted domain).** Let $g(x)=\dfrac{2x}{x+1}$, defined for $x\neq-1$. From $y(x+1)=2x$ we get $yx+y=2x$, so $x(y-2)=-y$ and $g^{-1}(y)=\dfrac{y}{2-y}$. Check: $g^{-1}(g(x))=\dfrac{2x/(x+1)}{2-2x/(x+1)}=\dfrac{2x}{2(x+1)-2x}=\dfrac{2x}{2}=x$. The value $y=2$ is never an output of $g$ (setting $g(x)=2$ leads to $2x=2x+2$, which is impossible), and that is exactly where the formula for $g^{-1}$ breaks down. The range of $g$ is the domain of $g^{-1}$.

Figure 1.1 shows the geometric meaning. A point $(a,b)$ on the graph of $f$ becomes the point $(b,a)$ on the graph of $f^{-1}$, so the two graphs are mirror images in the line $y=x$.

![Graphs of two to the power x and of log base two of x as mirror images in the dashed line y equals x, with the points (3, 8) and (8, 3) marked](../../assets/figures/w01/d1-inverse.svg)

*Figure 1.1. The graphs of $2^x$ and $\log_2 x$ are reflections of each other in the line $y=x$. The pair $2^3=8$ and $\log_2 8=3$ appears as the points $(3,8)$ and $(8,3)$.*

### 2. Exponents

For $b>0$ define $b^0=1$, $b^{-n}=1/b^n$ and $b^{1/n}$ as the positive $n$-th root. Then $b^{m/n}=(b^{1/n})^m$. For example $2^{10}=1024$, $2^{-3}=\tfrac18$ and $9^{3/2}=(\sqrt9)^3=27$. The three laws you need are
$$b^{x+y}=b^x\,b^y,\qquad (b^x)^y=b^{xy},\qquad (ab)^x=a^xb^x.$$
They are the whole reason logarithms behave as they do, so know them cold.

The *exponential function* $f(x)=b^x$ (with $b>0$, $b\neq1$) has three properties that matter here. It is always positive. It passes through $(0,1)$. It is increasing when $b>1$, so it is one-to-one and has an inverse. The most useful base is the number $e\approx2.71828$, chosen because the slope of $e^x$ at each point equals its height (Week 4 shows this). Here it is stated, not derived.

### 3. The logarithm is the inverse

The inverse of $x\mapsto b^x$ is the *logarithm to base $b$*:
$$y=\log_b x\quad\Longleftrightarrow\quad b^y=x\qquad(x>0).$$
So $\log_b(b^x)=x$ and $b^{\log_b x}=x$. The *natural logarithm* is $\ln x=\log_e x$. Read $\log_b x$ as "the power to which $b$ must be raised to give $x$". For instance $\log_3 81=4$ because $3^4=81$, and $\log_{10}0.001=-3$, and $\log_2\tfrac18=-3$.

Because $b^y$ is always positive, $\log_b x$ exists only for $x>0$. Also $\log_b1=0$ and $\log_b b=1$. The graph in Figure 1.1 shows the logarithm growing without bound but very slowly, and dropping steeply towards $x=0$.

### 4. The laws of logarithms, with proof

Let $u=\log_b x$ and $v=\log_b y$, so that $x=b^u$ and $y=b^v$. The laws of exponents give
$$xy=b^u b^v=b^{u+v}\quad\Longrightarrow\quad \boxed{\log_b(xy)=\log_b x+\log_b y}.$$
In the same way $\dfrac xy=b^{u-v}$ gives $\log_b\dfrac xy=\log_bx-\log_by$, and $x^k=(b^u)^k=b^{uk}$ gives $\log_b(x^k)=k\log_bx$.

**Change of base.** Let $y=\log_bx$, so $b^y=x$. Take $\ln$ of both sides: $y\ln b=\ln x$. Hence
$$\log_b x=\frac{\ln x}{\ln b}.$$
Example: $\log_2 10=\dfrac{\ln10}{\ln2}\approx3.3219$. A decimal digit therefore carries about $3.32$ bits (Day 4 returns to this).

**What the laws do not say.** The logarithm turns *products* into sums. It does nothing useful to sums: $\ln(2+3)=\ln5\approx1.6094$ but $\ln2+\ln3=\ln6\approx1.7918$. Likewise $\ln(a/b)$ is $\ln a-\ln b$, not $\ln a/\ln b$.

### 5. Solving exponential equations

To solve $c\,b^{x}=d$, isolate the power, then take a logarithm of both sides, which brings the exponent down.

**Example 3.** Solve $3^x=50$. Take $\ln$: $x\ln3=\ln50$, so $x=\dfrac{\ln50}{\ln3}\approx3.5609$. Check: $3^{3.5609}\approx50$.

**Example 4.** Solve $5e^{0.3t}=40$. Divide by $5$: $e^{0.3t}=8$. Take $\ln$: $0.3t=\ln8\approx2.0794$, so $t\approx6.9315$. With base $e$ the logarithm and the exponential cancel directly, which is why $e$ is the usual choice.

### 6. Why a language model adds logarithms

A model that writes a sequence token by token gives each token a probability. The probability of the whole sequence is the product of the token probabilities (Week 8 explains why). Take four tokens with probabilities $0.9$, $0.2$, $0.05$, $0.6$. The product is $0.0054$. By the product law,
$$\ln(0.0054)=\ln0.9+\ln0.2+\ln0.05+\ln0.6\approx-0.1054-1.6094-2.9957-0.5108=-5.2214,$$
and $e^{-5.2214}\approx0.0054$ recovers the product. Two facts make the sum the better quantity.

1. **Order is preserved.** $\ln$ is increasing, so the sequence with the larger probability has the larger log score. Comparing two candidates, as beam search does (resource W01E1), gives the same answer either way. For example, three tokens of probability $0.4$ give a product $0.064$ and a log score $3\ln0.4\approx-2.7489$; the triple $0.7,0.2,0.3$ gives $0.042$ and $\approx-3.1701$. The first candidate wins in both views.
2. **The product underflows; the sum does not.** A computer stores positive numbers in double precision down to about $2.2\times10^{-308}$, whose natural logarithm is about $-708.4$. A sequence of $2000$ tokens, each of probability $0.5$, has probability $2^{-2000}\approx10^{-602}$, far below that limit, and the computed product is exactly $0$. The log score is $2000\ln0.5\approx-1386.29$, an ordinary number. Figure 1.2 shows that each token adds a fixed amount to the log score, so the score is a straight line in the length, while the dashed line marks the level below which the product itself can no longer be stored.

![Three straight lines showing the natural log of a sequence probability against the number of tokens for per-token probabilities 0.9, 0.5 and 0.25, with a dashed horizontal line at minus 708.4](../../assets/figures/w01/d1-logscore.svg)

*Figure 1.2. The log score of a sequence of $n$ tokens with probability $p$ each is $n\ln p$. The dashed line is the natural logarithm of the smallest normal double-precision number; a product whose logarithm falls below it underflows.*

### 7. Check it by computer

```python
import numpy as np

p = np.array([0.9, 0.2, 0.05, 0.6])
print(np.prod(p), np.exp(np.sum(np.log(p))), np.sum(np.log(p)))
q = np.full(2000, 0.5)
print(np.prod(q), np.sum(np.log(q)))     # the product underflows to 0.0, the sum does not
print(np.log(10) / np.log(2))            # change of base: log_2 10
```

The first line shows the product and the value recovered from the sum of logs agreeing to rounding. The second shows the underflow.

## Today's work

<!-- plan:start -->
**Watch:** W01V1. **Read:** W01R1. Practice: Paul's practice problems for functions, inverse functions, exponentials, and logarithms.

**Task.** (a) Find the inverse of $f(x)=2x+3$ and check that $f^{-1}(f(x))=x$. (b) Evaluate $\log_2 32$ and $\ln(e^3)$. (c) A sequence of three tokens has probabilities $0.5$, $0.25$, and $0.1$. Find the probability of the sequence, then the sum of the natural logs of the three probabilities, and show that exponentiating the sum recovers the product. (d) Twenty tokens each have probability $0.5$. Find $\ln$ of the product by the sum rule and explain why $0.5^{20}\approx9.5\times10^{-7}$ is already tiny.

**Check.** (a) $f^{-1}(y)=\frac{y-3}{2}$; $f^{-1}(2x+3)=x$. (b) $5$ and $3$. (c) The product is $0.0125$; the sum of logs is $-0.6931-1.3863-2.3026=-4.3820$; $e^{-4.3820}\approx0.0125$. (d) $20\ln0.5=-13.863$; $e^{-13.863}\approx9.54\times10^{-7}$. The sum is easy to hold; the product shrinks toward the smallest numbers a computer can store as the sequence grows.

**Keep:** The rule $\ln(ab)=\ln a+\ln b$ and the inverse pair $\exp$ and $\ln$.
<!-- plan:end -->


## Practice with solutions

Work each problem on paper before opening the solution.

**A1 (routine).** Find the inverse of $f(x)=\dfrac x3+4$ and check it by computing $f(f^{-1}(y))$.

<details markdown="1">
<summary>Solution</summary>

From $y=\tfrac x3+4$: $\tfrac x3=y-4$, so $f^{-1}(y)=3y-12$. Check: $f(3y-12)=\tfrac{3y-12}{3}+4=y-4+4=y$.

</details>

**A2 (routine).** Evaluate $\log_5125$, $\log_48$ and $\log_2\tfrac1{64}$.

<details markdown="1">
<summary>Solution</summary>

$5^3=125$, so $\log_5125=3$. For $\log_48$ ask for the power of $4$ that gives $8$: $4^{3/2}=(\sqrt4)^3=8$, so the answer is $\tfrac32$. (By change of base, $\tfrac{\ln8}{\ln4}=\tfrac{3\ln2}{2\ln2}=\tfrac32$.) Finally $2^{-6}=\tfrac1{64}$, so $\log_2\tfrac1{64}=-6$.

</details>

**B1 (standard).** Find the inverse of $f(x)=3e^{2x}$, state its domain, and verify it in both orders.

<details markdown="1">
<summary>Solution</summary>

From $y=3e^{2x}$: $e^{2x}=\tfrac y3$, so $2x=\ln\tfrac y3$ and $f^{-1}(y)=\tfrac12\ln\tfrac y3$. Since $3e^{2x}>0$, the range of $f$ is $y>0$, which is the domain of $f^{-1}$. Check: $f(f^{-1}(y))=3e^{\ln(y/3)}=3\cdot\tfrac y3=y$, and $f^{-1}(f(x))=\tfrac12\ln e^{2x}=x$.

</details>

**B2 (standard).** Solve $7\cdot2^{x}=100$ for $x$ and check the answer.

<details markdown="1">
<summary>Solution</summary>

Divide by $7$: $2^x=\tfrac{100}{7}$. Take logarithms: $x=\dfrac{\ln(100/7)}{\ln2}\approx3.8365$. Check: $2^{3.8365}\approx14.29$, and $7\times14.29\approx100$. The answer lies between $3$ and $4$, as it must since $2^3=8<14.29<16=2^4$.

</details>

**C1 (stretch: when does the product underflow?).** Each token of a sequence has probability $0.3$. Using $\ln(2.2\times10^{-308})\approx-708.396$, find the smallest number of tokens $n$ for which $0.3^n$ falls below the smallest normal double-precision number. What is the log score at that length?

<details markdown="1">
<summary>Solution</summary>

We need $n\ln0.3<-708.396$. Since $\ln0.3\approx-1.2040$, dividing by the negative number reverses the inequality: $n>\dfrac{708.396}{1.2040}\approx588.4$. The smallest whole number is $n=589$. At that length the log score is $589\ln0.3\approx-709.1$, which is easy to store, although the product is not.

</details>

**D1 (find the error).** A student writes: "$\log_2(8+8)=\log_28+\log_28=3+3=6$." Find the mistake and give the correct values.

<details markdown="1">
<summary>Solution</summary>

The product law applies to $\log_2(8\cdot8)$, not to a sum. Here $8+8=16$ and $\log_216=4$. The student's $6$ is $\log_2 64=\log_2(8\cdot8)$. A quick plausibility check: $16$ is only twice $8$, so its logarithm should be exactly $1$ more than $\log_28=3$, giving $4$.

</details>

## Common mistakes

- **Treating $\ln(a+b)$ as $\ln a+\ln b$.** The law is for products. You notice it when a "simplified" answer disagrees with a calculator on a small case such as $\ln(2+3)$.
- **Reading $f^{-1}$ as $1/f$.** The inverse is a different function. Test it: the compositions $f^{-1}(f(x))$ and $f(f^{-1}(y))$ must both return the input.
- **Forgetting the domain.** $\ln x$ needs $x>0$, and the inverse of a function has the range of the original as its domain. Taking the logarithm of a negative or zero number is a sign that an earlier step went wrong.
- **Writing $\ln a/\ln b$ for $\ln(a/b)$.** The quotient law gives a difference $\ln a-\ln b$. The ratio of logarithms is the change-of-base formula.
- **Dividing by a negative number without flipping the inequality.** This happens when solving for $n$ in $n\ln p<c$ with $p<1$. Check with a value of $n$ that you know satisfies the original.

## Why it matters

Scoring a generated sequence as a sum of log-probabilities avoids underflow and gives the same ranking as the product (Inf), and the training loss for such a model is built from the same sum (Train). Beam search keeps the candidates with the highest log score at each step (Inf). Logarithms also appear whenever a quantity spans many orders of magnitude: Week 10 builds entropy and cross-entropy on them, and Week 4 uses base-$2$ exponentials and logarithms to describe floating-point numbers (HW).

## Self-test

1. Why is $f(x)=x^2$ on all real numbers not invertible, and how can you repair it?
2. Evaluate $\ln\dfrac1e$ and $\log_71$.
3. Simplify $\ln a^3-\ln a$ for $a>0$.
4. Is $\ln\dfrac ab=\dfrac{\ln a}{\ln b}$? Test with $a=e^3$ and $b=e$.
5. Why does comparing two sequences by log score give the same winner as comparing their probabilities?

<details markdown="1">
<summary>Answers</summary>

1. It is not one-to-one: $f(2)=f(-2)$. Restrict the domain to $x\ge0$ (or to $x\le0$).
2. $\ln e^{-1}=-1$ and $\log_71=0$.
3. $3\ln a-\ln a=2\ln a$.
4. No. For $a=e^3$ and $b=e$: $\ln\frac ab=\ln e^2=2$, but $\frac{\ln a}{\ln b}=\frac31=3$.
5. $\ln$ is an increasing function, so $p_1>p_2$ exactly when $\ln p_1>\ln p_2$.

</details>

## Teacher's notes

<details markdown="1">
<summary>Teacher's notes</summary>

**Emphasise.** The whole day rests on one proof: the product law for logarithms is the first law of exponents read backwards. Do that proof on the board, and let students see that nothing else is needed. Then connect it at once to the sequence score so that the identity has a purpose.

**Board plan (about 25 minutes).** Draw $2^x$ and $\log_2x$ with the line $y=x$ and mark $(3,8)$ and $(8,3)$. Write $u=\log_bx$, $v=\log_by$ and derive the product law in three lines. Finish with the four-token example, computing the product and the sum of logs side by side.

**Ask.** "What is the inverse of 'multiply by 3 then add 2'?" (Students should undo the steps in reverse order.) "Why can't you take $\ln(-1)$?" "What does a sequence score of $-5.2$ mean as a probability?"

**Spot the misconception.** Watch for $\ln(a+b)$ split into two logarithms, and for $\ln a/\ln b$ used for a quotient. A one-line numerical test, $\ln(2+3)$ against $\ln2+\ln3$, settles most cases.

**If time is short.** Do A1, B1, B2 and D1. Leave C1 for Day 7, but keep the underflow example in the notes because Week 10 relies on it.

</details>

## Go further

- Show that $\log_ab\cdot\log_ba=1$ for $a,b>0$ with $a,b\neq1$, using the change-of-base formula.
- For $0<b<1$ the function $b^x$ is decreasing. Sketch its graph and the graph of its inverse $\log_bx$, and say how the picture differs from Figure 1.1.
- Resource W01R9 (optional, not scheduled) previews how computers store numbers; read it ahead of Week 4 if you finish early.
