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

A full turn is $360^\circ$. The radian is the angle that makes the arithmetic of circles simplest: the angle at the centre of a circle, in radians, is the arc length divided by the radius. For a circle of radius $r$ and angle $\theta$ in radians,
$$s=r\theta.$$
A full turn has arc length $2\pi r$, so a full turn is $2\pi$ radians, and
$$\pi\ \text{rad}=180^\circ,\qquad \text{radians}=\text{degrees}\times\frac{\pi}{180},\qquad \text{degrees}=\text{radians}\times\frac{180}{\pi}.$$
Examples: $72^\circ=72\cdot\frac{\pi}{180}=\frac{2\pi}{5}$; $\frac{7\pi}{4}$ rad $=\frac74\cdot180^\circ=315^\circ$; one radian is about $57.2958^\circ$. On a circle of radius $5$, the angle $72^\circ$ cuts off an arc of length $5\cdot\frac{2\pi}{5}=2\pi\approx6.2832$.

Angles are measured anticlockwise from the positive $x$-axis; negative angles go clockwise. Angles that differ by a multiple of $2\pi$ point the same way. From now on, and in all calculus, angles are in radians unless a degree sign says otherwise.

### 2. The unit circle

The *unit circle* is the set of points $(x,y)$ with $x^2+y^2=1$. For an angle $\theta$, the point reached by travelling the angle $\theta$ round the circle from $(1,0)$ is *defined* to be $(\cos\theta,\sin\theta)$. For an acute angle this agrees with the school definition (adjacent over hypotenuse, opposite over hypotenuse) in the right triangle with hypotenuse $1$ drawn from the origin to the point. The definition also works for any angle, positive or negative, large or small.

Because the point lies on the circle,
$$\boxed{\cos^2\theta+\sin^2\theta=1}.$$
This is Pythagoras' theorem again, and it is the first check to use on any computed pair of values. The *tangent* is $\tan\theta=\dfrac{\sin\theta}{\cos\theta}$, the slope of the line from the origin to the point; it is undefined where $\cos\theta=0$. Cosine and sine repeat every $2\pi$ (period $2\pi$), tangent every $\pi$. The reciprocals $\sec$, $\csc$ and $\cot$ exist (resource W01V5) but we do not need them.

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

The column for $\frac\pi3$ is part of today's work. The symmetry that fills it is the mirror in the line at $\frac\pi4$, which swaps the two coordinates: $\cos\left(\frac\pi2-\theta\right)=\sin\theta$ and $\sin\left(\frac\pi2-\theta\right)=\cos\theta$.

### 4. Reference angles and quadrants

Every other angle in the circle reduces to one in the first quadrant by reflection. The mirror images of the point at $\theta$ satisfy
$$\cos(\pi-\theta)=-\cos\theta,\quad \sin(\pi-\theta)=\sin\theta;\qquad \cos(\pi+\theta)=-\cos\theta,\quad \sin(\pi+\theta)=-\sin\theta;$$
$$\cos(-\theta)=\cos\theta,\quad \sin(-\theta)=-\sin\theta.$$
Each is a reflection of the point $(\cos\theta,\sin\theta)$ in the $y$-axis, in the origin, or in the $x$-axis. In practice: find the first-quadrant *reference angle* between the point and the $x$-axis, take its values, then attach the signs of the quadrant ($\cos$ is negative on the left, $\sin$ negative below the axis).

**Example 1.** The point at angle $\frac{5\pi}{6}$ on a circle of radius $4$. The reference angle is $\pi-\frac{5\pi}6=\frac\pi6$. The point is in the second quadrant, so $\cos$ is negative: $\cos\frac{5\pi}{6}=-\frac{\sqrt3}{2}$ and $\sin\frac{5\pi}6=\frac12$ (Figure 1.3, left). A point at angle $\theta$ on a circle of radius $r$ is $(r\cos\theta,\,r\sin\theta)$, so the answer is $\left(4\cdot(-\frac{\sqrt3}2),\,4\cdot\frac12\right)=(-2\sqrt3,\,2)$. Check the radius: $12+4=16=4^2$.

**Example 2.** The point at $\frac{7\pi}{4}$ on the unit circle. The reference angle is $2\pi-\frac{7\pi}4=\frac\pi4$, in the fourth quadrant ($\cos>0$, $\sin<0$): $\left(\frac{\sqrt2}2,-\frac{\sqrt2}2\right)$. Check: $\frac12+\frac12=1$.

### 5. Solving trigonometric equations

