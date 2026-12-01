# CacheQuant: Comprehensively Accelerated Diffusion Models

- Citation key: `liu2025cachequant`.
- Authors: Xuewen Liu; Zhikai Li; Qingyi Gu.
- Source: [primary text](https://arxiv.org/html/2503.01323v1).
- Reviewed:2026-12-01. CVPR2025 metadata verified against CVF proceedings. Focused full-text reading of arXiv2503.01323v1,Sections4.1–4.3; no reproduction.

## Mechanism and comparison boundary

Jointly optimizes denoising-step feature reuse and quantization. The schedule
uses dynamic programming over collected step features; dynamic programming
does not mean a causal runtime controller. Decoupled corrections address
input cache error and output quantization error with fitted channel-wise
parameters. The paper reports an additional matrix multiplication/addition;
implementation-level folding and remaining runtime cost require inspection.
Joint error optimization is therefore prior art. Step-cache approximation
and calibrated correction differ from source-format selection for exact
causal convolution history. GPU results are not systolic energy.
