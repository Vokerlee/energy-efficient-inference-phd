# Differential Cost Analysis with Simultaneous Potentials and Anti-potentials

- Citation key: `zikelic2022differential`.
- Authors: Đorđe Žikelić; Bor-Yuh Evan Chang; Pauline Bolignano; Franco Raimondi.
- arXiv:2204.00870v2, 7 April 2022; extended PLDI 2022 paper.
- [Primary text](https://arxiv.org/html/2204.00870v2).
- Reviewed 13 December 2026: Section 3 cost/termination and DiffCost definitions,
  Section 4.1 definitions, Theorems 4.1–4.2 statements and Appendix B proof
  of Theorem 4.2. Other proofs, polynomial synthesis and evaluation not audited.

## Existing alternative to explicit alignment

Potentials bound future cost above, anti-potentials below. Jointly choosing
these summaries bounds a program-version cost difference without aligning
the executions. The theoretical completeness statement concerns unrestricted
summaries on terminating systems; it is not an efficient-synthesis guarantee
for a selected template.

The declared nondeterministic comparison subtracts a supremum and infimum
at the same initial input. Shared perturbations or correlated trajectories
must be represented explicitly if independent extrema are too conservative.
This is a mandatory baseline for numerical comparison-bias certificates.
Finite-prefix bounds on recurrent controllers require their own assumptions;
the paper's termination premise cannot be discarded silently. No implementation
or hardware-energy result was reproduced.
