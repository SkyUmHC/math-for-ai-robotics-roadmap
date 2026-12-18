# Day 5: Rotary Embeddings and Pose Chains

<!-- plan:start -->
**Watch:** W16V7 (optional; W16V8 for the link to Week 5's chain rule). **Read:** W16E1. Practice: MR practice exercises 3.1, 3.8, and 3.13 if not already done.

**Task.** (a) Rotary embeddings rotate a query $q$ at position $m$ by $R(m\theta)$ and a key $k$ at position $n$ by $R(n\theta)$. Show that $(R(m\theta)q)\cdot(R(n\theta)k)=q^\top R((n-m)\theta)k$. (b) With $\theta=30^\circ$, $q=(1,0)^\top$, $k=(1,1)^\top$, evaluate the dot product for $(m,n)=(3,1)$, $(5,3)$, $(2,2)$, and $(4,0)$. (c) A two-link planar arm has links of length $1$. Joint $1$ rotates by $90^\circ$ and joint $2$ by $-90^\circ$. Using homogeneous transforms $T_i=\mathrm{Rot}(\phi_i)\cdot\mathrm{Trans}(1,0)$, find the hand position $T_1T_2(0,0,1)^\top$.

**Check.** (a) $(R(m\theta)q)^\top R(n\theta)k=q^\top R(m\theta)^\top R(n\theta)k=q^\top R((n-m)\theta)k$. (b) $(3,1)$ and $(5,3)$ both have $n-m=-2$ and give $1.366$; $(2,2)$ gives $1.000$; $(4,0)$ gives $0.366$. (c) $T_2$ sends the origin to $(1,0)$; $T_1$ rotates this by $90^\circ$ to $(0,1)$ and translates by $(1,0)$, so the hand is at $(1,1)$.

**Keep:** The identity in (a) and the pose-chain order "last link first".
<!-- plan:end -->
