# Expressive Power of Floating-Point Neural Networks with Arbitrary Reduction Orders and Inexact Activation Implementations

- Citation key: `park2026executionexpressivity`.
- Authors: Yeachan Park; Geonho Hwang; Wonyeol Lee; Sejun Park.
- Version: arXiv2605.28704v1,27May2026; preprint.
- Source: [primary text](https://arxiv.org/html/2605.28704v1).
- Reviewed14December2026: focused SectionsII-C–II-D and III-A–III-B, Definition1, Lemma2 and Theorem5 statements, and bounded-ulp scope in III-D. Complete proofs, construction size and experiments not independently audited or reproduced.

## Existing apparatus and boundary

This extends [the ICML2025 work](2025-hwang-floating-point-expressivity.md)
to arbitrary reduction orders and bounded-ulp activation implementations.
It defines floating-point affine execution explicitly and formulates
distinguishability and sufficient representation conditions under that model.
Execution-dependent representability therefore already has a formal framework.

The operator ordering, activation hypotheses, admissible domain and overflow
conditions are part of the results. Different orders are not interchangeable
numerical implementations merely because representability holds under each.
These are not certificates for a fixed trained network, native instruction
conformance or energy savings. Restricted retained-information and paid-query
questions still need their own formulation; generic execution-aware
distinguishability is insufficient novelty.
