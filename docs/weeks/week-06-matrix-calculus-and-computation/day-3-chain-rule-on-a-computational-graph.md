# Day 3: Chain Rule on a Computational Graph

**Today's question.** A loss is built from many small operations. How can you compute its derivative with respect to every input by touching each operation once, and why does the calculation run backwards?

**By the end of today you can:**

- draw the computational graph of a function built from elementary operations and compute every forward value;
- run the reverse pass: seed the output with $1$ and compute each node's adjoint as the sum, over the nodes that use it, of the upstream adjoint times the local derivative;
- explain why a value used in two places receives two contributions that are added;
- check a reverse pass against direct differentiation, and against a central difference;
- say why reverse mode is the right order for a scalar loss with many inputs, using a count of multiplications.

**You need.** The chain rule for several variables, as a product of Jacobians and as the gradient of a composite (Week 5, Day 2: The Chain Rule, the Gradient, and the Jacobian). Vector gradients, Jacobian shapes and elementwise maps (Day 1 of this week: Vector Derivatives and the Jacobian). Operation counts for matrix products (Week 2, Day 4: Matrix Multiplication and Operation Counts).

## Study notes

### 1. The graph

Any formula a computer evaluates is a sequence of elementary steps: add, multiply, square, exponentiate, apply a function. Write each result as a named intermediate value. The values are the *nodes* of a graph, and an arrow runs from each input of a step to its result.

> **Definition 6.18 (Computational graph).** A computational graph consists of nodes $s_1,\dots,s_N$, listed in an order with the following property. The first $p$ nodes are the inputs. Every later node is computed by a rule $s_k=\varphi_k(\dots)$ whose arguments are nodes that come earlier in the list. The nodes that $\varphi_k$ uses are the parents of node $k$, node $k$ is a child of each of them, and an arrow runs from parent to child. The last node $s_N=f$ is the output.

Every arrow goes from an earlier node to a later one, so no path returns to where it started: the graph is finite and has no cycles. The **forward pass** computes the nodes in the order $1,\dots,N$.

**Example 1.** Let $f(x,y)=(xy+y)^2$. Name the steps
$$u=xy,\qquad v=u+y,\qquad f=v^2.$$
The inputs are $x$ and $y$. The node $u$ uses both. The node $v$ uses $u$ and $y$. The node $f$ uses $v$. Note that $y$ feeds two different nodes. At $(x,y)=(3,2)$ the forward pass computes $u=6$, $v=8$, $f=64$.

Each elementary step has a *local derivative* that is easy: $\partial u/\partial x=y$, $\partial u/\partial y=x$, $\partial v/\partial u=1$, $\partial v/\partial y=1$, $\partial f/\partial v=2v$. The chain rule combines them.

### 2. Adjoints and the reverse pass

The **adjoint** $\bar s$ of a node $s$ is the rate at which $f$ changes if $s$ is nudged and everything computed from $s$ is recomputed. Here is the same sentence, made exact.

> **Definition 6.19 (Adjoint).** For $j\ge p$, let $F_j(s_1,\dots,s_j)$ be the value of the output when the first $j$ nodes are given the values $s_1,\dots,s_j$ and every later node is computed by its rule. The adjoint of a non-input node $j$ is $\bar s_j=\partial F_j/\partial s_j$. The adjoint of an input $j\le p$ is $\bar s_j=\partial F_p/\partial s_j$, the ordinary partial derivative of the output with respect to that input. All are evaluated at the values of the forward pass.

The adjoint of the output is $\bar f=1$. All other adjoints follow from one rule.

> **Theorem 6.20 (Correctness of the reverse pass).** Suppose that in a computational graph every rule $\varphi_k$ is defined on an open set containing the forward values of the parents of node $k$, and is differentiable at those values. Then $\bar s_N=1$, and for every $j<N$
>
> $$\bar s_j=\sum_{c\ \text{a child of}\ j}\bar s_c\,\frac{\partial\varphi_c}{\partial s_j},$$
>
> with the local derivatives evaluated at the forward values. An empty sum is $0$.

