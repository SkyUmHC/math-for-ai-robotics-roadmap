# Week 10. Statistics and Information

18 hours in six sessions. Load: medium. Builds on: Week 1 (logarithms turn products into sums), Week 3 (least squares), Weeks 8 and 9 (probability, Gaussian).

## Why this week matters

**Why learn it.** A training loss is a likelihood. Entropy and cross-entropy measure how surprising data are, and these measures drive training, compression, and comparison of models.

**Where it is used.** The loss used to pretrain a language model, distillation of a large model into a small one, perplexity, and compressing weights.

## Overall purpose

Show how observed data become a parameter estimate and a training objective. Students derive maximum-likelihood and MAP estimates for small problems, compute entropy, cross-entropy, and KL divergence in nats, and see that the loss used to train a language model is the same quantity as a likelihood. Temperature softmax is introduced here because it is a one-line change to the softmax that the distillation example needs.

**Scope and fit:** MIT 6.041SC supplies the estimation lectures and MIT 18.05 supplies solved MLE and Bayes problems. David MacKay (Cambridge) supplies entropy. No free university video covers cross-entropy, KL, or temperature softmax, so Days 4 and 5 use short StatQuest clips as focused supplements and the Goodfellow, Bengio, and Courville text as the reference. Hypothesis testing, confidence-interval methods, and network architectures are outside this week. Bias-variance and regularization are in Week 11.

## Connecting the mathematics to examples

These are short examples, not extra topics. Each reuses a calculation from the week.

- **Pretraining and fine-tuning loss.** The mean negative log-likelihood of observed tokens is the Day 1 log-likelihood divided by the number of tokens. Masking changes which tokens are counted (Day 5).
- **Distillation.** The KL divergence from Day 4, applied to two temperature-softmax outputs from Day 5. Nothing new is needed beyond the two formulas.
- **Perplexity.** The exponential of the mean negative log-likelihood (Day 5).
- **Entropy as load balance.** The entropy of an expert-load vector is highest when the load is uniform (Day 3).
- **Calibration and entropy coding of weights.** Mentioned in one sentence each. Optional pointers are listed under the resources.

## Resources

Verification labels are defined in the guide's verification note. All pages were inspected on 13 December 2026. "Transcript read" means the official transcript was read, not that the video was watched.

