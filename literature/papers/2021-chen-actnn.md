# ActNN: Reducing Training Memory Footprint via 2-Bit Activation Compressed Training

- Citation key: `chen2021actnn`.
- Authors: Jianfei Chen; Lianmin Zheng; Zhewei Yao; Dequan Wang; Ion Stoica; Michael W. Mahoney; Joseph E. Gonzalez.
- Publication: ICML2021, PMLR139:1803–1813; final11-page conference paper reviewed.
- Source: [primary paper](https://proceedings.mlr.press/v139/chen21z/chen21z.pdf).
- Reviewed: 2026-12-04. Status: **full-text focused reading**, §§4.1–4.3,5.1.

## Mechanism and comparison boundary

Compresses saved training activations with stochastic group quantization.
Ranges and zero points are stored per group. Runtime allocation minimizes an
approximate gradient-variance objective under a bit budget: per-sample forward
allocation and per-layer updates after backward propagation use a greedy solver.
Unknown gradient magnitudes use stale values or moving averages.

This establishes live sensitivity-based activation retention, mixed precision
and memory-budget allocation as prior art. A deterministic current-source
inference packet budget uses different information, but allocation itself is
not new. Compare the actual lifetime, arithmetic, metadata and solver cost.
Training convergence under stochastic compression does not certify individual
inference outputs or fixed-width array energy.
