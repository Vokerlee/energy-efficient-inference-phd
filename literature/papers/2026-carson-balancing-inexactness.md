# Balancing Inexactness in Mixed Precision Matrix Computations

- Citation key: `carson2026balancinginexactness`.
- Author: Erin Claire Carson.
- Version: arXiv:2602.04348v1, 4 February 2026.
- Source: [primary text](https://arxiv.org/html/2602.04348v1).
- Reviewed: 2026-12-11. Focused reading of Sections 1, 3, 5.1–5.3 and 6; underlying cited proofs, algorithms and experiments not reproduced.

## Mechanism and relevance

Discusses jointly choosing numerical precision and other approximations.
Examples include sparse approximate inverse construction, single-pass Nyström
approximation and hierarchical low-rank storage. Their admissible arithmetic
errors depend on approximation tolerances and conditioning. Section 5.2 places
the dominant matrix product in lower precision; Section 5.3 treats both stored
representation error and subsequent computation.

This establishes error balancing as an existing scientific principle. Merely
combining quantization with sparsity or low rank is not a sufficient novelty
claim. It motivates stating the actual accuracy objective before optimizing
an isolated tensor-error gate.

## Transfer boundary

The examples have specific numerical assumptions, and several simplified
precision-selection expressions are explicitly heuristic. They do not provide
a calibration-free live activation controller, a neural task-quality guarantee
or a systolic energy measurement. A useful extension needs its own observation
model, interacting error terms, finite arithmetic and complete data-path cost.
