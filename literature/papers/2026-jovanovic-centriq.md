# CentriQ: Calibration-Free Quantization of Diffusion Transformers via Exact Mean Centering

- Citation key: `jovanovic2026centriq`.
- Authors: Nataša Jovanović; Mathieu Salzmann; Saqib Javed.
- Version: arXiv2610.06260v1,5October2026.
- Source: [primary text](https://arxiv.org/html/2610.06260v1).
- Reviewed: 2026-12-07. Focused primary reading, Sections4.1–4.3/AppendixC.5; not reproduced.

## Mechanism and comparison boundary

Centers current tokens before rotation and quantization. A scalar mean times
precomputed **original-weight** row sums restores the removed component, bypassing
both quantizers. Live percentile-based ranges use shared constants; weight
fitting remains offline. Calibration-free therefore retains preparation work.

This is prior art for inexpensive mean/rank-1 correction without another large
product. Count reductions, quantile estimation, rotation, metadata and epilogue
service. Exact algebra does not establish bitwise finite-precision equivalence,
K256-group behavior, or target energy. Changed grouping or omitted rotation
would be an adapted component comparison, not reproduction of CentriQ.

Section 4.2, equations (4)–(6), rechecked on 21 December 2026 for the
[affine-format comparison](../../research/program/derivations/affine-baseline-equivalence.md).
The live mean and range statistic rule out describing this antecedent as
only offline recentering. It does not settle multi-reader compilation.
