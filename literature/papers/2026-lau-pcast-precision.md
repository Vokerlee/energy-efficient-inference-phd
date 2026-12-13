# P-Cast Precision in FP8 Attention: Sink-Induced Collapse and the Optimality of S=2^8

- Citation key: `lau2026pcast`.
- Version: arXiv2606.06521v1,2June2026; preprint.
- Source: [primary text](https://arxiv.org/html/2606.06521v1).
- Focused review,13December2026: Sections2.1–2.2,3.4,4.2 and5.1–5.4; source, experiments and complete proofs not reproduced.

## Mechanism and comparison boundary

Explains existing reverse-KV iteration and static probability scaling under
attention sinks. The reported near-zero-underflow argument uses Gaussian-score
and extreme-value assumptions, not an all-input certificate. The denominator
uses pre-cast FP32 weights; this differs from matched quantized mass.

The scale optimum is conditioned on three stated criteria, including exact
power-of-two scaling. A largest-binade spacing envelope is not automatically
the attained maximum rounding error on a truncated interval. Normal-range or
exact-representability conditions are required for exact exponent scaling.
These distinctions matter before comparing another quantizer or numerical
reference; no device performance is inferred from this review.