*Proof.* $\bar s_N=1$ because $F_N(s_1,\dots,s_N)=s_N$. For $p\le k<N$, computing node $k+1$ first and then the rest gives
$$F_k(s_1,\dots,s_k)=F_{k+1}\bigl(s_1,\dots,s_k,\varphi_{k+1}(\dots)\bigr).$$
So each $F_k$ is a composite of differentiable maps, starting from $F_N$ and working downwards. The chain rule (Week 5, Day 2) gives, for every $j\le k$,
$$\frac{\partial F_k}{\partial s_j}=\frac{\partial F_{k+1}}{\partial s_j}+\bar s_{k+1}\,\frac{\partial\varphi_{k+1}}{\partial s_j},$$
where the first term on the right is taken with node $k+1$ held fixed. Now let $j<N$ and add these equations for $k$ from $\max(j,p)$ to $N-1$. The middle terms cancel in pairs, and what remains is
$$\bar s_j=\frac{\partial F_N}{\partial s_j}+\sum_{k=\max(j,p)}^{N-1}\bar s_{k+1}\,\frac{\partial\varphi_{k+1}}{\partial s_j}.$$
Here $\partial F_N/\partial s_j=0$ because $j<N$. The local derivative $\partial\varphi_{k+1}/\partial s_j$ is zero unless node $k+1$ is a child of $j$, and every child of $j$ appears in the sum. $\square$

In words, with $c$ running over the children of $s$:
$$\boxed{\bar s=\sum_{c}\bar c\,\frac{\partial c}{\partial s}}\qquad\text{upstream adjoint}\times\text{local derivative, summed over the uses.}$$

> **Corollary 6.21 (One backward sweep).** Under the hypotheses of Theorem 6.20, visiting the nodes in the order $N,N-1,\dots,1$ computes the derivative of $f$ with respect to every input (and every intermediate node), using each arrow exactly once.

*Proof.* When node $j$ is reached, all its children have larger numbers, so their adjoints are already known and the sum of Theorem 6.20 can be formed. The arrow from $j$ to a child appears in this sum and in no other. For an input, $\bar s_j$ is the partial derivative of the output by Definition 6.19. $\square$

**Example 1 continued.**

1. $\bar f=1$.
2. $\bar v=\bar f\cdot2v=16$.
3. $\bar u=\bar v\cdot\partial v/\partial u=16\cdot1=16$.
4. $\bar x=\bar u\cdot\partial u/\partial x=16\cdot y=32$.
5. $y$ is used by $u$ and by $v$, so $\bar y=\bar u\,\dfrac{\partial u}{\partial y}+\bar v\,\dfrac{\partial v}{\partial y}=16\cdot3+16\cdot1=64$.

Check by differentiating directly. Since $f=y^2(x+1)^2$, $\partial f/\partial x=2y^2(x+1)=2\cdot4\cdot4=32$ and $\partial f/\partial y=2y(x+1)^2=2\cdot2\cdot16=64$. Both agree. Figure 6.3 shows the graph with forward values, adjoints and local derivatives.

![A graph with nodes x, y, u, v and f joined by arrows, showing the forward value in each node, the adjoint in orange below it and the local derivative on each arrow](../../assets/figures/w06/d3-graph-example.svg)

*Figure 6.3. The graph of $f=(xy+y)^2$ at $(3,2)$. Forward values sit in the nodes, adjoints below them, local derivatives on the arrows. The node $y$ has two outgoing arrows, so $\bar y$ is the sum $16\cdot3+16\cdot1$.*

### 3. Why the contributions add

If a value is used in two places, a change in it travels along two paths, and the total effect is the sum of the effects along the paths. That is the multivariable chain rule of Week 5. In the graph it means: $\bar s$ is a **sum over outgoing arrows**. A node with one outgoing arrow needs no sum. Forgetting a path is the commonest error in hand backpropagation; counting the outgoing arrows of every node before you start prevents it.

### 4. The rules for common nodes, and a neuron

> **Definition 6.22 (Logistic function and ReLU).** The logistic function is $\sigma(z)=\dfrac1{1+e^{-z}}$. The rectified linear unit is $\operatorname{relu}(z)=\max(0,z)$. Applied to a vector or a matrix, each acts entry by entry.

> **Proposition 6.23 (Derivatives of the logistic function and the ReLU).** For every $z$, $\sigma'(z)=\sigma(z)\bigl(1-\sigma(z)\bigr)$. The ReLU has derivative $1$ for $z>0$ and $0$ for $z<0$, and it is not differentiable at $z=0$.

*Proof.* By the chain rule $\sigma'(z)=\dfrac{e^{-z}}{(1+e^{-z})^2}=\sigma(z)\cdot\dfrac{e^{-z}}{1+e^{-z}}$, and the second factor is $1-\sigma(z)$. For $z>0$ the ReLU equals $z$ and for $z<0$ it is constant. At $0$ the difference quotient $\operatorname{relu}(h)/h$ is $1$ for $h>0$ and $0$ for $h<0$, so it has no limit. $\square$

