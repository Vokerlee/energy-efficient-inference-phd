# Quantized Keys Steal Attention: Bias Correction for KV-Cache Compression in Video Diffusion

- Citation key: `tuncer2026quantizedkeys`.
- Authors: Tuna Tuncer; Felix Becker; Thomas Pfeil.
- Version: arXiv:2605.26266v1, submitted2026-05-25; preprint. The abstract reports variants accepted to ICML2026 workshops SCALE and F2S.
- Source: [primary text](https://arxiv.org/html/2605.26266v1).
- Reviewed:2026-12-01; focused full-text reading,Sections4.1–4.3. No reproduction.

## Mechanism and comparison boundary

Quantizing historical keys while retaining current keys introduces unequal
score noise. Under independent zero-mean uniform channel errors, exponentiation
inflates the expected unnormalized cached contribution. The second-order
correction subtracts half the score-noise variance. For head dimension d,
query channel q_c and quantization step Delta_ic, it is
b_i ≈ sum_c(q_c² Delta_ic²)/(24d). Shared-scale groups reuse query squared norms.

This is prior art for training-free runtime correction using existing range
metadata. It motivates evaluating receiving-operation error rather than tensor
MSE alone. The assumptions do not establish unbiased normalized attention or
deterministic correctness. Group reduction, query-norm calculation and score
updates require explicit hardware costs. The formula is specific to
exponentiated attention scores, not a correction for ordinary causal
convolution. Reported video quality is not a custom-accelerator energy result.
