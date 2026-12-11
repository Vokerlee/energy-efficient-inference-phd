# MatMoE: Matryoshka Mixture-of-Experts with Dynamic Mixed-Precision Quantization for Efficient Inference

- Citation key: `wei2026matmoe`.
- Authors: Renjie Wei; Haochen Huang; Chuyu Qiu; Jinqi Wen; Dehao Xu; Meng Li.
- Version: arXiv:2611.01704v1, 1 November 2026; record reports ICCAD 2026 acceptance.
- Sources: [record](https://arxiv.org/abs/2611.01704); [primary text](https://arxiv.org/html/2611.01704v1).
- Reviewed: 2026-12-11. Focused Sections 4.2–4.5, 5.1 and GPU-cost paragraph in 5.3; artifacts and measurements not reproduced.

## Mechanism and comparison boundary

Prepared nested weight quantization supports live expert precision selection
from routing scores. Threshold search uses calibration scores and a target
average precision. Floor-and-compensation avoids a rounding-bit fetch under
its residual-distribution model. CPU/GPU implementations use bitplanes;
GPU weights become INT8 before dp4a execution.

Intrinsic network signals already control precision here, despite prepared
thresholds. Compare numerical budgets and actual execution costs separately.
Section 5.1 retains maximum precision for compute-bound prefill; Section 5.3
attributes flat GPU precision costs to the implementation. Neither stored
bit-width nor routing importance establishes native MAC savings or a current
activation-error guarantee. Statistical compensation is not pointwise exactness.
