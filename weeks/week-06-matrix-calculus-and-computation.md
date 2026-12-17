# Week 6. Matrix Calculus and Computation

18 hours in six sessions. Load: medium. Builds on: Week 5 (gradient, Jacobian, chain rule, Hessian), Week 3 (matrix products, least squares), Week 4 (overflow, rounding).

## Why this week matters

**Why learn it.** Backpropagation is the chain rule written with matrices. Every deep-learning framework applies it automatically, but someone who can do it by hand can find out why a training run fails.

**Where it is used.** Training a network, a softmax that does not overflow, and storing weights in a few bits.

## Overall purpose

Turn the calculus of Week 5 into the working language of model training. Students differentiate with respect to vectors and matrices, write the chain rule as a product of Jacobians, and run reverse-mode differentiation on a small computational graph by hand. They derive the backward pass of a linear layer with squared loss and see that it reproduces Week 5's gradient $2X^\top(Xw-y)$. The last day covers the numerical side of the same machinery: a stable softmax and log-sum-exp (shift by the maximum), a streaming softmax that tracks a running maximum, the affine quantization map $q=\mathrm{round}(r/S)+Z$ with its rounding-error bound $S/2$, and the straight-through estimator that passes a gradient across a rounding step. Week 10 reuses the softmax and the log-sum-exp for cross-entropy, and Week 11 reuses the gradient for optimisation.

**Scope and fit:** MIT 18.S096 (Edelman and Johnson, IAP 2023) carries matrix derivatives and computational graphs, continuing Week 5's use of the same notes. Karpathy's micrograd is a coding-oriented supplement and the Stanford CS231n handouts are the short reading path. No verified university video covers stable softmax, log-sum-exp, the affine quantization map, or the straight-through estimator, so Day 5 is carried by readings only. Automatic differentiation theory beyond a small graph, tensor calculus, and quantization hardware are outside this week.

**Notation warning.** The 18.S096 notes use gradient-as-column-vector; the Johnson CS231n handouts write the derivative of the loss $L$ with respect to $Y$ in a different layout. Students should convert to one convention (column gradients, Jacobian $m\times n$) when they switch sources.

## Connecting the mathematics to examples

- **Backpropagation for training.** The backward pass of a layer is the chain rule applied to a Jacobian product (Days 3 and 4); the sources are themselves the example.
- **Softmax overflow and streaming softmax.** $e^x$ overflows near $x=710$ in double precision, near $89$ in single, and near $12$ in half; subtracting the maximum fixes it. The streaming version, with a running maximum and a rescaled sum, lets a long row be processed in one pass (Day 5). Milakov and Gimelshein give the memory-access motivation.
- **Low-bit weights and quantization-aware training.** A weight stored as an 8-bit integer with a scale $S$ and zero-point $Z$ has rounding error at most $S/2$; training with a rounding step in the forward pass needs the straight-through trick (Day 5). Keep this to a short portion.

## Resources

All pages inspected on 13 December 2026. 18.S096 has 17 video parts with no durations on the OCW pages, so runtimes for those are not verified; the learner should check the player length and keep each day near 60 minutes. "Content checked" means the text or transcript was read, not that a video was watched.