A calculator's inverse functions return one answer from a restricted range: $\arcsin$ in $[-\frac\pi2,\frac\pi2]$, $\arccos$ in $[0,\pi]$, $\arctan$ in $(-\frac\pi2,\frac\pi2)$. This is Day 1's rule that an inverse needs a restricted domain. The circle gives the other solutions.

**$\sin x=c$** has, on $[0,2\pi)$, the two solutions $x_0$ and $\pi-x_0$ (the two points of the circle at height $c$). **$\cos x=c$** has $x_0$ and $2\pi-x_0$ (two points with the same horizontal position). **$\tan x=c$** has $x_0$ and $x_0+\pi$ (a line through the origin meets the circle twice). Figure 1.3, right, shows the two solutions of $\sin x=\frac12$ as the crossings of the sine curve with a horizontal line.

**Example 3.** Solve $\cos x=-\frac{\sqrt2}2$ on $[0,2\pi)$. The reference angle is $\frac\pi4$. Cosine is negative in the second and third quadrants, giving $x=\pi-\frac\pi4=\frac{3\pi}4$ and $x=\pi+\frac\pi4=\frac{5\pi}4$.

**Example 4.** Solve $\sin x=0.3$. The calculator gives $x_0=\arcsin0.3\approx0.3047$. The second solution is $\pi-0.3047\approx2.8369$. Both give $\sin x=0.3$.

**Example 5.** Solve $\tan x=-\sqrt3$. Since $\tan\frac\pi3=\sqrt3$, the reference angle is $\frac\pi3$. Tangent is negative in the second and fourth quadrants: $x=\pi-\frac\pi3=\frac{2\pi}3$ and $x=2\pi-\frac\pi3=\frac{5\pi}3$ (which differ by $\pi$, as the period predicts).

![Left: the unit circle with sixteen marked points and the point at five pi over six joined to its reference angle. Right: the graph of sine with a horizontal line at one half crossing it at pi over six and five pi over six](../../assets/figures/w01/d2-unit-circle.svg)

*Figure 1.3. Left: the point at angle $\frac{5\pi}6$ has coordinates $\left(-\frac{\sqrt3}2,\frac12\right)$, the mirror image of the point at $\frac\pi6$. Right: $\sin x=\frac12$ has the two solutions $\frac\pi6$ and $\frac{5\pi}6$ in $[0,2\pi)$.*

### 6. Two identities you will meet again

The angle-addition formulas are
$$\cos(\alpha+\beta)=\cos\alpha\cos\beta-\sin\alpha\sin\beta,\qquad \sin(\alpha+\beta)=\sin\alpha\cos\beta+\cos\alpha\sin\beta.$$
They are stated here and proved on Day 5, where multiplying two complex numbers on the unit circle yields them in one line. One use: $\cos75^\circ=\cos(45^\circ+30^\circ)=\frac{\sqrt2}2\cdot\frac{\sqrt3}2-\frac{\sqrt2}2\cdot\frac12=\frac{\sqrt6-\sqrt2}4\approx0.2588$. Setting $\alpha=\beta=\theta$ in the first gives the double-angle formula $\cos2\theta=\cos^2\theta-\sin^2\theta$.

The second reason to care is the wave. The graph of $\sin x$ in Figure 1.3 is the height of a point travelling round the circle at constant speed. The function $\sin(2\pi ft)$ completes $f$ cycles each second, so its period is $1/f$: for $f=5$ it is $0.2$ seconds. This is the form in which sinusoids enter Weeks 17 and 18.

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

A point on a circle of radius $r$ at angle $\theta$ is $(r\cos\theta,r\sin\theta)$, and that single formula converts polar coordinates to rectangular ones in robot kinematics (Rob) and describes the rotation of a planar body (Ctrl). The rotation matrices of Week 16 are built from exactly these two functions. Sinusoids $\sin(2\pi ft)$ are the building blocks of signals in Weeks 17 and 18 (Rob, HW), and sinusoidal position features appear in some sequence models (Inf).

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

**If time is short.** Cover sections 1 to 5, do A2, B1, B2 and D1, and leave the angle-addition formulas for Day 5, where they are proved.

</details>

## Go further

- Prove $\cos(\pi-\theta)=-\cos\theta$ and $\sin(\pi-\theta)=\sin\theta$ from a reflection in the $y$-axis, and find the same pair for $\pi+\theta$.
- Use the angle-addition formulas to find $\sin75^\circ$ and check that $\sin^275^\circ+\cos^275^\circ=1$.
- Use the double-angle formula and $\sin^2+\cos^2=1$ to show $\cos2\theta=1-2\sin^2\theta$. Which angle $\theta$ makes $\cos2\theta=\frac12$?
