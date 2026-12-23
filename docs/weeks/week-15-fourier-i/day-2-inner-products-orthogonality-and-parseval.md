# Day 2: Inner Products, Orthogonality, and Parseval

<!-- plan:start -->
**Watch:** W15V2. **Read:** W15R1 (sections 1.9 and 1.12). Practice: EE261 Problem Set 2, problem 2 (Rayleigh's identity).

**Task.** (a) Show that $\langle e^{2\pi ikt},e^{2\pi ilt}\rangle=\int_0^1e^{2\pi i(k-l)t}dt$ is $1$ for $k=l$ and $0$ otherwise. (b) For the Day 1 function $f=\cos2\pi t+\tfrac12\sin4\pi t$ compute $\int_0^1|f|^2dt$ directly and as $\sum|c_k|^2$. (c) What is the energy of the error if $f$ is approximated by its terms with $|k|\le1$? (d) Check Parseval for $f(t)=t$: $\int_0^1t^2dt=\tfrac13$ against $\tfrac14+2\sum_{k\ge1}\frac1{4\pi^2k^2}$, using $\sum1/k^2=\pi^2/6$.

**Check.** (a) For $k\ne l$ the antiderivative $\frac{e^{2\pi i(k-l)t}}{2\pi i(k-l)}$ takes equal values at $0$ and $1$. (b) Directly $\tfrac12+\tfrac18=\tfrac58$; by coefficients $\tfrac14+\tfrac14+\tfrac1{16}+\tfrac1{16}=\tfrac58$. (c) The dropped terms are $c_{\pm2}$, with energy $\tfrac18$; this is the smallest possible error for any approximation using only those frequencies $|k|\le1$. (d) $\tfrac14+\tfrac1{2\pi^2}\cdot\tfrac{\pi^2}6=\tfrac14+\tfrac1{12}=\tfrac13$.

**Keep:** Orthonormality, "coefficient equals projection", and Parseval as the Pythagorean theorem.
<!-- plan:end -->
