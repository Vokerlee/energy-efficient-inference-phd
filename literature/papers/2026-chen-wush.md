# WUSH: Near-Optimal Adaptive Transforms for LLM Quantization

- Citation key: `chen2026wush`.
- Authors: Jiale Chen; Vage Egiazarian; Roberto L. Castro; Torsten Hoefler; Dan Alistarh.
- Publication: ICML2026; arXiv:2512.00956v3,30May2026.
- Primary source: [full text](https://arxiv.org/html/2512.00956v3).
- Reviewed: 2026-12-01. Focus: Sections3 and5; full proof and all benchmark tables not audited.

## Contribution and comparison boundary

WUSH constructs non-orthogonal block transforms from weight and calibration
activation second moments, using Cholesky/SVD structure and Hadamard mixing.
Its adaptive terminology describes data-aware prepared transforms; applying
the transform and quantizing activations occur online. This distinction
prevents treating every runtime operation as a newly selected transform.

The GPU implementation fuses distinct dense block transforms with
quantization using a GEMM-equivalent CUTLASS kernel and a prepared layout.
Favorable GPU overhead does not make these extra products free on a small
array, especially if they compete with receiving GEMMs.

The method is a close comparator for output-aware block transforms and
calibration versus live adaptation. Before transfer to hardware, charge
second-moment preparation, transform residency, dense application,
quantization and physical K/N utilization. Claimed optimality depends on
its surrogate assumptions, not an unrestricted guarantee for every actual
network. Published benchmarks were not reproduced here.
