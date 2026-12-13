# HiFA4: Training-Free 4-bit FlashAttention on Ascend HIF4 NPUs for LLM Inference

- Citation key: `dong2026hifa4`.
- Version: arXiv2607.04302v1, 5 July 2026; preprint.
- Source: [primary text](https://arxiv.org/html/2607.04302v1).
- Focused reading,13December2026: Section4.5/Theorem1, Algorithm1 and limitations; code, experiments and hardware not reproduced.

## Mechanism and comparison boundary

P-Reordering already derives numerator and denominator from identical
quantized weights and folds the normalizer into the value GEMM. Its fixed-V
analysis separates coherent mass error from directional error. Smooth-QK uses
calibration-static channel scaling; the applicability gate is calibrated.
Reported latency gains are scheduling projections, not hardware measurements.

This is prior for matched-mass numerical contracts. It does not show that
rescaling an online accumulator equals fresh final-offset quantization.
Transferring the ones-column construction to a fixed-width result port needs
explicit output-panel accounting.
