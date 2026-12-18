# Day 4: Cross-Entropy and KL Divergence

<!-- plan:start -->
**Watch:** W10V5. **Read:** W10R4 (section 3.13), then W10R5 (sections 5.5 and 5.5.1).

**Task.** (a) For $p=(\frac12,\frac12)$ and $q=(\frac34,\frac14)$ calculate $H(p)$, $H(p,q)$, and $D_{\mathrm{KL}}(p\Vert q)$ in nats and verify $H(p,q)=H(p)+D_{\mathrm{KL}}(p\Vert q)$. Keep the direction $p\Vert q$ explicit. (b) The data $1,0,1,1$ have empirical distribution $(\frac14,\frac34)$ on $\{0,1\}$. For the model $q_\theta=(1-\theta,\theta)$ write the cross-entropy and minimise it over $\theta$. Compare with Day 1.

**Check.** (a) $H(p)=\ln2\approx0.6931$, $H(p,q)\approx0.8370$, $D_{\mathrm{KL}}=\frac12\ln\frac43\approx0.1438$. (b) $-\big(\tfrac14\ln(1-\theta)+\tfrac34\ln\theta\big)$ is minimised at $\theta=\frac34$, the Day 1 MLE.

**Keep:** The three quantities and the identity, and the statement that minimising cross-entropy against the data distribution is maximum likelihood.
<!-- plan:end -->
