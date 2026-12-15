# Time for dithering: fast and quantized random embeddings via the restricted isometry property

- Laurent Jacques and Valerio Cambareri; Information and Inference 6(4), 441–476, 2017.
- Citation key: `jacques2017dithering`.
- [Publisher](https://doi.org/10.1093/imaiai/iax004); [primary preprint v3](https://arxiv.org/pdf/1607.00816).
- Focused reading, 15 December 2026: introduction, map (4), Proposition 1 statement and proof sketch. Full proofs not audited; no experiments reproduced.

## Relevant scope

The paper relates restricted isometries to quantized embeddings using random
additive dither. Its guarantees concern pairwise distances on specified sets,
with covering entropy entering the measurement requirement.

This is relevant prior for low-complexity source geometry. It does not
establish rank preservation of deterministic activation-quantization
residuals or a cheap current-maximum hardware observer. Those require
separate arithmetic, acquisition and cost contracts.
