# Day 2: Trigonometry on the Unit Circle

**Today's question.** How are angles measured, and how do cosine and sine turn an angle into a point on a circle?

**By the end of today you can:**

- convert between degrees and radians and use $s=r\theta$ for arc length;
- read $\cos\theta$ and $\sin\theta$ for the special angles from the unit circle, using a reference angle and the signs of the quadrants;
- write the point at angle $\theta$ on a circle of radius $r$ as $(r\cos\theta,\,r\sin\theta)$;
- use $\sin^2\theta+\cos^2\theta=1$ and $\tan\theta=\sin\theta/\cos\theta$ to check values and to find one from another;
- solve $\sin x=c$, $\cos x=c$ and $\tan x=c$ on an interval, finding every solution and not only the one a calculator gives.

**You need.** School geometry: Pythagoras' theorem, similar triangles, and the right-triangle ratios sine, cosine and tangent. From Day 1, the idea that an inverse function is defined only on a restricted domain.

## Study notes

### 1. Radians

A full turn is $360^\circ$. The radian is the angle measure that makes the arithmetic of circles simplest.

> **Definition 1.11 (Radian measure).** Let an angle at the centre of a circle of radius $r>0$ cut off an arc of length $s$. The measure of the angle in *radians* is $\theta=s/r$. Equivalently, the arc length is
>
> $$s=r\theta.$$

The ratio $s/r$ does not depend on $r$, because circles are similar figures. A full turn has arc length $2\pi r$, so a full turn is $2\pi$ radians, and
$$\pi\ \text{rad}=180^\circ,\qquad \text{radians}=\text{degrees}\times\frac{\pi}{180},\qquad \text{degrees}=\text{radians}\times\frac{180}{\pi}.$$
Examples: $72^\circ=72\cdot\frac{\pi}{180}=\frac{2\pi}{5}$; $\frac{7\pi}{4}$ rad $=\frac74\cdot180^\circ=315^\circ$; one radian is about $57.2958^\circ$. On a circle of radius $5$, the angle $72^\circ$ cuts off an arc of length $5\cdot\frac{2\pi}{5}=2\pi\approx6.2832$.

Angles are measured anticlockwise from the positive $x$-axis; negative angles go clockwise. Angles that differ by a multiple of $2\pi$ point the same way. From now on, and in all calculus, angles are in radians unless a degree sign says otherwise.

### 2. The unit circle

The *unit circle* is the set of points $(x,y)$ with $x^2+y^2=1$. On it, an arc of length $\theta$ subtends an angle of exactly $\theta$ radians, so travelling a distance along the circle and turning through an angle are the same thing.

> **Definition 1.12 (Cosine, sine and tangent).** For real $\theta$, let $P(\theta)$ be the point of the unit circle reached from $(1,0)$ by travelling an arc of length $\lvert\theta\rvert$, anticlockwise if $\theta>0$ and clockwise if $\theta<0$. Then $\cos\theta$ and $\sin\theta$ are its coordinates:
>
> $$P(\theta)=(\cos\theta,\sin\theta).$$
>
> Where $\cos\theta\ne0$, the *tangent* is $\tan\theta=\dfrac{\sin\theta}{\cos\theta}$.

For an acute angle this agrees with the school definition (adjacent over hypotenuse, opposite over hypotenuse) in the right triangle with hypotenuse $1$ drawn from the origin to the point. The definition also works for any angle, positive or negative, large or small. The tangent is the slope of the line from the origin to $P(\theta)$; it is undefined where $\cos\theta=0$. The reciprocals $\sec$, $\csc$ and $\cot$ exist (resource W01V5) but we do not need them.

> **Proposition 1.13 (Pythagorean identity).** For every real $\theta$,
>
> $$\cos^2\theta+\sin^2\theta=1.$$

*Proof.* The point $P(\theta)=(\cos\theta,\sin\theta)$ lies on the unit circle, whose points satisfy $x^2+y^2=1$. $\square$

This is Pythagoras' theorem again, and it is the first check to use on any computed pair of values.

### 3. The special angles, from geometry

You do not need to memorise a table if you can rebuild it from two triangles.

**The angle $\frac\pi4$ ($45^\circ$).** The right triangle with hypotenuse $1$ and two equal angles has two equal legs $x$. Pythagoras gives $2x^2=1$, so $x=\frac{\sqrt2}{2}$. Hence $\cos\frac\pi4=\sin\frac\pi4=\frac{\sqrt2}{2}$ and $\tan\frac\pi4=1$.

