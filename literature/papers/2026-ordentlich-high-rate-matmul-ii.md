# High-Rate Quantized Matrix Multiplication II

- Citation key: `ordentlich2026highratematmuliitwo`.
- Authors: Or Ordentlich; Yury Polyanskiy.
- Version: arXiv2605.13768v2,8June2026; distinct from [Part I](2026-ordentlich-high-rate-matmul.md).
- Source: [pinned primary](https://arxiv.org/html/2605.13768v2).
- Reviewed:13December2026. Focused Introduction, SectionII setup/II-A and opening II-C; WaterSIC algorithm and full information-theoretic proofs not audited, experiments not reproduced.

## Mechanism and comparison boundary

Studies calibrated weight-only quantization under a covariance-weighted
mean-square objective. Reverse waterfilling allocates rate across coordinates;
the covariance-aware encoder and covariance-oblivious decoder have different
information constraints. The paper explicitly distinguishes expensive offline
weight encoding from the stringent online cost of activation encoding.

Its stated execution setting dequantizes compressed weights before a
full-precision matrix multiplication. Thus storage-rate savings do not by
themselves establish narrower native arithmetic, fewer systolic issues or
target energy savings. High-rate expected distortion is also different from
a finite-word, per-input certificate for an adaptive controller.

This is existing rate-allocation and encoder/decoder information theory,
including explicit attention to online information costs. A live activation
implementation must supply its own causal statistics, coding costs and native
execution contract; those obligations are not evidence of absent prior theory.
