# Day 4: Numerical Integration

<!-- plan:start -->
**Watch:** W04V6 (clips 2-4) and W04V7 (clips 1-2). **Read:** W04R4 (section 6.2). Practice: the worked examples attached to sessions 63 and 64.

**Task.** (a) Estimate $\int_0^1x^2\,dx=\tfrac13$ by the trapezoid rule with $n=2$ and $n=4$ and find the errors. (b) What does the error ratio tell you about how the error depends on the step $h$? (c) Apply Simpson's rule with $n=2$ to the same integral. (d) Estimate $\ln2=\int_1^2\frac{dx}x$ by the trapezoid and Simpson rules with $n=2$ and give the errors.

**Check.** (a) $T_2=0.375$ (error $0.0417=\tfrac1{24}$) and $T_4=0.34375$ (error $0.0104=\tfrac1{96}$). (b) Halving $h$ divides the error by $4$, so the trapezoid error behaves like $h^2$. (c) $\tfrac{0.5}{3}(0+4\cdot0.25+1)=\tfrac13$, exact for a quadratic. (d) Trapezoid $0.7083$ (error $0.0152$); Simpson $0.6944$ (error $0.0013$); $\ln2=0.6931$.

**Keep:** The error-ratio argument "error $\propto h^p$" and which rule has $p=2$ and which $p=4$.
<!-- plan:end -->
