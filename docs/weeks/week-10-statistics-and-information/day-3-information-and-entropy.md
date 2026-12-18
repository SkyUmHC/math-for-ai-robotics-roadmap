# Day 3: Information and Entropy

<!-- plan:start -->
**Watch:** W10V3 (up to 60 minutes), with W10V4 as a fallback or second view. **Read:** W10R3, sections 2.4-2.7, then two of exercises 2.8-2.9 with the solutions in 2.10.

**Task.** (a) Find the entropy of $p=(\frac12,\frac14,\frac14)$ in bits and in nats. (b) Compare with the largest possible entropy for three outcomes, and say which distribution reaches it. (c) An expert-load vector is $(0.7,0.1,0.1,0.1)$. Find its entropy in nats and compare with the uniform load on four experts.

**Check.** (a) $1.5$ bits, which is $1.5\ln2\approx1.0397$ nats. (b) $\log_2 3\approx1.585$ bits, reached by the uniform distribution. (c) $H\approx0.9404$ nats against $\ln4\approx1.3863$ for uniform: the skewed load has lower entropy.

**Keep:** Both entropies in bits and nats, and one sentence on what low entropy of a load vector means.
<!-- plan:end -->
