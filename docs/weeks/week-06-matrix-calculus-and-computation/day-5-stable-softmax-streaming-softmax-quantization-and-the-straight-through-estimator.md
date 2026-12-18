# Day 5: Stable Softmax, Streaming Softmax, Quantization, and the Straight-Through Estimator

<!-- plan:start -->
**Watch:** none required (optional W06V8, short portion). **Read:** W06R5, W06R6, W06R7 (sections 2.1 and 3), W06R8 (section 4). Practice: round-trip check of the quantizer below.

**Task.** (a) The vector $x=(1000,1001,1002)$ overflows in $e^{x_i}$. Shift by the maximum, compute the softmax, and compute $\mathrm{lse}(x)=\max x+\ln\sum e^{x_i-\max x}$. (b) Process the stream $x=(1,2,3)$ with a running maximum $m$ and sum $d$ ($m_0=-\infty$, $d_0=0$; update $d\leftarrow d\,e^{m_{\text{old}}-m_{\text{new}}}+e^{x-m_{\text{new}}}$) and compare with the direct $\sum e^{x_i-3}$. (c) Quantize with $S=0.05$ and $Z=10$ using $q=\mathrm{round}(r/S)+Z$ and $\hat r=S(q-Z)$ for $r=0.73$, $-0.4$, and $1.234$, and compare each error with $S/2$. (d) For $y=S\,\mathrm{round}(w/S)$ and $L=(y-1)^2$ at $w=0.73$, the true gradient $\partial y/\partial w$ is $0$ almost everywhere. Take one step with the straight-through estimator (treat $\partial y/\partial w=1$) and learning rate $0.1$.

**Check.** (a) The shifted vector is $(-2,-1,0)$, so the softmax is $(0.0900,\,0.2447,\,0.6652)$ and $\mathrm{lse}=1002+\ln(e^{-2}+e^{-1}+1)=1002.4076$. (b) The state evolves $m=1,d=1$; then $m=2$, $d=e^{-1}+1=1.3679$; then $m=3$, $d=1.3679\,e^{-1}+1=1.5032$, equal to $e^{-2}+e^{-1}+1=1.5032$. (c) $r=0.73\to q=25$, $\hat r=0.75$, error $0.02$; $r=-0.4\to q=2$, $\hat r=-0.4$, error $0$; $r=1.234\to q=35$, $\hat r=1.25$, error $0.016$; all are at most $S/2=0.025$. (d) $y=0.75$, $\partial L/\partial y=2(0.75-1)=-0.5$, so the straight-through gradient is $-0.5$ and the new weight is $0.73+0.05=0.78$, which quantizes to $y=0.80$.

**Keep:** The shift-by-maximum rule, the running-sum update, the bound error $\le S/2$, and the sentence "the straight-through estimator is a biased but useful gradient".
<!-- plan:end -->