**The angle $\frac\pi6$ ($30^\circ$).** Cut an equilateral triangle of side $1$ in half. The half has hypotenuse $1$, a short leg $\frac12$ and a long leg of length $\sqrt{1-\frac14}=\frac{\sqrt3}{2}$. The short leg is opposite the $30^\circ$ angle, so $\sin\frac\pi6=\frac12$ and $\cos\frac\pi6=\frac{\sqrt3}{2}$.

The angle $\frac\pi2$ gives the point $(0,1)$ and $0$ gives $(1,0)$.

$$\begin{array}{c|ccccc}
\theta & 0 & \frac\pi6 & \frac\pi4 & \frac\pi3 & \frac\pi2\\ \hline
\cos\theta & 1 & \frac{\sqrt3}{2} & \frac{\sqrt2}{2} & \text{to fill} & 0\\
\sin\theta & 0 & \frac12 & \frac{\sqrt2}{2} & \text{to fill} & 1
\end{array}$$

The column for $\frac\pi3$ is part of today's work. The symmetry that fills it is the mirror in the line at $\frac\pi4$, which swaps the two coordinates: $\cos\left(\frac\pi2-\theta\right)=\sin\theta$ and $\sin\left(\frac\pi2-\theta\right)=\cos\theta$ (part (iv) of Proposition 1.14 below).

### 4. Reference angles and quadrants

Every other angle in the circle reduces to one in the first quadrant by a symmetry of the circle.

> **Proposition 1.14 (Periodicity and symmetry).** For every real $\theta$:
>
> (i) $\cos(\theta+2\pi)=\cos\theta$ and $\sin(\theta+2\pi)=\sin\theta$;
>
> (ii) $\cos(-\theta)=\cos\theta$ and $\sin(-\theta)=-\sin\theta$;
>
> (iii) $\cos(\pi-\theta)=-\cos\theta$, $\sin(\pi-\theta)=\sin\theta$, $\cos(\pi+\theta)=-\cos\theta$ and $\sin(\pi+\theta)=-\sin\theta$;
>
> (iv) $\cos\left(\frac\pi2-\theta\right)=\sin\theta$ and $\sin\left(\frac\pi2-\theta\right)=\cos\theta$;
>
> (v) $\tan(\theta+\pi)=\tan\theta$ wherever $\cos\theta\ne0$.
>
> So cosine and sine have period $2\pi$, and tangent has period $\pi$.

*Proof.* (i) Adding $2\pi$ adds one full turn, which returns to the same point. For the others, use symmetries of the circle that map it onto itself. Reflection in the $x$-axis fixes $(1,0)$ and reverses the direction of travel, so it maps $P(\theta)$ to $P(-\theta)$; as it sends $(x,y)$ to $(x,-y)$, this gives (ii). Reflection in the $y$-axis maps $(1,0)$ to $(-1,0)=P(\pi)$ and reverses direction, so it maps $P(\theta)$ to $P(\pi-\theta)$; as it sends $(x,y)$ to $(-x,y)$, this gives the first pair in (iii). The half turn about the origin maps $(1,0)$ to $P(\pi)$ and keeps the direction, so it maps $P(\theta)$ to $P(\pi+\theta)$, and it sends $(x,y)$ to $(-x,-y)$. Reflection in the line $y=x$ maps $(1,0)$ to $(0,1)=P\left(\frac\pi2\right)$ and reverses direction, so it maps $P(\theta)$ to $P\left(\frac\pi2-\theta\right)$, and it sends $(x,y)$ to $(y,x)$; this is (iv). Finally (v) follows from the second pair in (iii): $\tan(\theta+\pi)=\frac{-\sin\theta}{-\cos\theta}=\tan\theta$. $\square$

In practice: find the first-quadrant *reference angle* between the point and the $x$-axis, take its values, then attach the signs of the quadrant ($\cos$ is negative on the left, $\sin$ negative below the axis).

**Example 1.** The point at angle $\frac{5\pi}{6}$ on a circle of radius $4$. The reference angle is $\pi-\frac{5\pi}6=\frac\pi6$. The point is in the second quadrant, so $\cos$ is negative: $\cos\frac{5\pi}{6}=-\frac{\sqrt3}{2}$ and $\sin\frac{5\pi}6=\frac12$ (Figure 1.3, left). A point at angle $\theta$ on a circle of radius $r$ is $(r\cos\theta,\,r\sin\theta)$, so the answer is $\left(4\cdot(-\frac{\sqrt3}2),\,4\cdot\frac12\right)=(-2\sqrt3,\,2)$. Check the radius: $12+4=16=4^2$.

