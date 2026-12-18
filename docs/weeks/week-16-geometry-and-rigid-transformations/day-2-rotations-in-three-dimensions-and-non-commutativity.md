# Day 2: Rotations in Three Dimensions and Non-Commutativity

<!-- plan:start -->
**Watch:** W16V5 (three UCSD videos; stop at 60 minutes). **Read:** W16R1 (section 3.2.1, pp. 68-74). Practice: MR practice exercise 3.8.

**Task.** Let $R_x(\theta)=\begin{pmatrix}1&0&0\\0&\cos\theta&-\sin\theta\\0&\sin\theta&\cos\theta\end{pmatrix}$ and $R_z(\theta)=\begin{pmatrix}\cos\theta&-\sin\theta&0\\\sin\theta&\cos\theta&0\\0&0&1\end{pmatrix}$. (a) Apply $R_x(90^\circ)R_z(90^\circ)$ and then $R_z(90^\circ)R_x(90^\circ)$ to $e_1=(1,0,0)^\top$. (b) What do the two results say about the order of rotations? (c) Compute $\det R_x(\theta)$ and say what property of a rotation it expresses.

**Check.** (a) $R_x(90^\circ)R_z(90^\circ)e_1=(0,0,1)^\top$, because $R_z$ first sends $e_1$ to $e_2$ and then $R_x$ sends $e_2$ to $e_3$. The other order gives $(0,1,0)^\top$: $R_x$ leaves $e_1$ fixed, then $R_z$ sends it to $e_2$. (b) The results differ, so three-dimensional rotations do not commute; the order of the factors matters. (c) $\det R_x(\theta)=\cos^2\theta+\sin^2\theta=1$, which says a rotation preserves orientation (no reflection).

**Keep:** The statement that matrix products are applied right to left and the example of non-commutativity.
<!-- plan:end -->
