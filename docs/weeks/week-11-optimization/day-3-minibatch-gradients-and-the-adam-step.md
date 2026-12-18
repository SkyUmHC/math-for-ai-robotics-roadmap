# Day 3: Minibatch Gradients and the Adam Step

<!-- plan:start -->
**Watch:** W11V3. **Read:** W11R5, "Per-parameter adaptive learning rate methods"; optionally W11R6, Algorithm 1.

**Task.** (a) For prediction $wx$ and sample loss $\frac12(wx-y)^2$ with data $(x,y)=(1,1)$ and $(2,0)$, current $w=1$, and step size $0.1$, compute both sample gradients, the full mean-gradient update, and the update from sample 2 alone. Find the expectation and variance of the gradient when one sample is chosen uniformly. (b) Take the first Adam step on the full gradient with $\beta_1=0.9$, $\beta_2=0.999$, learning rate $0.1$, and $\varepsilon$ negligible. Find $m$, $v$, their bias-corrected values, and the step. Then repeat with all gradients multiplied by $10$.

**Check.** (a) Sample gradients $0$ and $4$; full mean gradient $2$ gives $w=0.8$; sample 2 alone gives $w=0.6$. The expectation of the one-sample gradient is $2$ (the full gradient) and its variance is $4$. (b) Full gradient $g=2$: $m=0.2$, $v=0.004$, corrected $\hat m=2$, $\hat v=4$, step $0.1\cdot2/\sqrt4=0.1$. Multiplying the gradients by $10$ leaves the step unchanged at $0.1$.

**Keep:** The sample gradients, the unbiasedness statement, and why the first Adam step does not depend on gradient scale.
<!-- plan:end -->
