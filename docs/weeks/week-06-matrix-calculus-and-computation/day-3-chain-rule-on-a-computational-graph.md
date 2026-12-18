# Day 3: Chain Rule on a Computational Graph

<!-- plan:start -->
**Watch:** W06V4. **Read:** W06R3 and W06R1 (section 2, pp. 5-7). Practice: backward pass by hand for the function below.

**Task.** Let $f(x,y)=x^3(x-y)$ at $(x,y)=(2,1)$. (a) Build the graph $a=x-y$, $b=x^3$, $f=ab$ and compute the forward values. (b) Run the reverse pass: find $\partial f/\partial b$, $\partial f/\partial a$, then $\partial f/\partial x$ and $\partial f/\partial y$. (c) Check against $f=x^4-x^3y$ differentiated directly. (d) Why does $x$ receive two contributions?

**Check.** (a) $a=1$, $b=8$, $f=8$. (b) $\partial f/\partial b=a=1$, $\partial f/\partial a=b=8$; $\partial f/\partial x=1\cdot3x^2+8\cdot1=12+8=20$; $\partial f/\partial y=8\cdot(-1)=-8$. (c) $4x^3-3x^2y=32-12=20$ and $-x^3=-8$. (d) $x$ feeds two nodes ($a$ and $b$), and the reverse pass adds the contributions from both paths.

**Keep:** The reverse pass as "local derivative times upstream gradient, summed over paths".
<!-- plan:end -->
