# Append-Observational Geometry and Nonlinear Widths of Softmax Attention States

- Citation key: `he2026appendobservational`.
- Authors: Jun He; Deying Yu.
- Version: arXiv2611.38381v2,2December2026; preprint.
- Source: [primary text](https://arxiv.org/html/2611.38381v2).
- Reviewed13December2026: SectionsII-A–II-D, Definition1, Theorems6/7, width/horizon scope and Corollaries23/24. Complete width proofs/code not audited.

## Existing apparatus and boundary

Normalized outputs can agree while hidden normalization mass makes common
future appends distinguish the states. An additive numerator/denominator model,
append-observational metric and positive-cone embedding already formalize this
phenomenon. A maximum-error merge law controls merges; numerical reduction drift
is treated separately.

The scope is bounded single-head attention, fixed visibility, compact query
domain and open-loop common continuations. Continuous-coordinate width lower
bounds are not finite-bit KV-storage or accelerator-energy lower bounds.
Adding normalization mass, state merging or future-observation preservation is
therefore insufficient novelty by itself. Adaptive controller decisions,
native arithmetic correspondence and paid observations need separate analysis.

The [finite-horizon companion](2026-he-finite-horizon-observability.md) adds physical continuation budgets, retained-bit bounds and predictable adaptive-stream conditions; these should also be checked before claiming a new future-observation apparatus.
