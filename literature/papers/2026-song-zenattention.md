# ZenAttention: 4-bit Attention Directly on a Quantized KV Cache for Streaming Video Diffusion

- Citation key: `song2026zenattention`.
- Authors: Yingwei Song; Tony Zhu; Kelly Peng; Yuan Gao; Huanrui Yang.
- Version: arXiv2611.35314v1,25 November2026; preprint.
- Source: [primary text](https://arxiv.org/html/2611.35314v1).
- Reviewed: 2026-12-09; Sections3.2–4.4/6–7. Complete appendix proofs and released kernel not independently audited.

## Mechanism and comparison boundary

Writes chunk-derived NVFP4 cache records once, retaining shrinkage/error
statistics. Online query statistics support score corrections; rounded-weight
normalization and dither address additional bias. A shared online softmax
combines an 8-bit current/newest-frame tier with older FP4 history.

Tier choice is based on frame age. The method is neither merely offline nor
a general live error-budget precision selector. Its variance correction uses
an approximate isotropic-error model; stored realized norms do not turn that
model into a deterministic certificate. Row/column corrections and preparation
must be priced alongside the advertised score FMA.

The evaluated setting is compute-heavy streaming video attention, not only
memory-bound language decoding. Short caches offer less opportunity. Blackwell
GPU performance and rollout-quality results do not establish systolic energy
or coverage of every calibration-free adaptive method. No results reproduced.
