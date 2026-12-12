# Monadic refinements for relational cost analysis

- Citation key: `radicek2018monadic`.
- Authors: Ivan Radiček; Gilles Barthe; Marco Gaboardi; Deepak Garg; Florian Zuleger.
- Proceedings of the ACM on Programming Languages 2, POPL, article 36, 2018,
  32 pages; DOI: 10.1145/3158124.
- [Primary author paper](https://www.radicek.com/papers/popl18.pdf).
- Reviewed 13 December 2026: introduction, Section 5 judgments, selected
  two-sided/one-sided rule explanations, `R-SPLIT`, and Theorem 5.1 statement.
  Complete metatheory, embeddings, later examples and artifact not audited.

## Established expressive baseline

The system combines functional relations and relative costs using higher-order
refinements and a cost monad. One-sided rules handle dissimilar expressions;
relational matching considers cross-constructor cases. Unary fallback is
available, but it does not define the entire expressive limit of relational
cost analysis.

Post-divergence numerical continuations therefore cannot be declared missing
from existing formalism merely because the older RelCost switch loses a
relation. A useful numerical certificate still needs sound arithmetic/input
relations and an affordable derivation. No native tensor implementation,
controller-specific bound, physical energy model or automatic proof cost
was validated by this reading.
