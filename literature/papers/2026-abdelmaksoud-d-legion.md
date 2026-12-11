# D-Legion: A Scalable Many-Core Architecture for Accelerating Matrix Multiplication in Quantized LLMs

- Citation key: `abdelmaksoud2026dlegion`.
- Authors: Ahmed J. Abdelmaksoud; Cristian Sestito; Shiwei Wang; Themis Prodromakis.
- Publication: arXiv:2602.06252v2, 4 April 2026; first submitted 5 February.
- Sources: [record](https://arxiv.org/abs/2602.06252); [primary v2](https://arxiv.org/html/2602.06252v2).
- Reviewed: 2026-12-11. Focused text reading: III-A–C, IV/Table I and V-A; figures, simulator and reported numbers not reproduced.

## Mechanism and comparison

Groups of ADiP cores combine precision modes, multicast reuse, spatial partial-
sum reduction and block-sparse skipping. IV-A4 explicitly describes an offline
zero-tile book. Table I/V assign INT8 to activation–activation and narrow
weights to projections; this does not establish a current-activation quality
controller. IV-A1 interleaves weight tiles, increasing output concurrency
along N, unlike our declared fixed-N128, K-directed throughput change.

V-A compares 16,384 PEs with single-core 4,096-PE baselines. Its reported speed
ratios therefore do not isolate an equal-PE optimization. III-A separately
compares equal-PE organizations and exposes bandwidth/shape trade-offs.

This is direct precedent for combining precision, sparsity, reduction and
reuse. Compare complete delivery/reduction costs; do not claim that generic
combination as new. BitNet attention workloads do not establish our image/video
quality, energy or fixed-output-interface behavior.
