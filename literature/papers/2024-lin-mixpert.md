# MixPert: Optimizing Mixed-Precision Floating-Point Emulation on GPU Integer Tensor Cores

- Citation key: `lin2024mixpert`.
- Authors: Zejia Lin; Aoyuan Sun; Xianwei Zhang; Yutong Lu.
- Publication: LCTES2024, DOI10.1145/3652032.3657567.
- Source: [author PDF](https://zejia-lin.github.io/shared/papers/mixpert_lctes24.pdf).
- Reviewed: 2026-12-09; **focused primary reading**, §§3.3–3.4.

## Mechanism and limits

Tile packing, exponent alignment and multiple INT8 products reconstruct
floating-point outputs. Range-dependent fallback and compiler-guided
accuracy/performance tuning are already implemented ideas.

Its accuracy comparison concerns emulation error, rather than guaranteed identity
with an arbitrary specified sequential reduction. Treat the two contracts
separately; changing the reference alone is not a new algorithm. Integer tensor
cores and adaptive splitting are useful simulator baselines, not an unexplored
capability. Implementation and performance results were not reproduced.
