# Day 3: The Hessian, Second-Order Taylor, and Least Squares

**Today's question.** How does a function of several variables bend near a point, what does the bending say about a minimum, and why is the least-squares loss the simplest example?

**By the end of today you can:**

- build the Hessian matrix $H$ of second partial derivatives and write the second-order expansion $f(a+\delta)\approx f(a)+\nabla f^\top\delta+\tfrac12\delta^\top H\delta$;
- classify a critical point as a minimum, a maximum or a saddle from the eigenvalues of $H$, or from $f_{xx}$ and $f_{xx}f_{yy}-f_{xy}^2$ in two variables;
- derive $\nabla\lVert Ax-b\rVert^2=2A^\top(Ax-b)$ and the Hessian $2A^\top A$, and explain why the expansion is exact for this function;
- show that the gradient vanishes exactly at the normal equations of Week 3;
- estimate the change in a loss from a small change of one or several weights with $\tfrac12h\,\delta u^2$ and $\tfrac12\delta^\top H\delta$.

**You need.** Theorem 5.2 on mixed partial derivatives (Day 1). The gradient and the chain rule along a path (Day 2). The quadratic approximation $f(a+h)\approx f(a)+f'(a)h+\tfrac12f''(a)h^2$ (Week 4, Day 1: Derivative as Linear and Quadratic Approximation) and Taylor's theorem with the Lagrange remainder (Week 4, Day 3: Taylor Remainder and Error Bounds). Least squares, the normal equations $A^\top A\hat x=A^\top b$ and the residual perpendicular to the columns (Week 3, Day 2: Least Squares as Projection). Eigenvalues, the trace and determinant of a $2\times2$ matrix, and the spectral theorem for symmetric matrices (Week 3, Day 4: Eigenvalues, Rotation, and Powers).

## Study notes

### 1. The missing term

Day 1 found that the tangent plane has an error of second order: halve the step and the error falls to a quarter. The term that accounts for that error involves *second* derivatives, exactly as $\tfrac12f''(a)h^2$ does in Week 4. The Hessian is the many-variable version of $f''$. Resources W05R2 (sections 12.1 and 12.3) and W05R3 are the readings for today. The Session 30 video W05V6 covers the second derivative test; its page, according to the resource table, does not mention the Hessian, so the matrix form below comes from the readings.

### 2. The Hessian

> **Definition 5.15 (Hessian matrix).** Let $U\subseteq\mathbb{R}^n$ be open and let $f:U\to\mathbb{R}$ be $C^2$ on $U$, that is, all second partial derivatives of $f$ exist and are continuous on $U$. The Hessian of $f$ at $a\in U$ is the $n\times n$ matrix $H(a)$ with entries
>
> $$H_{ij}(a)=\frac{\partial}{\partial x_j}\Bigl(\frac{\partial f}{\partial x_i}\Bigr)(a).$$

For two variables,
$$H=\begin{pmatrix}f_{xx}&f_{xy}\\f_{yx}&f_{yy}\end{pmatrix}.$$
Apply Theorem 5.2 to $f$ as a function of the two variables $x_i$ and $x_j$, with the others held fixed: it gives $H_{ij}=H_{ji}$. So **the Hessian of a $C^2$ function is symmetric**. Row $i$ of $H$ is the gradient of $\partial f/\partial x_i$, turned into a row, so $H$ is the Jacobian of the gradient map $x\mapsto\nabla f(x)$, a map from $\mathbb{R}^n$ to $\mathbb{R}^n$.

**Example.** Let $f(x,y)=x^3+2xy+y^2$ at $(1,1)$. Then $f=4$, $\nabla f=(3x^2+2y,\;2x+2y)^\top=(5,4)^\top$ and
$$H=\begin{pmatrix}6x&2\\2&2\end{pmatrix}=\begin{pmatrix}6&2\\2&2\end{pmatrix}.$$

### 3. The second-order Taylor expansion

Fix a point $a$ and a step $\delta$, and look at $f$ along the straight line from $a$ to $a+\delta$: let $\varphi(t)=f(a+t\delta)$. This is a function of one variable, so Week 4 applies to it. By the chain rule along a path (Theorem 5.9) with velocity $\delta$,
$$\varphi'(t)=\sum_i f_i(a+t\delta)\,\delta_i,\qquad f_i=\frac{\partial f}{\partial x_i}.$$
Differentiate once more. Each $f_i(a+t\delta)$ has derivative $\sum_j\frac{\partial f_i}{\partial x_j}(a+t\delta)\,\delta_j$ by the same rule, so
$$\varphi''(t)=\sum_{i,j}\delta_i\,H_{ij}(a+t\delta)\,\delta_j=\delta^\top H(a+t\delta)\,\delta.$$
At $t=0$ we have $\varphi(0)=f(a)$, $\varphi'(0)=\nabla f(a)^\top\delta$ and $\varphi''(0)=\delta^\top H(a)\delta$. Week 4's Taylor theorem for $\varphi$ now gives the expansion.

