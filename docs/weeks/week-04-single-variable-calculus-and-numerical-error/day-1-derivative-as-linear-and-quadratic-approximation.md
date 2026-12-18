# Day 1: Derivative as Linear and Quadratic Approximation

<!-- plan:start -->
**Watch:** W04V1 (clips 1-4) and W04V2 (clips 1-2). **Read:** W04R1 (section 2.1) and W04E1. Practice: the worked examples attached to sessions 23 and 25.

**Task.** (a) Use $f(x)=\sqrt x$ at $x=4$ to estimate $\sqrt{4.1}$ by the linear approximation and find the error against $\sqrt{4.1}=2.024846$. (b) Add the quadratic term using $f''(x)=-\tfrac14x^{-3/2}$ and find the new error. (c) For $e^x$ at $0$, write the linear and quadratic approximations and use them for $e^{0.1}$. (d) Explain in one sentence why a sigmoid with a nearly flat graph gives a gradient close to zero.

**Check.** (a) $f'(4)=\tfrac14$, so $\sqrt{4.1}\approx2+0.1/4=2.025$, error $1.5\times10^{-4}$. (b) $f''(4)=-\tfrac1{32}$, so the correction is $\tfrac12\cdot(-\tfrac1{32})(0.1)^2=-1.5625\times10^{-4}$ and the estimate is $2.02484375$, which differs from the true value by about $1.9\times10^{-6}$. (c) $1+x$ gives $1.1$ and $1+x+\tfrac{x^2}2$ gives $1.105$; the true value is $1.105171$. (d) The derivative is the slope of the linear approximation; a flat curve has slope near zero.

**Keep:** The pattern "value plus slope times step plus half curvature times step squared" and the two error sizes.
<!-- plan:end -->
