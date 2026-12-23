# Week 1 reference sheet

Everything the week defines and proves, in one place, with the numbering used in the lessons. Use it for revision and as a lookup during later weeks; it adds nothing that the lessons do not teach.

## Notation

| Symbol | Meaning | First used |
|---|---|---|
| $f$, $f(x)$ | a function and its value at an input $x$ of its domain | Day 1 |
| $g\circ f$ | composition, $(g\circ f)(x)=g(f(x))$: first $f$, then $g$ | Day 1 |
| $f^{-1}$ | the inverse function of a one-to-one $f$ (not $1/f$) | Day 1 |
| $b^x$ | the exponential with base $b>0$, $b\ne1$ | Day 1 |
| $e$ | the natural base, $e\approx2.71828$ | Day 1 |
| $\log_bx$, $\ln x$ | logarithm to base $b$; natural logarithm $\log_ex$ | Day 1 |
| $\theta$ in rad | angle measure $s/r$; $\pi$ rad $=180^\circ$ | Day 2 |
| $P(\theta)=(\cos\theta,\sin\theta)$ | the point of the unit circle at angle $\theta$ | Day 2 |
| $\arcsin$, $\arccos$, $\arctan$ | principal inverse trigonometric functions | Day 2 |
| $x\in A$, $x\notin A$ | membership and non-membership | Day 3 |
| $A\subseteq B$ | $A$ is a subset of $B$ | Day 3 |
| $\varnothing$, $U$ | the empty set; the universe | Day 3 |
| $A\cup B$, $A\cap B$, $A\setminus B$, $A^c$ | union, intersection, difference, complement in $U$ | Day 3 |
| $\lvert A\rvert$ | cardinality of a finite set | Day 3 |
| $\neg$, $\wedge$, $\vee$, $\Rightarrow$, $\equiv$ | not, and, or, implies, logically equivalent | Day 3 |
| $\forall$, $\exists$ | for every; there exists | Day 3 |
| $\sum_{i=m}^{n}a_i$, $\prod_{i=m}^{n}a_i$ | sum and product of $a_m,\dots,a_n$ ($n-m+1$ terms) | Day 4 |
| $n!$ | factorial, $\prod_{i=1}^{n}i$, with $0!=1$ | Day 4 |
| $(d_k\dots d_0)_b$, $101101_2$ | a numeral in base $b$; a binary numeral | Day 4 |
| $m\times10^k$ | scientific notation, $1\le m<10$ | Day 4 |
| $i$, $\mathbb C$ | the imaginary unit, $i^2=-1$; the complex numbers | Day 5 |
| $\operatorname{Re}z$, $\operatorname{Im}z$ | real and imaginary parts | Day 5 |
| $\bar z$, $\lvert z\rvert$ | complex conjugate; modulus | Day 5 |
| $\arg z$ | principal argument, in $(-\pi,\pi]$ | Day 5 |
| $e^{i\theta}$, $re^{i\theta}$ | $\cos\theta+i\sin\theta$; exponential polar form | Day 5 |
| $\omega=e^{2\pi i/n}$ | the basic $n$-th root of unity | Day 5 |

## Definitions

