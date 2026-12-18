# Day 3: The Policy-Gradient Identity

<!-- plan:start -->
**Watch:** W13V4, Lecture 5 Parts 1 and 2 (27:19). **Read:** W13R4 ("Deriving the Simplest Policy Gradient", "The Log-Derivative Trick") and W13R3 (slides 16-21).

**Task.** A policy chooses action $1$ with probability $\sigma(\theta)=\frac{1}{1+e^{-\theta}}$ and action $0$ otherwise. Rewards are $r(1)=1$ and $r(0)=0$, so $J(\theta)=\mathbb E[r]=\sigma(\theta)$. (a) Show that $\nabla_\theta\pi=\pi\nabla_\theta\ln\pi$. (b) Compute $\nabla_\theta\ln\pi(1)$ and $\nabla_\theta\ln\pi(0)$. (c) At $\theta=0$ compute $\nabla J$ directly and as $\mathbb E[r\nabla\ln\pi]$. (d) Find the variance of the one-sample estimator $r\nabla\ln\pi$ at $\theta=0$.

**Check.** (a) Divide and multiply by $\pi$. (b) $\nabla\ln\pi(1)=1-\sigma$ and $\nabla\ln\pi(0)=-\sigma$. (c) $\nabla J=\sigma(1-\sigma)=\frac14$, and $\mathbb E[r\nabla\ln\pi]=\frac12\cdot1\cdot\frac12=\frac14$. (d) The estimator takes the values $0.5$ and $0$ with probability $\frac12$ each, so its variance is $\frac1{16}$.

**Keep:** The log-derivative step and the matching direct and expected computation.
<!-- plan:end -->