| ID | Resource and assigned portion | Role | Access and runtime | Verification |
|---|---|---|---|---|
| W10V1 | MIT 6.041SC, Lecture 23, "Classical Statistical Inference - I" (John Tsitsiklis). Whole lecture except the confidence-interval part. [OCW page](https://ocw.mit.edu/courses/6-041sc-probabilistic-systems-analysis-and-applied-probability-fall-2013/pages/unit-iv/lecture-23/) | Core, Day 1 | Free. 00:49:32 on the lecture page | Content checked (transcript read: maximum likelihood, the log of a product as a sum) |
| W10V2 | MIT 6.041SC, Lecture 21, "Bayesian Statistical Inference - I" (Tsitsiklis). Whole lecture. [OCW page](https://ocw.mit.edu/courses/6-041sc-probabilistic-systems-analysis-and-applied-probability-fall-2013/pages/unit-iv/lecture-21/) | Core, Day 2 | Free. 00:48:50 | Content checked (transcript read: posterior, MAP rule) |
| W10V3 | David MacKay (Cambridge), Lecture 2, "Entropy and Data Compression (I)". Watch up to 60 minutes. [Lecture index](https://www.inference.org.uk/itprnn_lectures/) | Core, Day 3 | Free. About 564 MB mp4 download. Runtime not verified | Metadata checked. The video content was not reviewed. Gibbs' inequality is in the book (W10R3), not clearly in this video |
| W10V4 | StatQuest (Josh Starmer), "Entropy (for data science) Clearly Explained!!!". [YouTube](https://www.youtube.com/watch?v=YtebGVx-Fxw) | Clarification, Day 3 | Free. Runtime not verified | Metadata checked |
| W10V5 | StatQuest, "Neural Networks Part 6: Cross Entropy". [YouTube](https://www.youtube.com/watch?v=6ArSys5qHAU) | Core, Day 4 | Free. Runtime not verified | Metadata checked |
| W10V6 | StatQuest, "Neural Networks Part 5: ArgMax and SoftMax". [YouTube](https://www.youtube.com/watch?v=KpKog-L9veg) | Clarification, Day 5 | Free. Runtime not verified | Metadata checked. It contains no temperature content |
| W10R1 | MIT 18.05 (Orloff and Bloom), Reading 10b, "Maximum Likelihood Estimates", Examples 1-4. [PDF, 5 pp.](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/mit18_05_s22_class10-prep-b.pdf) | Core, Day 1 | Free | Content checked (full text read) |
| W10R2 | MIT 18.05, Reading 11, "Bayesian Updating with Discrete Priors". [PDF, 5 pp.](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/mit18_05_s22_class11-prep.pdf) | Core, Day 2 | Free | Metadata checked (introduction and learning goals only) |
| W10R3 | MacKay, *Information Theory, Inference, and Learning Algorithms*, Chapter 2, sections 2.4-2.7, exercises 2.8-2.9, solutions 2.10. [Free PDF of the book](http://www.inference.org.uk/itprnn/book.pdf) | Core, Day 3 | Free for on-screen viewing | Content checked (section 2.6 and the exercise list) |
| W10R4 | Goodfellow, Bengio, Courville, *Deep Learning*, section 3.13 (entropy, KL, cross-entropy). [Web text](https://www.deeplearningbook.org/contents/prob.html) | Core, Day 4 | Free | Content checked |
| W10R5 | Same book, Chapter 5, sections 5.5, 5.5.1, and 5.6.1 (MLE as minimising KL; MAP). [Web text](https://www.deeplearningbook.org/contents/ml.html) | Core, Days 2 and 4 | Free | Content checked |
| W10R6 | Same book, Chapter 6, section 6.2.2.3 (softmax). [Web text](https://www.deeplearningbook.org/contents/mlp.html) | Core, Day 5 | Free | Content checked. No temperature in the text |
| W10R7 | Hinton, Vinyals, Dean, "Distilling the Knowledge in a Neural Network", section 2 only. [arXiv](https://arxiv.org/abs/1503.02531) | Optional, example only | Free | Content checked (temperature softmax and soft-target cross-entropy read) |
| W10R8 | Jurafsky and Martin, *Speech and Language Processing* (3rd ed.), Chapter 3, sections 3.3 and 3.7 (perplexity). [PDF](https://web.stanford.edu/~jurafsky/slp3/3.pdf) | Optional, example only | Free | Content checked (headings and definitions) |
| W10R9 | Guo et al., "On Calibration of Modern Neural Networks". [arXiv](https://arxiv.org/abs/1706.04599) | Optional, example only | Free | Metadata checked |

## Alternative video sources (not YouTube)

Video lectures on other platforms that can replace or supplement the YouTube portions of the same days. Nothing in this table was watched. The YouTube portions above stay the main plan.

| ID | Platform, course and link | Days it can replace, and topic | Access | Verification |
|---|---|---|---|---|
| W10A1 | Coursera (DeepLearning.AI), "Probability & Statistics for Machine Learning & Data Science". [Course](https://www.coursera.org/learn/machine-learning-probability-and-statistics) | Day 1: maximum likelihood (Bernoulli, Gaussian, regression). Day 2: Bayesian statistics, MAP | Enroll free; materials need a paid Certificate or trial | Content checked (lesson list read). Not watched |
| W10A2 | Stanford Engineering Everywhere, CS229 (Ng). [Course](https://see.stanford.edu/Course/CS229) | Day 5: Lecture 4 (softmax regression, 1 hr 13 min as displayed). Day 2: Lecture 11 (Bayesian regularization) | Free; MP4 downloads | Content checked (lesson list read). Not watched |
| W10A3 | Coursera (DeepLearning.AI), "Improving Deep Neural Networks". [Course](https://www.coursera.org/learn/deep-neural-network) | Day 5: "Softmax Regression", "Training a Softmax Classifier" | Enroll free; materials need a paid Certificate or trial | Content checked (lesson list read). Not watched |
| W10A4 | Coursera (CUHK), "Information Theory". [Course](https://coursera.org/course/informationtheory) | Days 3-4 (probably): information measures, entropy. KL divergence and cross-entropy are not named | Enroll free; materials need a paid Certificate or trial | Metadata checked (module titles only) |
| W10A5 | Stanford Engineering Everywhere, EE364A (Boyd). [Course](https://see.stanford.edu/Course/EE364A) | Day 1: Lecture 11 (statistical estimation, maximum likelihood, 1 hr 17 min as displayed) | Free; MP4 downloads | Content checked (lesson list read). Not watched |
| W10A6 | DataCamp (Michał Oleszak), "Bayesian Data Analysis in Python". [Course](https://campus.datacamp.com/courses/bayesian-data-analysis-in-python) | Day 2 (supporting): chapter 2 videos "Under the Bayesian hood", "Prior belief". Not a MAP derivation | Paid course; first chapter is a free preview | Content checked (lesson titles and free-preview flags read from DataCamp's public course pages). Not watched |
| W10A7 | Coursera (Imperial College London, Probabilistic Deep Learning with TensorFlow 2). [Course](https://www.coursera.org/learn/probabilistic-deep-learning-with-tensorflow2). Lectures: Module 4: "Minimising KL divergence" (11 min), "[Coding tutorial] Minimising KL divergence" (7 min), "KL divergence layers" (9 min). | Day 4: KL divergence in a variational-autoencoder setting. Advanced; entropy and cross-entropy are not named on the page | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |
| W10A8 | Coursera (BITS Pilani, Introduction to Machine Learning). [Course](https://www.coursera.org/learn/introduction-to-machine-learning-iml). Lectures: "Cost Function: Cross Entropy" (10 min); "Entropy and Information Gain (ID3)" (13 min). | Day 4: cross-entropy as a logistic-regression loss (no KL link shown). Day 3: entropy in a decision-tree setting | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |
| W10A9 | Coursera (University of Colorado System, Cryptography and Information Theory). [Course](https://www.coursera.org/learn/crypto-info-theory). Lectures: Module 2: "Information Entropy" (5 min), "Entropy: Uniform Distribution Case" (10 min), "Entropy: General Distribution Case" (13 min), "Entropy Recap" (9 min). | Day 3: entropy (44 minutes of video; cryptography framing) | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |
| W10A10 | Coursera (Illinois Tech, Deep Learning). [Course](https://www.coursera.org/learn/illinois-tech-deep-learning). Lectures: Module 7: "Knowledge Distillation" (5 min). | Day 5: distillation (the page does not mention softmax temperature) | Enroll free; materials need a paid Certificate or trial | Metadata checked (title only). Not watched |
| W10A11 | Coursera (Generative AI and Large Language Models). [Course](https://www.coursera.org/learn/generative-ai-and-large-language-models). Lectures: Module 2: "Tuning LLM Output with Temperature, Top-k, and Top-p" (2 min). | Day 5: temperature (very short and applied; no derivation shown) | Enroll free; materials need a paid Certificate or trial | Metadata checked (title only). Not watched |
| W10A12 | Coursera (BITS Pilani, Natural Language Processing). [Course](https://www.coursera.org/learn/natural-language-processing-). Lectures: Module 6: "Perplexity & It's Example" (9 min); Module 7: "Softmax Function with Example" (4 min). | Day 5: perplexity and softmax (the page does not mention cross-entropy) | Enroll free; materials need a paid Certificate or trial | Content checked (lecture titles and durations from the course page). Not watched |

**Solved practice.** MIT 18.05 class 10 problems with solutions ([problems](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/mit18_05_s22_class10_pset.pdf), [solutions](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/mit18_05_s22_class10_pset_sol.pdf)) and [class 11 solutions](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/mit18_05_s22_class11_pset_sol.pdf) are content checked. MacKay's Chapter 2 exercises have solutions in section 2.10. MIT 6.041SC Recitation 22 ([problems](https://ocw.mit.edu/courses/6-041sc-probabilistic-systems-analysis-and-applied-probability-fall-2013/resources/mit6_041scf13_rec22/), [solutions](https://ocw.mit.edu/courses/6-041sc-probabilistic-systems-analysis-and-applied-probability-fall-2013/resources/mit6_041scf13_rec22_sol/)) is metadata checked.

**Known gaps.** MIT 18.05 (Spring 2022) has no lecture videos. The MacKay slides PDF is image-only. There is no university source for temperature softmax, so W10R7 supplies the formula. Entropy as expert load balance has no source: use the Day 3 entropy formula.

## Week 10. Daily study: Days 1-3

Each three-hour session is about 60 minutes of video, 30 minutes of reading, 75 minutes of calculation, and 15 minutes of checking. Use natural logarithms unless a task says bits.

### Day 1 Likelihood and Maximum-Likelihood Estimation

**Watch:** W10V1 (skip the confidence-interval part). **Read:** W10R1, Examples 1-4.

**Task.** (a) Four independent Bernoulli observations are $1,0,1,1$ with unknown success probability $p$. Write the likelihood and log-likelihood, differentiate, find the MLE, and check by the second derivative that it is a maximum. (b) Observations $1,2,6$ come from a normal distribution with known variance and unknown mean $\mu$. Show that the log-likelihood is a constant minus $\frac{1}{2\sigma^2}\sum_i (x_i-\mu)^2$, so the MLE minimises the sum of squares, and find it. (c) Show that fitting a constant $c$ to the vector $y=(1,2,6)$ by least squares is the projection of $y$ onto $(1,1,1)$, and compare with (b).

**Check.** (a) $L=p^3(1-p)$, $\ln L=3\ln p+\ln(1-p)$, $\hat p=\frac34$; the second derivative at $\frac34$ is negative ($-\frac{64}{3}$). (b) $\hat\mu=3$. (c) The projection coefficient is $\frac{y\cdot \mathbf 1}{\mathbf 1\cdot\mathbf 1}=\frac93=3$, the same answer.

**Keep:** The log-likelihood derivation, $\hat p$ and $\hat\mu$, and one sentence on why a product of probabilities is turned into a sum of logs.

### Day 2 Bayesian Estimation and the MAP Estimate

**Watch:** W10V2. **Read:** W10R2, then W10R5 section 5.6.1.

**Task.** (a) Use the observations $1,0,1,1$ and the prior density $6p(1-p)$ on $0<p<1$. Write the posterior up to proportionality and find the MAP estimate. Compare with the MLE from Day 1. (b) What prior makes the MAP equal the MLE? (c) Data $1,2,6$ with known unit variance and a prior $\mu\sim N(0,1)$. Show that maximising the posterior minimises $\frac12\sum_i(x_i-\mu)^2+\frac12\mu^2$ and find $\hat\mu_{\text{MAP}}$.

**Check.** (a) The posterior is proportional to $p^4(1-p)^2$, so MAP $=\frac23$ against MLE $\frac34$. (b) A flat prior. (c) Setting the derivative to zero gives $3\mu-9+\mu=0$, so $\hat\mu_{\text{MAP}}=\frac94=2.25$, pulled from $3$ toward $0$.

**Keep:** The unnormalised posterior, the MAP-versus-MLE comparison, and the penalty form in (c). Week 11 returns to this penalty as regularization.

### Day 3 Information and Entropy

**Watch:** W10V3 (up to 60 minutes), with W10V4 as a fallback or second view. **Read:** W10R3, sections 2.4-2.7, then two of exercises 2.8-2.9 with the solutions in 2.10.

**Task.** (a) Find the entropy of $p=(\frac12,\frac14,\frac14)$ in bits and in nats. (b) Compare with the largest possible entropy for three outcomes, and say which distribution reaches it. (c) An expert-load vector is $(0.7,0.1,0.1,0.1)$. Find its entropy in nats and compare with the uniform load on four experts.

**Check.** (a) $1.5$ bits, which is $1.5\ln2\approx1.0397$ nats. (b) $\log_2 3\approx1.585$ bits, reached by the uniform distribution. (c) $H\approx0.9404$ nats against $\ln4\approx1.3863$ for uniform: the skewed load has lower entropy.

**Keep:** Both entropies in bits and nats, and one sentence on what low entropy of a load vector means.

## Week 10. Daily study: Days 4-6

### Day 4 Cross-Entropy and KL Divergence

**Watch:** W10V5. **Read:** W10R4 (section 3.13), then W10R5 (sections 5.5 and 5.5.1).

**Task.** (a) For $p=(\frac12,\frac12)$ and $q=(\frac34,\frac14)$ calculate $H(p)$, $H(p,q)$, and $D_{\mathrm{KL}}(p\Vert q)$ in nats and verify $H(p,q)=H(p)+D_{\mathrm{KL}}(p\Vert q)$. Keep the direction $p\Vert q$ explicit. (b) The data $1,0,1,1$ have empirical distribution $(\frac14,\frac34)$ on $\{0,1\}$. For the model $q_\theta=(1-\theta,\theta)$ write the cross-entropy and minimise it over $\theta$. Compare with Day 1.

**Check.** (a) $H(p)=\ln2\approx0.6931$, $H(p,q)\approx0.8370$, $D_{\mathrm{KL}}=\frac12\ln\frac43\approx0.1438$. (b) $-\big(\tfrac14\ln(1-\theta)+\tfrac34\ln\theta\big)$ is minimised at $\theta=\frac34$, the Day 1 MLE.

**Keep:** The three quantities and the identity, and the statement that minimising cross-entropy against the data distribution is maximum likelihood.

### Day 5 Softmax, Temperature, and Sequence Losses

**Watch:** W10V6. **Read:** W10R6 (section 6.2.2.3); optional W10R7 (section 2) and W10R8 (sections 3.3 and 3.7).

**Task.** (a) For logits $z=(2,0,-1)$ compute the softmax at temperature $T=1$ and $T=2$ and describe what happens as $T\to0$ and $T\to\infty$. (b) Observed-token probabilities are $(\frac12,\frac14,\frac12)$. Find the summed and mean negative log-likelihood, the masked mean for mask $(0,1,1)$, and the perplexity (the exponential of the mean). (c) A teacher gives $p=(0.7,0.2,0.1)$ and a student $q=(0.5,0.3,0.2)$. Compute $D_{\mathrm{KL}}(p\Vert q)$.

**Check.** (a) $T=1$: $(0.8438,0.1142,0.0420)$. $T=2$: $(0.6285,0.2312,0.1402)$. Lower $T$ sharpens toward argmax; higher $T$ flattens toward uniform. (b) Sum $=4\ln2\approx2.7726$, mean $\approx0.9242$, masked mean $=\frac32\ln2\approx1.0397$, perplexity $=16^{1/3}\approx2.520$. (c) $\approx0.0851$ nats.

**Keep:** The two softmax vectors, the three loss values, the perplexity, and which token positions supply gradients under the mask.

### Day 6 Statistics and Information Checkpoint

Closed notes. No new video. Repair path: if (a) or (c) fails, redo Day 1 or Day 5; if (b) fails, redo Day 5 part (b); then retry a different problem of the same type.

**Task.** (a) Find the Bernoulli MLE for observations $1,1,0$. (b) Softmax probabilities are $(0.2,0.3,0.5)$ and the true class is class 2. Find the cross-entropy and its gradient with respect to the logits. (c) For target-token probabilities $(\frac12,\frac14,\frac12)$ and mask $(1,0,1)$, find the masked mean negative log-likelihood. (d) Explain in two sentences why the maximum-likelihood estimate and the minimiser of cross-entropy against the empirical distribution coincide.

**Check.** (a) $\frac23$. (b) $-\ln0.3\approx1.204$; gradient $p-y=(0.2,-0.7,0.5)$, whose components sum to zero. (c) $\ln2\approx0.6931$. (d) Cross-entropy against the empirical distribution is the negative mean log-likelihood, so the two objectives have the same minimiser.

**Keep:** Corrected answers, with the failed step named.

---
