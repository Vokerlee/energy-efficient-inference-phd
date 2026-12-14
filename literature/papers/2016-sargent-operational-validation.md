# A Tutorial on the Operational Validation of Simulation Models

- Citation key: `sargent2016operational`.
- Robert G. Sargent; David M. Goldsman; Tony Yaacoub.
- Winter Simulation Conference 2016, pp. 163–177.
- [Primary proceedings PDF](https://www.informs-sim.org/wsc16papers/016.pdf).
- Reviewed 14 December 2026: Introduction, Section 2 opening and Section 2.2.3
  assumptions/risk discussion. Full procedures, appendices and examples were
  not independently audited or reproduced.

## Existing principle and transfer boundary

Validation is explicitly relative to intended use and applicability conditions.
It differs from verification of the implementation. Required accuracy and
the relevant questions should be specified early; different conditions can
produce different validity judgments.

Purpose-dependent simulation fidelity is therefore established methodology,
not a new concept merely because the application uses neural accelerators.
The inspected mean-comparison procedure assumes approximately normal,
independent observations and equal unknown variances. It does not provide a
deterministic native-arithmetic certificate, arbitrary sequential-testing
validity or an automatically cheap controller-state comparison.
