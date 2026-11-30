# HBQ: Hierarchical Scaling Block Quantization with Hardware-Efficiency-Aware Design for Accurate LLM Inference

- Citation key: `chen2026hbq`.
- Authors: Chun-Ting Chen; Dongmin Han; Hangyeol Mun; Jake Hyun; Arnab Raha; Amit Agarwal; Mark Anders; Mohamed Abdelfattah; Jae-sun Seo.
- Publication: MICRO 2026; reviewed arXiv:2609.00450v1, 2026-08-31.
- Source: [paper](https://arxiv.org/abs/2609.00450v1); [reviewed full text](https://arxiv.org/html/2609.00450v1).
- Reviewed: 2026-11-30. Status: **full-text focused reading**.
- Reading focus: §§III–VI, especially V-B and VI-B/C, plus VII-C costing boundary.

## Contribution and relevance

HBQ combines large coarse blocks with 2-bit significand scales for smaller
micro-blocks, reducing expensive coarse dequantization/accumulation frequency.
Its W4A5 setting uses low-bit floating elements, not INT4/INT5. Weight scale
mixtures are selected offline; activations are requantized online after SIMD
nonlinear operations through a three-stage pipeline. Fine scaling is applied
after micro-block reductions before the common coarse-scale operation.

It also stores partial sums as MXINT8, restoring them to FP16 for accumulation
and requantizing updated results. Increased effective buffer capacity can
change tiling and reloads, so operand bytes alone miss an optimization lever.

## Comparison boundary

Hardware-aware hierarchical scaling and online result-buffer compression are
established. The evaluation uses 28nm place-and-route/power analysis, SRAM
compiler costs and modeled DRAM traffic, not a fabricated-chip measurement.

A low-bit FP element plus significand cannot be assumed to fit an INT8 input
without checking its exact codebook and scale boundaries. LLM quality/energy
results do not establish convolution-transform behavior or savings on an
on-chip-resident design. Reported results were not reproduced.
