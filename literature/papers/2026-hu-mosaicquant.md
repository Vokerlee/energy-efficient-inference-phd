# MosaicQuant: Inlier–Outlier Disaggregation for Unified 4-Bit LLM Quantization

- Citation key: `hu2026mosaicquant`.
- Authors: Yangjia Hu and ten coauthors; complete list in the bibliography.
- Version: arXiv2606.15652v1,14 June2026.
- Sources: [primary full text](https://arxiv.org/html/2606.15652v1), [author version history](https://huyangjia.github.io/research/mosaicquant/).
- Reviewed:2026-12-06. **Full-text focused reading**, Sections4.1–4.2 and AppendixC.1. Results not reproduced.

## Mechanism and comparison boundary

Weights combine a dense four-bit base with block-sparse four-bit residuals.
Calibration selects migration strength and residual blocks; the ranking theorem
uses a diagonal-Hessian objective. ZipperEngine fuses dense/sparse computation
and reduction. W4A8 activation quantization uses live per-token ranges, so the
entire system must not be described as offline.

The author identifies earlier ZipperQuant as the same project's predecessor.
Its [indexed primary excerpts](https://openreview.net/pdf/a46a46221428ef4a3640e20ff77dc79ee82a7b55.pdf)
describe CPU high-weight-bit/LUT execution beside GPU low bits; direct PDF fetch
was blocked. Do not mix that execution path with MosaicQuant's fused GPU result.
The author warns that the linked manuscript trails later revisions.

Dense/sparse correction and fused execution are established. Current-activation
carry selection has a different preparation contract, requiring its own
quality, metadata and resource comparisons.
