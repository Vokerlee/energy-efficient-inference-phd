# HGA-Quant: Heterogeneity-Aware Quantization for AutoRegressive Visual Generation Models

- Citation key: `liu2026hgaquant`.
- Authors: Xinmeng Liu; Xianglong Yan; Kaicheng Yang; Weisheng Dong; Yulun Zhang.
- Source: [primary record](https://arxiv.org/abs/2610.15297v1).
- Reviewed2026-12-07: **current primary abstract and metadata; full method/evaluation pending**. No code/results reproduced.

## Mechanism, relevance and limits

The abstract combines tail-aware weight-grid calibration with coarse-to-fine activation precision scheduling under a bit budget. The activation scheduler considers generation-stage importance and computational cost across autoregressive visual-generation backbones.

This supplies prior art for stage/cost-aware mixed precision in modern image generators. Training-free does not by itself establish absence of calibration, and the abstract does not specify whether the stage map or thresholds are prepared or recomputed from live values. Full-method reading is needed before comparing that schedule with cheap per-row range/carry decisions and finite source-buffer allocation. Average activation bits are not physical transfers or matrix-array energy. No code, quality result or inference speed was reproduced.
