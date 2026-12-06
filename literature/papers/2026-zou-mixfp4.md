# MixFP4: Enhancing NVFP4 with Adaptive FP4/INT4 Block Representations

- Citation key: `zou2026mixfp4`.
- Authors: Jiaxiang Zou; Yonghao Chen; Ruilong Wu; Xinyu Chen.
- Version: arXiv2605.31035v1,29May2026.
- Source: [primary text](https://arxiv.org/html/2605.31035v1).
- Reviewed: 2026-12-06. **Focused primary reading**, Algorithm1, §§3,4.4,5 and AppendixA; unreproduced.

## Mechanism and boundary

Each block evaluates reconstruction MSE for E2M1 and uniform E1M2 candidates.
A format tag reuses the positive block-scale sign bit; both payloads decode
into common E2M2 arithmetic. Generic mixed FP/integer-like blocks with shared
compute are therefore established. The crest-factor crossover is an approximate
distribution model, not the actual Algorithm1 selector or a pointwise guarantee.

Hardware results characterize a tensor-core compute slice; they do not measure
complete source quantization, memory or native mixed-format kernel throughput.
The prototype models accuracy in PyTorch. PTQ integrations retain their host
preparation. Neither these results nor metadata reuse establish the cost of
a calibration-free range-only selector on another integer array.
