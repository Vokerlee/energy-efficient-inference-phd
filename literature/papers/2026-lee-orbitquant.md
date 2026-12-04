# OrbitQuant: Data-Agnostic Quantization for Image and Video Diffusion Transformers

- Citation key: `lee2026orbitquant`.
- Authors: Donghyun Lee; Jitesh Chavan; Duy Nguyen; Sam Huang; Liming Jiang; Priyadarshini Panda; Timo Mertens; Saurabh Shukla.
- Publication/version: arXiv2607.02461v1,2July2026; preprint.
- Source: [primary full text](https://arxiv.org/html/2607.02461v1).
- Reviewed:2026-12-04. Status: **full-text focused reading**, Sections3.2,4.2–4.3,5.5 and AppendicesB.2/D; no reproduction.

## Offline and online contract

Prepared rotated weights and dimension-dependent Lloyd–Max codebooks accompany
live activation rotation and per-token norm measurement. No activation calibration
data is needed; codebooks and requested bit widths are prepared choices rather
than an autonomous hardware accuracy-budget policy. Live norm acquisition and
rotation remain work even without range fitting.

## Practical comparison limits

Section5.5 explicitly measures fake-quantization overhead: codes are decoded and
products run in BF16. AppendixD identifies nonuniform-centroid GEMM as pending
implementation, so low-bit storage is not demonstrated integer-array throughput.
AppendixB.2 treats AdaLN modulation projections separately with weight-only INT4;
their time-dependent affine outputs cannot be statically folded as norm weights.
That is a static-preparation limitation, not an algebraic prohibition on charged
runtime weight modulation. This is a strong calibration-free DiT baseline;
receiver quality, current statistics and realizable formats still need evaluation.
