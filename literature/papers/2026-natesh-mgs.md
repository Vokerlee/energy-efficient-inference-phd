# MGS: Markov Greedy Sums for Low-Power DNN Accumulation

- Citation key: `natesh2026mgs`.
- Authors: Vikas Natesh; H. T. Kung; David Kong.
- Publication: IPDPS 2026 author manuscript.
- Source: [author-hosted full paper](https://www.eecs.harvard.edu/htk/static/files/2026-ipdps-natesh-kung-kong.pdf).
- Reviewed: 2026-11-30. Status: **full-text focused reading**.
- Reading focus: §IV motivation, §V integer/FP8 datapaths and §VI evaluation setup.

## Mechanism and relevance

Integer dual-MAC units accumulate greedily in a narrow register. Before an
addition overflows, the preceding sum is transferred to a wider accumulator
and the new product starts the narrow sum. The wide unit can be clock-gated
between transfers. No model retraining is needed for this overflow mechanism.

The FP8 design groups rounded product mantissas by exponent, avoiding repeated
alignment loss, and combines shifted bins with a wide state. Product rounding,
final normalization and supported exponent domain remain numerical boundaries.
Do not equate this contract with arbitrary IEEE FP32 FMA ordering.

## Comparison boundary

Runtime guarded narrow accumulation is established. The evaluation uses ASAP7
physical implementation, activity-based power analysis and modeled memory costs;
it is not a fabricated-chip energy measurement. Its accelerator memory hierarchy
differs from ours. Savings inside MACs do not establish output-buffer traffic
reduction or full-system gains. Compare internal accumulator work separately
from lossy compression of retired partial sums.
