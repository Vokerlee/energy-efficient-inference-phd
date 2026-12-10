# Radius of information for two intersected centered hyperellipsoids and implications in optimal recovery from inaccurate data

- Citation key: `foucart2024radius`.
- Authors: Simon Foucart; Chunyang Liao.
- Publication: Journal of Complexity 83 (2024), 101841; DOI 10.1016/j.jco.2024.101841.
- Sources: [author manuscript, v3](https://foucart.github.io/publi/OR_L1Noise_v3.pdf); [publisher](https://doi.org/10.1016/j.jco.2024.101841).
- Reading: full-text focused, introduction and Section 2, especially Theorem 1 and Lemma 2, 2026-12-10; results unreproduced.

## Mechanism and relevance

A prescribed linear observation map and a prior model set determine the smallest possible worst-case error of recovering a linear quantity. For an intersection of two centered hyperellipsoids, the paper constructs optimal linear recovery through constrained regularization with semidefinite preparation.

Its nullspace lower bound explains why observed responses leave uncertainty in unobserved directions. This supplies established mathematics for assessing information sufficiency before proposing an adaptive-precision rule.

## Transfer boundary

The result concerns recovery under explicit model-set and linearity assumptions. It does not construct a low-cost activation controller, prove neural-task accuracy, or include streaming hardware costs. The two-quadratic-constraint result must not be extended to arbitrary intersections without justification. Observation-restricted inference and nullspace arguments are prior art; any new contribution needs a more specific decision problem and constructive result.
