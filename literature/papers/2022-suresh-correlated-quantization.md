# Correlated Quantization for Distributed Mean Estimation and Optimization

- Citation key: `suresh2022cq`.
- Authors: Ananda Theertha Suresh; Ziteng Sun; Jae Hun Ro; Felix Yu.
- Version: ICML 2022, PMLR 162:20856–20876.
- Sources: [official record](https://proceedings.mlr.press/v162/suresh22a.html); [primary PDF](https://proceedings.mlr.press/v162/suresh22a/suresh22a.pdf).
- Reviewed: 2026-12-09. **Focused full-text reading**: scalar quantizers, Algorithms 1–2 and their stated error guarantees. Optimization experiments not reproduced.

## Mechanism and boundary

Shared random permutations and stratified offsets coordinate client rounding
while retaining unbiased estimates. Mean-estimation error depends on input
dispersion; the multilevel construction also randomizes the grid. This is
substantial prior work on improving an aggregate by changing dependence
between quantization errors.

A positive-weight mean objective differs from a signed CFG combination, and
aggregate MSE differs from matching entire matrix-argument vectors. Neither
the distributed communication result nor scalar covariance intuition supplies
a hardware inference energy estimate. Compare the exact marginals, aggregate
coefficients, shared information and physical encoding before proposing a
new coordinated quantizer. Dependence itself is not a new contribution.
