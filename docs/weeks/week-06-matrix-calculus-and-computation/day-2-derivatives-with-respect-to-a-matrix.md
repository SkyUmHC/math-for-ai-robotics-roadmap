# Day 2: Derivatives with Respect to a Matrix

<!-- plan:start -->
**Watch:** W06V3. **Read:** W06R2. Practice: 18.S096 Problem Set 1, Problem 2 (remaining parts).

**Task.** (a) State the Frobenius inner product $\langle A,B\rangle$ and use it to explain why the gradient with respect to a matrix $W$ has the shape of $W$. (b) For $f(W)=\|Wx-y\|^2$ the gradient is $2(Wx-y)x^\top$. Evaluate it for $W=I$, $x=(1,2)^\top$, $y=0$. (c) Find $\nabla_W\|W\|_F^2$. (d) Check (b) numerically by finite differences, or write the numbers you would check.

**Check.** (a) $\langle A,B\rangle=\mathrm{tr}(A^\top B)=\sum_{ij}A_{ij}B_{ij}$; the first-order change in $f$ is $\langle\nabla f,\delta W\rangle$, which needs $\nabla f$ to be shaped like $W$. (b) $Wx-y=(1,2)^\top$, so the gradient is $2\begin{pmatrix}1\\2\end{pmatrix}(1\ \ 2)=\begin{pmatrix}2&4\\4&8\end{pmatrix}$. (c) $2W$. (d) A finite-difference estimate of each entry gives the same four numbers.

**Keep:** The inner product $\mathrm{tr}(A^\top B)$ and the shape rule.
<!-- plan:end -->
