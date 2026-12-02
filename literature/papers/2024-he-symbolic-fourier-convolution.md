# SFC: Achieve Accurate Fast Convolution under Low-precision Arithmetic

- Citation key: `he2024sfc`.
- Authors: Liulu He; Yufei Zhao; Rui Gao; Yuan Du; Li Du.
- Publication: ICML 2024, PMLR 235, pages 18081–18093.
- Sources: [proceedings](https://proceedings.mlr.press/v235/he24m.html), [primary manuscript](https://arxiv.org/pdf/2407.02913).
- Reviewed: 2026-12-02. Focused full-text reading, Sections 4–6, including PDF page 6; experiments not reproduced.

## Mechanism and comparison boundary

Uses symbolic Fourier coefficients, real-product decompositions and correction
terms recovering otherwise invalid circular-convolution outputs. Frequency-wise
quantization complements the arithmetic. This is an existing alternative to
real Winograd, including an RTL synthesis evaluation.

Classification experiments use 500 calibration images and PTQ fine-tuning;
they do not demonstrate calibration-free current-block selection. Reported
BOPs include transforms, but are not measured energy. FPGA results compare
different devices, precisions and designs; they do not establish superiority
on a fixed matrix-array interface.

Count complete real products, corrections, transform-width growth, expanded
weights and output traffic on matching output regions. Multiplication savings
alone cannot determine the preferred lowering.

**Equation caution:** PDF Equation (14) prints an inverse inconsistent with
its definitions and Equation (15). Subtracting the stated reference from
Equation (13) gives \(\delta y=A^T\delta s\). This is our algebraic check;
do not copy the printed inverse into subsequent error arguments. Its later
relative condition-number bound assumes a square invertible representation.
