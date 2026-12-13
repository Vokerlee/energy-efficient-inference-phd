# A Mathematical Theory of Top-k Sparse Attention via Total Variation Distance

- Citation key: `tzachristas2025certifiedtopk`.
- Authors: Georgios Tzachristas, Lei Deng, Ioannis Tzachristas, Gong Zhang and Renhai Chen.
- Publication: arXiv:2512.07647v1, 8 December 2025.
- Source: [primary manuscript](https://arxiv.org/html/2512.07647v1).
- Reviewed: 2026-12-13. Focused Sections4.6,5.1–5.5,7 and limitations. Other proofs, implementation and experiments were not independently audited.

## Established mechanism

The paper relates discarded probability mass to total variation, derives the exact head–tail output identity, and gives diameter/variance bounds. These are direct prior for value-aware pruning certificates. They also clarify the factor needed for arbitrary signed values in [SATIN](2026-lu-satin.md).

Sections7.1–7.2 use indexed key cells and query-dependent score bounds. Their construction, current-key updates, query scoring, cardinalities and memory traffic must be paid before interpreting fewer scored keys as hardware savings.

## Assumptions to retain

Section7.2 sums exponentials of per-key score bounds over unexplored cells. A cell containing multiple keys needs a mass bound accounting for its remaining cardinality, or a separately defined aggregate bound. Do not silently interpret these as interchangeable. Section4.6 already distinguishes aggregate block-mass bounds.

Tensor-output bounds do not alone certify task accuracy. The Gaussian analysis has distributional assumptions; deterministic mass statements should be assessed under their own assumptions.
