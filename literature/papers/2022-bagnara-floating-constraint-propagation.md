# Correct Approximation of IEEE 754 Floating-Point Arithmetic for Program Verification

- Roberto Bagnara, Abramo Bagnara, Fabio Biselli, Michele Chiari, Roberta Gori.
- Constraints 27, 29–69 (2022); [DOI](https://doi.org/10.1007/s10601-021-09322-9).
- [Primary v2](https://arxiv.org/pdf/1903.06119v2), 28 October 2021.
- Reviewed 2026-12-13: Section 4.1, Algorithm 1/Theorem 1 statement and opening proof, Section 6. Remaining proofs, implementation and experiments not audited.

## Established apparatus

Direct and inverse propagation narrow floating-point variable intervals while
preserving feasible solutions. Correctness and optimality are different
properties. The addition projection handles uncertainty in rounding modes.
The conclusion distinguishes local filtering from global constraint solving
and discusses splitting intervals when propagation stalls.

## Research boundary

Generic floating-point constraint propagation and interval splitting are prior
art. A query-specific dominant representative set can deliberately discard
feasible states while preserving a worst monotone score; that is a different
contract from solution-preserving filtering. This distinction establishes
neither priority nor practical benefit. Compare the
[codec error analysis](2019-diffenderfer-zfp-error-analysis.md).
