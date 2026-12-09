# Prediction-Powered Active Testing

- Citation key: `ashouritaklimi2026ppat`.
- Authors: Kianoosh Ashouritaklimi; Valentin Kilian; Daolang Huang; Tom Rainforth; François Caron.
- Version: arXiv:2607.08347v2, 6 December 2026.
- Source: [primary text](https://arxiv.org/html/2607.08347v2).
- Reviewed: 2026-12-10. **Focused primary reading**: Sections 2–3, Propositions 3.1–3.3 and the stated asymptotic confidence-interval scope. Proofs and experiments not reproduced.

## Mechanism and boundary

Combines LURE finite-pool adaptive evaluation with a prediction-powered control
variate. Fixed-coefficient unbiasedness and variance identities are finite-sample
properties; the reported confidence-interval argument is asymptotic. Acquisition
targets residualized losses, with positive overlap enforced by uniform mixing.
Its ideal proposal is explicitly myopic, not a finite-horizon global optimum.

Finite-pool selection plus surrogate-error correction is therefore established.
Using a fast simulator as predictor does not itself supply a new estimator.
A faithful label still needs correct finite arithmetic and program state;
instruction-level replay/caching costs are separate implementation obligations.
Do not equate unbiasedness with finite-budget confidence coverage.
