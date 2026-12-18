# Day 5: Complex Numbers

**Today's question.** How does adding one new number $i$, with $i^2=-1$, give a plane of numbers on which multiplication means rotating and stretching?

**By the end of today you can:**

- add, subtract, multiply and divide complex numbers in rectangular form, using the conjugate for division;
- find the modulus and the argument of a complex number, taking care over the quadrant, and convert between rectangular and polar form;
- prove that multiplying complex numbers multiplies their moduli and adds their arguments, and use it to compute powers;
- state Euler's formula $e^{i\theta}=\cos\theta+i\sin\theta$ and explain why it holds, and write $z=re^{i\theta}$;
- find all $n$ roots of $z^n=w$ and explain multiplication by $e^{i\theta}$ as a rotation of the plane.

**You need.** Day 2 (the unit circle, $\cos$, $\sin$ and the angle-addition formulas of Theorem 1.17, which reappear here in a second form). Day 4 (the geometric series, used for the sum of roots of unity). Day 1 (the laws of exponents).

## Study notes

### 1. The number $i$ and rectangular form

No real number squares to $-1$. We invent one.

> **Definition 1.38 (Complex numbers).** A *complex number* is an expression $z=a+bi$ with $a,b$ real, where $i$ satisfies $i^2=-1$. The set of complex numbers is $\mathbb C$; $a=\operatorname{Re}z$ is the *real part* and $b=\operatorname{Im}z$ the *imaginary part*, and $a+bi=c+di$ exactly when $a=c$ and $b=d$. Addition is componentwise, $(a+bi)+(c+di)=(a+c)+(b+d)i$, and multiplication is ordinary expansion with $i^2=-1$:
>
> $$(a+bi)(c+di)=(ac-bd)+(ad+bc)i.$$

Engineers often write $j$ for $i$; this course uses $i$. The number $z$ is plotted at the point $(a,b)$ of the *complex plane*: real part horizontally, imaginary part vertically. These operations obey the same commutative, associative and distributive laws as real arithmetic, so the algebra of Days 1 and 4 carries over.

**Example 1.** $(2+3i)(1-4i)=2-8i+3i-12i^2=2-5i+12=14-5i$.

Powers of $i$ cycle with period $4$: $i,-1,-i,1,i,\dots$. So $i^{27}=i^{24}\cdot i^3=-i$.

### 2. Conjugate, modulus and division

> **Definition 1.39 (Conjugate and modulus).** For $z=a+bi$, the *complex conjugate* is $\bar z=a-bi$ and the *modulus* is $\lvert z\rvert=\sqrt{a^2+b^2}$, the distance from $0$ to $z$ in the plane.

Geometrically, $\bar z$ is the reflection of $z$ in the real axis.

> **Proposition 1.40 (Conjugate and division).** For every $z\in\mathbb C$, $z\bar z=\lvert z\rvert^2$, a real number that is $0$ only for $z=0$. Hence every $w\ne0$ has the inverse $\dfrac1w=\dfrac{\bar w}{\lvert w\rvert^2}$, and $\dfrac zw=\dfrac{z\bar w}{\lvert w\rvert^2}$.

*Proof.* For $z=a+bi$, $z\bar z=(a+bi)(a-bi)=a^2-abi+abi-b^2i^2=a^2+b^2=\lvert z\rvert^2$, which is $0$ only when $a=b=0$. For $w\ne0$, $w\cdot\dfrac{\bar w}{\lvert w\rvert^2}=\dfrac{\lvert w\rvert^2}{\lvert w\rvert^2}=1$. $\square$

In practice: multiply top and bottom by the conjugate of the denominator.

**Example 2.** $\dfrac{3+2i}{1-i}=\dfrac{(3+2i)(1+i)}{(1-i)(1+i)}=\dfrac{3+3i+2i-2}{2}=\dfrac{1+5i}{2}$.

**Quadratic equations.** The quadratic formula works when the discriminant is negative.

