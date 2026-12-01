# LRQ-Cache: Compressing Feature Caches in Video Diffusion via Low-Rank Approximation and Quantization

- Citation key: `yao2026lrqcache`.
- Authors: Yao, Ruizhe and Huang, Zhen and Gao, Songpan and Liu, Danyi and Cao, Zijian and Zheng, Weijie and Fu, Haohuan.
- Source: [primary text](https://arxiv.org/html/2611.32345v1).
- Reviewed:2026-12-01. Focused full-text reading,Sections3–4 and5.4; no reproduction.

## Contribution and comparison boundary

Compresses denoiser feature caches through online randomized factorization
and grouped INT8 factors, then reconstructs them with a floating-point matrix
product. This targets step-wise residual/predictive caches, not a causal VAE's
two-frame convolution history.

The paper distinguishes cache-approximation error from storage error and shows
that predictive reuse can amplify finite-difference errors. Changed hidden
states can also alter refresh decisions. Such effects require complete replay.
Online factorization, reconstruction products and metadata are real costs;
reported gains against CPU-offloaded caches do not imply a cheap hardware
controller or on-chip energy improvement.
