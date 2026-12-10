# Activation Sensitivity as a Unifying Principle for Post-Training Quantization

- Citation key: `xu2026activationsensitivity`.
- Author: Bruce Changlong Xu.
- Source: [arXiv2601.11663v2](https://arxiv.org/abs/2601.11663v2), revised2026-10-20.
- Refreshed 2026-12-10: **full-text focused reading**, Sections 2.2, 4.1–4.3
  and 5. Theorem 3.3's Cholesky derivation was inspected but is not adopted
  as a verified result. Preprint; no code or numerical results reproduced.

## Mechanism and assumptions

Section 2.2 introduces gradient-weighted activation covariance for weight PTQ.
The reduction uses empirical-Fisher/Gauss–Newton approximation and an isotropy
assumption; it is not an unconditional identity for actual task loss.

Section 4 distinguishes a covariance bias in channel ranking, a residual-network
Lipschitz propagation bound and calibration concentration. The latter requires
independent samples and an almost-sure bound on weighted channel energy; calling
the activations heavy-tailed does not remove those conditions. Section 5 reports
controlled synthetic simulations, not complete pretrained-model validation.

## Transfer boundary

Sensitivity weighting, cross-layer drift and calibration uncertainty are already
explicit prior work. They motivate checking whether a proposed sensitivity
measure predicts allocation decisions rather than only local rankings.
Prepared gradients and covariance are distinct from cheap live activation
observations. The paper does not establish a calibration-free pre-GEMM hardware
policy or its energy benefit. Its assumptions and reference semantics must
accompany any reused bound.
