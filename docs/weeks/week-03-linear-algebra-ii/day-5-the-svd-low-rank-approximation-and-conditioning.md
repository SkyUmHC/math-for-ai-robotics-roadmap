# Day 5: The SVD, Low-Rank Approximation, and Conditioning

<!-- plan:start -->
**Watch:** W03V9 and W03V10. **Read:** W03R5. Practice: 18.06SC session 3.5 problems and solutions.

**Task.** Let $S=\begin{pmatrix}3&0\\4&5\end{pmatrix}$. (a) Compute $S^\top S$ and its eigenvalues, then the singular values of $S$. (b) State the Eckart-Young error for the best rank-$1$ approximation of $S$ in the spectral norm. (c) Find the condition number $\sigma_1/\sigma_2$. (d) A problem has condition number $10^4$. About how many bits of accuracy can it lose?

**Check.** (a) $S^\top S=\begin{pmatrix}25&20\\20&25\end{pmatrix}$ has eigenvalues $45$ and $5$, so $\sigma_1=\sqrt{45}\approx6.708$ and $\sigma_2=\sqrt5\approx2.236$. (b) The error equals the dropped singular value, $\sigma_2=\sqrt5\approx2.236$. (c) $\sqrt{45}/\sqrt5=3$. (d) About $\log_2 10^4\approx13.3$ bits.

**Keep:** The singular values from the eigenvalues of $S^\top S$ and the statement of Eckart-Young.
<!-- plan:end -->
