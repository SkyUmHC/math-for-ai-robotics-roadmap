# Day 1: Vector Derivatives and the Jacobian

<!-- plan:start -->
**Watch:** W06V1 and W06V2. **Read:** W06R1 (sections 1.1-1.3). Practice: 18.S096 Problem Set 1, Problem 2.

**Task.** (a) State $\nabla(a^\top x)$ and the Jacobian of $x\mapsto Ax$. (b) For $A=\begin{pmatrix}1&2\\0&3\end{pmatrix}$ find $\nabla(x^\top Ax)$ at $x=(1,1)^\top$ and check it by finite differences. (c) For $g(x)=(x_1x_2,\;x_1+x_2^2)^\top$ find the Jacobian at $(1,2)^\top$. (d) State the shape of the Jacobian of a map from $\mathbb R^n$ to $\mathbb R^m$.

**Check.** (a) $a$ and $A$. (b) $(A+A^\top)x=\begin{pmatrix}2&2\\2&6\end{pmatrix}\begin{pmatrix}1\\1\end{pmatrix}=(4,8)^\top$; central differences with step $10^{-6}$ give the same values. (c) $J=\begin{pmatrix}x_2&x_1\\1&2x_2\end{pmatrix}=\begin{pmatrix}2&1\\1&4\end{pmatrix}$. (d) $m\times n$.

**Keep:** The rules in (a) and (b) and the convention "gradient is a column; Jacobian is $m\times n$".
<!-- plan:end -->
