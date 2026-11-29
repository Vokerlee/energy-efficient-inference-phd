# EXION: Exploiting Inter- and Intra-Iteration Output Sparsity for Diffusion Models

- Citation key: `heo2025exion`.
- Authors: Heo, Jaehoon; Putra, Adiwena; Yoon, Jieon; Yune, Sungwoong; Lee, Hangyeol; Kim, Ji-Hoon; Kim, Joo-Young.
- Publication: HPCA, 2025.
- Source: [paper](https://arxiv.org/abs/2501.05680v1); [full text reviewed](https://arxiv.org/html/2501.05680v1).
- Reviewed: 2026-11-30. Status: **full-text focused reading**.
- Reading focus: Refreshed §§III-A/B, IV-D and V-A/B: reuse, compaction, prediction cost and evidence boundary.
- Evidence: Diffusion task evaluation, RTL synthesis, and cycle/DRAM simulation.

## What it establishes

Reuses selected FFN outputs across iterations, predicts attention work, and compacts output-sparse computation with ConMerge.

Dense iterations form an importance mask after the FFN nonlinearity; sparse
iterations retain unimportant values and update selected contributions to the
second FFN product. Thresholds and refresh intervals are prepared empirically.
This is omitted/reused output computation, not merely detecting zero operands.
Two-step leading-one prediction improves its attention approximation but adds
prediction work. ConMerge also tracks original weight-column destinations;
compaction is not free dense-array utilization.

## Relevance to our goals

Separates omitted output computation from zero-valued input sparsity and shows the need to account for compaction.

## Limits and transfer conditions

Thresholds, refresh iterations, integer conversion, and reuse all affect quality. Accelerator energy is estimated from implementation/modeling, not a physical chip measurement.
