# Day 3: Gram-Schmidt and the QR Factorisation

<!-- plan:start -->
**Watch:** W03V5 and W03V6. **Read:** W03R3. Practice: 18.06SC session 2.4 problems and solutions.

**Task.** Let $a_1=(1,1,0)^\top$ and $a_2=(1,0,1)^\top$. (a) Apply Gram-Schmidt to get orthonormal $q_1$, $q_2$. (b) Find the upper-triangular $R$ with $A=QR$. (c) Check $q_1\cdot q_2=0$.

**Check.** (a) $q_1=\frac1{\sqrt2}(1,1,0)^\top$. Subtracting $(q_1\cdot a_2)q_1=\frac12(1,1,0)^\top$ from $a_2$ leaves $(\tfrac12,-\tfrac12,1)^\top$ of length $\sqrt{1.5}$, so $q_2=\frac{1}{\sqrt{1.5}}(\tfrac12,-\tfrac12,1)^\top$. (b) $R=\begin{pmatrix}\sqrt2&\frac1{\sqrt2}\\0&\sqrt{1.5}\end{pmatrix}\approx\begin{pmatrix}1.414&0.707\\0&1.225\end{pmatrix}$. (c) $\tfrac12-\tfrac12+0=0$ up to the common factor.

**Keep:** The recipe "subtract the projection onto earlier $q$'s, then normalise" and the shape of $R$.
<!-- plan:end -->
