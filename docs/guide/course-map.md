# 17-week course map

Field tags in the examples: Train is model training, Inf is inference, Rob is robotics and DSP, Ctrl is controllers, Sim is simulation, HW is hardware, DB is databases.

| Wk (load) | Subject and core math | Examples | Builds on, and the bridge problem |
|---|---|---|---|
| **1** (M) | **Foundations and notation.** Functions, exp/log, trig, sums and products, sets and logic, complex numbers (polar, Euler), number bases (positional, binary, scientific notation) | Sequence score as a sum of log-probabilities, beam search (Inf). Sets as tables (DB). Euler form seeds rotations (Rob) | Entry week. Everything later draws on it |
| **2** (H) | **Linear algebra I.** Vectors, norms ($\ell_0,\ell_1,\ell_2$), dot product, matrices as maps, elimination, rank, subspaces, operation counts for matrix-vector vs matrix-matrix products | Embeddings and retrieval by similarity (Train, DB, Inf). Attention scores as dot products, and $(QK^\top)V=Q(K^\top V)$ (Inf). Pruning as a norm (Inf). Decoding is memory-bound, splitting a model into blocks (Inf, HW) | W1: sums become dot products and matrix products |
| **3** (H) | **Linear algebra II.** Projection, Gram-Schmidt and QR, least squares, eigenvalues (real and complex), SVD and truncated SVD, PCA, conditioning | LoRA and low-rank compression (Inf). Rounding error through layers (Inf, HW). $x_{k+1}=Ax_k$ settles or blows up (Ctrl) | W2: least squares is projection onto the column space. W1: a rotation has complex eigenvalues |
| **4** (M) | **Single-variable calculus and numerical error.** Derivatives, Taylor with error term, integrals, numerical integration, floating point, rounding, cancellation | Activation slopes (Train). Why small steps are accurate (Sim). Approximating GELU or exp by Taylor or piecewise-linear pieces (HW, Inf) | W1: Taylor series of $e^x$, $\cos$, $\sin$ give Euler's formula. Machine epsilon uses base-2 exp/log |
| **5** (M) | **Multivariable calculus.** Gradient, Jacobian, Hessian, 2nd-order Taylor, multiple integrals, change of variables | Loss surfaces (Train). Arm Jacobian (Rob). Hessian estimate of damage from quantizing or pruning, $\Delta L\approx\tfrac12\delta^\top H\delta$ (Inf) | W3: the gradient of $\lVert Ax-b\rVert^2$ is $2A^\top(Ax-b)$, giving the normal equations |
| **6** (M) | **Matrix calculus and computation.** Matrix derivatives, chain rule on graphs (backprop), stable softmax and log-sum-exp, affine quantization map $q=\text{round}(x/s)+z$, straight-through estimator | Backprop (Train). Softmax overflow and streaming softmax (HW, Inf). Low-bit weights and quantization-aware training (Inf) | W5: backprop of a linear layer with squared loss reproduces that gradient. W4: why stable softmax is needed |
| **7** (M) | **ODEs and difference equations.** 1st and 2nd-order ODEs, state form, matrix exponential, eigenvalue stability, Euler and RK methods, step size | Robot state update and feedback stability (Ctrl). Step size (Sim). Recurrent and state-space layers (Inf). Diffusion sampling as ODE solving (Inf, Rob) | W3: $x'=Ax$ and $x_{k+1}=Ax_k$ are decided by eigenvalues. W4: Euler on $x'=\lambda x$ is stable iff $\lvert 1+h\lambda\rvert<1$ |
| **8** (M) | **Probability I.** Counting, conditioning, Bayes, random variables, expectation, distributions, sampling from a categorical, top-$k$ and top-$p$ as conditioning on an event, dropped probability mass | Classifier outputs (Train). Hash collisions (DB). Token sampling and best-of-$N$ (Inf). Expert routing as a categorical choice, expected load (Inf) | W1: events are sets. W4: expectation is a sum or integral |
| **9** (M) | **Probability II.** Random vectors, covariance, multivariate Gaussian, LLN and CLT, Monte Carlo, variance of a dot product, quantization noise ($\Delta^2/12$) | Sensor noise (Rob). Simulation (Sim). Why attention divides by $\sqrt d$, normalization layers (Inf, Train) | W3: a covariance matrix is symmetric, so eigen and PCA apply. W5: the Gaussian normalizing constant by change of variables |
| **10** (M) | **Statistics and information.** MLE and MAP, entropy, cross-entropy, KL, temperature softmax | Pretraining and fine-tuning loss (Train). Distillation, perplexity, calibration (Inf). Entropy coding of weights (Inf, HW). Entropy as expert load balance (Inf) | W3: the Gaussian MLE for the mean is least squares. W1: logs turn products into sums |
| **11** (M) | **Optimization.** Convexity, GD, SGD, momentum, Adam, bias-variance and regularization (MAP: Gaussian prior is $\ell_2$, Laplace prior is $\ell_1$), Lagrange and KKT, $\ell_1$ soft-thresholding, step size vs conditioning | Training (Train). Pruning toward zeros (Inf). Constrained problems | W7, W3, W5: on a quadratic, the error follows $e_{k+1}=(I-\eta H)e_k$, a W7 difference equation. W10: MAP is regularization |
| **12** (M) | **Stochastic processes and estimation.** Markov chains, rejection sampling, Bayesian updating, Gaussian estimation (Kalman as the worked case) | Tracking from noisy sensors (Rob). Token generation as a chain, request queue (Inf). Speculative decoding (Inf) | W9, W7, W3: a Kalman update is Gaussian conditioning on a state recurrence, i.e. recursive least squares |
| **13** (M) | **Decision theory and policy gradients.** Expected value, MDP, Bellman equation, policy-gradient identity, baselines, importance sampling | Post-training with RL (Train). The ratio $p/q$ is the same one speculative decoding uses (Inf) | W2, W12: for a fixed policy, Bellman is the linear system $(I-\gamma P)V=r$. W12: rejection sampling leads to importance sampling |
| **14** (L) | **Binary numbers and Boolean algebra.** Binary and hexadecimal, integer formats, two's complement and overflow, truth tables, laws of Boolean algebra, simplification, logic gates, binary addition from gates | Bits and logic in chips (HW). Integer ranges for quantized weights (Inf, HW) | W1: number bases; Boolean algebra is sets and logic. W4: how a computer stores numbers. W6: the quantizer grid |
| **15** (L) | **Geometry and rigid transformations.** Rotations in 2-D and 3-D, orthogonal matrices, homogeneous transforms, composition, rotation as complex multiplication ($e^{\pm i\theta}$ eigenvalues) | Camera and robot pose (Rob). Rotary position encoding (Inf) | W3: orthogonal matrices. W1, W3: complex eigenvalues. W5: chain rule on composed motions |
| **16** (H) | **Fourier I.** Function inner products and orthogonality, Fourier series (sine/cosine and complex form), series as projection, convergence and the Gibbs effect, DFT as an orthonormal basis, discrete and continuous convolution, delta, an unrolled recurrence is a convolution | Filtering (Rob). Sinusoidal position features, long convolution kernels (Inf) | W3: projection onto an orthonormal basis. W1: complex exponentials. W7: unrolling $x_{k+1}=ax_k+bu_k$ |
| **17** (H) | **Fourier II.** Fourier transform and its properties (linearity, shift, scaling, differentiation, Parseval), narrow in time means wide in frequency, convolution theorem, sampling and aliasing, DFT bins and frequency resolution, zero-padding, windowing and spectral leakage, FFT by even/odd splitting and its $N\log N$ cost. | Audio and sensors (Rob). FFT in hardware (HW). Fast convolution for state-space layers (Inf). Quantizing a sampled signal (HW) | W2: counting the FFT cost. W9: quantization noise |