> **Proposition 1.41 (Quadratics with negative discriminant).** Let $a,b,c$ be real with $a\ne0$, and let $\Delta=b^2-4ac<0$. Then $az^2+bz+c=0$ has exactly the two complex solutions
>
> $$z=\frac{-b\pm i\sqrt{-\Delta}}{2a},$$
>
> which are complex conjugates of each other.

*Proof.* Divide by $a$ and complete the square: the equation becomes $u^2=\dfrac{\Delta}{4a^2}$ with $u=z+\dfrac b{2a}$. Put $k=\dfrac{\sqrt{-\Delta}}{2a}$, a nonzero real number; then $\dfrac{\Delta}{4a^2}=-k^2$ and the equation is $u^2+k^2=(u-ik)(u+ik)=0$. If a product of two complex numbers is $0$ and the first is not, multiplying by its inverse (Proposition 1.40) shows the second is $0$. So $u=\pm ik$, which gives the formula. The two solutions differ only in the sign of the imaginary part. $\square$

For $z^2-2z+5=0$: $\Delta=4-20=-16$ and $z=\dfrac{2\pm\sqrt{4-20}}{2}=1\pm2i$, a conjugate pair.

### 3. Polar form

> **Definition 1.42 (Argument and polar form).** Let $z\ne0$ and $r=\lvert z\rvert$. An *argument* of $z$ is a real $\theta$ with
>
> $$z=r(\cos\theta+i\sin\theta),$$
>
> the *polar form* of $z$. Arguments of $z$ differ by integer multiples of $2\pi$; the *principal argument* $\arg z$ is the one in $(-\pi,\pi]$. The argument of $0$ is undefined.

Geometrically, $\theta$ is the angle from the positive real axis to the line from $0$ to $z$: by Definition 1.12 a point at distance $r$ and angle $\theta$ is $(r\cos\theta,r\sin\theta)$. Two nonzero numbers in polar form are equal exactly when their moduli are equal and their arguments differ by a multiple of $2\pi$ (Proposition 1.14 (i)).

**Finding $\theta$.** The relation $\tan\theta=b/a$ gives only the reference angle, because $\arctan$ returns values in $(-\frac\pi2,\frac\pi2)$ and cannot tell opposite quadrants apart. Always sketch the point first, find the reference angle from $\arctan\lvert b/a\rvert$, and place it in the right quadrant (Day 2, section 4).

**Example 3.** $z=-\sqrt3-i$. Then $r=\sqrt{3+1}=2$. The point is in the third quadrant; the reference angle is $\arctan\frac1{\sqrt3}=\frac\pi6$. So $\theta=-\pi+\frac\pi6=-\frac{5\pi}6$ (or $\frac{7\pi}6$). Using $\arctan\frac1{\sqrt3}$ directly would give $\frac\pi6$, which points into the first quadrant: a wrong answer by half a turn.

**Example 4 (polar to rectangular).** $6\left(\cos\frac\pi3+i\sin\frac\pi3\right)=6\left(\frac12+\frac{\sqrt3}2i\right)=3+3\sqrt3\,i$.

### 4. Multiplying in polar form

> **Theorem 1.43 (Multiplication in polar form).** Let $z_1=r_1(\cos\alpha+i\sin\alpha)$ and $z_2=r_2(\cos\beta+i\sin\beta)$ with $r_1,r_2>0$. Then
>
> $$z_1z_2=r_1r_2\bigl[\cos(\alpha+\beta)+i\sin(\alpha+\beta)\bigr],$$
>
> so $\lvert z_1z_2\rvert=\lvert z_1\rvert\lvert z_2\rvert$ and $\alpha+\beta$ is an argument of $z_1z_2$: moduli multiply and arguments add (modulo $2\pi$).

*Proof.* Multiply, and use the angle-addition formulas (Theorem 1.17):
$$\begin{aligned}z_1z_2&=r_1r_2\bigl[(\cos\alpha\cos\beta-\sin\alpha\sin\beta)+i(\sin\alpha\cos\beta+\cos\alpha\sin\beta)\bigr]\\&=r_1r_2\bigl[\cos(\alpha+\beta)+i\sin(\alpha+\beta)\bigr].\ \square\end{aligned}$$