- **Definition 1.1 (Function, domain, range, composition)**, Day 1: $f$ assigns to each $x$ in the domain $D$ exactly one value $f(x)$; the range is the set of values; $(g\circ f)(x)=g(f(x))$ when the range of $f$ lies in the domain of $g$.
- **Definition 1.2 (One-to-one function, inverse function)**, Day 1: $f$ is one-to-one if $f(x_1)=f(x_2)$ implies $x_1=x_2$; $f^{-1}$, defined on the range $R$, is an inverse if $f^{-1}(f(x))=x$ on $D$ and $f(f^{-1}(y))=y$ on $R$.
- **Definition 1.4 (Rational powers)**, Day 1: for $b>0$: $b^0=1$, $b^{-n}=1/b^n$, $b^{1/n}$ the positive $n$-th root, $b^{m/n}=(b^{1/n})^m$.
- **Definition 1.6 (Exponential function)**, Day 1: $x\mapsto b^x$ on $\mathbb R$ for fixed $b>0$, $b\ne1$; natural base $e$.
- **Definition 1.7 (Logarithm)**, Day 1: for $b>0$, $b\ne1$ and $x>0$, $\log_bx$ is the unique $y$ with $b^y=x$; $\ln=\log_e$.
- **Definition 1.11 (Radian measure)**, Day 2: a central angle cutting an arc $s$ from a circle of radius $r$ measures $\theta=s/r$ radians; $s=r\theta$.
- **Definition 1.12 (Cosine, sine and tangent)**, Day 2: $P(\theta)=(\cos\theta,\sin\theta)$ is the point reached from $(1,0)$ by an arc of signed length $\theta$; $\tan\theta=\sin\theta/\cos\theta$ where $\cos\theta\ne0$.
- **Definition 1.15 (Principal inverse trigonometric functions)**, Day 2: $\arcsin c\in[-\frac\pi2,\frac\pi2]$ and $\arccos c\in[0,\pi]$ for $-1\le c\le1$; $\arctan c\in(-\frac\pi2,\frac\pi2)$ for all real $c$.
- **Definition 1.19 (Set, subset, equality, cardinality)**, Day 3: $A\subseteq B$ if every element of $A$ is in $B$; $A=B$ if $A\subseteq B$ and $B\subseteq A$; $\lvert A\rvert$ is the number of elements of a finite set.
- **Definition 1.20 (Set operations)**, Day 3: for $A,B\subseteq U$: union ("or", inclusive), intersection ("and"), difference $A\setminus B$, complement $A^c=U\setminus A$; disjoint means $A\cap B=\varnothing$.
- **Definition 1.24 (Propositions and connectives)**, Day 3: truth values of $\neg P$, $P\wedge Q$, $P\vee Q$; $P\Rightarrow Q$ is false only when $P$ is true and $Q$ false; $\equiv$ means equal truth values in every row.
- **Definition 1.28 (Sum and product notation)**, Day 4: $\sum_{i=m}^{n}a_i$ and $\prod_{i=m}^{n}a_i$ for $m\le n$; $n!=\prod_{i=1}^{n}i$, $0!=1$.
- **Definition 1.35 (Positional representation in base $b$)**, Day 4: for an integer $b\ge2$ and digits $0\le d_i\le b-1$, $(d_k\dots d_0)_b=\sum_{i=0}^{k}d_ib^i$; digits after the point weigh $b^{-1},b^{-2},\dots$.
- **Definition 1.37 (Scientific notation)**, Day 4: $x=m\times10^k$ with $1\le m<10$ and integer $k$, unique for each $x>0$.
- **Definition 1.38 (Complex numbers)**, Day 5: $z=a+bi$ with $a,b$ real and $i^2=-1$; componentwise addition; $(a+bi)(c+di)=(ac-bd)+(ad+bc)i$.
- **Definition 1.39 (Conjugate and modulus)**, Day 5: $\bar z=a-bi$ and $\lvert z\rvert=\sqrt{a^2+b^2}$.
- **Definition 1.42 (Argument and polar form)**, Day 5: for $z\ne0$, $\theta$ is an argument if $z=\lvert z\rvert(\cos\theta+i\sin\theta)$; the principal argument lies in $(-\pi,\pi]$.
- **Definition 1.45 (Complex exponential; Euler's formula)**, Day 5: $e^{i\theta}=\cos\theta+i\sin\theta$ for real $\theta$, and $z=re^{i\theta}$.

## Results

- **Proposition 1.3 (Existence and uniqueness of the inverse)**, Day 1: $f$ has an inverse if and only if it is one-to-one, and the inverse is unique. Use: before solving $y=f(x)$ for $x$, restrict the domain until $f$ is one-to-one.
- **Proposition 1.5 (Laws of exponents)**, Day 1: for $a,b>0$ and real $x,y$: $b^{x+y}=b^xb^y$, $(b^x)^y=b^{xy}$, $(ab)^x=a^xb^x$ (stated without proof). Use: every manipulation of powers, and the proof of Theorem 1.8.
- **Theorem 1.8 (Laws of logarithms)**, Day 1: for $b>0$, $b\ne1$, $x,y>0$, real $k$: product, quotient and power laws. Use: turning products into sums and solving $c\,b^x=d$.
- **Corollary 1.9 (Change of base)**, Day 1: $\log_bx=\log_ax/\log_ab$ for $a,b>0$, $a,b\ne1$, $x>0$. Use: computing any logarithm from $\ln$.
- **Proposition 1.10 (Logarithms preserve order)**, Day 1: for $b>1$, $\log_b$ is strictly increasing on $(0,\infty)$. Use: ranking sequences by log score gives the same order as ranking by probability.
- **Proposition 1.13 (Pythagorean identity)**, Day 2: $\cos^2\theta+\sin^2\theta=1$ for all real $\theta$. Use: the first check on any pair of computed values.
- **Proposition 1.14 (Periodicity and symmetry)**, Day 2: period $2\pi$ for $\cos$ and $\sin$, period $\pi$ for $\tan$; values at $-\theta$, $\pi\pm\theta$ and $\frac\pi2-\theta$. Use: reducing any angle to a reference angle in the first quadrant.
- **Proposition 1.16 (Solutions on one turn)**, Day 2: for $-1<c<1$, $\sin x=c$ and $\cos x=c$ each have exactly two solutions in $[0,2\pi)$, $x_0$ and $\pi-x_0$, respectively $x_0$ and $2\pi-x_0$; $\tan x=c$ has $x_0$ and $x_0+\pi$ for every real $c$. Use: finding every solution, not only the calculator's.
- **Theorem 1.17 (Angle-addition formulas)**, Day 2: $\cos(\alpha+\beta)$ and $\sin(\alpha+\beta)$ for all real $\alpha,\beta$, proved from equal chords. Use: exact values such as $\cos75^\circ$, and the proof of Theorem 1.43.
- **Corollary 1.18 (Double-angle formulas)**, Day 2: $\cos2\theta=\cos^2\theta-\sin^2\theta$ and $\sin2\theta=2\sin\theta\cos\theta$. Use: rewriting squares of sines and cosines.
- **Proposition 1.21 (Inclusion-exclusion for two sets)**, Day 3: $\lvert A\cup B\rvert=\lvert A\rvert+\lvert B\rvert-\lvert A\cap B\rvert$ for finite $A,B$. Use: counting "at least one of two".
- **Theorem 1.22 (De Morgan's laws for sets)**, Day 3: $(A\cup B)^c=A^c\cap B^c$ and $(A\cap B)^c=A^c\cup B^c$ for $A,B\subseteq U$. Use: complements of combined conditions, and "at least one" events in Week 8.
- **Proposition 1.23 (Distributive law)**, Day 3: $A\cap(B\cup C)=(A\cap B)\cup(A\cap C)$. Use: simplifying combined selections.
- **Proposition 1.25 (Basic logical equivalences)**, Day 3: $P\Rightarrow Q\equiv\neg P\vee Q\equiv\neg Q\Rightarrow\neg P$; $\neg(P\Rightarrow Q)\equiv P\wedge\neg Q$; De Morgan's laws for $\wedge$ and $\vee$; the converse is not equivalent. Use: proof by contrapositive, and finding counterexamples.
- **Proposition 1.26 (Negating quantifiers)**, Day 3: $\neg\forall x\,P(x)\equiv\exists x\,\neg P(x)$ and $\neg\exists x\,P(x)\equiv\forall x\,\neg P(x)$. Use: negating definitions; flip each quantifier in turn.
- **Theorem 1.27 (Number of subsets)**, Day 3: a set with $n\ge0$ elements has $2^n$ subsets. Use: counting, and the bit-string encoding of subsets.
- **Proposition 1.29 (Linearity of finite sums)**, Day 4: constants factor out and sums split. Use: reducing new sums to known ones.
- **Theorem 1.30 (Sum of the first $n$ integers)**, Day 4: $\sum_{i=1}^{n}i=\frac{n(n+1)}2$ for $n\ge1$. Use: costs of nested loops and triangular counts.
- **Proposition 1.31 (Sum of squares)**, Day 4: $\sum_{i=1}^{n}i^2=\frac{n(n+1)(2n+1)}6$ for $n\ge1$ (stated without proof). Use: operation counts in later weeks.
- **Proposition 1.32 (Factorisation of a double sum)**, Day 4: $\sum_i\sum_ja_ib_j=\left(\sum_ia_i\right)\left(\sum_jb_j\right)$. Use: evaluating separable double sums.
- **Theorem 1.33 (Finite geometric sum)**, Day 4: for real or complex $r\ne1$ and $N\ge1$, $\sum_{n=0}^{N-1}r^n=\frac{r^N-1}{r-1}$. Use: bit counts, repeated growth, roots of unity.
- **Theorem 1.34 (Infinite geometric series)**, Day 4: for real $r$, $\sum_{n=0}^{\infty}r^n=\frac1{1-r}$ if $\lvert r\rvert<1$, divergence if $\lvert r\rvert\ge1$; error after $N$ terms $\frac{r^N}{1-r}$. Use: repeating decimals, decay processes, error estimates.
- **Proposition 1.36 (Range of $k$ digits)**, Day 4: $k$ digits in base $b$ represent integers from $0$ to $b^k-1$. Use: how many values $k$ bits hold, and how many bits a range needs.
- **Proposition 1.40 (Conjugate and division)**, Day 5: $z\bar z=\lvert z\rvert^2$, and $\frac zw=\frac{z\bar w}{\lvert w\rvert^2}$ for $w\ne0$. Use: division in rectangular form.
- **Proposition 1.41 (Quadratics with negative discriminant)**, Day 5: for real $a\ne0$, $b$, $c$ with $\Delta=b^2-4ac<0$, the roots are $\frac{-b\pm i\sqrt{-\Delta}}{2a}$, a conjugate pair. Use: solving every real quadratic.
- **Theorem 1.43 (Multiplication in polar form)**, Day 5: moduli multiply and arguments add. Use: products, powers and rotations without expanding.
- **Corollary 1.44 (De Moivre's formula)**, Day 5: $\left(r(\cos\theta+i\sin\theta)\right)^n=r^n(\cos n\theta+i\sin n\theta)$ for integers $n\ge1$. Use: high powers and multiple-angle identities.
- **Proposition 1.46 (Properties of $e^{i\theta}$)**, Day 5: $e^{i\alpha}e^{i\beta}=e^{i(\alpha+\beta)}$, $\lvert e^{i\theta}\rvert=1$, $\overline{e^{i\theta}}=e^{-i\theta}$, the exponential forms of $\cos$ and $\sin$, and $e^{i\pi}=-1$. Use: Fourier analysis in Weeks 15 and 16.
- **Theorem 1.47 ($n$-th roots)**, Day 5: for $n\ge1$ and $w=Re^{i\varphi}\ne0$, $z^n=w$ has exactly $n$ roots $R^{1/n}e^{i(\varphi+2\pi k)/n}$, $k=0,\dots,n-1$. Use: listing all roots, equally spaced on a circle.
- **Corollary 1.48 (Roots of unity sum to zero)**, Day 5: $\sum_{k=0}^{n-1}\omega^k=0$ for $n\ge2$. Use: the Discrete Fourier Transform of Week 15.

## Formulas and identities

**Exponentials and logarithms** ($b>0$, $b\ne1$, $x,y>0$):
$$b^{x+y}=b^xb^y,\qquad (b^x)^y=b^{xy},\qquad \log_b(xy)=\log_bx+\log_by,\qquad \log_b(x^k)=k\log_bx,\qquad \log_bx=\frac{\ln x}{\ln b}.$$
The solution of $c\,b^x=d$ (with $c,d>0$) is $x=\dfrac{\ln(d/c)}{\ln b}$. Example: $\log_210\approx3.3219$.

**Trigonometry** (all real $\theta,\alpha,\beta$):
$$\cos^2\theta+\sin^2\theta=1,\qquad \cos(\alpha+\beta)=\cos\alpha\cos\beta-\sin\alpha\sin\beta,\qquad \sin(\alpha+\beta)=\sin\alpha\cos\beta+\cos\alpha\sin\beta.$$
Special values: $\cos\frac\pi6=\frac{\sqrt3}2$, $\sin\frac\pi6=\frac12$, $\cos\frac\pi4=\sin\frac\pi4=\frac{\sqrt2}2$. A point at angle $\theta$ on a circle of radius $r$ is $(r\cos\theta,r\sin\theta)$; arc length is $s=r\theta$.

**Sets and counting** (finite sets):
$$\lvert A\cup B\rvert=\lvert A\rvert+\lvert B\rvert-\lvert A\cap B\rvert,\qquad \text{number of subsets of an }n\text{-element set}=2^n.$$

**Sums**:
$$\sum_{i=1}^{n}i=\frac{n(n+1)}2,\qquad \sum_{i=1}^{n}i^2=\frac{n(n+1)(2n+1)}6,\qquad \sum_{n=0}^{N-1}r^n=\frac{r^N-1}{r-1},\qquad \sum_{n=0}^{\infty}r^n=\frac1{1-r}\ (\lvert r\rvert<1).$$
Error term of the geometric series after $N$ terms: $\frac1{1-r}-\sum_{n=0}^{N-1}r^n=\frac{r^N}{1-r}$.

**Number representation**: $k$ bits hold the $2^k$ values $0$ to $2^k-1$; labelling $N$ items needs $\lceil\log_2N\rceil$ bits; $\log_{10}(m\times10^k)=k+\log_{10}m$. Double precision: machine epsilon $\epsilon=2^{-52}$, unit roundoff $u=2^{-53}$, smallest positive normal number $2^{-1022}\approx2.2\times10^{-308}$, smallest positive subnormal $2^{-1074}$.

**Complex numbers** ($z=a+bi=re^{i\theta}$):
$$\lvert z\rvert^2=z\bar z=a^2+b^2,\qquad r_1e^{i\alpha}\,r_2e^{i\beta}=r_1r_2e^{i(\alpha+\beta)},\qquad z^n=r^ne^{in\theta},\qquad \cos\theta=\frac{e^{i\theta}+e^{-i\theta}}2,\qquad \sin\theta=\frac{e^{i\theta}-e^{-i\theta}}{2i}.$$
Rotation of $(x,y)$ by $\theta$: $(x\cos\theta-y\sin\theta,\;x\sin\theta+y\cos\theta)$.

## Common pitfalls

- **Wrong:** $\ln(a+b)=\ln a+\ln b$. **Right:** $\ln(ab)=\ln a+\ln b$; there is no rule for a sum ($\ln5\approx1.6094$ but $\ln6\approx1.7918$).
- **Wrong:** $\ln\frac ab=\frac{\ln a}{\ln b}$. **Right:** $\ln\frac ab=\ln a-\ln b$; a ratio of logarithms is a change of base.
- **Wrong:** $f^{-1}(y)=\frac1{f(y)}$. **Right:** $f^{-1}$ is the function that undoes $f$; check $f^{-1}(f(x))=x$ and $f(f^{-1}(y))=y$.
- **Wrong:** $\sin x=c$ has the single solution $\arcsin c$. **Right:** on $[0,2\pi)$ it has the two solutions of Proposition 1.16 when $-1<c<1$.
- **Wrong:** the argument of $a+bi$ is $\arctan(b/a)$. **Right:** $\arctan$ gives only the reference angle; place it in the quadrant of $(a,b)$ (the argument of $-1-i$ is $-\frac{3\pi}4$, not $\frac\pi4$).
- **Wrong:** $\neg(\forall x\ P(x))$ is "for no $x$, $P(x)$". **Right:** it is $\exists x\ \neg P(x)$: one failure is enough.
- **Wrong:** $P\Rightarrow Q$ is equivalent to its converse $Q\Rightarrow P$. **Right:** it is equivalent to its contrapositive $\neg Q\Rightarrow\neg P$.
- **Wrong:** $(A\cup B)^c=A^c\cup B^c$. **Right:** $(A\cup B)^c=A^c\cap B^c$ (Theorem 1.22).
- **Wrong:** $\sum_{n=0}^{4}2^n=\frac{2^4-1}{2-1}=15$. **Right:** the sum has $N=5$ terms, so it is $\frac{2^5-1}{1}=31$.
- **Wrong:** $\sum_{n=0}^{\infty}r^n=\frac1{1-r}$ for every $r\ne1$. **Right:** only for $\lvert r\rvert<1$; for $\lvert r\rvert\ge1$ the series diverges.
- **Wrong:** $\lvert z_1z_2\rvert=\lvert z_1\rvert+\lvert z_2\rvert$. **Right:** moduli multiply and arguments add (Theorem 1.43).
- **Wrong:** $z^n=w$ has one root. **Right:** for $w\ne0$ it has exactly $n$ roots (Theorem 1.47).
