# RoMeo: Mitigating Dual-dimensional Outliers with Rotated Mixed Precision Quantization

- Citation key: `zhang2026romeo`.
- Authors: Qihao Zhang; MingLiang Tang; Mingshu Zhai; Kinman Lei; Jidong Zhai.
- Publication: PPoPP2026, pp.273–287.
- Source: [publisher](https://doi.org/10.1145/3774934.3786419),
  [official abstract](https://sigplan.github.io/OpenTOC/ppopp26.html),
  [author artifact](https://github.com/thu-pacman/RoMeo).
- Reviewed2026-12-07: **abstract and artifact README only; full-text review pending**.
  Implementation and results have not been reproduced.

## Mechanism and relevance

The abstract describes rotations that mitigate channel outliers and move
remaining extremes toward the token dimension, with mixed-precision treatment
of exceptional tokens. The system addresses dynamic detection and the sparse
computation pattern of that treatment in GPU LLM serving.

This is a necessary comparator for combining representation changes, live
outlier routing and precision. Online exceptional-token handling already has
algorithm/system precedent; a different accelerator alone does not establish
the novelty of a proposed controller.

## Boundaries still to investigate

The artifact preparation includes a SmoothQuant calibration dataset, rotation
dependencies and custom kernels. This documents preparation in the reproduction
workflow; it does not establish that every configuration needs the same
calibration, or make its dynamic detection an offline operation.

The abstract/README do not resolve detector state, original-value retention,
fallback scheduling or matrix-array buffer/port costs. Full method reading is
required before transferring the mechanism to live Winograd coefficients.
GPU serving speedups are not measured energy savings for our target. Preserve
these unknowns rather than infer an uncovered hardware case from software
implementation alone.
