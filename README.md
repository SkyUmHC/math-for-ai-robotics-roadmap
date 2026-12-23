<p align="center">
  <img src="assets/banner.svg" alt="Mathematics for AI and Robotics: an 18-week roadmap" width="760">
</p>

<p align="center">
  <img alt="Version" src="https://img.shields.io/badge/version-2.2-1F3A5F">
  <img alt="Weeks" src="https://img.shields.io/badge/weeks-18-2A7F8E">
  <img alt="Planned study" src="https://img.shields.io/badge/planned%20study-324%20h-2A7F8E">
  <img alt="Written lessons" src="https://img.shields.io/badge/written%20lessons-weeks%201--5-D9822B">
  <img alt="Licence" src="https://img.shields.io/badge/licence-MIT-5B6670">
</p>

# Mathematics for AI and Robotics

An 18-week course in the mathematics that students of AI and robotics need to read modern systems and the technologies that follow them. The mathematics comes first. Applications (model training and inference, robotics and signal processing, controllers, simulation, hardware, databases) appear only as short examples that show why a topic matters. Engineering depth belongs to later technical roadmaps.

The course has two layers. **The roadmap** (complete for all 18 weeks) gives every day a plan: what to watch and read, a task, a checked answer and what to keep. **The written lessons** (complete for Weeks 1 to 5, the other weeks in preparation) turn each day into a full lesson page with study notes, worked examples, figures, practice with solutions, common mistakes, a self-test and teacher's notes, plus a teaching guide for every week. Every number in a written lesson is recomputed by a script in this repository.

**Download the roadmap:** [PDF](downloads/Mathematics-for-AI-and-Robotics-Roadmap-v2.2.pdf) · [Word](downloads/Mathematics-for-AI-and-Robotics-Roadmap-v2.2.docx) (the 18-week plan in one file; the written lessons are on the website and in `docs/weeks/`).

---

## The idea in one paragraph

Every subject is taught as mathematics that a student can calculate by hand, and a small set of ideas returns week after week: a matrix is a map, a function can be approximated by a line, uncertainty can be computed, and a rotation or a wave is a complex number. A student who finishes the 18 weeks should be able to open a new AI or robotics paper, recognise the mathematics underneath it, and check the key equations without waiting for a specialist course. Read [the key idea and strengths](docs/guide/key-idea-and-strengths.md) for the longer version, and [why this mathematics matters in practice](docs/guide/why-learn-this.md).

## At a glance

| | |
|---|---|
| Length | 18 weeks, six three-hour sessions a week (Day 7 free), 324 planned study hours |
| Daily routine | Watch, Read, Task, Check, Keep. Every Task has a recomputed answer on its Check line |
| Written lessons | Study notes with derivations, worked examples and figures drawn from code; graded practice with folded solutions; common mistakes; a self-test; teacher's notes. Weeks 1 to 5 complete |
| For teachers | A teaching guide per written week: outcomes, prerequisite check, a timed plan for each session, misconceptions, pacing, oral questions and how to mark the checkpoint |
| Assessment | Day 6 of each week is a closed-notes checkpoint with a repair path that names the day to redo |
| Load | Weeks 2, 3, 17 and 18 are heavy by design; Week 16 is light |
| Order | Each tool is taught before it is used: complex numbers in Week 1 before complex eigenvalues, difference equations in Week 7 before Kalman filtering, Fourier last |
| Resources | Well-known university courses, chosen by weekly unit, with a verification label on every resource. Each week also lists lectures hosted outside YouTube (Coursera, DataCamp, NPTEL and others) |
| Left out | Laplace and Z transforms. Inference techniques (quantization, distillation, sampling, KV cache, expert routing) are examples inside existing weeks, not extra subjects |

## The 18 weeks

<p align="center">
  <img src="docs/assets/images/roadmap-line.svg" alt="The 18 weeks drawn as one line in eight blocks, shaded by planned load" width="820">
</p>

