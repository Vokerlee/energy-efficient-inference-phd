# PD-Quant: prediction-difference-guided post-training quantization

- Citation key: `liu2023pdquant`.
- Authors: Jiawei Liu; Lin Niu; Zhihang Yuan; Dawei Yang; Xinggang Wang; Wenyu Liu.
- Publication/version: CVPR 2023; reading arXiv:2212.07048v3, 27 March 2023.
- Source: [author manuscript](https://arxiv.org/html/2212.07048v3).
- Reading: 2026-12-11, focused Sections 3.1–3.3 and 5.1–5.3, Tables 1–2 and 8–9; unreproduced.

## Mechanism and transfer boundary

Uses full-network prediction differences to choose activation scales during
post-training calibration. Local reconstruction and cosine metrics can rank
choices differently from prediction quality. Prediction-only optimization
can overfit; the method combines block reconstruction regularization,
activation dropping and distribution correction.

Consumer/task-dependent quantization objectives therefore predate a runtime
controller. This calibrated optimization is not a lightweight hardware
observer or a per-current-input guarantee. Its full-network evaluations cannot
be assigned zero online cost, and its reported metric comparisons do not
establish that cosine loss always fails or prediction loss always generalizes.
