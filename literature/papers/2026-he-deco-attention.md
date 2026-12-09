# DeCo-Attention: Decompose to Compensate for Low-Precision Attention

- Citation key: `he2026decoattention`.
- Authors: Yuhang He; Harrison Zhang; Fanrong Li; Chang Liu; RuQing G. Xu; Perkz Zheng; Zhenhua Wang; Rajeev Rao; Mengdi Wang; Sharan Chetlur; Jun Yang.
- Version: arXiv2611.32035v1,24 November2026; preprint.
- Source: [primary text](https://arxiv.org/html/2611.32035v1).
- Reviewed: 2026-12-09; Sections3.1–3.3, especially Equations1–6. Appendix proofs and implementation not independently audited.

## Mechanism and comparison boundary

Approximates first-order query/key rounding errors along principal directions.
Appended operand channels let the same NVFP4 matrix product compute scores
and both correction terms. Thus correction through extended reduction channels
is concrete prior art, not merely a broadly similar title.

The basis is estimated online per head from sampled query/key Gram matrices
and an eigendecomposition. A fused pass rotates, quantizes and projects tokens.
This is not offline per-model calibration, and its preparation is not free.

The method neglects second-order residual products and uses assumptions about
directional error energy. Compensation channels are also quantized. The reviewed
mechanism does not establish a deterministic task-error certificate or free
FP8-scale compatibility on another array. Account preprocessing, extended
dimensions and memory traffic before claiming a hardware-specific advantage.
