# Norm×Direction: Restoring the Missing Query Norm in Vision Linear Attention

- Citation key: `meng2026normdirection`.
- Authors: Weikang Meng; Yadan Luo; Liangyu Huo; Yingjian Li; Yaowei Wang; Xin Li; Zheng Zhang.
- Version: arXiv:2506.21137v3, 25 May 2026.
- Source: [primary text](https://arxiv.org/html/2506.21137v3).
- Reviewed: 2026-12-09. **Focused full-text reading**: Sections 2–3, especially Equations 4–7; full training, proof and experiment audit not performed.

## Mechanism and comparison boundary

Identifies cancellation of the mapped query's scalar norm in normalized linear
attention. NaLaFormer changes the feature map so query magnitude can affect
attention sharpness, and introduces a cosine-based construction for
nonnegative similarities.

The cancellation identity is established algebra, not a new quantization
method. Rescaling after a fixed homogeneous map differs from modifying its
input or the map itself. A denominator stabilizer and finite rounding also
require separate treatment. The trained architectural change does not
establish that a quantized rewrite preserves an existing checkpoint, nor
provide an online precision controller. Its nonnegative total similarity
does not imply every component has ReLU's elementwise-positive representation.
