# Hutch++: Optimal Stochastic Trace Estimation

- Citation key: `meyer2021hutchplusplus`.
- Authors: Meyer, Raphael A.; Musco, Cameron; Musco, Christopher; Woodruff, David P.
- Publication: SOSA 2021, pages 142–155.
- Source: [publisher DOI](https://doi.org/10.1137/1.9781611976496.16); [author manuscript](https://pmc.ncbi.nlm.nih.gov/articles/PMC8553228/).
- Reviewed: 2026-11-15. Status: **full-text focused reading**.
- Reading focus: Sections 1.1–1.3, Eq. (1), Algorithm 1, and Theorem 1.1.
- Evidence: Trace estimators, probabilistic guarantees, and numerical comparisons.

## What it establishes

Reviews the Girard–Hutchinson estimator and improves its query complexity
using a low-rank variance-reduction step. The basic identity estimates a
matrix trace from independent zero-mean, unit-variance probe vectors.

## Relevance to our goals

Applying the identity to a fixed error matrix's Gram matrix estimates squared
Frobenius error from projected products. This is established mathematics.

## Limits and transfer conditions

The basic estimator is not Hutch++ itself. Small probe counts do not imply a
tight certificate, and changing the error matrix using estimator feedback
requires separate justification. Include projection and postprocessing costs.

## Explicit query and dependence boundary

Focused refresh, 2026-12-12: [arXiv v5 primary PDF](https://arxiv.org/pdf/2010.09649v5),
Sections 1.1–1.3, Algorithm 1 and Theorem 1. Proofs and experiments were not
reproduced. The algorithm builds Q from AS, then queries AQ and the projected
independent validation matrix. Its additional basis/projection work is explicit.

For A=EE^T, each A query contains both an E and an E^T application. A basis
built directly from ER instead is a rectangular range-finder variant, not a
literal implementation of Algorithm 1; its fixed-basis residual argument
does not automatically inherit Hutch++'s query-complexity guarantee. On an
accelerator, adjoint input rows, prepared forward columns and basis operations
can have different issue, programming and representation costs. Counting all
of them as interchangeable matrix-vector queries can hide those costs.
