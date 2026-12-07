# When Does Compensating Inherited Quantization Error Help? Mean-Square Guarantees for Layer-Wise Quantization and Their Limits

- Citation key: `guo2026inheritedcompensation`.
- Author: Tianhao Guo.
- Version: arXiv2610.16020v1, 12 October2026.
- Source: [primary text](https://arxiv.org/html/2610.16020v1).
- Reviewed: 2026-12-07; focused Sections3.1,6,13 and stated theorem assumptions. Not reproduced.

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
