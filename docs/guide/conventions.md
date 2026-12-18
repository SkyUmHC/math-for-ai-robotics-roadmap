# Conventions and resource use

<a id="guide-mathematical-conventions"></a>

## Mathematical conventions

Use column vectors and column gradients unless a resource explicitly states another convention. The Markov-chain example uses row distributions with row-stochastic transition matrices. Translate the layout before multiplying. Natural logarithms give information quantities in nats.

For continuous Fourier calculations use frequency $f$ in hertz and the kernel $e^{- 2\pi ift}$. Some resources use angular frequency $\omega = 2\pi f$ and $j = i$. Their inverse-transform normalization differs. State the convention before comparing formulas. The DFT here uses a negative forward exponent and inverse scaling $\frac{1}{N}$; the normalised version used in Week 17 puts $\frac{1}{\sqrt N}$ on both the forward and the inverse transform, which makes it an orthonormal change of basis. Machine epsilon is written $\epsilon=2^{-52}$ (the spacing above $1$) and unit roundoff $u=2^{-53}$; sources differ on which they call "machine epsilon".

<a id="guide-daily-resources-and-practice"></a>

## Daily resources and practice

Each week has a resource table, a solved-practice paragraph, and six daily sessions. Resource IDs use V for videos, R for readings, and E for example sources; a repeated ID means continue or review the specified portion, not repeat the whole resource. Each day lists what to watch, what to read, the task, a worked answer to check against, and what to keep in the notes.

Where a full lecture contains later technical topics, the resource record gives the portion to watch and, when known, where to stop. Time marks taken from captions are approximate and are labelled as such.

The written output is the study task to retain: a calculation, a derivation, a graph, or an explanation supported by equations. An optional calculator or small numerical script can check arithmetic after the mathematical setup is written down.