At $z=0$ software picks a value (usually $0$). That is a convention, not a derivative.

> **Proposition 6.24 (Adjoint rules for common nodes).** Let $\bar c$ be the adjoint of a node $c$. The node $c$ sends the following contributions to its parents: (i) for a sum $c=a+b$, the value $\bar c$ to $a$ and to $b$; (ii) for a product $c=ab$ of two different nodes, the value $\bar c\,b$ to $a$ and $\bar c\,a$ to $b$; (iii) for a function $c=\phi(a)$ of one variable, differentiable at $a$, the value $\bar c\,\phi'(a)$ to $a$. A parent with several children adds the contributions it receives.

*Proof.* Each contribution is the term of Theorem 6.20 that belongs to one arrow, with local derivative $1$ for the sum, $b$ and $a$ for the product, and $\phi'(a)$ for the function. $\square$

So a **sum** passes its adjoint on unchanged, a **product** sends each input the adjoint times the *other* input, and a nonlinearity multiplies by its slope at the forward value. A ReLU node therefore passes the adjoint through or blocks it.

**Example 2.** One neuron with weight $w$, input $x$, bias $b$, target $t$ and squared loss:
$$m=wx,\qquad z=m+b,\qquad a=\sigma(z),\qquad L=(a-t)^2.$$
Take $w=0.5$, $x=2$, $b=-1$, $t=1$. Forward: $m=1$, $z=0$, $a=0.5$, $L=0.25$. Reverse, starting from $\bar L=1$:

- $\bar a=2(a-t)=-1$;
- $\bar z=\bar a\,a(1-a)=-1\cdot0.25=-0.25$, using the forward value $a$ that you already have;
- $\bar m=\bar z=-0.25$ and $\bar b=\bar z=-0.25$;
- $\bar w=\bar m\cdot x=-0.5$ and $\bar x=\bar m\cdot w=-0.125$.

Every input, including the parameters $w$ and $b$, now has its derivative from one backward sweep. Figure 6.4 shows the graph.

![A chain of nodes w, x, b, m, z, a and L with forward values in each node and the adjoint below, showing every adjoint equal to the upstream value times a local derivative](../../assets/figures/w06/d3-sigmoid-neuron.svg)

*Figure 6.4. The sigmoid neuron of Example 2. The local derivatives on the arrows are $x=2$ and $w=0.5$ for the product, $1$ for the sum, $\sigma'(0)=0.25$ and $2(a-t)=-1$.*

```python
import numpy as np

w, x, b, t = 0.5, 2.0, -1.0, 1.0
m = w * x; z = m + b; a = 1 / (1 + np.exp(-z)); L = (a - t)**2   # forward
La = 2 * (a - t); Lz = La * a * (1 - a)                          # reverse pass
Lw, Lb, Lx = Lz * x, Lz, Lz * w
def loss(w, x, b): return (1 / (1 + np.exp(-(w * x + b))) - t)**2
d = 1e-6
print(Lw, (loss(w + d, x, b) - loss(w - d, x, b)) / (2 * d))     # each pair should agree
print(Lx, (loss(w, x + d, b) - loss(w, x - d, b)) / (2 * d))
print(Lb, (loss(w, x, b + d) - loss(w, x, b - d)) / (2 * d))
```

### 5. Vectors on the nodes

Nodes can be vectors. Then the local derivative is a Jacobian, and the adjoint of a vector node is a vector of the same length.

> **Proposition 6.25 (Vector-Jacobian product).** Let $g:U\to\mathbb{R}^m$ be differentiable at $x\in U\subseteq\mathbb{R}^n$, let $\ell$ be a real function differentiable at $y=g(x)$, and let $\bar y=\nabla\ell(y)$. Then the adjoint of $x$ in $f=\ell\circ g$ is
>
> $$\bar x=J_g(x)^\top\,\bar y.$$
>
> If $g$ applies a differentiable function $\phi$ to each entry, this is $\bar x_i=\bar y_i\,\phi'(x_i)$.

*Proof.* The first formula is the gradient of a composite (Week 5, Day 2): $\nabla(\ell\circ g)(x)=J_g(x)^\top\nabla\ell(g(x))$. For an elementwise map $J_g$ is diagonal (Proposition 6.8), and a diagonal matrix times $\bar y$ multiplies entry by entry. $\square$