**Example 2.** The point at $\frac{7\pi}{4}$ on the unit circle. The reference angle is $2\pi-\frac{7\pi}4=\frac\pi4$, in the fourth quadrant ($\cos>0$, $\sin<0$): $\left(\frac{\sqrt2}2,-\frac{\sqrt2}2\right)$. Check: $\frac12+\frac12=1$.

### 5. Solving trigonometric equations

Sine is not one-to-one on $\mathbb R$, so by Proposition 1.3 it has no inverse there. Restricting the domain, as for $x^2$ on Day 1, repairs this.

> **Definition 1.15 (Principal inverse trigonometric functions).** For $-1\le c\le1$, $\arcsin c$ is the unique $x\in[-\frac\pi2,\frac\pi2]$ with $\sin x=c$, and $\arccos c$ is the unique $x\in[0,\pi]$ with $\cos x=c$. For every real $c$, $\arctan c$ is the unique $x\in(-\frac\pi2,\frac\pi2)$ with $\tan x=c$.

On each of these intervals the function is strictly monotone, which the picture of the circle shows, so the definition makes sense. A calculator returns exactly these values: one answer from a restricted range. The circle gives the other solutions.

> **Proposition 1.16 (Solutions on one turn).** Let $-1<c<1$.
>
> (a) The equation $\sin x=c$ has exactly two solutions in $[0,2\pi)$: the numbers in $[0,2\pi)$ that differ by a multiple of $2\pi$ from $x_0=\arcsin c$ and from $\pi-x_0$.
>
> (b) The equation $\cos x=c$ has exactly two solutions in $[0,2\pi)$: $x_0=\arccos c$ and $2\pi-x_0$.
>
> (c) For every real $c$, the equation $\tan x=c$ has exactly two solutions in $[0,2\pi)$: the numbers in $[0,2\pi)$ that differ by a multiple of $2\pi$ from $x_0=\arctan c$ and from $x_0+\pi$.
>
> All real solutions are found by adding integer multiples of $2\pi$ to these.

*Proof.* Each point of the unit circle is $P(x)$ for exactly one $x\in[0,2\pi)$. (a) The solutions are the angles of the points of the circle at height $c$. The line $y=c$ with $\lvert c\rvert<1$ meets the circle in exactly two points, $\left(\pm\sqrt{1-c^2},c\right)$, which are mirror images in the $y$-axis. One of them is $P(x_0)$, and by Proposition 1.14 (iii) its mirror image is $P(\pi-x_0)$. (b) The line $x=c$ meets the circle in the two points $\left(c,\pm\sqrt{1-c^2}\right)$, mirror images in the $x$-axis: $P(x_0)$ and, by Proposition 1.14 (i) and (ii), $P(-x_0)=P(2\pi-x_0)$. (c) $\tan x=c$ says that $P(x)$ lies on the line $y=cx$ through the origin, which meets the circle in two opposite points $P(x_0)$ and $P(x_0+\pi)$. $\square$

In words: **$\sin x=c$** has the two solutions $x_0$ and $\pi-x_0$ (the two points of the circle at height $c$). **$\cos x=c$** has $x_0$ and $2\pi-x_0$ (two points with the same horizontal position). **$\tan x=c$** has $x_0$ and $x_0+\pi$ (a line through the origin meets the circle twice). Figure 1.3, right, shows the two solutions of $\sin x=\frac12$ as the crossings of the sine curve with a horizontal line.

**Example 3.** Solve $\cos x=-\frac{\sqrt2}2$ on $[0,2\pi)$. The reference angle is $\frac\pi4$. Cosine is negative in the second and third quadrants, giving $x=\pi-\frac\pi4=\frac{3\pi}4$ and $x=\pi+\frac\pi4=\frac{5\pi}4$.

**Example 4.** Solve $\sin x=0.3$. The calculator gives $x_0=\arcsin0.3\approx0.3047$. The second solution is $\pi-0.3047\approx2.8369$. Both give $\sin x=0.3$.