The Laplace and Z transforms are not taught in this roadmap. Week 7 treats the same differential and difference equations through eigenvalues, the matrix exponential, and step-size stability.

Weeks 2, 3, 16, and 17 are the heavy weeks. Weeks 14 and 15 are light by design and sit before the two Fourier weeks.

<a id="guide-threads"></a>

## Threads that connect the weeks

1. Linear maps and eigenvalues: Weeks 2, 3, 7, 9, 12, 15, 16.
2. Derivatives and gradients: Weeks 4, 5, 6, 11, 13.
3. Probability and uncertainty: Weeks 8, 9, 10, 12, 13.
4. How errors arise and spread: Weeks 3, 4, 6, 9, 14, 17.
5. Discrete structure: Weeks 1, 8, 14.
6. Complex numbers, rotation, and frequency: Weeks 1, 3, 7, 15, 16, 17.

<a id="guide-inference-index"></a>

## Where the inference techniques sit

| Technique | Math behind it | Weeks |
|---|---|---|
| Quantization | Affine map, integer ranges, rounding noise, error through layers | 3, 6, 9, 14, 17 |
| Distillation | Temperature softmax, KL | 10 |
| Low-rank compression (LoRA) | Truncated SVD | 3 |
| Pruning and sparsity | Norms, $\ell_1$, soft-thresholding | 2, 11 |
| Sampling and decoding | Categorical sampling, temperature, top-$k$ and top-$p$, entropy | 8, 10 |
| Beam search | Sums of log-probabilities | 1 |
| Speculative decoding | Rejection sampling, importance ratios | 12, 13 |
| Attention | Dot products, variance scaling, cost counting, truncation error from dropped mass | 2, 8, 9 |
| Linear attention and cost reordering | Associativity of matrix products | 2 |
| Streaming softmax | Running max and sum | 6 |
| Mixture-of-experts routing | Categorical gate, expected load, entropy | 8, 10 |
| Position encoding (RoPE) | Rotation matrices, Fourier features | 15, 16 |
| State-space and recurrent layers | Linear recurrence equals convolution, FFT | 7, 16, 17 |
| Diffusion and flow sampling | ODE solvers | 7 |
| Activation approximation | Taylor, piecewise-linear | 4 |
| Retrieval | Similarity ranking | 2 |
| Quantization and pruning sensitivity | Hessian, second-order Taylor | 5 |
| Weight compression coding | Entropy | 10 |
| Best-of-$N$ and voting | Expectation | 8 |
| Multi-device splitting | Block matrices | 2 |
| Normalization layers | Mean and variance | 9 |
| Request queues | Markov chains | 12 |
| Calibration | Probabilities vs frequencies | 10 |

