# Fidelity Regret: Measuring Simulator Misspecification in Verifiable Design

- Citation key: `flynn2026fidelityregret`.
- Noah Flynn; arXiv:2611.22263v1, 17 November 2026. Workshop manuscript.
- [Primary text](https://arxiv.org/html/2611.22263v1).
- Reviewed 14 December 2026: Introduction, Section 2, matched-budget discussion
  in Section 5 and Section 7 limitations. Appendices, code and experiments
  were not independently audited or reproduced.

## Contribution and comparison boundary

The paper measures reference quality lost when a cheaper simulator chooses
the design. Its ladder mixes model detail and different physical objectives.
Reported exact enumeration concerns a combination subspace; ordered assignments
change the magnitudes. The reference composes per-gate measurements rather
than measuring complete circuits.

Comparison-oriented fidelity and budgeted reference rescoring are therefore
existing concepts. Deterministic tie handling and reference-range normalization
matter. The proposed fixed rescoring fraction is selected in sample, not a
universal allocation law. This work does not supply a native-arithmetic
discrepancy certificate for an adaptive numerical controller.
