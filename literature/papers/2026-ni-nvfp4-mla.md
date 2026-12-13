# NVFP4-MLA: Unified FP4 KV-Cache Storage and Attention Computation for Multi-Head Latent Attention

- Citation key: `ni2026nvfp4mla`.
- Version: arXiv2611.18972v1, 13 November 2026; preprint.
- Source: [primary text](https://arxiv.org/html/2611.18972v1).
- Focused reading,13December2026: Sections3.1–3.4 and AppendixC; implementation and results not reproduced.

## Mechanism and comparison boundary

Uses shared two-dimensional quantization blocks to serve both latent-cache
reduction directions without requantization. Score quantization separates
block-local E2M1 values from E4M3 block scales; global normalization changes the
scale component. AppendixC explicitly accounts for scale rounding, subnormal
behavior and flushed mass. The denominator uses unquantized scores.

This is a strong existing representation-level alternative to changing every
stored scalar after a late range update. Its two-stage quantizer and normalizer
are different from a fixed final E4M3 task; matching their contracts is required
before claiming superiority or incompatibility.