In a graph with vector nodes and a scalar output, Theorem 6.20 holds with each term replaced by $J^\top\bar c$, by the same proof. When $J$ has structure you never need to store it as a matrix. For $\phi=\tanh$ at $x=(0,1)^\top$ with $\bar y=(2,3)^\top$: $\bar x=(2\cdot1,\;3\cdot(1-\tanh^2 1))\approx(2,\;1.2599)$.

### 6. Why backwards: counting multiplications

The chain rule says that the Jacobian of a composition is a product. Matrix multiplication is associative, so you may multiply in either order, but the costs differ.

> **Proposition 6.26 (Cost of the two orders).** Let $J_1,\dots,J_K$ be $n\times n$ matrices and $r$ a $1\times n$ row, and compute $r\,J_K\cdots J_1$ with the schoolbook product. Multiplying from the left, $(\cdots((rJ_K)J_{K-1})\cdots)J_1$, costs $Kn^2$ multiplications. Forming the matrix $J_K\cdots J_1$ first and then multiplying by $r$ costs $(K-1)n^3+n^2$.

*Proof.* Multiplying an $a\times b$ matrix by a $b\times c$ matrix costs $abc$ multiplications (Week 2, Day 4). From the left, each of the $K$ steps is a $1\times n$ row times an $n\times n$ matrix, $n^2$ multiplications. In the other order there are $K-1$ products of $n\times n$ matrices, $n^3$ each, and one row times matrix, $n^2$. $\square$

Take $f=\ell\circ g_2\circ g_1$ with $g_1,g_2$ mapping $\mathbb{R}^n$ to $\mathbb{R}^n$, so that $J=J_3J_2J_1$ where $J_3$ is the row $1\times n$. Multiplying left to right, from the output end, is **reverse mode**: $2n^2$. Multiplying right to left, from the input end, is **forward mode**: $n^3+n^2$. For $n=1000$ that is $2{,}000{,}000$ against $1{,}001{,}000{,}000$.

The reverse order never multiplies two $n\times n$ matrices together. It carries a single row backwards, which is the transposed adjoint. That is the structural reason why a loss with a million parameters can be differentiated at about the cost of a few forward passes. Forward mode is the better order when there are few inputs and many outputs.

### 7. The procedure

1. Name every intermediate value, draw the graph, and count the outgoing arrows of each node.
2. Forward pass: compute and **store** every value (the reverse pass needs them).
3. Set $\bar f=1$.
4. Visit the nodes in reverse order. For each node, add $\bar c\,\partial c/\partial s$ over its children.
5. Read off the adjoints of the inputs. Check one of them with a central difference.

## Today's work

<!-- plan:start -->
**Watch:** W06V4. **Read:** W06R3 and W06R1 (section 2, pp. 5-7). Practice: backward pass by hand for the function below.

**Task.** Let $f(x,y)=x^3(x-y)$ at $(x,y)=(2,1)$. (a) Build the graph $a=x-y$, $b=x^3$, $f=ab$ and compute the forward values. (b) Run the reverse pass: find $\partial f/\partial b$, $\partial f/\partial a$, then $\partial f/\partial x$ and $\partial f/\partial y$. (c) Check against $f=x^4-x^3y$ differentiated directly. (d) Why does $x$ receive two contributions?

**Check.** (a) $a=1$, $b=8$, $f=8$. (b) $\partial f/\partial b=a=1$, $\partial f/\partial a=b=8$; $\partial f/\partial x=1\cdot3x^2+8\cdot1=12+8=20$; $\partial f/\partial y=8\cdot(-1)=-8$. (c) $4x^3-3x^2y=32-12=20$ and $-x^3=-8$. (d) $x$ feeds two nodes ($a$ and $b$), and the reverse pass adds the contributions from both paths.

**Keep:** The reverse pass as "local derivative times upstream gradient, summed over paths".
<!-- plan:end -->

## Practice with solutions

Work each problem on paper before opening the solution.

**A1 (routine).** Let $f(x,y)=(x+y)(x-y)$ and run the reverse pass at $(3,1)$ using the nodes $p=x+y$, $q=x-y$, $f=pq$. Check against $f=x^2-y^2$.

<details markdown="1">
<summary>Solution</summary>

