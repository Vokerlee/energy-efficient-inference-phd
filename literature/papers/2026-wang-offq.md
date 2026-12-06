# OffQ: Taming Structured Outliers in LLM Quantization by Offsetting

- Citation key: `wang2026offq`.
- Authors: Haoqi Wang; Lorenz K. Mueller; Jiawei Zhuang; Mathieu Salzmann; Lukas Cavigelli.
- Source: [primary text](https://arxiv.org/html/2606.07116v1).
- Reading: arXiv2606.07116v1,5 June2026; primary §§3.1–3.4 on2026-12-07; unreproduced.

## Mechanism and comparison boundary

Calibration supplies top-1 PCA rotations and channel grouping. Hadamard transforms turn concentrated outliers into shared offsets absorbed by asymmetric quantization. Some transforms fuse into weights; others execute online.

Compare against any proposal to recenter activation rows or replace outlier branches with offsets. Generic offset absorption is already prior art. This is not a calibration-free current-row controller. The paper leaves ViT and asymmetric microscaling extensions for future work; our convolution, integer retirement and physical service contracts require separate tests. Quantization results do not establish our chip energy.
