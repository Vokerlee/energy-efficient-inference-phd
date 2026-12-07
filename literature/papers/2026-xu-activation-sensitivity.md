# Activation Sensitivity as a Unifying Principle for Post-Training Quantization

- Citation key: `xu2026activationsensitivity`.
- Author: Bruce Changlong Xu.
- Source: [arXiv2601.11663v2](https://arxiv.org/abs/2601.11663v2), revised2026-10-20.
- Reviewed2026-12-07: **abstract only; full derivations and numerical evaluation pending**.
  Preprint; no code or results reproduced.

## Contribution relevant to our comparison

The abstract formulates weight quantization through a loss-derived quadratic
objective with gradient-weighted activation covariance. Under an isotropic
output-curvature assumption, it relates activation-based channel protection,
Cholesky error compensation and other prepared PTQ schemes. It also reports
cross-layer amplification and calibration-sampling analyses.

This is relevant to the distinction between local rounding error and downstream
impact. Sensitivity weighting and a propagation-based motivation already have
substantial precedent; they cannot alone establish a new runtime controller.

## Evidence boundary

The abstract's assumptions and controlled simulations do not establish universal
full-network bounds or a cheap live hardware estimator. Reading the derivations
is required before reusing a theorem. Gradient/covariance preparation is distinct
from weight-only static metadata and current activation reductions; account for
which information a proposed online method actually needs. No accelerator energy
or calibration-free precision policy is verified here.
