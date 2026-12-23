# Week 5 reference sheet

This sheet collects the notation, definitions, results and formulas of Week 5 in one place, with the numbering used in the day pages. It adds no new mathematics: every item is taught in the lesson named next to it, and proved there unless the entry says otherwise.

## Notation

| Symbol | Meaning | First used |
|---|---|---|
| $U$ | An open set of $\mathbb{R}^n$: every point is the centre of a ball inside it | Day 1 |
| $f_x$, $f_y$, $\partial f/\partial x_i$ | Partial derivatives | Day 1 |
| $f_{xx}$, $f_{xy}$, $f_{yx}$, $f_{yy}$ | Second partial derivatives, $f_{xy}=(f_x)_y$ | Day 1 |
| $C^1$, $C^2$ | Continuous first, or first and second, partial derivatives | Day 1 |
| $L(x,y)$ | Tangent-plane approximation | Day 1 |
| $E(h,k)$, $E(\delta)$ | Error of the linear approximation | Day 1 |
| $\nabla f(a)$ | Gradient, a column vector | Day 2 |
| $\delta$ | A small step in the input | Day 2 |
| $u$, $D_uf(a)$ | A unit vector and the directional derivative along it | Day 2 |
| $J_F(a)$ | Jacobian matrix, $m\times n$ for $F:\mathbb{R}^n\to\mathbb{R}^m$ | Day 2 |
| $H(a)$ | Hessian matrix | Day 3 |
| $R(\delta)$ | Remainder after the second-order terms | Day 3 |
| $Q(\delta)=\delta^\top M\delta$ | Quadratic form of a symmetric matrix $M$ | Day 3 |
| $g(x)=\lVert Ax-b\rVert^2$, $\hat x$ | Least-squares loss and a solution of the normal equations | Day 3 |
| $\iint_Df\,dA$ | Double integral of $f$ over the region $D$ | Day 4 |
| $r$, $\theta$, $\bar r$ | Polar coordinates and the mean radius of a polar cell | Day 4 |
| $T(u,v)$, $W$, $D=T(W)$ | Change of variables, its domain and its image | Day 5 |
| $\partial(x,y)/\partial(u,v)$ | Jacobian determinant of $(u,v)\mapsto(x,y)$ | Day 5 |
| $D_\rho$ | The disk of radius $\rho$ about the origin | Day 5 |
| $I(a)$, $S(a)$, $C(\rho)$ | Gaussian integrals over $[-a,a]$, the square $[-a,a]^2$ and the disk $D_\rho$ | Day 5 |
| $p(x)$ | A probability density | Day 5 |

## Definitions

