# Revisiting Error Feedback for Model Quantization

- Citation key: `keung2026errorfeedback`.
- Authors: Wai-Yiu Keung; Chi Cui; Wing-Kin Ma; Jesús Cid-Sueiro; Hei Victor Cheng.
- Version: arXiv2610.18139v1, 13 October2026; preprint.
- Source: [primary text](https://arxiv.org/html/2610.18139v1).
- Reviewed: 2026-12-09; Sections2–4.1, including Assumption1 and Proposition1. Complete appendix proofs not audited; no reproduction.

## Mechanism and comparison boundary

Treats causal feedback coefficients as quantizer-design variables. Covariance
and Jacobian-derived metrics determine a trace objective; joint rotation and
feedback attain a determinant-based optimum under fixed instantaneous-error
statistics. Receiver-sensitive feedback design is therefore explicit prior art.

Assumption1 specifies an isotropic, fixed second moment independent of other
variables. Section4.1 explains why finite-grid scale, saturation and changed
error statistics can reverse the surrogate ordering. The stated optimum is
not a universal guarantee of improved finite-level accuracy.

The studied weight-calibration construction differs from live activation
feedback driven by current matrix operands and realized residual state.
That distinction identifies a comparison question, not automatic novelty.
Jacobians, covariance estimation, factorization, feedback state and actual
format costs must be included before transferring the mechanism to an online
hardware controller. The reviewed result does not itself certify final task
accuracy under arbitrary runtime policy changes.
