# Day 3: Homogeneous Transformation Matrices

<!-- plan:start -->
**Watch:** W16V2 and W16V6. **Read:** W16R1 (section 3.3.1, pp. 87-95). Practice: MR practice exercise 3.13.

**Task.** In the plane, let $T=\begin{pmatrix}0&-1&2\\1&0&1\\0&0&1\end{pmatrix}$, which rotates by $90^\circ$ and then translates by $(2,1)$. (a) Apply $T$ to the point $(1,0)$ written as $(1,0,1)^\top$. (b) Find $T^{-1}$ in the form $\begin{pmatrix}R^\top&-R^\top p\\0&1\end{pmatrix}$ and check that $T^{-1}$ sends the result of (a) back. (c) Let $T_2$ translate by $(3,0)$. Compare $T\,T_2$ and $T_2\,T$ applied to the origin $(0,0,1)^\top$.

**Check.** (a) $R(1,0)+p=(0,1)+(2,1)=(2,2)$. (b) $T^{-1}=\begin{pmatrix}0&1&-1\\-1&0&2\\0&0&1\end{pmatrix}$ and $T^{-1}(2,2,1)^\top=(1,0,1)^\top$. (c) $T\,T_2(0,0,1)^\top=(2,4,1)^\top$ (translate then rotate and shift), while $T_2\,T(0,0,1)^\top=(5,1,1)^\top$; the order changes the result.

**Keep:** The block form $\begin{pmatrix}R&p\\0&1\end{pmatrix}$ and its inverse.
<!-- plan:end -->
