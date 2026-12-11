# Adaptive Computation with Conformal Certification

- Citation key: `zaman2026conformaladaptation`.
- Authors: Shehtab Zaman; Aneesh Ragnekar; Nancy Lee; Harini Veeraraghavan.
- Version: arXiv:2610.19189v1, 13 October 2026; preprint.
- Source: [primary text](https://arxiv.org/html/2610.19189v1).
- Reviewed: 2026-12-11. **Focused primary reading**: Sections 2–3.1, Section 8, Appendix A and the opening Appendix B lemmas. Experiments and complete proofs not reproduced.

## Mechanism and comparison boundary

A coarse predictor selects spatial cells for a separately trained local
refiner. Calibration controls the expected fraction of ground-truth signal
mass in discarded cells. Nested selection sets make that loss monotone;
exchangeability and admissible nonnegative cell weights are explicit.

The certified quantity is not refined-output error, Dice score or agreement
with a full-precision network. Section 8 states this limitation. Equation 5
defines a cell-local refiner; selected-cell agreement with dense refinement
does not automatically hold for an arbitrary network with shared or nonlocal
dependencies. Appendix A calibrates the coarse selector without evaluating
the refiner for every threshold.

This establishes risk-controlled input-adaptive computation as prior work.
A precision policy needs its own actual loss, predictor dependence and
evaluation costs. Nested precision settings alone do not establish nested
losses. The method uses training and calibration, rather than a calibration-free
hardware activation controller. Reported speedups were not reproduced and
do not establish energy savings on another accelerator.