**Example 5.** Solve $\tan x=-\sqrt3$. Since $\tan\frac\pi3=\sqrt3$, the reference angle is $\frac\pi3$. Tangent is negative in the second and fourth quadrants: $x=\pi-\frac\pi3=\frac{2\pi}3$ and $x=2\pi-\frac\pi3=\frac{5\pi}3$ (which differ by $\pi$, as the period predicts).

![Left: the unit circle with sixteen marked points and the point at five pi over six joined to its reference angle. Right: the graph of sine with a horizontal line at one half crossing it at pi over six and five pi over six](../../assets/figures/w01/d2-unit-circle.svg)

*Figure 1.3. Left: the point at angle $\frac{5\pi}6$ has coordinates $\left(-\frac{\sqrt3}2,\frac12\right)$, the mirror image of the point at $\frac\pi6$. Right: $\sin x=\frac12$ has the two solutions $\frac\pi6$ and $\frac{5\pi}6$ in $[0,2\pi)$.*

### 6. Two identities you will meet again

> **Theorem 1.17 (Angle-addition formulas).** For all real $\alpha$ and $\beta$,
>
> $$\cos(\alpha+\beta)=\cos\alpha\cos\beta-\sin\alpha\sin\beta,\qquad \sin(\alpha+\beta)=\sin\alpha\cos\beta+\cos\alpha\sin\beta.$$

*Proof.* A rotation of the circle about its centre preserves distances, so the chord from $P(\beta)$ to $P(\alpha)$ has the same length as the chord from $P(0)=(1,0)$ to $P(\alpha-\beta)$: both join two points an arc $\alpha-\beta$ apart. Square the two lengths and set them equal:
$$(\cos\alpha-\cos\beta)^2+(\sin\alpha-\sin\beta)^2=\bigl(\cos(\alpha-\beta)-1\bigr)^2+\sin^2(\alpha-\beta).$$
Expand both sides and use Proposition 1.13 three times: the left side is $2-2(\cos\alpha\cos\beta+\sin\alpha\sin\beta)$ and the right side is $2-2\cos(\alpha-\beta)$. Hence $\cos(\alpha-\beta)=\cos\alpha\cos\beta+\sin\alpha\sin\beta$. Replace $\beta$ by $-\beta$ and use Proposition 1.14 (ii) to get the formula for $\cos(\alpha+\beta)$. For the sine, Proposition 1.14 (iv) and the formula just proved give
$$\sin(\alpha+\beta)=\cos\left(\left(\tfrac\pi2-\alpha\right)-\beta\right)=\cos\left(\tfrac\pi2-\alpha\right)\cos\beta+\sin\left(\tfrac\pi2-\alpha\right)\sin\beta=\sin\alpha\cos\beta+\cos\alpha\sin\beta.\ \square$$

Day 5 meets these formulas again: multiplying two complex numbers on the unit circle reproduces them in one line. One use: $\cos75^\circ=\cos(45^\circ+30^\circ)=\frac{\sqrt2}2\cdot\frac{\sqrt3}2-\frac{\sqrt2}2\cdot\frac12=\frac{\sqrt6-\sqrt2}4\approx0.2588$.

> **Corollary 1.18 (Double-angle formulas).** For every real $\theta$, $\cos2\theta=\cos^2\theta-\sin^2\theta$ and $\sin2\theta=2\sin\theta\cos\theta$.

*Proof.* Set $\alpha=\beta=\theta$ in Theorem 1.17. $\square$

The second reason to care is the wave. The graph of $\sin x$ in Figure 1.3 is the height of a point travelling round the circle at constant speed. The function $\sin(2\pi ft)$ completes $f$ cycles each second, so its period is $1/f$: for $f=5$ it is $0.2$ seconds. This is the form in which sinusoids enter Weeks 16 and 17.

### 7. Check it by computer

```python
import numpy as np

for deg in (30, 45, 75):
    t = np.radians(deg)
    print(deg, np.cos(t), np.sin(t), np.cos(t) ** 2 + np.sin(t) ** 2)
x0 = np.arcsin(0.3)
print(x0, np.pi - x0, np.sin(x0), np.sin(np.pi - x0))   # both solutions of sin x = 0.3
```

The last column of the first loop is $1$ to rounding, for every angle.

## Today's work

<!-- plan:start -->
**Watch:** W01V3 and W01V4 (W01V5 only if time allows). **Read:** W01R2. Practice: Paul's trig practice problems with solutions.

