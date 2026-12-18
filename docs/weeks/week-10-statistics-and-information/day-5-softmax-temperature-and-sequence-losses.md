# Day 5: Softmax, Temperature, and Sequence Losses

<!-- plan:start -->
**Watch:** W10V6. **Read:** W10R6 (section 6.2.2.3); optional W10R7 (section 2) and W10R8 (sections 3.3 and 3.7).

**Task.** (a) For logits $z=(2,0,-1)$ compute the softmax at temperature $T=1$ and $T=2$ and describe what happens as $T\to0$ and $T\to\infty$. (b) Observed-token probabilities are $(\frac12,\frac14,\frac12)$. Find the summed and mean negative log-likelihood, the masked mean for mask $(0,1,1)$, and the perplexity (the exponential of the mean). (c) A teacher gives $p=(0.7,0.2,0.1)$ and a student $q=(0.5,0.3,0.2)$. Compute $D_{\mathrm{KL}}(p\Vert q)$.

**Check.** (a) $T=1$: $(0.8438,0.1142,0.0420)$. $T=2$: $(0.6285,0.2312,0.1402)$. Lower $T$ sharpens toward argmax; higher $T$ flattens toward uniform. (b) Sum $=4\ln2\approx2.7726$, mean $\approx0.9242$, masked mean $=\frac32\ln2\approx1.0397$, perplexity $=16^{1/3}\approx2.520$. (c) $\approx0.0851$ nats.

**Keep:** The two softmax vectors, the three loss values, the perplexity, and which token positions supply gradients under the mask.
<!-- plan:end -->
