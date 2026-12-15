# Improving Energy Efficiency of Machine Learning Software with an Instruction-Level Dynamic Energy Model for DNN Accelerators

- Citation key: `wang2025instructionenergy`.
- Author: Jonathan Wang.
- Publication: Berkeley technical report UCB/EECS-2025-124, 19 May 2025.
- Source: [primary text](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2025/Archive/EECS-2025-124.pdf).
- Reviewed: 2026-12-15. Sections 3.1–3.2 and 4.1; evaluation not independently audited.

Studies INT8 Gemmini with a 16×16 array. The dimension-aware model combines
instruction arguments with per-module energy regression. Its calibration uses
RTL waveforms and Joules; “ground truth” here is an estimate, not a chip
measurement. Randomized operands and selected dataflow delimit transfer.

Instruction count alone omits relevant distinctions. For another architecture,
feature validity, activity dependence and calibration scope must be established.
This is an existing modeling baseline, not evidence for particular BF16/FP8 costs.