| ID | Resource and assigned portion | Role | Access and runtime | Verification |
|---|---|---|---|---|
| W06V1 | MIT 18.S096, Lecture 1 Part 2, "Derivatives as Linear Operators". [Page](https://ocw.mit.edu/courses/18-s096-matrix-calculus-for-machine-learning-and-beyond-january-iap-2023/resources/ocw_18s096_lecture01-part2_2023jan18_mp4/) | Core, Day 1 | Free, with transcript. Runtime not verified | Metadata checked |
| W06V2 | 18.S096 Lecture 2 Part 1, "Derivatives in Higher Dimensions: Jacobians and Matrix Functions". [Page](https://ocw.mit.edu/courses/18-s096-matrix-calculus-for-machine-learning-and-beyond-january-iap-2023/resources/ocw_18s096_lecture02-part1_2023jan20_mp4/) | Core, Day 1 (if W06V1 and W06V2 exceed 60 min, watch Lecture 1 Part 2 and the second half of Lecture 2 Part 1) | Free. Runtime not verified | Metadata checked |
| W06V3 | 18.S096 Lecture 4 Part 1, "Gradients and Inner Products in Other Vector Spaces". [Page](https://ocw.mit.edu/courses/18-s096-matrix-calculus-for-machine-learning-and-beyond-january-iap-2023/resources/ocw_18s096_lecture04-part1_2023jan26_mp4/) | Core, Day 2 | Free. Runtime not verified | Metadata checked. Generalises the gradient to "matrix gradients" through the inner product. It is the abstract part: if too abstract, reduce Day 2 to W06R1 section 1.2 and W06R2 |
| W06V4 | 18.S096 Lecture 5 Part 3, "Differentiation on Computational Graphs". [Page](https://ocw.mit.edu/courses/18-s096-matrix-calculus-for-machine-learning-and-beyond-january-iap-2023/resources/ocw_18s096_lecture05-part3-new_2023jan27_mp4/) | Core, Day 3 | Free. Runtime not verified | Metadata checked. The page says inputs-to-outputs is forward mode and outputs-to-inputs is reverse mode |
| W06V5 | Andrej Karpathy, "The spelled-out intro to neural networks and backpropagation: building micrograd". [YouTube](https://youtu.be/VMj-3S1tku0), listed on [karpathy.ai/zero-to-hero](https://karpathy.ai/zero-to-hero.html); code at [github.com/karpathy/micrograd](https://github.com/karpathy/micrograd) | Core supplement, Day 4 (first about 60 min; use YouTube's chapter list) | Free. 2h25m (page-displayed on karpathy.ai) | Metadata checked. The YouTube page itself did not load. The repository README was read |
| W06V6 | Stanford CS231n 2017, Lecture 4, "Backpropagation and Neural Networks". [YouTube](https://www.youtube.com/watch?v=d14TUNcbn1k&list=PL3FW7Lu3i5JvHM8ljYj-zLfQRF3EO8sYv); [slides](http://cs231n.stanford.edu/slides/2017/cs231n_2017_lecture4.pdf) | Optional alternative, Days 3-4 | Free. Runtime not verified | Metadata checked. The link comes from the official 2017 syllabus. This lecture is by Li, Johnson, and Yeung |
| W06V7 | MIT 18.065 (Strang), Lecture 27, "Backpropagation: Find Partial Derivatives". [Page](https://ocw.mit.edu/courses/18-065-matrix-methods-in-data-analysis-signal-processing-and-machine-learning-spring-2018/resources/lecture-27-backpropagation-find-partial-derivatives/) | Optional alternative, Day 3 | Free. No runtime shown | Metadata checked. Covers a computational graph in reverse mode and also Sra's stochastic-gradient theorem |
| W06V8 | MIT 6.5940 TinyML (Song Han, Fall 2024), Lecture 5, "Quantization (Part I)". [YouTube](https://www.youtube.com/watch?v=ymAzUz3qlIA); [schedule](https://hanlab.mit.edu/courses/2024-fall-65940); Lecture 6 is [here](https://youtu.be/wrcgWm_nUeE) | Optional, Day 5, example only (a short portion) | Free. Runtime not verified | Metadata checked. The schedule confirms titles and links. Content not inspected; it goes into hardware detail |
| W06R1 | Justin Johnson, "Derivatives, Backpropagation, and Vectorization" (Stanford CS231n handout, 7 pp.). [PDF](https://cs231n.stanford.edu/handouts/derivatives.pdf). Sections 1.1-1.3 (pp. 1-4) on Day 1; section 2 "Backpropagation with Tensors" (pp. 5-7) on Day 3 | Core, Days 1 and 3 | Free | Content checked. Scalar, gradient, Jacobian, and the chain rule as matrix products |
| W06R2 | MIT 18.S096 notes chapter 5, section 5.1 (PDF pp. 1-3). [PDF](https://ocw.mit.edu/courses/18-s096-matrix-calculus-for-machine-learning-and-beyond-january-iap-2023/mit18_s096iap23_lec05.pdf) | Core, Day 2 | Free | Content checked. Frobenius inner product $\langle A,B\rangle=\mathrm{tr}(A^\top B)$; gradient has the shape of $x$; $f(x)=x^\top Ax$ has $\nabla f=(A+A^\top)x$ |
| W06R3 | Stanford CS231n, "Backpropagation, Intuitions". [Page](https://cs231n.github.io/optimization-2/) | Core, Day 3 | Free | Content checked (section level): chain rule, sigmoid example, patterns in backward flow, gradients for vectorised operations. It does not use the term "computational graph" and does not discuss stable softmax |
| W06R4 | Justin Johnson, "Backpropagation for a Linear Layer" (4 pp.). [PDF](https://cs231n.stanford.edu/handouts/linear-backprop.pdf) | Core, Day 4 | Free | Content checked. $Y=XW$ gives $\partial L/\partial X=(\partial L/\partial Y)W^\top$ and $\partial L/\partial W=X^\top(\partial L/\partial Y)$. With $L=\Vert XW-y\Vert ^2$ the second formula gives $X^\top$ times the residual, matching Week 5 |
| W06R5 | Nick Higham, "What Is the Log-Sum-Exp Function?" (5 January 2021). [Blog](https://nhigham.com/2021/01/05/what-is-the-log-sum-exp-function/) | Core, Day 5 | Free | Content checked. $\mathrm{lse}(x)=\max(x)+\log\sum e^{x_i-\max(x)}$. Overflow near $12$ (half), $89$ (single), $710$ (double). Worked values: $\mathrm{lse}[1,2,3]\approx3.407605964444380$, $\mathrm{lse}[1,2,30]\approx30.00000000000095$ |
| W06R6 | Milakov and Gimelshein, "Online normalizer calculation for softmax" (NVIDIA), sections 2-3 (pp. 2-3). [arXiv](https://arxiv.org/abs/1805.02867) | Core, Day 5 | Free | Content checked. Safe softmax uses $x_i-\max$; the online version updates $d_j=d_{j-1}e^{m_{j-1}-m_j}+e^{x_j-m_j}$ in one pass |
| W06R7 | Jacob et al., "Quantization and Training of Neural Networks for Efficient Integer-Arithmetic-Only Inference", section 2.1 (p. 2) and section 3. [arXiv](https://arxiv.org/abs/1712.05877) | Core, Day 5 | Free | Content checked. Equation 1 is $r=S(q-Z)$. The inverse $q=\mathrm{round}(r/S)+Z$ is implied rather than written as such. Section 3 describes simulated quantization in the forward pass |
| W06R8 | Bengio, Léonard, and Courville, "Estimating or Propagating Gradients Through Stochastic Neurons for Conditional Computation", section 4 only (about half a page). [arXiv](https://arxiv.org/abs/1308.3432) | Core, Day 5 | Free | Content checked. Backpropagate through the hard threshold as if it were the identity; the paper calls this biased. It is about stochastic binary neurons, not weight quantization: present it only as the origin of the trick |
| W06R9 | CS231n, "Linear Classification", subsection "Practical issues: Numeric stability". [Page](https://cs231n.github.io/linear-classify/) | Optional, Day 5 | Free | Content checked at subsection level. Shift by the maximum |
| W06R10 | Blanchard, D. Higham, and N. Higham, "Accurately Computing the Log-Sum-Exp and Softmax Functions". [arXiv](https://arxiv.org/abs/1909.03469) | Optional, Day 5 | Free | Content checked at abstract and introduction level. A research paper with rounding-error analysis |
| W06R11 | MIT 18.S096 notes chapter 8, "Forward and Reverse-Mode AD", sections 8.3-8.4 (pp. 7-12). [PDF](https://ocw.mit.edu/courses/18-s096-matrix-calculus-for-machine-learning-and-beyond-january-iap-2023/mit18_s096iap23_lec08.pdf) | Optional, Day 3 | Free | Content checked at heading level only |

## Alternative video sources (not YouTube)

Video lectures on other platforms that can replace or supplement the YouTube portions of the same days. Nothing in this table was watched. The YouTube portions above stay the main plan.

| ID | Platform, course and link | Days it can replace, and topic | Access | Verification |
|---|---|---|---|---|
| W06A1 | Coursera (Imperial College London), "Mathematics for Machine Learning: Multivariate Calculus". [Course](https://www.coursera.org/learn/multivariate-calculus-machine-learning) | Day 1: Jacobian. Day 3: multivariate chain rule. Day 4: simple neural networks | Free to enroll; free audit not confirmed | Content checked (lesson list read). Not watched |
| W06A2 | Coursera (DeepLearning.AI, Andrew Ng), "Neural Networks and Deep Learning". [Course](https://www.coursera.org/learn/neural-networks-deep-learning) | Day 3: computation graph, derivatives on a graph. Day 4: vectorization, forward and backward propagation | Enroll free; materials need a paid Certificate or trial | Content checked (lesson list read). Not watched |
| W06A3 | DataCamp (Dan Becker), "Introduction to Deep Learning in Python". [Course](https://campus.datacamp.com/courses/introduction-to-deep-learning-in-python) | Day 4: chapter 2 videos "Gradient descent", "Backpropagation", "Backpropagation in practice" | Paid course; first chapter is a free preview | Content checked (lesson titles and free-preview flags read from DataCamp's public course pages). Not watched |
| W06A4 | DeepLearning.AI short course, "Quantization in Depth". [Course](https://deeplearning.ai/short-courses/quantization-in-depth) | Day 5 (quantization only): quantize and de-quantize, scale and zero point, symmetric vs asymmetric | Free account; free to enroll for a limited time during the platform beta | Content checked (lesson list read). Not watched |
| W06A5 | DeepLearning.AI short course, "Quantization Fundamentals with Hugging Face". [Course](https://learn.deeplearning.ai/courses/quantization-fundamentals/lesson/1/introduction) | Day 5 (quantization only): "Quantization Theory", "Data Types and Sizes" | Free account (audit); a 7-day trial of a paid plan is also shown | Content checked (lesson list read). Not watched |
| W06A6 | Coursera (Packt, Matrix Calculus for Data Science & Machine Learning). [Course](https://www.coursera.org/learn/packt-matrix-calculus-for-data-science-machine-learning-zeb7g). Lectures: Module 2: "Linear Form" (6 min), "Quadratic Form (pt 1)" (23 min), "Quadratic Form (pt 2)" (5 min), "Exercise: Least Squares" (9 min), "Chain Rule in Matrix Form" (12 min), "Chain Rule Generalized" (18 min), "Derivative of Determinant" (8 min). | Day 2: derivatives of linear and quadratic forms, matrix chain rule. The closest match found for the matrix-derivative gap; the page flags that content is inferred from titles | Paid only: the FAQ says auditing is not available | Content checked (lecture titles and durations from the course page). Not watched |
| W06A7 | Coursera (Johns Hopkins, Caffo, Advanced Linear Models for Data Science 1: Least Squares). [Course](https://www.coursera.org/learn/linear-models). Lectures: Module 1: "Matrix derivatives" (5 min). | Day 2: matrix derivatives (one short lecture, statistics framing) | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |
| W06A8 | Coursera (DeepLearning.AI and Stanford Online, Ng, Advanced Learning Algorithms). [Course](https://www.coursera.org/learn/advanced-learning-algorithms). Lectures: Week 2: "What is a derivative? (Optional)" (23 min), "Computation graph (Optional)" (19 min), "Larger neural network example (Optional)" (10 min); "Softmax" (12 min), "Improved implementation of softmax" (9 min). | Day 3: computation graph. Day 5: softmax (the page does not mention log-sum-exp or roundoff) | Free trial option for eligible learners; certificate needs purchase | Content checked (lecture titles and durations from the course page). Not watched |
| W06A9 | Coursera (Packt, Mathematics Behind Backpropagation \| Theory and Python Code). [Course](https://www.coursera.org/learn/packt-mathematics-behind-backpropagation-theory-and-python-code-ic0i5). Lectures: Module 2: "Why We Use Computational Graphs" (6 min), "Introduction to Backpropagation" (5 min), "Understanding the Chain Rule (Optional)" (8 min), "Using the Chain Rule to Calculate the Gradient of w2" (19 min), "... of w1" (5 min). | Day 3: computational graph and chain rule on a tiny network (scalar; no matrix derivatives named) | Paid only: the page says the course is open only to learners who have paid or have financial aid | Content checked (lecture titles and durations from the course page). Not watched |
| W06A10 | Coursera (University of Colorado Boulder, Introduction to Deep Learning). [Course](https://www.coursera.org/learn/introduction-to-deep-learning-boulder). Lectures: Module 1: "The Chain Rule and Backpropagation" (9 min), "Backpropagation Through a Network" (10 min), "Loss Functions: MSE and Cross-Entropy" (7 min). | Day 4: backpropagation through a network | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |

**Solved practice.** MIT 18.S096 Problem Sets 1 and 2 have full solutions (content checked): [PS1](https://ocw.mit.edu/courses/18-s096-matrix-calculus-for-machine-learning-and-beyond-january-iap-2023/mit18_s096iap23_pset1.pdf) (3 pp.) with [solutions](https://ocw.mit.edu/courses/18-s096-matrix-calculus-for-machine-learning-and-beyond-january-iap-2023/mit18_s096iap23_pset1sol.pdf) (7 pp.), and [PS2](https://ocw.mit.edu/courses/18-s096-matrix-calculus-for-machine-learning-and-beyond-january-iap-2023/mit18_s096iap23_pset2.pdf) (3 pp.) with [solutions](https://ocw.mit.edu/courses/18-s096-matrix-calculus-for-machine-learning-and-beyond-january-iap-2023/mit18_s096iap23_pset2sol.pdf) (5 pp.) and a [Jupyter solution](https://nbviewer.org/urls/draft.ocw.mit.edu/courses/18-s096-matrix-calculus-for-machine-learning-and-beyond-january-iap-2023/mit18_s096iap23_pset2sol_i.ipynb). PS1 Problem 2 (gradients and Jacobians of matrix expressions) fits Days 1 and 2. PS2 includes a finite-difference gradient check but its other problems are harder. Karpathy's micrograd repository tests its gradients against PyTorch. Strang's Lecture 27 points to textbook problems with no solution link. No solved problem set exists for stable softmax, log-sum-exp, or quantization: use the Higham values above, the overflow thresholds, and a round-trip check (error at most $S/2$), which is this roadmap's own derivation.

**Known gaps.** There is no verified university video for stable softmax, log-sum-exp, the affine quantization map, or the straight-through estimator; the best sources are the Higham blog, the Milakov and Jacob papers, and Bengio's section 4. The MIT 6.5940 videos are the only university-style video on quantization and their content was not checked. 18.S096 is aimed at students who already know 18.06 and 18.02; Lecture 4 Part 1 is its abstract part. Day 4's micrograd video runs 2 h 25 min, so split it into about 60 minutes on Day 4 and an optional second sitting; I have no chapter timestamps. Lectures 1 Part 1, 2 Part 2, and 3 of 18.S096 are skipped.

## Week 6. Daily study: Days 1-3

### Day 1 Vector Derivatives and the Jacobian

**Watch:** W06V1 and W06V2. **Read:** W06R1 (sections 1.1-1.3). Practice: 18.S096 Problem Set 1, Problem 2.

**Task.** (a) State $\nabla(a^\top x)$ and the Jacobian of $x\mapsto Ax$. (b) For $A=\begin{pmatrix}1&2\\0&3\end{pmatrix}$ find $\nabla(x^\top Ax)$ at $x=(1,1)^\top$ and check it by finite differences. (c) For $g(x)=(x_1x_2,\;x_1+x_2^2)^\top$ find the Jacobian at $(1,2)^\top$. (d) State the shape of the Jacobian of a map from $\mathbb R^n$ to $\mathbb R^m$.

**Check.** (a) $a$ and $A$. (b) $(A+A^\top)x=\begin{pmatrix}2&2\\2&6\end{pmatrix}\begin{pmatrix}1\\1\end{pmatrix}=(4,8)^\top$; central differences with step $10^{-6}$ give the same values. (c) $J=\begin{pmatrix}x_2&x_1\\1&2x_2\end{pmatrix}=\begin{pmatrix}2&1\\1&4\end{pmatrix}$. (d) $m\times n$.

**Keep:** The rules in (a) and (b) and the convention "gradient is a column; Jacobian is $m\times n$".

### Day 2 Derivatives with Respect to a Matrix

**Watch:** W06V3. **Read:** W06R2. Practice: 18.S096 Problem Set 1, Problem 2 (remaining parts).

**Task.** (a) State the Frobenius inner product $\langle A,B\rangle$ and use it to explain why the gradient with respect to a matrix $W$ has the shape of $W$. (b) For $f(W)=\|Wx-y\|^2$ the gradient is $2(Wx-y)x^\top$. Evaluate it for $W=I$, $x=(1,2)^\top$, $y=0$. (c) Find $\nabla_W\|W\|_F^2$. (d) Check (b) numerically by finite differences, or write the numbers you would check.

**Check.** (a) $\langle A,B\rangle=\mathrm{tr}(A^\top B)=\sum_{ij}A_{ij}B_{ij}$; the first-order change in $f$ is $\langle\nabla f,\delta W\rangle$, which needs $\nabla f$ to be shaped like $W$. (b) $Wx-y=(1,2)^\top$, so the gradient is $2\begin{pmatrix}1\\2\end{pmatrix}(1\ \ 2)=\begin{pmatrix}2&4\\4&8\end{pmatrix}$. (c) $2W$. (d) A finite-difference estimate of each entry gives the same four numbers.

**Keep:** The inner product $\mathrm{tr}(A^\top B)$ and the shape rule.

### Day 3 Chain Rule on a Computational Graph

**Watch:** W06V4. **Read:** W06R3 and W06R1 (section 2, pp. 5-7). Practice: backward pass by hand for the function below.

**Task.** Let $f(x,y)=x^3(x-y)$ at $(x,y)=(2,1)$. (a) Build the graph $a=x-y$, $b=x^3$, $f=ab$ and compute the forward values. (b) Run the reverse pass: find $\partial f/\partial b$, $\partial f/\partial a$, then $\partial f/\partial x$ and $\partial f/\partial y$. (c) Check against $f=x^4-x^3y$ differentiated directly. (d) Why does $x$ receive two contributions?

**Check.** (a) $a=1$, $b=8$, $f=8$. (b) $\partial f/\partial b=a=1$, $\partial f/\partial a=b=8$; $\partial f/\partial x=1\cdot3x^2+8\cdot1=12+8=20$; $\partial f/\partial y=8\cdot(-1)=-8$. (c) $4x^3-3x^2y=32-12=20$ and $-x^3=-8$. (d) $x$ feeds two nodes ($a$ and $b$), and the reverse pass adds the contributions from both paths.

**Keep:** The reverse pass as "local derivative times upstream gradient, summed over paths".

## Week 6. Daily study: Days 4-6

### Day 4 Backpropagation Through a Linear Layer

**Watch:** W06V5 (first about 60 minutes). **Read:** W06R4. Practice: check against 18.S096 Problem Set 2's finite-difference gradient test.

**Task.** Let $X=\begin{pmatrix}1&0\\1&1\\1&2\end{pmatrix}$, $y=(6,0,0)^\top$, $w=(1,1)^\top$ and $L=\|Xw-y\|^2$. (a) Find the residual $r=Xw-y$ and the gradient $2X^\top r$. (b) For a layer $Y=XW$ with $X\in\mathbb R^{n\times d}$ and $W\in\mathbb R^{d\times m}$, state $\partial L/\partial X$ and $\partial L/\partial W$ and give their shapes for $n=4$, $d=3$, $m=2$. (c) Explain in one sentence why (a) is the same formula as Week 5's $\nabla\|Ax-b\|^2$.

**Check.** (a) $r=(-5,2,3)^\top$ and $2X^\top r=(0,16)^\top$ (a finite-difference check agrees). (b) $\partial L/\partial X=(\partial L/\partial Y)W^\top$ with shape $4\times3$, and $\partial L/\partial W=X^\top(\partial L/\partial Y)$ with shape $3\times2$. (c) A linear layer with squared loss is least squares with $A=X$, $b=y$.

**Keep:** The two formulas in (b) with their shapes.

### Day 5 Stable Softmax, Streaming Softmax, Quantization, and the Straight-Through Estimator

**Watch:** none required (optional W06V8, short portion). **Read:** W06R5, W06R6, W06R7 (sections 2.1 and 3), W06R8 (section 4). Practice: round-trip check of the quantizer below.

**Task.** (a) The vector $x=(1000,1001,1002)$ overflows in $e^{x_i}$. Shift by the maximum, compute the softmax, and compute $\mathrm{lse}(x)=\max x+\ln\sum e^{x_i-\max x}$. (b) Process the stream $x=(1,2,3)$ with a running maximum $m$ and sum $d$ ($m_0=-\infty$, $d_0=0$; update $d\leftarrow d\,e^{m_{\text{old}}-m_{\text{new}}}+e^{x-m_{\text{new}}}$) and compare with the direct $\sum e^{x_i-3}$. (c) Quantize with $S=0.05$ and $Z=10$ using $q=\mathrm{round}(r/S)+Z$ and $\hat r=S(q-Z)$ for $r=0.73$, $-0.4$, and $1.234$, and compare each error with $S/2$. (d) For $y=S\,\mathrm{round}(w/S)$ and $L=(y-1)^2$ at $w=0.73$, the true gradient $\partial y/\partial w$ is $0$ almost everywhere. Take one step with the straight-through estimator (treat $\partial y/\partial w=1$) and learning rate $0.1$.

**Check.** (a) The shifted vector is $(-2,-1,0)$, so the softmax is $(0.0900,\,0.2447,\,0.6652)$ and $\mathrm{lse}=1002+\ln(e^{-2}+e^{-1}+1)=1002.4076$. (b) The state evolves $m=1,d=1$; then $m=2$, $d=e^{-1}+1=1.3679$; then $m=3$, $d=1.3679\,e^{-1}+1=1.5032$, equal to $e^{-2}+e^{-1}+1=1.5032$. (c) $r=0.73\to q=25$, $\hat r=0.75$, error $0.02$; $r=-0.4\to q=2$, $\hat r=-0.4$, error $0$; $r=1.234\to q=35$, $\hat r=1.25$, error $0.016$; all are at most $S/2=0.025$. (d) $y=0.75$, $\partial L/\partial y=2(0.75-1)=-0.5$, so the straight-through gradient is $-0.5$ and the new weight is $0.73+0.05=0.78$, which quantizes to $y=0.80$.

**Keep:** The shift-by-maximum rule, the running-sum update, the bound error $\le S/2$, and the sentence "the straight-through estimator is a biased but useful gradient".

### Day 6 Matrix Calculus and Computation Checkpoint

Closed notes. No new video. Repair path: if (a) fails, redo Day 1; (b), Day 3; (c), Day 5; (d), Day 5; then retry a different problem of the same type.

**Task.** (a) Find $\nabla(x^\top Ax)$ for $A=\begin{pmatrix}2&1\\0&1\end{pmatrix}$ at $x=(1,2)^\top$. (b) For $f(x,y)=x^2y$ at $(2,3)$ run the reverse pass on $a=x^2$, $f=ay$ and give both partial derivatives. (c) Compute $\mathrm{lse}(1000,1000)$. (d) Quantize $r=0.37$ with $S=0.05$, $Z=10$ and give the dequantized value and the error.

**Check.** (a) $(A+A^\top)x=\begin{pmatrix}4&1\\1&2\end{pmatrix}\begin{pmatrix}1\\2\end{pmatrix}=(6,5)^\top$. (b) $\partial f/\partial y=a=4$ and $\partial f/\partial x=y\cdot2x=12$. (c) $1000+\ln2\approx1000.6931$. (d) $q=\mathrm{round}(7.4)+10=17$, $\hat r=0.35$, error $0.02\le0.025$.

**Keep:** Corrected answers, with the failed step named.

---
