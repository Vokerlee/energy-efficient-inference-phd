# Finite-Horizon Observability and Streaming Complexity of Softmax Attention

- Citation key: `he2026finitehorizon`.
- Authors: Jun He; Deying Yu.
- Version: arXiv:2612.10650v1,7December2026; preprint.
- Source: [primary manuscript](https://arxiv.org/html/2612.10650v1).
- Reviewed:2026-12-13. Focused SectionII, Theorem1/proof, Proposition2/proof and SectionIV-E/Theorem7/proof. Main complexity statements inspected; full counting/randomized lower-bound proofs and scripts not audited.

## Existing apparatus

A finite physical suffix horizon changes how hidden partition mass can be observed. The attainable mass set determines the metric; common append obeys a budgeted composition law. This extends [append-observational geometry](2026-he-append-observational-attention.md), so future-context metrics and horizon-sensitive retention are already explicit prior.

SectionIV-E constructs positive saturating integer mass registers on a fixed probe grid. This is a strong comparator for retained numerical state, under its constant-output history and positive-mass assumptions.

## Accounting and transfer boundaries

The main streaming laws distinguish terminal accuracy from joint all-prefix tracking. Clock-assisted retained-bit counts separate public clock, arithmetic scratch and evaluation precision. Predictable adaptive streams are covered under the declared fresh-coin protocol; this is broader than merely fixed open-loop data.

Do not transfer these results to native FP32 tensor circuits, signed value accumulation, matrix issue counts or energy without a separate correspondence and service model. A smaller retained-bit count alone does not establish a faster accelerator.
