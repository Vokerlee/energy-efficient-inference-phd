# Data-Free Quantization Through Weight Equalization and Bias Correction

- Citation key: `nagel2019datafree`.
- Authors: Markus Nagel; Mart van Baalen; Tijmen Blankevoort; Max Welling.
- Publication: ICCV2019; arXiv1906.04721v3 reviewed.
- Source: [primary text](https://arxiv.org/pdf/1906.04721).
- Reviewed: 2026-12-04. Status: **full-text focused reading**, §§3.2,4.2 and AppendixD.

## Mechanism and comparison boundary

Quantized weights can shift the mean layer output. The method subtracts the
expected error through the bias, using BatchNorm-derived activation moments
under distributional assumptions. Its empirical alternative gathers means on
representative examples after correcting predecessor layers.

Bias correction and data-free preparation are established baselines. This
prepared output correction differs from retaining a current input packet's
integer residual mean. That distinction does not make mean removal itself new.
For runtime transfer, identify which original values remain available, whether
the correction crosses a nonlinear operation, and its storage/decode cost.
Preserving an estimated mean does not certify individual outputs or full-network
quality, and the BatchNorm approximation does not cover every architecture.
