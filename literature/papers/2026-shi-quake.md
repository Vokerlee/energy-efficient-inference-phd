# Quantization-Aware Kalman Estimation for Diffusion Sampling

- Citation key: `shi2026quake`.
- Authors: Qitan Shi and Cheng Jin and Jiawei Zhang and Yuantao Gu.
- Publication/version: arXiv2609.21407v1, 18 September2026; preprint.
- Source: [primary text](https://arxiv.org/html/2609.21407v1).
- Reviewed: 2026-12-09. Focused primary reading: Sections3.1–3.5, Algorithm1, AppendixB.3 andC.

## Mechanism and comparison boundary

QuAKE estimates the full-precision denoiser-output window on the current
sampling state from quantized evaluations and history. A linear trajectory
prior and calibrated observation model yield recursive Kalman updates.
AppendixC fits timestep/channel parameters from paired denoisers on
full-precision trajectories; online filtering does not mean online parameter
identification without reference data.

Gaussian posterior claims depend on the state/noise model. AppendixB.3 extends
optimality to affine least-mean-square estimation under the stated second-moment
and decorrelation assumptions; Gaussianity is not necessary for that narrower
result. Neither statement certifies each execution, future adaptive precision
modes, or a full-precision trajectory reached from different states.

This is a strong comparator for history-based correction, not evidence that
calibration-free hardware error observation is solved. End-to-end timing and
reported quality were not reproduced; target-array energy is unestablished.