Forward: $p=4$, $q=2$, $f=8$. Reverse: $\bar f=1$; $\bar p=q=2$; $\bar q=p=4$. Both $x$ and $y$ feed both $p$ and $q$:
$$\bar x=\bar p\cdot1+\bar q\cdot1=6,\qquad\bar y=\bar p\cdot1+\bar q\cdot(-1)=2-4=-2.$$
Direct: $f=x^2-y^2$ gives $(2x,-2y)=(6,-2)$. They agree.

</details>

**A2 (routine).** Let $f(x,y)=\ln\big(1+e^{xy}\big)$. Use the nodes $s=xy$, $t=e^s$, $u=1+t$, $f=\ln u$ and find $\partial f/\partial x$ and $\partial f/\partial y$ at $(1,2)$.

<details markdown="1">
<summary>Solution</summary>

Forward: $s=2$, $t=e^2\approx7.3891$, $u\approx8.3891$, $f\approx2.1269$. Reverse: $\bar u=1/u\approx0.11920$; $\bar t=\bar u\cdot1\approx0.11920$; $\bar s=\bar t\cdot e^s=t/(1+t)\approx0.88080$, which is $\sigma(2)$. Then $\bar x=\bar s\cdot y\approx1.7616$ and $\bar y=\bar s\cdot x\approx0.8808$. Direct check: $\partial f/\partial x=\dfrac{ye^{xy}}{1+e^{xy}}=2\sigma(2)\approx1.7616$.

</details>

**B1 (standard: a ReLU neuron with two inputs).** A neuron computes $z=w_1x_1+w_2x_2+b$, $a=\operatorname{relu}(z)$, $L=(a-t)^2$. Take $w=(1,-2)^\top$, $x=(3,1)^\top$, $b=0.5$, $t=2$. Find all derivatives of $L$ by the reverse pass. Then repeat with $b=-2$.

<details markdown="1">
<summary>Solution</summary>

Forward: $z=3-2+0.5=1.5>0$, so $a=1.5$ and $L=0.25$. Reverse: $\bar a=2(a-t)=-1$. The ReLU passes the adjoint through since $z>0$: $\bar z=-1$. The sum node sends $\bar z$ to every term: $\bar b=-1$, and the product nodes give $\bar w=\bar z\,x=(-3,-1)^\top$ and $\bar x=\bar z\,w=(-1,2)^\top$.

With $b=-2$: $z=3-2-2=-1<0$, so $a=0$ and the ReLU blocks the adjoint: $\bar z=0$ and every derivative is $0$. A unit that is switched off passes no gradient, and its weights do not learn from this example.

</details>

**C1 (stretch: counting).** A loss $f$ is computed as $f=\ell\circ g_2\circ g_1$ with $g_1:\mathbb{R}^{20}\to\mathbb{R}^{50}$, $g_2:\mathbb{R}^{50}\to\mathbb{R}^{50}$ and $\ell:\mathbb{R}^{50}\to\mathbb{R}$. Give the shapes of the three Jacobians and count the multiplications for each order of the product $J_\ell J_2J_1$.

<details markdown="1">
<summary>Solution</summary>

$J_1$ is $50\times20$, $J_2$ is $50\times50$, $J_\ell$ is $1\times50$. Left to right: $J_\ell J_2$ costs $1\cdot50\cdot50=2500$ and gives $1\times50$; times $J_1$ costs $1\cdot50\cdot20=1000$; total $3500$. Right to left: $J_2J_1$ costs $50\cdot50\cdot20=50{,}000$ and gives $50\times20$; then $J_\ell$ times it costs $1\cdot50\cdot20=1000$; total $51{,}000$. Reverse mode is about $15$ times cheaper here, and the gap grows with the dimensions.

</details>

**D1 (find the error).** A student differentiates $f(x)=x\cdot x^2$ with the nodes $a=x^2$, $f=x\,a$ at $x=3$ and writes: "$\partial f/\partial x=a=9$." What is missing? Give the correct value and check it.

<details markdown="1">
<summary>Solution</summary>

$x$ has two outgoing arrows: directly into $f$, and into $a$. The student took only the direct path. Reverse pass: $\bar f=1$, $\bar a=x=3$, and $\bar x=\underbrace{\bar f\cdot a}_{\text{direct}}+\underbrace{\bar a\cdot2x}_{\text{through }a}=9+3\cdot6=27$. Check: $f=x^3$ and $f'=3x^2=27$.

</details>

**E1 (transfer: a shared parameter).** A model predicts $wx_k$ for two data points $x=(1,2)$ with targets $y=(2,3)$, and the loss is $f(w)=\tfrac12\sum_k(wx_k-y_k)^2$. Draw the graph with one node $w$ feeding two branches and find $\partial f/\partial w$ at $w=1$.

