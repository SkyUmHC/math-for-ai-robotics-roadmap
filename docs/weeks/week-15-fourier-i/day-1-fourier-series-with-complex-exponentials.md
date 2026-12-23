# Day 1: Fourier Series with Complex Exponentials

<!-- plan:start -->
**Watch:** W15V1. **Read:** W15R1 (sections 1.6-1.8). Practice: EE261 Problem Set 1, problem 1.

**Task.** Use period $1$ and the coefficients $c_k=\int_0^1f(t)e^{-2\pi ikt}dt$. (a) For $f(t)=\cos2\pi t+\tfrac12\sin4\pi t$ write $f$ with complex exponentials and read off $c_0$, $c_{\pm1}$, $c_{\pm2}$. (b) For $f(t)=t$ on $[0,1)$ find $c_0$ and $c_k$ for $k\ne0$. (c) What symmetry do the coefficients of a real function satisfy?

**Check.** (a) $\cos2\pi t=\tfrac12(e^{2\pi it}+e^{-2\pi it})$ and $\tfrac12\sin4\pi t=\tfrac1{4i}(e^{4\pi it}-e^{-4\pi it})$, so $c_0=0$, $c_1=c_{-1}=\tfrac12$, $c_2=-\tfrac i4$, $c_{-2}=\tfrac i4$. (b) $c_0=\tfrac12$ and integrating by parts gives $c_k=\frac{i}{2\pi k}$ for $k\ne0$ (for example $c_1\approx0.159i$). (c) $c_{-k}=\overline{c_k}$.

**Keep:** The coefficient formula, the pair $\cos\leftrightarrow\tfrac12(e^{i}+e^{-i})$, and the conjugate symmetry.
<!-- plan:end -->