> **Theorem 5.16 (Second-order Taylor expansion).** Let $U\subseteq\mathbb{R}^n$ be open, let $f$ be $C^2$ on $U$, and let $a\in U$ be the centre of a ball $\{x:\lVert x-a\rVert<\rho\}$ that lies inside $U$. For every $\delta$ with $\lVert\delta\rVert<\rho$ there is a number $\tau\in(0,1)$ with
>
> $$f(a+\delta)=f(a)+\nabla f(a)^\top\delta+\tfrac12\,\delta^\top H(a+\tau\delta)\,\delta.$$
>
> Consequently $f(a+\delta)=f(a)+\nabla f(a)^\top\delta+\tfrac12\,\delta^\top H(a)\,\delta+R(\delta)$ with $R(\delta)/\lVert\delta\rVert^2\to0$ as $\delta\to0$.

*Proof.* The function $\varphi(t)=f(a+t\delta)$ is defined for $\lvert t\rvert<\rho/\lVert\delta\rVert$, an open interval containing $[0,1]$. Since $f$ is $C^1$ it is differentiable (Theorem 5.5 in $n$ variables), so Theorem 5.9 gives $\varphi'(t)=\sum_if_i(a+t\delta)\,\delta_i$. Each $f_i$ is $C^1$ because $f$ is $C^2$, so Theorem 5.9 applies to it too, and $\varphi''(t)=\delta^\top H(a+t\delta)\,\delta$ as computed above, a continuous function of $t$. Taylor's theorem with the Lagrange remainder (Week 4, Day 3) at degree one gives $\varphi(1)=\varphi(0)+\varphi'(0)+\tfrac12\varphi''(\tau)$ for some $\tau\in(0,1)$, which is the first formula. For the second, $R(\delta)=\tfrac12\,\delta^\top K\delta$ with $K=H(a+\tau\delta)-H(a)$. By the Cauchy-Schwarz inequality and the matrix bound in the proof of Theorem 5.13, $\lvert\delta^\top K\delta\rvert\le\lVert\delta\rVert\,\lVert K\delta\rVert\le c_K\lVert\delta\rVert^2$, where $c_K$ is the square root of the sum of the squares of the entries of $K$. So $\lvert R(\delta)\rvert/\lVert\delta\rVert^2\le\tfrac12c_K$. Every entry of $K$ tends to $0$ as $\delta\to0$, because the second partial derivatives are continuous at $a$; hence $c_K\to0$. $\square$

In practice you use the second form:
$$\boxed{\,f(a+\delta)\approx f(a)+\nabla f(a)^\top\delta+\tfrac12\,\delta^\top H(a)\,\delta\,}$$
In two variables the last term is $\tfrac12\bigl(f_{xx}\delta_x^2+2f_{xy}\delta_x\delta_y+f_{yy}\delta_y^2\bigr)$, a **quadratic form**. The expression $\delta^\top H\delta$ is a number: a row times a matrix times a column. The first form of Theorem 5.16 also explains Day 1: the error of the tangent plane is exactly $\tfrac12\delta^\top H(a+\tau\delta)\delta$, which for small $\delta$ is close to $\tfrac12\delta^\top H(a)\delta$, so halving $\delta$ divides it by about four. If $f$ also has continuous third partial derivatives, the same proof with one more term of Taylor's theorem shows that $\lvert R(\delta)\rvert$ is at most a constant times $\lVert\delta\rVert^3$ for small $\delta$: the error is of third order.

**Worked example.** Use the function above, $f=x^3+2xy+y^2$ at $(1,1)$, and estimate $f(1.1,0.9)$, so $\delta=(0.1,-0.1)^\top$. The first-order estimate is $4+5(0.1)+4(-0.1)=4.1$. The quadratic term is
$$\tfrac12\delta^\top H\delta=\tfrac12\bigl(6(0.01)+2\cdot2\,(0.1)(-0.1)+2(0.01)\bigr)=\tfrac12(0.06-0.04+0.02)=0.02,$$
so the second-order estimate is $4.12$. The exact value is $1.331+1.98+0.81=4.121$. The first-order error was $0.021$; the second-order error is $0.001$. Here the leftover $0.001$ is exactly $\delta_x^3=0.1^3$, the cubic term of $f$, which is what "third-order error" means.

### 4. Critical points and the shape of the bowl

> **Definition 5.17 (Critical point, local extremum, saddle point).** Let $U\subseteq\mathbb{R}^n$ be open and $f:U\to\mathbb{R}$ differentiable. A point $a\in U$ is a critical point of $f$ if $\nabla f(a)=0$. It is a local minimum if there is $\rho>0$ with $f(x)\ge f(a)$ for every $x\in U$ with $\lVert x-a\rVert<\rho$, and a strict local minimum if moreover $f(x)>f(a)$ for those $x\neq a$; local and strict local maxima are defined with the inequalities reversed. A critical point is a saddle point if every ball around $a$ contains points $x$ with $f(x)>f(a)$ and points with $f(x)<f(a)$.

A local minimum or maximum at a point of the open set $U$ is always a critical point: along each coordinate line through $a$ the one-variable function has a minimum or maximum at $a$, so its derivative, the partial derivative, is zero. At a critical point the expansion reads $f(a+\delta)-f(a)\approx\tfrac12\delta^\top H\delta$, so the *sign of the quadratic form* decides what kind of point $a$ is.

