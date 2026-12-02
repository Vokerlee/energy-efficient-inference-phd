# Sparse Winograd Convolutional neural networks on small-scale systolic arrays

- Citation key: `shi2018sparsesystolicwinograd`.
- Authors: Feng Shi; Haochen Li; Yuhe Gao; Benjamin Kuschner; Song-Chun Zhu.
- Publication: arXiv1810.01973v1, submitted2018-10-03; submitted-to-FPGA2019 manuscript, not verified acceptance.
- Source: [author manuscript](https://arxiv.org/html/1810.01973v1).
- Reviewed:2026-12-02. Full-text focused reading, Sections3.1–3.3 and architecture/memory discussion. HTML mathematical glyphs are corrupted; no equation transcription relies on them.

## Mechanism and comparison boundary

Combines sparse Winograd products, small systolic arrays and a recursive
Z-Morton memory layout. Block-coordinate sparse weights follow the same
recursive partitioning. The matrix formulation amortizes inverse transforms
over the reduction channels.

Memory placement and Winograd arithmetic are already jointly studied.
A contribution needs a specified additional scheduling, precision or storage
mechanism rather than the combination alone. This manuscript differs from
[Liu et al.](2018-liu-sparse-winograd.md), which alters activation placement
and trains transformed-domain sparsity.

Its VGG16 FPGA evidence does not establish a modern generative-model benefit,
a full-INT8 exact affine path or the legality of independently addressed
N128 result banks. Reproduce its memory and sparse execution assumptions
before using reported speed or energy ratios as a comparison.
