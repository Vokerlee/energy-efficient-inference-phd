# Better than Optimal: Improving Adaptive Stochastic Quantization Using Shared Randomness

- Citation key: `benbasat2025simba`.
- Authors: Ran Ben Basat; Yaniv Ben-Itzhak; Michael Mitzenmacher; Shay Vargaftik.
- Reviewed version: [author-hosted manuscript](https://www.bbasat.com/wp-content/uploads/2025/08/Simba.pdf), not compared byte-for-byte with the publisher version.
- Publication identifier: DOI[10.1145/3771564](https://doi.org/10.1145/3771564); the [author publication list](https://www.bbasat.com/publications/) associates the work with SIGMETRICS2026. Publisher full-text access failed.
- Reviewed: 2026-12-11. Full-text focused reading of Sections 2–3, Algorithm 1, Section 4.3 and the Section 6 setup. Remaining proofs, implementation and experiments were not audited or reproduced.

## Mechanism

Adaptive Unbiased Quantization permits a reconstruction table selected by a
shared random value for each input entry. Simba optimizes these tables using
coordinate updates and accepts updates that reduce its MSE objective.
Unbiasedness averages over shared randomness and private rounding; it does
not assert zero error conditional on each shared value.

The representation uses s labels per entry and a table with s times ell
reconstruction values, where ell is the shared random alphabet size. Shared
values need not be stored entrywise, but table metadata is counted. The
manuscript explicitly limits the small-vector case where metadata dominates.

## Comparison boundary

Generic shared-randomness adaptive quantization already exists. An encoded
label is not automatically a narrow numerical operand: the decoder must
reconstruct the table value before ordinary multiplication, or a different
compute interface must be specified. Shared seeds remove neither decoder
work nor possible cross-lane dependence. Source MSE and reported C++ runtime
do not establish receiving-layer error, network quality or target-chip energy.
No implementation was installed, inspected or executed here.
