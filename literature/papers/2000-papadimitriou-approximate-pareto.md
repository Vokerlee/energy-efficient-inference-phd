# On the Approximability of Trade-offs and Optimal Access of Web Sources

- Citation key: `papadimitriou2000tradeoffs`.
- Authors: Christos H. Papadimitriou; Mihalis Yannakakis.
- FOCS2000,86–92; [DOI](https://doi.org/10.1109/SFCS.2000.892068).
- [Primary PDF](https://www.cs.purdue.edu/homes/yexiang/courses/18fall-cs590/papers/papadimitriou2000.pdf).
- Reviewed12December2026: Section2 through Theorem1 and its proof, with
  the distinction between existence and efficient construction. Later
  construction algorithms and web-access results were not audited.

## Mechanism and assumptions

Theorem1 establishes a succinct multiplicative approximation of a Pareto
curve for a fixed number of positive, suitably bounded objectives. Its proof
uses geometric coordinate bins and keeps representatives from occupied
regions. The dependence on objective dimension matters: fixed dimension
is part of the compactness argument.

Existence of a small approximate set does not automatically supply an
efficient construction for every implicit feasible region. That is a
separate computational question in the paper.

## Use and boundary

Multiplicative binning of static summary coordinates and preservation of
monotone objectives through approximate dominance are existing tools. They
cannot be presented as a new compression paradigm merely by naming tensor
metadata as the points. A specialized result still needs a useful error or
cost guarantee, realizable data availability and a stated numerical model.

This focused theorem does not price physical metadata accesses or establish
outward arithmetic for norm bins. Neither minimal summary size nor an optimal
hardware policy follows from it alone.
