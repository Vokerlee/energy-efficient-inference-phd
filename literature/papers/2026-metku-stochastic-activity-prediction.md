# A Theoretical Framework for Stochastic Activity Prediction in Tensor Accelerator Wallace-Tree Multipliers

- Citation key: `metku2026sap`.
- Authors: Prashanthi Metku; Chandra Gandu.
- Version: arXiv 2607.08002v2, 29 July 2026; preprint.
- Sources: [record](https://arxiv.org/abs/2607.08002v2); [primary full text](https://arxiv.org/html/2607.08002v2).
- Reviewed: 2026-12-08. **Full-text focused reading**, Sections VI, VIII–XI. Results and theoretical claims not independently reproduced.

## Proposed mechanism

Predicts multiplier activity from operand Hamming weights using a stochastic
one-bit stream. Isolation also requires a separate deterministic architectural
validity signal. Sections VIII–XI separate prediction, correctness and
controller break-even; no empirical validation is supplied, and RTL/silicon
work remains future work.

## Safety and energy limits

Definition 3 lists operand stasis, zero masking or compiler-flagged stationary
weights as validity conditions. The stationary-weight case needs a more precise
signal-level contract: holding one weight constant does not justify freezing a
changing activation or reusing its preceding product. For example, fixed weight
3 with activation changing from 1 to 2 requires product 3 to change to 6.
Zero masking also needs explicit zero selection before accumulation.

Treat the activity bounds, optimality claims and assumed workload stationarity
as claims requiring independent checks. They do not establish safe arbitrary
nonzero operand skipping. Component-saving additivity and whole-array savings
need physical accounting; a theoretical proxy is not a measured energy model.