<a id="guide-old-to-new-map"></a>

## Mapping from the first draft

| First-draft week | Where its content goes |
|---|---|
| 1. Mathematical Prerequisites and Notation | New Week 1 (adds complex numbers and number bases) |
| 2. Linear Algebra | New Weeks 2 and 3 |
| 3. Differential Calculus and Taylor Series | New Week 4 (adds floating point and numerical error) |
| 4. Multivariable Differential Calculus | New Week 5 |
| 5. Matrix Differential Calculus | New Week 6 |
| 6. Integral Calculus and Multivariable Integration | Single-variable integrals to New Week 4. Multiple integrals and change of variables to New Week 5 |
| 7. Probability and Random Variables | New Week 8 |
| 8. Random Vectors and Gaussian Distributions | New Week 9 |
| 9. Statistical Estimation and Information Theory | New Week 10 (bias-variance moves to New Week 11) |
| 10. Continuous and Stochastic Optimization | New Week 11 |
| 11. Stochastic Processes and Bayesian Estimation | New Week 12 |
| 12. Stochastic Decision Theory and Policy Gradients | New Week 13 |
| 13. Discrete Mathematics and Combinatorial Optimization | Binary numbers and Boolean algebra to New Week 14. Sets stay in Week 1 and counting in Week 8. Relations and relational algebra, graphs, general modular arithmetic and the assignment problem are not taught |
| 14. Differential and Difference Equations | New Week 7 |
| 15. Coordinate Geometry and Rigid Transformations | New Week 15 |
| 16. Complex Numbers, Fourier Series and Transform Foundations | Complex numbers to New Week 1. Fourier series, convolution, and delta to New Week 16 |
| 17. Fourier Transforms, DFT and FFT | New Weeks 16 and 17 |

<a id="guide-status"></a>

## Status of this document

The course map is the plan, and the weekly plans below it are the working drafts for each of the 17 weeks. Each week has a note on why it matters, an overall purpose, a statement of scope and fit, a short account of how the mathematics connects to its examples, a resource table, solved practice, known gaps, and six daily sessions. Days 1 to 5 each have a video, a reading, a task with a checked answer, and a "Keep" item; Day 6 is a closed-notes checkpoint with a repair path. The daily plans of the first draft have been replaced; its originals are untouched in the session record and the revised Word and PDF files.

Every answer on a "Check" line was recomputed by script or by hand. The resources were inspected but no video was watched, so a resource labelled "Content checked" means its transcript or text was read.
