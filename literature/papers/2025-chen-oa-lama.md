# OA-LAMA: An Outlier-Adaptive LLM Inference Accelerator with Memory-Aligned Mixed-Precision Group Quantization

- Citation key: `chen2025oalama`.
- Authors: Huangxu Chen; Yingbo Hao; Yi Zou; Xinyu Chen.
- Source: [primary text](https://soldierchen.github.io/assets/pdf/OALAMA_ICCAD2025.pdf).
- Reading: Author manuscript,ICCAD2025; focused primary reading §§III–V,especially III-C/IV-D,on2026-12-07; unreproduced.

## Mechanism and comparison boundary

Calibration fixes channel scattering, per-layer allocation thresholds and tensor scales. Live output encoders derive group scales and pack results. Weight-stationary mixed-integer tiles use hierarchical accumulation and balanced PE timing.

Static policy selection and live conversion must be distinguished. Aligned group formats, low-cost range logic and matrix/vector accumulation already have hardware precedent. RTL synthesis, SRAM modeling and cycle simulation do not establish measured silicon energy or our current-row sparse-carry policy.
