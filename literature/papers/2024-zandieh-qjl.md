# QJL: 1-Bit Quantized JL Transform for KV Cache Quantization with Zero Overhead

- Citation key: `zandieh2024qjl`.
- Authors: Amir Zandieh; Majid Daliri; Insu Han.
- Version: arXiv2406.03482v2, 18 July2024; preprint version reviewed.
- Source: [primary text](https://arxiv.org/html/2406.03482v2).
- Reviewed: 2026-12-09; Definition3.1, Lemmas3.2–3.5, Theorem3.6 and Sections3.1/4.1. Complete proof audit and reproduction not performed.

## Mechanism and comparison boundary

Stores signs of Gaussian key projections plus key norms. Query projections
remain real-valued. The asymmetric dot-product estimator is unbiased over the
projection randomness, with norm-dependent distortion bounds. “Zero overhead”
does not mean zero projection work or no norm metadata.

The practical implementation separates outliers and orthogonalizes projections
using QR. Its dependence structure differs from independent Gaussian rows;
do not transfer an iid variance calculation unchanged to that variant.

The paper establishes an online, data-oblivious alternative to ordinary key
quantization. It does not by itself establish format-compatible FP8 correction,
fixed-array issue savings, or end-to-end energy gains in compute-heavy video
inference. Projections, norms, packing, query precision and numerical arithmetic
must be charged. Unbiased logits do not imply unbiased softmax output; fixed-input
probability statements also require care for sketch-dependent later queries.