> **Definition 5.18 (Quadratic form; definiteness).** Let $M$ be a real symmetric $n\times n$ matrix. Its quadratic form is $Q(\delta)=\delta^\top M\delta$ for $\delta\in\mathbb{R}^n$. The matrix $M$ is positive definite if $Q(\delta)>0$ for every $\delta\neq0$, negative definite if $Q(\delta)<0$ for every $\delta\neq0$, positive semidefinite if $Q(\delta)\ge0$ for every $\delta$, and indefinite if $Q$ takes both positive and negative values.

To read the sign, use the eigenvalues. The spectral theorem (Week 3, Day 4) says that a real symmetric matrix has real eigenvalues and an orthonormal basis of eigenvectors; Week 3 proves it for $2\times2$ matrices and states it without proof for larger ones, so the general case below rests on that statement.

> **Proposition 5.19 (Definiteness from the eigenvalues).** Let $M$ be a real symmetric $n\times n$ matrix with eigenvalues $\lambda_1,\dots,\lambda_n$ and an orthonormal basis of eigenvectors $q_1,\dots,q_n$, $Mq_i=\lambda_iq_i$. For every $\delta\in\mathbb{R}^n$, with $c_i=q_i\cdot\delta$,
>
> $$\delta^\top M\delta=\sum_{i=1}^n\lambda_ic_i^2\qquad\text{and}\qquad\lambda_{\min}\lVert\delta\rVert^2\le\delta^\top M\delta\le\lambda_{\max}\lVert\delta\rVert^2.$$
>
> Hence $M$ is positive definite exactly when every $\lambda_i>0$, negative definite exactly when every $\lambda_i<0$, and indefinite exactly when it has a positive and a negative eigenvalue.

*Proof.* Since the $q_i$ form an orthonormal basis, $\delta=\sum_ic_iq_i$ with $c_i=q_i\cdot\delta$, and $\lVert\delta\rVert^2=\sum_ic_i^2$. Then $M\delta=\sum_i\lambda_ic_iq_i$, and $\delta^\top M\delta=\sum_{i,j}c_j\lambda_ic_i\,(q_j\cdot q_i)=\sum_i\lambda_ic_i^2$, because $q_j\cdot q_i$ is $1$ when $i=j$ and $0$ otherwise. Each $\lambda_i$ lies between $\lambda_{\min}$ and $\lambda_{\max}$, which gives the two bounds. If every $\lambda_i>0$, then $\delta^\top M\delta\ge\lambda_{\min}\lVert\delta\rVert^2>0$ for $\delta\neq0$; conversely $q_i^\top Mq_i=\lambda_i$, so positive definiteness forces every $\lambda_i>0$. The negative case is the same with the signs reversed. If there are eigenvalues of both signs, the values $q_i^\top Mq_i=\lambda_i$ have both signs; if all $\lambda_i\ge0$, or all $\lambda_i\le0$, the sum $\sum_i\lambda_ic_i^2$ never changes sign. $\square$

> **Theorem 5.20 (Second-derivative test).** Let $U\subseteq\mathbb{R}^n$ be open, let $f$ be $C^2$ on $U$, and let $a\in U$ be a critical point of $f$.
>
> (i) If $H(a)$ is positive definite, $a$ is a strict local minimum.
>
> (ii) If $H(a)$ is negative definite, $a$ is a strict local maximum.
>
> (iii) If $H(a)$ is indefinite, $a$ is a saddle point.

*Proof.* (i) Let $\lambda>0$ be the smallest eigenvalue of $H(a)$ (Proposition 5.19). The second partial derivatives are continuous at $a$, so there is $\rho>0$ such that the ball of radius $\rho$ about $a$ lies in $U$ and every entry of $H(x)-H(a)$ has absolute value at most $\lambda/(2n)$ when $\lVert x-a\rVert<\rho$. For such $x$ the matrix $K=H(x)-H(a)$ has $c_K\le\sqrt{n^2\,(\lambda/2n)^2}=\lambda/2$. Take $0<\lVert\delta\rVert<\rho$. By Theorem 5.16 with $\nabla f(a)=0$, and with $K=H(a+\tau\delta)-H(a)$,
$$f(a+\delta)-f(a)=\tfrac12\delta^\top H(a)\delta+\tfrac12\delta^\top K\delta\ge\tfrac12\lambda\lVert\delta\rVert^2-\tfrac12\cdot\tfrac\lambda2\lVert\delta\rVert^2=\tfrac14\lambda\lVert\delta\rVert^2>0,$$
using Proposition 5.19 for the first term and $\lvert\delta^\top K\delta\rvert\le c_K\lVert\delta\rVert^2$ for the second. (ii) Apply (i) to $-f$, whose Hessian is $-H(a)$. (iii) Let $q$ be a unit eigenvector of $H(a)$ with eigenvalue $\mu>0$, and let $\varphi(t)=f(a+tq)$. As in the proof of Theorem 5.16, $\varphi'(0)=\nabla f(a)\cdot q=0$ and $\varphi''(t)=q^\top H(a+tq)\,q$, which is continuous with $\varphi''(0)=\mu>0$. So $\varphi''>0$ on some interval $\lvert t\rvert<\eta$, and for $0<\lvert t\rvert<\eta$ the Lagrange form $\varphi(t)=\varphi(0)+\varphi'(0)\,t+\tfrac12\varphi''(s)\,t^2$, with $s$ between $0$ and $t$, gives $f(a+tq)>f(a)$. An eigenvector with a negative eigenvalue gives points as close to $a$ as you like with $f<f(a)$, in the same way. $\square$

