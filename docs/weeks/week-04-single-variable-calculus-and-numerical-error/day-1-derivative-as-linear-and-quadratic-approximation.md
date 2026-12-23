# Day 1: Derivative as Linear and Quadratic Approximation

**Today's question.** If you know a function and its slope at one point, how well can you predict its value at a nearby point, and how does the prediction improve when you also use the curvature?

**By the end of today you can:**

- write the linear approximation $f(a+h)\approx f(a)+f'(a)\,h$, prove that the tangent line is the only line whose error vanishes faster than $h$, and use it to estimate a value such as a cube root without a calculator;
- add the curvature term to get $f(a+h)\approx f(a)+f'(a)\,h+\tfrac12f''(a)\,h^2$, and say which sign the correction has;
- explain from a table of errors why the linear error shrinks like $h^2$ and the quadratic error like $h^3$;
- read the derivative as the gain of a small change, and use the chain rule to multiply gains through two stages;
- say where the approximation is trustworthy and where it is not.

**You need.** Limits and the derivative rules from school calculus (power, exponential, logarithm, sine, cosine, quotient rule), which are recalled below. Exponentials and logarithms (Week 1, Day 1: Functions, Inverses, Exponentials, and Logarithms), and sine and cosine (Week 1, Day 2: Trigonometry on the Unit Circle). From Week 3, Day 2 (Least Squares as Projection) you need only the idea that an approximation is judged by the size of its error.

## Study notes

### 1. The question behind the week

A computer never computes most functions exactly. It replaces them by something it can add and multiply, and it rounds every result. So every number you meet in applied mathematics has an error, and the useful question is always the same: how big is the error, and where does it come from? This week answers that question for the simplest tools, and today's tool is the tangent line.

### 2. The derivative

The derivative $f'(a)$ is the slope of the graph at $x=a$, defined as the limit of the slopes of chords.

> **Definition 4.1 (Derivative).** Let $f$ be defined on an open interval containing $a$. Then $f$ is *differentiable at $a$* if the limit
>
> $$f'(a)=\lim_{h\to0}\frac{f(a+h)-f(a)}{h}$$
>
> exists as a real number, the *derivative* of $f$ at $a$. If $f'$ exists on an open interval containing $a$ and is differentiable at $a$, then $f''(a)=(f')'(a)$ is the *second derivative*. In the same way, $f$ is *$n$ times differentiable at $a$* if $f^{(n-1)}$ exists on an open interval containing $a$ and is differentiable at $a$, and then $f^{(n)}(a)=(f^{(n-1)})'(a)$, with $f^{(0)}=f$. A function is $n$ times differentiable on an interval if it is so at every point of it.

The rules below are standard school calculus and are *stated*, not proved here.

- $(x^p)'=p\,x^{p-1}$ for any constant $p$, including fractions;
- $(e^x)'=e^x$ and $(\ln x)'=\dfrac1x$;
- $(\sin x)'=\cos x$ and $(\cos x)'=-\sin x$;
- $(\tanh x)'=1-\tanh^2x$.

The formula for $\tanh$ follows from $\tanh=\sinh/\cosh$, the quotient rule and $\cosh^2-\sinh^2=1$. Fractional powers are included in the first rule: for the cube root, $p=\tfrac13$, so $(x^{1/3})'=\tfrac13x^{-2/3}$. The chain rule is proved in Section 5.

### 3. The tangent line is the best straight-line approximation

Near $a$, the graph and its tangent line are almost the same curve. Write $h=x-a$ for the step from the base point.

> **Definition 4.2 (Linear approximation).** Let $f$ be differentiable at $a$. The *linear approximation* of $f$ at $a$ is the function of the step $h$
>
> $$L(h)=f(a)+f'(a)\,h,$$
>
> whose graph, drawn against $x=a+h$, is the tangent line. Its *error* is $r(h)=f(a+h)-L(h)$.

So $f(a+h)\approx f(a)+f'(a)\,h$. Many lines pass through the point $(a,f(a))$; the tangent line is special because its error vanishes *faster than $h$*, and it is the only one with that property.

