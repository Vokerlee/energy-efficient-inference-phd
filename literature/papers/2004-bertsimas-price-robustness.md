# The Price of Robustness

- Citation key: `bertsimas2004robustness`.
- Authors: Dimitris Bertsimas; Melvyn Sim.
- Publication: Operations Research 52(1), 35–53, 2004.
- Source: [author PDF](https://www.mit.edu/~dbertsim/papers/Robust%20Optimization/The%20price%20of%20Robustness.pdf).
- Reading: focused Section 3, Proposition 1, Theorem 1 and its dual formulation, 2026-12-11; numerical results unreproduced.

## Mechanism and relevance

Budgeted uncertainty limits the total magnitude of bounded coefficient changes. Proposition 1 expresses its protection function as a box-constrained linear program: the largest coefficients receive full budget and at most one receives a fractional remainder. Theorem 1 uses the dual to retain a linear robust counterpart.

This is a classical foundation for bounding a weighted sum when only its nonnegative components' sum and maximum are observed. Prepared thresholds give valid affine upper bounds; keeping fewer thresholds trades metadata and decision work against conservatism. Neither this support construction nor its fractional-fill solution is a new quantization theorem.

The paper concerns robust optimization, not an activation-precision controller. Its separate probabilistic results require their stated assumptions; they do not supply a current-input stochastic-rounding guarantee, finite hardware arithmetic, or neural accuracy. Quantization-specific information loss, implementation cost and useful admission still need independent justification.