- **Definition 5.1 (Partial derivatives)**, Day 1: on an open $U\subseteq\mathbb{R}^2$, $f_x(a,b)=\lim_{h\to0}\bigl(f(a+h,b)-f(a,b)\bigr)/h$ and similarly $f_y$, when the limits exist. $C^1$ and $C^2$ require the partial derivatives of that order to exist and be continuous on $U$.
- **Definition 5.3 (Differentiability and the tangent plane)**, Day 1: $f$ is differentiable at $(a,b)$ if for some $p,q$ the error $E(h,k)=f(a+h,b+k)-f(a,b)-ph-qk$ satisfies $E(h,k)/\sqrt{h^2+k^2}\to0$.
- **Definition 5.6 (Gradient; differentiability in $n$ variables)**, Day 2: $\nabla f(a)$ is the column of the partial derivatives; $f$ is differentiable at $a$ if $\bigl(f(a+\delta)-f(a)-\nabla f(a)^\top\delta\bigr)/\lVert\delta\rVert\to0$.
- **Definition 5.7 (Directional derivative)**, Day 2: for $\lVert u\rVert=1$, $D_uf(a)=\lim_{h\to0}\bigl(f(a+hu)-f(a)\bigr)/h$, when the limit exists.
- **Definition 5.12 (Jacobian matrix; differentiable map)**, Day 2: $(J_F)_{ij}=\partial F_i/\partial x_j$, so row $i$ is $\nabla F_i^\top$; $F$ is differentiable at $a$ if the error of $F(a)+J_F(a)\delta$, divided by $\lVert\delta\rVert$, tends to $0$.
- **Definition 5.15 (Hessian matrix)**, Day 3: for $f$ that is $C^2$ on $U$, $H_{ij}(a)=\dfrac{\partial}{\partial x_j}\Bigl(\dfrac{\partial f}{\partial x_i}\Bigr)(a)$. It is symmetric by Theorem 5.2.
- **Definition 5.17 (Critical point, local extremum, saddle point)**, Day 3: $a$ is critical if $\nabla f(a)=0$; a local minimum or maximum compares $f(a)$ with nearby values; a critical point is a saddle if every ball around it has values above and below $f(a)$.
- **Definition 5.18 (Quadratic form; definiteness)**, Day 3: a real symmetric $M$ is positive definite if $\delta^\top M\delta>0$ for all $\delta\neq0$, negative definite if it is always $<0$, positive semidefinite if it is always $\ge0$, indefinite if it takes both signs.
- **Definition 5.24 (Double integral)**, Day 4: for bounded $f$ on a rectangle, the common limit of the Riemann sums $\sum f(x_{ij}^*,y_{ij}^*)\,\Delta x\,\Delta y$, whatever the sample points; over a bounded region $D$, extend $f$ by $0$ outside $D$.
- **Definition 5.26 (Polar coordinates; polar rectangle)**, Day 4: $x=r\cos\theta$, $y=r\sin\theta$ with $r\ge0$; a polar rectangle is $r_1\le r\le r_2$, $\theta_1\le\theta\le\theta_2$ with $\theta_2-\theta_1\le2\pi$.
- **Definition 5.29 (Change of variables; Jacobian determinant)**, Day 5: $T$ on a bounded region $W$, $C^1$ on an open set containing $W$ and one-to-one on the interior of $W$; $\partial(x,y)/\partial(u,v)=x_uy_v-x_vy_u$.
- **Definition 5.33 (Improper integrals of nonnegative functions)**, Day 5: for continuous $f\ge0$, the limit of $\int_{-a}^af$, and for continuous $g\ge0$ on the plane the limit of $\iint_{[-a,a]^2}g\,dA$, as $a\to\infty$, when finite.
- **Definition 5.37 (Probability density)**, Day 5: a continuous $p\ge0$ on $\mathbb{R}$ with $\int_{-\infty}^{\infty}p=1$.

## Results

