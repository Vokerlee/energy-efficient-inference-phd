# Quamba: A Post-Training Quantization Recipe for Selective State Space Models

- Citation key: `chiang2024quamba`.
- Authors: Hung-Yueh Chiang; Chi-Chih Chang; Natalia Frumkin; Kai-Chiang Wu; Diana Marculescu.
- Version: arXiv:2410.13229v2, December 2024.
- Source: [primary text](https://arxiv.org/html/2410.13229v2).
- Reviewed: 2026-12-09. **Focused full-text reading**: Section 4.1 and Appendices K, M–N; results not reproduced.

## Mechanism and boundary

Combines input clipping and output Hadamard processing for SSM quantization.
Its prepared recipe should be distinguished from alternative dynamic scaling
choices examined in the ablations.

Theorem 4.1 / Appendix N bounds input-error accumulation for a specified
linear recurrence, unchanged coefficients, zero initial error and an assumed
transition-norm envelope. Its uniform bound is not a guarantee for every
input-dependent Mamba trajectory. The paper separately discusses sensitivity
arising from input-dependent parameters.

For new runtime policies, compare the actual injection location, coefficient
changes, skip/readout and normalization. A stable recurrence alone does not
justify a larger quantization error or establish whole-network task quality.
This scoped mathematical result neither closes every online controller nor
establishes novelty for another standard propagation bound.
