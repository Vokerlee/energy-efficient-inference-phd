# When Does Compensating Inherited Quantization Error Help? Mean-Square Guarantees for Layer-Wise Quantization and Their Limits

- Citation key: `guo2026inheritedcompensation`.
- Author: Tianhao Guo.
- Version: arXiv2610.16020v1, 12 October2026.
- Source: [primary text](https://arxiv.org/html/2610.16020v1).
- Reviewed: 2026-12-07; refreshed 2026-12-12, focused Sections 3.1–3.3, Theorem 8, Section 4 limits, Sections 6 and 9.4. Not reproduced.

## Findings and use

An exact local residual identity includes a cross term between removed and
remaining error. Compensation can destroy cancellation. Network-level
mean-square guarantees require specific noise and linear-network assumptions;
finite codebooks and nonlinear activation patterns admit failures.

Use as a boundary on automatic claims that better local reconstruction or
mean correction improves final output. Compare each modified trajectory with
the same native reference, and retain unfavorable cases. Calibration-based
weight compensation studied here differs from a lightweight online activation
controller. This is supporting theory, not evidence that our controller is new,
valid on a generative model, or energy efficient.

## Adaptive-policy comparison boundary

The linear-network result uses fixed strengths, invertible required Grams,
conditional centering and the SAME deterministic second-moment map for both
schemes. A changing feedback law, rounding-dependent choice or overload cannot
silently inherit it. Nonlinear consumers need additional assumptions even when
pre-activation noise is centered. The exact local strength formula holds the
rounding perturbation fixed; an actual quantizer can change it with strength.
These restrictions govern comparisons of complete policies, beyond a single
policy satisfying its own declared error budget.
