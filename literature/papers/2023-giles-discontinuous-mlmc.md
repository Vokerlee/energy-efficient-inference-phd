# MLMC techniques for discontinuous functions

- Citation key: `giles2023discontinuousmlmc`.
- Michael B. Giles. arXiv:2301.02882v2, 4 September 2023.
- [Primary v2](https://arxiv.org/html/2301.02882v2).
- Reviewed 15 December 2026: Introduction/Sections 1.1–1.2, Section 2,
  Section 4 and Section 7 discussion. Related works cited there were not
  thereby independently read; complete proofs and experiments not reproduced.

## Existing apparatus and transfer boundary

Discontinuous output quantities, slower correction-variance decay and rare
nonzero corrections are established concerns. Reviewed remedies include
smoothing, conditional expectation and adaptive sampling. Smoothing changes
the target unless its bias is controlled; conditional expectation requires
an appropriate conditional law and a computable expectation. These premises
cannot be supplied by pretending native rounding is random. The relevant
observable for comparing policies is their difference, with its own
regularity and exact-boundary behavior. This review is a baseline rather
than evidence of a new AI-simulation framework.
