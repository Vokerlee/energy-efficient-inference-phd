# A survey of the algorithmic aspects of modular decomposition

- Citation key: `habib2010modular`.
- Authors: Michel Habib; Christophe Paul.
- Publication: *Computer Science Review* 4(1), 41–59, 2010.
- DOI: [10.1016/j.cosrev.2010.01.001](https://doi.org/10.1016/j.cosrev.2010.01.001).
- Inspected source: [arXiv0912.1457v1](https://arxiv.org/html/0912.1457v1),
  submitted 8 December 2009, titled *A Survey on Algorithmic Aspects of Modular Decomposition*.
- Reading: Sections 2.3 and 4.1–4.2, reviewed 12 December 2026.
  Other decomposition algorithms and weighted generalizations were not audited.

## Established apparatus

A graph module has uniform adjacency to each external vertex; its internal
graph can remain nonuniform. The inspected presentation uses simple,
undirected, loopless graphs. Section 4 describes partition refinement,
including its use for twin classes. Algorithm 2 and Theorem 9 provide a
coarsest modular refinement with `O(n+m log n)` complexity for that model.
The survey connects the refinement strategy to automaton minimization.

## Use and boundary

Coordinate aggregation based on interchangeable numerical roles has an
established combinatorial comparison. For a symmetric receiving-error matrix,
invariance under every transposition inside a proposed group additionally
constrains diagonal and internal entries. An arbitrary module is therefore
not automatically a sufficient group for first/second source moments.

Do not present twin-class discovery or coarsest partition refinement as
new apparatus. Equally, the stated simple-graph complexity does not by itself
price exact weighted Gram preparation, finite comparison precision, live
residual observation, data routing or an approximate numerical tolerance.
