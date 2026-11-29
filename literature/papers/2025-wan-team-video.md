# Wan: Open and Advanced Large-Scale Video Generative Models

- Citation key: `wanteam2025video`.
- Authors: Wan Team / Alibaba Group.
- Publication: arXiv2503.20314v2,2025-04-19.
- Source: [author text](https://arxiv.org/html/2503.20314v2).
- Reviewed: 2026-11-30. Status: **full-text focused reading**, Sections4.1.1–4.1.3.

## Findings and relevance

The report describes a3D causal video VAE with chunked inference. Historical
feature frames are cached at convolution boundaries, avoiding recomputation
while preserving causality. Initial-frame padding and later cached chunks
have different access patterns; temporal downsampling also changes cache
management. These are concrete constraints for transformed/quantized decoding.

## Limits

This report describes the Wan2.1 family, not every later Wan2.2 checkpoint.
Compression and channel dimensions must come from the actual pinned model.
Feature-cache reuse is established functionality, not itself a new temporal
optimization. Whole-generator performance does not isolate VAE energy or
validate low-bit Winograd outputs. No reported measurements reproduced here.