In terms of the eigenvalues of $H(a)$ at a critical point:

- **all $\lambda_i>0$:** a strict local **minimum**;
- **all $\lambda_i<0$:** a strict local **maximum**;
- **mixed signs:** a **saddle**, up in some directions and down in others;
- **some $\lambda_i=0$ and no mixed signs:** the test is inconclusive, because higher-order terms decide.

For $2\times2$ matrices there is a shortcut that avoids computing eigenvalues.

> **Corollary 5.21 (The test in two variables).** Let $H=\begin{pmatrix}A&B\\B&C\end{pmatrix}$ be a real symmetric $2\times2$ matrix. Then $H$ is positive definite exactly when $A>0$ and $AC-B^2>0$, negative definite exactly when $A<0$ and $AC-B^2>0$, and indefinite exactly when $AC-B^2<0$. If $AC-B^2=0$, then $H$ has the eigenvalue $0$ and is neither definite nor indefinite.

*Proof.* By the spectral theorem for $2\times2$ matrices (Week 3, Day 4) the eigenvalues $\lambda_1,\lambda_2$ of $H$ are real, and by the theorem on the eigenvalues of a $2\times2$ matrix (same day) $\lambda_1\lambda_2=\det H=AC-B^2$ and $\lambda_1+\lambda_2=A+C$. If $AC-B^2<0$ the eigenvalues have opposite signs, so $H$ is indefinite by Proposition 5.19. If $AC-B^2>0$ they are nonzero with the same sign; since $AC>B^2\ge0$, the numbers $A$ and $C$ are nonzero with the same sign, so $\lambda_1+\lambda_2=A+C$ has the sign of $A$. Both eigenvalues are therefore positive when $A>0$ and negative when $A<0$. If $AC-B^2=0$ one eigenvalue is $0$ and the form never takes both signs. These four cases cover every symmetric matrix and give different conclusions, which proves the "exactly when" statements. $\square$

Here $A,B,C$ are the entries of $H$, not the matrix $A$ of least squares below. With $H$ the Hessian at a critical point, Corollary 5.21 and Theorem 5.20 give the classical test: $AC-B^2<0$ means a saddle; $AC-B^2>0$ with $A>0$ a minimum, with $A<0$ a maximum; $AC-B^2=0$ means no conclusion.

Figure 5.5 shows the three typical shapes, with the eigenvector directions of $H$ drawn through the critical point. The bowl curves up along both axes, the saddle up along one and down along the other, and the trough has a zero eigenvalue and is flat along its valley.

![Three panels of contour plots: nested ellipses for a bowl, hyperbola-shaped curves for a saddle, and parallel straight lines for a trough, each with two perpendicular arrows through the centre along the eigenvector directions](../../assets/figures/w05/d3-quadratic-forms.svg)

*Figure 5.5. Contours of $2x^2+2xy+2y^2$ (bowl, Hessian eigenvalues $6$ and $2$), $x^2+4xy+y^2$ (saddle, $6$ and $-2$) and $(x-y)^2$ (trough, $4$ and $0$). The darker arrow is the eigenvector of the larger eigenvalue. In the saddle panel the orange lines are the level $0$ and the dashed red curves are negative levels.*

**Worked example.** Classify the critical points of $f=x^3+y^3-3xy$. From $f_x=3x^2-3y=0$ and $f_y=3y^2-3x=0$ we get $y=x^2$ and $x=y^2$, so $x=x^4$, giving $x=0$ or $x=1$ among the real numbers: the points $(0,0)$ and $(1,1)$. The Hessian is $\begin{pmatrix}6x&-3\\-3&6y\end{pmatrix}$.

- At $(0,0)$: $H=\begin{pmatrix}0&-3\\-3&0\end{pmatrix}$, $AC-B^2=-9<0$, a **saddle** (eigenvalues $\pm3$).
- At $(1,1)$: $H=\begin{pmatrix}6&-3\\-3&6\end{pmatrix}$, $AC-B^2=27>0$ and $A=6>0$, a **local minimum** (eigenvalues $9$ and $3$), with $f(1,1)=-1$.

*Why "local".* Along $y=0$ the function is $x^3$, which is unbounded below, so $(1,1)$ is only the lowest point nearby.

*When the test fails.* Both $x^4+y^2$ and $-x^4+y^2$ have gradient $0$ and $H=\begin{pmatrix}0&0\\0&2\end{pmatrix}$ at the origin, a zero eigenvalue. The first has a minimum there and the second a saddle, so $H$ alone cannot tell them apart.

### 5. Least squares: the gradient and the Hessian

For the least-squares loss the expansion can be written down directly, and it has no remainder at all.

> **Proposition 5.22 (Gradient and Hessian of the least-squares loss).** Let $A$ be an $m\times n$ matrix, $b\in\mathbb{R}^m$, and $g(x)=\lVert Ax-b\rVert^2$ for $x\in\mathbb{R}^n$. For all $x,\delta\in\mathbb{R}^n$, with $r=Ax-b$,
>
> $$g(x+\delta)=g(x)+\bigl[2A^\top r\bigr]^\top\delta+\tfrac12\,\delta^\top\bigl(2A^\top A\bigr)\delta\qquad\text{exactly.}$$
>
> Hence $g$ is differentiable at every $x$ with $\nabla g(x)=2A^\top(Ax-b)$, and $g$ is $C^2$ with the constant Hessian $H=2A^\top A$.

