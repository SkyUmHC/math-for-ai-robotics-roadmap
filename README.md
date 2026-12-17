<p align="center">
  <img src="assets/banner.svg" alt="Mathematics for AI and Robotics: an 18-week roadmap" width="760">
</p>

<p align="center">
  <img alt="Version" src="https://img.shields.io/badge/version-2.1-1F3A5F">
  <img alt="Weeks" src="https://img.shields.io/badge/weeks-18-2A7F8E">
  <img alt="Planned study" src="https://img.shields.io/badge/planned%20study-324%20h-2A7F8E">
  <img alt="Licence" src="https://img.shields.io/badge/licence-MIT-5B6670">
</p>

# Mathematics for AI and Robotics

An 18-week roadmap for the mathematics that students of AI and robotics need to read modern systems and the technologies that follow them. The mathematics comes first. Applications (model training and inference, robotics and signal processing, controllers, simulation, hardware, databases) appear only as short examples that show why a topic matters. Engineering depth belongs to later technical roadmaps.

**Download:** [PDF](downloads/Mathematics-for-AI-and-Robotics-Roadmap-v2.1.pdf) · [Word](downloads/Mathematics-for-AI-and-Robotics-Roadmap-v2.1.docx) (the same content as this repository, in one file).

---

## The idea in one paragraph

Every subject is taught as mathematics that a student can calculate by hand, and a small set of ideas returns week after week: a matrix is a map, a function can be approximated by a line, uncertainty can be computed, and a rotation or a wave is a complex number. A student who finishes the 18 weeks should be able to open a new AI or robotics paper, recognise the mathematics underneath it, and check the key equations without waiting for a specialist course. Read [the key idea and strengths](docs/key-idea-and-strengths.md) for the longer version, and [why this mathematics matters in practice](docs/why-learn-this.md).

## At a glance

| | |
|---|---|
| Length | 18 weeks, six three-hour sessions a week (Day 7 free), 324 planned study hours |
| Daily routine | Watch, Read, Task, Check, Keep. Every Task has a recomputed answer on its Check line |
| Assessment | Day 6 of each week is a closed-notes checkpoint with a repair path that names the day to redo |
| Load | Weeks 2, 3, 17 and 18 are heavy by design; Week 16 is light |
| Order | Each tool is taught before it is used: complex numbers in Week 1 before complex eigenvalues, difference equations in Week 7 before Kalman filtering, Fourier last |
| Resources | Well-known university courses, chosen by weekly unit, with a verification label on every resource. Each week also lists lectures hosted outside YouTube (Coursera, DataCamp, NPTEL and others) |
| Left out | Laplace and Z transforms. Inference techniques (quantization, distillation, sampling, KV cache, expert routing) are examples inside existing weeks, not extra subjects |

## The 18 weeks

```mermaid
flowchart LR
    A["Foundations<br/>Week 1"] --> B["Linear algebra<br/>Weeks 2-3"]
    B --> C["Calculus and<br/>numerical error<br/>Weeks 4-6"]
    C --> D["Differential and<br/>difference equations<br/>Week 7"]
    D --> E["Probability, statistics,<br/>information<br/>Weeks 8-10"]
    E --> F["Optimization, estimation,<br/>decisions<br/>Weeks 11-13"]
    F --> G["Discrete<br/>mathematics<br/>Weeks 14-15"]
    G --> H["Geometry and<br/>Fourier<br/>Weeks 16-18"]
```

