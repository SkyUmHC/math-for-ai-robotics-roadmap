# Day 4: Backpropagation Through a Linear Layer

<!-- plan:start -->
**Watch:** W06V5 (first about 60 minutes). **Read:** W06R4. Practice: check against 18.S096 Problem Set 2's finite-difference gradient test.

**Task.** Let $X=\begin{pmatrix}1&0\\1&1\\1&2\end{pmatrix}$, $y=(6,0,0)^\top$, $w=(1,1)^\top$ and $L=\|Xw-y\|^2$. (a) Find the residual $r=Xw-y$ and the gradient $2X^\top r$. (b) For a layer $Y=XW$ with $X\in\mathbb R^{n\times d}$ and $W\in\mathbb R^{d\times m}$, state $\partial L/\partial X$ and $\partial L/\partial W$ and give their shapes for $n=4$, $d=3$, $m=2$. (c) Explain in one sentence why (a) is the same formula as Week 5's $\nabla\|Ax-b\|^2$.

**Check.** (a) $r=(-5,2,3)^\top$ and $2X^\top r=(0,16)^\top$ (a finite-difference check agrees). (b) $\partial L/\partial X=(\partial L/\partial Y)W^\top$ with shape $4\times3$, and $\partial L/\partial W=X^\top(\partial L/\partial Y)$ with shape $3\times2$. (c) A linear layer with squared loss is least squares with $A=X$, $b=y$.

**Keep:** The two formulas in (b) with their shapes.
<!-- plan:end -->