*Proof.* Expand the squared length as a dot product:
$$g(x+\delta)=\lVert r+A\delta\rVert^2=\lVert r\rVert^2+2(A\delta)^\top r+\lVert A\delta\rVert^2=g(x)+\bigl[2A^\top r\bigr]^\top\delta+\tfrac12\,\delta^\top\bigl(2A^\top A\bigr)\delta,$$
using $(A\delta)^\top r=\delta^\top A^\top r$ and $\lVert A\delta\rVert^2=\delta^\top A^\top A\delta$. Put $\delta=he_j$: $g(x+he_j)-g(x)=h\,(2A^\top r)_j+h^2\lVert Ae_j\rVert^2$, and dividing by $h$ and letting $h\to0$ gives $\partial g/\partial x_j=(2A^\top r)_j$. So $\nabla g(x)=2A^\top r$, and the error of Definition 5.6 is $\lVert A\delta\rVert^2\le c_A^2\lVert\delta\rVert^2$, which is small compared with $\lVert\delta\rVert$: $g$ is differentiable. Finally, component $i$ of $\nabla g(x)=2A^\top Ax-2A^\top b$ is $\sum_k2(A^\top A)_{ik}x_k-2(A^\top b)_i$, whose partial derivative in $x_j$ is the constant $2(A^\top A)_{ij}$. $\square$

$$\boxed{\,\nabla g(x)=2A^\top(Ax-b),\qquad H=2A^\top A\,}$$
**The expansion is exact.** Compare Theorem 5.16: $g$ is a quadratic polynomial in the entries of $x$, so its Hessian is constant, $H(x+\tau\delta)=H(x)$, and the first formula of Theorem 5.16 has nothing left over after the second-order term. The same holds for every quadratic polynomial.

> **Corollary 5.23 (The normal equations give the minimum).** Let $g$ be as in Proposition 5.22. Then $\nabla g(x)=0$ exactly when $A^\top Ax=A^\top b$, the normal equations. If $\hat x$ solves them, then
>
> $$g(x)=g(\hat x)+\lVert A(x-\hat x)\rVert^2\qquad\text{for every }x\in\mathbb{R}^n,$$
>
> so $\hat x$ is a global minimiser. If the columns of $A$ are independent, $H=2A^\top A$ is positive definite and $\hat x$ is the only minimiser.

*Proof.* $\nabla g(x)=2(A^\top Ax-A^\top b)$ is zero exactly when the normal equations hold. In Proposition 5.22 take the base point $\hat x$ and the step $\delta=x-\hat x$: the gradient term vanishes and $\tfrac12\delta^\top(2A^\top A)\delta=\lVert A\delta\rVert^2\ge0$, which is the displayed identity. If the columns of $A$ are independent, $A\delta\neq0$ for every $\delta\neq0$, so $\delta^\top(2A^\top A)\delta=2\lVert A\delta\rVert^2>0$ and $g(x)>g(\hat x)$ for every $x\neq\hat x$. $\square$

The normal equations are those of Week 3, Day 2. Written as $A^\top(b-Ax)=0$ they say that the residual is perpendicular to every column of $A$: calculus and geometry reach the same equation. If the columns are dependent, $H$ has a zero eigenvalue and the loss has a trough, as in the third panel of Figure 5.5. The identity of Corollary 5.23 says that the loss grows by the squared length of $A$ times the distance from $\hat x$.

**Worked example.** Fit a line $y=x_1+x_2t$ to the points $(1,1),(2,3),(3,2)$:
$$A=\begin{pmatrix}1&1\\1&2\\1&3\end{pmatrix},\qquad b=\begin{pmatrix}1\\3\\2\end{pmatrix},\qquad A^\top A=\begin{pmatrix}3&6\\6&14\end{pmatrix},\qquad A^\top b=\begin{pmatrix}6\\13\end{pmatrix}.$$
At $x_0=(0,0)^\top$: $\nabla g=-2A^\top b=(-12,-26)^\top$ and $H=\begin{pmatrix}6&12\\12&28\end{pmatrix}$, with $g(x_0)=\lVert b\rVert^2=14$. The normal equations $\begin{pmatrix}3&6\\6&14\end{pmatrix}\hat x=\begin{pmatrix}6\\13\end{pmatrix}$ have determinant $42-36=6$ and solution $\hat x=\tfrac16\begin{pmatrix}14&-6\\-6&3\end{pmatrix}\begin{pmatrix}6\\13\end{pmatrix}=\begin{pmatrix}1\\1/2\end{pmatrix}$.

*Checks.* The residual is $b-A\hat x=(-\tfrac12,1,-\tfrac12)^\top$ and $A^\top(b-A\hat x)=(0,0)^\top$, so $\nabla g(\hat x)=0$. The loss is $g(\hat x)=\tfrac14+1+\tfrac14=1.5$. The second-order expansion from the origin reproduces it exactly: $g(\hat x)=14+(-12\cdot1-26\cdot\tfrac12)+\tfrac12\hat x^\top H\hat x=14-25+12.5=1.5$.

