# Day 1: Markov Chains and Transition Matrices

<!-- plan:start -->
**Watch:** W12V1. **Read:** W12R1, section 11.1.

**Task.** Use row distributions and a row-stochastic matrix: rows are current states, columns are next states. (a) For $P=\begin{bmatrix}0.8&0.2\\0.3&0.7\end{bmatrix}$ and $\pi_0=(1,0)$, compute $\pi_1=\pi_0P$ and $\pi_2=\pi_1P$ and verify each sums to one. (b) Compute $P^2$ and check that $\pi_0P^2=\pi_2$. (c) Read the two states as "token A" and "token B" and say in words what $P^2_{12}$ means.

**Check.** (a) $\pi_1=(0.8,0.2)$, $\pi_2=(0.7,0.3)$. (b) $P^2=\begin{bmatrix}0.70&0.30\\0.45&0.55\end{bmatrix}$ and its first row is $\pi_2$. (c) $P^2_{12}=0.30$ is the probability of being at B two steps after being at A.

**Keep:** Two distributions with normalisation checks and $P^2$.
<!-- plan:end -->
