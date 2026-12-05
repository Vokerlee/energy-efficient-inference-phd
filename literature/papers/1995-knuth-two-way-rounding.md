# Two-Way Rounding

- Citation key: `knuth1995twoway`.
- Author: Donald E. Knuth.
- Publication: SIAM Journal on Discrete Mathematics 8(2),281–290,1995; DOI10.1137/S0895480194264757.
- Source: [versioned primary text](https://arxiv.org/html/math/9504228v1); [publisher metadata](https://epubs.siam.org/doi/abs/10.1137/S0895480194264757).
- Reviewed: 2026-12-06. **Full-text focused reading**, initial rounding lemma, flow construction, and discussion of bipartite matching. Numerical experiments were not reproduced.

## Mechanism and relevance

Rounding entries to their neighboring integers can simultaneously control partial sums in two orderings. The constructive proof uses an integral flow. Integer partial sums are preserved exactly by the floor/ceil property. Ordering a matrix by rows and by columns therefore gives a known route to preserving integral row and column totals.

A small exhaustive binary-mask search is one possible implementation of the corresponding finite margin constraints. It does not introduce a new existence theorem, and does not inherit the author's particular discrepancy-optimal algorithm or runtime analysis.

## Comparison boundary

The paper does not study neural networks, Winograd transforms or hardware activation policies. Applying known rounding to compatible convolution weights remains an engineering proposal whose approximation error and execution cost require measurement. Offline enumeration over prepared weights must not be presented as a lightweight live controller. A spatial-kernel squared-error objective is distinct from the paper's partial-sum discrepancy objective.