> **Theorem 4.3 (The tangent line is the best linear approximation).** Let $f$ be defined on an open interval containing $a$.
>
> (i) If $f$ is differentiable at $a$, then $r(h)/h\to0$ as $h\to0$.
>
> (ii) Conversely, if there is a number $m$ such that $f(a+h)=f(a)+mh+s(h)$ for all small $h$, where $s(h)/h\to0$ as $h\to0$, then $f$ is differentiable at $a$ and $m=f'(a)$.

*Proof.* (i) $\dfrac{r(h)}{h}=\dfrac{f(a+h)-f(a)}{h}-f'(a)$, which tends to $0$ by Definition 4.1. (ii) Dividing by $h$ gives $\dfrac{f(a+h)-f(a)}{h}=m+\dfrac{s(h)}{h}\longrightarrow m$, so the limit in Definition 4.1 exists and equals $m$. $\square$

By (ii), a line through $(a,f(a))$ whose error vanishes faster than $h$ must have slope $f'(a)$. This is the sense in which the derivative is "the best linear approximation", and it is the idea Week 5 reuses with several variables.

**Worked example 1 (a cube root).** Estimate $\sqrt[3]{8.3}$ from $a=8$, where $\sqrt[3]{8}=2$. With $f(x)=x^{1/3}$: $f'(x)=\tfrac13x^{-2/3}$, so $f'(8)=\tfrac13\cdot\tfrac14=\tfrac1{12}$. With $h=0.3$:
$$\sqrt[3]{8.3}\approx2+\frac{0.3}{12}=2.025.$$
The true value is $2.024694$, so the estimate is too large by $3.1\times10^{-4}$. It is too large because the graph of $x^{1/3}$ bends downwards, away from its tangent line.

### 4. Adding the curvature

The tangent line misses the bend. Ask for a parabola $q(h)=f(a)+f'(a)h+c\,h^2$ that also has the right curvature, meaning $q''(0)=f''(a)$. Since $q''(h)=2c$, we need $c=\tfrac12f''(a)$.

> **Definition 4.4 (Quadratic approximation).** Let $f$ be twice differentiable at $a$. The *quadratic approximation* of $f$ at $a$ is
>
> $$Q(h)=f(a)+f'(a)\,h+\tfrac12f''(a)\,h^2,$$
>
> the polynomial of degree at most $2$ with $Q(0)=f(a)$, $Q'(0)=f'(a)$ and $Q''(0)=f''(a)$.

So $f(a+h)\approx f(a)+f'(a)\,h+\tfrac12f''(a)\,h^2$. The factor $\tfrac12$ is not decoration. It is what makes $Q$ and $f$ have the same second derivative at $a$. The pattern is "value, plus slope times step, plus half the curvature times step squared", and Day 2 shows it continues forever.

**Worked example 1, continued.** $f''(x)=-\tfrac29x^{-5/3}$, so $f''(8)=-\tfrac2{9\cdot32}=-\tfrac1{144}$. The correction is $\tfrac12\cdot\bigl(-\tfrac1{144}\bigr)(0.3)^2=-3.125\times10^{-4}$, and
$$\sqrt[3]{8.3}\approx2.025-0.0003125=2.0246875.$$
The error is now $6.4\times10^{-6}$, about fifty times smaller. The correction is negative because $f''(8)<0$: the graph bends downwards.

**Worked example 2 (how the error scales).** Take $f(x)=\ln x$ at $a=1$: $f'(1)=1$, $f''(1)=-1$. The two approximations are $\ln(1+h)\approx h$ and $\ln(1+h)\approx h-\tfrac12h^2$.

| step | ln(1+h) | linear error | quadratic error |
|---|---|---|---|
| h = 0.2 | 0.182322 | -1.77e-02 | 2.32e-03 |
| h = 0.1 | 0.095310 | -4.69e-03 | 3.10e-04 |

Here error means true value minus estimate. Halving $h$ divides the linear error by $3.8$ and the quadratic error by $7.5$. These ratios tend to $4=2^2$ and $8=2^3$ as $h$ shrinks, which is what Figure 4.1 shows on logarithmic axes: straight lines with slopes $2$ and $3$. The numbers suggest a law, which Day 3 proves.

