# Day 1: Partial Derivatives and the Tangent-Plane Approximation

<!-- plan:start -->
**Watch:** W05V1 and W05V2. **Read:** the Session 26 and 27 reading PDFs (page counts not verified). Practice: Session 26 problems and solutions.

**Task.** Let $f(x,y)=x^2y+3y$. (a) Find $f_x$ and $f_y$. (b) Write the tangent-plane approximation at $(1,2)$. (c) Use it to estimate $f(1.1,1.9)$ and compare with the exact value. (d) What happens to the estimate if $x$ and $y$ move in a direction along which $f$ does not change to first order?

**Check.** (a) $f_x=2xy$, $f_y=x^2+3$. (b) $f(1,2)=8$, $f_x=4$, $f_y=4$, so $f\approx8+4(x-1)+4(y-2)$. (c) $8+0.4-0.4=8.0$; the exact value is $1.21\cdot1.9+5.7=7.999$, error $0.001$. (d) The estimate stays at $8$; such a direction is perpendicular to the gradient $(4,4)$, for example $(1,-1)$.

**Keep:** The tangent-plane formula and the sentence "partial derivatives are the slopes along the axes".
<!-- plan:end -->