| Week | Subject | Load | Written lessons | Core mathematics |
|---:|---|:---:|:---:|---|
| 1 | [Foundations and notation](docs/weeks/week-01-foundations-and-notation/index.md) | Medium | Lessons | Functions, exp/log, trig, sums and products, sets and logic, complex numbers (polar, Euler), number bases (positional, binary, scientific notation) |
| 2 | [Linear algebra I](docs/weeks/week-02-linear-algebra-i/index.md) | Heavy | Lessons | Vectors, norms ($\ell_0,\ell_1,\ell_2$), dot product, matrices as maps, elimination, rank, subspaces, operation counts for matrix-vector vs matrix-matrix products |
| 3 | [Linear algebra II](docs/weeks/week-03-linear-algebra-ii/index.md) | Heavy | Lessons | Projection, Gram-Schmidt and QR, least squares, eigenvalues (real and complex), SVD and truncated SVD, PCA, conditioning |
| 4 | [Single-variable calculus and numerical error](docs/weeks/week-04-single-variable-calculus-and-numerical-error/index.md) | Medium | Lessons | Derivatives, Taylor with error term, integrals, numerical integration, floating point, rounding, cancellation |
| 5 | [Multivariable calculus](docs/weeks/week-05-multivariable-calculus/index.md) | Medium | Lessons | Gradient, Jacobian, Hessian, 2nd-order Taylor, multiple integrals, change of variables |
| 6 | [Matrix calculus and computation](docs/weeks/week-06-matrix-calculus-and-computation/index.md) | Medium | Plan | Matrix derivatives, chain rule on graphs (backprop), stable softmax and log-sum-exp, affine quantization map $q=\text{round}(x/s)+z$, straight-through estimator |
| 7 | [ODEs and difference equations](docs/weeks/week-07-ordinary-differential-equations-and-difference-equations/index.md) | Medium | Plan | 1st and 2nd-order ODEs, state form, matrix exponential, eigenvalue stability, Euler and RK methods, step size |
| 8 | [Probability I](docs/weeks/week-08-probability-i/index.md) | Medium | Plan | Counting, conditioning, Bayes, random variables, expectation, distributions, sampling from a categorical, top-$k$ and top-$p$ as conditioning on an event, dropped probability mass |
| 9 | [Probability II](docs/weeks/week-09-probability-ii/index.md) | Medium | Plan | Random vectors, covariance, multivariate Gaussian, LLN and CLT, Monte Carlo, variance of a dot product, quantization noise ($\Delta^2/12$) |
| 10 | [Statistics and information](docs/weeks/week-10-statistics-and-information/index.md) | Medium | Plan | MLE and MAP, entropy, cross-entropy, KL, temperature softmax |
| 11 | [Optimization](docs/weeks/week-11-optimization/index.md) | Medium | Plan | Convexity, GD, SGD, momentum, Adam, bias-variance and regularization (MAP: Gaussian prior is $\ell_2$, Laplace prior is $\ell_1$), Lagrange and KKT, $\ell_1$ soft-thresholding, step size vs conditioning |
| 12 | [Stochastic processes and estimation](docs/weeks/week-12-stochastic-processes-and-estimation/index.md) | Medium | Plan | Markov chains, rejection sampling, Bayesian updating, Gaussian estimation (Kalman as the worked case) |
| 13 | [Decision theory and policy gradients](docs/weeks/week-13-decision-theory-and-policy-gradients/index.md) | Medium | Plan | Expected value, MDP, Bellman equation, policy-gradient identity, baselines, importance sampling |
| 14 | [Discrete mathematics I](docs/weeks/week-14-discrete-mathematics-i/index.md) | Medium | Plan | Sets, relations and relational algebra, graphs and reachability, counting and choosing $k$ of $n$, complexity counting |
| 15 | [Discrete mathematics II](docs/weeks/week-15-discrete-mathematics-ii/index.md) | Medium | Plan | Binary arithmetic, integer formats (two's complement), modular arithmetic, Boolean algebra, assignment and the Hungarian algorithm |
| 16 | [Geometry and rigid transformations](docs/weeks/week-16-geometry-and-rigid-transformations/index.md) | Light | Plan | Rotations in 2-D and 3-D, orthogonal matrices, homogeneous transforms, composition, rotation as complex multiplication ($e^{\pm i\theta}$ eigenvalues) |
| 17 | [Fourier I](docs/weeks/week-17-fourier-i/index.md) | Heavy | Plan | Function inner products and orthogonality, Fourier series (sine/cosine and complex form), series as projection, convergence and the Gibbs effect, DFT as an orthonormal basis, discrete and continuous convolution, delta, an unrolled recurrence is a convolution |
| 18 | [Fourier II](docs/weeks/week-18-fourier-ii/index.md) | Heavy | Plan | Fourier transform and its properties (linearity, shift, scaling, differentiation, Parseval), narrow in time means wide in frequency, convolution theorem, sampling and aliasing, DFT bins and frequency resolution, zero-padding, windowing and spectral leakage, FFT by even/odd splitting and its $N\log N$ cost. |

**Lessons** means every day has a full written lesson and the week has a teaching guide. **Plan** means the daily plan, resources and checkpoint are complete and the written lessons are in preparation.

The [course map](docs/guide/course-map.md) gives, for every week, the short real-world examples, the earlier weeks it builds on, and its bridge problem. It lists the [threads that connect the weeks](docs/guide/course-map.md#threads-that-connect-the-weeks) and [where each inference technique sits](docs/guide/course-map.md#where-the-inference-techniques-sit).

## What a day looks like

<p align="center">
  <img src="docs/assets/images/session.svg" alt="A three-hour session: Watch 60 minutes, Read 30, Task 75, Check 15, then Keep" width="760">
</p>

Every session is three hours and follows the same five steps. In a written week, each day is one page with this layout:

| Part | What it gives the student |
|---|---|
| Today's question and outcomes | What the day answers and what the student can do at the end |
| Study notes | The lesson written out: numbered definitions and theorems with exact hypotheses and proofs, the ideas behind them, worked examples, figures, a short computer check |
| Today's work | The roadmap plan for the day: Watch, Read, Task, Check, Keep |
| Practice with solutions | Routine, standard, stretch, find-the-error and transfer problems, each with a folded worked solution |
| Common mistakes | The slips students make, and the sign that gives each one away |
| Why it matters | Where the day's mathematics is used, in a few sentences |
| Self-test | Five quick questions with folded answers |
| Teacher's notes | What to emphasise, a board plan, questions to ask, and what to cut when time is short |

Each written week also has a **reference sheet** (notation, definitions, results, formulas and common pitfalls on one page) and a **computational lab** (numerical experiments in Python, for example machine epsilon, conditioning and low-rank error, with every printed number checked by script).

Day 6 is a closed-notes checkpoint with a marking scheme, worked solutions, a repair path that names the day to redo, a bridge problem and a cumulative review of earlier weeks. A good place to see the format is [Week 2, Day 1](docs/weeks/week-02-linear-algebra-i/day-1-vectors-the-dot-product-and-norms.md).

## For learners and teachers

- [Start here](docs/start-here.md): a one-page guide for students and teachers.
- [How to read the plan](docs/guide/how-to-read-the-plan.md): the three-hour allocation and how a week is laid out.
- [How a teacher teaches with this roadmap](docs/guide/teaching-guide.md), and the teaching guide inside each written week (for example [Week 1](docs/weeks/week-01-foundations-and-notation/teaching-guide.md)).
- [Design decisions](docs/guide/design-decisions.md): audience, order, load and what was left out, and why.
- [Conventions](docs/guide/conventions.md): column vectors, natural logarithms, the Fourier and DFT conventions, and how daily resources are cited.

## The website

`docs/` is also a website built with MkDocs and the Material theme: rendered mathematics, folded solutions, light and dark themes, search, and a "Mark this day complete" button whose progress is kept only in the reader's browser. To preview it:

```bash
pip install -r requirements-docs.txt
make serve        # then open http://127.0.0.1:8000
```

The workflow in `.github/workflows/pages.yml` publishes it to GitHub Pages once Pages is enabled for the repository (Settings, Pages, Source: GitHub Actions).

## How much to trust the resources and the mathematics


Every resource carries one label: **Content checked** (the transcript, PDF or page text was read), **Metadata checked** (the page was opened and the title and assignment confirmed), **Unverified candidate**, or **Unavailable**. **No video was watched.** "Content checked" for a video means its transcript or text matched the assignment, not that the lecture is well taught, so a teacher should preview anything marked "Metadata checked". The addresses were requested by script on 13 and 14 December 2026; some sites (mathworks.com and datacamp.com course pages) refuse automated requests and returned HTTP 403. Coursera and DataCamp material is mostly paid or trial-gated, and lecture titles and lengths for the second Coursera round come from the course syllabus pages. The full account is in [resource verification](docs/guide/resource-verification.md).

For the written lessons, every number, worked example and answer is recomputed by `scripts/verify/wNN.py` (exact arithmetic with SymPy where possible), every code block in a lesson is run, and every figure is drawn by `scripts/figures/wNN.py`. `make lessons verify` runs all of it.

## Repository layout

```text
.
├── docs/                       Source of the website and of the PDF and Word roadmap
│   ├── index.md                Home page
│   ├── start-here.md
│   ├── guide/                  Key idea, why learn this, teaching, course map, conventions, verification, authoring
│   ├── weeks/week-NN-<name>/   One folder per week: index.md (the week's plan), day-1 ... day-6, teaching-guide.md
│   ├── assets/                 Figures (drawn by code) and site illustrations
│   ├── stylesheets/, javascripts/
├── scripts/                    Checks, verification, figures, site helpers and the PDF/Word export (see scripts/README.md)
├── downloads/                  PDF and Word builds of the roadmap
├── assets/                     README banner
├── .github/                    Issue forms, pull request template, workflows
├── mkdocs.yml, Makefile, requirements-docs.txt
├── CONTRIBUTING.md, CHANGELOG.md, LICENSE
```

The roadmap text of each day sits between `<!-- plan:start -->` and `<!-- plan:end -->` in its day page and is locked by a hash, so a lesson cannot change the roadmap by accident. `scripts/assemble.py` rebuilds the single-file roadmap from those blocks for the PDF and Word exports.

## Build and check locally

```bash
pip install -r requirements-docs.txt
make check     # roadmap structure, resource IDs, LaTeX delimiters, assembly
make lessons   # lesson pages against the template; runs every code block
make verify    # recompute every number in the written lessons
make figures   # redraw every figure
make site      # build the website into build/site (strict: no broken links)
make links     # request every web address once (slow; needs network)
make pdf docx  # needs pandoc and pdflatex
```

Details and requirements are in [scripts/README.md](scripts/README.md); how lessons are written is in the [authoring guide](docs/guide/authoring-guide.md).

## Contributing

Corrections are welcome: a wrong answer, an unclear explanation, a broken or moved resource, or a lecture that does not match its day. Read [CONTRIBUTING.md](CONTRIBUTING.md) first. Version history is in [CHANGELOG.md](CHANGELOG.md).

## Licence

Released under the [MIT Licence](LICENSE). Third-party courses, videos and books linked from the roadmap belong to their authors and are not part of this repository; follow each provider's own terms.
