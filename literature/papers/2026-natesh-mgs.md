# MGS: Markov Greedy Sums for Low-Power DNN Accumulation

- Citation key: `natesh2026mgs`.
- Authors: Vikas Natesh; H. T. Kung; David Kong.
- Publication: IPDPS 2026; DOI 10.1109/IPDPS65963.2026.00054, reviewed author manuscript.
- Source: [author-hosted full paper](https://www.eecs.harvard.edu/htk/static/files/2026-ipdps-natesh-kung-kong.pdf).
- Reviewed: 2026-11-30; refreshed 2026-12-07. Status: **full-text focused reading**.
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

## Guarded exactness differs from lossy stored-state selection

Focused refresh of §§V, VI-A/C/E confirms a C++/CUDA emulation library,
ASAP7 physical implementation and clock-gated wide fallback. Hardware overhead
and fallback frequency belong in comparisons; an always-active wide path
weakens savings. Exponent-binned FP8 sums use rounded product mantissas and
a final wide merge, not arbitrary FP32 FMA ordering.

The paper text describes one 2MB local level while Figure 13 labels separate
activation/weight SRAMs. Preserve that distinction rather than importing a
precise memory capacity into our model. Local narrow-adder power savings do
not establish retired-state compression or savings on our 64MiB on-chip
general-memory/2MiB shared-ARG/2MiB RESULT hierarchy. No implementation was
reproduced.
