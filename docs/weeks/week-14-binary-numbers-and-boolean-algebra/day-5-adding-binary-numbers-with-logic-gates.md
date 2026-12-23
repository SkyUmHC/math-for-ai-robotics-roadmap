# Day 5: Adding Binary Numbers with Logic Gates

<!-- plan:start -->
**Watch:** W14V5. **Read:** section 2.2.1 in W14R3.

**Task.** (a) A half adder adds two bits $A$ and $B$. Write its truth table and give the sum bit $S$ and the carry bit $C$ as Boolean expressions. (b) A full adder also takes a carry $C_{\text{in}}$. Give $S$ and $C_{\text{out}}$. (c) Add $0110_2$ and $0111_2$ bit by bit, showing each carry, and say what happens if the four-bit result is read as two's complement. (d) Compute $5-3$ in four bits with an adder, using the two's complement of $3$.

**Check.** (a) $S=A\oplus B$ and $C=A\land B$. (b) $S=A\oplus B\oplus C_{\text{in}}$; $C_{\text{out}}$ is the majority of $A$, $B$, $C_{\text{in}}$. (c) The result is $1101_2$, with carries out of bits $0$ to $3$ equal to $0,1,1,0$. As unsigned it is $13$; as two's complement it is $-3$, so $6+7$ overflows. (d) The two's complement of $0011$ is $1101$; $0101+1101=10010$, and dropping the carry leaves $0010=2$.

**Keep:** The two adder formulas and the sentence "subtraction is addition of the two's complement".
<!-- plan:end -->