- **Theorem 5.2 (Equality of mixed partial derivatives)**, Day 1. $U\subseteq\mathbb{R}^2$ open, $f$ of class $C^2$: $f_{xy}=f_{yx}$. *Use:* the Hessian is symmetric.
- **Proposition 5.4 (The tangent plane uses the partial derivatives)**, Day 1. If $f$ is differentiable at $(a,b)$, then $f_x$, $f_y$ exist there and $p=f_x$, $q=f_y$. *Use:* there is only one candidate for the tangent plane.
- **Theorem 5.5 (Continuous partial derivatives give differentiability)**, Day 1. $f_x$, $f_y$ exist on $U$ and are continuous at $(a,b)$: $f$ is differentiable at $(a,b)$. The same holds in $n$ variables (Day 2). *Use:* the easy test for differentiability.
- **Theorem 5.8 (Directional derivative from the gradient)**, Day 2. $f$ differentiable at $a$, $\lVert u\rVert=1$: $D_uf(a)=\nabla f(a)\cdot u$. *Use:* one dot product per direction.
- **Theorem 5.9 (Chain rule along a path)**, Day 2. $x(t)$ differentiable at $t_0$, $f$ differentiable at $x(t_0)$: $\dfrac{d}{dt}f(x(t))=\nabla f(x(t_0))\cdot x'(t_0)$ at $t_0$. *Use:* rates of change along a motion.
- **Corollary 5.10 (Steepest ascent)**, Day 2. $\nabla f(a)\neq0$: $-\lVert\nabla f\rVert\le D_uf\le\lVert\nabla f\rVert$, with equality only for $u=\pm\nabla f/\lVert\nabla f\rVert$, and $D_uf=0$ exactly for $u\perp\nabla f$. *Use:* which way is uphill, and a bound that catches an unnormalised $u$.
- **Proposition 5.11 (The gradient is perpendicular to level curves)**, Day 2. A differentiable path with $f(x(t))=c$, $f$ differentiable on $U$: $\nabla f(x(t))\cdot x'(t)=0$. *Use:* tangent lines to level curves.
- **Theorem 5.13 (Chain rule)**, Day 2. $F$ differentiable at $a$, $G$ differentiable at $F(a)$: $J_{G\circ F}(a)=J_G\bigl(F(a)\bigr)\,J_F(a)$. *Use:* derivatives of composed maps.
- **Corollary 5.14 (Gradient of a composite)**, Day 2. Scalar $f$ after $F$: $\nabla(f\circ F)(a)=J_F(a)^\top\nabla f\bigl(F(a)\bigr)$. *Use:* push a gradient back through a map.
- **Theorem 5.16 (Second-order Taylor expansion)**, Day 3. $f$ of class $C^2$, a ball of radius $\rho$ about $a$ inside $U$, $\lVert\delta\rVert<\rho$: $f(a+\delta)=f(a)+\nabla f(a)^\top\delta+\tfrac12\delta^\top H(a+\tau\delta)\,\delta$ for some $\tau\in(0,1)$, and with $H(a)$ the remainder is small compared with $\lVert\delta\rVert^2$. *Use:* the quadratic model.
- **Proposition 5.19 (Definiteness from the eigenvalues)**, Day 3. $M$ real symmetric with orthonormal eigenvectors: $\delta^\top M\delta=\sum\lambda_ic_i^2$ and lies between $\lambda_{\min}\lVert\delta\rVert^2$ and $\lambda_{\max}\lVert\delta\rVert^2$. So $M$ is positive definite exactly when every $\lambda_i>0$, negative definite exactly when every $\lambda_i<0$, and indefinite exactly when both signs occur. The eigenbasis is the spectral theorem (proved in Week 3 for $2\times2$, stated in general). *Use:* read definiteness from the signs of the eigenvalues.
- **Theorem 5.20 (Second-derivative test)**, Day 3. $f$ of class $C^2$, $\nabla f(a)=0$: $H$ positive definite gives a strict local minimum, negative definite a strict local maximum, indefinite a saddle. *Use:* classify critical points.
- **Corollary 5.21 (The test in two variables)**, Day 3. $H=\begin{pmatrix}A&B\\B&C\end{pmatrix}$: positive definite if and only if $A>0$ and $AC-B^2>0$; negative definite if and only if $A<0$ and $AC-B^2>0$; indefinite if and only if $AC-B^2<0$; $AC-B^2=0$ decides nothing about the critical point. *Use:* the test without eigenvalues.
- **Proposition 5.22 (Gradient and Hessian of the least-squares loss)**, Day 3. Any $A$, $b$: $\nabla g=2A^\top(Ax-b)$, $H=2A^\top A$, and the second-order expansion is exact. *Use:* the basic gradient of model fitting.
- **Corollary 5.23 (The normal equations give the minimum)**, Day 3. $\nabla g=0$ exactly when $A^\top Ax=A^\top b$; then $g(x)=g(\hat x)+\lVert A(x-\hat x)\rVert^2$, and $\hat x$ is the only minimiser if the columns are independent. *Use:* a global minimum without any test.
- **Theorem 5.25 (Fubini's theorem)**, Day 4 (stated without proof). $f$ continuous on a rectangle, or on a region between two continuous graphs: the double integral equals the iterated integral. *Use:* compute, and reverse the order.
- **Proposition 5.27 (Area of a polar rectangle)**, Day 4. The area is $\tfrac12(r_2^2-r_1^2)\,\Delta\theta=\bar r\,\Delta r\,\Delta\theta$. *Use:* the source of $dA=r\,dr\,d\theta$.
- **Theorem 5.28 (Double integrals in polar coordinates)**, Day 4 (stated with the reason, not fully proved). $D$: $\theta_1\le\theta\le\theta_2$ with $\theta_2-\theta_1\le2\pi$, $0\le h_1(\theta)\le r\le h_2(\theta)$, $f$ continuous: $\iint_Df\,dA=\iint f(r\cos\theta,r\sin\theta)\,r\,dr\,d\theta$. *Use:* disks, sectors and rings.
- **Proposition 5.30 (Linear maps scale area by $\lvert\det M\rvert$)**, Day 5. $T(w)=Mw+c$ and $W$ bounded by finitely many graphs: area of $T(W)$ is $\lvert\det M\rvert$ times the area of $W$. *Use:* parallelograms and ellipses.
- **Theorem 5.31 (Change of variables in a double integral)**, Day 5 (stated without proof). For a change of variables $T:W\to D$ between regions bounded by graphs and $f$ continuous: $\iint_Df\,dx\,dy=\iint_Wf(x(u,v),y(u,v))\,\lvert\partial(x,y)/\partial(u,v)\rvert\,du\,dv$. *Use:* move an integral to a simpler region.
- **Proposition 5.32 (Jacobian determinant of the inverse map)**, Day 5. $T$ one-to-one between open sets with $T$ and $T^{-1}$ of class $C^1$: the two Jacobian determinants multiply to $1$. *Use:* avoid solving for $x$ and $y$.
- **Lemma 5.34 (Squares and disks give the same limit)**, Day 5. Continuous $g\ge0$: the integrals over growing squares and over growing disks converge together, to the same value. *Use:* switch between Fubini and polar coordinates.
- **Theorem 5.35 (The Gaussian integral)**, Day 5. $\int_{-\infty}^{\infty}e^{-x^2}dx=\sqrt\pi$. *Use:* every Gaussian integral comes from this one.
- **Corollary 5.36 (Rescaled Gaussian integral)**, Day 5. $c>0$, $\mu$ real: $\int_{-\infty}^{\infty}e^{-c(x-\mu)^2}dx=\sqrt{\pi/c}$. *Use:* normalising constants.

## Formulas and identities

**Linear approximation.**
$$L(x,y)=f(a,b)+f_x(a,b)(x-a)+f_y(a,b)(y-b),\qquad f(a+\delta)\approx f(a)+\nabla f(a)^\top\delta,\qquad F(a+\delta)\approx F(a)+J_F(a)\,\delta.$$

**Directions and level curves.**
$$D_uf=\nabla f\cdot u=\lVert\nabla f\rVert\cos\theta,\qquad\nabla f(a)\cdot(x-a)=0\ \text{ is the tangent line to the level curve when }\nabla f(a)\neq0.$$

**Chain rules.**
$$\frac{d}{dt}f(x(t))=\nabla f\cdot x'(t),\qquad J_{G\circ F}=J_G(F)\,J_F,\qquad\nabla(f\circ F)=J_F^\top\,\nabla f(F).$$

**Second order.**
$$f(a+\delta)\approx f(a)+\nabla f(a)^\top\delta+\tfrac12\,\delta^\top H(a)\,\delta,\qquad\delta^\top H\delta=f_{xx}\delta_x^2+2f_{xy}\delta_x\delta_y+f_{yy}\delta_y^2.$$
At a minimum a small change of one parameter costs about $\tfrac12h\,\delta u^2$, with $h$ the matching diagonal entry of $H$.

**Least squares.**
$$\nabla\lVert Ax-b\rVert^2=2A^\top(Ax-b),\qquad H=2A^\top A,\qquad\lVert Ax-b\rVert^2=\lVert A\hat x-b\rVert^2+\lVert A(x-\hat x)\rVert^2.$$

**Area elements.**
$$dA=dx\,dy=r\,dr\,d\theta=\Bigl\lvert\frac{\partial(x,y)}{\partial(u,v)}\Bigr\rvert\,du\,dv,\qquad\frac{\partial(x,y)}{\partial(u,v)}\cdot\frac{\partial(u,v)}{\partial(x,y)}=1.$$
The disk of radius $R$ has area $\pi R^2$, and the ellipse with semi-axes $\alpha$ and $\beta$ has area $\pi\alpha\beta$.

**Gaussian integrals.**
$$\int_{-\infty}^{\infty}e^{-x^2}dx=\sqrt\pi,\qquad\int_{-\infty}^{\infty}e^{-c(x-\mu)^2}dx=\sqrt{\frac{\pi}{c}},\qquad\iint_{\mathbb{R}^2}e^{-(x^2+y^2)}\,dA=\pi,\qquad\iint_{D_\rho}e^{-(x^2+y^2)}\,dA=\pi\bigl(1-e^{-\rho^2}\bigr).$$
The standard normal density is $\dfrac1{\sqrt{2\pi}}\,e^{-x^2/2}$.

## Common pitfalls

- **Wrong:** "the tangent-plane approximation is $f_x\Delta x+f_y\Delta y$." **Right:** that is the change. The approximation is $f(a,b)+f_x\Delta x+f_y\Delta y$ (Definition 5.3).
- **Wrong:** "if both partial derivatives exist, $f$ is differentiable." **Right:** $xy/(x^2+y^2)$, set to $0$ at the origin, has both partial derivatives equal to $0$ there and no tangent plane. Continuity of the partial derivatives is enough (Theorem 5.5).
- **Wrong:** "$D_uf=\nabla f\cdot v$ for any vector $v$ pointing that way." **Right:** $u$ must have length $1$ (Definition 5.7). For $v=(3,4)^\top$ use $\tfrac15v$.
- **Wrong:** "the gradient is tangent to the level curve." **Right:** it is perpendicular to the level curve (Proposition 5.11).
- **Wrong:** "$J_{G\circ F}(a)=J_F\,J_G(a)$." **Right:** $J_{G\circ F}(a)=J_G(F(a))\,J_F(a)$: the later map on the left, evaluated at the image point (Theorem 5.13).
- **Wrong:** "$f_{xx}>0$ and $f_{yy}>0$, so the critical point is a minimum." **Right:** the sign of $AC-B^2$ decides first. $x^2+3xy+y^2$ has a saddle at the origin (Corollary 5.21).
- **Wrong:** "a zero eigenvalue of $H$ means a saddle." **Right:** the test is inconclusive unless there are also eigenvalues of both signs: $x^4+y^2$ has a minimum and $-x^4+y^2$ a saddle, with the same Hessian at the origin.
- **Wrong:** "$\nabla\lVert Ax-b\rVert^2=2(Ax-b)$." **Right:** it is $2A^\top(Ax-b)$, which has the shape of $x$ (Proposition 5.22).
- **Wrong:** "$dA=dr\,d\theta$." **Right:** $dA=r\,dr\,d\theta$ (Theorem 5.28).
- **Wrong:** "$\iint(x+y)\,dA=\int x\,dx\cdot\int y\,dy$." **Right:** only a product $g(x)h(y)$ on a rectangle splits into a product of integrals.
- **Wrong:** "use $\partial(u,v)/\partial(x,y)$ as the factor in $du\,dv$." **Right:** the factor in $dA_{xy}$ is $\lvert\partial(x,y)/\partial(u,v)\rvert$, its reciprocal (Proposition 5.32).
- **Wrong:** "$\int_{-\infty}^{\infty}e^{-x^2}dx=\pi$." **Right:** $\pi$ is its square; the integral is $\sqrt\pi$ (Theorem 5.35).
- **Wrong:** "$\int e^{-cx^2}dx=\sqrt{\pi c}$." **Right:** it is $\sqrt{\pi/c}$: a larger $c$ gives a narrower bump and a smaller integral (Corollary 5.36).
