# DeltaCNN: End-to-End CNN Inference of Sparse Frame Differences in Videos

- Citation key: `parger2022deltacnn`.
- Authors: Mathias Parger and Chengcheng Tang and Christopher D. Twigg and Cem Keskin and Robert Wang and Markus Steinberger.
- Publication/version: CVPR2022,12487–12496; reviewed arXiv2203.03996v2, revised2September2023.
- Source: [primary text](https://arxiv.org/html/2203.03996v2).
- Reviewed: 2026-12-09. Focused primary reading: Sections3.1–3.3 and8.3–8.4; author-version supplement included.

## Mechanism and comparison boundary

DeltaCNN propagates sparse updates, retains nonlinear-layer state and
accumulates truncated updates instead of discarding them permanently. Its GPU
kernels choose skip, dense or very-sparse tile processing. Truncation thresholds
are prepared with training-subset tuning, rather than a universal online
accuracy-budget algorithm.

Crucially, Section8.4 explicitly reports floating-point drift even in dense
incremental inference for EfficientDet and recommends periodic buffer resets.
Thus finite-arithmetic drift and resetting are already identified problems;
the ideal no-accumulation identity cannot be read as bit-exact equivalence.

This is a close baseline for temporal updates, state, sparse scheduling and
reset costs. CUDA throughput does not establish cycles or energy for a fixed
systolic array. Model/task results were not reproduced, and a new application
alone does not establish a distinct algorithm.
