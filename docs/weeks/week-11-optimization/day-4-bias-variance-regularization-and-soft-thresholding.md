# Day 4: Bias-Variance, Regularization, and Soft-Thresholding

<!-- plan:start -->
**Watch:** W11V4 (up to 60 minutes). **Read:** W11R3, then the "Example: ISTA" slides of W11R4.

**Task.** (a) An estimator $\bar x$ has mean $\mu=2$ and variance $\sigma^2/n=1$. Compare $\bar x$ with the shrunk estimator $c\bar x$ by computing bias, variance, and mean squared error for $c=1$ and $c=\frac45$. (b) Minimise $\frac12(w-2)^2+\frac{\lambda}{2}w^2$ for general $\lambda$ and for $\lambda=\frac32$. (c) Minimise $\frac12(w-z)^2+\lambda|w|$ by soft-thresholding for $\lambda=\frac32$ and $z=2$ and $z=1$, and compare with the $\ell_2$ answers. (d) State which prior gives $\ell_2$ and which gives $\ell_1$, and write the penalty each produces.

**Check.** (a) $c=1$: bias $0$, variance $1$, MSE $1$. $c=\frac45$: bias $-0.4$, variance $0.64$, MSE $0.16+0.64=0.80$. Shrinkage lowers the MSE here. (b) $w^*=\frac{2}{1+\lambda}$, which is $0.8$ for $\lambda=\frac32$. (c) $z=2$: soft-threshold $=0.5$, $\ell_2$ gives $0.8$. $z=1$: soft-threshold $=0$, $\ell_2$ gives $0.4$. The $\ell_1$ penalty produces an exact zero. (d) A Gaussian prior gives $\frac{1}{2\sigma^2}w^2$ ($\ell_2$); a Laplace prior gives a multiple of $|w|$ ($\ell_1$).

**Keep:** The MSE comparison, both minimisers, and one sentence on why $\ell_1$ gives zeros and $\ell_2$ does not.
<!-- plan:end -->
