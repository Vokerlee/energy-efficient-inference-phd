# ResCom: Activation Residual Compensation for Large Language Model Quantization

- Citation key: `yang2026rescom`.
- Authors: Ning Yang; Bohan Cui; Zhuowen Liu; Yuting Wang.
- Version: arXiv:2610.35955v1, submitted 2026-10-25; preprint.
- Source: [primary full text](https://arxiv.org/html/2610.35955v1).
- Reviewed: 2026-12-01; Sections 3.1–3.4, with reported evaluation scope checked.

## Mechanism and comparison boundary

Forms the activation rounding residual before discarding the unrounded input.
A calibrated low-rank branch uses that residual to repair layer-output error;
the existing quantized weights and transformations remain fixed. Output-aware
regularized regression determines the correction without gradient training.

This explicitly preserves distinctions unavailable from rounded activations
alone. Runtime residual information is not itself a new reconstruction idea.
However, its two smaller matrix products and calibration requirements differ
from an untrained scalar/header controller or rounding-continuation codec.
Section 3.4 prices inference work and stored factors by rank; a small rank
does not make the branch a free operation on a fixed-width systolic array.
LLM quality and GPU overhead results are not transferred to compute-heavy
video inference or to SRAM energy. The reported method was not reproduced.
