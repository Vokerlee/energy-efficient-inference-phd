# SemanticDialect: Semantic-Aware Mixed-Format Quantization for Video Diffusion Transformers

- Citation key: `jang2026semanticdialect`.
- Authors: Wonsuk Jang; Thierry Tambe.
- Reviewed version: arXiv:2603.02883v4.
- Source: [primary text](https://arxiv.org/html/2603.02883v4).
- Reviewed: 2026-12-12, focused Sections 3.1–3.4, 4.4 and 4.6; unreproduced.

## Mechanism and comparison boundary

Live blocks select integer-compatible four-bit formats using group maxima
and approximate-error lookup tables. Sensitive activations receive residual
quantization; attention-guided related tokens share a restricted formatbook.
This extends BlockDialect beyond independent local source distortion.

Cheap hardware selection and cross-token consistency are therefore concrete
comparators. LUT loss is not a receiving-output certificate. Extra token state,
metadata, decomposition and attention processing remain paid. The hardware
section separates RTL analysis from an H100 implementation and modeled
Blackwell latency; those estimates are not measurements of our array or proof
that arbitrary mixed formats fit its native interface.
