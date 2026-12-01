# Q&C: When Quantization Meets Cache in Efficient Image Generation

- Citation key: `ding2025quantcache`.
- Authors: Xin Ding; Xin Li; Haotong Qin; Zhibo Chen.
- Source: [primary text](https://arxiv.org/html/2503.02508v1).
- Reviewed:2026-12-01. arXiv2503.02508v1. Focused full-text reading of Section3 and experimental calibration setup; no reproduction.

## Mechanism and comparison boundary

Combines denoising-feature caching and PTQ. Temporal clustering selects
calibration samples; per-step/channel reconstruction factors compensate
variance shifts using reference samples. Training-free correction still
uses prepared reference information. This is prior art for interacting cache
and quantization errors and variance compensation. It does not establish a
calibration-free hardware bit selector. Compare complete sampling quality,
coefficient availability and scalar correction costs. Denoising-step reuse
is different from the two past inputs required by a causal convolution.
