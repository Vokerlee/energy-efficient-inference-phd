# Dynamic Quantization Error Propagation in Encoder-Decoder ASR Quantization

- Citation key: `wang2026fade`.
- Authors: Xinyu Wang; Yajie Luo; Yihong Wu; Liheng Ma; Ziyu Zhao; Jingrui Tian; Lei Ding; Yufei Cui; Xiao-Wen Chang.
- Version: arXiv2601.02455v1, 5 January 2026.
- Source: [versioned primary text](https://arxiv.org/html/2601.02455v1).
- Reading: Sections II–III, Algorithm 1 and experimental setup, 2026-12-12; not reproduced.

## What adapts

FADE computes a layer-specific QEP correction strength from weight-rounding
error, calibration improvement and discrepancy between calibrated and
uncalibrated weights. A sigmoid and fixed bounds map the score to a strength.
Algorithm 1 consumes pretrained weights and calibration data and returns
quantized weights. Its dynamic parameter is chosen during quantization;
the inspected mechanism does not choose activation precision per inference
input. Experiments use weight-only W3A16/W4A16 configurations.

## Use and boundary

Automatic diagnostic-driven compensation is established prior. Calibration
Gram inverses and correction products cannot be counted as cheap online
hardware observations. Its weight-Frobenius diagnostics do not themselves
certify downstream activation error or a common guarantee for changing
execution trajectories. This scope distinction leaves a different runtime
question, without proving novelty or usefulness of any proposed controller.