Figure 5.6 shows the loss as a bowl in the $(x_1,x_2)$ plane. The downhill direction $-\nabla g(x_0)$ points up and to the right, but not straight at the minimiser, because the bowl is long and narrow. The Hessian knows the shape: the step $x_0-H^{-1}\nabla g(x_0)$ is $(0,0)-\tfrac1{24}\begin{pmatrix}28&-12\\-12&6\end{pmatrix}\begin{pmatrix}-12\\-26\end{pmatrix}=(1,\tfrac12)$, which lands on $\hat x$ in one step. This is possible because the quadratic model is exact; Week 11 returns to it.

![Contour plot of a long narrow tilted elliptical bowl with the start point at the origin, an arrow showing the downhill direction, and a star marking the minimiser with a dashed line from the start to the minimiser](../../assets/figures/w05/d3-least-squares.svg)

*Figure 5.6. The loss $g(x)=\lVert Ax-b\rVert^2$ of the three-point line fit. The solid arrow is $-\nabla g(x_0)$ at $x_0=(0,0)$, drawn at one twentieth of its length; the dashed line goes straight to the minimiser $\hat x=(1,\tfrac12)$, where the gradient is zero.*

### 6. Estimating the damage from a small change

At a minimum $\nabla f=0$, so a small change $\delta$ of the parameters changes the loss by about $\tfrac12\delta^\top H\delta$. If only one weight moves, by $\delta u$, with Hessian diagonal entry $h$, the change is $\tfrac12h\,\delta u^2$. Resource W05E2, section 2, gives $\Delta E\approx\tfrac12\sum_ih_{ii}\,\delta u_i^2$ under diagonal, extremal and quadratic approximations; the diagonal one keeps only the entries $h_{ii}$. **Example.** A weight with $h=9$ changes by $0.2$: $\Delta E\approx\tfrac12(9)(0.04)=0.18$. Dropping the off-diagonal entries is an approximation: with $H=\begin{pmatrix}4&1\\1&2\end{pmatrix}$ and $\delta=(0.1,-0.2)^\top$, the full form gives $\tfrac12\bigl(4(0.01)+2(1)(0.1)(-0.2)+2(0.04)\bigr)=0.04$, while the diagonal terms alone give $\tfrac12(0.04+0.08)=0.06$. The cross term $-0.02$ is the difference.

### 7. Check it by computer

```python
import numpy as np

A = np.array([[1., 1], [1, 2], [1, 3]]); b = np.array([1., 3, 2])
g = lambda x: np.sum((A @ x - b) ** 2)
grad = lambda x: 2 * A.T @ (A @ x - b)
H = 2 * A.T @ A
x0, d = np.zeros(2), np.array([1.0, 0.5])
num = np.array([(g(x0 + 1e-6 * e) - g(x0 - 1e-6 * e)) / 2e-6 for e in np.eye(2)])
print(num, grad(x0))                                   # both (-12, -26)
print(g(x0 + d), g(x0) + grad(x0) @ d + 0.5 * d @ H @ d)   # equal: the expansion is exact
xhat = np.linalg.solve(A.T @ A, A.T @ b)
print(xhat, grad(xhat))                                # (1, 0.5) and zero
print(x0 - np.linalg.solve(H, grad(x0)))               # one Newton step reaches xhat
```

## Today's work

<!-- plan:start -->
**Watch:** W05V6 (and W05V7 optionally). **Read:** W05R2, W05R3, and W05E2 (section 2). Practice: Problem Set 4 problems on the second derivative test.

**Task.** (a) For $f(x,y)=x^2+xy+y^2$ find $\nabla f$ and the Hessian $H$, and decide whether $(0,0)$ is a minimum using the eigenvalues of $H$ and the test $AC-B^2$. (b) Write the second-order Taylor expansion of $g(x)=\|Ax-b\|^2$ at a point $x_0$ and say why it is exact. (c) For $A=\begin{pmatrix}1&0\\1&1\\1&2\end{pmatrix}$ and $b=(6,0,0)^\top$ compute $\nabla g$ and the Hessian at $x_0=(0,0)^\top$, then $\nabla g$ at $x=(5,-3)^\top$. (d) If one weight with $h=4$ changes by $\delta u=0.05$, estimate the change in loss.

**Check.** (a) $\nabla f=(2x+y,\,x+2y)^\top$, $H=\begin{pmatrix}2&1\\1&2\end{pmatrix}$ with eigenvalues $3$ and $1$ (both positive); $AC-B^2=4-1=3>0$ with $A=2>0$, so it is a minimum. (b) $\nabla g=2A^\top(Ax-b)$ and the Hessian is $2A^\top A$, so $g(x_0+\delta)=g(x_0)+\nabla g^\top\delta+\tfrac12\delta^\top(2A^\top A)\delta$ exactly: a quadratic equals its second-order expansion. (c) At $(0,0)$: $\nabla g=-2A^\top b=(-12,0)^\top$ and $H=\begin{pmatrix}6&6\\6&10\end{pmatrix}$; at $(5,-3)$: $\nabla g=(0,0)^\top$, which is the least-squares solution from Week 3. (d) $\tfrac12\cdot4\cdot0.05^2=0.005$.

**Keep:** The formula $\nabla\|Ax-b\|^2=2A^\top(Ax-b)$ and the check that it vanishes at the normal equations.
<!-- plan:end -->


