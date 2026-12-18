# Day 2: Taylor Series for $e^x$, $\sin x$, $\cos x$

<!-- plan:start -->
**Watch:** W04V3 (clips 1-3) and W04V4 (clips 1 and 3); W04V9 optional. **Read:** the session 98 worked example "Proving that the Taylor Series of a Function is Equal to the Function". Practice: the session 98 problem and solution PDFs.

**Task.** (a) Write the Taylor series of $e^x$, $\sin x$, and $\cos x$ about $0$ through the terms of degree $5$. (b) Use three terms of the sine series to estimate $\sin0.5$ and compare with $0.4794255$. (c) Replace $x$ by $ix$ in the series for $e^x$ and group the real and imaginary parts; which series do you get? (d) Differentiate the sine series term by term and say what you obtain.

**Check.** (a) $e^x=1+x+\tfrac{x^2}2+\tfrac{x^3}6+\tfrac{x^4}{24}+\tfrac{x^5}{120}$; $\sin x=x-\tfrac{x^3}6+\tfrac{x^5}{120}$; $\cos x=1-\tfrac{x^2}2+\tfrac{x^4}{24}$. (b) $0.5-0.020833+0.000260=0.479427$, within $2\times10^{-6}$ of the true value. (c) Powers of $i$ cycle through $1,i,-1,-i$, so the real part is the cosine series and the imaginary part is the sine series: $e^{ix}=\cos x+i\sin x$. (d) $1-\tfrac{x^2}2+\tfrac{x^4}{24}-\cdots$, the cosine series.

**Keep:** The three series and the line "$e^{ix}$ splits into cosine and $i$ times sine", which Week 1 used without proof.
<!-- plan:end -->
