# STaMP: Sequence Transformation and Mixed Precision for Low-Precision Activation Quantization

- Citation key: `federici2025stamp`.
- Authors: Marco Federici; Riccardo Del Chiaro; Boris van Breugel; Paul Whatmough; Markus Nagel.
- Publication: reviewed author preprint `2510.26771v1`,2025; related [ICLR2026 record](https://openreview.net/forum?id=suB4wYViDt).
- Source: [paper](https://arxiv.org/abs/2510.26771v1); [full text](https://arxiv.org/html/2510.26771v1).
- Reviewed: 2026-12-04. Status: **full-text focused reading**.
- Reading focus: Sections3–3.3,5.5 and AppendixB. Final OpenReview PDF access returned403; do not imply version-exact final-paper reading.

## Mechanism and relevance

Sequence-domain transforms commute with channel-linear maps and leave weights
unchanged. Haar/DCT/WHT concentrate energy; mixed precision protects initial
transformed tokens. The main DWT configuration keeps64 tokens at8bits and
others at4bits. Dynamic activation/KV range setting is explicit.

## Transfer limits

The sequence budget is distinct from a local current-block error controller.
No retraining or cheap Haar arithmetic alone establishes novelty beyond STaMP.
Bias and special initial tokens require explicit handling. CUDA overhead
estimates are not array cycles or energy; buffering, inverse operations and
physical precision modes remain implementation obligations.