## Practice with solutions

Work each problem on paper before opening the solution.

**A1 (routine).** For $f(x,y)=x^2y+y^3$ find $\nabla f$ and $H$ at $(1,1)$. Estimate $f(1.1,0.9)$ to first order and to second order, and compare with the exact value.

<details markdown="1">
<summary>Solution</summary>

$\nabla f=(2xy,\;x^2+3y^2)=(2,4)$ and $H=\begin{pmatrix}2y&2x\\2x&6y\end{pmatrix}=\begin{pmatrix}2&2\\2&6\end{pmatrix}$ at $(1,1)$, with $f(1,1)=2$. With $\delta=(0.1,-0.1)$: first order $2+0.2-0.4=1.8$. The quadratic term is $\tfrac12\bigl(2(0.01)+2\cdot2(-0.01)+6(0.01)\bigr)=\tfrac12(0.04)=0.02$, so second order gives $1.82$. The exact value is $1.21(0.9)+0.729=1.818$. The second-order error is $0.002$.

</details>

**A2 (routine).** Find and classify the critical point of $f(x,y)=x^2-2xy+3y^2-4y$.

<details markdown="1">
<summary>Solution</summary>

$f_x=2x-2y=0$ gives $x=y$, and $f_y=-2x+6y-4=0$ then gives $4x=4$, so $(1,1)$. The Hessian is constant, $\begin{pmatrix}2&-2\\-2&6\end{pmatrix}$, with $AC-B^2=12-4=8>0$ and $A=2>0$: a minimum, with $f(1,1)=1-2+3-4=-2$. Because $f$ is a quadratic polynomial, its Hessian is constant and the expansion of Theorem 5.16 about $(1,1)$ is exact: $f(1+\delta_x,1+\delta_y)=-2+\tfrac12\delta^\top H\delta$, and the form is positive for $\delta\neq0$. So $(1,1)$ is the global minimum.

</details>

**B1 (standard).** Find and classify all critical points of $f(x,y)=2x^3-6xy+3y^2$.

<details markdown="1">
<summary>Solution</summary>

$f_x=6x^2-6y=0$ and $f_y=-6x+6y=0$. The second gives $y=x$; then $6x^2-6x=0$ so $x=0$ or $x=1$. The Hessian is $\begin{pmatrix}12x&-6\\-6&6\end{pmatrix}$. At $(0,0)$: $AC-B^2=0-36=-36<0$, a saddle. At $(1,1)$: $AC-B^2=72-36=36>0$ and $A=12>0$, a local minimum with $f(1,1)=2-6+3=-1$.

</details>

**C1 (stretch: dependent columns).** Let $A=\begin{pmatrix}1&2\\2&4\\3&6\end{pmatrix}$ and $b=(1,2,4)^\top$. Show that $\nabla g=0$ gives a whole line of solutions, find the eigenvalues of the Hessian, and find the minimum value of $g$.

<details markdown="1">
<summary>Solution</summary>

The second column is twice the first, so $A\delta=0$ for $\delta=(2,-1)^\top$. $A^\top A=\begin{pmatrix}14&28\\28&56\end{pmatrix}$ and $A^\top b=(17,34)^\top$. Both normal equations say $14x_1+28x_2=17$: one equation, a line of solutions, and $g$ is constant along it. The Hessian $2A^\top A=\begin{pmatrix}28&56\\56&112\end{pmatrix}$ has trace $140$ and determinant $0$, so its eigenvalues are $140$ and $0$; the zero belongs to the direction $(2,-1)$, along the valley. The minimum value is $\lVert b\rVert^2-\dfrac{(a\cdot b)^2}{a\cdot a}$ with $a=(1,2,3)^\top$: $21-\dfrac{289}{14}=\dfrac5{14}\approx0.357$, by Week 3's projection onto the single direction $a$.

</details>

**D1 (find the error).** A student classifies $(0,0)$ for $f(x,y)=x^2+3xy+y^2$: "$f_{xx}=2$ and $f_{yy}=2$, so $AC=4>0$, and $A>0$: a minimum." Find the error and give the correct classification.

<details markdown="1">
<summary>Solution</summary>

The student forgot $B^2$. Here $f_{xy}=3$, so $AC-B^2=4-9=-5<0$: a saddle. Check with two directions: along $(1,0)$, $f=x^2>0$; along $(1,-1)$, $f=x^2-3x^2+x^2=-x^2<0$. A point that is higher in one direction and lower in another is not a minimum.

</details>

**E1 (transfer: which weight to remove).** Three weights $w=(0.3,\,0.5,\,2)$ have diagonal Hessian entries $h=(10,\,2,\,0.5)$ at a minimum of the loss. Removing weight $i$ means $\delta u_i=-w_i$. Estimate the loss increase for each and say which weight is cheapest to remove. Is it the one of smallest magnitude?

<details markdown="1">
<summary>Solution</summary>

$\tfrac12h_iw_i^2$ gives $\tfrac12(10)(0.09)=0.45$, $\tfrac12(2)(0.25)=0.25$ and $\tfrac12(0.5)(4)=1.0$. The second weight is cheapest to remove, with estimated cost $0.25$. It is not the smallest in magnitude: the first weight, $0.3$, is smaller but sits in a steep direction of the loss ($h=10$), so removing it costs more.

