# Extended formulations for binary optimal control problems

- Citation key: `buchheim2025binaryextended`.
- Author: Christoph Buchheim.
- Publication: Mathematical Programming 213, 1039–1062, 2025; online 12 November 2024; DOI 10.1007/s10107-024-02162-4.
- Source: [open primary publisher text](https://link.springer.com/article/10.1007/s10107-024-02162-4).
- Reviewed 14 December 2026: Introduction, Section 3 formulation/compatibility definitions, Section 5 dwell constraints and Theorem 5.1 with local proof discussion; later general switching-point hardness proofs and computational work not audited or reproduced.

## Established apparatus and transfer boundary

Small convex-hull formulations for dwell constraints already exist, including
their finite-dimensional foundations. Compatibility with discretization has
explicit restrictions; the discussed refinement may be pseudopolynomial.

This is a strong prior for optimizing signed resource scores over admissible
mode histories. Such optimization is not a new inference principle. A native
numerical application must first derive the actual history language from its
rounding, source encoder, initialization and sampling semantics. A dwell bound
alone need not characterize that language. The paper does not establish those
numerical premises or an AI-device energy estimate.
