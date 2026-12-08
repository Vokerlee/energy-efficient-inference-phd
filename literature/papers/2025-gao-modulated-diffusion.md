# Modulated Diffusion: Accelerating Generative Modeling with Modulated Quantization

- Citation key: `gao2025modiff`.
- Authors: Weizhi Gao and Zhichao Hou and Junqi Yin and Feiyi Wang and Linyu Peng and Xiaorui Liu.
- Publication/version: ICML2025, PMLR267:18337–18362; methods read in arXiv2506.22463v1.
- Source: [primary text](https://arxiv.org/html/2506.22463v1).
- Reviewed: 2026-12-09. Focused primary reading: Sections4.1–4.4, equations6–18; publisher metadata verified. Appendix proofs unread.

## Mechanism and comparison boundary

MoDiff quantizes temporal activation differences for repeated linear
operators. Its compensated form differences against the retained quantized
input, and incrementally updates the retained output. The ideal linear relation
between those two caches prevents earlier input-quantization residuals from
simply summing in the stated reformulation.

Section4.4 accounts for extra additions/dequantization and stores both input
and output state. Their physical traffic and capacity must be charged on a
memory-limited accelerator. Narrower deltas alone do not eliminate dense array
issues or establish a native lower-bit throughput mode.

The real-linear identity does not establish exact coherence for rounded cache
updates, changing weights/scales or biased affine operators. Fixed bias must
be handled separately from a linear delta. Generic temporal feedback is prior
art; a finite-arithmetic extension needs its own contract and practical value.
No numerical or energy result was reproduced.