</details>

## Common mistakes

- **Forgetting the factor $\tfrac12$.** The quadratic term is $\tfrac12\delta^\top H\delta$. A sign that this happened: the second-order estimate overshoots by about the size of the correction. Test with a function whose exact change you know.
- **Missing the cross term.** $\delta^\top H\delta$ includes $2f_{xy}\delta_x\delta_y$. Dropping it treats $H$ as diagonal.
- **Using $AC$ instead of $AC-B^2$.** Check a function like $x^2+3xy+y^2$ along two directions; if the signs differ, it is a saddle whatever $AC$ says.
- **Applying the test at a point where $\nabla f\neq0$.** The classification is for critical points only.
- **Dropping the transpose in the least-squares gradient.** $\nabla g$ lives in $\mathbb{R}^n$, so $2(Ax-b)$, which lives in $\mathbb{R}^m$, cannot be right unless $A^\top$ is applied. Check shapes.

## Why it matters

The loss of a model near a good solution is, to second order, a bowl whose shape is the Hessian: steep directions punish a small change of a weight, flat directions barely notice it (Train). The estimate $\tfrac12h\,\delta u^2$ turns this into a cheap way to rank weights for pruning or to bound the damage from rounding a weight to a coarser grid (Inf). The least-squares loss shows the whole picture in the simplest case, where the Hessian $2A^\top A$ is known exactly and one Newton step solves the problem. Week 11 uses the same Hessian to explain why gradient descent is slow on long narrow bowls.

## Self-test

1. Find the Hessian of $f=x^2y$ at $(1,2)$.
2. At a critical point $H$ has eigenvalues $5$ and $-1$. What kind of point is it?
3. For $g=\lVert Ax-b\rVert^2$ with $A$ of size $5\times3$, what are the shapes of $\nabla g$ and of the Hessian?
4. At a critical point $f_{xx}=3$, $f_{yy}=2$ and $f_{xy}=2$. Classify it.
5. Why is the second-order expansion of $\lVert Ax-b\rVert^2$ exact?

<details markdown="1">
<summary>Answers</summary>

1. $H=\begin{pmatrix}2y&2x\\2x&0\end{pmatrix}=\begin{pmatrix}4&2\\2&0\end{pmatrix}$.
2. A saddle: the eigenvalues have opposite signs.
3. $\nabla g$ is a vector in $\mathbb{R}^3$; the Hessian $2A^\top A$ is $3\times3$.
4. $AC-B^2=6-4=2>0$ and $A=3>0$: a local minimum.
5. $g$ is a quadratic polynomial in the entries of $x$, so its third and higher derivatives are zero and no remainder is left.

</details>

## Teacher's notes

<details markdown="1">
<summary>Teacher's notes</summary>

**Emphasise.** The Hessian is a one-variable idea in disguise: restrict to a line and you get $\varphi''=\delta^\top H\delta$. Write the derivation of section 3 on the board; students who see it do not need to memorise the formula. Then show that the least-squares gradient and Hessian drop out of one line of algebra, because $\lVert r+A\delta\rVert^2$ is expanded as a dot product. The second-derivative test is Theorem 5.16 plus Proposition 5.19: at a critical point $f(a+\delta)-f(a)=\tfrac12\delta^\top H(a+\tau\delta)\delta$, and positive eigenvalues keep this positive near $a$.

**Board plan (about 30 minutes of the Open and Read blocks).** Draw the three shapes of Figure 5.5 and write the sign pattern of the eigenvalues beside each. Then the expansion of $g(x+\delta)$ line by line, with the three terms labelled "value", "gradient", "Hessian". End by checking $\nabla g(\hat x)=0$ with the normal equations from Week 3.

**Ask.** "If the Hessian at a critical point has a zero eigenvalue, what do you know?" (Nothing yet.) "Why does a quadratic need no remainder?" "Which weight would you rather perturb, one with $h=0.1$ or $h=10$?"

**Spot the misconception.** Students who use $AC$ without $B^2$ pass the routine examples and fail the saddle with a large cross term; give them $x^2+3xy+y^2$ early. Students who write $\nabla g=2(Ax-b)$ have not tracked shapes; ask for the shape of each side. The Task expects both the eigenvalue method and the $AC-B^2$ test for part (a); check that they agree.

**If time is short.** State Theorem 5.20 and Corollary 5.21 without their proofs, and cut the inconclusive case and the diagonal-versus-full comparison. Keep the proof of Proposition 5.22: it is one line of algebra and the Task depends on it. Do A2, B1, D1 and the least-squares worked example in class; set C1 and E1 for later. W05V7 is optional and heavy.

</details>

## Go further

- Prove the converse direction of Theorem 5.20(i): if $f$ is $C^2$ and $a$ is a local minimum, then $H(a)$ is positive semidefinite. (Use $\varphi(t)=f(a+tq)$ for a unit vector $q$ and the Lagrange form of Theorem 5.16.)
- For a general symmetric $M$ and $f(x)=\tfrac12x^\top Mx-c^\top x$, expand $f(x+\delta)$ as in section 5 and read off the gradient $Mx-c$ and the Hessian $M$. Where is the minimum when $M$ is positive definite?
- Explain, with the picture in Figure 5.6, why steepest descent can zigzag on a long narrow bowl. Week 11 measures the effect.
