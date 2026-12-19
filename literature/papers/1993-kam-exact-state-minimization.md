# A Fully Implicit Algorithm for Exact State Minimization

Timothy Kam, Tiziano Villa, Robert Brayton and Alberto Sangiovanni-Vincentelli.
[UCB/ERL M93/79, 1993](https://www2.eecs.berkeley.edu/Pubs/TechRpts/1993/Archive/ERL-93-79.pdf).

Section 3 distinguishes equivalence classes of a fully specified machine
from compatible sets of an incompletely specified machine. Compatible
sets may overlap. The minimization requires coverage of the original
states and closure under transitions induced by inputs.

For a controller with more than one legal response, a small collection of
compatible states can therefore fail to give valid transitions. Distinguish
a cover of machine states from the partition of input histories induced
by one deterministic implementation. The cost of computing observations
or encoding state needs its own specification.

Reading scope was the opening of Section 3 on compatibility and closure.
The implicit algorithm and experimental comparisons were not audited.
