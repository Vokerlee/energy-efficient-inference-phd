# Towards Accurate Post-training Network Quantization via Bit-Split and Stitching

- Citation key: `wang2020bitsplit`.
- Authors: Peisong Wang; Qiang Chen; Xiangyu He; Jian Cheng.
- Version: ICML2020, PMLR119:9847–9856.
- Source: [primary text](https://proceedings.mlr.press/v119/wang20c/wang20c.pdf).
- Reviewed: 2026-12-12. **Focused primary reading**: Section3.2, Equations10–14, Algorithm1 and Figure2; Section3.1 inspected for preparation scope. Optimization and results not reproduced.

## Mechanism and comparison boundary

ECAQ fits activation channel scales using sampled images, folds those scales
into the corresponding weight channels, then optimizes the transformed weight
codes. This avoids separate scale factors inside the convolution reduction.
The weight bit-split procedure iteratively optimizes ternary components and
stitches them into integer codes.

This is prepared channel rescaling and output reconstruction, rather than a
live activation-error observer. Its compensation changes stored weights;
a comparison using a fixed receiver must isolate that change. Moving scales
between operands and calibration-based compensation are prior. A different
runtime representation still needs its own arithmetic, cost and novelty
comparison. The focused reading does not establish a native array schedule.
