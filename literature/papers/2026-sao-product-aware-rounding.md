# Product-Aware Deterministic Rounding for Quantized Matrix Multiplication

- Citation key: `sao2026productrounding`.
- Authors: Piyush Sao; Narasinga Miniskar; Pedro Valero-Lara; Keita Teranishi; Sudip Seal.
- Version: arXiv2609.31641v1, 2026.
- Source: [primary text](https://arxiv.org/html/2609.31641v1).
- Reading: Sections 3, 5, 6.1 and 8, Algorithms 1–2 and conditional Appendix A.2; refreshed 2026-12-12. Proofs and experiments not independently reproduced.

## Mechanism and comparison boundary

After fixing grids and clipping, dynamic activation rounding minimizes
receiving-product error through null-space reduction and conditional-expectation
completion. Its guarantee is additive relative to the admissible optimum.
Exact optimization is hard even at rank one with binary-encoded coefficients;
this is not a hardness claim for every fixed hardware alphabet. Zero-optimum
instances also preclude a general finite multiplicative approximation unless
P equals NP.

Separate low ranks do not guarantee that one activation copy serves every
output block well. The Hadamard counterexample and reuse discussion explicitly
require joint receiving geometry. Appendix A.2 additionally requires a bound
on the same rounding output's tail second moment; independent-dither variance
cannot simply be imported.

The direct implementation pays rank/SVD and optimization work. Accuracy
guarantees do not establish kernel throughput. Multiple activation copies
relax the reuse constraint but add generation, residency and routing costs;
that relaxation alone is not a new rounding algorithm or demonstrated benefit.
