# Graded Projection Recursion: Corrections, Obstructions, and Conservative Approximate Matrix Multiplication

- Citation key: uhlmann2026conservativeamm.
- Author: Jeffrey Uhlmann.
- Version: arXiv:2511.11988v5, revised 11 May 2026; first version 2025.
- Source: [primary text](https://arxiv.org/html/2511.11988v5).
- Reviewed: 2026-12-11, focused Section 1 replacement map, Sections 5.1–5.3, 5.5 and 5.7; other obstruction/proof/application sections unaudited.

## Mechanism and comparison boundary

Version 5 withdraws the earlier exact dense-multiplication theorem.
Its replacement computes protected left/right product components exactly
and approximates the complementary residual. Skinny-product costs and
conditional unbiasedness after subspace selection are explicit.

Protecting queries or means before residual approximation is established
prior art. Exact represented-algebra constraints can leak after dense finite
rounding; they are not bitwise equivalence to a device GEMM. Low residual
energy, setup, materialization and supported queries must justify the total
cost. No neural controller, hardware result or universal acceleration follows.
