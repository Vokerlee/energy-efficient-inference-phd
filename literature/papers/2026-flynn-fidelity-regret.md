# Fidelity Regret: Measuring Simulator Misspecification in Verifiable Design

- Citation key: `flynn2026fidelityregret`.
- Noah Flynn; arXiv:2611.22263v1, 17 November 2026. Workshop manuscript.
- [Primary text](https://arxiv.org/html/2611.22263v1).
- Reviewed 14 December 2026: Introduction, Section 2, matched-budget discussion
  in Section 5 and Section 7 limitations. Refreshed 15 December 2026:
  Appendix M and selected Appendix N methods/results/limitations, plus the
  Appendix L cost-accounting caveat. Other appendices and code were not
  audited; experiments were not independently reproduced.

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

## Adaptive checking is a paid comparator

Appendix M compares adaptive allocation with simple controls under modeled
reference-call budgets. Its sentinel can lose net value when checking displaces
optimization. The authors distinguish measured association from independence,
note approximate/reimplemented comparators and disclose same-data tuning.
Appendix N's diagnostic rule must target the intended objective; transferring
diagnostics between objectives can be harmful. Appendix L does not charge
discrepancy-model fitting time in its reference-call comparison.

These are scoped empirical controls. They support requiring paid acquisition,
simple baselines and matched objectives; they do not prove an optimal allocation
rule or a transferable arithmetic certificate. A new validation method must
justify certificate construction as well as fewer expensive evaluations.
