# Active, anytime-valid risk controlling prediction sets

- Citation key: `xu2024activerisk`.
- Authors: Ziyu Xu; Nikos Karampatziakis; Paul Mineiro.
- Version: arXiv:2406.10490v2, record dated 31 October 2024. The displayed manuscript date is 24 August 2026; no priority chronology is inferred from that discrepancy.
- Source: [primary text](https://arxiv.org/html/2406.10490v2).
- Reviewed: 2026-12-11. **Focused primary reading**: Section 2's definitions and Section 2.1/Proposition 2; Section 3 inspected for labeling-policy scope. Supplemental proofs and experiments not reproduced.

## Mechanism and comparison boundary

Constructs finite-sample, anytime-valid risk control using betting processes
and inverse-probability-weighted queried labels. Query policies may depend on
past observations and current covariates. The underlying population-risk
formulation assumes i.i.d. data; adaptive label acquisition is different from
arbitrary input or model drift.

Paid-reference selection and time-uniform statistics are established tools.
A numerical audit must specify its own loss, target state, reference arithmetic
and query probabilities. Auditing one chosen mode does not label every
alternative. A statement about cumulative served errors under a changing
execution policy is distinct from this paper's fixed-population risk guarantee
and from certifying the next matrix product. Reference work and retained
state remain paid.