(Read backwards, the real and imaginary parts of the same line give the angle-addition formulas, so the two facts are equivalent.) With principal arguments the rule reads $\arg(z_1z_2)=\arg z_1+\arg z_2$ up to a multiple of $2\pi$. Division divides moduli and subtracts arguments, since $1/z_2=r_2^{-1}(\cos\beta-i\sin\beta)$ by Proposition 1.40.

> **Corollary 1.44 (De Moivre's formula).** If $z=r(\cos\theta+i\sin\theta)$ with $r>0$, then for every integer $n\ge1$,
>
> $$z^n=r^n\bigl(\cos n\theta+i\sin n\theta\bigr).$$

*Proof.* Induction on $n$. The case $n=1$ is the polar form itself. If the formula holds for $n$, then $z^{n+1}=z^n\cdot z$, and Theorem 1.43 multiplies the moduli $r^n$ and $r$ and adds the arguments $n\theta$ and $\theta$. $\square$

Geometrically, multiplying by $z$ stretches the plane by $\lvert z\rvert$ and rotates it by $\arg z$. In particular, multiplying by $i$ (modulus $1$, argument $\frac\pi2$) rotates by a quarter turn anticlockwise.

**Example 5.** $z_1=2\left(\cos\frac\pi6+i\sin\frac\pi6\right)=\sqrt3+i$ and $z_2=\frac32\left(\cos\frac\pi3+i\sin\frac\pi3\right)$. The product has modulus $2\cdot\frac32=3$ and argument $\frac\pi6+\frac\pi3=\frac\pi2$, so $z_1z_2=3i$ (Figure 1.6).

**Example 6 (a power).** $(\sqrt3+i)^6$: the modulus is $2$ and the argument is $\frac\pi6$, so the sixth power has modulus $2^6=64$ and argument $6\cdot\frac\pi6=\pi$. The result is $64(\cos\pi+i\sin\pi)=-64$. Expanding six times by hand would be long; check one step: $(\sqrt3+i)^2=3-1+2\sqrt3\,i=2+2\sqrt3\,i$, with modulus $4$ and argument $\frac\pi3$, as predicted.

![The complex plane with the vectors two e to the i pi over six, one and a half e to the i pi over three, and their product three i on the imaginary axis, with arcs at 30, 60 and 90 degrees](../../assets/figures/w01/d5-plane.svg)

*Figure 1.6. Multiplying $z_1=2e^{i\pi/6}$ by $z_2=\frac32e^{i\pi/3}$: the lengths multiply ($2\cdot\frac32=3$) and the angles add ($30^\circ+60^\circ=90^\circ$), so $z_1z_2=3i$.*

### 5. Euler's formula

> **Definition 1.45 (Complex exponential; Euler's formula).** For real $\theta$,
>
> $$e^{i\theta}=\cos\theta+i\sin\theta.$$
>
> A nonzero complex number with modulus $r$ and argument $\theta$ is then written $z=re^{i\theta}$ (*exponential polar form*).

Why is this the right definition? Two reasons.

*It keeps the law of exponents.* Theorem 1.43 showed that $(\cos\alpha+i\sin\alpha)(\cos\beta+i\sin\beta)=\cos(\alpha+\beta)+i\sin(\alpha+\beta)$. In the new notation this reads $e^{i\alpha}e^{i\beta}=e^{i(\alpha+\beta)}$, exactly the rule $b^xb^y=b^{x+y}$ of Day 1. Nothing else would let the exponential keep this law.

*It agrees with the power series.* The series for the exponential, the cosine and the sine, which Week 4 derives and which are stated here, are
$$e^x=\sum_{n\ge0}\frac{x^n}{n!},\qquad \cos\theta=1-\frac{\theta^2}{2!}+\frac{\theta^4}{4!}-\cdots,\qquad \sin\theta=\theta-\frac{\theta^3}{3!}+\frac{\theta^5}{5!}-\cdots.$$
Put $x=i\theta$. The powers of $i$ cycle $1,i,-1,-i$, so the even powers are real and alternate in sign and the odd powers are imaginary:
$$e^{i\theta}=\Bigl(1-\frac{\theta^2}{2!}+\frac{\theta^4}{4!}-\cdots\Bigr)+i\Bigl(\theta-\frac{\theta^3}{3!}+\frac{\theta^5}{5!}-\cdots\Bigr)=\cos\theta+i\sin\theta.$$

Rearranging the terms of an infinite series needs care that Week 4 supplies, so this second reason is a consistency check, not a proof; the definition stands on its own.

> **Proposition 1.46 (Properties of $e^{i\theta}$).** For all real $\alpha,\beta,\theta$:
>
> (i) $e^{i\alpha}e^{i\beta}=e^{i(\alpha+\beta)}$, and more generally $r_1e^{i\alpha}\cdot r_2e^{i\beta}=r_1r_2e^{i(\alpha+\beta)}$;
>
> (ii) $\lvert e^{i\theta}\rvert=1$, so $e^{i\theta}$ lies on the unit circle at angle $\theta$;
>
> (iii) $\overline{e^{i\theta}}=e^{-i\theta}=1/e^{i\theta}$;
>
> (iv) $\cos\theta=\dfrac{e^{i\theta}+e^{-i\theta}}2$ and $\sin\theta=\dfrac{e^{i\theta}-e^{-i\theta}}{2i}$;
>
> (v) $e^{i\pi/2}=i$, $e^{i\pi}=-1$ and $e^{2\pi i}=1$.

*Proof.* (i) is Theorem 1.43 in the new notation. (ii) is Proposition 1.13. (iii) By Proposition 1.14 (ii), $e^{-i\theta}=\cos\theta-i\sin\theta=\overline{e^{i\theta}}$, and by (i) $e^{i\theta}e^{-i\theta}=e^{0}=1$. (iv) Add and subtract $e^{i\theta}=\cos\theta+i\sin\theta$ and $e^{-i\theta}=\cos\theta-i\sin\theta$. (v) Read the points of the unit circle at $\frac\pi2$, $\pi$ and $2\pi$. $\square$

The value $e^{i\pi}=-1$ is often written $e^{i\pi}+1=0$. The formulas (iv) are how Fourier series are written in Week 17.

### 6. Rotation of the plane

Treat the point $(x,y)$ as the number $x+iy$. Multiplying by $e^{i\theta}$ gives
$$(x+iy)(\cos\theta+i\sin\theta)=(x\cos\theta-y\sin\theta)+i(x\sin\theta+y\cos\theta).$$
So the point $(x,y)$ moves to $(x\cos\theta-y\sin\theta,\;x\sin\theta+y\cos\theta)$, which is $(x,y)$ turned anticlockwise by $\theta$ about the origin. This is multiplication by the rotation matrix of Week 16, and the fact that rotating twice is multiplying twice is the rule $e^{i\alpha}e^{i\beta}=e^{i(\alpha+\beta)}$.

**Example 7.** Rotate $(3,-2)$ by a quarter turn: $i(3-2i)=3i+2=2+3i$, the point $(2,3)$. Check: the lengths $\sqrt{13}$ agree and the dot product $3\cdot2+(-2)\cdot3=0$, so the two vectors are perpendicular. Rotate $(2,0)$ by $\frac\pi3$: $2e^{i\pi/3}=1+\sqrt3\,i$, the point $(1,\sqrt3)$.

### 7. Roots

> **Theorem 1.47 ($n$-th roots).** Let $n\ge1$ be an integer and $w=Re^{i\varphi}$ with $R>0$. The equation $z^n=w$ has exactly $n$ solutions,
>
> $$z_k=R^{1/n}\exp\!\left(i\,\frac{\varphi+2\pi k}{n}\right),\qquad k=0,1,\dots,n-1,$$
>
> equally spaced around the circle of radius $R^{1/n}$ at angular spacing $\frac{2\pi}n$.

*Proof.* A solution is not $0$, so write $z=\rho e^{i\psi}$ with $\rho>0$. By Corollary 1.44, $z^n=\rho^ne^{in\psi}$. Two nonzero numbers in polar form are equal exactly when the moduli agree and the arguments differ by a multiple of $2\pi$, so $\rho^n=R$ and $n\psi=\varphi+2\pi k$ for some integer $k$. Hence $\rho=R^{1/n}$ and $\psi=\frac{\varphi+2\pi k}{n}$. Values of $k$ that differ by a multiple of $n$ give angles that differ by a multiple of $2\pi$, the same point; the $n$ values $k=0,\dots,n-1$ give angles in an interval of length less than $2\pi$, hence $n$ different points. $\square$

For $k\ge n$ the values repeat.

**Example 8.** Solve $z^4=-16$. Here $R=16$, $\varphi=\pi$, so $\rho=16^{1/4}=2$ and $\psi=\frac{\pi+2\pi k}4=\frac\pi4,\frac{3\pi}4,\frac{5\pi}4,\frac{7\pi}4$. The roots are $2e^{i\pi/4}=\sqrt2+\sqrt2\,i$ and $\pm\sqrt2\pm\sqrt2\,i$ (Figure 1.7, left). Check: $(\sqrt2+\sqrt2\,i)^2=2-2+4i=4i$, and $(4i)^2=-16$.

**Roots of unity.** By Theorem 1.47 with $w=1$, the solutions of $z^n=1$, the *$n$-th roots of unity*, are $\omega^k$ with $\omega=e^{2\pi i/n}$, for $k=0,\dots,n-1$.

> **Corollary 1.48 (Roots of unity sum to zero).** For every integer $n\ge2$, with $\omega=e^{2\pi i/n}$,
>
> $$1+\omega+\omega^2+\dots+\omega^{n-1}=0.$$

*Proof.* Since $0<\frac{2\pi}n<2\pi$, $\omega\ne1$. By the finite geometric sum (Theorem 1.33) with the complex ratio $\omega$,
$$1+\omega+\dots+\omega^{n-1}=\frac{\omega^n-1}{\omega-1}=0,$$
because $\omega^n=e^{2\pi i}=1$. $\square$

Geometrically the $n$ unit vectors, placed head to tail, close up into a regular polygon (Figure 1.7, right, for $n=6$). The Discrete Fourier Transform of Week 17 is built from these numbers.

![Left: the four fourth roots of minus sixteen on a circle of radius two at 45, 135, 225 and 315 degrees. Right: six unit vectors, the powers of omega, placed head to tail forming a closed regular hexagon](../../assets/figures/w01/d5-roots.svg)

*Figure 1.7. Left: the four roots of $z^4=-16$ lie on the circle of radius $2$, $\frac\pi2$ apart. Right: the sixth roots of unity $1,\omega,\dots,\omega^5$ added head to tail return to the start, so their sum is $0$.*

### 8. Check it by computer

```python
import math
import numpy as np

z = -np.sqrt(3) - 1j
print(abs(z), np.angle(z))                        # 2.0 and -5*pi/6
print((np.sqrt(3) + 1j) ** 6)                     # -64 up to rounding
th = 1.0
series = sum((1j * th) ** k / math.factorial(k) for k in range(25))
print(series, complex(np.cos(th), np.sin(th)))    # the series for e^{i theta} is cos + i sin
w = np.exp(2j * np.pi * np.arange(6) / 6)
print(np.round(w.sum(), 12), np.allclose(w ** 6, 1))   # sixth roots of unity
```

The function `np.angle` returns the principal argument in $(-\pi,\pi]$.

## Today's work

<!-- plan:start -->
**Watch:** W01V12 (clips in order) and W01V13. **Read:** W01R8. Practice: 18.03SC Practice Problems 6 with solutions.

**Task.** (a) For $z=3+4i$ find the modulus and the argument. (b) Compute $(1+i)^2$, then write $1+i$ in polar form and use it to find $(1+i)^8$. (c) Compute $i(2+i)$ and describe in words what multiplying by $i$ does to a point. (d) Find the three cube roots of $1$ in rectangular form.

**Check.** (a) $|z|=5$; $\arg z=\arctan\frac43\approx0.9273$ rad. (b) $(1+i)^2=2i$; $1+i=\sqrt2\,e^{i\pi/4}$, so $(1+i)^8=(\sqrt2)^8e^{2\pi i}=16$. (c) $-1+2i$; a rotation by $90^\circ$ anticlockwise. (d) $1$, $-\frac12+\frac{\sqrt3}{2}i$, $-\frac12-\frac{\sqrt3}{2}i$.

**Keep:** Euler's formula $e^{i\theta}=\cos\theta+i\sin\theta$ and the rule "multiply moduli, add angles".
<!-- plan:end -->


## Practice with solutions

Work each problem on paper before opening the solution.

**A1 (routine).** Compute $(1+2i)(3-i)$.

<details markdown="1">
<summary>Solution</summary>

$(1+2i)(3-i)=3-i+6i-2i^2=3+5i+2=5+5i$.

</details>

**A2 (routine).** Give the modulus and principal argument of $z=-2+2i$, and write $z$ in the form $re^{i\theta}$.

<details markdown="1">
<summary>Solution</summary>

$r=\sqrt{4+4}=2\sqrt2$. The point is in the second quadrant with reference angle $\frac\pi4$, so $\theta=\pi-\frac\pi4=\frac{3\pi}4$. Hence $z=2\sqrt2\,e^{3\pi i/4}$. Check: $2\sqrt2\cos\frac{3\pi}4=2\sqrt2\cdot\left(-\frac{\sqrt2}2\right)=-2$ and $2\sqrt2\sin\frac{3\pi}4=2$.

</details>

**B1 (standard).** Find $(1-\sqrt3\,i)^5$ using polar form.

<details markdown="1">
<summary>Solution</summary>

$r=\sqrt{1+3}=2$ and the point is in the fourth quadrant with reference angle $\frac\pi3$, so $\theta=-\frac\pi3$. Then $z^5$ has modulus $2^5=32$ and argument $-\frac{5\pi}3$, which is the same direction as $\frac\pi3$. So $z^5=32\left(\cos\frac\pi3+i\sin\frac\pi3\right)=16+16\sqrt3\,i$. Check by multiplying out the fifth power directly.

</details>

**B2 (standard).** Solve $z^2+4z+13=0$.

<details markdown="1">
<summary>Solution</summary>

The discriminant is $16-52=-36$, so $\sqrt{-36}=6i$ and $z=\dfrac{-4\pm6i}2=-2\pm3i$. A conjugate pair, as expected for real coefficients.

</details>

**C1 (stretch: a trigonometric identity).** Expand $(\cos\theta+i\sin\theta)^3$ and use de Moivre's formula to show $\cos3\theta=4\cos^3\theta-3\cos\theta$.

<details markdown="1">
<summary>Solution</summary>

By de Moivre, $(\cos\theta+i\sin\theta)^3=\cos3\theta+i\sin3\theta$. By the binomial expansion the real part of the left side is $\cos^3\theta-3\cos\theta\sin^2\theta$. Equating real parts and using $\sin^2\theta=1-\cos^2\theta$: $\cos3\theta=\cos^3\theta-3\cos\theta(1-\cos^2\theta)=4\cos^3\theta-3\cos\theta$.

</details>

**D1 (find the error).** A student finds the argument of $-1-i$ as $\arctan\frac{-1}{-1}=\arctan1=\frac\pi4$. Find the mistake and give the correct principal argument.

<details markdown="1">
<summary>Solution</summary>

The ratio $\frac{-1}{-1}=1$ hides the signs, so $\arctan$ cannot see that the point is in the third quadrant. $\frac\pi4$ points into the first quadrant, half a turn away from the true direction. The reference angle is $\frac\pi4$ and the third quadrant gives $\theta=-\pi+\frac\pi4=-\frac{3\pi}4$.

</details>

## Common mistakes

- **Taking the argument from $\arctan(b/a)$ alone.** This loses the quadrant. Sketch the point and use a reference angle.
- **Adding moduli when multiplying.** Moduli multiply and arguments add. You notice it when $\lvert z_1z_2\rvert$ disagrees with $\lvert z_1\rvert\lvert z_2\rvert$ in a quick check.
- **Forgetting that $i^2=-1$ when expanding.** The term $bd\,i^2$ becomes $-bd$ in the real part.
- **Finding only one root.** $z^n=w$ has $n$ roots. List all $n$ angles $\frac{\varphi+2\pi k}n$.
- **Dividing without the conjugate.** Multiply numerator and denominator by $\bar{z}$ of the denominator so that the denominator becomes the real number $\lvert z\rvert^2$.

## Why it matters

Euler's formula $e^{i\theta}=\cos\theta+i\sin\theta$ turns a rotation into a single multiplication, which is how rotations in the plane are first written in robotics (Rob) and how rotary position encodings are described in some sequence models (Inf). Complex eigenvalues of a real matrix, met in Week 3, come in conjugate pairs of this form and describe oscillation in a state update (Ctrl). The numbers $e^{2\pi ik/n}$ are the basis of the Fourier analysis of Weeks 17 and 18 (Rob, HW).

## Self-test

1. What is $i^{10}$?
2. What is $\overline{3-4i}$, and what is $(3-4i)\overline{(3-4i)}$?
3. What is $\lvert e^{i\theta}\rvert$ for real $\theta$?
4. What does multiplying by $e^{i\pi}$ do to a point of the plane?
5. How many solutions does $z^5=1$ have, and what is their sum?

<details markdown="1">
<summary>Answers</summary>

1. $i^{10}=i^8\cdot i^2=-1$.
2. $3+4i$, and the product is $9+16=25$, the squared modulus.
3. $1$.
4. It rotates the point by a half turn about the origin, which sends $z$ to $-z$.
5. Five solutions, $e^{2\pi ik/5}$ for $k=0,\dots,4$, and they sum to $0$.

</details>

## Teacher's notes

<details markdown="1">
<summary>Teacher's notes</summary>

**Emphasise.** One chain of ideas: polar form, then the product rule proved from the angle-addition formulas, then Euler's formula as the notation that makes that rule an exponent law. Students who see the rule proved remember "multiply moduli, add angles"; students who memorise it confuse it with addition. Later weeks (3, 7, 16, 17, 18) use exactly this, so be exact about the argument and about the polar form $re^{i\theta}$.

**Board plan (about 30 minutes).** Plot $z_1$, $z_2$ and the product of Figure 1.6 with a protractor. Do the polar multiplication proof in two lines. Write the series for $e^{i\theta}$ with the even and odd terms in two rows. Finish with the four roots of $-16$ on a circle.

**Ask.** "Where is $z$ after I multiply by $i$ four times?" "Why is $\arctan(b/a)$ not enough for the argument?" "What is the sum of the cube roots of any number?" (Zero.)

**Spot the misconception.** A student who gives one cube root, or who adds moduli, or who places $-1-i$ in the first quadrant. Ask for a sketch before the formula.

**If time is short.** Cover sections 1 to 5 and the rotation formula in section 6. Leave roots of unity for Day 6 or Week 17, but keep the single sentence that the $n$ roots are equally spaced.

</details>

## Go further

- Show that $\cos2\theta=\cos^2\theta-\sin^2\theta$ and $\sin2\theta=2\sin\theta\cos\theta$ follow from $(\cos\theta+i\sin\theta)^2$, and find $\sin3\theta$ the way C1 finds $\cos3\theta$.
- Use $\cos\theta=\frac{e^{i\theta}+e^{-i\theta}}2$ to show $\cos^2\theta=\frac{1+\cos2\theta}2$.
- The resource W01E2 shows why $e^{i\pi}=-1$ dynamically, as a point moving on the unit circle. Watch it after today's work and compare with section 5.
