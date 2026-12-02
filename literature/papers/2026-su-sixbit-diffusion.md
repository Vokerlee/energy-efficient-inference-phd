# 6Bit-Diffusion: Inference-Time Mixed-Precision Quantization for Video Diffusion Models

- Citation key: `su2026sixbitdiffusion`.
- Authors: Rundong Su; Jintao Zhang; Zhihang Yuan; Haojie Duanmu; Jianfei Chen; Jun Zhu.
- Publication: arXiv preprint, 2026; pinned v1.
- Source: [paper](https://arxiv.org/abs/2603.18742v1); [reviewed full text](https://arxiv.org/html/2603.18742v1).
- Reviewed: 2026-12-02. Status: **full-text focused reading**.
- Reading focus: §§3–5.1, focusing on predictor calibration, causal history, cache refresh and execution formats.

## Mechanism and relevance

Routes activations between NVFP4 and INT8 using the previous timestep's block
input/output relative L1 difference. Layer-specific predictors are fitted on
100 calibration prompts. Fixed weights use NVFP4 and are cast for INT8 GEMMs.
Block Hadamard smoothing, residual-delta caching, accumulated cache scores,
maximum skip counts and an outlier-based full-precision refresh are combined.
After a skip, INT8 routing handles the missing predictor observation.

This is genuine runtime selection with offline preparation, not a fully fixed
precision schedule. It is a close comparator for combined prediction,
quantization, outlier handling and reuse.

## Comparison boundary

The reported GPU evaluation does not establish a dedicated hardware observer.
Calibration-free, model-independent selection remains a different requirement;
custom hardware alone would not distinguish the algorithm. History storage,
reductions, rotations, format conversions and refresh must be charged. NVFP4
codes are not interchangeable with signed integer inputs. Results and
weight/rotation handling were not independently reproduced. Cache-error
arguments do not certify arbitrary-network quality.
