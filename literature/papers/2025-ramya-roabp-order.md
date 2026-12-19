# On the Hardness of Order Finding and Equivalence Testing for ROABPs

C. Ramya and Pratik Shastri. [FSTTCS 2025, Section 5](https://drops.dagstuhl.de/storage/00lipics/lipics-vol360-fsttcs2025/html/LIPIcs.FSTTCS.2025.49/LIPIcs.FSTTCS.2025.49.html).

Theorem 25 reduces a layout problem to choosing a variable order for
an exact polynomial representation. For the edge polynomial augmented
with a square for every variable, Claim 26 splits a coefficient matrix
at a nontrivial cut into three degree blocks. The mixed block contributes
the adjacency cut rank over the chosen field. The other two blocks each
contribute one. This gives a precise baseline for ordering quadratic
interactions.

The width here counts algebraic computation paths at a layer. An
arithmetic path can carry a field element. A deterministic controller
receiving one digit of a reduction at a time has to encode that element,
can merge answers inside a tolerance band and has to update the encoding.
The rank identity alone gives no conversion to its worst-case bit budget.
The hardness result does not transfer by identifying the two widths.

Reading scope was the abstract and the construction of Theorem 25,
especially Claim 26, in the proceedings text. No assessment of other
reductions in the paper.