| Week | Subject | Load | Core mathematics |
|---:|---|:---:|---|
| 1 | [Foundations and notation](weeks/week-01-foundations-and-notation.md) | Medium | Functions, exp/log, trig, sums and products, sets and logic, complex numbers (polar, Euler), number bases (positional, binary, scientific notation) |
| 2 | [Linear algebra I](weeks/week-02-linear-algebra-i.md) | Heavy | Vectors, norms ($\ell_0,\ell_1,\ell_2$), dot product, matrices as maps, elimination, rank, subspaces, operation counts for matrix-vector vs matrix-matrix products |
| 3 | [Linear algebra II](weeks/week-03-linear-algebra-ii.md) | Heavy | Projection, Gram-Schmidt and QR, least squares, eigenvalues (real and complex), SVD and truncated SVD, PCA, conditioning |
| 4 | [Single-variable calculus and numerical error](weeks/week-04-single-variable-calculus-and-numerical-error.md) | Medium | Derivatives, Taylor with error term, integrals, numerical integration, floating point, rounding, cancellation |
| 5 | [Multivariable calculus](weeks/week-05-multivariable-calculus.md) | Medium | Gradient, Jacobian, Hessian, 2nd-order Taylor, multiple integrals, change of variables |
| 6 | [Matrix calculus and computation](weeks/week-06-matrix-calculus-and-computation.md) | Medium | Matrix derivatives, chain rule on graphs (backprop), stable softmax and log-sum-exp, affine quantization map $q=\text{round}(x/s)+z$, straight-through estimator |
| 7 | [ODEs and difference equations](weeks/week-07-ordinary-differential-equations-and-difference-equations.md) | Medium | 1st and 2nd-order ODEs, state form, matrix exponential, eigenvalue stability, Euler and RK methods, step size |
| 8 | [Probability I](weeks/week-08-probability-i.md) | Medium | Counting, conditioning, Bayes, random variables, expectation, distributions, sampling from a categorical, top-$k$ and top-$p$ as conditioning on an event, dropped probability mass |
| 9 | [Probability II](weeks/week-09-probability-ii.md) | Medium | Random vectors, covariance, multivariate Gaussian, LLN and CLT, Monte Carlo, variance of a dot product, quantization noise ($\Delta^2/12$) |
| 10 | [Statistics and information](weeks/week-10-statistics-and-information.md) | Medium | MLE and MAP, entropy, cross-entropy, KL, temperature softmax |
| 11 | [Optimization](weeks/week-11-optimization.md) | Medium | Convexity, GD, SGD, momentum, Adam, bias-variance and regularization (MAP: Gaussian prior is $\ell_2$, Laplace prior is $\ell_1$), Lagrange and KKT, $\ell_1$ soft-thresholding, step size vs conditioning |
| 12 | [Stochastic processes and estimation](weeks/week-12-stochastic-processes-and-estimation.md) | Medium | Markov chains, rejection sampling, Bayesian updating, Gaussian estimation (Kalman as the worked case) |
| 13 | [Decision theory and policy gradients](weeks/week-13-decision-theory-and-policy-gradients.md) | Medium | Expected value, MDP, Bellman equation, policy-gradient identity, baselines, importance sampling |
| 14 | [Discrete mathematics I](weeks/week-14-discrete-mathematics-i.md) | Medium | Sets, relations and relational algebra, graphs and reachability, counting and choosing $k$ of $n$, complexity counting |
| 15 | [Discrete mathematics II](weeks/week-15-discrete-mathematics-ii.md) | Medium | Binary arithmetic, integer formats (two's complement), modular arithmetic, Boolean algebra, assignment and the Hungarian algorithm |
| 16 | [Geometry and rigid transformations](weeks/week-16-geometry-and-rigid-transformations.md) | Light | Rotations in 2-D and 3-D, orthogonal matrices, homogeneous transforms, composition, rotation as complex multiplication ($e^{\pm i\theta}$ eigenvalues) |
| 17 | [Fourier I](weeks/week-17-fourier-i.md) | Heavy | Function inner products and orthogonality, Fourier series (sine/cosine and complex form), series as projection, convergence and the Gibbs effect, DFT as an orthonormal basis, discrete and continuous convolution, delta, an unrolled recurrence is a convolution |
| 18 | [Fourier II](weeks/week-18-fourier-ii.md) | Heavy | Fourier transform and its properties (linearity, shift, scaling, differentiation, Parseval), narrow in time means wide in frequency, convolution theorem, sampling and aliasing, DFT bins and frequency resolution, zero-padding, windowing and spectral leakage, FFT by even/odd splitting and its $N\log N$ cost. |

The [course map](docs/course-map.md) also gives, for every week, the short real-world examples, the earlier weeks it builds on, and its bridge problem. It lists the [threads that connect the weeks](docs/course-map.md#threads-that-connect-the-weeks) and [where each inference technique sits](docs/course-map.md#where-the-inference-techniques-sit).

## What a week contains

Each file in [`weeks/`](weeks) has the same layout:

1. **Why this week matters**: why the subject is learned and where it is used in the real world.
2. **Overall purpose**, and **scope and fit** (how the sources were chosen).
3. **Connecting the mathematics to examples**: a short list of examples, tagged by field.
4. **Resources**: a table with an ID, the portion to use, its role, how to access it, and a verification label.
5. **Alternative video sources (not YouTube)**: lectures on other platforms and the Days each can replace.
6. **Solved practice** and **known gaps**.
7. **Six daily sessions**: Days 1 to 5 have Watch, Read, Task, Check and Keep; Day 6 is the checkpoint.

## For learners and teachers

- [Start here](docs/start-here.md): a one-page guide for students and teachers.
- [How to read the plan](docs/how-to-read-the-plan.md): the three-hour allocation and how a week is laid out.
- [How a teacher teaches with this roadmap](docs/teaching-guide.md): preparation, the daily session, the checkpoint, heavy and light weeks, and self-study.
- [Design decisions](docs/design-decisions.md): audience, order, load and what was left out, and why.
- [Conventions](docs/conventions.md): column vectors, natural logarithms, the Fourier and DFT conventions, and how daily resources are cited.

## How much to trust the resources

Every resource carries one label: **Content checked** (the transcript, PDF or page text was read), **Metadata checked** (the page was opened and the title and assignment confirmed), **Unverified candidate**, or **Unavailable**. **No video was watched.** "Content checked" for a video means its transcript or text matched the assignment, not that the lecture is well taught, so a teacher should preview anything marked "Metadata checked". The addresses were requested by script on 13 and 14 December 2026; some sites (mathworks.com and datacamp.com course pages) refuse automated requests and returned HTTP 403. Coursera and DataCamp material is mostly paid or trial-gated, and lecture titles and lengths for the second Coursera round come from the course syllabus pages. The full account is in [resource verification](docs/resource-verification.md).

## Repository layout

```text
.
├── README.md
├── docs/                 Guides: key idea, why it matters, teaching guide, course map, conventions, verification
├── weeks/                The 18 weekly plans (the curriculum itself)
├── downloads/            PDF and Word builds of the whole roadmap
├── assets/               Banner image
├── scripts/              Validation and export tools (see scripts/README.md)
├── .github/              Issue forms, pull request template, workflows
├── CONTRIBUTING.md
├── CHANGELOG.md
├── LICENSE
└── Makefile
```

The files in `docs/` and `weeks/` are the single source of truth. `downloads/` is generated from them.

## Build and check locally

```bash
make check     # structure and LaTeX-delimiter checks
make links     # request every web address once (slow; needs network)
make pdf docx  # needs pandoc and a LaTeX installation with pdflatex
```

Details, requirements and the layout of the export scripts are in [scripts/README.md](scripts/README.md).

## Contributing

Corrections are welcome: a wrong answer on a Check line, a broken or moved resource, a lecture that does not match its Day, or an unclear explanation. Read [CONTRIBUTING.md](CONTRIBUTING.md) first; it explains how to report a problem and what a good change looks like. Version history is in [CHANGELOG.md](CHANGELOG.md).

## Licence

Released under the [MIT Licence](LICENSE). Third-party courses, videos and books linked from the roadmap belong to their authors and are not part of this repository; follow each provider's own terms.