<details markdown="1">
<summary>Solution</summary>

Branch $k$: $r_k=wx_k-y_k$, then $f=\tfrac12(r_1^2+r_2^2)$. At $w=1$: $r=(-1,-1)$. Reverse: $\bar r_k=r_k$, and $w$ feeds both branches, so $\bar w=\sum_k\bar r_k\,x_k=(-1)(1)+(-1)(2)=-3$. Check: $f(w)=\tfrac12\big[(w-2)^2+(2w-3)^2\big]$ has $f'(w)=(w-2)+2(2w-3)=5w-8$, which is $-3$ at $w=1$. A parameter shared by several data points collects one contribution from each.

</details>

## Common mistakes

- **Missing a path.** A node with two outgoing arrows gets two terms. Count the arrows out of each node before you start; the sum of the terms is the adjoint.
- **Multiplying by the wrong forward value.** In a product node $c=ab$, $\bar a=\bar c\,b$ and $\bar b=\bar c\,a$: each input gets the *other* input. Write the local derivatives on the arrows first.
- **Running the pass in the wrong order.** An adjoint can be computed only after the adjoints of all its children are known. If you are stuck, you have visited a node too early.
- **Not storing the forward values.** The local derivatives depend on them (for example $\sigma'(z)=a(1-a)$ uses $a$). Without them, stored or computed again, the reverse pass cannot run.
- **Treating the ReLU as always passing gradient.** Where the input is negative the derivative is zero, and the adjoint stops there.

## Why it matters

Reverse mode is the algorithm behind training: one forward pass and one backward pass give the derivative of a scalar loss with respect to every parameter, at a small multiple of the cost of the forward pass (Train). The need to store the forward values is why training takes much more memory than running the same network (Train, HW). The same graph idea differentiates the simulators used for planning and system identification (Sim, Rob).

## Self-test

1. In $c=ab$, what do $\bar a$ and $\bar b$ receive in terms of $\bar c$?
2. A node feeds three later nodes. How many terms does its adjoint have?
3. What is the adjoint of the output node, and why?
4. For an elementwise map with derivative $\phi'$, how is $\bar x$ computed from $\bar y$?
5. For a scalar loss, why is the reverse order of the Jacobian product cheaper than the forward order?

<details markdown="1">
<summary>Answers</summary>

1. $\bar c\,b$ and $\bar c\,a$.
2. Three, one per outgoing arrow, added together.
3. $\bar f=1$, because $\partial f/\partial f=1$; it starts the pass.
4. $\bar x_i=\bar y_i\,\phi'(x_i)$, an elementwise product.
5. The loss is scalar, so the leftmost factor is a row. Multiplying from the left keeps a row (a vector) at each step instead of forming full matrices.

</details>

## Teacher's notes

<details markdown="1">
<summary>Teacher's notes</summary>

**Emphasise.** One rule: upstream times local, summed over uses. Everything else (sums, products, nonlinearities, shared parameters) is that rule with a different local derivative. The ordering (children before parents) is the second idea.

**Board plan (about 25 minutes).** Draw Figure 6.3 by hand, with the nodes in a row. Write the forward values above the nodes, then fill the adjoints below from right to left, saying the rule aloud at each node. Pause at $y$ and ask how many arrows leave it.

**Ask.** "What would $\bar y$ be if we forgot the arrow from $y$ to $v$?" Let students compute it ($48$) and see that it disagrees with the direct derivative. "Why can't we compute $\bar x$ first?"

**Spot the misconception.** Students who write one term for a node with two uses. Have them count outgoing arrows for each node on their own graph. Students who forget to store forward values redo the arithmetic at the end; praise the table of values.

**If time is short.** State Theorem 6.20 and Corollary 6.21 and skip the proof of the theorem. Do A1, B1 and D1. Present section 6 as a worked count and leave C1 as reading.

</details>

## Go further

- Draw the graph of $f(x)=\sin(x)\,x^2$ and compute $f'$ at $x=1$ by the reverse pass. Compare with the product rule.
- Forward mode carries, with each value, its derivative with respect to one chosen input. Run it on Example 1 for the input $x$ and for the input $y$, and count the passes needed to get both derivatives, compared with the single reverse pass.
- Show that the adjoint of an average $m=\tfrac1k\sum_ia_i$ is $\bar a_i=\bar m/k$ for every $i$, and say what that means for a mean loss over a batch.
