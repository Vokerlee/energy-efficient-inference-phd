# LoWino: Towards Efficient Low-Precision Winograd Convolutions on Modern CPUs

- Citation key: `li2021lowino`.
- Authors: Guangli Li; Zhen Jia; Xiaobing Feng; Yida Wang.
- Publication: ICPP2021; DOI10.1145/3472456.3472464.
- Source: [primary text](https://cdn.amazon.science/af/1b/5bfd9be3427a9c96c515114acdaf/lowino-towards-efficient-low-precision-winograd-convolutions-on-modern-cpus.pdf).
- Reviewed: 2026-12-06. Focused full-text reading: Sections3–4, calibration, layouts and transformation fusion.

## Mechanism and comparison limits

Linear Winograd-domain INT8 quantization uses thresholds calibrated on sample images. The implementation materializes transformed data for larger matrix products and combines quantization/compensation with transformations. Layout/blocking address scatter/gather and VNNI operand requirements.

Thus quantized transforms, fused conversion and materialized-T reuse are established strong controls. Its calibrated CPU solution does not establish a current-input hardware range policy. CPU memory-bound transformation timings cannot price our SRAM, bank rates or optical programming. Compare dynamic observation, scale lifetime, writes and receiver storage explicitly; do not contrast our path only with an unfused FP32 baseline.