**Task.** (a) Convert $150^\circ$ to radians. (b) Give $\sin\frac{\pi}{3}$ and $\cos\frac{\pi}{3}$ and check that $\sin^2+\cos^2=1$. (c) Find the coordinates of the point at angle $\frac{2\pi}{3}$ on the circle of radius $2$. (d) Solve $\tan x=1$ for $0\le x<2\pi$.

**Check.** (a) $\frac{5\pi}{6}$. (b) $\frac{\sqrt3}{2}$ and $\frac12$; $\frac34+\frac14=1$. (c) $(2\cos\frac{2\pi}3,\,2\sin\frac{2\pi}3)=(-1,\sqrt3)$. (d) $x=\frac{\pi}{4}$ and $\frac{5\pi}{4}$.

**Keep:** The unit-circle picture with the points at $0$, $\frac{\pi}{2}$, $\pi$, $\frac{3\pi}{2}$ and the identity $\sin^2+\cos^2=1$.
<!-- plan:end -->


## Practice with solutions

Work each problem on paper before opening the solution.

**A1 (routine).** Convert $225^\circ$ to radians and $\frac{11\pi}6$ to degrees.

<details markdown="1">
<summary>Solution</summary>

$225\cdot\frac\pi{180}=\frac{5\pi}4$. And $\frac{11}{6}\cdot180^\circ=330^\circ$. Both are in the right quadrants: $225^\circ$ is just past the negative $x$-axis, and $330^\circ$ is just short of a full turn.

</details>

**A2 (routine).** Give $\cos\frac{4\pi}3$ and $\sin\frac{4\pi}3$, and check them with $\cos^2+\sin^2=1$.

<details markdown="1">
<summary>Solution</summary>

$\frac{4\pi}3=\pi+\frac\pi3$, so the reference angle is $\frac\pi3$ and the point is in the third quadrant, where both coordinates are negative. With the values for $\frac\pi3$ from the table, $\cos\frac{4\pi}3=-\frac12$ and $\sin\frac{4\pi}3=-\frac{\sqrt3}2$. Check: $\frac14+\frac34=1$.

</details>

**B1 (standard).** Find the coordinates of the point at angle $\frac{7\pi}6$ on the circle of radius $3$.

<details markdown="1">
<summary>Solution</summary>

$\frac{7\pi}6=\pi+\frac\pi6$: reference angle $\frac\pi6$, third quadrant. So $\cos\frac{7\pi}6=-\frac{\sqrt3}2$ and $\sin\frac{7\pi}6=-\frac12$. The point is $\left(-\frac{3\sqrt3}2,-\frac32\right)$. Check: $\frac{27}4+\frac94=9=3^2$.

</details>

**B2 (standard).** Solve $2\cos x=-\sqrt3$ for $0\le x<2\pi$.

<details markdown="1">
<summary>Solution</summary>

$\cos x=-\frac{\sqrt3}2$. The reference angle is $\frac\pi6$ and cosine is negative in the second and third quadrants, so $x=\pi-\frac\pi6=\frac{5\pi}6$ and $x=\pi+\frac\pi6=\frac{7\pi}6$. Check: $2\cos\frac{5\pi}6=2\cdot\left(-\frac{\sqrt3}2\right)=-\sqrt3$.

</details>

**C1 (stretch: a quadratic in $\sin x$).** Solve $2\sin^2x-\sin x-1=0$ for $0\le x<2\pi$.

<details markdown="1">
<summary>Solution</summary>

Write $s=\sin x$. Then $2s^2-s-1=(2s+1)(s-1)=0$, so $s=1$ or $s=-\frac12$. Multiplying out confirms the factorisation: $(2s+1)(s-1)=2s^2-2s+s-1=2s^2-s-1$. From $\sin x=1$: $x=\frac\pi2$. From $\sin x=-\frac12$: the reference angle is $\frac\pi6$ and sine is negative in the third and fourth quadrants, so $x=\frac{7\pi}6$ and $x=\frac{11\pi}6$. There are three solutions. Check one: $x=\frac{7\pi}6$ gives $2\cdot\frac14+\frac12-1=0$.

</details>

**D1 (find the error).** A student checks $\theta=\frac\pi4$: "$\sin\frac\pi4=\frac{\sqrt2}2$ and $\cos\frac\pi4=\frac{\sqrt2}2$, so $\sin^2+\cos^2=\frac{\sqrt2}2+\frac{\sqrt2}2=\sqrt2\ne1$, so the identity fails." Find the mistake.

<details markdown="1">
<summary>Solution</summary>

