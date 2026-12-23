# Day 1: The Fourier Transform and Parseval

<!-- plan:start -->
**Watch:** W17V1. **Read:** W17R1 (section 2.1). Practice: EE261 Problem Set 3, first problems.

**Task.** Use $F(f)=\int_{-\infty}^{\infty}x(t)e^{-2\pi ift}dt$. (a) For the rectangle $\Pi(t)=1$ on $|t|<\tfrac12$ find $F(f)$, say where it first vanishes, and give $F(0)$. (b) Use Parseval, $\int|x|^2dt=\int|F|^2df$, to state $\int\mathrm{sinc}^2(f)\,df$. (c) For $x(t)=e^{-2|t|}$ the transform is $F(f)=\frac{4}{4+4\pi^2f^2}$. Find $F(0)$ and $F(0.25)$ and relate $F(0)$ to the area under $x$.

**Check.** (a) $F(f)=\frac{\sin\pi f}{\pi f}=\mathrm{sinc}f$; it first vanishes at $f=1$; $F(0)=1$, the area of the rectangle. (b) $\int|\Pi|^2dt=1$, so $\int\mathrm{sinc}^2f\,df=1$ (numerically $1.000$). (c) $F(0)=1$, which equals $\int e^{-2|t|}dt=1$; $F(0.25)=\frac{4}{4+4\pi^2(0.0625)}\approx0.6185$ (a numerical integral gives the same).

**Keep:** The definition with kernel $e^{-2\pi ift}$, the pair $\Pi\leftrightarrow\mathrm{sinc}$, and "$F(0)$ is the area".
<!-- plan:end -->
