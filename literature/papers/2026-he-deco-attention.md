# DeCo-Attention: Decompose to Compensate for Low-Precision Attention

- Citation key: `he2026decoattention`.
- Authors: Yuhang He; Harrison Zhang; Fanrong Li; Chang Liu; RuQing G. Xu; Perkz Zheng; Zhenhua Wang; Rajeev Rao; Mengdi Wang; Sharan Chetlur; Jun Yang.
- Version: arXiv2611.32035v1,24 November2026; preprint.
- Source: [primary text](https://arxiv.org/html/2611.32035v1).
- Reviewed: 2026-12-09; Sections3.1–3.3, especially Equations1–6. Focused revisit of AppendixD.1–D.3 added below; complete appendix proofs and implementation not independently audited.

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

## Focused revisit: probability generation and rescaling, 2026-12-09

I-ExpCast forms an approximate FP16 bit pattern before the final low-bit
conversion, improving subnormal handling over the original ExpCast. It remains
an approximation; common factors cancel only with the corresponding row-sum
semantics. The lazy row-base threshold trades rescaling work against dynamic
range and underflow; the reported kernels choose a fixed operating threshold.

AppendixD.2 uses output columns for sums and periodic BF16 products for mean
restoration. Those lanes and products are paid on a fixed-width array; vector
restoration may have another cost. FP8 and NVFP4 summation paths differ, so
their denominator semantics must be checked separately. PTX counts and GPU
timings do not establish another architecture's cycle or energy cost.