> **Proposition 4.5 (How fast the errors vanish).** Let $f$ be defined on an open interval $I$ containing $a$.
>
> (i) If $f$ is twice differentiable on $I$ and $f''$ is continuous at $a$, then $\dfrac{f(a+h)-L(h)}{h^2}\to\tfrac12f''(a)$ as $h\to0$.
>
> (ii) If $f$ is three times differentiable on $I$ and $f'''$ is continuous at $a$, then $\dfrac{f(a+h)-Q(h)}{h^3}\to\tfrac16f'''(a)$ as $h\to0$.
>
> (iii) Under the hypotheses of (i), if $f''(a)>0$ then $f(a+h)>L(h)$ for every small enough $h\neq0$: near $a$ the graph lies above its tangent line. If $f''(a)<0$, it lies below.

*Proof.* Parts (i) and (ii) are the cases $n=1$ and $n=2$ of Corollary 4.17, which Day 3 proves from Taylor's theorem; they are used here and proved there. For (iii), the ratio in (i) tends to the positive number $\tfrac12f''(a)$, so it is positive for every small enough $h\neq0$; multiply by $h^2>0$. The case $f''(a)<0$ is the same with the signs reversed. $\square$

So the linear error is about $\tfrac12f''(a)h^2$ and the quadratic error about $\tfrac16f'''(a)h^3$. For $\ln$ at $1$ these are $-\tfrac12h^2$ and $\tfrac13h^3$, and the table agrees: $-\tfrac12(0.1)^2=-5\times10^{-3}$ against $-4.69\times10^{-3}$.

**Sign of the correction.** The term $\tfrac12f''(a)h^2$ has the sign of $f''(a)$ whatever the sign of $h$, because $h^2>0$. By Proposition 4.5(iii), if $f''(a)<0$ the graph lies below its tangent near $a$ and the correction lowers the estimate; if $f''(a)>0$ the graph lies above the tangent and the correction raises it. Worked example 1 is the first case.

![Left: the graph of ln x with its tangent line and its parabola at x equals 1, both touching the graph at that point. Right: on logarithmic axes the linear error follows a line of slope 2 and the quadratic error a line of slope 3 as the step h varies from 0.001 to 0.2](../../assets/figures/w04/d1-linear-quadratic.svg)

*Figure 4.1. Left: $\ln x$ with its tangent line and its parabola at $x=1$. Right: the errors of the two estimates of $\ln(1+h)$ against the step $h$, on logarithmic axes.*

**Where it fails.** Both formulas are local. For $h=2$ the tangent line of $\ln x$ at $1$ gives $\ln3\approx2$, while $\ln3=1.10$. The approximation is good when $h$ is small compared with the distance over which $f'$ and $f''$ change appreciably. Check this by asking whether the correction term is small; if it is not, the linear estimate is not to be trusted.

### 5. The derivative as a gain, and the chain rule

If the input changes by $h$, the output changes by about $f'(a)\,h$. So $f'(a)$ is the *gain* of the function near $a$: the factor by which small changes are amplified or damped.

Take $\tanh$, the S-shaped curve of Figure 4.2. Its slope $1-\tanh^2x$ is $1$ at $x=0$, $0.0707$ at $x=2$, $0.0099$ at $x=3$ and $0.0013$ at $x=4$. Near $x=3$ a change of $0.1$ in the input changes the output by only about $0.001$: the graph is nearly flat there, so the input barely matters.

![The curve y equals tanh x rising from minus 1 to 1, and its slope 1 minus tanh squared x, which is 1 at x equals 0 and falls to 0.07 at x equals 2 and 0.0013 at x equals 4](../../assets/figures/w04/d1-tanh-gain.svg)

*Figure 4.2. $\tanh x$ and its slope. The slope is the gain of the linear approximation, and it is close to zero wherever the curve is flat.*

**Gains multiply.** If $y=f(g(x))$ and $x$ moves by $h$, then $g$ moves by about $g'(x)h$, and $f$ turns that change into about $f'(g(x))\,g'(x)\,h$. The product of the two gains is the chain rule.

> **Theorem 4.6 (Chain rule).** Let $g$ be differentiable at $x$, and let $f$ be defined on an open interval containing $g(x)$ and differentiable at $g(x)$. Then $f\circ g$ is differentiable at $x$ and
>
> $$(f\circ g)'(x)=f'(g(x))\,g'(x).$$

*Proof.* Write $y=g(x)$ and $k(h)=g(x+h)-g(x)$. Then $k(h)/h\to g'(x)$, so $k(h)=h\cdot\frac{k(h)}{h}\to0$; in particular $g(x+h)$ lies in the interval where $f$ is defined once $h$ is small. Let $\varphi(k)=\dfrac{f(y+k)-f(y)}{k}-f'(y)$ for $k\neq0$ and $\varphi(0)=0$. By Definition 4.1, $\varphi(k)\to0=\varphi(0)$ as $k\to0$, and $f(y+k)-f(y)=\bigl(f'(y)+\varphi(k)\bigr)k$ for every small $k$, including $k=0$. Put $k=k(h)$ and divide by $h$:
$$\frac{f(g(x+h))-f(g(x))}{h}=\bigl(f'(y)+\varphi(k(h))\bigr)\,\frac{k(h)}{h}.$$
As $h\to0$, $k(h)\to0$, so $\varphi(k(h))\to0$, while $k(h)/h\to g'(x)$. The right side tends to $f'(y)\,g'(x)$. $\square$

The function $\varphi$ is there so that the proof never divides by $k(h)$, which can be $0$ for some $h\neq0$.

Passing a signal through ten stages that each have gain $0.0707$ leaves a gain of $0.0707^{10}\approx3\times10^{-12}$, by the chain rule applied ten times. A tiny gain at one stage can silence everything behind it, which is why saturated stages are a known problem in neural-network training.

### 6. Check it by computer

```python
import numpy as np

for h in (0.2, 0.1, 0.05, 0.001):
    exact = np.log(1 + h)
    e1 = exact - h                      # error of the linear estimate
    e2 = exact - (h - h**2 / 2)         # error of the quadratic estimate
    print(h, e1, e2, e1 / h**2, e2 / h**3)
```

The last two columns settle near $-\tfrac12=\tfrac12f''(1)$ and $\tfrac13=\tfrac16f'''(1)$, because $f'''(1)=2$. That is Proposition 4.5, measured.

### 7. What to carry forward

Linear approximation uses $f(a)$ and $f'(a)$; the quadratic uses $f''(a)$ as well. Each added derivative buys one more power of $h$ in the error. Day 2 continues the pattern to all orders, Day 3 puts a bound on what is left over, and Week 5 repeats the same two steps for functions of several variables.

## Today's work

<!-- plan:start -->
**Watch:** W04V1 (clips 1-4) and W04V2 (clips 1-2). **Read:** W04R1 (section 2.1) and W04E1. Practice: the worked examples attached to sessions 23 and 25.

**Task.** (a) Use $f(x)=\sqrt x$ at $x=4$ to estimate $\sqrt{4.1}$ by the linear approximation and find the error against $\sqrt{4.1}=2.024846$. (b) Add the quadratic term using $f''(x)=-\tfrac14x^{-3/2}$ and find the new error. (c) For $e^x$ at $0$, write the linear and quadratic approximations and use them for $e^{0.1}$. (d) Explain in one sentence why a sigmoid with a nearly flat graph gives a gradient close to zero.

**Check.** (a) $f'(4)=\tfrac14$, so $\sqrt{4.1}\approx2+0.1/4=2.025$, error $1.5\times10^{-4}$. (b) $f''(4)=-\tfrac1{32}$, so the correction is $\tfrac12\cdot(-\tfrac1{32})(0.1)^2=-1.5625\times10^{-4}$ and the estimate is $2.02484375$, which differs from the true value by about $1.9\times10^{-6}$. (c) $1+x$ gives $1.1$ and $1+x+\tfrac{x^2}2$ gives $1.105$; the true value is $1.105171$. (d) The derivative is the slope of the linear approximation; a flat curve has slope near zero.

**Keep:** The pattern "value plus slope times step plus half curvature times step squared" and the two error sizes.
<!-- plan:end -->

## Practice with solutions

Work each problem on paper before opening the solution.

**A1 (routine).** Estimate $1/2.1$ by the linear approximation of $f(x)=1/x$ at $a=2$, then by the quadratic approximation. Give both errors.

<details markdown="1">

<summary>Solution</summary>

$f'(x)=-1/x^2$, so $f'(2)=-\tfrac14$; $f''(x)=2/x^3$, so $f''(2)=\tfrac14$. With $h=0.1$ the linear estimate is $0.5-0.025=0.475$. The curvature term is $\tfrac12\cdot\tfrac14\cdot0.01=0.00125$, so the quadratic estimate is $0.47625$. The true value is $0.476190$, so the errors (true minus estimate) are $1.2\times10^{-3}$ and $-6.0\times10^{-5}$. The correction is positive because $f''>0$, and here it slightly overshoots.

</details>

**A2 (routine).** Use the approximations of $\cos x$ at $a=0$ to estimate $\cos0.2$. What is special about the linear approximation here?

<details markdown="1">

<summary>Solution</summary>

$f'(x)=-\sin x$ gives $f'(0)=0$, and $f''(x)=-\cos x$ gives $f''(0)=-1$. The linear estimate is $\cos 0.2\approx1$, with no information in the slope at all. The quadratic estimate is $1-\tfrac12(0.2)^2=0.98$. The true value is $0.980067$, so the errors are $-1.99\times10^{-2}$ and $6.7\times10^{-5}$. When the slope is zero, all of the improvement comes from the curvature.

</details>

**B1 (standard).** A circle of radius $5$ grows to radius $5.1$. Estimate the increase in area $A=\pi r^2$ by the linear approximation, find the exact increase, and show that the quadratic term accounts for the whole difference.

<details markdown="1">

<summary>Solution</summary>

$A'(r)=2\pi r$, so the linear estimate is $2\pi\cdot5\cdot0.1=\pi\approx3.1416$. The exact increase is $\pi(5.1^2-5^2)=\pi\cdot1.01=3.1730$. The difference is $0.0314=\pi(0.1)^2$. The quadratic term is $\tfrac12A''h^2=\tfrac12\cdot2\pi\cdot0.01=0.0314$, the same. For a quadratic function the quadratic approximation is exact, because every higher derivative is zero.

</details>

**C1 (stretch: two stages).** Let $g(x)=\tanh(\tanh x)$. Use the chain rule to find $g'(1)$, then estimate $g(1.05)$ by the linear approximation and compare with the true value.

<details markdown="1">

<summary>Solution</summary>

Let $u=\tanh1=0.761594$. Then $g'(1)=(1-\tanh^2u)\cdot(1-\tanh^21)=0.587817\times0.419974=0.2469$. Also $g(1)=\tanh u=0.642015$. The estimate is $g(1.05)\approx0.642015+0.05\times0.2469=0.654358$. The true value is $0.653742$, an error of $-6.2\times10^{-4}$. The overall gain $0.2469$ is the product of the two stage gains, and it is smaller than either of them taken alone would suggest.

</details>

**D1 (find the error).** A student estimates $\ln1.2$ at $a=1$ and writes: "$\ln1.2\approx\ln1+f'(1)\cdot1.2=0+1\cdot1.2=1.2$." Find the mistake without a calculator, then give the correct estimate.

<details markdown="1">

<summary>Solution</summary>

The step in the formula is $h=x-a=0.2$, not $x=1.2$. A sanity check shows the answer is impossible: $1.2 < e$, so $\ln1.2<\ln e=1$, yet the student got $1.2$. Correct: $\ln1.2\approx0+1\cdot0.2=0.2$, and with the curvature term, $0.2-\tfrac12(0.2)^2=0.18$. The true value is $0.1823$.

</details>

**E1 (transfer: values without a formula).** A measurement gives $f(2)=3$, $f'(2)=-0.5$ and $f''(2)=0.4$. Estimate $f(2.2)$ and $f(1.9)$ with the quadratic approximation.

<details markdown="1">

<summary>Solution</summary>

For $h=0.2$: $3+(-0.5)(0.2)+\tfrac12(0.4)(0.04)=3-0.1+0.008=2.908$. For $h=-0.1$: $3+(-0.5)(-0.1)+\tfrac12(0.4)(0.01)=3+0.05+0.002=3.052$. The curvature term is positive in both cases, even though one step goes right and the other left.

</details>

## Common mistakes

- **Using $x$ instead of $h=x-a$.** The step is the distance from the base point. A sign of this slip: the estimate is far from $f(a)$ although $x$ is close to $a$.
- **Forgetting the $\tfrac12$ in the curvature term.** Without it the parabola has second derivative $2f''(a)$. Test: for $f(x)=x^2$ at $a=0$ the quadratic approximation must reproduce $x^2$ exactly.
- **Slipping on the exponent.** The derivative of $x^{1/3}$ is $\tfrac13x^{-2/3}$, because $\tfrac13-1=-\tfrac23$. Write the subtraction out before you substitute a value.
- **Using the approximation far from $a$.** Compare the size of the correction term with the linear term; if they are of similar size, $h$ is too large.
- **Thinking a small slope means the function is small.** The slope measures change, not size: $\tanh$ is close to $1$ where its slope is close to $0$.

## Why it matters

A neural-network layer with a saturating activation has gain close to zero in its flat regions, so the chain rule multiplies tiny gains and almost no learning signal passes back through the layer (Train). A simulation that takes a step of size $h$ is trusting the linear or quadratic approximation over that step, and a smaller step buys an error that falls like a power of $h$ (Sim). Every later calculus step in the course, from the gradient to the Hessian, is today's formula with more variables.

## Self-test

1. Write the linear approximation of $f$ near $a$, and say what its error does as $h\to0$.
2. For $f(x)=e^{-x}$ at $0$, what are $f(0)$, $f'(0)$ and $f''(0)$?
3. If halving $h$ divides the error of an approximation by $8$, which power of $h$ is the error?
4. For a function with $f''>0$ near $a$, does the tangent line lie above or below the graph?
5. A stage has gain $0.3$ and the next has gain $0.2$. What is the gain of the two together, and why?

<details markdown="1">

<summary>Answers</summary>

1. $f(a+h)\approx f(a)+f'(a)h$; the error vanishes faster than $h$ (it behaves like $h^2$ when $f''(a)\neq0$).
2. $f(0)=1$, $f'(0)=-1$, $f''(0)=1$.
3. The error is proportional to $h^3$, since $2^3=8$.
4. Below: a convex graph lies above its tangent line.
5. $0.06$. A change $h$ becomes $0.3h$ after the first stage and $0.2\times0.3h$ after the second.

</details>

## Teacher's notes

<details markdown="1">

<summary>Teacher's notes</summary>

**Emphasise.** The derivative is a number that predicts, not only a slope to be computed. Keep returning to "how big is the error, and which power of $h$ is it?", because the habit is the point of the whole week. Say aloud that the quadratic term is the same pattern as the linear term, one derivative further. Do the proof of Theorem 4.3 in full: it is Definition 4.1 read in both directions, and it is what "best linear approximation" means.

**Board plan (about 25 minutes).** Draw $\ln x$ with its tangent and parabola at $1$ (Figure 4.1, left) and mark the gap at $x=1.2$. Work the cube root together. Then put the two-row error table of Example 2 on the board and ask for the ratios before giving them.

**Ask.** Before computing, ask whether the tangent line will overestimate or underestimate, and why. Ask what the quadratic term is for a straight line.

**Spot the misconception.** Students who write $\ln1.2\approx1.2$ are using $x$ for $h$. Ask for a plausibility check (is $\ln1.2$ bigger than $1$?). Students who treat a small slope as a small function value need to see $\tanh$ at $x=4$.

**If time is short.** Do A1, D1 and E1 in class. Leave B1 and C1 for the evening, and set Section 5, including the proof of Theorem 4.6, as reading, since Week 6 builds on it.

</details>

## Go further

- Show that the quadratic approximation of $x^3$ at $a=1$ has error exactly $h^3$, and explain why no approximation of degree $2$ can do better for a cubic with nonzero third derivative.
- For $f(x)=\tfrac1{1+e^{-x}}$ (the logistic function) show that $f'=f(1-f)$ and find where its slope is largest. Compare its slope at $x=5$ with the slope of $\tanh$ at $x=2$.
- Resource W04R1 views the derivative as a linear operator; read ahead to see how the same idea is stated for functions of a vector.