The student added the values instead of their squares. Correct: $\left(\frac{\sqrt2}2\right)^2=\frac24=\frac12$, so $\sin^2+\cos^2=\frac12+\frac12=1$. The identity is about squares, and the squares of the legs of the isosceles right triangle with hypotenuse $1$ must add to $1^2$.

</details>

## Common mistakes

- **Using degrees in a radian formula.** Arc length $s=r\theta$ and all later calculus need radians. A sign: $\sin(30)$ on a calculator in radian mode gives $-0.988$, not $0.5$.
- **Stopping at the calculator's answer.** $\arcsin$, $\arccos$ and $\arctan$ return one angle. Count the solutions on the interval and find the others by reflection.
- **Losing the sign.** The reference angle gives the size; the quadrant gives the sign. Sketch the circle and the point before writing a value.
- **Squaring forgotten.** $\sin^2\theta+\cos^2\theta=1$ concerns squares. Adding the values themselves, as in D1, does not give $1$.
- **Mixing up the coordinates.** The point is $(\cos\theta,\sin\theta)$, cosine first. Check with $\theta=0$: the point must be $(1,0)$.

## Why it matters

A point on a circle of radius $r$ at angle $\theta$ is $(r\cos\theta,r\sin\theta)$, and that single formula converts polar coordinates to rectangular ones in robot kinematics (Rob) and describes the rotation of a planar body (Ctrl). The rotation matrices of Week 15 are built from exactly these two functions. Sinusoids $\sin(2\pi ft)$ are the building blocks of signals in Weeks 16 and 17 (Rob, HW), and sinusoidal position features appear in some sequence models (Inf).

## Self-test

1. How many radians are in $180^\circ$, and in $90^\circ$?
2. What is the sign of $\cos\frac{5\pi}4$, and what is its value?
3. If $\sin\theta=\frac35$ and $\theta$ is in the first quadrant, what is $\cos\theta$?
4. How many solutions does $\sin x=0.3$ have in $[0,2\pi)$, and why?
5. What is the relationship between $\tan\left(\theta+\pi\right)$ and $\tan\theta$?

<details markdown="1">
<summary>Answers</summary>

1. $\pi$ and $\frac\pi2$.
2. Negative (third quadrant), $\cos\frac{5\pi}4=-\frac{\sqrt2}2$.
3. $\cos\theta=\sqrt{1-\frac9{25}}=\frac45$, positive in the first quadrant.
4. Two: $x_0=\arcsin0.3$ and $\pi-x_0$, the two points of the circle at height $0.3$.
5. They are equal: tangent has period $\pi$.

</details>

## Teacher's notes

<details markdown="1">
<summary>Teacher's notes</summary>

**Emphasise.** The circle is the definition, not an illustration. Every value, sign and symmetry should be read off a sketch. Students who memorise a table without the picture lose the signs within a week.

**Board plan (about 25 minutes).** Draw a large unit circle. Build $\frac\pi4$ and $\frac\pi6$ from the two triangles. Mark a point in each quadrant at a reference angle of $\frac\pi6$ and read off the coordinates by reflection, then solve $\sin x=\frac12$ using the horizontal line. Leave the $\frac\pi3$ column blank and ask the class to fill it by the mirror in the line at $\frac\pi4$.

**Ask.** "Without a calculator, is $\cos2$ positive or negative?" (Two radians is a little past $\frac\pi2$, so negative.) "What is $\sin(\pi-\theta)$ and why?"

**Spot the misconception.** A student who reports a single solution to $\sin x=c$, or who gives $\cos\frac{5\pi}6$ as positive, has not used the picture. Ask them to sketch the point.

**If time is short.** Cover sections 1 to 5, do A2, B1, B2 and D1, and state the angle-addition formulas without the chord proof of Theorem 1.17; Day 5 reaches them again through complex multiplication.

</details>

## Go further

- Use Theorem 1.17 to prove $\tan(\alpha+\beta)=\dfrac{\tan\alpha+\tan\beta}{1-\tan\alpha\tan\beta}$, and state for which $\alpha$ and $\beta$ the formula holds.
- Use the angle-addition formulas to find $\sin75^\circ$ and check that $\sin^275^\circ+\cos^275^\circ=1$.
- Use the double-angle formula and $\sin^2+\cos^2=1$ to show $\cos2\theta=1-2\sin^2\theta$. Which angle $\theta$ makes $\cos2\theta=\frac12$?
